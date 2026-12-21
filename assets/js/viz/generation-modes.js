// Three ways to produce the same sentence: one token per pass (today's
// LLMs), all positions refined together (diffusion language models), and
// the same block run several times per token (looped transformers).
// Everything here is scripted for illustration: no model runs.
import { Recorder } from "./engine.js";

const WORDS = ["The", "cat", "that", "the", "dog", "chased", "ran", "up", "the", "old", "oak", "tree"];
const NOTE = "Scripted for illustration; no model runs.";
const pos = (i) => [62 + i * 58, 150];

function chips(out, filled, states = {}, labels = {}) {
  WORDS.forEach((w, i) => {
    const [x, y] = pos(i);
    const has = filled.includes(i);
    out.push({ k: "node", id: `t${i}`, shape: "rect", x, y, w: 52, h: 30, label: has ? labels[i] ?? w : "?", state: has ? states[i] ?? "done" : "ghost" });
    out.push({ k: "text", id: `n${i}`, x, y: y + 28, text: String(i + 1), size: 10, variant: "muted" });
  });
}

function oneAtATime() {
  const rec = new Recorder(({ k }) => {
    const out = [];
    chips(out, Array.from({ length: k }, (_, i) => i), { [k - 1]: "new" });
    out.push({ k: "text", id: "note", x: 380, y: 380, text: NOTE, size: 11, variant: "muted" });
    return out;
  });
  rec.snap("Autoregressive generation, as in every page of this track so far: one model pass per token, left to right, each token fixed once written.", { k: 0, line: 1, code: "ar", panels: [{ label: "model passes", value: "0" }] });
  for (let k = 1; k <= WORDS.length; k++) {
    rec.snap(k === WORDS.length
      ? `${WORDS.length} tokens, ${WORDS.length} passes. The number of passes grows with the length of the output, and an early token can never be revised.`
      : `Pass ${k}: "${WORDS[k - 1]}", chosen seeing only the tokens to its left.`, { k, line: 2, code: "ar", panels: [{ label: "model passes", value: String(k) }] });
  }
  return rec.frames;
}

const ROUNDS = [
  { fill: [0, 1, 4, 11, 6], cap: "Round 1: every position starts masked. The model sees the whole draft and fills the positions it is most sure of, anywhere in the sentence. It guesses \"slept\" for position 7." },
  { fill: [3, 5, 10], cap: "Round 2: with more of the draft visible in both directions, more positions become clear." },
  { fill: [2, 7, 8], warn: 6, cap: "Round 3: \"up the\" now follows position 7, and \"slept up the\" makes no sense. The model flags its earlier choice." },
  { fill: [9], fix: 6, cap: "Round 4: the last position is filled and \"slept\" is replaced by \"ran\". 12 tokens in 4 passes, and an early choice was revised." },
];

function diffusion() {
  const rec = new Recorder(({ r }) => {
    const out = [];
    const filled = ROUNDS.slice(0, r).flatMap((x) => x.fill);
    const states = {};
    const labels = {};
    ROUNDS.slice(0, r).forEach((x, n) => x.fill.forEach((i) => {
      states[i] = n === r - 1 ? "new" : "done";
    }));
    const fixed = r >= 4;
    if (r >= 1 && !fixed) labels[6] = "slept";
    if (r === 3) states[6] = "warn";
    if (fixed) states[6] = "new";
    chips(out, filled, states, labels);
    out.push({ k: "text", id: "note", x: 380, y: 380, text: NOTE, size: 11, variant: "muted" });
    return out;
  });
  rec.snap("A diffusion language model starts with all 12 positions masked.", { r: 0, line: 1, code: "diff", panels: [{ label: "model passes", value: "0" }] });
  ROUNDS.forEach((x, n) => rec.snap(x.cap, { r: n + 1, line: n === 2 ? 3 : 2, code: "diff", panels: [{ label: "model passes", value: String(n + 1) }] }));
  return rec.frames;
}

const CANDIDATES = ["ran", "sat", "slept", "was", "hid"];
const DISTS = [
  [0.24, 0.22, 0.2, 0.18, 0.16],
  [0.33, 0.21, 0.18, 0.16, 0.12],
  [0.48, 0.16, 0.12, 0.14, 0.1],
  [0.6, 0.11, 0.08, 0.13, 0.08],
  [0.68, 0.08, 0.05, 0.13, 0.06],
];

function looping(params) {
  const passes = Math.max(1, Math.min(5, Math.round(Number(params.passes) || 3)));
  const rec = new Recorder(({ p }) => {
    const out = [];
    out.push({ k: "text", id: "ctx", x: 40, y: 40, text: "The cat that the dog chased  ___", anchor: "start", size: 14 });
    out.push({ k: "node", id: "emb", shape: "rect", x: 150, y: 330, w: 160, h: 30, label: "token vectors in" });
    ["layer 1", "layer 2", "layer 3"].forEach((l, i) => out.push({ k: "node", id: `L${i}`, shape: "rect", x: 150, y: 270 - i * 50, w: 160, h: 36, label: l, state: p > 0 ? "active" : null }));
    out.push({ k: "edge", id: "up", x1: 150, y1: 314, x2: 150, y2: 290, arrow: true, state: "muted" });
    out.push({ k: "path", id: "loop", points: [[232, 170], [290, 170], [290, 270], [236, 270]], state: p > 1 ? "active" : "muted", width: 2 });
    out.push({ k: "path", id: "loop-h", points: [[244, 264], [236, 270], [244, 276]], state: p > 1 ? "active" : "muted", width: 2 });
    out.push({ k: "text", id: "loop-t", x: 300, y: 220, text: p > 1 ? `pass ${p}` : "loop back", size: 12, anchor: "start", state: p > 1 ? "active" : null });
    out.push({ k: "edge", id: "out", x1: 150, y1: 152, x2: 150, y2: 110, arrow: true, state: "muted" });
    out.push({ k: "text", id: "out-t", x: 150, y: 96, text: "next-token probabilities", size: 12 });
    // the distribution after this many passes
    const d = DISTS[Math.max(0, p - 1)];
    const B = { x: 450, y: 300, w: 260, h: 200 };
    const bw = B.w / CANDIDATES.length;
    out.push({ k: "text", id: "bars-t", x: B.x, y: 80, text: `after ${p} pass${p > 1 ? "es" : ""}`, anchor: "start", size: 12 });
    CANDIDATES.forEach((c, i) => {
      const h = d[i] * B.h;
      out.push({ k: "box", id: `b${i}`, x: B.x + i * bw + 6, y: B.y - h, w: bw - 12, h, state: i === 0 ? "active" : "muted" });
      out.push({ k: "text", id: `bl${i}`, x: B.x + i * bw + bw / 2, y: B.y + 14, text: c, size: 12 });
      out.push({ k: "text", id: `bv${i}`, x: B.x + i * bw + bw / 2, y: B.y - h - 10, text: `${Math.round(d[i] * 100)}%`, size: 11, variant: "mono" });
    });
    out.push({ k: "text", id: "note", x: 380, y: 380, text: NOTE, size: 11, variant: "muted" });
    return out;
  });
  const panels = (p) => [
    { label: "layers stored", value: "3" },
    { label: "effective depth", value: `${3 * p} layers` },
  ];
  for (let p = 1; p <= passes; p++) {
    rec.snap(p === 1
      ? "A looped transformer stores one block of 3 layers. One pass through it gives a vague guess at the next word."
      : p === passes
        ? `${p} passes through the same 3 layers: the computation of a ${3 * p}-layer model, with the parameters of a 3-layer one. The guess sharpens with each pass; more passes add thinking, not knowledge.`
        : `Pass ${p}: the block's output goes back in as its input. Same weights, more computation.`, { p, line: p === 1 ? 1 : p === passes ? 4 : 3, code: "loop", panels: panels(p) });
  }
  return rec.frames;
}

export default {
  title: "Three ways to generate a sentence",
  size: [760, 400],
  layout: "wide",
  legend: [["new", "just produced"], ["done", "fixed"], ["warn", "flagged for revision"], ["active", "in use"]],
  code: {
    ar: ["for each position, in order:", "  one pass: pick a token"],
    diff: ["start: every position masked", "each round: fill the surest", "  and revise doubtful ones"],
    loop: ["h = embed(tokens)", "repeat p times:", "  h = block(h)", "predict next token from h"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "ar", options: [{ value: "ar", label: "One at a time" }, { value: "diff", label: "All at once, refined" }, { value: "loop", label: "Looping" }] },
    { name: "passes", label: "Passes", type: "range", min: 1, max: 5, step: 1, value: 3, live: true, when: { mode: "loop" } },
  ],
  actions: [{ id: "run", label: "Run" }],
  setup(params) {
    if (params.mode === "diff") return { state: null, frames: diffusion() };
    if (params.mode === "loop") return { state: null, frames: looping(params) };
    return { state: null, frames: oneAtATime() };
  },
};
