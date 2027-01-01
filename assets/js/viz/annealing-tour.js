// Simulated annealing on a travelling-salesman tour. Left: the cities and the
// current tour. Right: the tour's length over the run, with the temperature.
// Each press advances the schedule and plays back snapshots of the tour.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { curve, pct, big } from "./mc-common.js";

const TOTAL = 60000;
const MODES = {
  anneal: { label: "Annealing: hot to cold", t0: 0.3, t1: 0.001 },
  greedy: { label: "Greedy: only ever accept improvements", t0: 1e-9, t1: 1e-9 },
  hot: { label: "Stay hot", t0: 0.15, t1: 0.15 },
  quench: { label: "Start cool", t0: 0.01, t1: 0.001 },
};

function layout(kind, n, r) {
  if (kind === "circle") {
    const order = r.shuffle(Array.from({ length: n }, (_, i) => i));
    return order.map((i) => [0.5 + 0.44 * Math.cos((2 * Math.PI * i) / n), 0.5 + 0.44 * Math.sin((2 * Math.PI * i) / n)]);
  }
  return Array.from({ length: n }, () => [0.04 + 0.92 * r.next(), 0.04 + 0.92 * r.next()]);
}
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
const tourLength = (pts, order) => order.reduce((s, c, k) => s + dist(pts[c], pts[order[(k + 1) % order.length]]), 0);

function advance(state, moves) {
  const { pts, order } = state;
  const n = order.length;
  let uphill = 0;
  let uphillTaken = 0;
  for (let m = 0; m < moves && state.done < TOTAL; m++) {
    const T = state.mode.t0 * (state.mode.t1 / state.mode.t0) ** (state.done / TOTAL);
    const i = Math.floor(state.r.next() * (n - 2));
    const j = Math.min(n - 1, i + 2 + Math.floor(state.r.next() * (n - i - 2)));
    const a = pts[order[i]];
    const b = pts[order[i + 1]];
    const c = pts[order[j]];
    const d = pts[order[(j + 1) % n]];
    const change = dist(a, c) + dist(b, d) - dist(a, b) - dist(c, d);
    if (change > 1e-12) uphill++;
    if (change <= 0 || state.r.next() < Math.exp(-change / T)) {
      if (change > 1e-12) uphillTaken++;
      for (let lo = i + 1, hi = j; lo < hi; lo++, hi--) { const t = order[lo]; order[lo] = order[hi]; order[hi] = t; }
      state.length += change;
      if (state.length < state.best) state.best = state.length;
    }
    state.done++;
    if (state.done % 300 === 0) state.trace.push([state.done, state.length]);
    state.T = T;
  }
  state.uphill = uphill ? uphillTaken / uphill : 0;
}

function draw(state) {
  const scene = [];
  const X = (p) => 30 + p[0] * 300;
  const Y = (p) => 14 + (1 - p[1]) * 300;
  const path = state.order.map((c) => [X(state.pts[c]), Y(state.pts[c])]);
  scene.push({ k: "box", id: "map", x: 30, y: 14, w: 300, h: 300, state: "muted", opacity: 0.18 });
  scene.push({ k: "path", id: "tour", points: path, closed: true, state: "path", width: 1.8 });
  state.pts.forEach((p, i) => scene.push({ k: "dot", id: `c${i}`, x: X(p), y: Y(p), r: 3.4, state: "new" }));
  const top = state.start * 1.05;
  const P = plot({ id: "l", x: 392, y: 30, w: 208, h: 190, xDomain: [0, TOTAL], yDomain: [0, top], xTicks: [0, TOTAL], yTicks: [0, top], format: (v) => (v > 1000 ? big(v) : fmt(v, 1)), xLabel: "moves tried" });
  scene.push(...P.prims, { k: "text", id: "ll", x: 496, y: 18, text: "tour length (solid), temperature (dashed)", size: 10.5, state: "muted" });
  if (state.trace.length > 1) scene.push(curve("len", state.trace, P, "path", { width: 2 }));
  const tmax = Math.max(state.mode.t0, 1e-6);
  const temps = [];
  for (let k = 0; k <= 40; k++) { const m = (k / 40) * TOTAL; temps.push([m, (top * 0.95 * state.mode.t0 * (state.mode.t1 / state.mode.t0) ** (m / TOTAL)) / tmax]); }
  if (state.mode.t0 > 1e-6) scene.push(curve("temp", temps, P, "active", { width: 1.6, dashed: true }));
  scene.push({ k: "edge", id: "now", x1: P.sx(state.done), y1: 30, x2: P.sx(state.done), y2: 220, state: "muted", dashed: true });
  if (state.known) scene.push({ k: "edge", id: "opt", x1: P.sx(0), y1: P.sy(state.known), x2: P.sx(TOTAL), y2: P.sy(state.known), state: "done", dashed: true }, { k: "text", id: "optl", x: P.sx(TOTAL) - 4, y: P.sy(state.known) - 6, text: "shortest possible", size: 10.5, anchor: "end", state: "done" });
  const panels = [
    { label: "moves tried", value: `${big(state.done)} of ${big(TOTAL)}` },
    { label: "temperature", value: state.mode.t0 < 1e-6 ? "zero" : fmt(state.T ?? state.mode.t0, 4), state: "active" },
    { label: "tour length now (best seen)", value: `${fmt(state.length, 3)} (${fmt(state.best, 3)})`, state: "path" },
    { label: "uphill moves accepted lately", value: state.done ? pct(state.uphill, 0) : "none yet", state: "compare" },
  ];
  return { scene, panels };
}

export default {
  title: "Cooling a tour",
  size: [620, 330],
  layout: "wide",
  legend: [["new", "cities"], ["path", "current tour and its length"], ["active", "temperature"], ["done", "shortest possible (circle only)"]],
  code: ["pick a stretch; try reversing it", "shorter? accept", "longer? accept with e^(−Δ/T)", "lower T a little; repeat"],
  fields: [
    { name: "mode", label: "Schedule", type: "select", value: "anneal", options: Object.entries(MODES).map(([value, m]) => ({ value, label: m.label })) },
    { name: "cities", label: "Cities", type: "select", value: "random", options: [{ value: "random", label: "60 at random" }, { value: "circle", label: "40 on a circle (answer known)" }] },
    { name: "seed", label: "Seed", type: "number", value: 2 },
  ],
  actions: [{ id: "some", label: "Try 6,000 moves", primary: true }, { id: "rest", label: "Run to the end" }],
  runLabel: "Start over",
  setup(params) {
    const r = rng(Number(params.seed) || 2);
    const circle = params.cities === "circle";
    const n = circle ? 40 : 60;
    const pts = layout(circle ? "circle" : "random", n, r);
    const order = Array.from({ length: n }, (_, i) => i);
    const length = tourLength(pts, order);
    const state = { r, pts, order, length, best: length, start: length, done: 0, trace: [[0, length]], mode: MODES[params.mode] || MODES.anneal, uphill: 0, known: circle ? 40 * 2 * 0.44 * Math.sin(Math.PI / 40) : null };
    const v = draw(state);
    return { state, frames: [{ scene: v.scene, caption: `${n} cities joined in a random order: a tour of length ${fmt(length, 1)}. One move picks a stretch of the tour and reverses it, which replaces two roads with two others. The schedule decides how often a move that lengthens the tour is accepted.`, line: 1, panels: v.panels }] };
  },
  act(id, state) {
    if (state.done >= TOTAL) return [{ ...(() => { const v = draw(state); return { scene: v.scene, panels: v.panels }; })(), caption: "The schedule is finished. Press Start over to run again, or change the schedule or the seed.", line: 4 }];
    const chunk = id === "some" ? 6000 : id === "rest" ? TOTAL - state.done : 0;
    if (!chunk) return null;
    const frames = [];
    const parts = id === "some" ? 6 : 12;
    for (let k = 0; k < parts; k++) {
      advance(state, Math.ceil(chunk / parts));
      const v = draw(state);
      const hot = state.uphill > 0.5;
      const cold = state.uphill < 0.02;
      const steady = state.mode.t0 > 1e-6 && state.mode.t0 === state.mode.t1; // "Stay hot": the temperature never falls
      const note = state.mode.t0 < 1e-6 ? "No uphill move is ever accepted, so the tour can only untangle until no single reversal helps, and then it is stuck." : steady ? "The temperature stays where it is. Enough uphill moves are accepted to undo each improvement, so the tour never settles." : hot ? "Hot: most uphill moves are accepted. The tour is being shuffled, and long crossings come and go." : cold ? "Cold: almost no uphill moves are accepted. The tour is now only being polished." : "Cooling: big mistakes are being refused, and small ones are still allowed, which lets the tour work its way out of poor arrangements.";
      frames.push({ scene: v.scene, caption: `${big(state.done)} moves tried. ${note}`, line: hot || steady ? 3 : cold ? 2 : 4, panels: v.panels });
    }
    return frames;
  },
};
