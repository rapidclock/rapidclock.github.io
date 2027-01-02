// Linear regression with one feature. Each residual is drawn as a square
// whose side is the vertical miss, so the sum of squared errors is visible
// as total shaded area. Fit by hand with the sliders, by gradient descent,
// or jump to the exact least-squares line. Click the plot to add points.
import { Recorder, plot, rng } from "./engine.js";
import { fmt, mean, num } from "./ml-common.js";

const PX = { x: 40, y: 16, w: 300, h: 260 };
const DOM = [0, 10];

function presetPoints(name) {
  const r = rng(7);
  const xs = [0.8, 1.6, 2.5, 3.1, 4.0, 4.9, 5.6, 6.6, 7.4, 8.3, 9.2];
  const noisy = name === "noisy" ? 1.4 : 0.35;
  let pts = xs.map((x) => [x, 0.75 * x + 1.5 + r.normal(0, noisy)]);
  if (name === "outlier") pts.push([8.8, 0.8]);
  if (name === "curved") pts = xs.map((x) => [x, 0.2 * (x - 3.5) ** 2 + 1.5 + r.normal(0, 0.25)]);
  return pts.map(([x, y]) => [Math.round(x * 10) / 10, Math.round(Math.max(0.2, Math.min(9.8, y)) * 10) / 10]);
}

// The points survive slider moves; choosing a preset starts again from it.
let world = { preset: null, pts: [] };
function points(preset) {
  if (world.preset !== preset) world = { preset, pts: presetPoints(preset) };
  return world.pts;
}

const mse = (pts, m, c) => mean(pts.map(([x, y]) => (y - (m * x + c)) ** 2));

function exactFit(pts) {
  const mx = mean(pts.map((p) => p[0]));
  const my = mean(pts.map((p) => p[1]));
  let sxy = 0;
  let sxx = 0;
  for (const [x, y] of pts) {
    sxy += (x - mx) * (y - my);
    sxx += (x - mx) ** 2;
  }
  const m = sxx > 1e-9 ? sxy / sxx : 0;
  return [m, my - m * mx];
}

function scene(pts, m, c, extra = []) {
  const P = plot({ x: PX.x, y: PX.y, w: PX.w, h: PX.h, xDomain: DOM, yDomain: DOM, xLabel: "feature x", yLabel: "target y", ticks: 5 });
  const out = [...P.prims];
  const ppu = PX.h / (DOM[1] - DOM[0]);
  pts.forEach(([x, y], i) => {
    const pred = m * x + c;
    const side = Math.min(Math.abs(y - pred), 12) * ppu;
    const px = P.sx(x);
    const top = P.sy(Math.max(y, pred));
    // Draw the square to the left when it would leave the plot on the right.
    const dir = px + side > PX.x + PX.w + 30 ? -1 : 1;
    const x2 = px + dir * side;
    out.push({ k: "path", id: `sq${i}`, points: [[px, top], [x2, top], [x2, top + side], [px, top + side]], closed: true, fill: true, state: "compare", width: 1 });
  });
  // The line, clipped to the plot square.
  const ends = [];
  for (const x of [DOM[0], DOM[1]]) ends.push([x, m * x + c]);
  if (Math.abs(m) > 1e-9) {
    for (const yb of [DOM[0], DOM[1]]) {
      const x = (yb - c) / m;
      if (x > DOM[0] && x < DOM[1]) ends.push([x, yb]);
    }
  }
  const inside = ends.filter(([, y]) => y >= DOM[0] - 1e-9 && y <= DOM[1] + 1e-9).sort((a, b) => a[0] - b[0]);
  if (inside.length >= 2) {
    const a = inside[0];
    const b = inside[inside.length - 1];
    out.push({ k: "path", id: "line", points: [[P.sx(a[0]), P.sy(a[1])], [P.sx(b[0]), P.sy(b[1])]], state: "path", width: 3 });
  }
  pts.forEach(([x, y], i) => out.push({ k: "dot", id: `p${i}`, x: P.sx(x), y: P.sy(y), r: 5, state: "active" }));
  return out.concat(extra);
}

function lossBars(mine, best) {
  const top = Math.max(mine, best, 1e-6);
  const H = 180;
  const base = 246;
  const prims = [{ k: "text", id: "bt", x: 500, y: 24, text: "mean squared error", size: 13, state: "muted" }];
  [["shown line", mine, "compare", 430], ["best line", best, "done", 530]].forEach(([label, v, state, x], i) => {
    const h = Math.max(2, (v / top) * H);
    prims.push({ k: "path", id: `bar${i}`, points: [[x, base - h], [x + 70, base - h], [x + 70, base], [x, base]], closed: true, fill: true, state });
    prims.push({ k: "text", id: `bv${i}`, x: x + 35, y: base - h - 8, text: fmt(v, 3), size: 13, variant: "mono", state });
    prims.push({ k: "text", id: `bl${i}`, x: x + 35, y: base + 20, text: label, size: 13 });
  });
  return prims;
}

function pattern(pts, m, c) {
  // Sign of the residuals in the left third, middle and right third.
  const xs = pts.map((p) => p[0]).sort((a, b) => a - b);
  const lo = xs[Math.floor(xs.length / 3)];
  const hi = xs[Math.floor((2 * xs.length) / 3)];
  const avg = (f) => mean(pts.filter(([x]) => f(x)).map(([x, y]) => y - (m * x + c)));
  return [avg((x) => x < lo), avg((x) => x >= lo && x <= hi), avg((x) => x > hi)];
}

export default {
  title: "Fitting a line",
  size: [640, 320],
  layout: "wide",
  legend: [["active", "data point"], ["path", "the line"], ["compare", "squared miss"]],
  code: ["prediction = slope × x + intercept", "miss = y − prediction", "loss = mean(miss²)", "slope −= lr × ∂loss/∂slope", "intercept −= lr × ∂loss/∂intercept"],
  clickable: true,
  fields: [
    { name: "preset", label: "Data", type: "select", value: "clean", options: [{ value: "clean", label: "Clean line" }, { value: "noisy", label: "Noisy" }, { value: "outlier", label: "One outlier" }, { value: "curved", label: "Curved" }] },
    { name: "slope", label: "slope", type: "range", min: -1, max: 2, step: 0.05, value: 0.3, live: true },
    { name: "intercept", label: "intercept", type: "range", min: -2, max: 8, step: 0.1, value: 3, live: true },
  ],
  actions: [
    { id: "gd", label: "Fit by gradient descent" },
    { id: "exact", label: "Jump to exact fit" },
    { id: "undo", label: "Remove last point" },
  ],
  setup(params) {
    const pts = points(params.preset || "clean");
    const m = num(params.slope, 0.3, -1, 2);
    const c = num(params.intercept, 3, -2, 8);
    const best = exactFit(pts);
    const mine = mse(pts, m, c);
    const low = mse(pts, best[0], best[1]);
    const rec = new Recorder(() => scene(pts, m, c, lossBars(mine, low)));
    let cap = `Your line misses by a total shaded area of ${fmt(mine * pts.length, 1)}, a mean squared error of ${fmt(mine, 3)}. The best possible line scores ${fmt(low, 3)}.`;
    if (pts.length < 2) cap = "Click the plot to add at least two points.";
    else if (mine - low < 0.02) cap = `Within ${fmt(mine - low, 3)} of the best line: you are almost at the bottom of the bowl. See whether one more nudge still shrinks the red area.`;
    rec.snap(cap, { line: 3, panels: [{ label: "mean squared error", value: fmt(mine, 3) }, { label: "slope", value: fmt(m, 2) }, { label: "intercept", value: fmt(c, 2) }, { label: "points", value: pts.length }] });
    return { state: null, frames: rec.frames };
  },
  act(id, state, params, opts) {
    const preset = params.preset || "clean";
    const pts = points(preset);
    if (id === "click") {
      const x = DOM[0] + ((opts.x - PX.x) / PX.w) * (DOM[1] - DOM[0]);
      const y = DOM[1] - ((opts.y - PX.y) / PX.h) * (DOM[1] - DOM[0]);
      if (x < DOM[0] || x > DOM[1] || y < DOM[0] || y > DOM[1]) return null;
      if (pts.length >= 30) return null;
      pts.push([Math.round(x * 10) / 10, Math.round(y * 10) / 10]);
      return this.setup(params).frames;
    }
    if (id === "undo") {
      if (pts.length) pts.pop();
      return this.setup(params).frames;
    }
    if (pts.length < 2) return this.setup(params).frames;
    const best = exactFit(pts);
    const low = mse(pts, best[0], best[1]);
    if (id === "exact") {
      const rec = new Recorder(() => scene(pts, best[0], best[1], lossBars(low, low)));
      const [l, mid, r] = pattern(pts, best[0], best[1]);
      let cap = `The exact least-squares line: slope ${fmt(best[0], 3)}, intercept ${fmt(best[1], 3)}, mean squared error ${fmt(low, 3)}. No other line has less red area.`;
      if (pts.some(([x, y]) => x === 8.8 && y === 0.8)) cap += " The single point at the bottom right drags the whole line down: its square is huge, so the fit bends to shrink it.";
      else if (Math.sign(l) === Math.sign(r) && Math.sign(mid) !== Math.sign(l) && Math.abs(mid) > 0.3) cap += " But look at the misses: above the line at both ends, below it in the middle. That pattern says a straight line is the wrong shape for this data.";
      rec.snap(cap, { line: 3, panels: [{ label: "mean squared error", value: fmt(low, 3) }, { label: "slope", value: fmt(best[0], 3) }, { label: "intercept", value: fmt(best[1], 3) }, { label: "points", value: pts.length }] });
      return rec.frames;
    }
    if (id !== "gd") return null;
    // Gradient descent from the line the sliders describe.
    const lr = Math.min(0.02, 0.9 / (1 + mean(pts.map(([x]) => x * x)))); // small enough for any points: the loss cannot grow
    const STEPS = 3000;
    let m = num(params.slope, 0.3, -1, 2);
    let c = num(params.intercept, 3, -2, 8);
    const hist = [[m, c, mse(pts, m, c)]];
    for (let t = 0; t < STEPS; t++) {
      let gm = 0;
      let gc = 0;
      for (const [x, y] of pts) {
        const e = m * x + c - y;
        gm += (2 / pts.length) * e * x;
        gc += (2 / pts.length) * e;
      }
      m -= lr * gm;
      c -= lr * gc;
      hist.push([m, c, mse(pts, m, c)]);
    }
    // Show steps on a roughly logarithmic schedule: the early steps change a lot.
    const show = [0, 1, 2, 3, 4, 6, 8, 12, 16, 25, 40, 60, 100, 150, 250, 400, 600, 1000, 1500, 2200, 3000];
    const lossTop = Math.log10(Math.max(hist[0][2], low * 1.01, 1e-3));
    const L = plot({ id: "lc", x: 420, y: 16, w: 200, h: 230, xDomain: [0, Math.log10(STEPS + 1)], yDomain: [Math.log10(Math.max(low, 1e-3)) - 0.2, lossTop + 0.2], xLabel: "step (log scale)", yLabel: "loss (log scale)", xTicks: [0, 1, 2, 3], yTicks: [], format: (v) => String(10 ** Math.round(v)) });
    const curve = (k) => {
      const ptsC = show.filter((s) => s <= k).map((s) => [L.sx(Math.log10(s + 1)), L.sy(Math.log10(Math.max(hist[s][2], 1e-3)))]);
      while (ptsC.length < show.length) ptsC.push(ptsC[ptsC.length - 1]);
      return ptsC;
    };
    const rec = new Recorder(({ k }) => scene(pts, hist[k][0], hist[k][1], [...L.prims, { k: "path", id: "loss", points: curve(k), state: "compare" }, { k: "edge", id: "floor", x1: L.sx(0), y1: L.sy(Math.log10(Math.max(low, 1e-3))), x2: L.sx(Math.log10(STEPS + 1)), y2: L.sy(Math.log10(Math.max(low, 1e-3))), state: "done", dashed: true }]));
    show.forEach((k, i) => {
      const [sm, sc, l] = hist[k];
      let cap;
      if (k === 0) cap = `Start from your line: slope ${fmt(sm, 2)}, intercept ${fmt(sc, 2)}, loss ${fmt(l, 3)}. Each step nudges both dials downhill on the loss. The dashed line is the best possible loss.`;
      else if (i < 6) cap = `Step ${k}: the slope moves fast, because x runs up to 10 and so the loss is steep in the slope direction. Loss ${fmt(l, 3)}.`;
      else if (l - low > 0.01) cap = `Step ${k}: the slope is nearly right, but the intercept is still creeping (now ${fmt(sc, 2)}; best ${fmt(best[1], 2)}). The loss is shallow in that direction, so the steps are small. Centring x would fix this; see Preparing Data.`;
      else cap = `Step ${k}: slope ${fmt(sm, 3)}, intercept ${fmt(sc, 3)}, loss ${fmt(l, 3)}. Gradient descent has found the same line as the exact formula.`;
      rec.snap(cap, { k, line: i === 0 ? 1 : i % 2 ? 4 : 5, panels: [{ label: "step", value: k }, { label: "mean squared error", value: fmt(l, 3) }, { label: "slope", value: fmt(sm, 3) }, { label: "intercept", value: fmt(sc, 3) }] });
    });
    return rec.frames;
  },
};
