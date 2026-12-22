// Monte Carlo in one picture: throw random points at a box, count the share
// that land inside a shape, and turn that share into an area. The right-hand
// plot follows the estimate as the throws pile up.
import { plot, rng } from "./engine.js";
import { fmt, linspace } from "./ml-common.js";
import { bellPdf, big, curve } from "./mc-common.js";

const SHAPES = {
  circle: {
    label: "Quarter circle: estimate π",
    truth: Math.PI,
    name: "π",
    box: 1, // area of the box the points are thrown into
    scale: 4, // estimate = share × scale
    xs: [0, 1],
    ys: [0, 1],
    inside: (x, y) => x * x + y * y <= 1,
    outline: () => linspace(0, Math.PI / 2, 60).map((t) => [Math.cos(t), Math.sin(t)]),
    how: "The quarter circle covers π/4 of the square, so 4 × (share inside) estimates π.",
  },
  bell: {
    label: "Area under the bell curve, −1 to 1",
    truth: 0.682689,
    name: "the area",
    box: 0.8,
    scale: 0.8,
    xs: [-1, 1],
    ys: [0, 0.4],
    inside: (x, y) => y <= bellPdf(x),
    outline: () => linspace(-1, 1, 60).map((x) => [x, bellPdf(x)]),
    how: "The box is 2 wide and 0.4 high, area 0.8, so 0.8 × (share under the curve) estimates the area.",
  },
};
const KEEP = 1500;

function draw(state, hot = false) {
  const s = state.shape;
  const B = plot({ id: "box", x: 40, y: 30, w: 250, h: 250, xDomain: s.xs, yDomain: s.ys, xTicks: s.xs, yTicks: s.ys });
  const scene = [...B.prims, { k: "box", id: "frame", x: 40, y: 30, w: 250, h: 250, variant: "outline" }];
  scene.push(curve("shape", s.outline(), B, "path"));
  state.pts.forEach(([x, y, hit], i) => {
    const last = hot && i === state.pts.length - 1;
    scene.push({ k: "dot", id: `p${i}`, x: B.sx(x), y: B.sy(y), r: last ? 5 : 2.2, state: last ? "active" : hit ? "done" : "compare", opacity: last ? 1 : 0.75 });
  });
  const lo = s.truth * 0.8;
  const hi = s.truth * 1.2;
  const R = plot({ id: "run", x: 350, y: 30, w: 240, h: 250, xDomain: [0, 5], yDomain: [lo, hi], xTicks: [0, 1, 2, 3, 4, 5], yTicks: [lo, s.truth, hi], xLabel: "throws (powers of ten)", yLabel: "estimate so far", format: (v) => (Number.isInteger(v) ? `10^${v}` : fmt(v, 2)) });
  scene.push(...R.prims);
  scene.push({ k: "edge", id: "truth", x1: 350, y1: R.sy(s.truth), x2: 590, y2: R.sy(s.truth), dashed: true, state: "path" });
  const path = state.history.filter(([n]) => n >= 1).map(([n, e]) => [Math.log10(n), Math.max(lo, Math.min(hi, e))]);
  if (path.length > 1) scene.push(curve("est", path, R, "active", { width: 2 }));
  if (path.length) scene.push({ k: "dot", id: "now", x: R.sx(path[path.length - 1][0]), y: R.sy(path[path.length - 1][1]), r: 5, state: "active" });
  return scene;
}

const value = (state) => (state.throws ? (state.hits / state.throws) * state.shape.scale : NaN);
function panels(state) {
  const est = value(state);
  return [
    { label: "throws", value: big(state.throws) },
    { label: "landed inside", value: big(state.hits), state: "done" },
    { label: "estimate", value: state.throws ? fmt(est, 4) : "–", state: "active" },
    { label: "error", value: state.throws ? fmt(Math.abs(est - state.shape.truth), 4) : "–" },
  ];
}

function throwOne(state) {
  const s = state.shape;
  const x = state.r.uniform(s.xs[0], s.xs[1]);
  const y = state.r.uniform(s.ys[0], s.ys[1]);
  const hit = s.inside(x, y);
  state.throws += 1;
  if (hit) state.hits += 1;
  if (state.pts.length < KEEP) state.pts.push([x, y, hit]);
  // Record the running estimate at roughly even steps on the log axis.
  if (state.throws >= state.nextMark) {
    state.history.push([state.throws, value(state)]);
    state.nextMark = Math.max(state.throws + 1, Math.ceil(state.throws * 1.12));
  }
  return hit;
}

export default {
  title: "Estimating an area by throwing points",
  size: [620, 320],
  layout: "wide",
  legend: [["done", "inside"], ["compare", "outside"], ["active", "the estimate"], ["path", "the true value"]],
  code: ["throw a random point", "count it if it is inside", "share = inside / throws", "estimate = share × box area"],
  fields: [{ name: "shape", label: "Estimate", type: "select", value: "circle", options: Object.entries(SHAPES).map(([value, s]) => ({ value, label: s.label })) }, { name: "seed", label: "Seed", type: "number", value: 1 }],
  actions: [
    { id: "t1", label: "Throw 1", primary: true },
    { id: "t100", label: "Throw 100" },
    { id: "t10000", label: "Throw 10,000" },
  ],
  runLabel: "Clear",
  setup(params) {
    const shape = SHAPES[params.shape] || SHAPES.circle;
    const state = { shape, throws: 0, hits: 0, pts: [], history: [], nextMark: 1, r: rng(Number(params.seed) || 1) };
    return { state, frames: [{ scene: draw(state), caption: `Nothing thrown yet. Each throw picks a point anywhere in the box, every position equally likely. ${shape.how}`, line: 1, panels: panels(state) }] };
  },
  act(id, state) {
    const n = { t1: 1, t100: 100, t10000: 10000 }[id];
    if (!n) return null;
    const s = state.shape;
    const frames = [];
    if (n === 1) {
      const hit = throwOne(state);
      frames.push({ scene: draw(state, true), caption: `The point landed ${hit ? "inside" : "outside"}. ${big(state.hits)} of ${big(state.throws)} are inside, so the estimate of ${s.name} is ${fmt(state.hits / state.throws, 3)} × ${s.scale} = ${fmt(value(state), 4)}.`, line: hit ? 2 : 1, panels: panels(state) });
      return frames;
    }
    for (const part of [0.1, 0.2, 0.7]) {
      for (let i = 0; i < Math.round(n * part); i++) throwOne(state);
      const err = Math.abs(value(state) - s.truth);
      frames.push({ scene: draw(state), caption: `${big(state.throws)} throws, ${big(state.hits)} inside: ${s.name} ≈ ${fmt(value(state), 4)}, off by ${fmt(err, 4)}. ${state.throws < 500 ? "With few points the estimate jumps about." : state.throws < 20000 ? "The amber line is closing in on the dashed true value, but not steadily: it wanders." : "Each extra digit of accuracy needs about a hundred times as many throws."}${state.throws > KEEP && state.pts.length >= KEEP ? ` (Only the first ${big(KEEP)} points are drawn.)` : ""}`, line: 4, panels: panels(state) });
    }
    return frames;
  },
};
