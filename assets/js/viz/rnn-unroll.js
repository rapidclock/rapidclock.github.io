// A recurrent network, unrolled. The weights are the ones the program on
// the page learns (assets/data/n6_rnn.json, written by scripts/export_rnn.py),
// so the predictions here are that network's predictions. Three views:
// reading a sentence, sending blame backwards, and how fast memory fades.
import { Recorder, plot } from "./engine.js";
import { fmt, num, softmax } from "./ml-common.js";

const DATA = await fetch(new URL("../../data/n6_rnn.json", import.meta.url)).then((r) => r.json());
const CH = DATA.chars;
const P = DATA.weights;
const H = P.bh.length;
const SHOW = 8; // hidden numbers drawn per step

function step(id, h) {
  const out = new Array(H);
  for (let i = 0; i < H; i++) {
    let s = P.Wx[i][id] + P.bh[i];
    for (let j = 0; j < H; j++) s += P.Wh[i][j] * h[j];
    out[i] = Math.tanh(s);
  }
  const scores = P.Wy.map((row, k) => row.reduce((s, w, j) => s + w * out[j], P.by[k]));
  return [out, softmax(scores)];
}

const SENTENCES = { cat: "the cat sat on the mat.", dog: "the dog sat on the rug." };
const show = (c) => (c === " " ? "␣" : c);
const X0 = 22;

function readRun(text) {
  let h = new Array(H).fill(0);
  const states = [];
  const probs = [];
  for (const c of text) {
    const [nh, p] = step(CH.indexOf(c), h);
    h = nh;
    states.push(h);
    probs.push(p);
  }
  return { states, probs };
}

function unrolled(text, run, k, opts = {}) {
  const out = [];
  const w = (640 - 2 * X0) / text.length;
  const cell = Math.min(12, w - 6);
  for (let t = 0; t < text.length; t++) {
    const cx = X0 + t * w + w / 2;
    const seen = t <= k;
    const here = t === k;
    out.push({ k: "node", shape: "rect", id: `in${t}`, x: cx, y: 188, w: w - 4, h: 24, label: show(text[t]), state: here ? "active" : seen ? undefined : "muted" });
    for (let i = 0; i < SHOW; i++) {
      const v = seen ? run.states[t][i] : 0;
      out.push({ k: "cell", id: `h${t}-${i}`, x: cx - cell / 2, y: 58 + i * (cell + 1), w: cell, h: cell, value: seen ? v * 0.9 : 0, scale: "div" });
    }
    if (t > 0) out.push({ k: "edge", id: `rec${t}`, x1: cx - w + cell / 2 + 2, y1: 58 + (SHOW * (cell + 1)) / 2, x2: cx - cell / 2 - 2, y2: 58 + (SHOW * (cell + 1)) / 2, state: opts.blameEdge === t ? "compare" : here && !opts.blame ? "active" : "muted" });
    out.push({ k: "edge", id: `up${t}`, x1: cx, y1: 175, x2: cx, y2: 58 + SHOW * (cell + 1) + 2, state: here && !opts.blame ? "active" : "muted" });
    if (seen && t < text.length - 1) {
      const best = run.probs[t].indexOf(Math.max(...run.probs[t]));
      const right = CH[best] === text[t + 1];
      out.push({ k: "text", id: `pr${t}`, x: cx, y: 40, text: show(CH[best]), size: 13, variant: "mono", state: opts.blameAt === t ? "compare" : right ? "done" : "compare" });
      if (opts.blameAt === t) out.push({ k: "edge", id: "blame-err", x1: cx, y1: 45, x2: cx, y2: 56, state: "compare" });
    }
  }
  out.push({ k: "text", id: "lab-pred", x: X0, y: 22, text: "predicted next character (teal: right, rose: wrong)", anchor: "start", size: 11, state: "muted" });
  out.push({ k: "text", id: "lab-h", x: X0, y: 216, text: `memory: the first ${SHOW} of its ${H} numbers at each step`, anchor: "start", size: 11, state: "muted" });
  return out;
}

function topBars(p, out) {
  const order = p.map((v, i) => [v, i]).sort((a, b) => b[0] - a[0]).slice(0, 5);
  out.push({ k: "text", id: "bt", x: 360, y: 228, text: "what it expects next", anchor: "start", size: 12, state: "muted" });
  order.forEach(([v, i], r) => {
    const y = 238 + r * 14;
    out.push({ k: "text", id: `bl${r}`, x: 372, y: y + 10, text: show(CH[i]), size: 12, variant: "mono" });
    out.push({ k: "path", id: `bb${r}`, points: [[384, y + 2], [384 + v * 200, y + 2], [384 + v * 200, y + 12], [384, y + 12]], closed: true, fill: true, state: r === 0 ? "done" : "muted" });
    out.push({ k: "text", id: `bv${r}`, x: 392 + v * 200, y: y + 11, text: `${Math.round(v * 100)}%`, anchor: "start", size: 11, variant: "mono" });
  });
}

const CONFIGS = { small: "Small weights", careful: "Careful weights", gated: "Carry 90% (gated)" };

export default {
  title: "A recurrent network, unrolled",
  size: [640, 310],
  layout: "wide",
  legend: [["active", "current step"], ["done", "right"], ["compare", "wrong, or blame"]],
  code: {
    read: ["h = 0", "for each character c:", "  h = tanh(Wx[c] + Wh @ h + b)", "  predict the next character from h"],
    blame: ["for t from the last step back to the first:", "  blame(h_t) = from this step's error", "            + Wh.T @ blame(h_t+1) (through tanh)"],
    memory: ["influence of step 1 on step t:", "  = product of t − 1 step-to-step factors", "plain RNN: each factor is Wh scaled by tanh's slope", "gated: each factor keeps 90% unchanged"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "read", options: [{ value: "read", label: "Read" }, { value: "blame", label: "Blame (backward)" }, { value: "memory", label: "Memory" }] },
    { name: "sentence", label: "Sentence", type: "select", value: "cat", when: { mode: ["read", "blame"] }, options: [{ value: "cat", label: SENTENCES.cat }, { value: "dog", label: SENTENCES.dog }] },
    { name: "weights", label: "Weights", type: "select", value: "small", when: { mode: "memory" }, options: Object.entries(CONFIGS).map(([value, label]) => ({ value, label })) },
    { name: "length", label: "length", type: "range", min: 10, max: 50, step: 1, value: 30, live: true, when: { mode: "memory" } },
  ],
  setup(params) {
    const mode = params.mode || "read";
    if (mode === "memory") return { state: null, frames: memoryFrames(params) };
    const text = SENTENCES[params.sentence] || SENTENCES.cat;
    const run = readRun(text);
    const rec = new Recorder(({ k, blameAt, blameEdge, blame }) => {
      const out = unrolled(text, run, k, { blameAt, blameEdge, blame });
      if (!blame && k >= 0 && k < text.length - 1) topBars(run.probs[k], out);
      return out;
    });
    if (mode === "blame") {
      const T = text.length;
      rec.snap(`After reading the whole sentence, every prediction has an error. Training sends blame backwards through the same unrolled network.`, { k: T - 1, blame: true, code: "blame", line: 1, panels: [{ label: "multiplications back to step 1", value: T - 2 }] });
      for (let t = T - 2; t >= 0; t--) {
        const later = t < T - 2 ? ` and from step ${t + 2}'s memory (the rose line between the columns), passed back through the loop weights` : "";
        rec.snap(`Step ${t + 1} ("${show(text[t])}"): its memory is blamed from its own prediction of "${show(text[t + 1])}"${later}.${t === 0 ? ` The error at the last step has now passed through ${T - 2} multiplications to get here.` : ""}`, { k: T - 1, blame: true, blameAt: t, blameEdge: t + 1 < T - 1 ? t + 1 : null, code: "blame", line: t < T - 2 ? 3 : 2, panels: [{ label: "step", value: t + 1 }, { label: "multiplications from the last error", value: T - 2 - t }] });
      }
      return { state: null, frames: rec.frames };
    }
    rec.snap(`The network reads "${text}" one character at a time, starting with a blank memory.`, { k: -1, code: "read", line: 1, panels: [] });
    for (let t = 0; t < text.length; t++) {
      const p = run.probs[t];
      const best = p.indexOf(Math.max(...p));
      let cap = `Step ${t + 1}: read "${show(text[t])}". The new memory mixes this character with the old memory (the two orange lines).`;
      if (t < text.length - 1) cap += ` It expects "${show(CH[best])}" next (${Math.round(p[best] * 100)}%)${CH[best] === text[t + 1] ? "." : `, but "${show(text[t + 1])}" comes.`}`;
      if (text.slice(0, t + 1).endsWith("on the ")) cap += ` This is the hard one: "mat" or "rug" depends on "cat" or "dog", ${t + 1 - 4} characters back. The memory has carried it.`;
      rec.snap(cap, { k: t, code: "read", line: t < text.length - 1 ? 4 : 3, panels: [{ label: "step", value: t + 1 }, { label: "expects next", value: t < text.length - 1 ? `"${show(CH[best])}" ${Math.round(p[best] * 100)}%` : "–" }] });
    }
    return { state: null, frames: rec.frames };
  },
};

function memoryFrames(params) {
  const cfg = DATA.influence[params.weights] ? params.weights : "small";
  const L = num(params.length, 30, 10, 50);
  const vals = DATA.influence[cfg].slice(0, L - 1);
  const Pl = plot({ id: "mem", x: 50, y: 24, w: 570, h: 230, xDomain: [1, L + 1], yDomain: [-25, 1], xLabel: "step", yLabel: "how much step 1 still matters (powers of ten, log scale)", xTicks: [2, 10, 20, 30, 40, 50].filter((v) => v <= L), yTicks: [0, -5, -10, -15, -20, -25], format: (v) => (v > 0 ? String(v) : v === 0 ? "1" : `1e${Math.round(v)}`.replace("-", "−")) });
  const out = [...Pl.prims];
  const bw = Math.max(2, (570 / L) * 0.7);
  vals.forEach((v, i) => {
    const lg = Math.max(-25, Math.log10(Math.max(v, 1e-30)));
    const x = Pl.sx(i + 2);
    out.push({ k: "path", id: `m${i}`, points: [[x - bw / 2, Pl.sy(lg)], [x + bw / 2, Pl.sy(lg)], [x + bw / 2, Pl.sy(-25)], [x - bw / 2, Pl.sy(-25)]], closed: true, fill: true, state: lg < -6 ? "compare" : "done" });
  });
  out.push({ k: "edge", id: "million", x1: Pl.sx(1), y1: Pl.sy(-6), x2: Pl.sx(L + 1), y2: Pl.sy(-6), state: "muted", dashed: true });
  out.push({ k: "text", id: "million-l", x: Pl.sx(L + 1) - 4, y: Pl.sy(-6) - 6, text: "one in a million", anchor: "end", size: 11, state: "muted" });
  const last = vals[vals.length - 1];
  const below = vals.findIndex((v) => v < 1e-6);
  let cap;
  if (cfg === "gated") cap = `Carry 90%: each step keeps 90% of the old memory untouched, so the influence of step 1 fades slowly. After ${L} steps it is still ${fmt(last, 3)}. This is the idea behind LSTM and GRU.`;
  else cap = `${CONFIGS[cfg]}: every step multiplies the influence of step 1 by another factor smaller than 1. ${below >= 0 ? `It drops below one in a million at step ${below + 2}` : "It is still above one in a million"}, and after ${L} steps it is ${last.toExponential(1)}. The gradient that would teach the network to use step 1 is just as small.`;
  const rec = new Recorder(() => out);
  rec.snap(cap, { code: "memory", line: cfg === "gated" ? 4 : 3, panels: [{ label: `influence of step 1 at step ${L}`, value: last >= 0.01 ? fmt(last, 3) : last.toExponential(1) }] });
  return rec.frames;
}
