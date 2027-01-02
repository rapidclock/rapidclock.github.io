// A transformer as a debugger: five token lanes run bottom to top through
// a real forward pass (16-number vectors, 2 heads, 2 blocks, seeded random
// weights, the same block as the page's program). Every cell drawn is a
// number the model computed. The weights are untrained, so the prediction
// at the top is meaningless; the point is the path a vector takes.
import { Recorder, rng } from "./engine.js";

const D = 16;
const HEADS = 2;
const DH = D / HEADS;
const HIDDEN = 4 * D;
const SENTENCES = {
  cat: ["the", "cat", "sat", "on", "the"],
  dog: ["a", "dog", "ran", "to", "the"],
  bird: ["the", "bird", "sang", "in", "a"],
};
const VOCAB = ["the", "a", "cat", "dog", "bird", "sat", "ran", "sang", "on", "to", "in", "mat", "tree", "park"];

// ---- the model -----------------------------------------------------------
const r = rng(7);
const mat = (n, m, s) => Array.from({ length: n }, () => Array.from({ length: m }, () => r.normal(0, s)));
const EMB = mat(VOCAB.length, D, 1);
const blocks = [0, 1].map(() => ({ Wq: mat(D, D, 0.1 * 3), Wk: mat(D, D, 0.1 * 3), Wv: mat(D, D, 0.1 * 3), Wo: mat(D, D, 0.1 * 3), Wup: mat(D, HIDDEN, 0.1 * 3), Wdown: mat(HIDDEN, D, 0.1 * 3) }));
// (weights 3× the program's scale, so that attention is visibly uneven)

const matmul = (X, W) => X.map((x) => W[0].map((_, j) => x.reduce((s, v, i) => s + v * W[i][j], 0)));
const add = (A, B) => A.map((a, i) => a.map((v, j) => v + B[i][j]));
const layerNorm = (X) => X.map((x) => {
  const m = x.reduce((a, b) => a + b, 0) / x.length;
  const sd = Math.sqrt(x.reduce((a, b) => a + (b - m) ** 2, 0) / x.length);
  return x.map((v) => (v - m) / (sd + 1e-5));
});
const softmax = (row) => {
  const m = Math.max(...row);
  const e = row.map((v) => (v === -Infinity ? 0 : Math.exp(v - m)));
  const z = e.reduce((a, b) => a + b, 0);
  return e.map((v) => v / z);
};
function positions(T) {
  return Array.from({ length: T }, (_, p) => Array.from({ length: D }, (_, i) => {
    const f = 1 / 10000 ** ((i - (i % 2)) / D);
    return i % 2 === 0 ? Math.sin(p * f) : Math.cos(p * f);
  }));
}

function attend(b, X) {
  const T = X.length;
  const [Q, K, V] = [matmul(X, b.Wq), matmul(X, b.Wk), matmul(X, b.Wv)];
  const weights = [];
  const mixed = X.map(() => new Array(D).fill(0));
  for (let h = 0; h < HEADS; h++) {
    const s = h * DH;
    const W = Q.map((q, i) => softmax(K.map((k, j) => (j > i ? -Infinity : q.slice(s, s + DH).reduce((a, v, d) => a + v * k[s + d], 0) / Math.sqrt(DH)))));
    weights.push(W);
    for (let i = 0; i < T; i++) for (let j = 0; j < T; j++) for (let d = 0; d < DH; d++) mixed[i][s + d] += W[i][j] * V[j][s + d];
  }
  return { out: matmul(mixed, b.Wo), weights };
}

/** The forward pass, keeping every stage the diagram shows. */
function run(words, usePositions) {
  const ids = words.map((w) => VOCAB.indexOf(w));
  const st = {};
  st.emb = ids.map((i) => EMB[i].slice());
  st.pos = usePositions ? add(st.emb, positions(words.length)) : st.emb;
  let x = st.pos;
  blocks.forEach((b, n) => {
    const ln1 = layerNorm(x);
    const att = attend(b, ln1);
    const x1 = add(x, att.out);
    const ln2 = layerNorm(x1);
    const hid = matmul(ln2, b.Wup).map((row) => row.map((v) => Math.max(0, v)));
    const x2 = add(x1, matmul(hid, b.Wdown));
    if (n === 0) Object.assign(st, { ln1, attOut: att.out, weights: att.weights, x1, ln2, hid, x2 });
    x = x2;
  });
  st.final = x;
  const last = layerNorm([x[x.length - 1]])[0];
  const probs = softmax(EMB.map((e) => e.reduce((s, v, i) => s + v * last[i], 0) / Math.sqrt(D)));
  st.top = probs.map((p, i) => [VOCAB[i], p]).sort((a, b) => b[1] - a[1]).slice(0, 5);
  return { ids, st };
}

// ---- drawing -------------------------------------------------------------
const LANE_X = (i) => 150 + i * 92;
const STAGES = [
  { key: "ids", y: 410, label: "token ids" },
  { key: "emb", y: 372, label: "embed" },
  { key: "pos", y: 340, label: "+ position" },
  { key: "ln1", y: 306, label: "layer norm" },
  { key: "att", y: 262, label: "attention" },
  { key: "x1", y: 222, label: "add (+)" },
  { key: "ln2", y: 190, label: "layer norm" },
  { key: "mlp", y: 156, label: "MLP" },
  { key: "x2", y: 122, label: "add (+)" },
  { key: "final", y: 88, label: "block 2 (× N)" },
  { key: "out", y: 52, label: "unembed" },
];
const PANEL = { x: 588, y: 40 };

function vecCells(id, v, cx, y, cw = 5, ch = 12, labels = false, cols = 16) {
  const out = [];
  const rows = Math.ceil(v.length / cols);
  const x0 = cx - (cols * cw) / 2;
  v.forEach((val, k) => {
    const [row, col] = [Math.floor(k / cols), k % cols];
    out.push({ k: "cell", id: `${id}-${k}`, x: x0 + col * cw, y: y - (rows * ch) / 2 + row * ch, w: cw, h: ch, value: Math.max(-1, Math.min(1, val / 2)), scale: "div", label: labels ? (Math.abs(val) < 0.005 ? "0" : val.toFixed(1)) : "" });
  });
  return out;
}

function scene({ run: R, words, at, lane, head, usePositions, swapped }) {
  const { st, ids } = R;
  const T = words.length;
  const out = [];
  STAGES.forEach((s, n) => {
    const state = n === at ? "active" : n < at ? undefined : "muted";
    out.push({ k: "box", id: `stage-${s.key}`, x: 22, y: s.y - 13, w: 536, h: 26, state });
    out.push({ k: "text", id: `stage-l-${s.key}`, x: 30, y: s.y + 4, text: s.key === "pos" && !usePositions ? "(no positions)" : s.label, size: 11, anchor: "start", state: n === at ? "active" : undefined });
  });
  for (let i = 0; i < T; i++) out.push({ k: "edge", id: `lane-${i}`, x1: LANE_X(i), y1: 424, x2: LANE_X(i), y2: STAGES[at].y + 13, state: i === lane ? "active" : "muted" });
  const s = STAGES[at];
  const byKey = { emb: st.emb, pos: st.pos, ln1: st.ln1, att: st.attOut, x1: st.x1, ln2: st.ln2, mlp: st.x2.map((v, i) => v.map((x, d) => x - st.x1[i][d])), x2: st.x2, final: st.final, out: st.final };
  // the tokens, always at the bottom
  words.forEach((w, i) => out.push({ k: "node", id: `tok-${i}`, shape: "rect", x: LANE_X(i), y: 434, w: 70, h: 20, label: `${w} · ${ids[i]}`, state: i === lane ? "active" : swapped && i < 2 ? "new" : undefined }));
  if (s.key !== "ids") {
    const V = byKey[s.key];
    V.forEach((v, i) => out.push(...vecCells(`lv${i}`, v, LANE_X(i), s.y)));
  }
  if (s.key === "att") {
    const W = st.weights[head];
    for (let i = 0; i < T; i++) {
      for (let j = 0; j < i; j++) {
        if (W[i][j] < 0.05) continue;
        const [x1, x2] = [LANE_X(j), LANE_X(i)];
        out.push({ k: "path", id: `arc-${i}-${j}`, points: [[x1, s.y - 14], [(x1 + x2) / 2, s.y - 22 - (x2 - x1) * 0.12], [x2, s.y - 14]], smooth: true, state: i === lane ? "compare" : "muted", width: 1 + 7 * W[i][j] });
      }
    }
  }
  if (s.key === "x1" || s.key === "x2") for (let i = 0; i < T; i++) out.push({ k: "node", id: `plus-${i}`, x: LANE_X(i) + 50, y: s.y, r: 8, label: "+", state: "new" });
  // side panel: the selected lane's vector, large
  out.push({ k: "text", id: "p-title", x: PANEL.x, y: PANEL.y - 18, text: `lane ${lane + 1} ("${words[lane]}") at "${s.key === "pos" && !usePositions ? "no positions" : s.label}"`, size: 12, anchor: "start" });
  if (s.key !== "ids") out.push(...vecCells("pv", byKey[s.key][lane], PANEL.x + 80, PANEL.y + 36, 40, 18, true, 4));
  else {
    out.push({ k: "text", id: "p-id", x: PANEL.x, y: PANEL.y + 30, text: `token id ${ids[lane]}: a row number`, size: 11, anchor: "start", variant: "muted" });
    out.push({ k: "text", id: "p-id2", x: PANEL.x, y: PANEL.y + 46, text: "in the embedding table", size: 11, anchor: "start", variant: "muted" });
  }
  if (s.key === "att") {
    const W = st.weights[head];
    out.push({ k: "text", id: "h-title", x: PANEL.x, y: PANEL.y + 108, text: `head ${head + 1}: row i attends to column j`, size: 11, anchor: "start" });
    for (let i = 0; i < T; i++) for (let j = 0; j < T; j++) out.push({ k: "cell", id: `hm-${i}-${j}`, x: PANEL.x + j * 26, y: PANEL.y + 118 + i * 26, w: 26, h: 26, value: j > i ? 0 : W[i][j], scale: "seq", state: j > i ? "ghost" : i === lane ? "active" : undefined, label: j > i ? "" : W[i][j].toFixed(1).replace(/^0/, "") });
  }
  if (s.key === "out") {
    out.push({ k: "text", id: "o-title", x: PANEL.x, y: PANEL.y + 108, text: `next word after "${words[T - 1]}" (last lane)`, size: 11, anchor: "start" });
    st.top.forEach(([w, p], k) => {
      out.push({ k: "text", id: `o-w${k}`, x: PANEL.x + 40, y: PANEL.y + 134 + k * 24, text: w, size: 12, anchor: "end" });
      out.push({ k: "box", id: `o-b${k}`, x: PANEL.x + 46, y: PANEL.y + 124 + k * 24, w: Math.max(2, p * 260), h: 16, state: k === 0 ? "active" : "done" });
      out.push({ k: "text", id: `o-p${k}`, x: PANEL.x + 52 + Math.max(2, p * 260), y: PANEL.y + 136 + k * 24, text: `${(p * 100).toFixed(1)}%`, size: 11, anchor: "start", variant: "mono" });
    });
  }
  return out;
}

const SHAPES = {
  ids: "5 token ids",
  emb: "5 tokens × 16 numbers",
  pos: "5 tokens × 16 numbers",
  ln1: "5 tokens × 16 numbers",
  att: "2 heads × 5 × 5 weights → 5 × 16",
  x1: "5 tokens × 16 numbers",
  ln2: "5 tokens × 16 numbers",
  mlp: "5 × 64 inside, 5 × 16 out",
  x2: "5 tokens × 16 numbers",
  final: "5 tokens × 16 numbers",
  out: `5 tokens × ${VOCAB.length} scores (only the last is used)`,
};
const PARAMS = {
  ids: 0, emb: VOCAB.length * D, pos: 0, ln1: 0, att: 4 * D * D, x1: 0, ln2: 0, mlp: 2 * D * HIDDEN, x2: 0,
  final: 4 * D * D + 2 * D * HIDDEN, out: 0,
};

function captions(words, R, usePositions, head, lane) {
  const w = words[lane];
  const W = R.st.weights[head][lane];
  const best = W.map((v, j) => [v, j]).sort((a, b) => b[0] - a[0])[0];
  return [
    `Each word becomes a token id, a row number in a table of ${VOCAB.length} words. Five lanes, one per token, run up through the model.`,
    `Embed: each id picks its row of the embedding table, 16 numbers learned in a real model (random here). Every cell you see is a real number: teal positive, rose negative.`,
    usePositions
      ? `Add the position signal: a fixed pattern of sines and cosines, different for each position, added to each lane. Without it, one block could not tell "${words[0]} ${words[1]}" from "${words[1]} ${words[0]}".`
      : `Positions are off: nothing is added, so each lane knows its word but not where the word is.`,
    `Layer norm rescales each lane's 16 numbers to average 0 and spread 1, so no lane is too loud going into attention.`,
    `Attention, head ${head + 1}: the only step where lanes talk to each other. Each lane looks back at itself and earlier lanes (the arcs; later lanes are masked). Lane ${lane + 1}, "${w}", puts ${Math.round(best[0] * 100)}% on lane ${best[1] + 1}, "${words[best[1]]}".`,
    `Add: attention's output is added to the lane, not substituted for it. The lane is a running total, the residual stream, and every step only ever adds to it.`,
    `Layer norm again, before the MLP.`,
    `MLP: 16 numbers → 64 → ReLU → 16, applied to every lane separately with the same weights. No arcs: lanes do not interact here. Shown is what the MLP adds to each lane.`,
    `Add again. That was one block: talk (attention), then think (MLP), each added into the stream.`,
    `Block 2 repeats both steps with its own weights. Real models stack dozens of these; GPT-3 has 96.`,
    `Unembed: score the last lane against every word's embedding and softmax. The weights are random, so this prediction is noise; training is what makes it good. The shape of the computation is the same in GPT.`,
  ];
}

function build(params, state) {
  const words = state.swapped ? [state.words[1], state.words[0], ...state.words.slice(2)] : state.words;
  const usePositions = params.positions !== "off";
  const head = params.head === "2" ? 1 : 0;
  const lane = Math.min(4, Math.max(0, (Number(params.lane) || 5) - 1));
  const R = run(words, usePositions);
  const caps = captions(words, R, usePositions, head, lane);
  const rec = new Recorder((o) => scene({ run: R, words, head, lane, usePositions, swapped: state.swapped, ...o }));
  const lines = [1, 1, 2, 4, 4, 4, 5, 5, 5, 3, 6];
  STAGES.forEach((s, at) => {
    rec.snap(caps[at], { at, line: lines[at], panels: [{ label: "shape here", value: SHAPES[s.key] }, { label: "parameters in this step", value: PARAMS[s.key].toLocaleString("en-US") }, { label: "top prediction (last lane)", value: `${R.st.top[0][0]} ${(R.st.top[0][1] * 100).toFixed(1)}%` }] });
  });
  return { frames: rec.frames, R, words, usePositions };
}

export default {
  title: "Inside a transformer, lane by lane",
  size: [760, 450],
  layout: "wide",
  legend: [["active", "current step / lane"], ["done", "done"], ["compare", "attention from this lane"]],
  code: ["x = embed(ids)", "x = x + positions", "for each block:", "  x = x + attn(norm(x))", "  x = x + mlp(norm(x))", "logits = norm(x) · Eᵀ"],
  fields: [
    { name: "sentence", label: "Sentence", type: "select", value: "cat", options: Object.entries(SENTENCES).map(([value, w]) => ({ value, label: w.join(" ") })) },
    { name: "head", label: "Head to show", type: "select", value: "1", options: [{ value: "1", label: "Head 1" }, { value: "2", label: "Head 2" }] },
    { name: "positions", label: "Positions", type: "select", value: "on", options: [{ value: "on", label: "On" }, { value: "off", label: "Off" }] },
    { name: "lane", label: "Lane to inspect", type: "range", min: 1, max: 5, step: 1, value: 5 },
  ],
  actions: [{ id: "swap", label: "Swap the first two tokens" }],
  setup(params) {
    const state = { words: SENTENCES[params.sentence] || SENTENCES.cat, swapped: false };
    return { state, frames: build(params, state).frames };
  },
  act(id, state, params) {
    if (id !== "swap") return null;
    const before = build(params, state);
    state.swapped = !state.swapped;
    const after = build(params, state);
    const close = (u, v) => u.every((x, d) => Math.abs(x - v[d]) < 1e-9);
    const same = close(before.R.st.final.at(-1), after.R.st.final.at(-1));
    const sameBlock1 = close(before.R.st.x2.at(-1), after.R.st.x2.at(-1));
    const top = (R) => `${R.st.top[0][0]} ${(R.st.top[0][1] * 100).toFixed(1)}%`;
    const frames = after.frames;
    const last = frames.length - 1;
    frames[last] = {
      ...frames[last],
      caption: after.usePositions
        ? `Swapped "${after.words[1]}" and "${after.words[0]}": the last lane's numbers changed (top prediction ${top(before.R)} before, ${top(after.R)} now), because the position signal tells the model which word came first.`
        : same
          ? `Swapped "${after.words[1]}" and "${after.words[0]}" with positions off: the last lane ends up with exactly the same numbers and prediction (${top(after.R)}). Without positions the model sees a bag of words.`
          : `Swapped "${after.words[1]}" and "${after.words[0]}" with positions off. After block 1 the last lane is ${sameBlock1 ? "exactly the same as before: it saw the same set of words" : "different"}. After block 2 it differs a little (${top(before.R)} before, ${top(after.R)} now): block 2 reads the earlier lanes, and with the mask lane 1 saw only its own word while lane 2 saw both, so the mask itself leaks some order. Without positions, order reaches the model only through this side door.`,
    };
    frames.startAt = last;
    return frames;
  },
};
