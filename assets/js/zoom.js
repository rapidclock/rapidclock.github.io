// Zoom and pan for wide visuals.
//
//   zoomHtml(...)  the learning map: an HTML canvas scaled inside a scroller.
//                  Zooms between 30% and 250%, keeps the scrollbars, and
//                  pans by dragging the background.
//   zoomSvg(...)   a visual player's stage: zooms the SVG's viewBox between
//                  100% and 400%, and pans by dragging once zoomed in.
//
// Both get the same toolbar (zoom out, level / reset, zoom in, fit, expand),
// Ctrl or Cmd + scroll wheel (and trackpad pinch) to zoom at the pointer,
// the keys + - 0 while focus is inside, and an "Expand" mode that fills the
// window (Esc closes it). A plain scroll wheel still scrolls the page.

const ICONS = {
  out: '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8h9" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
  in: '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 8h9M8 3.5v9" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
  fit: '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2.5 6V3.5a1 1 0 0 1 1-1H6M10 2.5h2.5a1 1 0 0 1 1 1V6M13.5 10v2.5a1 1 0 0 1-1 1H10M6 13.5H3.5a1 1 0 0 1-1-1V10" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
  expand: '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M9.5 2.5h4v4M13.5 2.5 9 7M6.5 13.5h-4v-4M2.5 13.5 7 9" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  collapse: '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13.5 6.5h-4v-4M9.5 6.5 14 2M2.5 9.5h4v4M6.5 9.5 2 14" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
};

const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
const STEP = 1.25;

function button(icon, label, onClick) {
  const b = document.createElement("button");
  b.type = "button";
  b.title = label;
  b.setAttribute("aria-label", label);
  b.innerHTML = ICONS[icon] || "";
  b.addEventListener("click", onClick);
  return b;
}

// The toolbar. `api` has zoomBy(factor), reset(), fit() (optional),
// toggleExpand() and the current min / max.
function toolbar(api, { what, fit = true }) {
  const bar = document.createElement("div");
  bar.className = "zoom-bar";
  bar.setAttribute("role", "toolbar");
  bar.setAttribute("aria-label", `Zoom the ${what}`);
  const out = button("out", "Zoom out", () => api.zoomBy(1 / STEP));
  const level = button(null, "Reset zoom to 100%", () => api.reset());
  level.className = "zoom-level";
  const inn = button("in", "Zoom in", () => api.zoomBy(STEP));
  const parts = [out, level, inn];
  if (fit) parts.push(button("fit", `Fit the whole ${what} in view`, () => api.fit()));
  const sep = document.createElement("span");
  sep.className = "zoom-sep";
  const expand = button("expand", "Expand to fill the window", () => api.toggleExpand());
  parts.push(sep, expand);
  bar.append(...parts);
  return {
    bar,
    update(k, expanded) {
      level.textContent = `${Math.round(k * 100)}%`;
      out.disabled = k <= api.min + 1e-3;
      inn.disabled = k >= api.max - 1e-3;
      expand.innerHTML = expanded ? ICONS.collapse : ICONS.expand;
      const label = expanded ? "Close the expanded view (Esc)" : "Expand to fill the window";
      expand.title = label;
      expand.setAttribute("aria-label", label);
      expand.setAttribute("aria-pressed", String(expanded));
    },
  };
}

// Expand / collapse `box` over the page. Returns a toggle function.
function expander(box, onChange, focusTarget) {
  let open = false;
  const onKey = (e) => {
    if (e.key === "Escape" && open) {
      e.stopPropagation();
      toggle();
    }
  };
  function toggle() {
    open = !open;
    box.classList.toggle("zoom-expanded", open);
    document.body.classList.toggle("has-zoom-expanded", open);
    if (open) document.addEventListener("keydown", onKey, true);
    else document.removeEventListener("keydown", onKey, true);
    onChange(open);
    if (!open) box.scrollIntoView({ block: "nearest" });
    focusTarget?.focus?.({ preventScroll: true });
  }
  toggle.isOpen = () => open;
  return toggle;
}

// Shared: keys + - 0 when focus is inside `scope` (but not in a form field).
function keys(scope, api) {
  scope.addEventListener("keydown", (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.target.closest("input, select, textarea")) return;
    if (e.key === "+" || e.key === "=") api.zoomBy(STEP);
    else if (e.key === "-" || e.key === "_") api.zoomBy(1 / STEP);
    else if (e.key === "0") api.reset();
    else return;
    e.preventDefault();
  });
}

// Drag to pan with a mouse or pen (touch scrolls natively in the learning
// map; in a zoomed SVG stage touch-action is off so touch drags too).
// A drag that moves more than a few pixels swallows the click that follows,
// so dragging across a link or a clickable stage does not trigger it.
function dragPan(surface, { canPan, onPan, touch = false }) {
  let start = null;
  let moved = false;
  surface.addEventListener("pointerdown", (e) => {
    if (e.button !== 0 || (!touch && e.pointerType === "touch") || !canPan()) return;
    if (e.target.closest("button, input, select, textarea")) return;
    start = { x: e.clientX, y: e.clientY, id: e.pointerId };
    moved = false;
  });
  surface.addEventListener("pointermove", (e) => {
    if (!start || e.pointerId !== start.id) return;
    const dx = e.clientX - start.x;
    const dy = e.clientY - start.y;
    if (!moved && Math.hypot(dx, dy) < 5) return;
    if (!moved) {
      moved = true;
      surface.setPointerCapture?.(e.pointerId);
      surface.classList.add("is-panning");
    }
    onPan(dx, dy);
    start.x = e.clientX;
    start.y = e.clientY;
    e.preventDefault();
  });
  const end = (e) => {
    if (!start || e.pointerId !== start.id) return;
    start = null;
    surface.classList.remove("is-panning");
    if (moved) {
      const swallow = (ev) => {
        ev.stopPropagation();
        ev.preventDefault();
      };
      surface.addEventListener("click", swallow, { capture: true, once: true });
      setTimeout(() => surface.removeEventListener("click", swallow, true), 0);
    }
  };
  surface.addEventListener("pointerup", end);
  surface.addEventListener("pointercancel", end);
  // Links are draggable by default, which would start a native drag instead.
  surface.addEventListener("dragstart", (e) => e.preventDefault());
}

/* ------------------------------------------------------------------ */
/* HTML canvas inside a scroller (the learning map)                    */
/* ------------------------------------------------------------------ */

export function zoomHtml({ box, scroller, canvas, width, height, toolbarHost, storageKey, what = "map" }) {
  const sizer = document.createElement("div");
  sizer.className = "learning-map-sizer";
  canvas.replaceWith(sizer);
  sizer.append(canvas);

  let k = 1;
  let expanded = false;
  const api = { min: 0.3, max: 2.5 };
  const ui = toolbar(api, { what });
  toolbarHost.append(ui.bar);

  const apply = () => {
    canvas.style.transform = k === 1 ? "" : `scale(${k})`;
    sizer.style.width = `${width * k}px`;
    sizer.style.height = `${height * k}px`;
    ui.update(k, expanded);
  };

  // Zoom so that the point under (clientX, clientY), or the middle of the
  // view, stays where it is.
  const setZoom = (next, at) => {
    next = clamp(next, api.min, api.max);
    if (Math.abs(next - k) < 1e-4) return;
    const r = sizer.getBoundingClientRect();
    const v = scroller.getBoundingClientRect();
    const ax = at ? at.x : v.left + scroller.clientWidth / 2;
    const ay = at ? at.y : v.top + scroller.clientHeight / 2;
    const px = (ax - r.left) / k;
    const py = (ay - r.top) / k;
    const old = k;
    k = next;
    apply();
    scroller.scrollLeft += px * (k - old);
    scroller.scrollTop += py * (k - old);
    if (storageKey) localStorage.setItem(storageKey, String(Math.round(k * 100) / 100));
  };

  api.zoomBy = (f) => setZoom(k * f);
  api.reset = () => setZoom(1);
  api.fit = () => {
    const cs = getComputedStyle(scroller);
    const padX = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight);
    const padY = parseFloat(cs.paddingTop) + parseFloat(cs.paddingBottom);
    const fw = (scroller.clientWidth - padX) / width;
    const fh = (scroller.clientHeight - padY) / height;
    setZoom(Math.min(1, fw, fh));
    scroller.scrollLeft = 0;
    scroller.scrollTop = 0;
  };
  // The canvas changed its own size (before zoom).
  api.resize = (w, h) => {
    width = w;
    height = h;
    apply();
  };
  api.toggleExpand = expander(
    box,
    (open) => {
      expanded = open;
      ui.update(k, expanded);
    },
    scroller,
  );

  scroller.addEventListener(
    "wheel",
    (e) => {
      if (!(e.ctrlKey || e.metaKey)) return;
      e.preventDefault();
      setZoom(k * Math.exp(-e.deltaY * 0.0025), { x: e.clientX, y: e.clientY });
    },
    { passive: false },
  );
  scroller.classList.add("is-pannable");
  dragPan(scroller, {
    canPan: () => scroller.scrollWidth > scroller.clientWidth || scroller.scrollHeight > scroller.clientHeight,
    onPan: (dx, dy) => {
      scroller.scrollLeft -= dx;
      scroller.scrollTop -= dy;
    },
  });
  keys(box, api);

  const saved = storageKey ? parseFloat(localStorage.getItem(storageKey)) : NaN;
  if (Number.isFinite(saved)) k = clamp(saved, api.min, api.max);
  apply();
  return api;
}

/* ------------------------------------------------------------------ */
/* SVG viewBox (visual player stages)                                  */
/* ------------------------------------------------------------------ */

export function zoomSvg({ box, stage, svg, what = "picture" }) {
  const vb = svg.viewBox.baseVal;
  if (!vb || !vb.width || !vb.height) return null;
  const W = vb.width;
  const H = vb.height;
  const X0 = vb.x;
  const Y0 = vb.y;
  let k = 1;
  let cx = X0 + W / 2;
  let cy = Y0 + H / 2;
  let expanded = false;
  const api = { min: 1, max: 4 };
  const ui = toolbar(api, { what, fit: false });
  stage.append(ui.bar);

  const apply = () => {
    const w = W / k;
    const h = H / k;
    cx = clamp(cx, X0 + w / 2, X0 + W - w / 2);
    cy = clamp(cy, Y0 + h / 2, Y0 + H - h / 2);
    svg.setAttribute("viewBox", `${cx - w / 2} ${cy - h / 2} ${w} ${h}`);
    stage.classList.toggle("is-zoomed", k > 1);
    stage.classList.toggle("is-pannable", k > 1);
    ui.update(k, expanded);
  };

  // Point (clientX, clientY) in viewBox units.
  const toSvg = (x, y) => {
    const m = svg.getScreenCTM();
    if (!m) return { x: cx, y: cy };
    const p = svg.createSVGPoint();
    p.x = x;
    p.y = y;
    return p.matrixTransform(m.inverse());
  };

  const setZoom = (next, at) => {
    next = clamp(next, api.min, api.max);
    if (Math.abs(next - k) < 1e-4) return;
    if (at) {
      // Keep the point under the pointer fixed.
      const p = toSvg(at.x, at.y);
      cx = p.x + (cx - p.x) * (k / next);
      cy = p.y + (cy - p.y) * (k / next);
    }
    k = next;
    apply();
  };

  api.zoomBy = (f) => setZoom(k * f);
  api.reset = () => {
    k = 1;
    cx = X0 + W / 2;
    cy = Y0 + H / 2;
    apply();
  };
  api.toggleExpand = expander(
    box,
    (open) => {
      expanded = open;
      ui.update(k, expanded);
    },
    box,
  );

  stage.addEventListener(
    "wheel",
    (e) => {
      if (!(e.ctrlKey || e.metaKey)) return;
      e.preventDefault();
      setZoom(k * Math.exp(-e.deltaY * 0.0025), { x: e.clientX, y: e.clientY });
    },
    { passive: false },
  );
  dragPan(svg, {
    touch: true,
    canPan: () => k > 1,
    onPan: (dx, dy) => {
      const r = svg.getBoundingClientRect();
      // With preserveAspectRatio "meet", one screen pixel is the larger of
      // the two ratios in viewBox units.
      const s = Math.max(W / k / r.width, H / k / r.height);
      cx -= dx * s;
      cy -= dy * s;
      apply();
    },
  });
  keys(box, api);
  apply();
  return api;
}
