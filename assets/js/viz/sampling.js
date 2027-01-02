// From a model's scores to one chosen token: temperature reshapes the
// distribution, top-k and top-p (nucleus) cut its tail, then a weighted die
// picks. Same functions as the page's program; the default scores are the
// program's.
import { Recorder, rng } from "./engine.js";

const PRESETS = {
  program: { label: "The program's six words", words: ["mat", "sofa", "floor", "roof", "moon", "piano"], logits: [4, 3, 2.5, 1, 0, -1] },
  confident: { label: "Confident", words: ["mat", "sofa", "floor", "bed", "rug", "chair", "roof", "table", "moon", "piano"], logits: [7, 3.5, 3, 2.6, 2.2, 1.8, 1, 0.6, -0.5, -1.5] },
  unsure: { label: "Unsure", words: ["mat", "sofa", "floor", "bed", "rug", "chair", "roof", "table", "moon", "piano"], logits: [2.4, 2.3, 2.2, 2.1, 2.0, 1.8, 1.5, 1.2, 0.2, -0.5] },
  tail: { label: "Long tail", words: ["mat", "sofa", "floor", "bed", "rug", "chair", "roof", "table", "moon", "piano"], logits: [4, 2.6, 2.4, 2.2, 2.0, 1.9, 1.8, 1.7, 1.6, 1.5] },
};
const BARS = { x: 48, y: 64, w: 600, h: 190 };
const CHIPS_Y = 318;

const softmax = (z) => {
  const m = Math.max(...z);
  const e = z.map((v) => Math.exp(v - m));
  const s = e.reduce((a, b) => a + b, 0);
  return e.map((v) => v / s);
};
const pct = (p) => (p >= 0.995 ? "100%" : p < 0.005 && p > 0 ? "<1%" : `${Math.round(p * 100)}%`);

function adjust(params) {
  const P = PRESETS[params.preset] || PRESETS.program;
  const T = Math.max(0.1, Number(params.temp) || 1);
  const k = Math.round(Number(params.topk) || 11);
  const topP = Math.min(1, Math.max(0.05, Number(params.topp) || 1));
  const base = softmax(P.logits);
  const tempered = softmax(P.logits.map((v) => v / T));
  const order = tempered.map((p, i) => [p, i]).sort((a, b) => b[0] - a[0]).map(([, i]) => i);
  const keep = new Set(order.slice(0, k <= 10 ? k : order.length));
  // top-p: the smallest set of most likely tokens whose total reaches topP
  const nucleus = [];
  let cum = 0;
  const kept = [...keep].reduce((a, i) => a + tempered[i], 0); // top-p measures shares of what top-k has left
  for (const i of order) {
    if (!keep.has(i)) continue;
    nucleus.push(i);
    cum += tempered[i] / kept;
    if (topP < 1 && cum >= topP - 1e-12) break; // at 1 the cut is off: a rounded total must not stop it early
  }
  const allowed = new Set(nucleus);
  const z = nucleus.reduce((a, i) => a + tempered[i], 0);
  const final = tempered.map((p, i) => (allowed.has(i) ? p / z : 0));
  return { P, T, k, topP, base, final, allowed, kCut: k <= 10 && k < order.length, pCut: allowed.size < keep.size };
}

function scene(A, draws = [], latest = -1) {
  const { P, base, final, allowed } = A;
  const N = P.words.length;
  const gap = 10;
  const bw = (BARS.w - gap * (N - 1)) / N;
  const out = [];
  const scale = BARS.h / Math.max(...base, ...final); // the tallest bar fills the height
  P.words.forEach((w, i) => {
    const x = BARS.x + i * (bw + gap);
    const hb = base[i] * scale;
    const hf = final[i] * scale;
    const on = allowed.has(i);
    out.push({ k: "box", id: `base-${i}`, x, y: BARS.y + BARS.h - hb, w: bw, h: hb, state: "ghost" });
    out.push({ k: "box", id: `fin-${i}`, x: x + bw * 0.2, y: BARS.y + BARS.h - hf, w: bw * 0.6, h: hf, state: latest >= 0 && draws[latest] === i ? "active" : "done" });
    out.push({ k: "text", id: `pv-${i}`, x: x + bw / 2, y: BARS.y + BARS.h - Math.max(hb, hf) - 8, text: on ? pct(final[i]) : "out", size: 11, variant: "mono", state: on ? undefined : "muted" });
    out.push({ k: "text", id: `lab-${i}`, x: x + bw / 2, y: BARS.y + BARS.h + 16, text: w, size: 12, state: on ? undefined : "muted" });
  });
  // a bracket over the tokens still allowed
  const idx = [...allowed].sort((a, b) => a - b);
  const contiguous = idx.every((v, n) => n === 0 || v === idx[n - 1] + 1);
  if (idx.length && contiguous) {
    const x1 = BARS.x + idx[0] * (bw + gap);
    const x2 = BARS.x + idx[idx.length - 1] * (bw + gap) + bw;
    const y = BARS.y - 30;
    out.push({ k: "path", id: "bracket", points: [[x1, y + 8], [x1, y], [x2, y], [x2, y + 8]], state: "active" });
    out.push({ k: "text", id: "bracket-l", x: (x1 + x2) / 2, y: y - 8, text: `${idx.length} token${idx.length > 1 ? "s" : ""} can be drawn`, size: 11, state: "active" });
  }
  out.push({ k: "text", id: "key", x: BARS.x + BARS.w, y: BARS.y + BARS.h + 40, text: "grey: the model's own distribution   teal: after your settings", size: 11, anchor: "end", variant: "muted" });
  // the draws so far
  let [x, y] = [BARS.x, CHIPS_Y];
  draws.forEach((i, n) => {
    const w = P.words[i];
    const cw = w.length * 8.4 + 16;
    if (x + cw > BARS.x + BARS.w) [x, y] = [BARS.x, y + 32];
    out.push({ k: "node", id: `draw-${n}`, shape: "rect", x: x + cw / 2, y, w: cw, h: 24, label: w, state: n === latest ? "active" : undefined });
    x += cw + 6;
  });
  return out;
}

function panels(A) {
  const ent = -A.final.reduce((s, p) => s + (p > 0 ? p * Math.log2(p) : 0), 0);
  return [
    { label: "tokens that can be drawn", value: `${A.allowed.size} of ${A.P.words.length}` },
    { label: "top token's probability", value: pct(Math.max(...A.final)) },
    { label: "entropy", value: `${ent.toFixed(2)} bits` },
  ];
}

function describe(A) {
  const { T, kCut, pCut, k, topP, allowed, P } = A;
  const parts = [];
  if (T < 0.95) parts.push(`temperature ${T} divides the scores by less than 1, which stretches the gaps between them: the favourite grows`);
  else if (T > 1.05) parts.push(`temperature ${T} shrinks the gaps between the scores: the distribution flattens and unlikely words gain`);
  else parts.push("at temperature 1 the probabilities are the model's own");
  if (kCut) parts.push(`top-k keeps only the ${k} most likely`);
  if (pCut) parts.push(`top-p keeps the smallest set whose probabilities add up to ${Math.round(topP * 100)}%`);
  const piano = P.words.indexOf("piano");
  const tail = piano >= 0 && allowed.has(piano) ? ` "piano" can be drawn, with probability ${pct(A.final[piano])}.` : piano >= 0 ? ` "piano" cannot be drawn at all.` : "";
  const text = `${parts.join("; ")}.${tail} Press Draw 20 to sample.`;
  return text[0].toUpperCase() + text.slice(1);
}

export default {
  title: "Choosing the next token",
  size: [680, 390],
  layout: "wide",
  legend: [["ghost", "model's distribution"], ["done", "after temperature, top-k, top-p"], ["active", "just drawn"]],
  code: ["p = softmax(scores / T)", "keep the k most likely, rescale", "keep the smallest set", "  with total ≥ top-p", "renormalise", "draw from p"],
  fields: [
    { name: "preset", label: "Scores", type: "select", value: "program", options: Object.entries(PRESETS).map(([value, p]) => ({ value, label: p.label })) },
    { name: "temp", label: "Temperature", type: "range", min: 0.1, max: 2.5, step: 0.1, value: 1, live: true, format: (v) => Number(v).toFixed(1) },
    { name: "topk", label: "Top-k", type: "range", min: 1, max: 11, step: 1, value: 11, live: true, format: (v) => (v > 10 ? "off" : String(v)) },
    { name: "topp", label: "Top-p", type: "range", min: 0.1, max: 1, step: 0.05, value: 1, live: true, format: (v) => (v >= 1 ? "off" : Number(v).toFixed(2)) },
  ],
  actions: [{ id: "draw", label: "Draw 20" }],
  setup(params) {
    const A = adjust(params);
    const rec = new Recorder(() => scene(A));
    rec.snap(describe(A), { line: 1, panels: panels(A) });
    return { state: { draws: 0 }, frames: rec.frames };
  },
  act(id, state, params) {
    if (id !== "draw") return null;
    const A = adjust(params);
    state.draws += 1;
    const r = rng(100 + state.draws);
    const draws = [];
    const rec = new Recorder(({ n }) => scene(A, draws.slice(0, n + 1), n));
    for (let n = 0; n < 20; n++) {
      let u = r.next();
      let pick = A.final.findIndex((p) => (u -= p) < 0);
      if (pick < 0) pick = A.final.reduce((b, p, i) => (p > 0 ? i : b), 0);
      draws.push(pick);
    }
    const counts = new Map();
    draws.forEach((i) => counts.set(A.P.words[i], (counts.get(A.P.words[i]) || 0) + 1));
    const summary = [...counts.entries()].sort((a, b) => b[1] - a[1]).map(([w, c]) => `${w} ×${c}`).join(", ");
    for (let n = 0; n < 20; n++) {
      const cap = n < 19
        ? `Draw ${n + 1}: "${A.P.words[draws[n]]}" (probability ${pct(A.final[draws[n]])}).`
        : `Twenty draws: ${summary}. ${counts.size === 1 ? "No variety at all: these settings are as good as always picking the favourite." : `${counts.size} different words.`}`;
      rec.snap(cap, { n, line: 6, panels: panels(A) });
    }
    return rec.frames;
  },
};
