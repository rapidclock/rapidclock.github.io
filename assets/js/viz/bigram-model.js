// The smallest language model: count which word follows which, turn each
// row of counts into probabilities, then generate (sample the next word
// from the last word's row) or score a sentence (multiply its pairs'
// probabilities). Same model as the program on the page.
import { inputError, Recorder, rng } from "./engine.js";

const CORPORA = {
  cats: "the cat sat on the mat . the dog sat on the rug . the cat chased the dog . the dog chased the cat . the cat sat on the rug . the dog sat on the mat .",
  mary: "mary had a little lamb . the lamb was white as snow . mary went to school . the lamb went to school . the lamb was sure to go .",
};
const MAX_WORDS = 18;
const STEPS = 12;
const TABLE = { x: 84, y: 84, size: 216 };
const BARS = { x: 410, y: 52, w: 290, h: 170 };
const TEXT_Y = 344;

const tokenize = (s) => String(s || "").toLowerCase().replace(/([.,;:!?])/g, " $1 ").split(/\s+/).filter(Boolean);
const pct = (p) => `${Math.round(p * 100)}%`;

function train(tokens) {
  const vocab = [...new Set(tokens)];
  const counts = new Map(vocab.map((w) => [w, new Map()]));
  for (let i = 0; i + 1 < tokens.length; i++) {
    const row = counts.get(tokens[i]);
    row.set(tokens[i + 1], (row.get(tokens[i + 1]) || 0) + 1);
  }
  const prob = (prev, next) => {
    const row = counts.get(prev);
    if (!row || !row.size) return 0;
    const total = [...row.values()].reduce((a, b) => a + b, 0);
    return (row.get(next) || 0) / total;
  };
  let nll = 0;
  for (let i = 0; i + 1 < tokens.length; i++) nll -= Math.log(prob(tokens[i], tokens[i + 1]));
  const loss = nll / (tokens.length - 1);
  return { vocab, counts, prob, loss };
}

function model(params) {
  const tokens = tokenize(params.text);
  if (tokens.length < 4) throw inputError("Give the corpus at least four words.");
  const m = train(tokens);
  if (m.vocab.length > MAX_WORDS) throw inputError(`This corpus has ${m.vocab.length} different words; keep it to ${MAX_WORDS} or fewer so the table fits.`);
  return m;
}

function scene(m, { row = null, col = null, bars = null, pick = null, words = [], wordStates = [], notes = [] }) {
  const V = m.vocab.length;
  const c = TABLE.size / V;
  const out = [];
  out.push({ k: "text", id: "t-title", x: TABLE.x + TABLE.size / 2, y: 16, text: "next word →", size: 12, variant: "muted" });
  out.push({ k: "text", id: "t-side", x: 8, y: TABLE.y - 8, text: "previous ↓", size: 12, variant: "muted", anchor: "start" });
  m.vocab.forEach((w, j) => out.push({ k: "text", id: `col-${j}`, x: TABLE.x + (j + 0.5) * c + 4, y: TABLE.y - 6, text: w, size: 11, anchor: "start", rotate: -50, state: col === j ? "active" : undefined }));
  m.vocab.forEach((w, i) => {
    out.push({ k: "text", id: `row-${i}`, x: TABLE.x - 6, y: TABLE.y + (i + 0.5) * c + 4, text: w, size: 11, anchor: "end", state: row === i ? "active" : undefined });
    m.vocab.forEach((n, j) => {
      const p = m.prob(w, n);
      const state = row === i && col === j ? "active" : undefined;
      out.push({ k: "cell", id: `c-${i}-${j}`, x: TABLE.x + j * c, y: TABLE.y + i * c, w: c, h: c, value: p, scale: "seq", state, label: c >= 24 && p > 0 ? (Math.round(p * 100) / 100).toString().replace(/^0/, "") : "" });
    });
  });
  if (row != null) {
    // A rose outline round the row being read.
    const [x0, y0, x1, y1] = [TABLE.x - 2, TABLE.y + row * c - 2, TABLE.x + TABLE.size + 2, TABLE.y + (row + 1) * c + 2];
    [[x0, y0, x1, y0], [x1, y0, x1, y1], [x1, y1, x0, y1], [x0, y1, x0, y0]].forEach(([a, b, d, e], k) => out.push({ k: "edge", id: `halo-${k}`, x1: a, y1: b, x2: d, y2: e, state: "compare" }));
  }
  if (bars) {
    out.push({ k: "text", id: "b-title", x: BARS.x + BARS.w / 2, y: BARS.y - 26, text: bars.title, size: 12 });
    const bw = Math.min(56, (BARS.w - 8 * (bars.items.length - 1)) / Math.max(1, bars.items.length));
    const x0 = BARS.x + (BARS.w - (bw * bars.items.length + 8 * (bars.items.length - 1))) / 2;
    bars.items.forEach(([w, p], k) => {
      const bh = p * BARS.h;
      const bx = x0 + k * (bw + 8);
      out.push({ k: "box", id: `bar-${w}`, x: bx, y: BARS.y + BARS.h - bh, w: bw, h: bh, state: pick === w ? "active" : "compare" });
      out.push({ k: "text", id: `barv-${w}`, x: bx + bw / 2, y: BARS.y + BARS.h - bh - 8, text: pct(p), size: 11, variant: "mono" });
      out.push({ k: "text", id: `barl-${w}`, x: bx + bw / 2, y: BARS.y + BARS.h + 15, text: w, size: 12, state: pick === w ? "active" : undefined });
    });
  }
  // The text at the bottom, as word chips that wrap onto a second line.
  let [x, y] = [24, TEXT_Y];
  words.forEach((w, k) => {
    const wpx = Math.max(26, w.length * 8.4 + 14, (notes[k] || "").length * 7.4 + 10);
    if (x + wpx > 700) [x, y] = [24, y + (notes.length ? 54 : 34)];
    out.push({ k: "node", id: `w-${k}`, shape: "rect", x: x + wpx / 2, y, w: wpx, h: 24, label: w, state: wordStates[k], sub: notes[k] });
    x += wpx + 6;
  });
  return out;
}

function generate(m, params) {
  const start = tokenize(params.start)[0] || m.vocab[0];
  if (!m.counts.has(start)) throw inputError(`"${start}" is not in the corpus, so the model has no row for it. Pick a word from the table.`);
  const r = rng(Number(params.seed) || 0);
  const words = [start];
  const rec = new Recorder((o) => scene(m, o));
  const states = () => words.map((_, k) => (k === words.length - 1 ? "active" : undefined));
  rec.snap(`The table counts which word follows which in the corpus, then turns each row into probabilities (darker is likelier). To generate, start from "${start}" and repeatedly sample the next word from the last word's row.`, { words, wordStates: states(), line: 1 });
  for (let s = 0; s < STEPS; s++) {
    const last = words[words.length - 1];
    const i = m.vocab.indexOf(last);
    const items = m.vocab.map((w) => [w, m.prob(last, w)]).filter(([, p]) => p > 0).sort((a, b) => b[1] - a[1]);
    if (!items.length) {
      rec.snap(`"${last}" was the last word of the corpus and never had a follower, so its row is empty and generation stops here.`, { row: i, words: [...words], wordStates: states(), line: 3 });
      break;
    }
    const title = `P(next word | "${last}")`;
    const forced = items.length === 1;
    rec.snap(forced
      ? `After "${last}" the model has only ever seen "${items[0][0]}", so the choice is forced.`
      : `Row "${last}": ${items.map(([w, p]) => `"${w}" ${pct(p)}`).join(", ")}. The model rolls a weighted die.`, { row: i, bars: { title, items }, words: [...words], wordStates: states(), line: 3 });
    let u = r.next();
    let pick = items[items.length - 1][0];
    for (const [w, p] of items) {
      if ((u -= p) < 0) {
        pick = w;
        break;
      }
    }
    words.push(pick);
    const sense = s === STEPS - 1 ? " Each word fits the one before it, but nothing holds the sentence together: the model only ever looks one word back." : "";
    rec.snap(`It drew "${pick}" (probability ${pct(m.prob(last, pick))}) and appends it.${sense}`, { row: i, col: m.vocab.indexOf(pick), bars: { title, items }, pick, words: [...words], wordStates: states(), line: 4 });
  }
  return rec.frames;
}

function score(m, params) {
  const words = tokenize(params.sentence);
  if (words.length < 2) throw inputError("Type a sentence of at least two words to score.");
  const unknown = words.find((w) => !m.counts.has(w));
  if (unknown) throw inputError(`"${unknown}" is not in the corpus. A model that has never seen a word can give it no probability at all; try words from the table.`);
  const rec = new Recorder((o) => scene(m, o));
  const notes = words.map(() => "");
  const states = words.map(() => "muted");
  states[0] = undefined;
  let bits = 0;
  let zero = false;
  rec.snap(`Scoring "${words.join(" ")}": the model gives each word a probability given the word before it. Surprise is −log₂ of that probability, in bits: 1 bit is a coin flip, 0 bits is no surprise at all.`, { words, wordStates: [...states], notes: [...notes], line: 5 });
  for (let k = 1; k < words.length; k++) {
    const p = m.prob(words[k - 1], words[k]);
    const s = p > 0 ? -Math.log2(p) : Infinity;
    bits += s;
    zero ||= p === 0;
    notes[k] = p > 0 ? `${pct(p)} · ${s.toFixed(1)} bits` : "0% · never seen";
    states[k] = p > 0 ? "done" : "warn";
    const cap = p > 0
      ? `P("${words[k]}" | "${words[k - 1]}") = ${p.toFixed(2)}, a surprise of ${s.toFixed(2)} bits.`
      : `The corpus never has "${words[k - 1]}" followed by "${words[k]}", so the model gives it probability 0 and infinite surprise. One unseen pair makes the whole sentence impossible; real models smooth their counts so this never happens.`;
    rec.snap(cap, { row: m.vocab.indexOf(words[k - 1]), col: m.vocab.indexOf(words[k]), words, wordStates: [...states], notes: [...notes], line: 6 });
  }
  const n = words.length - 1;
  rec.snap(zero
    ? `Total: probability 0. Under this model the sentence cannot happen, however natural it sounds.`
    : `Total surprise ${bits.toFixed(2)} bits over ${n} predictions, ${(bits / n).toFixed(2)} bits per word. The sentence's probability is 2 to the minus ${bits.toFixed(2)}, about ${(2 ** -bits).toPrecision(2)}.`, { words, wordStates: [...states], notes: [...notes], line: 7 });
  return rec.frames;
}

function panels(m) {
  return [
    { label: "different words", value: m.vocab.length },
    { label: "loss on the corpus", value: `${m.loss.toFixed(3)} nats` },
    { label: "perplexity", value: Math.exp(m.loss).toFixed(2) },
  ];
}

const withPanels = (frames, m) => frames.map((f) => ({ ...f, panels: panels(m) }));

export default {
  title: "A word-pair language model",
  size: [720, 440],
  layout: "wide",
  legend: [["compare", "the current row"], ["active", "the chosen word"], ["warn", "a pair never seen"]],
  code: ["count[prev][next] += 1", "P = each row / its total", "repeat:", "  sample next from P[last]", "score(sentence):", "  p = P[prev][word]", "  surprise = −log₂ p"],
  fields: [
    { name: "corpus", label: "Corpus", type: "select", value: "cats", options: [{ value: "cats", label: "Cats and dogs", sets: { text: CORPORA.cats } }, { value: "mary", label: "Mary's lamb", sets: { text: CORPORA.mary } }] },
    { name: "text", label: "Corpus text (edit it)", type: "text", value: CORPORA.cats, size: 60 },
    { name: "start", label: "Start word", type: "text", value: "the", size: 8 },
    { name: "seed", label: "Seed", type: "range", min: 0, max: 9, step: 1, value: 0 },
    { name: "sentence", label: "Sentence to score", type: "text", value: "the mat sat on the dog .", size: 30 },
  ],
  actions: [{ id: "run", label: "Generate" }, { id: "score", label: "Score the sentence" }],
  setup(params) {
    const m = model(params);
    return { state: null, frames: withPanels(generate(m, params), m) };
  },
  act(id, state, params) {
    if (id !== "score") return null;
    const m = model(params);
    return withPanels(score(m, params), m);
  },
};
