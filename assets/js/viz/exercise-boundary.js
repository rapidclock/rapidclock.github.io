// Longstaff-Schwartz, one date at a time. A put on a share may be exercised on
// any of ten dates. Working backwards, at each date the paths where exercising
// pays are plotted: price now against what the path goes on to deliver. A curve
// through that cloud estimates the value of waiting. Where the value of
// exercising (a straight line) is above the curve, exercise. The crossing is
// the exercise boundary for that date.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { big } from "./mc-common.js";

const S0 = 36;
const K = 40;
const R = 0.06;
const VOL = 0.2;
const DATES = 10;
const DT = 1 / DATES;
const DISC = Math.exp(-R * DT);

function treeValue() {
  const per = 60;
  const steps = DATES * per;
  const dt = 1 / steps;
  const up = Math.exp(VOL * Math.sqrt(dt));
  const p = (Math.exp(R * dt) - 1 / up) / (up - 1 / up);
  const d = Math.exp(-R * dt);
  let v = Array.from({ length: steps + 1 }, (_, j) => Math.max(K - S0 * up ** (2 * j - steps), 0));
  for (let s = steps - 1; s >= 0; s--) {
    const next = new Array(s + 1);
    for (let j = 0; j <= s; j++) {
      next[j] = d * (p * v[j + 1] + (1 - p) * v[j]);
      if (s % per === 0 && s > 0) next[j] = Math.max(next[j], K - S0 * up ** (2 * j - s));
    }
    v = next;
  }
  return v[0];
}

function solve(A, b) {
  const n = b.length;
  const M = A.map((row, i) => [...row, b[i]]);
  for (let c = 0; c < n; c++) {
    let piv = c;
    for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[piv][c])) piv = r;
    [M[c], M[piv]] = [M[piv], M[c]];
    if (Math.abs(M[c][c]) < 1e-12) return null;
    for (let r = 0; r < n; r++) if (r !== c) { const f = M[r][c] / M[c][c]; for (let k = c; k <= n; k++) M[r][k] -= f * M[c][k]; }
  }
  return M.map((row, i) => row[n] / row[i]);
}

function fit(xs, ys, degree) {
  const m = degree + 1;
  const A = Array.from({ length: m }, () => new Array(m).fill(0));
  const b = new Array(m).fill(0);
  xs.forEach((x, i) => { const u = x / K; const f = [1, u, u * u].slice(0, m); for (let r = 0; r < m; r++) { b[r] += f[r] * ys[i]; for (let c = 0; c < m; c++) A[r][c] += f[r] * f[c]; } });
  const coef = solve(A, b);
  return coef ? (x) => { const u = x / K; return coef.reduce((s, c, i) => s + c * u ** i, 0); } : null;
}

function stepBack(state) {
  const date = state.date - 1; // 1-based date being decided
  const col = date - 1;
  for (let i = 0; i < state.n; i++) state.cash[i] *= DISC;
  const idx = [];
  for (let i = 0; i < state.n; i++) if (state.paths[i][col] < K) idx.push(i);
  const xs = idx.map((i) => state.paths[i][col]);
  const ys = idx.map((i) => state.cash[i]);
  const curve = idx.length > 3 ? fit(xs, ys, state.degree) : null;
  let boundary = null;
  const exercised = new Set();
  if (curve) {
    idx.forEach((i) => { const x = state.paths[i][col]; if (K - x > curve(x)) { exercised.add(i); state.cash[i] = K - x; } });
    for (let x = K; x >= 20; x -= 0.02) if (K - x > curve(x)) { boundary = x; break; }
  }
  state.date = date;
  state.boundary[date] = boundary;
  return { date, xs, ys, idx, curve, boundary, exercised };
}

function draw(state, step, stage) {
  const scene = [];
  const P = plot({ id: "s", x: 46, y: 26, w: 300, h: 208, xDomain: [24, 40], yDomain: [0, 16], xTicks: [24, 28, 32, 36, 40], yTicks: [0, 4, 8, 12, 16], xLabel: "share price at this date", format: (v) => String(Math.round(v)) });
  scene.push(...P.prims);
  scene.push({ k: "text", id: "st", x: 196, y: 14, text: step ? `date ${step.date} of ${DATES}: paths where exercising pays` : "choose a date by stepping back", size: 11, state: "muted" });
  scene.push({ k: "path", id: "ex", points: [[P.sx(24), P.sy(16)], [P.sx(40), P.sy(0)]], state: "compare", width: 1.6 });
  scene.push({ k: "text", id: "exT", x: P.sx(39.8), y: P.sy(15.2), text: "red line: exercise now, 40 − price", size: 10.5, anchor: "end", state: "compare" });
  if (step) {
    const show = Math.min(step.idx.length, 260);
    for (let j = 0; j < show; j++) {
      const x = step.xs[j];
      const y = Math.min(16, step.ys[j]);
      if (x < 24) continue;
      const ex = stage >= 3 && step.exercised.has(step.idx[j]);
      scene.push({ k: "dot", id: `d${j}`, x: P.sx(x), y: P.sy(y), r: 2.2, state: ex ? "compare" : "path", opacity: 0.6 });
    }
    if (stage >= 2 && step.curve) {
      const pts = [];
      for (let x = 24; x <= 40.001; x += 0.5) pts.push([P.sx(x), P.sy(Math.max(0, Math.min(16, step.curve(x))))]);
      scene.push({ k: "path", id: "fit", points: pts, state: "done", width: 2.2 });
      scene.push({ k: "text", id: "fitT", x: P.sx(39.8), y: P.sy(13.9), text: "green curve: fitted value of waiting", size: 10.5, anchor: "end", state: "done" });
    }
    if (stage >= 3 && step.boundary) {
      scene.push({ k: "edge", id: "bd", x1: P.sx(step.boundary), y1: P.sy(0), x2: P.sx(step.boundary), y2: P.sy(K - step.boundary), dashed: true, state: "active" });
      scene.push({ k: "text", id: "bdT", x: P.sx(39.8), y: P.sy(12.6), text: `dashed line: exercise below ${fmt(step.boundary, 1)}`, size: 10.5, anchor: "end", state: "active" });
    }
  }
  // Boundary so far.
  const B = plot({ id: "b", x: 410, y: 26, w: 180, h: 208, xDomain: [0, DATES], yDomain: [28, 40], xTicks: [0, 5, 10], yTicks: [28, 32, 36, 40], xLabel: "date", format: (v) => String(Math.round(v)) });
  scene.push(...B.prims);
  scene.push({ k: "text", id: "bt", x: 500, y: 14, text: "exercise boundary found so far", size: 11, state: "muted" });
  const pts = [];
  for (let d = 1; d <= DATES; d++) { const b = d === DATES ? K : state.boundary[d]; if (b) { pts.push([B.sx(d), B.sy(Math.max(28, b))]); scene.push({ k: "dot", id: `bp${d}`, x: B.sx(d), y: B.sy(Math.max(28, b)), r: 3.2, state: step && step.date === d && stage >= 3 ? "active" : "done" }); } }
  if (pts.length > 1) scene.push({ k: "path", id: "bl", points: pts, state: "done", width: 1.5 });
  const done = state.date === 1;
  const price = done ? (state.cash.reduce((a, b) => a + b, 0) / state.n) * DISC : null;
  const panels = [
    { label: "paths", value: big(state.n) },
    { label: "date being decided", value: step ? `${step.date} of ${DATES}` : `${DATES} (the last: exercise if it pays)` },
    { label: "price estimate", value: done ? fmt(price, 3) : "after date 1", state: "active" },
    { label: "price by tree (the yardstick)", value: fmt(state.tree, 3), state: "done" },
    { label: "price with no early exercise", value: "3.844" },
  ];
  return { scene, panels };
}

export default {
  title: "Should I exercise now, or wait?",
  size: [620, 280],
  layout: "wide",
  legend: [["path", "one path: price now, and what it later delivers"], ["done", "fitted value of waiting"], ["compare", "value of exercising now, and paths that exercise"]],
  code: ["step back; discount the cash", "fit curve: later cash vs price", "exercise if 40 − price > curve", "those paths take cash now"],
  fields: [
    { name: "n", label: "Paths", type: "select", value: "2000", options: [{ value: "200", label: "200" }, { value: "2000", label: "2,000" }, { value: "20000", label: "20,000" }] },
    { name: "degree", label: "Curve", type: "select", value: "2", options: [{ value: "1", label: "Straight line" }, { value: "2", label: "Parabola" }] },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "back", label: "Step back one date", primary: true }, { id: "all", label: "Back to the first date" }],
  runLabel: "Start over",
  setup(params) {
    const n = Number(params.n) || 2000;
    const r = rng(Number(params.seed) || 1);
    const paths = [];
    for (let i = 0; i < n; i++) { let s = S0; const row = []; for (let d = 0; d < DATES; d++) { s *= Math.exp((R - 0.5 * VOL * VOL) * DT + VOL * Math.sqrt(DT) * r.normal()); row.push(s); } paths.push(row); }
    const state = { n, paths, cash: paths.map((p) => Math.max(K - p[DATES - 1], 0)), date: DATES, degree: Number(params.degree) || 2, boundary: {}, tree: treeValue() };
    const d = draw(state, null, 0);
    return { state, frames: [{ scene: d.scene, caption: `A put with strike 40 on a share now at 36, exercisable on any of ${DATES} dates in the coming year. ${big(n)} price paths have been simulated. On the last date the choice is easy: exercise if the share is below 40. Every earlier date needs a comparison between exercising now and the value of waiting, which nobody knows. Step back to estimate it.`, line: 1, panels: d.panels }] };
  },
  act(id, state) {
    if (state.date <= 1) return null;
    if (id === "back") {
      const step = stepBack(state);
      const frames = [];
      const a = draw(state, step, 1);
      frames.push({ scene: a.scene, caption: `Date ${step.date}. Each dot is a path on which exercising now would pay something. Across: the share price now. Up: the cash that path goes on to deliver if it does not exercise now, discounted to this date. For any one path that future is luck. The average height of the cloud at a given price is the value of waiting.`, line: 1, panels: a.panels });
      const b = draw(state, step, 2);
      frames.push({ scene: b.scene, caption: step.curve ? "Fit a curve through the cloud by least squares. It estimates the average future cash at each price: the value of waiting, learned from all the paths together and never from one path's own future." : "Too few paths are in the money here to fit a curve.", line: 2, panels: b.panels });
      const c = draw(state, step, 3);
      const waits = step.boundary ? step.idx.filter((i, j) => step.xs[j] < step.boundary && !step.exercised.has(i)).length : 0;
      frames.push({ scene: c.scene, caption: step.boundary ? `Exercise wherever the red line is above the green curve: below a share price of ${fmt(step.boundary, 1)}. ${step.exercised.size} paths exercise here (red dots) and their cash becomes 40 − price, received now. The others keep their future cash. ${waits ? `(Far to the left the curve bends back above the red line, so ${waits} path${waits === 1 ? "" : "s"} there wait${waits === 1 ? "s" : ""} too. The true rule has no such gap.) ` : ""}Then the same is done one date earlier.` : "The curve is above the exercise line everywhere, so no path exercises at this date.", line: 4, panels: c.panels });
      if (state.date === 1) { const e = draw(state, step, 3); frames.push({ scene: e.scene, caption: `Date 1 is done. The price estimate is the average cash over all paths, discounted to today. Compare it with the tree's value, and with 3.844, the price if early exercise were not allowed. For an honest estimate, the rule found here should now be applied to fresh paths.`, line: 4, panels: e.panels }); }
      return frames;
    }
    if (id !== "all") return null;
    let step = null;
    while (state.date > 1) step = stepBack(state);
    const d = draw(state, step, 3);
    return [{ scene: d.scene, caption: `All dates decided. The boundary on the right is the rule: on each date, exercise if the share is below the line. The true line rises steadily towards the strike as the last date approaches, because less and less is gained by waiting. This one is fitted to ${big(state.n)} random paths, so it wavers around the true one. The price estimate is the average discounted cash over all paths.`, line: 4, panels: d.panels }];
  },
};
