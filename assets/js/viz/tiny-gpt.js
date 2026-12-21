// The GPT trained by the program on the "Build a GPT" page, running in the
// browser: the exported weights (scripts/export_tiny_gpt.py) and the same
// forward pass, embed → 2 × (attention + MLP) → unembed. It writes one
// character per frame and shows where the last position looks.
import { inputError, Recorder, rng } from "./engine.js";

const M = await fetch(new URL("../../data/tiny-gpt.json", import.meta.url)).then((r) => r.json());
const { chars: CHARS, d: Dm, context: CTX } = M;
const V = CHARS.length;
const ANIMALS = { cat: "mat", dog: "rug", bird: "branch", cow: "grass" };

// ---- the forward pass (the page's GPT.__call__) ----------------------------
const row = (flat, i, n) => flat.slice(i * n, (i + 1) * n);
function matvec(x, W, n, m) {
  const out = new Float64Array(m);
  for (let i = 0; i < n; i++) {
    const xi = x[i];
    if (xi) for (let j = 0; j < m; j++) out[j] += xi * W[i * m + j];
  }
  return out;
}
function layerNorm(x) {
  const mean = x.reduce((a, b) => a + b, 0) / x.length;
  const sd = Math.sqrt(x.reduce((a, b) => a + (b - mean) ** 2, 0) / x.length) + 1e-5;
  return x.map((v) => (v - mean) / sd);
}
function softmax(z) {
  const m = Math.max(...z);
  const e = z.map((v) => (v === -Infinity ? 0 : Math.exp(v - m)));
  const s = e.reduce((a, b) => a + b, 0);
  return e.map((v) => v / s);
}

/**
 * Run the model on `ids`. Options: `hide` (positions no one may attend to),
 * `noPositions`. Returns next-character probabilities at every position and
 * each layer's attention weights for the last position.
 */
function forward(ids, { hide = new Set(), noPositions = false } = {}) {
  const T = ids.length;
  let x = ids.map((id, t) => {
    const e = row(M.tok, id, Dm);
    if (!noPositions) {
      const p = row(M.pos, t, Dm);
      for (let k = 0; k < Dm; k++) e[k] += p[k];
    }
    return Float64Array.from(e);
  });
  const lastAttention = [];
  for (const b of M.blocks) {
    const h = x.map(layerNorm);
    const q = h.map((v) => matvec(v, b.q, Dm, Dm));
    const k = h.map((v) => matvec(v, b.k, Dm, Dm));
    const v = h.map((u) => matvec(u, b.v, Dm, Dm));
    const scale = Dm ** -0.5;
    x = x.map((xi, i) => {
      const scores = k.map((kj, j) => (j > i || hide.has(j) ? -Infinity : q[i].reduce((a, qv, n) => a + qv * kj[n], 0) * scale));
      const w = softmax(scores);
      if (i === T - 1) lastAttention.push(w);
      const mixed = new Float64Array(Dm);
      w.forEach((wj, j) => { if (wj) for (let n = 0; n < Dm; n++) mixed[n] += wj * v[j][n]; });
      const o = matvec(mixed, b.o, Dm, Dm);
      return xi.map((val, n) => val + o[n]);
    });
    x = x.map((xi) => {
      const up = matvec(layerNorm(xi), b.up, Dm, 4 * Dm).map((u) => Math.max(0, u));
      const down = matvec(up, b.down, 4 * Dm, Dm);
      return xi.map((val, n) => val + down[n]);
    });
  }
  const probs = x.map((xi) => softmax(Array.from(matvec(layerNorm(xi), M.unembed, Dm, V))));
  return { probs, lastAttention };
}

// ---- drawing -------------------------------------------------------------
const CHIP = { x0: 26, y: 76 };
const HEAT_Y = [128, 160];
const BARS = { x: 150, y: 236, w: 460, h: 130 };
const shown = (c) => (c === " " ? "␣" : c);

function scene({ text, start, att, probs, pick, layer, hide, ghost, cw, cells }) {
  const cx = (t) => CHIP.x0 + t * cw + cw / 2;
  const out = [];
  [...text].forEach((c, t) => out.push({ k: "node", id: `ch-${t}`, shape: "rect", x: cx(t), y: CHIP.y, w: cw - 2, h: 24, label: shown(c), state: hide.has(t) ? "ghost" : t >= start ? "new" : undefined }));
  if (ghost != null) out.push({ k: "node", id: `ch-${text.length}`, shape: "rect", x: cx(text.length), y: CHIP.y, w: cw - 2, h: 24, label: shown(ghost), state: "active" });
  const last = text.length - 1;
  // arcs from the last position, for the chosen layer
  att[layer].forEach((w, j) => {
    if (j === last || w < 0.05) return;
    const [x1, x2] = [cx(j), cx(last)];
    out.push({ k: "path", id: `arc-${j}`, points: [[x1, CHIP.y - 13], [(x1 + x2) / 2, CHIP.y - 16 - Math.min(48, (x2 - x1) * 0.18)], [x2, CHIP.y - 13]], smooth: true, state: "compare", width: 1 + 9 * w });
  });
  HEAT_Y.forEach((y, L) => {
    out.push({ k: "text", id: `heat-l${L}`, x: CHIP.x0 - 4, y: y + 4, text: `L${L + 1}`, size: 11, anchor: "end", state: L === layer ? "compare" : "muted" });
    for (let j = 0; j < cells; j++) {
      const w = j < att[L].length ? att[L][j] : 0;
      out.push({ k: "cell", id: `heat-${L}-${j}`, x: CHIP.x0 + j * cw, y: y - 12, w: cw, h: 24, value: w, scale: "seq", state: j >= att[L].length ? "ghost" : undefined, label: w >= 0.095 && cw >= 18 ? String(Math.round(w * 100)) : "" });
    }
  });
  out.push({ k: "text", id: "heat-t", x: CHIP.x0, y: HEAT_Y[1] + 28, text: `where the last position looks, in % (layer 1 and layer 2); arcs: layer ${layer + 1}`, size: 11, anchor: "start", variant: "muted" });
  // the six likeliest next characters
  const top = probs.map((p, i) => [p, i]).sort((a, b) => b[0] - a[0]).slice(0, 6);
  out.push({ k: "text", id: "bars-t", x: BARS.x + BARS.w / 2, y: BARS.y - 14, text: "the model's next character", size: 12 });
  const bw = (BARS.w - 5 * 14) / 6;
  top.forEach(([p, i], n) => {
    const x = BARS.x + n * (bw + 14);
    const h = p * BARS.h;
    out.push({ k: "box", id: `bar-${n}`, x, y: BARS.y + BARS.h - h, w: bw, h, state: i === pick ? "active" : "done" });
    out.push({ k: "text", id: `bar-p${n}`, x: x + bw / 2, y: BARS.y + BARS.h - h - 8, text: `${(p * 100).toFixed(p < 0.1 ? 1 : 0)}%`, size: 11, variant: "mono" });
    out.push({ k: "text", id: `bar-c${n}`, x: x + bw / 2, y: BARS.y + BARS.h + 18, text: `"${shown(CHARS[i])}"`, size: 13, variant: "mono", state: i === pick ? "active" : undefined });
  });
  return out;
}

function animalSpan(text) {
  const m = /^the ([a-z]+) /.exec(text);
  return m ? { word: m[1], from: 4, to: 4 + m[1].length } : null;
}

function run(params, state) {
  const prompt = String(params.prompt ?? "");
  if (!prompt) throw inputError("Type a prompt.");
  const bad = [...prompt].find((c) => !CHARS.includes(c));
  if (bad) throw inputError(`The model only knows these ${V} characters: ${CHARS.map(shown).join(" ")}. "${bad}" is not one of them.`);
  if (prompt.length > 30) throw inputError("Keep the prompt to 30 characters: the model was trained on windows of 32.");
  const layer = params.layer === "1" ? 0 : 1;
  const sample = params.decode === "sample";
  const temp = Math.max(0.1, Number(params.temp) || 1);
  const r = rng(11);
  const span = animalSpan(prompt);
  const hide = new Set();
  if (state.hide && span) for (let t = span.from; t < span.to; t++) hide.add(t);
  const noPositions = !!state.noPos;
  let text = prompt;
  const steps = [];
  while (steps.length < 20) {
    const ids = [...text].map((c) => CHARS.indexOf(c)).slice(-CTX);
    const offset = Math.max(0, text.length - CTX);
    const { probs, lastAttention } = forward(ids, { hide: new Set([...hide].map((t) => t - offset).filter((t) => t >= 0)), noPositions });
    const p = probs[probs.length - 1];
    let pick;
    if (!sample) pick = p.indexOf(Math.max(...p));
    else {
      const q = softmax(p.map((v) => Math.log(Math.max(v, 1e-12)) / temp));
      let u = r.next();
      pick = q.findIndex((v) => (u -= v) < 0);
      if (pick < 0) pick = q.length - 1;
    }
    steps.push({ text, att: lastAttention, probs: p, pick, offset });
    text += CHARS[pick];
    if (CHARS[pick] === ".") break;
  }
  // loss: mean -log P(next character) over the whole text, prompt included
  const ids = [...text].map((c) => CHARS.indexOf(c)).slice(-CTX);
  const { probs } = forward(ids, { hide, noPositions });
  let nll = 0;
  for (let t = 0; t + 1 < ids.length; t++) nll -= Math.log(Math.max(probs[t][ids[t + 1]], 1e-12));
  const loss = nll / (ids.length - 1);
  return { prompt, text, steps, layer, hide, span, loss, noPositions };
}

function frames(params, state, note = "") {
  const R = run(params, state);
  const cells = R.text.length + 1;
  const cw = Math.min(20, 710 / cells); // narrower chips for long texts
  const rec = new Recorder((o) => scene({ ...o, layer: R.layer, hide: R.hide, start: R.prompt.length, cw, cells }));
  const gen = R.text.slice(R.prompt.length);
  R.steps.forEach((s, n) => {
    const p = s.probs[s.pick];
    const c = CHARS[s.pick];
    const L2 = s.att[1];
    const bestJ = L2.indexOf(Math.max(...L2));
    const onAnimal = R.span ? L2.slice(R.span.from - s.offset, R.span.to - s.offset).reduce((a, b) => a + b, 0) : 0;
    let cap = `"${shown(c)}" with probability ${Math.round(p * 100)}%. Layer 2 looks most at "${shown(s.text[bestJ + s.offset])}" (position ${bestJ + s.offset + 1}, ${Math.round(L2[bestJ] * 100)}%).`;
    if (n === 0 && R.span && R.prompt.endsWith("on the ") && !R.hide.size && !R.noPositions) {
      const target = ANIMALS[R.span.word];
      cap = `To choose the first letter after "on the ", layer 2 puts ${Math.round(onAnimal * 100)}% of its attention on "${R.span.word}"${L2[bestJ] > 0.3 && bestJ >= R.span.from && bestJ < R.span.to ? ` (${Math.round(L2[bestJ] * 100)}% on its "${s.text[bestJ]}")` : ""}. The model predicts "${shown(c)}" (${Math.round(p * 100)}%).${R.span.word === "cat" ? ` For the cat it hardly needs to look: "mat" is its default answer.` : target ? ` That is the start of "${target}".` : ""}`;
    } else if (n === 0 && R.hide.size) {
      cap = `"${R.span.word}" is hidden from attention: no position may look at it. With no animal to go on, the model predicts "${shown(c)}" (${Math.round(p * 100)}%), its default.`;
    } else if (n === 0 && R.noPositions) {
      cap = `The position table is gone, so every character looks the same wherever it is. The model predicts "${shown(c)}" (${Math.round(p * 100)}%).`;
    }
    if (n === 0 && note) cap = `${note} ${cap}`;
    rec.snap(cap, { text: s.text, att: s.att, probs: s.probs, pick: s.pick, ghost: c, line: 3, panels: [{ label: "chosen character", value: `"${shown(c)}" ${(p * 100).toFixed(1)}%` }, { label: "written so far", value: gen.slice(0, n + 1).replace(/ /g, "␣") }, { label: "loss on this text", value: `${R.loss.toFixed(2)} nats per character` }] });
  });
  const lastF = rec.frames[rec.frames.length - 1];
  const done = R.noPositions
    ? ` Without positions it cannot tell where it is in the sentence, and the output falls apart.`
    : R.hide.size ? ` The animal was the only clue, so the answer is the default whatever the animal.` : "";
  lastF.caption += ` Finished: "${R.prompt}${gen}".${done}`;
  return rec.frames;
}

export default {
  title: "A trained GPT, one character at a time",
  size: [760, 400],
  layout: "wide",
  legend: [["new", "written by the model"], ["compare", "attention from the last position"], ["active", "chosen next character"]],
  code: ["ids = the text so far", "probs = gpt(ids)[last]", "pick the top (or sample)", "append it; stop at \".\""],
  fields: [
    { name: "preset", label: "Prompt", type: "select", value: "dog", options: [...Object.keys(ANIMALS).map((a) => ({ value: a, label: `the ${a} sleeps on the`, sets: { prompt: `the ${a} sleeps on the ` } })), { value: "own", label: "Your own" }] },
    { name: "prompt", label: "Prompt text", type: "text", value: "the dog sleeps on the ", size: 30 },
    { name: "layer", label: "Arcs for layer", type: "select", value: "2", options: [{ value: "1", label: "1" }, { value: "2", label: "2" }] },
    { name: "decode", label: "Decoding", type: "select", value: "greedy", options: [{ value: "greedy", label: "Greedy" }, { value: "sample", label: "Sample" }] },
    { name: "temp", label: "Temperature", type: "range", min: 0.2, max: 2, step: 0.1, value: 1, when: { decode: "sample" }, format: (v) => Number(v).toFixed(1) },
  ],
  actions: [{ id: "run", label: "Write" }, { id: "hide", label: "Hide the animal" }, { id: "nopos", label: "Remove the position table" }],
  setup(params) {
    const state = { hide: false, noPos: false };
    return { state, frames: frames(params, state) };
  },
  act(id, state, params) {
    if (id === "hide") {
      if (!animalSpan(String(params.prompt ?? ""))) throw inputError('Hiding the animal needs a prompt that starts "the <animal> ".');
      return frames(params, { hide: true, noPos: false });
    }
    if (id === "nopos") return frames(params, { hide: false, noPos: true });
    return null;
  },
};
