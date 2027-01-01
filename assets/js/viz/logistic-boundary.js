// Logistic regression on a plane. The background is shaded by the predicted
// probability, the 0.5 line is the decision boundary, and the right plot is
// the sigmoid with every point placed at its z. Fit by hand with the three
// sliders or train by gradient descent; click to add points.
import { Recorder, plot, rng } from "./engine.js";
import { fmt, mean, num, sigmoid } from "./ml-common.js";

const AREA = { x: 40, y: 16, size: 260 };
const DOM = [-3, 3];
const N = 26;

function presetPoints(name) {
  const r = rng(3);
  const pts = [];
  if (name === "xor") {
    for (const [cx, cy, c] of [[-1.5, -1.5, 1], [1.5, 1.5, 1], [-1.5, 1.5, 0], [1.5, -1.5, 0]]) {
      for (let i = 0; i < 6; i++) pts.push([cx + r.normal(0, 0.5), cy + r.normal(0, 0.5), c]);
    }
  } else {
    const spread = name === "overlap" ? 1.1 : 0.55;
    for (let i = 0; i < 12; i++) pts.push([1.1 + r.normal(0, spread), 0.9 + r.normal(0, spread), 1]);
    for (let i = 0; i < 12; i++) pts.push([-1.1 + r.normal(0, spread), -0.9 + r.normal(0, spread), 0]);
  }
  return pts.map(([a, b, c]) => [Math.max(-2.9, Math.min(2.9, a)), Math.max(-2.9, Math.min(2.9, b)), c]);
}

let world = { preset: null, pts: [] };
function points(preset) {
  if (world.preset !== preset) world = { preset, pts: presetPoints(preset) };
  return world.pts;
}

const zOf = ([a, b], w, c) => w[0] * a + w[1] * b + c;
function score(pts, w, b) {
  if (!pts.length) return { loss: 0, acc: 0 };
  const ps = pts.map((p) => sigmoid(zOf(p, w, b)));
  const loss = mean(ps.map((p, i) => -Math.log(Math.max(1e-12, pts[i][2] ? p : 1 - p))));
  const acc = mean(ps.map((p, i) => ((p > 0.5 ? 1 : 0) === pts[i][2] ? 1 : 0)));
  return { loss, acc };
}

function scene(pts, w, b) {
  const out = [];
  const cell = AREA.size / N;
  const sx = (v) => AREA.x + ((v - DOM[0]) / (DOM[1] - DOM[0])) * AREA.size;
  const sy = (v) => AREA.y + AREA.size - ((v - DOM[0]) / (DOM[1] - DOM[0])) * AREA.size;
  for (let i = 0; i < N; i++) {
    for (let j = 0; j < N; j++) {
      const a = DOM[0] + (i + 0.5) * ((DOM[1] - DOM[0]) / N);
      const c = DOM[0] + (j + 0.5) * ((DOM[1] - DOM[0]) / N);
      const p = sigmoid(zOf([a, c], w, b));
      out.push({ k: "cell", id: `g${i}-${j}`, x: AREA.x + i * cell, y: AREA.y + AREA.size - (j + 1) * cell, w: cell, h: cell, value: (2 * p - 1) * 0.55, scale: "div" });
    }
  }
  out.push({ k: "text", id: "ax1", x: AREA.x + AREA.size / 2, y: AREA.y + AREA.size + 18, text: "feature 1", size: 12, variant: "muted" });
  out.push({ k: "text", id: "ax2", x: AREA.x, y: AREA.y - 4, text: "feature 2", size: 12, variant: "muted", anchor: "start" });
  // The boundary w·x + b = 0, clipped to the square.
  const cand = [];
  if (Math.abs(w[1]) > 1e-9) for (const a of DOM) cand.push([a, -(w[0] * a + b) / w[1]]);
  if (Math.abs(w[0]) > 1e-9) for (const c of DOM) cand.push([-(w[1] * c + b) / w[0], c]);
  const inside = cand.filter(([a, c]) => a >= DOM[0] - 1e-9 && a <= DOM[1] + 1e-9 && c >= DOM[0] - 1e-9 && c <= DOM[1] + 1e-9);
  inside.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
  if (inside.length >= 2) {
    const [p, q] = [inside[0], inside[inside.length - 1]];
    out.push({ k: "path", id: "boundary", points: [[sx(p[0]), sy(p[1])], [sx(q[0]), sy(q[1])]], state: "path", width: 3 });
  }
  pts.forEach(([a, c, y], i) => out.push({ k: "dot", id: `p${i}`, x: sx(a), y: sy(c), r: 5, shape: y ? "circle" : "cross", state: y ? "done" : "compare" }));
  // The sigmoid, with each point at its z.
  const S = plot({ id: "sg", x: 370, y: 30, w: 250, h: 200, xDomain: [-8, 8], yDomain: [0, 1], xLabel: "z = w1·x1 + w2·x2 + b", yLabel: "probability of yes", xTicks: [-8, -4, 0, 4, 8], yTicks: [0, 0.5, 1] });
  out.push(...S.prims);
  const curve = [];
  for (let z = -8; z <= 8.001; z += 0.25) curve.push([S.sx(z), S.sy(sigmoid(z))]);
  out.push({ k: "path", id: "sig", points: curve, state: "path" });
  out.push({ k: "edge", id: "half", x1: S.sx(-8), y1: S.sy(0.5), x2: S.sx(8), y2: S.sy(0.5), state: "muted", dashed: true });
  pts.forEach((p, i) => {
    const z = Math.max(-8, Math.min(8, zOf(p, w, b)));
    // Jitter vertically by class so the two kinds do not hide each other.
    out.push({ k: "dot", id: `s${i}`, x: S.sx(z), y: S.sy(sigmoid(z)) + (p[2] ? -6 : 6), r: 4, shape: p[2] ? "circle" : "cross", state: p[2] ? "done" : "compare" });
  });
  return out;
}

function panels(pts, w, b, extra = []) {
  const { loss, acc } = score(pts, w, b);
  return [...extra, { label: "loss", value: fmt(loss, 3) }, { label: "accuracy", value: `${Math.round(acc * 100)}%` }, { label: "w1, w2, b", value: `${fmt(w[0], 1)}, ${fmt(w[1], 1)}, ${fmt(b, 1)}` }];
}

export default {
  title: "Logistic regression",
  size: [640, 320],
  layout: "wide",
  legend: [["done", "yes (circle)"], ["compare", "no (cross)"], ["path", "boundary, p = 0.5"]],
  code: ["z = w1·x1 + w2·x2 + b", "p = sigmoid(z)", "loss = mean(−log p of the right answer)", "w −= lr × mean((p − y) × x)", "b −= lr × mean(p − y)"],
  clickable: true,
  fields: [
    { name: "preset", label: "Data", type: "select", value: "separable", options: [{ value: "separable", label: "Separable" }, { value: "overlap", label: "Overlapping" }, { value: "xor", label: "XOR-like" }] },
    { name: "adds", label: "Click adds", type: "select", keep: true, value: "1", options: [{ value: "1", label: "a yes (circle)" }, { value: "0", label: "a no (cross)" }] },
    { name: "w1", label: "w1", type: "range", min: -10, max: 10, step: 0.1, value: 1, live: true },
    { name: "w2", label: "w2", type: "range", min: -10, max: 10, step: 0.1, value: -0.5, live: true },
    { name: "b", label: "b", type: "range", min: -10, max: 10, step: 0.1, value: 0, live: true },
  ],
  actions: [{ id: "train", label: "Train" }],
  setup(params) {
    const pts = points(params.preset || "separable");
    const w = [num(params.w1, 1, -10, 10), num(params.w2, -0.5, -10, 10)];
    const b = num(params.b, 0, -10, 10);
    const { loss, acc } = score(pts, w, b);
    const size = Math.hypot(w[0], w[1]);
    let cap = `Loss ${fmt(loss, 3)}, accuracy ${Math.round(acc * 100)}%. The line is where z = 0, so p = 0.5. Teal shading leans yes, rose leans no, and the colour deepens with confidence.`;
    if (size < 0.05) cap = "With both weights at 0, z is the same everywhere, so every point gets the same probability. There is no boundary.";
    else if (acc === 1 && size > 6) cap = `Same accuracy as a gentler line, but the weights are large (length ${fmt(size, 1)}), so the S is steep: almost every point sits on a flat end of the curve with p near 0 or 1. Loss ${fmt(loss, 3)}.`;
    const rec = new Recorder(() => scene(pts, w, b));
    rec.snap(cap, { line: 3, panels: panels(pts, w, b) });
    return { state: null, frames: rec.frames };
  },
  act(id, state, params, opts) {
    const preset = params.preset || "separable";
    const pts = points(preset);
    if (id === "click") {
      const a = DOM[0] + ((opts.x - AREA.x) / AREA.size) * (DOM[1] - DOM[0]);
      const c = DOM[1] - ((opts.y - AREA.y) / AREA.size) * (DOM[1] - DOM[0]);
      if (a < DOM[0] || a > DOM[1] || c < DOM[0] || c > DOM[1] || pts.length >= 60) return null;
      pts.push([Math.round(a * 10) / 10, Math.round(c * 10) / 10, params.adds === "0" ? 0 : 1]);
      return this.setup(params).frames;
    }
    if (id !== "train") return null;
    let w = [num(params.w1, 1, -10, 10), num(params.w2, -0.5, -10, 10)];
    let b = num(params.b, 0, -10, 10);
    const lr = 0.5;
    const show = new Set([0, 1, 2, 4, 8, 15, 30, 60, 100, 200, 400, 700, 1000]);
    const rec = new Recorder(({ w: ww, b: bb }) => scene(pts, ww, bb));
    const first = score(pts, w, b);
    rec.snap(`Start from the sliders' line. Loss ${fmt(first.loss, 3)}. Each step moves every parameter by the average of (prediction − label) × feature.`, { w: w.slice(), b, line: 1, panels: panels(pts, w, b, [{ label: "step", value: 0 }]) });
    for (let t = 1; t <= 1000; t++) {
      const err = pts.map((p) => sigmoid(zOf(p, w, b)) - p[2]);
      const g = [mean(err.map((e, i) => e * pts[i][0])), mean(err.map((e, i) => e * pts[i][1]))];
      w = [w[0] - lr * g[0], w[1] - lr * g[1]];
      b -= lr * mean(err);
      if (!show.has(t)) continue;
      const { loss, acc } = score(pts, w, b);
      let cap = `Step ${t}: the boundary turns towards the gap between the classes. Loss ${fmt(loss, 3)}, accuracy ${Math.round(acc * 100)}%.`;
      if (t >= 200 && acc === 1) cap = `Step ${t}: every point is already on the right side, yet the loss keeps falling (${fmt(loss, 3)}) because growing the weights makes the S steeper and every probability more extreme. Without a penalty on large weights, this never stops.`;
      else if (t >= 200 && preset === "xor") cap = `Step ${t}: accuracy ${Math.round(acc * 100)}% and the loss is stuck near ${fmt(loss, 3)} (ln 2 is 0.693, the loss of always saying 50%). The yes points sit in opposite corners, and no single straight line puts them on one side and the no points on the other. A hidden layer fixes this: see From Perceptron to Neural Network.`;
      else if (t >= 200) cap = `Step ${t}: loss ${fmt(loss, 3)}, accuracy ${Math.round(acc * 100)}%. The classes overlap, so some points stay on the wrong side of every line; the loss settles instead of reaching 0.`;
      rec.snap(cap, { w: w.slice(), b, line: t % 2 ? 4 : 5, panels: panels(pts, w, b, [{ label: "step", value: t }]) });
    }
    return rec.frames;
  },
};
