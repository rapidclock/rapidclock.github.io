// Support vector machines. A small SMO solver finds the widest street for
// the chosen kernel and C; the boundary and both kerbs are the contours
// f = 0 and f = ±1, the support vectors are ringed, and clicking a point
// removes it, which only matters if it was a support vector.
import { Recorder, plot, rng } from "./engine.js";
import { contours, fmt, num } from "./ml-common.js";

const AREA = { x: 36, y: 16, size: 270 };
const DOM = [-3, 3];
const N = 30;

function presetPoints(name) {
  const r = rng(5);
  const pts = [];
  if (name === "ring") {
    for (let i = 0; i < 14; i++) pts.push([r.normal(0, 0.55), r.normal(0, 0.55), -1]);
    for (let i = 0; i < 22; i++) {
      const a = r.uniform(0, 2 * Math.PI);
      const d = r.uniform(1.9, 2.6);
      pts.push([d * Math.cos(a), d * Math.sin(a), 1]);
    }
  } else if (name === "moons") {
    for (let i = 0; i < 18; i++) {
      const a = Math.PI * (i / 17);
      pts.push([-0.6 + 1.6 * Math.cos(a) + r.normal(0, 0.15), -0.4 + 1.6 * Math.sin(a) + r.normal(0, 0.15), 1]);
      pts.push([0.6 - 1.6 * Math.cos(a) + r.normal(0, 0.15), 0.4 - 1.6 * Math.sin(a) + r.normal(0, 0.15), -1]);
    }
  } else {
    const spread = name === "overlap" ? 0.95 : 0.5;
    for (let i = 0; i < 16; i++) pts.push([1.1 + r.normal(0, spread), 1 + r.normal(0, spread), 1]);
    for (let i = 0; i < 16; i++) pts.push([-1.1 + r.normal(0, spread), -1 + r.normal(0, spread), -1]);
  }
  return pts.map(([a, b, c]) => [Math.max(-2.9, Math.min(2.9, a)), Math.max(-2.9, Math.min(2.9, b)), c]);
}

let world = { preset: null, pts: [] };
function points(preset) {
  if (world.preset !== preset) world = { preset, pts: presetPoints(preset) };
  return world.pts;
}

const KERNELS = {
  linear: (p, q) => p[0] * q[0] + p[1] * q[1],
  radius: (p, q) => p[0] * q[0] + p[1] * q[1] + (p[0] ** 2 + p[1] ** 2) * (q[0] ** 2 + q[1] ** 2),
  rbf: (p, q) => Math.exp(-0.8 * ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)),
};

// SMO (sequential minimal optimisation): take the point that breaks the
// optimality conditions most, with the partner that gains most, and solve for
// their two multipliers exactly, until no pair breaks them by a thousandth.
function smo(pts, kernel, C) {
  const n = pts.length;
  const y = pts.map((p) => p[2]);
  const K = pts.map((p) => pts.map((q) => kernel(p, q)));
  const alpha = new Array(n).fill(0);
  const need = y.slice(); // the b that would put point k exactly on its own kerb
  const bend = (i, j) => Math.max(K[i][i] + K[j][j] - 2 * K[i][j], 1e-9);
  let hi = -Infinity;
  let lo = Infinity;
  for (let round = 0; round < 50000; round++) {
    let i = -1;
    let j = -1;
    let gain = 0;
    hi = -Infinity;
    lo = Infinity;
    for (let k = 0; k < n; k++) if (need[k] > hi && (y[k] > 0 ? alpha[k] < C : alpha[k] > 0)) [hi, i] = [need[k], k];
    for (let k = 0; k < n; k++) {
      if (!(y[k] > 0 ? alpha[k] > 0 : alpha[k] < C)) continue;
      lo = Math.min(lo, need[k]);
      const g = i >= 0 && need[k] < hi ? (hi - need[k]) ** 2 / bend(i, k) : 0;
      if (g > gain) [gain, j] = [g, k];
    }
    if (j < 0 || hi - lo < 1e-3) break;
    const room = Math.min(y[i] > 0 ? C - alpha[i] : alpha[i], y[j] > 0 ? alpha[j] : C - alpha[j]);
    const t = Math.min(room, (hi - need[j]) / bend(i, j));
    alpha[i] = Math.min(C, Math.max(0, alpha[i] + y[i] * t));
    alpha[j] = Math.min(C, Math.max(0, alpha[j] - y[j] * t));
    for (let k = 0; k < n; k++) need[k] -= t * (K[i][k] - K[j][k]);
  }
  // With points of one class only, the score is that class everywhere.
  const b = Number.isFinite(hi - lo) ? (hi + lo) / 2 : n ? y[0] : 0;
  const sv = alpha.map((a, i) => (a > 1e-5 ? i : -1)).filter((i) => i >= 0);
  const score = (q) => {
    let s = b;
    for (const i of sv) s += alpha[i] * y[i] * kernel(pts[i], q);
    return s;
  };
  // For the linear kernel the weights are explicit, so the street has a width.
  let w = null;
  if (kernel === KERNELS.linear) w = sv.reduce((acc, i) => [acc[0] + alpha[i] * y[i] * pts[i][0], acc[1] + alpha[i] * y[i] * pts[i][1]], [0, 0]);
  let w3 = 0;
  if (kernel === KERNELS.radius) w3 = sv.reduce((acc, i) => acc + alpha[i] * y[i] * (pts[i][0] ** 2 + pts[i][1] ** 2), 0);
  const flat = w && Math.hypot(...w) < 1e-3; // no line lowers the cost: one answer for the whole plane
  return { alpha, b, sv, score, w, w3, flat };
}

const sx = (v) => AREA.x + ((v - DOM[0]) / (DOM[1] - DOM[0])) * AREA.size;
const sy = (v) => AREA.y + AREA.size - ((v - DOM[0]) / (DOM[1] - DOM[0])) * AREA.size;

function scene(pts, model, kernelName, removed) {
  const out = [];
  const cell = AREA.size / N;
  const step = (DOM[1] - DOM[0]) / N;
  for (let i = 0; i < N; i++) {
    for (let j = 0; j < N; j++) {
      const v = model.score([DOM[0] + (i + 0.5) * step, DOM[0] + (j + 0.5) * step]);
      // Tinted by side; lighter inside the street, so the street shows.
      out.push({ k: "cell", id: `g${i}-${j}`, x: AREA.x + i * cell, y: AREA.y + AREA.size - (j + 1) * cell, w: cell, h: cell, value: Math.sign(v) * (Math.abs(v) < 1 || model.flat ? 0.07 : 0.28), scale: "div" });
    }
  }
  const lines = contours((a, c) => model.score([a, c]), DOM, DOM, model.flat ? [] : [-1, 0, 1], 60);
  lines.forEach((l, i) => out.push({ k: "path", id: `l${i}`, points: l.points.map(([a, c]) => [sx(a), sy(c)]), state: l.level === 0 ? "path" : "muted", width: l.level === 0 ? 3 : 1.5, dashed: l.level !== 0 }));
  const sv = new Set(model.sv);
  pts.forEach(([a, c, y], i) => {
    if (sv.has(i)) out.push({ k: "dot", id: `r${i}`, x: sx(a), y: sy(c), r: 10, state: "ghost" });
    out.push({ k: "dot", id: `p${i}`, x: sx(a), y: sy(c), r: 5, shape: y > 0 ? "circle" : "cross", state: y > 0 ? "done" : "compare" });
  });
  if (removed) out.push({ k: "dot", id: "gone", x: sx(removed[0]), y: sy(removed[1]), r: 5, shape: removed[2] > 0 ? "circle" : "cross", state: "ghost" });
  if (kernelName === "radius") {
    // The lifted feature on its own: every point by x² + y², split by class.
    const R = plot({ id: "rad", x: 380, y: 40, w: 230, h: 150, xDomain: [0, 9], yDomain: [0, 1], xLabel: "x² + y²  (squared distance from the centre)", xTicks: [0, 3, 6, 9], yTicks: [] });
    out.push(...R.prims);
    out.push({ k: "text", id: "rad-t", x: 380, y: 20, text: "the added feature", anchor: "start", size: 13, state: "muted" });
    pts.forEach(([a, c, y], i) => out.push({ k: "dot", id: `q${i}`, x: R.sx(Math.min(9, a * a + c * c)), y: R.sy(y > 0 ? 0.72 : 0.28), r: 4, shape: y > 0 ? "circle" : "cross", state: y > 0 ? "done" : "compare" }));
    if (Math.abs(model.w3) > 1e-6) {
      const t = -model.b / model.w3;
      if (t > 0 && t < 9) out.push({ k: "edge", id: "rad-cut", x1: R.sx(t), y1: R.sy(0), x2: R.sx(t), y2: R.sy(1), state: "path", dashed: true });
    }
  }
  return out;
}

function summary(pts, model) {
  const acc = pts.length ? pts.filter((p) => Math.sign(model.score(p)) === p[2]).length / pts.length : 0;
  const width = model.w ? 2 / Math.hypot(model.w[0], model.w[1]) : null;
  return { acc, width };
}

const KNAMES = { linear: "Linear", radius: "Add radius feature", rbf: "RBF" };

export default {
  title: "Support vector machine",
  size: [640, 320],
  layout: "wide",
  legend: [["done", "class +1"], ["compare", "class −1"], ["path", "boundary"], ["ghost", "support vector"]],
  code: ["for each point: y × f(x) ≥ 1 is fine", "otherwise pay C × (1 − y × f(x))", "plus a penalty on |w| (narrow street)", "keep the street that costs least", "support vectors: the points that pay or touch"],
  clickable: true,
  fields: [
    { name: "preset", label: "Data", type: "select", value: "separable", options: [{ value: "separable", label: "Separable" }, { value: "overlap", label: "Overlapping" }, { value: "ring", label: "Ring" }, { value: "moons", label: "Two moons" }] },
    { name: "kernel", label: "Kernel", type: "select", value: "linear", options: Object.entries(KNAMES).map(([value, label]) => ({ value, label })) },
    { name: "adds", label: "Click on empty space adds", type: "select", keep: true, value: "1", options: [{ value: "1", label: "class +1 (circle)" }, { value: "-1", label: "class −1 (cross)" }] },
    { name: "C", label: "C", type: "range", min: -2, max: 3, step: 0.25, value: 1, live: true, format: (v) => String(Number((10 ** v).toPrecision(2))) },
  ],
  setup(params, options, note) {
    const pts = points(params.preset || "separable");
    const kernelName = KERNELS[params.kernel] ? params.kernel : "linear";
    const C = 10 ** num(params.C, 1, -2, 3);
    const model = smo(pts.slice(), KERNELS[kernelName], C);
    const { acc, width } = summary(pts, model);
    let cap = note?.text;
    if (!cap) {
      cap = `${model.sv.length} of ${pts.length} points are support vectors (ringed). The boundary depends on them alone. Click any other point to delete it and see.`;
      if (model.flat && acc < 0.8) cap = `No straight line helps here: it costs least to answer ${model.b > 0 ? "+1" : "−1"} everywhere, which is right for ${Math.round(acc * 100)}% of the points. No setting of C fixes that: change the kernel.`;
      else if (kernelName === "linear" && acc < 0.8) cap = `A straight line gets only ${Math.round(acc * 100)}% right here. No setting of C fixes that: change the kernel.`;
      else if (kernelName === "radius" && params.preset === "ring") cap = `Adding x² + y² as a third feature puts the ring high and the blob low. The right panel shows that one number alone splits them; back in the plane, the flat cut becomes a circle. Accuracy ${Math.round(acc * 100)}%.`;
      else if (C < 0.3) cap = `Small C: violations are cheap, so the street is wide and ${model.sv.length} points sit on or inside it. A smoother, more tolerant boundary.`;
    }
    const rec = new Recorder(() => scene(pts, model, kernelName, note?.removed));
    rec.snap(cap, { line: note ? 5 : 4, panels: [{ label: "street width", value: model.flat ? "no line" : width ? fmt(width, 2) : "curved" }, { label: "support vectors", value: `${model.sv.length} of ${pts.length}` }, { label: "training accuracy", value: `${Math.round(acc * 100)}%` }, { label: "C", value: String(Number(C.toPrecision(2))) }] });
    return { state: { model }, frames: rec.frames };
  },
  act(id, state, params, opts) {
    if (id !== "click") return null;
    const pts = points(params.preset || "separable");
    const hit = opts.target && /^[pr]\d+$/.test(opts.target) ? Number(opts.target.slice(1)) : null;
    if (hit != null && pts[hit]) {
      const wasSV = state?.model?.sv.includes(hit);
      const before = state?.model;
      const [removed] = pts.splice(hit, 1);
      const probe = [[-2, -2], [2, 2], [0, 0], [-2, 2], [2, -2]];
      const result = this.setup(params, opts, { removed, text: " " });
      const moved = before && probe.some((q) => Math.abs(before.score(q) - result.state.model.score(q)) > 0.02);
      const text = !wasSV
        ? `Deleted a point that was not a support vector. ${moved ? "The boundary barely moved: the solver landed on a slightly different answer." : "The boundary did not move at all."}`
        : "Deleted a support vector. The street re-forms around the next closest points.";
      return this.setup(params, opts, { removed, text }).frames;
    }
    const a = DOM[0] + ((opts.x - AREA.x) / AREA.size) * (DOM[1] - DOM[0]);
    const c = DOM[1] - ((opts.y - AREA.y) / AREA.size) * (DOM[1] - DOM[0]);
    if (a < DOM[0] || a > DOM[1] || c < DOM[0] || c > DOM[1] || pts.length >= 70) return null;
    pts.push([Math.round(a * 10) / 10, Math.round(c * 10) / 10, params.adds === "-1" ? -1 : 1]);
    return this.setup(params, opts).frames;
  },
};
