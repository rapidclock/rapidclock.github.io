// Gibbs sampling on two correlated bell-curve variables. Each update holds one
// coordinate fixed, shows the target along that line (a bell curve), and draws
// the other coordinate from it. The path is a staircase. On the right: the
// trace of x and the histogram of x against its true curve.
import { plot, rng } from "./engine.js";
import { fmt, linspace } from "./ml-common.js";
import { bellPdf, curve, histogram, big } from "./mc-common.js";

const LIM = 3.4;

function ellipse(id, rho, r, P) {
  const pts = linspace(0, 2 * Math.PI, 73).map((a) => {
    const u = r * Math.sqrt(1 + rho) * Math.cos(a);
    const v = r * Math.sqrt(1 - rho) * Math.sin(a);
    return [P.sx((u + v) / Math.SQRT2), P.sy((u - v) / Math.SQRT2)];
  });
  return { k: "path", id, points: pts, closed: true, state: "muted", width: 1.2 };
}

function draw(state, show) {
  const { rho } = state;
  const P = plot({ id: "p", x: 40, y: 20, w: 290, h: 290, xDomain: [-LIM, LIM], yDomain: [-LIM, LIM], xTicks: [-3, 0, 3], yTicks: [-3, 0, 3], xLabel: "x", yLabel: "y" });
  const n = state.xs.length;
  const T = plot({ id: "t", x: 384, y: 30, w: 216, h: 104, xDomain: [0, Math.max(100, n)], yDomain: [-LIM, LIM], xTicks: [0, Math.max(100, n)], yTicks: [-3, 0, 3] });
  const H = plot({ id: "h", x: 384, y: 186, w: 216, h: 104, xDomain: [-LIM, LIM], yDomain: [0, 0.6], xTicks: [-3, 0, 3], yTicks: [] });
  const scene = [...P.prims, ...T.prims, ...H.prims, ellipse("e1", rho, 1, P), ellipse("e2", rho, 2, P)];
  scene.push({ k: "text", id: "tl", x: 492, y: 20, text: "x after each sweep", size: 11, state: "muted" }, { k: "text", id: "hl", x: 492, y: 176, text: "all x values, against the truth", size: 11, state: "muted" });
  // Visited points (thinned) and the recent staircase.
  const stride = Math.max(1, Math.floor(n / 500));
  for (let i = 0; i < n; i += stride) scene.push({ k: "dot", id: `v${i}`, x: P.sx(state.xs[i]), y: P.sy(state.ys[i]), r: 1.8, state: "done", opacity: 0.55 });
  const trail = state.trail.slice(-25);
  trail.forEach((seg, i) => scene.push({ k: "edge", id: `s${i}`, x1: P.sx(seg[0]), y1: P.sy(seg[1]), x2: P.sx(seg[2]), y2: P.sy(seg[3]), state: "path", width: 1.4, opacity: 0.35 + 0.65 * (i + 1) / trail.length }));
  if (show) {
    const spread = Math.sqrt(1 - rho * rho);
    if (show.axis === "x") {
      const yy = P.sy(show.fixed);
      scene.push({ k: "edge", id: "line", x1: P.sx(-LIM), y1: yy, x2: P.sx(LIM), y2: yy, dashed: true, state: "active" });
      const pts = linspace(-LIM, LIM, 121).map((v) => [P.sx(v), yy - 34 * bellPdf(v, show.centre, spread) * spread * 2.5]);
      scene.push({ k: "path", id: "cond", points: pts, state: "active", width: 2 });
    } else {
      const xx = P.sx(show.fixed);
      scene.push({ k: "edge", id: "line", x1: xx, y1: P.sy(-LIM), x2: xx, y2: P.sy(LIM), dashed: true, state: "active" });
      const pts = linspace(-LIM, LIM, 121).map((v) => [xx + 34 * bellPdf(v, show.centre, spread) * spread * 2.5, P.sy(v)]);
      scene.push({ k: "path", id: "cond", points: pts, state: "active", width: 2 });
    }
  }
  scene.push({ k: "dot", id: "cur", x: P.sx(Math.max(-LIM, Math.min(LIM, state.x))), y: P.sy(Math.max(-LIM, Math.min(LIM, state.y))), r: 6, state: "new" });
  if (n > 1) {
    const s2 = Math.max(1, Math.floor(n / 400));
    const pts = [];
    for (let i = 0; i < n; i += s2) pts.push([i, state.xs[i]]);
    scene.push(curve("trace", pts, T, "path", { width: 1.2 }));
  }
  if (n >= 30) scene.push(...histogram("hx", state.xs, H, { lo: -LIM, hi: LIM, bins: 34, state: "done", top: 0.6, opacity: 0.55 }).prims);
  scene.push(curve("truth", linspace(-LIM, LIM, 101).map((v) => [v, bellPdf(v)]), H, "path", { width: 2 }));
  const m = n ? state.xs.reduce((s, v) => s + v, 0) / n : 0;
  const sd = n > 1 ? Math.sqrt(state.xs.reduce((s, v) => s + (v - m) ** 2, 0) / (n - 1)) : NaN;
  const tau = (1 + rho * rho) / (1 - rho * rho);
  const panels = [
    { label: "sweeps", value: big(n) },
    { label: "mean of x (target 0)", value: n ? fmt(m, 2) : "none yet", state: "path" },
    { label: "spread of x (target 1)", value: n > 1 ? fmt(sd, 2) : "none yet", state: "path" },
    { label: "sweeps per independent draw", value: fmt(tau, 1), state: tau > 20 ? "compare" : "done" },
  ];
  return { scene, panels };
}

function half(state, axis) {
  const spread = Math.sqrt(1 - state.rho ** 2);
  const from = [state.x, state.y];
  if (axis === "x") state.x = state.rho * state.y + spread * state.r.normal();
  else state.y = state.rho * state.x + spread * state.r.normal();
  state.trail.push([from[0], from[1], state.x, state.y]);
  if (state.trail.length > 60) state.trail.shift();
}

export default {
  title: "One coordinate at a time",
  size: [620, 356],
  layout: "wide",
  legend: [["muted", "target (contours)"], ["new", "current point"], ["active", "target along the line"], ["path", "recent moves"], ["done", "points recorded"]],
  code: ["hold y; draw x from p(x | y)", "hold x; draw y from p(y | x)", "record the point (x, y)", "repeat"],
  fields: [
    { name: "rho", label: "Correlation", type: "range", min: 0, max: 0.99, step: 0.01, value: 0.8, format: (v) => fmt(Number(v), 2) },
    { name: "seed", label: "Seed", type: "number", value: 2 },
  ],
  actions: [{ id: "one", label: "One update", primary: true }, { id: "batch", label: "Run 100 sweeps" }, { id: "long", label: "Run 2,000 sweeps" }],
  runLabel: "Start over",
  setup(params) {
    const rho = Math.max(0, Math.min(0.99, Number(params.rho)));
    const state = { rho, r: rng(Number(params.seed) || 2), x: -2.6, y: 2.6, xs: [], ys: [], trail: [], next: "x" };
    const v = draw(state, null);
    return { state, frames: [{ scene: v.scene, caption: (rho === 0 ? "The circles outline the target: two variables that have nothing to do with each other." : "The ellipses outline the target: two variables that tend to be high or low together.") + " The chain starts at the violet dot, well off the target. Each update will change one coordinate and leave the other alone.", line: 1, panels: v.panels }] };
  },
  act(id, state) {
    const spread = Math.sqrt(1 - state.rho ** 2);
    if (id === "one") {
      const axis = state.next;
      const fixed = axis === "x" ? state.y : state.x;
      const centre = state.rho * fixed;
      const other = axis === "x" ? "y" : "x";
      const a = draw(state, { axis, fixed, centre });
      half(state, axis);
      if (axis === "y") { state.xs.push(state.x); state.ys.push(state.y); }
      state.next = other;
      const b = draw(state, { axis, fixed, centre });
      return [
        { scene: a.scene, caption: `Hold ${other} fixed at ${fmt(fixed, 2)}. Along the dashed line the target is a bell curve centred at ${fmt(state.rho, 2)} × ${fmt(fixed, 2)} = ${fmt(centre, 2)}, with spread ${fmt(spread, 2)}. That is the distribution of ${axis} given ${other}.`, line: axis === "x" ? 1 : 2, panels: a.panels },
        { scene: b.scene, caption: `Draw the new ${axis} from that curve: ${fmt(axis === "x" ? state.x : state.y, 2)}. There is nothing to accept or reject. ${axis === "y" ? "Both coordinates have now been updated, which completes one sweep, and the point is recorded." : "Next, y is updated with this new x held fixed."}`, line: axis === "y" ? 3 : 1, panels: b.panels },
      ];
    }
    const n = id === "batch" ? 100 : id === "long" ? 2000 : 0;
    if (!n) return null;
    for (let i = 0; i < n; i++) {
      if (state.next === "x") half(state, "x");
      half(state, "y");
      state.next = "x";
      state.xs.push(state.x);
      state.ys.push(state.y);
    }
    const v = draw(state, null);
    const tau = (1 + state.rho ** 2) / (1 - state.rho ** 2);
    const note = tau > 20 ? `With a correlation of ${fmt(state.rho, 2)} the target is a narrow diagonal ridge, and moves parallel to the axes can only take tiny steps along it. Look at the trace: slow waves instead of noise.` : tau > 5 ? `With a correlation of ${fmt(state.rho, 2)} a move covers only part of the target, so one independent draw takes about ${fmt(tau, 0)} sweeps. The trace wanders more than noise would.` : "The moves are large compared with the target, so the trace looks like noise and the histogram fills in quickly.";
    return [{ scene: v.scene, caption: `${big(n)} more sweeps. ${note}`, line: 4, panels: v.panels }];
  },
};
