// The learning map: every page of a track as a card in its section's column,
// with a line from each page it builds on. Hover or focus a card to light up
// everything it depends on. Pick a route to see it as a numbered trail.
// Data comes from _includes/learning-map.html (built from the navigation,
// each page's prereqs and _data/tracks/<track>.yml).
import { visited } from "./track.js";
import { zoomHtml } from "./zoom.js";

const CARD_W = 168;
const CARD_H = 52;
const GAP_X = 46;
const GAP_Y = 14;
const HEAD_H = 46;
const SVG_NS = "http://www.w3.org/2000/svg";

function h(tag, attrs = {}, text) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === "class") n.className = v;
    else n.setAttribute(k, v === true ? "" : v);
  }
  if (text != null) n.textContent = text;
  return n;
}

function build(root) {
  const data = JSON.parse(root.querySelector(".learning-map-data").textContent);
  const colIndex = new Map(data.columns.map((c, i) => [c.id, i]));
  const nodes = data.nodes.filter((n) => colIndex.has(n.column));
  const byUrl = new Map(nodes.map((n) => [n.url, n]));
  nodes.forEach((n) => {
    n.x = colIndex.get(n.column) * (CARD_W + GAP_X);
    n.y = HEAD_H + n.row * (CARD_H + GAP_Y);
    n.prereqs = n.prereqs.filter((u) => byUrl.has(u));
  });
  const width = data.columns.length * (CARD_W + GAP_X) - GAP_X;
  const height = HEAD_H + Math.max(...nodes.map((n) => n.row + 1)) * (CARD_H + GAP_Y);
  const seen = visited();
  const ready = (n) => !seen.has(n.url) && n.prereqs.every((u) => seen.has(u));

  // Route picker
  const routes = data.routes.map((r) => ({ ...r, pages: r.pages === "all" ? nodes.map((n) => n.url) : r.pages }));
  const key = `cs_route_${data.id}`;
  const controls = h("div", { class: "learning-map-controls" });
  const id = `lm-route-${data.id}`;
  const select = h("select", { id });
  select.append(h("option", { value: "" }, "No route: show the whole map"));
  routes.forEach((r) => select.append(h("option", { value: r.id }, r.title)));
  const blurb = h("p", { class: "learning-map-blurb", "aria-live": "polite" });
  controls.append(h("label", { for: id }, "Route"), select, blurb);
  const legend = h("p", { class: "learning-map-legend" });
  legend.innerHTML = '<span class="lm-key is-visited"></span> read <span class="lm-key is-ready"></span> ready to read (everything it builds on is read) <span class="lm-key"></span> not yet';

  const scroller = h("div", { class: "learning-map-scroll" });
  const canvas = h("div", { class: "learning-map-canvas" });
  canvas.style.width = `${width}px`;
  canvas.style.height = `${height}px`;
  const svg = document.createElementNS(SVG_NS, "svg");
  svg.setAttribute("width", width);
  svg.setAttribute("height", height);
  svg.setAttribute("aria-hidden", "true");
  svg.classList.add("learning-map-edges");
  canvas.append(svg);

  data.columns.forEach((c, i) => {
    const head = h("p", { class: "learning-map-col" }, c.title);
    head.style.left = `${i * (CARD_W + GAP_X)}px`;
    head.style.width = `${CARD_W}px`;
    canvas.append(head);
  });

  const edges = [];
  nodes.forEach((n) => {
    for (const u of n.prereqs) {
      const p = byUrl.get(u);
      const path = document.createElementNS(SVG_NS, "path");
      let d;
      if (p.column === n.column) {
        const x = n.x;
        const y1 = p.y + CARD_H / 2;
        const y2 = n.y + CARD_H / 2;
        d = `M${x},${y1} C${x - 22},${y1} ${x - 22},${y2} ${x},${y2}`;
      } else {
        const x1 = p.x + CARD_W;
        const y1 = p.y + CARD_H / 2;
        const x2 = n.x;
        const y2 = n.y + CARD_H / 2;
        const mid = Math.max(24, (x2 - x1) / 2);
        d = x2 > x1 ? `M${x1},${y1} C${x1 + mid},${y1} ${x2 - mid},${y2} ${x2},${y2}` : `M${p.x},${y1} C${p.x - 30},${y1} ${x2 + CARD_W + 30},${y2} ${x2 + CARD_W},${y2}`;
      }
      path.setAttribute("d", d);
      svg.append(path);
      edges.push({ from: p, to: n, path });
    }
  });

  const trail = document.createElementNS(SVG_NS, "path");
  trail.classList.add("learning-map-trail");
  svg.append(trail);

  // Cards are links in DOM order: section, then row.
  const sorted = nodes.slice().sort((a, b) => colIndex.get(a.column) - colIndex.get(b.column) || a.row - b.row);
  sorted.forEach((n) => {
    const state = seen.has(n.url) ? "visited" : ready(n) ? "ready" : "";
    const a = h("a", { class: `lm-node${state ? ` is-${state}` : ""}`, href: n.url });
    a.style.left = `${n.x}px`;
    a.style.top = `${n.y}px`;
    a.style.width = `${CARD_W}px`;
    a.style.height = `${CARD_H}px`;
    a.append(h("span", { class: "lm-node-title" }, n.short || n.title));
    a.append(h("span", { class: "lm-node-meta" }, [n.time, state === "visited" ? "read" : state === "ready" ? "ready" : ""].filter(Boolean).join(" · ")));
    n.badge = h("span", { class: "lm-node-step", "aria-hidden": "true" });
    a.append(n.badge);
    n.sr = h("span", { class: "visually-hidden" });
    a.append(n.sr);
    n.el = a;
    canvas.append(a);
  });

  const ancestors = (n, acc = new Set()) => {
    for (const u of n.prereqs) {
      if (!acc.has(u)) {
        acc.add(u);
        ancestors(byUrl.get(u), acc);
      }
    }
    return acc;
  };
  const highlight = (n) => {
    const anc = n ? ancestors(n) : new Set();
    canvas.classList.toggle("is-focusing", !!n);
    nodes.forEach((m) => {
      m.el.classList.toggle("is-focus", m === n);
      m.el.classList.toggle("is-ancestor", anc.has(m.url));
      m.el.classList.toggle("is-unlocked", !!n && m.prereqs.includes(n.url));
    });
    edges.forEach((e) => {
      e.path.classList.toggle("is-ancestor", !!n && (e.to === n || anc.has(e.to.url)) && anc.has(e.from.url));
      e.path.classList.toggle("is-unlocked", !!n && e.from === n);
    });
  };
  nodes.forEach((n) => {
    n.el.addEventListener("mouseenter", () => highlight(n));
    n.el.addEventListener("focus", () => highlight(n));
    n.el.addEventListener("mouseleave", () => highlight(null));
    n.el.addEventListener("blur", () => highlight(null));
  });

  const applyRoute = () => {
    const r = routes.find((x) => x.id === select.value);
    if (r) localStorage.setItem(key, r.id);
    else localStorage.removeItem(key);
    blurb.textContent = r ? `${r.blurb} ${r.pages.length} pages.`.replace(/\.\s*\./, ".").trim() : "Hover or focus a page to see everything it builds on.";
    canvas.classList.toggle("has-route", !!r);
    const onRoute = new Set(r ? r.pages : []);
    const needed = new Set();
    if (r) r.pages.forEach((u) => byUrl.get(u)?.prereqs.forEach((p) => !onRoute.has(p) && needed.add(p)));
    nodes.forEach((n) => {
      const step = r ? r.pages.indexOf(n.url) : -1;
      n.el.classList.toggle("is-on-route", step >= 0);
      n.el.classList.toggle("is-read-first", needed.has(n.url));
      n.badge.textContent = step >= 0 ? String(step + 1) : needed.has(n.url) ? "read first" : "";
      n.sr.textContent = step >= 0 ? ` (route step ${step + 1} of ${r.pages.length})` : needed.has(n.url) ? " (not on this route, but a later step builds on it)" : "";
    });
    const pts = r ? r.pages.map((u) => byUrl.get(u)).filter(Boolean) : [];
    trail.setAttribute("d", pts.length ? `M${pts.map((n) => `${n.x + CARD_W / 2},${n.y + CARD_H / 2}`).join(" L")}` : "");
  };
  select.value = routes.some((r) => r.id === localStorage.getItem(key)) ? localStorage.getItem(key) : "";
  select.addEventListener("change", applyRoute);
  applyRoute();

  scroller.append(canvas);
  root.querySelector(".learning-map-fallback").hidden = true;
  const toolbar = h("div", { class: "learning-map-toolbar" });
  toolbar.append(legend);
  root.append(controls, toolbar, scroller);
  // Zoom, pan and expand (see zoom.js). The zoom level is remembered per track.
  zoomHtml({ box: root, scroller, canvas, width, height, toolbarHost: toolbar, storageKey: `cs_map_zoom_${data.id}` });
  root.classList.add("is-ready");
}

document.querySelectorAll(".learning-map").forEach((root) => {
  try {
    build(root);
  } catch (err) {
    console.error("Learning map failed", err);
  }
});
