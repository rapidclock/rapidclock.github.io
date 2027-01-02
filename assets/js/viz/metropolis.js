// Random-walk Metropolis on one unknown between 0 and 1. The top plot shows the
// target curve (known only up to scale), the histogram of every value the chain
// has recorded, and the current step's proposal. The bottom plot is the trace:
// the chain's value against step number.
import { plot, rng } from "./engine.js";
import { fmt, linspace } from "./ml-common.js";
import { bellPdf, curve, histogram, pct, big } from "./mc-common.js";

const TARGETS = {
  coin: { label: "One bump: the coin posterior", f: (t) => t ** 7 * (1 - t) ** 3 },
  near: { label: "Two bumps, close together", f: (t) => bellPdf(t, 0.3, 0.07) + bellPdf(t, 0.62, 0.07) },
  far: { label: "Two bumps, far apart", f: (t) => bellPdf(t, 0.15, 0.03) + 0.6 * bellPdf(t, 0.85, 0.03) },
};
const GRID = linspace(0, 1, 301);
const density = (key) => {
  const f = TARGETS[key].f;
  const raw = GRID.map((t) => (t <= 0 || t >= 1 ? 0 : f(t)));
  const area = raw.reduce((s, v) => s + v, 0) / (GRID.length - 1);
  return raw.map((v) => v / area);
};

function draw(state, move) {
  const dens = state.dens;
  const top = Math.max(...dens) * 1.12;
  const A = plot({ id: "a", x: 50, y: 22, w: 540, h: 170, xDomain: [0, 1], yDomain: [0, top], xTicks: [0, 0.25, 0.5, 0.75, 1], yTicks: [] });
  const n = state.chain.length;
  const T = plot({ id: "t", x: 50, y: 232, w: 540, h: 96, xDomain: [0, Math.max(200, n)], yDomain: [0, 1], xTicks: [0, Math.max(200, n)], yTicks: [0, 0.5, 1], xLabel: "step" });
  const scene = [...A.prims, ...T.prims];
  if (n >= 30) scene.push(...histogram("h", state.chain, A, { lo: 0, hi: 1, bins: 40, state: "done", top, opacity: 0.55 }).prims);
  scene.push(curve("target", GRID.map((t, i) => [t, dens[i]]), A, "path", { width: 2.5 }));
  // Trace, thinned so that long runs stay light to draw.
  const stride = Math.max(1, Math.floor(n / 600));
  const pts = [];
  for (let i = 0; i < n; i += stride) pts.push([i, state.chain[i]]);
  if (pts.length > 1) scene.push(curve("trace", pts, T, "path", { width: 1.2 }));
  scene.push({ k: "text", id: "tlab", x: 590, y: 222, text: "the chain's value at each step", size: 11, anchor: "end", state: "muted" });
  const cx = A.sx(state.x);
  const base = A.sy(0);
  if (move) {
    const px = A.sx(Math.max(-0.04, Math.min(1.04, move.proposal)));
    scene.push({ k: "edge", id: "hop", x1: A.sx(move.from), y1: base + 14, x2: px, y2: base + 14, arrow: true, bend: -18, state: move.stage === "propose" ? "active" : move.accepted ? "done" : "compare" });
    scene.push({ k: "dot", id: "prop", x: px, y: base, r: 6, state: move.stage === "propose" ? "active" : move.accepted ? "done" : "compare" });
    if (move.inside) scene.push({ k: "edge", id: "ph", x1: px, y1: base, x2: px, y2: A.sy(move.dNew), dashed: true, state: "active" });
    scene.push({ k: "edge", id: "ch", x1: A.sx(move.from), y1: base, x2: A.sx(move.from), y2: A.sy(move.dOld), dashed: true, state: "new" });
    scene.push({ k: "dot", id: "cur", x: A.sx(move.stage === "propose" ? move.from : state.x), y: base, r: 6, state: "new" });
  } else {
    scene.push({ k: "dot", id: "cur", x: cx, y: base, r: 6, state: "new" });
  }
  const mean = n ? state.chain.reduce((s, v) => s + v, 0) / n : NaN;
  const panels = [
    { label: "steps recorded", value: big(n) },
    { label: "proposals accepted", value: n > 1 ? pct(state.accepted / Math.max(1, n - 1), 0) : "none yet", state: "done" },
    { label: "mean of the chain", value: n ? fmt(mean, 3) : "none yet", state: "path" },
    { label: "true mean of the target", value: fmt(state.trueMean, 3) },
  ];
  return { scene, panels };
}

function step(state) {
  const from = state.x;
  const proposal = from + state.step * state.r.normal();
  const inside = proposal > 0 && proposal < 1;
  const f = TARGETS[state.key].f;
  const ratio = inside ? f(proposal) / f(from) : 0;
  const u = state.r.next();
  const accepted = u < ratio;
  if (accepted) { state.x = proposal; state.accepted++; }
  state.chain.push(state.x);
  const scale = state.scale;
  return { from, proposal, inside, ratio, u, accepted, dOld: f(from) * scale, dNew: inside ? f(proposal) * scale : 0 };
}

export default {
  title: "A random walk that maps a curve",
  size: [620, 384],
  layout: "wide",
  legend: [["path", "target curve"], ["done", "where the chain has been"], ["new", "current value"], ["active", "proposal"], ["compare", "rejected"]],
  code: ["propose = current + step × noise", "ratio = f(propose) / f(current)", "if random() < ratio: move", "record the current value"],
  fields: [
    { name: "target", label: "Target", type: "select", value: "coin", options: Object.entries(TARGETS).map(([value, t]) => ({ value, label: t.label })) },
    { name: "step", label: "Step size", type: "range", min: 0.01, max: 1, step: 0.01, value: 0.3, format: (v) => fmt(Number(v), 2) },
    { name: "start", label: "Start at", type: "range", min: 0.02, max: 0.98, step: 0.02, value: 0.04, format: (v) => fmt(Number(v), 2) },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "one", label: "One step", primary: true }, { id: "batch", label: "Run 200 steps" }, { id: "long", label: "Run 5,000 steps" }],
  runLabel: "Start over",
  setup(params) {
    const key = TARGETS[params.target] ? params.target : "coin";
    const dens = density(key);
    const f = TARGETS[key].f;
    const rawArea = GRID.reduce((s, t) => s + (t <= 0 || t >= 1 ? 0 : f(t)), 0) / (GRID.length - 1);
    const trueMean = GRID.reduce((s, t, i) => s + t * dens[i], 0) / (GRID.length - 1);
    const x = Number(params.start) || 0.04;
    const state = { key, dens, scale: 1 / rawArea, trueMean, x, step: Number(params.step) || 0.3, r: rng(Number(params.seed) || 1), chain: [x], accepted: 0 };
    const v = draw(state, null);
    return { state, frames: [{ scene: v.scene, caption: `The curve is the target. The sampler never sees it whole: it can only ask for the curve's height at one point at a time. The violet dot is the chain's current value, ${fmt(x, 2)}. Press One step to watch a proposal being judged.`, line: 1, panels: v.panels }] };
  },
  act(id, state) {
    if (id === "one") {
      const m = step(state);
      const a = draw({ ...state, x: m.from, chain: state.chain.slice(0, -1), accepted: state.accepted - (m.accepted ? 1 : 0) }, { ...m, stage: "propose" });
      const b = draw(state, { ...m, stage: "decide" });
      const where = m.inside ? `The curve there is ${fmt(m.ratio, 2)} times as high as at the current value` : "That is outside the possible range, where the curve is zero, so the ratio is 0";
      const rule = !m.inside ? "The proposal is rejected." : m.ratio >= 1 ? "Uphill moves are always accepted." : `A random number between 0 and 1 came up ${fmt(m.u, 2)}, which is ${m.accepted ? "below" : "above"} the ratio, so the move is ${m.accepted ? "accepted" : "rejected"}.`;
      return [
        { scene: a.scene, caption: `Propose a move from ${fmt(m.from, 3)} to ${fmt(m.proposal, 3)}. ${where}.`, line: 2, panels: a.panels },
        { scene: b.scene, caption: `${rule} ${m.accepted ? "The chain moves" : "The chain stays, and the current value is recorded again"}. The histogram and the trace gain one entry either way.`, line: m.accepted ? 3 : 4, panels: b.panels },
      ];
    }
    const n = id === "batch" ? 200 : id === "long" ? 5000 : 0;
    if (!n) return null;
    for (let i = 0; i < n; i++) step(state);
    const v = draw(state, null);
    const rate = state.accepted / (state.chain.length - 1);
    const hint = rate > 0.8 ? "Almost every proposal is accepted because the steps are tiny, so the chain crawls: look at how slowly the trace wanders." : rate < 0.1 ? "Almost every proposal is rejected because the steps overshoot, so the trace is made of long flat stretches." : state.key === "coin" ? "The trace looks like noise with no trend: a chain that is moving freely through the target." : "Does the histogram cover the whole curve, or only a part of it?";
    return [{ scene: v.scene, caption: `${big(n)} more steps. The histogram is every value recorded so far, repeats included. ${hint}`, line: 4, panels: v.panels }];
  },
};
