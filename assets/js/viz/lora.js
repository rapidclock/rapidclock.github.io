// LoRA on a 16×16 matrix: the pretrained W stays frozen, and two thin
// matrices B (16×r) and A (r×16) learn the change the new task needs. Same
// training rule as the page's program (gradient for the full change, routed
// into B and A), with the data averaged out so the target is ΔW itself.
import { Recorder, rng } from "./engine.js";

const D = 16;
const STEPS = 600;
const EVERY = 20;
const C = 11; // cell size in pixels
const LR = 0.06;

const zeros = (n, m) => Array.from({ length: n }, () => new Array(m).fill(0));
const mul = (P, Q) => P.map((row) => Q[0].map((_, j) => row.reduce((s, v, k) => s + v * Q[k][j], 0)));
const mse = (P, Q) => P.reduce((s, row, i) => s + row.reduce((t, v, j) => t + (v - Q[i][j]) ** 2, 0), 0) / (D * D);

function problem(trueRank) {
  const r = rng(5);
  const W = Array.from({ length: D }, () => Array.from({ length: D }, () => r.normal(0, 1) / 4));
  const k = trueRank === "full" ? D : Number(trueRank);
  const U = Array.from({ length: D }, () => Array.from({ length: k }, () => r.normal(0, 1)));
  const V = Array.from({ length: k }, () => Array.from({ length: D }, () => r.normal(0, 1)));
  // "full": every entry independent, so no direction dominates
  const dW = k === D
    ? Array.from({ length: D }, () => Array.from({ length: D }, () => r.normal(0, 0.5)))
    : mul(U, V).map((row) => row.map((v) => v / (2 * Math.sqrt(k))));
  return { W, dW, k };
}

function grid(id, M, x, y, scale, { state, title, sub } = {}) {
  const out = [];
  if (title) out.push({ k: "text", id: `${id}-t`, x: x + (M[0].length * C) / 2, y: y - 10, text: title, size: 11 });
  M.forEach((row, i) => row.forEach((v, j) => out.push({ k: "cell", id: `${id}-${i}-${j}`, x: x + j * C, y: y + i * C, w: C, h: C, value: Math.max(-1, Math.min(1, v / scale)), scale: "div", state })));
  if (sub) out.push({ k: "text", id: `${id}-s`, x: x + (M[0].length * C) / 2, y: y + M.length * C + 16, text: sub, size: 11, variant: "muted" });
  return out;
}

function layout(r) {
  const y0 = 196;
  return { W: [16, y0], dW: [212, y0], B: [418, y0], A: [428 + r * C, y0 - r * C - 8], BA: [428 + r * C, y0] };
}

function train(params) {
  const r = Math.max(1, Math.min(8, Math.round(Number(params.rank) || 2)));
  const { W, dW, k } = problem(params.truerank || "2");
  const g = rng(9);
  const A = Array.from({ length: r }, () => Array.from({ length: D }, () => g.normal(0, 0.01)));
  const B = zeros(D, r);
  const snaps = [];
  const start = mse(zeros(D, D), dW);
  for (let step = 0; step <= STEPS; step++) {
    const BA = mul(B, A);
    if (step % EVERY === 0) snaps.push({ step, B: B.map((x) => x.slice()), A: A.map((x) => x.slice()), BA, err: mse(BA, dW) / start });
    if (step === STEPS) break;
    const G = BA.map((row, i) => row.map((v, j) => (2 * (v - dW[i][j])) / D)); // gradient for the full change
    const gB = G.map((row) => A.map((ar) => row.reduce((s, v, j) => s + v * ar[j], 0))); // G @ Aᵀ
    const gA = A.map((_, a) => Array.from({ length: D }, (_, j) => B.reduce((s, br, i) => s + br[a] * G[i][j], 0)));
    for (let i = 0; i < D; i++) for (let a = 0; a < r; a++) B[i][a] -= LR * gB[i][a];
    for (let a = 0; a < r; a++) for (let j = 0; j < D; j++) A[a][j] -= LR * gA[a][j];
  }
  return { r, W, dW, k, snaps };
}

const pctErr = (e) => `${(e * 100).toFixed(e < 0.01 ? 2 : 0)}%`;

function panels(r, err) {
  return [
    { label: "trainable numbers", value: `${2 * r * D} instead of ${D * D}` },
    { label: "error left", value: pctErr(err) },
    { label: "the same at 4,096 wide", value: `${(2 * r * 4096).toLocaleString("en-US")} instead of 16,777,216` },
  ];
}

function scene(T, sn, merged = false) {
  const L = layout(T.r);
  const scale = 0.8;
  const out = [];
  if (!merged) {
    out.push(...grid("W", T.W, ...L.W, scale, { state: "muted", title: "W (frozen)", sub: "pretrained, never updated" }));
    out.push(...grid("dW", T.dW, ...L.dW, scale, { title: "ΔW the task needs", sub: T.k === D ? "full rank" : `rank ${T.k}` }));
    out.push(...grid("B", sn.B, ...L.B, scale * 0.6, { title: "B", sub: `16×${T.r}` }));
    out.push(...grid("A", sn.A, ...L.A, scale * 0.6, { title: `A  (${T.r} × 16)` }));
    out.push(...grid("BA", sn.BA, ...L.BA, scale, { sub: `B @ A, step ${sn.step}` }));
  } else {
    const M = T.W.map((row, i) => row.map((v, j) => v + sn.BA[i][j]));
    out.push(...grid("BA", M, ...L.W, scale, { title: "W + B @ A, merged", sub: "16 × 16: the original shape" }));
    out.push({ k: "text", id: "m-note", x: 420, y: 290, text: "one matrix again: no extra work when the model runs", size: 12 });
  }
  return out;
}

function frames(params) {
  const T = train(params);
  const rec = new Recorder(({ sn, merged }) => scene(T, sn, merged));
  const plateau = T.r < T.k;
  T.snaps.forEach((sn, n) => {
    let cap;
    if (n === 0) cap = `W is frozen. The change the task needs, ΔW, has rank ${T.k === D ? "16 (full)" : T.k}. LoRA learns it as B @ A with only ${2 * T.r * D} numbers instead of 256. B starts at zero, so at first the model is exactly the pretrained one.`;
    else if (n === T.snaps.length - 1) cap = plateau
      ? `Step ${sn.step}: ${(sn.err * 100).toFixed(0)}% of the change is still missing, and more training will not help. A rank-${T.r} product cannot express a rank-${T.k === D ? 16 : T.k} change; the best it can do is the change's ${T.r === 1 ? "" : `${T.r} `}strongest direction${T.r === 1 ? "" : "s"}.`
      : `Step ${sn.step}: B @ A matches ΔW (${(sn.err * 100).toFixed(2)}% error left), with ${2 * T.r * D} trained numbers instead of 256. Press Merge to fold it into W.`;
    else cap = `Step ${sn.step}: gradient descent on B and A only. ${pctErr(sn.err)} of the change still to learn.`;
    rec.snap(cap, { sn, line: n === 0 ? 1 : 3, panels: panels(T.r, sn.err) });
  });
  return { T, rec };
}

export default {
  title: "LoRA: a low-rank change beside frozen weights",
  size: [720, 400],
  layout: "wide",
  legend: [["muted", "frozen"], ["done", "positive"], ["compare", "negative"]],
  code: ["W frozen; B = 0, A small", "repeat:", "  grad = d(error)/d(change)", "  B -= lr · grad · Aᵀ", "  A -= lr · Bᵀ · grad", "merge: W = W + B @ A"],
  fields: [
    { name: "rank", label: "Adapter rank r", type: "range", min: 1, max: 8, step: 1, value: 2, live: true },
    { name: "truerank", label: "True rank of the change", type: "select", value: "2", options: [{ value: "1", label: "1" }, { value: "2", label: "2" }, { value: "4", label: "4" }, { value: "full", label: "Full (16)" }] },
  ],
  actions: [{ id: "run", label: "Train" }, { id: "merge", label: "Merge" }],
  setup(params) {
    return { state: null, frames: frames(params).rec.frames };
  },
  act(id, state, params) {
    if (id !== "merge") return null;
    const { T, rec } = frames(params);
    const last = T.snaps[T.snaps.length - 1];
    rec.snap(`Merged: W + B @ A is one 16 × 16 matrix, the same shape as before. The adapter adds no parameters and no time when the model runs; keep B and A separate instead, and you can swap adapters for different tasks on one base model.`, { sn: last, merged: true, line: 6, panels: panels(T.r, last.err) });
    const f = rec.frames;
    f.startAt = f.length - 1;
    return f;
  },
};
