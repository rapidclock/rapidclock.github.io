// Visualization engine.
//
// A visualization module (assets/js/viz/<name>.js) runs the real algorithm and
// records "frames". Each frame is a declarative description of the picture at
// one moment plus a sentence of narration. The engine draws frames, tweens
// between them, and supplies the player controls.
//
// See docs/authoring.md ("Writing a visualization") for the full contract.

import { zoomSvg } from "../zoom.js";

const SVG_NS = "http://www.w3.org/2000/svg";
const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

/* ------------------------------------------------------------------ */
/* Small DOM helpers                                                   */
/* ------------------------------------------------------------------ */

export function el(tag, attrs = {}, children = []) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === "class") node.className = v;
    else if (k === "text") node.textContent = v;
    else if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
    else node.setAttribute(k, v === true ? "" : v);
  }
  for (const child of [].concat(children)) {
    if (child == null) continue;
    node.append(child instanceof Node ? child : document.createTextNode(String(child)));
  }
  return node;
}

function svg(tag, attrs = {}) {
  const node = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v != null) node.setAttribute(k, v);
  }
  return node;
}

/* ------------------------------------------------------------------ */
/* Scene primitives                                                    */
/*                                                                     */
/* A scene is a flat array of primitives. Every primitive has a stable */
/* `id`; the renderer keeps one SVG element per id and tweens numeric  */
/* attributes when the same id appears in the next frame. That is what */
/* makes nodes glide into place instead of jumping.                    */
/*                                                                     */
/*   node:  { k:"node", id, x, y, label, shape:"circle"|"rect", r, w, h,*/
/*            state, sub, note }                                       */
/*   edge:  { k:"edge", id, x1, y1, x2, y2, state, arrow, label, bend } */
/*   box:   { k:"box",  id, x, y, w, h, state, label }                 */
/*   text:  { k:"text", id, x, y, text, state, anchor, size, rotate }  */
/*   path:  { k:"path", id, points:[[x,y],...], closed, smooth, state, */
/*            width, dashed, fill }                                   */
/*   dot:   { k:"dot",  id, x, y, r, state, shape:"circle"|"cross"|   */
/*            "square" }                                               */
/*   cell:  { k:"cell", id, x, y, w, h, value, scale:"seq"|"div",      */
/*            label }  value in [0,1] (seq) or [-1,1] (div)            */
/*                                                                     */
/* `state` is one of: active, compare, done, path, muted, new, warn.   */
/* ------------------------------------------------------------------ */

const STATES = ["red", "black", "active", "compare", "done", "path", "muted", "new", "warn", "ghost"];

function stateClass(base, state) {
  const parts = [base];
  for (const s of [].concat(state || [])) {
    if (STATES.includes(s)) parts.push(`is-${s}`);
  }
  return parts.join(" ");
}

function pathData(pts, closed, smooth) {
  if (!pts.length) return "";
  if (!smooth || pts.length < 3) {
    return `M${pts.map(([x, y]) => `${x},${y}`).join(" L")}${closed ? " Z" : ""}`;
  }
  // Catmull-Rom through every point, converted to cubic Bezier segments.
  let d = `M${pts[0][0]},${pts[0][1]}`;
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[i - 1] || pts[i];
    const p1 = pts[i];
    const p2 = pts[i + 1];
    const p3 = pts[i + 2] || p2;
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += ` C${c1[0]},${c1[1]} ${c2[0]},${c2[1]} ${p2[0]},${p2[1]}`;
  }
  return closed ? `${d} Z` : d;
}

// Colour ramps for the cell primitive: sequential (0..1) runs from the
// surface colour to the path colour; diverging (-1..1) runs compare, surface,
// done. Mixed in CSS so both themes work.
function cellFill(v, scale) {
  if (scale === "div") {
    const pct = Math.round(Math.abs(v) * 100);
    return `color-mix(in srgb, ${v < 0 ? "var(--v-compare)" : "var(--v-done)"} ${pct}%, var(--surface))`;
  }
  return `color-mix(in srgb, var(--v-path) ${Math.round(v * 100)}%, var(--surface))`;
}

class SceneRenderer {
  constructor(svgRoot) {
    this.root = svgRoot;
    this.layers = {
      box: svg("g", { class: "v-layer-box" }),
      edge: svg("g", { class: "v-layer-edge" }),
      node: svg("g", { class: "v-layer-node" }),
      text: svg("g", { class: "v-layer-text" }),
    };
    const defs = svg("defs");
    const marker = svg("marker", {
      id: `arrow-${Math.random().toString(36).slice(2, 8)}`,
      viewBox: "0 0 10 10",
      refX: "9",
      refY: "5",
      markerWidth: "7",
      markerHeight: "7",
      orient: "auto-start-reverse",
    });
    marker.append(svg("path", { d: "M0,0 L10,5 L0,10 z", class: "v-arrowhead" }));
    defs.append(marker);
    this.markerId = marker.id;
    // Diagonal hatching for boxes marked hatched: true (pauses, waits).
    const hatch = svg("pattern", {
      id: `hatch-${Math.random().toString(36).slice(2, 8)}`,
      width: "7",
      height: "7",
      patternUnits: "userSpaceOnUse",
      patternTransform: "rotate(45)",
    });
    hatch.append(svg("line", { x1: "0", y1: "0", x2: "0", y2: "7", class: "v-hatch-line" }));
    defs.append(hatch);
    this.hatchId = hatch.id;
    svgRoot.append(defs, this.layers.box, this.layers.edge, this.layers.node, this.layers.text);
    this.items = new Map();
    this.anim = null;
  }

  render(scene, duration) {
    // If the previous transition is still running, jump it to its end first.
    // Otherwise items it was about to remove (or had just created and never
    // positioned) would linger with no geometry.
    if (this.anim) cancelAnimationFrame(this.anim);
    this.anim = null;
    if (this.pending) this.pending();
    const seen = new Set();
    const tweens = [];

    for (const prim of scene) {
      if (!prim || prim.id == null) continue;
      const id = `${prim.k}:${prim.id}`;
      seen.add(id);
      let item = this.items.get(id);
      const isNew = !item;
      if (isNew) {
        item = this.create(prim);
        this.items.set(id, item);
      }
      const target = this.geometry(prim);
      let from = isNew ? { ...target, opacity: 0 } : item.geo;
      if (prim.k === "path" && from && from.n !== target.n) from = { ...target, opacity: from.opacity };
      this.update(item, prim);
      tweens.push({ item, from, to: { ...target, opacity: prim.opacity ?? 1 } });
    }

    for (const [id, item] of this.items) {
      if (!seen.has(id)) {
        tweens.push({ item, from: item.geo, to: { ...item.geo, opacity: 0 }, remove: id });
      }
    }

    this.animate(tweens, duration);
  }

  create(prim) {
    const g = svg("g");
    // Stage clicks report the id of the primitive under the pointer.
    g.dataset.pid = String(prim.id);
    const item = { k: prim.k, g, geo: null };
    if (prim.k === "node") {
      item.shape = prim.shape === "rect" ? svg("rect", { rx: 6 }) : svg("circle");
      item.label = svg("text", { class: "v-node-label", "text-anchor": "middle", "dominant-baseline": "central" });
      item.sub = svg("text", { class: "v-node-sub", "text-anchor": "middle" });
      item.note = svg("text", { class: "v-node-note", "text-anchor": "middle" });
      g.append(item.shape, item.label, item.sub, item.note);
      this.layers.node.append(g);
    } else if (prim.k === "edge") {
      item.line = svg("path", { fill: "none" });
      item.label = svg("text", { class: "v-edge-label", "text-anchor": "middle", "dominant-baseline": "central" });
      item.labelBg = svg("rect", { class: "v-edge-label-bg", rx: 4 });
      g.append(item.line, item.labelBg, item.label);
      this.layers.edge.append(g);
    } else if (prim.k === "box") {
      item.rect = svg("rect", { rx: 8 });
      item.hatch = svg("rect", { rx: 8, class: "v-box-hatch" });
      item.label = svg("text", { class: "v-box-label" });
      g.append(item.rect, item.hatch, item.label);
      this.layers.box.append(g);
    } else if (prim.k === "path") {
      item.line = svg("path", {});
      g.append(item.line);
      this.layers.edge.append(g);
    } else if (prim.k === "dot") {
      item.shape = svg("path", {});
      g.append(item.shape);
      this.layers.node.append(g);
    } else if (prim.k === "cell") {
      item.rect = svg("rect", { rx: 2 });
      item.label = svg("text", { class: "v-cell-label", "text-anchor": "middle", "dominant-baseline": "central" });
      g.append(item.rect, item.label);
      this.layers.box.append(g);
    } else if (prim.k === "image") {
      item.frame = svg("svg", { preserveAspectRatio: "none" });
      item.img = svg("image", { preserveAspectRatio: "none" });
      item.frame.append(item.img);
      item.border = svg("rect", { fill: "none", class: "v-image-border" });
      g.append(item.frame, item.border);
      this.layers.box.append(g);
    } else {
      item.text = svg("text", { "dominant-baseline": "central" });
      g.append(item.text);
      this.layers.text.append(g);
    }
    return item;
  }

  geometry(prim) {
    switch (prim.k) {
      case "node":
        return {
          x: prim.x,
          y: prim.y,
          r: prim.r ?? 20,
          w: prim.w ?? 44,
          h: prim.h ?? 40,
        };
      case "edge":
        return { x1: prim.x1, y1: prim.y1, x2: prim.x2, y2: prim.y2, bend: prim.bend ?? 0 };
      case "box":
      case "cell":
      case "image":
        return { x: prim.x, y: prim.y, w: prim.w, h: prim.h };
      case "dot":
        return { x: prim.x, y: prim.y, r: prim.r ?? 4 };
      case "path": {
        // Flatten points so the tween can interpolate them one by one.
        const geo = { n: prim.points.length };
        prim.points.forEach(([x, y], i) => {
          geo[`x${i}`] = x;
          geo[`y${i}`] = y;
        });
        return geo;
      }
      default:
        return { x: prim.x, y: prim.y };
    }
  }

  update(item, prim) {
    item.prim = prim;
    if (prim.k === "node") {
      item.g.setAttribute("class", stateClass(`v-node v-node-${prim.shape === "rect" ? "rect" : "circle"}`, prim.state));
      item.label.textContent = prim.label ?? "";
      item.label.setAttribute("class", `v-node-label${String(prim.label ?? "").length > 3 ? " is-long" : ""}`);
      item.sub.textContent = prim.sub ?? "";
      item.sub.setAttribute("text-anchor", prim.subPos === "right" ? "start" : "middle");
      item.sub.setAttribute("class", prim.subPos === "right" ? "v-node-sub is-side" : "v-node-sub");
      item.note.textContent = prim.note ?? "";
    } else if (prim.k === "edge") {
      item.g.setAttribute("class", stateClass("v-edge", prim.state));
      if (prim.arrow) item.line.setAttribute("marker-end", `url(#${this.markerId})`);
      else item.line.removeAttribute("marker-end");
      if (prim.dashed) item.line.setAttribute("stroke-dasharray", "5 5");
      else item.line.removeAttribute("stroke-dasharray");
      item.label.textContent = prim.label ?? "";
      item.labelBg.style.display = prim.label == null || prim.label === "" ? "none" : "";
    } else if (prim.k === "box") {
      item.g.setAttribute("class", stateClass(`v-box${prim.variant ? ` v-box-${prim.variant}` : ""}${prim.dashed ? " is-dashed" : ""}`, prim.state));
      item.label.textContent = prim.label ?? "";
      item.hatch.style.display = prim.hatched ? "" : "none";
      item.hatch.style.fill = `url(#${this.hatchId})`; // as a style: the colour rules for boxes beat an attribute
    } else if (prim.k === "path") {
      item.g.setAttribute("class", stateClass(`v-path${prim.fill ? " is-filled" : ""}`, prim.state));
      if (prim.dashed) item.line.setAttribute("stroke-dasharray", "5 5");
      else item.line.removeAttribute("stroke-dasharray");
      item.line.style.strokeWidth = prim.width ? `${prim.width}px` : "";
      if (prim.arrow) item.line.setAttribute("marker-end", `url(#${this.markerId})`);
      else item.line.removeAttribute("marker-end");
    } else if (prim.k === "dot") {
      item.g.setAttribute("class", stateClass(`v-dot v-dot-${prim.shape || "circle"}`, prim.state));
    } else if (prim.k === "cell") {
      const v = Math.max(prim.scale === "div" ? -1 : 0, Math.min(1, Number(prim.value) || 0));
      item.g.setAttribute("class", stateClass("v-cell", prim.state));
      item.rect.style.fill = cellFill(v, prim.scale);
      item.label.textContent = prim.label ?? "";
      item.label.classList.toggle("is-strong", Math.abs(v) > 0.6);
    } else if (prim.k === "image") {
      // crop = [x, y, w, h] in the picture's own pixels, natural = [w, h] of the whole file.
      const [nw, nh] = prim.natural;
      const [cx, cy, cw, ch] = prim.crop ?? [0, 0, nw, nh];
      item.g.setAttribute("class", stateClass("v-image", prim.state));
      item.frame.setAttribute("viewBox", `${cx} ${cy} ${cw} ${ch}`);
      if (item.img.getAttribute("href") !== prim.href) item.img.setAttribute("href", prim.href);
      item.img.setAttribute("width", nw);
      item.img.setAttribute("height", nh);
      item.img.style.imageRendering = prim.smooth ? "auto" : "pixelated";
    } else {
      item.g.setAttribute("class", stateClass(`v-text${prim.variant ? ` v-text-${prim.variant}` : ""}`, prim.state));
      item.text.textContent = prim.text ?? "";
      item.text.setAttribute("text-anchor", prim.anchor ?? "middle");
      if (prim.size) item.text.style.fontSize = `${prim.size}px`;
    }
  }

  apply(item, geo) {
    item.geo = geo;
    // Only set opacity inline while fading, so state classes such as
    // is-muted (which dim through CSS) still apply once the tween ends.
    if (geo.opacity == null || geo.opacity >= 1) item.g.style.removeProperty("opacity");
    else item.g.style.opacity = geo.opacity;
    const p = item.prim;
    if (item.k === "node") {
      if (p.shape === "rect") {
        item.shape.setAttribute("x", geo.x - geo.w / 2);
        item.shape.setAttribute("y", geo.y - geo.h / 2);
        item.shape.setAttribute("width", geo.w);
        item.shape.setAttribute("height", geo.h);
      } else {
        item.shape.setAttribute("cx", geo.x);
        item.shape.setAttribute("cy", geo.y);
        item.shape.setAttribute("r", geo.r);
      }
      item.label.setAttribute("x", geo.x);
      item.label.setAttribute("y", geo.y);
      const below = (p.shape === "rect" ? geo.h / 2 : geo.r) + 15;
      if (p.subPos === "right") {
        // Beside the node, for graphs where edges run through the space below.
        item.sub.setAttribute("x", geo.x + (p.shape === "rect" ? geo.w / 2 : geo.r) + 6);
        item.sub.setAttribute("y", geo.y - (p.shape === "rect" ? geo.h / 2 : geo.r) + 4);
      } else {
        item.sub.setAttribute("x", geo.x);
        item.sub.setAttribute("y", geo.y + below);
      }
      item.note.setAttribute("x", geo.x);
      item.note.setAttribute("y", geo.y - below + 4);
    } else if (item.k === "edge") {
      const { x1, y1, x2, y2, bend } = geo;
      let d;
      let lx = (x1 + x2) / 2;
      let ly = (y1 + y2) / 2;
      if (bend) {
        const nx = -(y2 - y1);
        const ny = x2 - x1;
        const len = Math.hypot(nx, ny) || 1;
        const cx = lx + (nx / len) * bend;
        const cy = ly + (ny / len) * bend;
        d = `M${x1},${y1} Q${cx},${cy} ${x2},${y2}`;
        lx = (x1 + 2 * cx + x2) / 4;
        ly = (y1 + 2 * cy + y2) / 4;
      } else {
        d = `M${x1},${y1} L${x2},${y2}`;
      }
      item.line.setAttribute("d", d);
      item.label.setAttribute("x", lx);
      item.label.setAttribute("y", ly);
      const tw = String(p.label ?? "").length * 7 + 10;
      item.labelBg.setAttribute("x", lx - tw / 2);
      item.labelBg.setAttribute("y", ly - 9);
      item.labelBg.setAttribute("width", tw);
      item.labelBg.setAttribute("height", 18);
    } else if (item.k === "box") {
      for (const r of [item.rect, item.hatch]) {
        r.setAttribute("x", geo.x);
        r.setAttribute("y", geo.y);
        r.setAttribute("width", Math.max(0, geo.w));
        r.setAttribute("height", Math.max(0, geo.h));
      }
      item.label.setAttribute("x", geo.x + 8);
      item.label.setAttribute("y", geo.y - 7);
    } else if (item.k === "cell") {
      item.rect.setAttribute("x", geo.x);
      item.rect.setAttribute("y", geo.y);
      item.rect.setAttribute("width", Math.max(0, geo.w));
      item.rect.setAttribute("height", Math.max(0, geo.h));
      item.label.setAttribute("x", geo.x + geo.w / 2);
      item.label.setAttribute("y", geo.y + geo.h / 2);
    } else if (item.k === "image") {
      for (const r of [item.frame, item.border]) {
        r.setAttribute("x", geo.x);
        r.setAttribute("y", geo.y);
        r.setAttribute("width", Math.max(0, geo.w));
        r.setAttribute("height", Math.max(0, geo.h));
      }
    } else if (item.k === "dot") {
      const { x, y, r } = geo;
      const shape = p.shape || "circle";
      let d;
      if (shape === "square") d = `M${x - r},${y - r}h${2 * r}v${2 * r}h${-2 * r}z`;
      else if (shape === "cross") d = `M${x - r},${y - r}L${x + r},${y + r}M${x + r},${y - r}L${x - r},${y + r}`;
      else d = `M${x - r},${y}a${r},${r} 0 1,0 ${2 * r},0a${r},${r} 0 1,0 ${-2 * r},0`;
      item.shape.setAttribute("d", d);
    } else if (item.k === "path") {
      const pts = [];
      for (let i = 0; i < geo.n; i++) pts.push([geo[`x${i}`], geo[`y${i}`]]);
      item.line.setAttribute("d", pathData(pts, p.closed, p.smooth));
    } else {
      item.text.setAttribute("x", geo.x);
      item.text.setAttribute("y", geo.y);
      // `rotate` (degrees) turns the text about its anchor point, for column labels.
      if (p.rotate) item.text.setAttribute("transform", `rotate(${p.rotate} ${geo.x} ${geo.y})`);
      else item.text.removeAttribute("transform");
    }
  }

  animate(tweens, duration) {
    const finish = () => {
      this.pending = null;
      for (const t of tweens) {
        this.apply(t.item, t.to);
        if (t.remove) {
          t.item.g.remove();
          this.items.delete(t.remove);
        }
      }
    };
    if (!duration || reducedMotion.matches) {
      finish();
      return;
    }
    this.pending = finish;
    const start = performance.now();
    const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
    const step = (now) => {
      const t = Math.min(1, (now - start) / duration);
      const e = ease(t);
      for (const tw of tweens) {
        const geo = {};
        for (const key of Object.keys(tw.to)) {
          const a = tw.from?.[key] ?? tw.to[key];
          const b = tw.to[key];
          geo[key] = typeof a === "number" && typeof b === "number" ? a + (b - a) * e : b;
        }
        this.apply(tw.item, geo);
      }
      if (t < 1) this.anim = requestAnimationFrame(step);
      else {
        this.anim = null;
        finish();
      }
    };
    this.anim = requestAnimationFrame(step);
  }
}

/* ------------------------------------------------------------------ */
/* Layout helpers shared by visualization modules                      */
/* ------------------------------------------------------------------ */

/**
 * Lay out a binary tree. `root` is any object; `children(node)` returns
 * [left, right] (either may be null) and `key(node)` a stable id.
 * Returns Map<key, {x, y, node, depth}> spread across `width`.
 */
export function layoutBinaryTree(root, { children, key, width = 720, top = 40, levelGap = 70, left = 0 }) {
  const out = new Map();
  if (!root) return out;
  // In-order index gives a tidy, non-overlapping horizontal order.
  let index = 0;
  let maxDepth = 0;
  const walk = (node, depth) => {
    if (!node) return;
    const [l, r] = children(node);
    walk(l, depth + 1);
    out.set(key(node), { node, depth, order: index++ });
    maxDepth = Math.max(maxDepth, depth);
    walk(r, depth + 1);
  };
  walk(root, 0);
  const count = index;
  const slot = width / Math.max(count, 1);
  for (const pos of out.values()) {
    pos.x = left + slot * (pos.order + 0.5);
    pos.y = top + pos.depth * levelGap;
  }
  out.maxDepth = maxDepth;
  return out;
}

/** Heap-shaped (complete) tree positions for array index i. */
export function heapPosition(i, { width = 720, top = 40, levelGap = 64 } = {}) {
  const depth = Math.floor(Math.log2(i + 1));
  const firstInLevel = 2 ** depth - 1;
  const slots = 2 ** depth;
  const pos = i - firstInLevel;
  return { x: (width / slots) * (pos + 0.5), y: top + depth * levelGap, depth };
}

/** Point on the border of a circle of radius r centered at (x1,y1) towards (x2,y2). */
export function trimLine(x1, y1, x2, y2, r1 = 20, r2 = 20) {
  const dx = x2 - x1;
  const dy = y2 - y1;
  const len = Math.hypot(dx, dy) || 1;
  return {
    x1: x1 + (dx / len) * r1,
    y1: y1 + (dy / len) * r1,
    x2: x2 - (dx / len) * r2,
    y2: y2 - (dy / len) * r2,
  };
}

/** Row of square cells. Returns primitives plus a helper to find cell centers. */
export function cellRow(values, { id = "cell", x = 40, y = 60, size = 44, gap = 6, states = {}, subs, showIndex = true, keys } = {}) {
  const prims = [];
  const centers = [];
  values.forEach((v, i) => {
    const cx = x + i * (size + gap) + size / 2;
    centers.push(cx);
    prims.push({
      k: "node",
      id: keys ? keys[i] : `${id}${i}`,
      shape: "rect",
      x: cx,
      y,
      w: size,
      h: size,
      label: v == null ? "" : String(v),
      state: states[i],
      sub: subs ? subs[i] : showIndex ? String(i) : "",
    });
  });
  return { prims, centers, cellX: (i) => x + i * (size + gap) + size / 2, size, gap };
}

/** A labelled pointer arrow above or below a cell. */
export function pointer(id, label, cx, y, { below = false, state = "active" } = {}) {
  const dir = below ? 1 : -1;
  return [
    { k: "edge", id: `${id}-arrow`, x1: cx, y1: y + dir * 34, x2: cx, y2: y + dir * 8, arrow: true, state },
    { k: "text", id: `${id}-label`, x: cx, y: y + dir * 44, text: label, state, variant: "pointer" },
  ];
}

/** Parse a comma or space separated list of numbers. */
export function parseNumbers(text, { min = -999, max = 999, limit = 16 } = {}) {
  const nums = String(text)
    .split(/[\s,]+/)
    .map((s) => s.trim())
    .filter(Boolean)
    .map(Number)
    .filter((n) => Number.isFinite(n))
    .map((n) => Math.max(min, Math.min(max, Math.round(n))));
  return nums.slice(0, limit);
}

/**
 * A small seeded random generator (mulberry32). Visuals must be
 * reproducible: the same inputs always give the same frames.
 *   const r = rng(7); r.uniform(); r.int(1, 6); r.choice(list); r.shuffle(list)
 */
export function rng(seed = 1) {
  let a = (Number(seed) >>> 0) || 0x9e3779b9;
  const next = () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const r = {
    uniform: (lo = 0, hi = 1) => lo + (hi - lo) * next(),
    int: (lo, hi) => lo + Math.floor(next() * (hi - lo + 1)),
    chance: (p) => next() < p,
    normal: (mu = 0, sigma = 1) => {
      const u = Math.max(next(), 1e-12);
      const v = next();
      return mu + sigma * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
    },
    choice: (list) => list[Math.floor(next() * list.length)],
    shuffle: (list) => {
      const out = list.slice();
      for (let i = out.length - 1; i > 0; i--) {
        const j = Math.floor(next() * (i + 1));
        [out[i], out[j]] = [out[j], out[i]];
      }
      return out;
    },
    next,
  };
  return r;
}

/**
 * Axes for a chart. Returns primitives for the axes, ticks and labels, plus
 * scale functions sx(dataX) and sy(dataY) into stage coordinates.
 */
export function plot({ id = "plot", x, y, w, h, xDomain = [0, 1], yDomain = [0, 1], xLabel = "", yLabel = "", ticks = 4, xTicks, yTicks, format = (v) => String(Math.round(v * 100) / 100) }) {
  const [x0, x1] = xDomain;
  const [y0, y1] = yDomain;
  const sx = (v) => x + ((v - x0) / (x1 - x0 || 1)) * w;
  const sy = (v) => y + h - ((v - y0) / (y1 - y0 || 1)) * h;
  const prims = [
    { k: "edge", id: `${id}-xaxis`, x1: x, y1: y + h, x2: x + w, y2: y + h, state: "muted" },
    { k: "edge", id: `${id}-yaxis`, x1: x, y1: y, x2: x, y2: y + h, state: "muted" },
  ];
  const tickList = (lo, hi, n) => Array.from({ length: n + 1 }, (_, i) => lo + ((hi - lo) * i) / n);
  (xTicks || tickList(x0, x1, ticks)).forEach((v, i) => {
    prims.push({ k: "text", id: `${id}-xt${i}`, x: sx(v), y: y + h + 14, text: format(v), size: 11, variant: "muted" });
  });
  (yTicks || tickList(y0, y1, ticks)).forEach((v, i) => {
    prims.push({ k: "text", id: `${id}-yt${i}`, x: x - 6, y: sy(v), text: format(v), size: 11, variant: "muted", anchor: "end" });
  });
  if (xLabel) prims.push({ k: "text", id: `${id}-xl`, x: x + w / 2, y: y + h + 32, text: xLabel, size: 12, variant: "muted" });
  if (yLabel) prims.push({ k: "text", id: `${id}-yl`, x, y: Math.max(y - 12, 8), text: yLabel, size: 12, variant: "muted", anchor: "start" });
  return { prims, sx, sy };
}

/** A bar chart as primitives. values are drawn against max (default: the largest value). */
export function bars({ id = "bars", x, y, w, h, values, labels = [], states = [], max, gap = 8, format = (v) => String(v) }) {
  const top = max ?? Math.max(1e-9, ...values);
  const bw = (w - gap * (values.length - 1)) / Math.max(values.length, 1);
  const prims = [];
  values.forEach((v, i) => {
    const bh = Math.max(0, (v / top) * h);
    const bx = x + i * (bw + gap);
    prims.push({ k: "box", id: `${id}-b${i}`, x: bx, y: y + h - bh, w: bw, h: bh, state: states[i] || "path" });
    prims.push({ k: "text", id: `${id}-v${i}`, x: bx + bw / 2, y: y + h - bh - 9, text: format(v), size: 11, variant: "mono" });
    if (labels[i] != null) prims.push({ k: "text", id: `${id}-l${i}`, x: bx + bw / 2, y: y + h + 13, text: String(labels[i]), size: 11, variant: "muted" });
  });
  return prims;
}

/* ------------------------------------------------------------------ */
/* Frame recorder used by modules                                      */
/* ------------------------------------------------------------------ */

/**
 * Collects frames while an algorithm runs. `draw(extra)` must return the
 * scene for the current algorithm state; call `rec.snap(caption, opts)` at
 * each interesting moment.
 */
export class Recorder {
  constructor(draw) {
    this.draw = draw;
    this.frames = [];
  }
  snap(caption, { line = null, code = null, vars = null, panels = null, ...extra } = {}) {
    this.frames.push({
      scene: this.draw(extra),
      caption,
      line,
      code,
      vars,
      panels,
    });
    return this;
  }
}

/* ------------------------------------------------------------------ */
/* Player                                                              */
/* ------------------------------------------------------------------ */

const SPEEDS = [
  { label: "0.5x", ms: 1800 },
  { label: "1x", ms: 1100 },
  { label: "2x", ms: 600 },
  { label: "4x", ms: 300 },
];

const ICONS = {
  play: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M6 4l10 6-10 6z" fill="currentColor"/></svg>',
  pause: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 4h3.5v12H5zM11.5 4H15v12h-3.5z" fill="currentColor"/></svg>',
  prev: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M5 4h2v12H5zM16 4L8 10l8 6z" fill="currentColor"/></svg>',
  next: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M13 4h2v12h-2zM4 4l8 6-8 6z" fill="currentColor"/></svg>',
  restart: '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 4a6 6 0 1 1-5.6 3.9l1.9.7A4 4 0 1 0 10 6v2.5L6 5l4-3.5z" fill="currentColor"/></svg>',
};

function iconButton(name, label, onClick) {
  const b = el("button", { type: "button", class: `viz-btn viz-btn-${name}`, "aria-label": label, title: label, onclick: onClick });
  b.innerHTML = ICONS[name];
  return b;
}

class Player {
  constructor(root, mod, options) {
    this.root = root;
    this.mod = mod;
    this.options = options;
    this.frames = [];
    this.index = 0;
    this.timer = null;
    this.speed = 1;
    this.state = null;
    this.build();
    this.reset();
  }

  build() {
    const { mod, root, options } = this;
    root.classList.add("viz-ready");
    // layout: "wide" puts the narration and code under the stage instead of
    // beside it, for stages with a lot of detail.
    if (mod.layout === "wide") root.classList.add("viz-wide");
    root.innerHTML = "";
    root.tabIndex = -1;

    const title = options.title || mod.title;
    const head = el("div", { class: "viz-head" }, [
      el("p", { class: "viz-title", text: title }),
      mod.legend !== false ? this.legend(mod.legend) : null,
    ]);

    // Inputs and actions
    this.inputs = {};
    const form = el("form", { class: "viz-inputs", onsubmit: (e) => e.preventDefault() });
    // Fields, like actions, may carry `when: { field: value }` and are shown
    // only while it holds (see updateActions).
    this.fieldWraps = [];
    for (const field of mod.fields || []) {
      const id = `viz-${Math.random().toString(36).slice(2, 9)}`;
      const initial = options.params[field.name] ?? field.value ?? "";
      let input;
      if (field.type === "select") {
        input = el(
          "select",
          { id, name: field.name },
          field.options.map((o) => el("option", { value: o.value, text: o.label, selected: String(o.value) === String(initial) })),
        );
        // A select restarts the visual unless it is marked keep: true (a
        // plain argument for the next action, like "from" or "to"). A kept
        // select may name an `action` to run when it changes.
        // An option may carry `sets: { field: value }` to fill in other
        // inputs with a sensible example for that choice.
        input.addEventListener("change", () => {
          const chosen = field.options.find((o) => String(o.value) === input.value);
          for (const [name, value] of Object.entries(chosen?.sets || {})) {
            if (this.inputs[name]) this.inputs[name].value = value;
            this.rangeShow?.[name]?.();
          }
          if (!field.keep) this.reset();
          else {
            this.updateActions();
            // A kept select with `action` runs that action, e.g. to redraw
            // a panel without losing progress.
            if (field.action) this.act(field.action);
          }
        });
      } else if (field.type === "range") {
        // A slider. With live: true, moving it rebuilds the visual and shows
        // the last frame at once, for "drag and watch" explorables.
        input = el("input", { id, name: field.name, type: "range", min: field.min ?? 0, max: field.max ?? 10, step: field.step ?? 1, value: initial });
        // `format` turns the slider's value into the text shown beside it,
        // e.g. a slider over powers of ten that shows 0.001.
        const shown = (v) => (field.format ? field.format(Number(v)) : String(v));
        const out = el("output", { class: "viz-range-value", for: id, text: shown(initial) });
        // Kept so that a select's `sets` can refresh the number shown.
        this.rangeShow = this.rangeShow || {};
        this.rangeShow[field.name] = () => (out.textContent = shown(input.value));
        input.addEventListener("input", () => {
          out.textContent = shown(input.value);
          if (field.live) this.reset({ last: true });
        });
        input.addEventListener("change", () => {
          if (!field.live && !field.keep) this.reset();
        });
        this.inputs[field.name] = input;
        const wrap = el("label", { class: "viz-field is-range", for: id }, [el("span", { text: field.label }), input, out]);
        this.fieldWraps.push({ field, wrap });
        form.append(wrap);
        continue;
      } else {
        input = el("input", {
          id,
          name: field.name,
          type: field.type === "number" ? "number" : "text",
          value: initial,
          size: field.size || (field.type === "number" ? 4 : 18),
          spellcheck: "false",
          autocomplete: "off",
        });
        input.addEventListener("keydown", (e) => {
          if (e.key === "Enter") {
            e.preventDefault();
            if (field.action) this.act(field.action);
            else this.reset();
          }
        });
      }
      this.inputs[field.name] = input;
      const wrap = el("label", { class: `viz-field${field.type === "number" ? " is-short" : ""}`, for: id }, [el("span", { text: field.label }), input]);
      this.fieldWraps.push({ field, wrap });
      form.append(wrap);
    }

    // Apply `sets` for each select's starting option, unless the page gave
    // that input an explicit value.
    for (const field of mod.fields || []) {
      if (field.type !== "select") continue;
      const chosen = field.options.find((o) => String(o.value) === this.inputs[field.name].value);
      for (const [name, value] of Object.entries(chosen?.sets || {})) {
        if (this.inputs[name] && options.params[name] == null) {
          this.inputs[name].value = value;
          this.rangeShow?.[name]?.();
        }
      }
    }

    const actionBar = el("div", { class: "viz-actions" });
    this.actionButtons = [];
    for (const action of mod.actions || []) {
      const btn = el("button", {
        type: "button",
        class: `viz-action${action.primary ? " is-primary" : ""}`,
        text: action.label,
        onclick: () => this.act(action.id),
      });
      // `when: { field: value }` shows the action only while every named
      // field has that value (a value may also be a list of values).
      this.actionButtons.push({ action, btn });
      actionBar.append(btn);
    }
    if (mod.fields?.length && !mod.actions?.some((a) => a.id === "run" || a.id === "reset")) {
      actionBar.append(el("button", { type: "button", class: "viz-action is-primary", text: mod.runLabel || "Run", onclick: () => this.reset() }));
    }
    if (mod.actions?.length || mod.fields?.length) form.append(actionBar);

    // Stage
    const [w, h] = mod.size || [720, 360];
    this.svg = svg("svg", { viewBox: `0 0 ${w} ${h}`, class: "viz-svg", role: "img", "aria-label": title });
    this.renderer = new SceneRenderer(this.svg);
    if (mod.clickable) {
      // Stage clicks: act("click", state, params, { x, y, target }) with the
      // point in viewBox units and the id of the primitive under it. Every
      // click action must also be reachable from a button or a field.
      this.svg.classList.add("is-clickable");
      this.svg.addEventListener("click", (e) => {
        const pt = this.svg.createSVGPoint();
        pt.x = e.clientX;
        pt.y = e.clientY;
        const m = this.svg.getScreenCTM();
        const p = m ? pt.matrixTransform(m.inverse()) : { x: 0, y: 0 };
        const g = e.target.closest?.("[data-pid]");
        this.act("click", { x: p.x, y: p.y, target: g ? g.dataset.pid : null, shift: e.shiftKey });
      });
    }
    this.stage = el("div", { class: "viz-stage" }, [this.svg]);

    // Narration and code
    this.caption = el("p", { class: "viz-caption", "aria-live": "polite" });
    this.panelBox = el("div", { class: "viz-panels" });
    this.codeBox = el("ol", { class: "viz-code" });
    const side = el("div", { class: "viz-side" }, [
      el("div", { class: "viz-side-block" }, [el("p", { class: "viz-side-label", text: "What's happening" }), this.caption, this.panelBox]),
      mod.code ? el("div", { class: "viz-side-block viz-code-block" }, [el("p", { class: "viz-side-label", text: "Pseudocode" }), this.codeBox]) : null,
    ]);

    // Transport
    this.playBtn = iconButton("play", "Play", () => this.toggle());
    this.scrub = el("input", { type: "range", min: 0, max: 0, value: 0, class: "viz-scrub", "aria-label": "Step" });
    this.scrub.addEventListener("input", () => this.go(Number(this.scrub.value), false));
    this.counter = el("span", { class: "viz-counter" });
    const speed = el(
      "select",
      { class: "viz-speed", "aria-label": "Playback speed" },
      SPEEDS.map((s, i) => el("option", { value: i, text: s.label, selected: i === 1 })),
    );
    speed.addEventListener("change", () => {
      this.speed = Number(speed.value);
      if (this.timer) {
        this.pause();
        this.play();
      }
    });
    const transport = el("div", { class: "viz-transport" }, [
      iconButton("restart", "Back to start", () => {
        this.pause();
        this.go(0);
      }),
      iconButton("prev", "Previous step", () => {
        this.pause();
        this.go(this.index - 1);
      }),
      this.playBtn,
      iconButton("next", "Next step", () => {
        this.pause();
        this.go(this.index + 1);
      }),
      this.scrub,
      this.counter,
      speed,
    ]);

    root.append(head, form.childNodes.length ? form : null, el("div", { class: "viz-body" }, [this.stage, side]), transport);
    // Zoom and pan the stage (toolbar in its top-right corner); see zoom.js.
    zoomSvg({ box: root, stage: this.stage, svg: this.svg, what: "visual" });
    root.addEventListener("keydown", (e) => {
      if (e.target.closest("input, select, textarea")) return;
      if (e.key === "ArrowRight") {
        e.preventDefault();
        this.pause();
        this.go(this.index + 1);
      } else if (e.key === "ArrowLeft") {
        e.preventDefault();
        this.pause();
        this.go(this.index - 1);
      } else if (e.key === " " && e.target === root) {
        e.preventDefault();
        this.toggle();
      }
    });
  }

  legend(custom) {
    const items = custom || [
      ["active", "working on"],
      ["compare", "comparing"],
      ["done", "finished"],
    ];
    return el(
      "ul",
      { class: "viz-legend", "aria-label": "Color key" },
      items.map(([state, label]) => el("li", {}, [el("span", { class: `viz-swatch is-${state}`, "aria-hidden": "true" }), label])),
    );
  }

  params() {
    const out = {};
    for (const [name, input] of Object.entries(this.inputs)) out[name] = input.value;
    return out;
  }

  setFrames(frames, { keepFirst = false } = {}) {
    if (!frames || !frames.length) return;
    this.frames = frames;
    this.scrub.max = String(frames.length - 1);
    this.go(keepFirst ? 0 : 0, true);
  }

  updateActions() {
    const params = this.params();
    for (const { action, btn } of this.actionButtons || []) {
      const ok = Object.entries(action.when || {}).every(([k, v]) => [].concat(v).map(String).includes(String(params[k])));
      btn.hidden = !ok;
    }
    for (const { field, wrap } of this.fieldWraps || []) {
      wrap.hidden = !Object.entries(field.when || {}).every(([k, v]) => [].concat(v).map(String).includes(String(params[k])));
    }
  }

  reset({ last = false } = {}) {
    this.pause();
    this.updateActions();
    let result;
    try {
      result = this.mod.setup(this.params(), this.options);
    } catch (err) {
      this.showError(err);
      return;
    }
    this.state = result.state ?? null;
    this.renderCode(result.code || this.mod.code);
    this.setFrames(result.frames);
    if (last && this.frames.length) this.go(this.frames.length - 1, true);
  }

  act(id, extra) {
    if (id === "run" || id === "reset") return this.reset();
    this.pause();
    let frames;
    try {
      // `frame` is the index of the frame on screen, for actions that act
      // "from here" (like dropping the next message of a recorded run).
      frames = this.mod.act(id, this.state, this.params(), { ...this.options, frame: this.index ?? 0, ...(extra || {}) });
    } catch (err) {
      this.showError(err);
      return;
    }
    if (!frames || !frames.length) return;
    // `frames.set = { field: value }` updates inputs to match what the action
    // did (a click that picks a token also moves the "which token" slider),
    // so the next rebuild keeps the choice.
    for (const [name, value] of Object.entries(frames.set || {})) {
      if (this.inputs[name]) this.inputs[name].value = value;
      this.rangeShow?.[name]?.();
    }
    this.setFrames(frames);
    // An action that redraws the same run (a display toggle) can return
    // frames with `startAt` set: show that frame instead of replaying.
    // `playFrom`: jump to that frame, then play on from there (an action that
    // continues a paused run, such as approving a step).
    if (Number.isInteger(frames.startAt)) this.go(frames.startAt, true);
    else if (Number.isInteger(frames.playFrom)) {
      this.go(frames.playFrom, true);
      if (frames.playFrom < frames.length - 1) this.play();
    } else if (frames.length > 1) this.play();
  }

  showError(err) {
    this.caption.textContent = err && err.userMessage ? err.userMessage : String(err?.message || err);
    this.caption.classList.add("is-error");
    // "user" is an inputError (a plain sentence for the reader); "bug" is a
    // real exception, which the smoke test reports.
    this.caption.dataset.error = err?.userMessage ? "user" : "bug";
    if (!err?.userMessage) console.error(err);
  }

  renderCode(code) {
    this.currentCode = code;
    this.codeName = null; // force a redraw even if the block name is unchanged
    this.codeBox.innerHTML = "";
    if (!code) return;
    const blocks = Array.isArray(code) ? { main: code } : code;
    this.codeBlocks = blocks;
    this.drawCode(Object.keys(blocks)[0]);
  }

  drawCode(name) {
    if (!this.codeBlocks || this.codeName === name) return;
    const lines = this.codeBlocks[name];
    if (!lines) return;
    this.codeName = name;
    this.codeBox.innerHTML = "";
    lines.forEach((line) => {
      const depth = line.match(/^ */)[0].length / 2;
      this.codeBox.append(el("li", { style: `--indent:${depth}` }, [el("code", { text: line.trim() })]));
    });
  }

  go(i, instant = false) {
    if (!this.frames.length) return;
    const next = Math.max(0, Math.min(this.frames.length - 1, i));
    const forward = next === this.index + 1;
    this.index = next;
    const frame = this.frames[next];
    const ms = instant ? 0 : Math.min(SPEEDS[this.speed].ms * 0.6, forward ? 520 : 260);
    this.renderer.render(frame.scene, ms);
    this.caption.classList.remove("is-error");
    delete this.caption.dataset.error;
    this.caption.innerHTML = frame.caption || "";
    this.scrub.value = String(next);
    this.counter.textContent = `${next + 1} / ${this.frames.length}`;

    if (frame.code) this.drawCode(frame.code);
    Array.from(this.codeBox.children).forEach((li, n) => li.classList.toggle("is-current", frame.line === n + 1));

    this.panelBox.innerHTML = "";
    for (const panel of frame.panels || []) {
      const items = panel.items ?? [];
      this.panelBox.append(
        el("div", { class: "viz-panel" }, [
          el("span", { class: "viz-panel-label", text: panel.label }),
          panel.value != null
            ? el("span", { class: `viz-panel-value${panel.state ? ` is-${panel.state}` : ""}`, text: String(panel.value) })
            : el(
                "span",
                { class: "viz-chips" },
                items.length
                  ? items.map((it) => {
                      const obj = typeof it === "object" && it !== null ? it : { text: it };
                      return el("span", { class: `viz-chip${obj.state ? ` is-${obj.state}` : ""}`, text: String(obj.text) });
                    })
                  : el("span", { class: "viz-chip is-empty", text: panel.empty || "empty" }),
              ),
        ]),
      );
    }

    if (next === this.frames.length - 1) this.pause();
  }

  play() {
    if (this.index >= this.frames.length - 1) this.go(0, true);
    this.playBtn.innerHTML = ICONS.pause;
    this.playBtn.setAttribute("aria-label", "Pause");
    this.root.classList.add("is-playing");
    this.timer = setInterval(() => this.go(this.index + 1), SPEEDS[this.speed].ms);
  }

  pause() {
    if (this.timer) clearInterval(this.timer);
    this.timer = null;
    if (this.playBtn) {
      this.playBtn.innerHTML = ICONS.play;
      this.playBtn.setAttribute("aria-label", "Play");
    }
    this.root.classList.remove("is-playing");
  }

  toggle() {
    if (this.timer) this.pause();
    else this.play();
  }
}

/** A friendly error to show in the caption instead of a stack trace. */
export function inputError(message) {
  const err = new Error(message);
  err.userMessage = message;
  return err;
}

/* ------------------------------------------------------------------ */
/* Boot: find every [data-viz] block and load its module on demand.    */
/* ------------------------------------------------------------------ */

function readParams(node) {
  const params = {};
  for (const [k, v] of Object.entries(node.dataset)) {
    if (k === "viz" || k === "title") continue;
    params[k] = v;
  }
  return params;
}

async function mount(node) {
  const name = node.dataset.viz;
  if (!/^[a-z0-9-]+$/.test(name)) return;
  try {
    let mod = (await import(new URL(`./${name}.js`, import.meta.url))).default;
    const params = readParams(node);
    // A module may adapt itself to the page: configure(params) returns parts
    // that replace the module's own (a shorter list of options, say).
    if (mod.configure) mod = { ...mod, ...mod.configure(params) };
    new Player(node, mod, { params, title: node.dataset.title, variant: node.dataset.variant });
  } catch (err) {
    node.classList.add("viz-failed");
    console.error(`Visualization "${name}" failed to load`, err);
  }
}

const observer = "IntersectionObserver" in window
  ? new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          observer.unobserve(entry.target);
          mount(entry.target);
        }
      }
    }, { rootMargin: "400px" })
  : null;

document.querySelectorAll("[data-viz]").forEach((node) => {
  if (observer) observer.observe(node);
  else mount(node);
});
