// The learning map: every page of a track as a card in its section's column,
// with a line from each page it builds on. Hover or focus a card to light up
// everything it depends on. Pick a route to see it as a numbered trail.
// Data comes from _includes/learning-map.html (built from the navigation,
// each page's prereqs and _data/tracks/<track>.yml).
import { visited } from "./track.js";
import { zoomHtml } from "./zoom.js";

// The cards sit on a CSS grid. A row is as tall as its longest title needs, and
// every card fills its row, so rows line up across the columns. Row sizes are in
// site.css; the lines are drawn from wherever the browser put the cards.
const CARD_W = 200;
const GAP_X = 46;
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
    n.prereqs = n.prereqs.filter((u) => byUrl.has(u));
  });
  const width = data.columns.length * (CARD_W + GAP_X) - GAP_X;
  const seen = visited();
  const ready = (n) => !seen.has(n.url) && n.prereqs.every((u) => seen.has(u));

  // Cards are links in DOM order: section, then row. A route through all pages
  // takes the same order.
  const sorted = nodes.slice().sort((a, b) => colIndex.get(a.column) - colIndex.get(b.column) || a.row - b.row);

  // Route picker
  const routes = data.routes.map((r) => ({ ...r, pages: r.pages === "all" ? sorted.map((n) => n.url) : r.pages }));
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
  canvas.style.gridTemplateColumns = `repeat(${data.columns.length}, ${CARD_W}px)`;
  canvas.style.columnGap = `${GAP_X}px`;
  const svg = document.createElementNS(SVG_NS, "svg");
  svg.setAttribute("aria-hidden", "true");
  svg.classList.add("learning-map-edges");
  canvas.append(svg);

  data.columns.forEach((c, i) => {
    const head = h("p", { class: "learning-map-col" }, c.title);
    head.style.gridArea = `1 / ${i + 1}`;
    canvas.append(head);
  });

  const edges = [];
  nodes.forEach((n) => {
    for (const u of n.prereqs) {
      const p = byUrl.get(u);
      const path = document.createElementNS(SVG_NS, "path");
      svg.append(path);
      edges.push({ from: p, to: n, path });
    }
  });

  const trail = document.createElementNS(SVG_NS, "path");
  trail.classList.add("learning-map-trail");
  svg.append(trail);

  sorted.forEach((n) => {
    const state = seen.has(n.url) ? "visited" : ready(n) ? "ready" : "";
    const a = h("a", { class: `lm-node${state ? ` is-${state}` : ""}`, href: n.url });
    a.style.gridArea = `${n.row + 2} / ${colIndex.get(n.column) + 1}`;
    a.append(h("span", { class: "lm-node-title" }, n.short || n.title));
    a.append(h("span", { class: "lm-node-meta" }, [n.time, state === "visited" ? "read" : state === "ready" ? "ready" : ""].filter(Boolean).join(" · ")));
    n.badge = h("span", { class: "lm-node-step", "aria-hidden": "true" });
    a.append(n.badge);
    n.sr = h("span", { class: "visually-hidden" });
    a.append(n.sr);
    n.el = a;
    canvas.append(a);
  });

  // Lines, from the measured place of each card (x and mid are its left edge
  // and its middle, in canvas pixels, whatever the zoom).
  const drawEdges = () => {
    nodes.forEach((n) => {
      n.x = n.el.offsetLeft;
      n.mid = n.el.offsetTop + n.el.offsetHeight / 2;
    });
    edges.forEach(({ from: p, to: n, path }) => {
      const y1 = p.mid;
      const y2 = n.mid;
      let d;
      if (p.column === n.column) {
        d = `M${n.x},${y1} C${n.x - 22},${y1} ${n.x - 22},${y2} ${n.x},${y2}`;
      } else {
        const x1 = p.x + CARD_W;
        const x2 = n.x;
        const bend = Math.max(24, (x2 - x1) / 2);
        d = x2 > x1 ? `M${x1},${y1} C${x1 + bend},${y1} ${x2 - bend},${y2} ${x2},${y2}` : `M${p.x},${y1} C${p.x - 30},${y1} ${x2 + CARD_W + 30},${y2} ${x2 + CARD_W},${y2}`;
      }
      path.setAttribute("d", d);
    });
  };
  const drawTrail = () => {
    const r = routes.find((x) => x.id === select.value);
    const pts = r ? r.pages.map((u) => byUrl.get(u)).filter(Boolean) : [];
    trail.setAttribute("d", pts.length ? `M${pts.map((n) => `${n.x + CARD_W / 2},${n.mid}`).join(" L")}` : "");
  };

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
    const count = r ? `${r.pages.length} pages` : "";
    blurb.textContent = !r ? "Hover or focus a page to see everything it builds on." : r.blurb?.includes(count) ? r.blurb : `${r.blurb || ""} ${count}.`.trim();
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
    drawTrail();
  };
  // A link can pick the route (?route=gpt). It then leaves the address, so that
  // a reload keeps whatever the reader picks next.
  const asked = new URLSearchParams(location.search).get("route");
  const wanted = [asked, localStorage.getItem(key)].find((v) => routes.some((r) => r.id === v));
  select.value = wanted || "";
  if (asked) history.replaceState(null, "", location.pathname + location.hash);
  select.addEventListener("change", applyRoute);

  scroller.append(canvas);
  root.querySelector(".learning-map-fallback").hidden = true;
  const toolbar = h("div", { class: "learning-map-toolbar" });
  toolbar.append(legend);
  root.append(controls, toolbar, scroller);
  drawEdges();
  applyRoute();
  // Zoom, pan and expand (see zoom.js). The zoom level is remembered per track.
  const zoom = zoomHtml({ box: root, scroller, canvas, width, height: canvas.offsetHeight, toolbarHost: toolbar, storageKey: `cs_map_zoom_${data.id}` });
  root.classList.add("is-ready");
  // Titles can rewrap after this, most often when the web font arrives.
  const observer = new ResizeObserver(() => {
    drawEdges();
    drawTrail();
    zoom.resize(width, canvas.offsetHeight);
  });
  nodes.forEach((n) => observer.observe(n.el));
}

document.querySelectorAll(".learning-map").forEach((root) => {
  try {
    build(root);
  } catch (err) {
    console.error("Learning map failed", err);
  }
});
