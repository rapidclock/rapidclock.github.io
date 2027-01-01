// Hamiltonian Monte Carlo in two dimensions. Contours show the target as a
// landscape (height = -log density). Each trajectory: flick the ball with a
// random momentum, simulate its glide step by step, then accept or reject by
// the change in total energy. The right-hand plot tracks that energy.
import { plot, rng } from "./engine.js";
import { fmt, linspace, contours } from "./ml-common.js";
import { curve, pct, big } from "./mc-common.js";

const gauss = (rho) => {
  const a = 1 / (1 - rho * rho);
  return {
    U: (x, y) => 0.5 * a * (x * x - 2 * rho * x * y + y * y),
    grad: (x, y) => [a * (x - rho * y), a * (y - rho * x)],
    x: [-3.4, 3.4], y: [-3.4, 3.4], levels: [0.5, 2, 4.5], start: [-1.5, -1.2], apart: rho ? 1.7 : 1.8, xl: "x", yl: "y", xt: [-3, 0, 3], yt: [-3, 0, 3],
  };
};
const TARGETS = {
  ridge: { label: "A diagonal ridge (correlation 0.9)", ...gauss(0.9) },
  round: { label: "A round bowl", ...gauss(0) },
  funnel: {
    label: "A funnel (a spread and what it controls)",
    U: (x, v) => (v * v) / 18 + v / 2 + 0.5 * x * x * Math.exp(-v),
    grad: (x, v) => [x * Math.exp(-v), v / 9 + 0.5 - 0.5 * x * x * Math.exp(-v)],
    x: [-9, 9], y: [-6.5, 5], levels: [-0.6, 0.4, 1.9, 3.9], start: [0.5, 1], apart: 6, xl: "x", yl: "v (log of x's variance)", xt: [-8, -4, 0, 4, 8], yt: [-6, -3, 0, 3],
  },
};

function simulate(T, q, p, step, steps, method) {
  let [x, y] = q;
  let [px, py] = p;
  const H = () => T.U(x, y) + 0.5 * (px * px + py * py);
  const path = [[x, y]];
  const energy = [H()];
  // A step that leaves the numbers a computer can hold is a divergence: keep
  // the part of the trajectory before it, and say that it happened.
  let diverged = false;
  const record = () => {
    const h = H();
    if (![x, y, h].every(Number.isFinite)) { diverged = true; return false; }
    path.push([x, y]); energy.push(h);
    return true;
  };
  if (method === "euler") {
    for (let i = 0; i < steps; i++) {
      const g = T.grad(x, y);
      x += step * px; y += step * py;
      px -= step * g[0]; py -= step * g[1];
      if (!record()) break;
    }
  } else {
    for (let i = 0; i < steps; i++) {
      let g = T.grad(x, y);
      px -= 0.5 * step * g[0]; py -= 0.5 * step * g[1];
      x += step * px; y += step * py;
      g = T.grad(x, y);
      px -= 0.5 * step * g[0]; py -= 0.5 * step * g[1];
      if (!record()) break;
    }
  }
  return { path, energy, diverged };
}

function draw(state, traj, upto, decided) {
  const T = state.T;
  const P = plot({ id: "p", x: 44, y: 20, w: 296, h: 280, xDomain: T.x, yDomain: T.y, xTicks: T.xt, yTicks: T.yt, xLabel: T.xl, yLabel: T.yl });
  const scene = [...P.prims];
  state.lines.forEach((l, i) => scene.push({ k: "path", id: `c${i}`, points: l.points.map(([u, v]) => [P.sx(u), P.sy(v)]), state: "muted", width: 1.1 }));
  const cl = ([u, v]) => [P.sx(Math.max(T.x[0], Math.min(T.x[1], u))), P.sy(Math.max(T.y[0], Math.min(T.y[1], v)))];
  const stride = Math.max(1, Math.floor(state.samples.length / 400));
  for (let i = 0; i < state.samples.length; i += stride) {
    const [sx, sy] = cl(state.samples[i]);
    scene.push({ k: "dot", id: `s${i}`, x: sx, y: sy, r: 2, state: "done", opacity: 0.6 });
  }
  const E = plot({ id: "e", x: 410, y: 40, w: 190, h: 150, xDomain: [0, Math.max(1, state.steps)], yDomain: [0, 1], xTicks: [0, state.steps], yTicks: [], xLabel: "step along the trajectory" });
  scene.push(...E.prims, { k: "text", id: "el", x: 505, y: 28, text: "total energy (should stay level)", size: 11, state: "muted" });
  if (traj) {
    const shown = traj.path.slice(0, upto + 1).map(cl);
    while (shown.length < traj.path.length) shown.push(shown[shown.length - 1]);
    scene.push({ k: "path", id: "traj", points: shown, state: decided === false ? "compare" : "path", width: 2 });
    traj.path.slice(0, upto + 1).forEach((pt, i) => { if (i > 0 && i < upto) { const [a, b] = cl(pt); scene.push({ k: "dot", id: `t${i}`, x: a, y: b, r: 2.4, state: "path" }); } });
    const [sx, sy] = cl(traj.path[0]);
    scene.push({ k: "edge", id: "flick", x1: sx, y1: sy, x2: sx + 26 * traj.p[0], y2: sy - 26 * traj.p[1], arrow: true, state: "active", width: 2 });
    scene.push({ k: "dot", id: "from", x: sx, y: sy, r: 5, state: "new" });
    const [bx, by] = cl(traj.path[upto]);
    scene.push({ k: "dot", id: "ball", x: bx, y: by, r: 6.5, state: decided === false ? "compare" : "active" });
    // Energy trace, drawn relative to the starting energy.
    const e0 = traj.energy[0];
    const span = Math.max(0.5, ...traj.energy.slice(0, upto + 1).map((e) => Math.abs(Math.min(e, e0 + 50) - e0))) * 1.3;
    const ey = (e) => 0.5 + 0.5 * Math.max(-1, Math.min(1, (e - e0) / span));
    scene.push({ k: "edge", id: "e0", x1: E.sx(0), y1: E.sy(0.5), x2: E.sx(state.steps), y2: E.sy(0.5), dashed: true, state: "muted" });
    const pts = traj.energy.slice(0, upto + 1).map((e, i) => [i, ey(e)]);
    if (pts.length > 1) scene.push(curve("etrace", pts, E, "active", { width: 2 }));
    scene.push({ k: "text", id: "espan", x: 600, y: E.sy(1) + 12, text: `${traj.energy.slice(0, upto + 1).some((e) => e - e0 > span) ? "over " : ""}+${fmt(span, 2)}`, size: 10.5, anchor: "end", state: "muted" }, { k: "text", id: "espan2", x: 600, y: E.sy(0) - 4, text: `−${fmt(span, 2)}`, size: 10.5, anchor: "end", state: "muted" });
  } else {
    const [bx, by] = cl(state.q);
    scene.push({ k: "dot", id: "ball", x: bx, y: by, r: 6.5, state: "new" });
  }
  const cutShort = traj && traj.diverged && upto === traj.path.length - 1;
  const dH = traj ? (cutShort ? Infinity : traj.energy[upto] - traj.energy[0]) : NaN;
  const panels = [
    { label: "energy change so far", value: traj ? (Math.abs(dH) > 1e4 ? "enormous" : fmt(dH, 3)) : "none yet", state: "active" },
    { label: "chance of accepting the end point", value: traj ? pct(Math.min(1, Math.exp(-dH)), 0) : "none yet" },
    { label: "draws recorded", value: big(state.samples.length) },
    { label: "trajectories accepted", value: state.total ? pct(state.accepted / state.total, 0) : "none yet", state: "done" },
  ];
  return { scene, panels };
}

function trajectory(state) {
  const p = [state.r.normal(), state.r.normal()];
  const t = simulate(state.T, state.q, p, state.step, state.steps, state.method);
  const dH = t.diverged ? Infinity : t.energy[t.energy.length - 1] - t.energy[0];
  const ok = Number.isFinite(dH) && state.r.next() < Math.exp(-dH);
  state.total++;
  if (ok) { state.q = t.path[t.path.length - 1]; state.accepted++; }
  state.samples.push(state.q);
  return { ...t, p, dH, ok };
}

const away = ({ path }) => Math.hypot(path.at(-1)[0] - path[0][0], path.at(-1)[1] - path[0][1]);

export default {
  title: "Flick, glide, accept",
  size: [620, 344],
  layout: "wide",
  legend: [["muted", "target (contours of height)"], ["new", "start"], ["active", "flick, ball and energy"], ["path", "trajectory"], ["done", "draws recorded"]],
  code: ["p = random flick", "glide: leapfrog steps", "ΔH = energy(end) − energy(start)", "accept with prob min(1, e^−ΔH)"],
  fields: [
    { name: "target", label: "Target", type: "select", value: "ridge", options: Object.entries(TARGETS).map(([value, t]) => ({ value, label: t.label })) },
    { name: "method", label: "Simulate with", type: "select", value: "leapfrog", options: [{ value: "leapfrog", label: "Leapfrog" }, { value: "euler", label: "Euler (the naive way)" }] },
    { name: "step", label: "Step size", type: "range", min: 0.02, max: 0.8, step: 0.02, value: 0.2, format: (v) => fmt(Number(v), 2) },
    { name: "steps", label: "Steps per trajectory", type: "range", min: 1, max: 60, step: 1, value: 20 },
    { name: "seed", label: "Seed", type: "number", value: 4 },
  ],
  actions: [{ id: "one", label: "One trajectory", primary: true }, { id: "batch", label: "Run 200 trajectories" }],
  runLabel: "Start over",
  setup(params) {
    const T = TARGETS[params.target] || TARGETS.ridge;
    const lines = contours(T.U, T.x, T.y, T.levels, 56);
    const state = { T, lines, method: params.method === "euler" ? "euler" : "leapfrog", step: Number(params.step) || 0.2, steps: Math.max(1, Math.round(Number(params.steps) || 20)), r: rng(Number(params.seed) || 4), q: [...T.start], samples: [], accepted: 0, total: 0 };
    const v = draw(state, null, 0, null);
    return { state, frames: [{ scene: v.scene, caption: "Read the contours as a landscape: the target's most probable region is the valley floor, and improbable regions are high ground. The ball sits at the violet dot. Each trajectory gives it a random flick and lets it glide without friction.", line: 1, panels: v.panels }] };
  },
  act(id, state) {
    if (id === "one") {
      const before = { ...state, samples: state.samples.slice(), accepted: state.accepted, total: state.total };
      const t = trajectory(state);
      const n = t.path.length - 1;
      const frames = [];
      const view = { ...before };
      const a = draw(view, t, 0, null);
      frames.push({ scene: a.scene, caption: `A random flick: the amber arrow is the momentum. Total energy is height plus energy of motion, and a perfect simulation would keep it constant.`, line: 1, panels: a.panels });
      const hops = Math.min(n, 12);
      for (let k = 1; k <= hops; k++) {
        const upto = Math.round((k * n) / hops);
        const f = draw(view, t, upto, null);
        frames.push({ scene: f.scene, caption: `Gliding: step ${upto} of ${n}. The ball speeds up downhill and slows as it climbs. Watch the energy trace on the right.`, line: 2, panels: f.panels });
      }
      const z = draw(state, t, n, t.ok);
      const size = Math.abs(t.dH) > 1e4 ? "The simulation has blown up: the energy error is enormous. This is a divergence" : `The energy changed by ${fmt(t.dH, 3)}, so the end point is accepted with probability ${pct(Math.min(1, Math.exp(-t.dH)), 0)}`;
      frames.push({ scene: z.scene, caption: `${size}. ${t.ok ? `Accepted: the end point is the next draw, ${fmt(away(t), 2)} from the start.` : "Rejected: the ball goes back to the start, which is recorded again."}`, line: 4, panels: z.panels });
      return frames;
    }
    if (id !== "batch") return null;
    let hop = 0, moves = 0;
    for (let i = 0; i < 200; i++) { const t = trajectory(state); if (t.ok) { hop += away(t); moves++; } }
    hop /= moves || 1;
    const v = draw(state, null, 0, null);
    const rate = state.accepted / state.total;
    const note = rate < 0.3 ? "Most trajectories are being rejected: the simulation's energy error is too large. Reduce the step size, or switch from Euler to leapfrog." : hop < 0.4 * state.T.apart ? `An accepted trajectory ends only ${fmt(hop, 2)} from its start on average. ${state.step * state.steps < 2 ? "It is a short hop, and the sampler is back to a random walk." : "The ball has swung back, and most of the glide is wasted."}` : `An accepted trajectory ends ${fmt(hop, 1)} from its start on average. Two independent draws are about ${state.T.apart} apart${hop > 1.3 * state.T.apart ? ", so the ball keeps landing on the opposite side" : ""}.`;
    return [{ scene: v.scene, caption: `200 more trajectories. ${note}`, line: 4, panels: v.panels }];
  },
};
