// Two ways to turn uniform random numbers into draws from a chosen
// distribution: read the cumulative curve backwards (inverse transform), or
// throw points into a box and keep those under the curve (rejection).
import { plot, rng } from "./engine.js";
import { fmt, linspace } from "./ml-common.js";
import { bellPdf, big, curve, histogram, pct } from "./mc-common.js";

const SHAPES = {
  exponential: { label: "Exponential waits", lo: 0, hi: 6, f: (x) => Math.exp(-x), top: 1.05 },
  bell: { label: "Bell curve", lo: -3.5, hi: 3.5, f: (x) => bellPdf(x), top: 0.42 },
  rush: { label: "Two rush hours", lo: 0, hi: 24, f: (t) => Math.exp(-((t - 9) ** 2) / 4.5) + 0.8 * Math.exp(-((t - 18) ** 2) / 8) + 0.15, top: 1.2 },
  spike: { label: "A narrow spike", lo: 0, hi: 10, f: (x) => bellPdf(x, 6, 0.35) + 0.02, top: 1.2 },
};
const GRID = 240;

function table(shape) {
  const xs = linspace(shape.lo, shape.hi, GRID + 1);
  const hs = xs.map(shape.f);
  const cum = [0];
  for (let i = 1; i <= GRID; i++) cum.push(cum[i - 1] + ((hs[i] + hs[i - 1]) / 2) * (xs[i] - xs[i - 1]));
  const area = cum[GRID];
  return { xs, hs, cdf: cum.map((c) => c / area), area };
}

function invert(T, u) {
  let lo = 0;
  let hi = GRID;
  while (hi - lo > 1) {
    const mid = (lo + hi) >> 1;
    if (T.cdf[mid] <= u) lo = mid;
    else hi = mid;
  }
  const span = T.cdf[hi] - T.cdf[lo] || 1;
  return T.xs[lo] + ((u - T.cdf[lo]) / span) * (T.xs[hi] - T.xs[lo]);
}

const X0 = 70;
const W = 480;

function draw(state, last) {
  const { shape, T, method } = state;
  const scene = [];
  const dom = [shape.lo, shape.hi];
  const ticks = [shape.lo, (shape.lo + shape.hi) / 2, shape.hi];
  // Lower panel: histogram of the draws so far, with the target curve over it.
  const Hh = 86;
  const Hy = 232;
  const H = plot({ id: "hist", x: X0, y: Hy, w: W, h: Hh, xDomain: dom, yDomain: [0, (shape.top / T.area) * 1.1], xTicks: ticks, yTicks: [] });
  scene.push(...H.prims);
  scene.push(...histogram("h", state.draws, H, { lo: shape.lo, hi: shape.hi, bins: 48, state: "done", opacity: 0.75 }).prims);
  scene.push(curve("target", T.xs.map((x, i) => [x, T.hs[i] / T.area]), H, "path", { width: 2 }));
  scene.push({ k: "text", id: "hl", x: X0 + W, y: Hy - 4, text: "draws so far, against the target curve", size: 11, variant: "muted", anchor: "end" });
  if (method === "inverse") {
    const C = plot({ id: "cdf", x: X0, y: 26, w: W, h: 170, xDomain: dom, yDomain: [0, 1], xTicks: [], yTicks: [0, 0.5, 1] });
    scene.push(...C.prims, curve("cum", T.xs.map((x, i) => [x, T.cdf[i]]), C, "path"));
    scene.push({ k: "text", id: "cl", x: X0 + 6, y: 16, text: "cumulative curve: the share of draws below each value", size: 11, variant: "muted", anchor: "start" });
    state.recent.forEach(([u, x], i) => {
      const hot = last && i === state.recent.length - 1;
      const st = hot ? "active" : "muted";
      scene.push({ k: "edge", id: `ru${i}`, x1: X0, y1: C.sy(u), x2: C.sx(x), y2: C.sy(u), state: st, opacity: hot ? 1 : 0.5 });
      scene.push({ k: "edge", id: `rd${i}`, x1: C.sx(x), y1: C.sy(u), x2: C.sx(x), y2: Hy + Hh, state: st, dashed: true, opacity: hot ? 1 : 0.5 });
      scene.push({ k: "dot", id: `rdot${i}`, x: X0, y: C.sy(u), r: hot ? 5 : 3, state: st });
    });
  } else {
    const R = plot({ id: "rej", x: X0, y: 26, w: W, h: 170, xDomain: dom, yDomain: [0, shape.top], xTicks: [], yTicks: [] });
    scene.push(...R.prims, { k: "box", id: "env", x: X0, y: 26, w: W, h: 170, variant: "outline" });
    scene.push(curve("shape", T.xs.map((x, i) => [x, T.hs[i]]), R, "path"));
    scene.push({ k: "text", id: "cl", x: X0 + 6, y: 16, text: "points thrown evenly into the box", size: 11, variant: "muted", anchor: "start" });
    state.points.forEach(([x, y, ok], i) => {
      const hot = last && i === state.points.length - 1;
      scene.push({ k: "dot", id: `pt${i}`, x: R.sx(x), y: R.sy(y), r: hot ? 5 : 2.2, state: hot ? "active" : ok ? "done" : "compare", opacity: hot ? 1 : 0.7 });
    });
  }
  return scene;
}

function panels(state) {
  const out = [{ label: "draws kept", value: big(state.draws.length), state: "done" }];
  if (state.method === "rejection") {
    out.push({ label: "points thrown", value: big(state.tries) });
    out.push({ label: "share kept", value: state.tries ? pct(state.draws.length / state.tries) : "–", state: "active" });
    out.push({ label: "curve area ÷ box area", value: pct(state.T.area / ((state.shape.hi - state.shape.lo) * state.shape.top)) });
  } else {
    out.push({ label: "uniform numbers used", value: big(state.draws.length) });
  }
  return out;
}

function one(state) {
  const { shape, T, r } = state;
  if (state.method === "inverse") {
    const u = r.next();
    const x = invert(T, u);
    state.draws.push(x);
    state.recent.push([u, x]);
    if (state.recent.length > 12) state.recent.shift();
    return { u, x, ok: true };
  }
  const x = r.uniform(shape.lo, shape.hi);
  const y = r.uniform(0, shape.top);
  const ok = y <= shape.f(x);
  state.tries++;
  if (ok) state.draws.push(x);
  if (state.points.length < 1200) state.points.push([x, y, ok]);
  return { x, y, ok };
}

export default {
  title: "From uniform numbers to any distribution",
  size: [620, 350],
  layout: "wide",
  legend: [["path", "the target"], ["active", "the latest draw"], ["done", "kept"], ["compare", "thrown away"]],
  code: ["inverse: u = uniform(0, 1)", "         x = where cumulative = u", "rejection: (x, y) = point in box", "           keep x if y < curve(x)"],
  fields: [
    { name: "method", label: "Method", type: "select", value: "inverse", options: [{ value: "inverse", label: "Inverse transform" }, { value: "rejection", label: "Rejection" }] },
    { name: "shape", label: "Target", type: "select", value: "exponential", options: Object.entries(SHAPES).map(([value, s]) => ({ value, label: s.label })) },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "d1", label: "Draw 1", primary: true }, { id: "d20", label: "Draw 20" }, { id: "d2000", label: "Draw 2,000" }],
  runLabel: "Clear",
  setup(params) {
    const shape = SHAPES[params.shape] || SHAPES.exponential;
    const method = params.method === "rejection" ? "rejection" : "inverse";
    const state = { shape, method, T: table(shape), r: rng(Number(params.seed) || 1), draws: [], recent: [], points: [], tries: 0 };
    const caption = method === "inverse"
      ? "The top curve climbs from 0 to 1: its height at x is the share of draws that should fall below x. To draw, pick a height uniformly at random on the left edge, go across to the curve, and drop down. Steep stretches of the curve catch many heights, so draws pile up there."
      : "The box encloses the target curve. To draw, throw a point evenly into the box. If it lands under the curve, keep its horizontal position. If not, throw it away and try again. Tall parts of the curve keep more points.";
    return { state, frames: [{ scene: draw(state, false), caption, line: method === "inverse" ? 1 : 3, panels: panels(state) }] };
  },
  act(id, state) {
    const n = { d1: 1, d20: 20, d2000: 2000 }[id];
    if (!n) return null;
    const frames = [];
    const inv = state.method === "inverse";
    if (n === 1) {
      const d = one(state);
      const caption = inv
        ? `The uniform number is ${fmt(d.u, 3)}. Going across at that height meets the curve above x = ${fmt(d.x, 2)}: exactly ${pct(d.u)} of the distribution lies below that value. That is the draw.`
        : `The point landed at x = ${fmt(d.x, 2)}, height ${fmt(d.y, 2)}. The curve there is ${fmt(state.shape.f(d.x), 2)} high, so the point is ${d.ok ? "under it: keep x" : "above it: throw it away"}.`;
      frames.push({ scene: draw(state, true), caption, line: inv ? 2 : 4, panels: panels(state) });
      return frames;
    }
    const parts = n === 20 ? [5, 5, 10] : [200, 600, 1200];
    for (const part of parts) {
      for (let i = 0; i < part; i++) one(state);
      const caption = inv
        ? `${big(state.draws.length)} draws. Every uniform number became one draw, and the histogram is filling in under the target curve.`
        : `${big(state.tries)} points thrown, ${big(state.draws.length)} kept (${pct(state.draws.length / state.tries)}). The kept share approaches the curve's area divided by the box's area. Everything above the curve is wasted work.`;
      frames.push({ scene: draw(state, false), caption, line: inv ? 2 : 4, panels: panels(state) });
    }
    return frames;
  },
};
