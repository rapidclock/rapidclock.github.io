// Where the samples go, and what that does to the answer. Left: the cost as
// a function of the uniform number that drives demand, with one batch of 20
// sample points. Right: 400 repeated estimates from plain sampling and from
// the chosen method, on one scale.
import { plot, rng } from "./engine.js";
import { fmt, linspace } from "./ml-common.js";
import { curve, sd } from "./mc-common.js";

// Inverse of the standard normal cumulative curve (Acklam's rational approximation).
function inverseNormal(p) {
  const a = [-39.69683028665376, 220.9460984245205, -275.9285104469687, 138.357751867269, -30.66479806614716, 2.506628277459239];
  const b = [-54.47609879822406, 161.5858368580409, -155.6989798598866, 66.80131188771972, -13.28068155288572];
  const c = [-0.007784894002430293, -0.3223964580411365, -2.400758277161838, -2.549732539343734, 4.374664141464968, 2.938163982698783];
  const d = [0.007784695709041462, 0.3224671290700398, 2.445134137142996, 3.754408661907416];
  const q = Math.min(Math.max(p, 1e-9), 1 - 1e-9);
  if (q < 0.02425) {
    const t = Math.sqrt(-2 * Math.log(q));
    return (((((c[0] * t + c[1]) * t + c[2]) * t + c[3]) * t + c[4]) * t + c[5]) / ((((d[0] * t + d[1]) * t + d[2]) * t + d[3]) * t + 1);
  }
  if (q > 1 - 0.02425) return -inverseNormal(1 - q);
  const t = q - 0.5;
  const r = t * t;
  return ((((((a[0] * r + a[1]) * r + a[2]) * r + a[3]) * r + a[4]) * r + a[5]) * t) / (((((b[0] * r + b[1]) * r + b[2]) * r + b[3]) * r + b[4]) * r + 1);
}

const demand = (u) => 90 + 20 * inverseNormal(u);
const COSTS = {
  overflow: { label: "Overflow above capacity 100", f: (u) => Math.max(demand(u) - 100, 0), truth: 3.9559, top: 50 },
  miss: { label: "Miss in either direction, |demand − 90|", f: (u) => Math.abs(demand(u) - 90), truth: 15.9577, top: 50 },
};
const METHODS = {
  antithetic: { label: "Antithetic pairs" },
  stratified: { label: "Stratified (one per slice)" },
  control: { label: "Control variate (known mean demand)" },
};
const N = 20;
const REPEATS = 400;

function batch(method, r) {
  if (method === "stratified") return Array.from({ length: N }, (_, i) => (i + r.next()) / N);
  if (method === "antithetic") {
    const half = Array.from({ length: N / 2 }, () => r.next());
    return half.flatMap((u) => [u, 1 - u]);
  }
  return Array.from({ length: N }, () => r.next());
}

function estimate(method, us, cost) {
  const ys = us.map(cost.f);
  const my = ys.reduce((a, b) => a + b, 0) / N;
  if (method !== "control") return my;
  const ds = us.map(demand);
  const md = ds.reduce((a, b) => a + b, 0) / N;
  let cov = 0;
  let varD = 0;
  for (let i = 0; i < N; i++) {
    cov += (ys[i] - my) * (ds[i] - md);
    varD += (ds[i] - md) ** 2;
  }
  return my - (cov / (varD || 1)) * (md - 90);
}

function strip(id, values, sx, y, state, lo, hi) {
  // A dot strip: values binned along x and stacked upward, squeezed so that the tallest stack stays below the label.
  const seen = new Map();
  const spots = values.map((v) => {
    const bin = Math.round(sx(Math.max(lo, Math.min(hi, v))) / 4);
    const k = seen.get(bin) || 0;
    seen.set(bin, k + 1);
    return [bin, k];
  });
  const gap = Math.min(3.2, 74 / Math.max(...seen.values()));
  return spots.map(([bin, k], i) => ({ k: "dot", id: `${id}${i}`, x: bin * 4, y: y - k * gap, r: 1.8, state, opacity: 0.85 }));
}

function draw(state, stage) {
  const { cost, method, us } = state;
  const scene = [];
  const L = plot({ id: "f", x: 50, y: 30, w: 250, h: 220, xDomain: [0, 1], yDomain: [0, cost.top], xTicks: [0, 0.5, 1], yTicks: [0, cost.top / 2, cost.top], xLabel: "uniform number that drives demand" });
  scene.push(...L.prims, { k: "text", id: "fl", x: 50, y: 16, text: "cost", size: 11, variant: "muted", anchor: "start" });
  scene.push(curve("cost", linspace(0.002, 0.998, 160).map((u) => [u, Math.min(cost.top, cost.f(u))]), L, "path"));
  if (method === "stratified") for (let i = 1; i < N; i++) scene.push({ k: "edge", id: `sl${i}`, x1: L.sx(i / N), y1: 30, x2: L.sx(i / N), y2: 250, state: "ghost" });
  us.forEach((u, i) => {
    const y = Math.min(cost.top, cost.f(u));
    scene.push({ k: "edge", id: `st${i}`, x1: L.sx(u), y1: 250, x2: L.sx(u), y2: L.sy(y), state: "active", opacity: 0.6 });
    scene.push({ k: "dot", id: `pt${i}`, x: L.sx(u), y: L.sy(y), r: 3.5, state: "active" });
  });
  if (method === "antithetic") {
    for (let i = 0; i < N; i += 2) scene.push({ k: "edge", id: `pair${i}`, x1: L.sx(us[i]), y1: 42 + i * 2.4, x2: L.sx(us[i + 1]), y2: 42 + i * 2.4, state: "new", opacity: 0.8 });
  }
  if (stage >= 1) {
    const all = [...state.plain, ...state.chosen];
    const half = Math.max(...all.map((v) => Math.abs(v - cost.truth))) * 1.05;
    const lo = cost.truth - half;
    const hi = cost.truth + half;
    const sx = (v) => 350 + ((v - lo) / (hi - lo)) * 240;
    scene.push({ k: "text", id: "rl", x: 350, y: 16, text: `${REPEATS} estimates from each method, ${N} samples each`, size: 11, variant: "muted", anchor: "start" });
    scene.push({ k: "edge", id: "ax1", x1: 350, y1: 130, x2: 590, y2: 130, state: "muted" }, { k: "edge", id: "ax2", x1: 350, y1: 250, x2: 590, y2: 250, state: "muted" });
    scene.push({ k: "text", id: "t1", x: 590, y: 44, text: "plain sampling", size: 11, anchor: "end", state: "compare" }, { k: "text", id: "t2", x: 590, y: 164, text: METHODS[method].label.toLowerCase().replace(/ \(.*/, ""), size: 11, anchor: "end", state: "done" });
    scene.push(...strip("pl", state.plain, sx, 126, "compare", lo, hi), ...strip("ch", state.chosen, sx, 246, "done", lo, hi));
    scene.push({ k: "edge", id: "truth", x1: sx(cost.truth), y1: 36, x2: sx(cost.truth), y2: 254, dashed: true, state: "path" });
    scene.push({ k: "text", id: "tl", x: sx(cost.truth), y: 268, text: `true value ${fmt(cost.truth, 2)}`, size: 11, variant: "muted" });
  }
  return scene;
}

export default {
  title: "Placing samples instead of scattering them",
  size: [620, 290],
  layout: "wide",
  legend: [["path", "cost curve and true value"], ["active", "one batch of 20 samples"], ["compare", "plain estimates"], ["done", "this method's estimates"]],
  code: ["plain: 20 random draws", "antithetic: u and 1 − u", "stratified: one per slice", "control: use a known mean"],
  fields: [
    { name: "method", label: "Method", type: "select", value: "antithetic", options: Object.entries(METHODS).map(([value, m]) => ({ value, label: m.label })) },
    { name: "cost", label: "Quantity", type: "select", value: "overflow", options: Object.entries(COSTS).map(([value, c]) => ({ value, label: c.label })) },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "new", label: "New batch", primary: true }],
  runLabel: "Use this seed",
  setup(params) {
    const method = METHODS[params.method] ? params.method : "antithetic";
    const cost = COSTS[params.cost] || COSTS.overflow;
    const r = rng(Number(params.seed) || 1);
    const us = batch(method, r);
    const plain = Array.from({ length: REPEATS }, () => estimate("plain", batch("plain", r), cost));
    const chosen = Array.from({ length: REPEATS }, () => estimate(method, batch(method, r), cost));
    const state = { method, cost, us, plain, chosen };
    const ratio = (sd(plain) / sd(chosen)) ** 2;
    const how = {
      antithetic: "Ten uniform numbers were drawn, and each is used twice: as u and as its mirror image 1 − u (joined by the violet bars at the top). Every low draw is balanced by a high one.",
      stratified: "The line from 0 to 1 is cut into 20 equal slices and one point is drawn in each. No slice is missed and none gets two points.",
      control: "The 20 points are ordinary random draws. The method works after the fact: if this batch's average demand came out above 90, the true mean, its cost estimate is probably too high as well, and is corrected downward in proportion.",
    }[method];
    const center = chosen.reduce((a, b) => a + b, 0) / REPEATS;
    const verdict = method === "control" && cost === COSTS.overflow
      ? `The teal estimates are packed more tightly: their variance is ${fmt(ratio, 1)} times smaller. But they average ${fmt(center, 2)}, below the true value. That is the bias of a slope estimated from only 20 samples.`
      : ratio >= 1.15
      ? `The teal estimates are packed more tightly round the true value. Their variance is ${fmt(ratio, 1)} times smaller, so plain sampling would need ${fmt(ratio, 1)} times as many samples to match.`
      : ratio <= 0.87
        ? `The teal estimates are spread more widely than plain sampling's. Variance is ${fmt(1 / ratio, 1)} times larger. ${method === "control" ? "This cost does not rise with demand, so there is nothing to correct. The slope estimated from 20 samples is noise, and the correction adds it to the answer." : "This cost is the same for a low draw and its mirror image, so each pair is one sample counted twice."}`
        : "The two methods scatter about equally here. The technique neither helps nor hurts for this quantity.";
    const panels = [
      { label: "spread of plain estimates", value: fmt(sd(plain), 3), state: "compare" },
      { label: "spread with this method", value: fmt(sd(chosen), 3), state: "done" },
      { label: "variance ratio (plain ÷ method)", value: fmt(ratio, 1), state: ratio < 0.87 ? "warn" : "active" },
    ];
    return {
      state,
      frames: [
        { scene: draw(state, 0), caption: `${how} The estimate from this batch is ${fmt(estimate(method, us, cost), 2)}; the true value is ${fmt(cost.truth, 2)}.`, line: { antithetic: 2, stratified: 3, control: 4 }[method], panels: panels.slice(0, 0) },
        { scene: draw(state, 1), caption: `Each dot on the right is one complete estimate from a fresh batch of 20. ${verdict}`, line: { antithetic: 2, stratified: 3, control: 4 }[method], panels },
      ],
    };
  },
  act(id, state, params, options) {
    const seed = (Number(params.seed) || 1) + 1;
    const { frames } = this.setup({ ...params, seed });
    return Object.assign(frames, { set: { seed }, startAt: options.frame });
  },
};
