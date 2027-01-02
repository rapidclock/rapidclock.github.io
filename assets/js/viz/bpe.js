// Byte-pair encoding, step by step: count every adjacent pair of symbols in
// the corpus (weighted by how often each word occurs), fuse the most common
// pair everywhere, record the merge, repeat. Encoding a new word replays the
// merges in the order they were learned. Same rules as the page's program,
// including the tie-break (the larger pair, as Python's max() picks it).
import { inputError, Recorder } from "./engine.js";

const CORPORA = {
  low: "low low low low low lower lower newest newest newest newest newest newest widest widest widest",
  para: "the farmer and the teacher walked together and the farmer was walking and the teacher was talking until they talked and walked together into the evening",
};
const ROWS = 7; // words per column
const COL_X = [16, 248];
const ROW_Y = 44;
const ROW_H = 30;
const LIST = { x: 492, y: 44 };
const CAND = { x: 24, y: 300, w: 430, h: 46 };

function wordsOf(text) {
  const counts = new Map();
  for (const w of String(text).split(/\s+/).filter(Boolean)) counts.set(w, (counts.get(w) || 0) + 1);
  return [...counts.entries()].sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1)).map(([w, count]) => ({ w, count, symbols: [...w, "_"] }));
}

function pairCounts(words) {
  const pairs = new Map();
  for (const { symbols, count } of words) {
    for (let i = 0; i + 1 < symbols.length; i++) {
      const key = `${symbols[i]}\u0000${symbols[i + 1]}`;
      pairs.set(key, (pairs.get(key) || 0) + count);
    }
  }
  // Highest count first; ties go to the larger pair, as max() does in Python.
  return [...pairs.entries()].map(([k, n]) => [k.split("\u0000"), n]).sort((a, b) => b[1] - a[1] || cmpPair(b[0], a[0]));
}

function cmpPair(a, b) {
  if (a[0] !== b[0]) return a[0] < b[0] ? -1 : 1;
  if (a[1] !== b[1]) return a[1] < b[1] ? -1 : 1;
  return 0;
}

function merge(symbols, [a, b]) {
  const out = [];
  for (let i = 0; i < symbols.length; i++) {
    if (symbols[i] === a && symbols[i + 1] === b) {
      out.push(a + b);
      i += 1;
    } else out.push(symbols[i]);
  }
  return out;
}

// Indices (in `symbols`) where the pair starts, left to right, without overlaps.
function hits(symbols, [a, b]) {
  const at = [];
  for (let i = 0; i + 1 < symbols.length; i++) {
    if (symbols[i] === a && symbols[i + 1] === b) {
      at.push(i);
      i += 1;
    }
  }
  return at;
}

const chipW = (s) => Math.max(18, s.length * 8 + 10);

function chipsRow(prefix, symbols, x, y, states = [], subs = []) {
  const out = [];
  let cx = x;
  symbols.forEach((s, k) => {
    const w = chipW(s);
    out.push({ k: "node", id: `${prefix}-${k}`, shape: "rect", x: cx + w / 2, y, w, h: 22, label: s, state: states[k], sub: subs[k] });
    cx += w + 3;
  });
  return out;
}

function stats(words, alphabet, merges) {
  const total = words.reduce((a, w) => a + w.count, 0);
  const tokens = words.reduce((a, w) => a + w.count * w.symbols.length, 0);
  return [
    { label: "vocabulary size", value: alphabet.length + merges.length },
    { label: "tokens per word", value: (tokens / total).toFixed(2) },
    { label: "merges learned", value: merges.length },
  ];
}

function train(text, n) {
  const words = wordsOf(text);
  if (!words.length) throw inputError("The corpus is empty.");
  const alphabet = [...new Set(words.flatMap((w) => w.symbols))].sort();
  const merges = [];
  const history = [{ words: words.map((w) => ({ ...w, symbols: [...w.symbols] })), merges: [] }];
  let cur = words;
  for (let m = 0; m < n; m++) {
    const cands = pairCounts(cur);
    if (!cands.length) break;
    const pair = cands[0][0];
    merges.push(pair);
    cur = cur.map((w) => ({ ...w, symbols: merge(w.symbols, pair) }));
    history.push({ words: cur, merges: [...merges], cands, pair });
  }
  return { alphabet, merges, history };
}

function drawCorpus(words, hl = null, fused = null) {
  const out = [];
  words.slice(0, 2 * ROWS).forEach((w, r) => {
    const x = COL_X[Math.floor(r / ROWS)];
    const y = ROW_Y + (r % ROWS) * ROW_H;
    out.push({ k: "text", id: `cnt-${r}`, x: x + 22, y: y + 4, text: `×${w.count}`, size: 11, variant: "muted", anchor: "end" });
    const states = [];
    if (hl) for (const i of hits(w.symbols, hl)) states[i] = states[i + 1] = "active";
    if (fused) w.symbols.forEach((s, k) => { if (s === fused) states[k] = "new"; });
    out.push(...chipsRow(`w${r}`, w.symbols, x + 28, y, states));
  });
  if (words.length > 2 * ROWS) out.push({ k: "text", id: "more", x: COL_X[1] + 28, y: ROW_Y + ROWS * ROW_H, text: `and ${words.length - 2 * ROWS} more words`, size: 11, variant: "muted", anchor: "start" });
  return out;
}

function drawMerges(merges, latest) {
  const out = [{ k: "text", id: "ml-title", x: LIST.x, y: LIST.y - 22, text: "merges, in the order learned", size: 12, anchor: "start" }];
  merges.forEach(([a, b], k) => {
    const col = Math.floor(k / 15);
    out.push({ k: "text", id: `ml-${k}`, x: LIST.x + col * 112, y: LIST.y + (k % 15) * 16, text: `${k + 1}. ${a} + ${b}`, size: 12, variant: "mono", anchor: "start", state: k === latest ? "new" : undefined });
  });
  return out;
}

function drawCands(cands) {
  const out = [{ k: "text", id: "cand-title", x: CAND.x, y: CAND.y - 22, text: "most common pairs now", size: 12, anchor: "start" }];
  if (!cands) return out;
  const top = cands.slice(0, 5);
  const max = top[0][1];
  const bw = (CAND.w - 4 * 10) / 5;
  top.forEach(([[a, b], n], k) => {
    const bh = (n / max) * CAND.h;
    const x = CAND.x + k * (bw + 10);
    out.push({ k: "box", id: `cand-b${k}`, x, y: CAND.y + CAND.h - bh, w: bw, h: bh, state: k === 0 ? "active" : "compare" });
    out.push({ k: "text", id: `cand-n${k}`, x: x + bw / 2, y: CAND.y + CAND.h - bh - 7, text: String(n), size: 11, variant: "mono" });
    out.push({ k: "text", id: `cand-l${k}`, x: x + bw / 2, y: CAND.y + CAND.h + 15, text: `${a} + ${b}`, size: 12, variant: "mono" });
  });
  return out;
}

function trainFrames(params) {
  const n = Math.max(0, Math.min(30, Math.round(Number(params.merges) || 0)));
  const { alphabet, history } = train(params.text, n);
  const rec = new Recorder((o) => o.scene);
  const first = history[0];
  rec.snap(`Each word starts as single characters, with "_" marking where the word ends. The ×n shows how often the word occurs. The vocabulary is just the ${alphabet.length} characters: ${alphabet.join(" ")}.${n === 0 ? " Slide the merges up to start learning." : ""}`, {
    scene: [...drawCorpus(first.words), ...drawMerges([], -1), ...drawCands(null)],
    panels: stats(first.words, alphabet, []),
    line: 1,
  });
  for (let m = 1; m < history.length; m++) {
    const prev = history[m - 1];
    const { pair, cands, words, merges } = history[m];
    const [a, b] = pair;
    const n0 = cands[0][1];
    const tie = cands[1] && cands[1][1] === n0 ? ` "${cands[1][0].join(" + ")}" also appears ${n0} times; ties go to the pair that sorts last, as in the program.` : "";
    rec.snap(`Merge ${m}: count every adjacent pair, weighting each word by how often it occurs. "${a} + ${b}" is the most common, ${n0} times.${tie}`, {
      scene: [...drawCorpus(prev.words, pair), ...drawMerges(prev.merges, -1), ...drawCands(cands)],
      panels: stats(prev.words, alphabet, prev.merges),
      line: 3,
    });
    const whole = b.endsWith("_") && words.some((w) => w.symbols.length === 1 && w.symbols[0] === a + b);
    rec.snap(`Fuse it everywhere into one symbol, "${a + b}", and add it to the vocabulary.${whole ? ` "${a + b}" is a whole word now: the word "${(a + b).slice(0, -1)}" is a single token.` : ""}`, {
      scene: [...drawCorpus(words, null, a + b), ...drawMerges(merges, merges.length - 1), ...drawCands(cands)],
      panels: stats(words, alphabet, merges),
      line: 4,
    });
  }
  if (history.length - 1 < n) {
    const last = history[history.length - 1];
    rec.snap(`No pairs are left: every word is a single token. The vocabulary cannot usefully grow from this corpus.`, { scene: [...drawCorpus(last.words), ...drawMerges(last.merges, -1), ...drawCands(null)], panels: stats(last.words, alphabet, last.merges), line: 2 });
  }
  return rec.frames;
}

function encodeFrames(params) {
  const n = Math.max(0, Math.min(30, Math.round(Number(params.merges) || 0)));
  const { alphabet, merges, history } = train(params.text, n);
  const word = String(params.word || "").trim();
  if (!word || /\s/.test(word)) throw inputError("Type one word to encode.");
  const vocab = [...alphabet, ...merges.map(([a, b]) => a + b)];
  const final = history[history.length - 1];
  const rec = new Recorder((o) => o.scene);
  let symbols = [...word, "_"];
  const Y = 120;
  const scene = (states, subs) => [
    { k: "text", id: "enc-title", x: 24, y: Y - 40, text: `encoding "${word}" with the ${merges.length} merges learned from the corpus`, size: 12, anchor: "start" },
    ...chipsRow("e", symbols, 24, Y, states, subs),
    ...drawMerges(merges, -1),
  ];
  const unknown = symbols.filter((s) => !alphabet.includes(s));
  const panels = (syms) => [{ label: "tokens", value: syms.length }, { label: "vocabulary size", value: vocab.length }, { label: "tokens per word in the corpus", value: (final.words.reduce((a, w) => a + w.count * w.symbols.length, 0) / final.words.reduce((a, w) => a + w.count, 0)).toFixed(2) }];
  rec.snap(`Start from characters, plus "_" for the end of the word.${unknown.length ? ` "${[...new Set(unknown)].join("")}" never occurs in the corpus, so this vocabulary has no token for it. Real tokenisers start from the 256 byte values, so nothing is ever unknown.` : ""}`, {
    scene: scene(symbols.map((s) => (alphabet.includes(s) ? undefined : "warn")), []),
    panels: panels(symbols),
    line: 5,
  });
  merges.forEach((pair, k) => {
    const at = hits(symbols, pair);
    if (!at.length) return;
    const states = [];
    for (const i of at) states[i] = states[i + 1] = "active";
    rec.snap(`Merge ${k + 1}, "${pair.join(" + ")}", applies here. Merges are replayed in the order they were learned, skipping those that do not apply.`, { scene: scene(states, []), panels: panels(symbols), line: 6 });
    symbols = merge(symbols, pair);
    rec.snap(`Fused into "${pair.join("")}".`, { scene: scene(symbols.map((s) => (s === pair.join("") ? "new" : undefined)), []), panels: panels(symbols), line: 6 });
  });
  const ids = symbols.map((s) => (vocab.includes(s) ? String(vocab.indexOf(s)) : "?"));
  const known = word.length + 1 > symbols.length ? ` ${word.length + 1} symbols (the letters and "_") became ${symbols.length} token${symbols.length === 1 ? "" : "s"}.` : " No merge applied: the word stays as single characters.";
  rec.snap(`Done. These are the tokens the model would see, each replaced by its number in the vocabulary.${known}${unknown.length ? ` A "?" has no number, because the corpus never contained it.` : ""}`, { scene: scene(symbols.map((s) => (vocab.includes(s) ? "done" : "warn")), ids), panels: panels(symbols), line: 7 });
  return rec.frames;
}

export default {
  title: "Byte-pair encoding",
  size: [720, 380],
  layout: "wide",
  legend: [["active", "the pair being merged"], ["new", "just fused"], ["done", "final tokens"]],
  code: ["words = characters + \"_\"", "repeat n times:", "  pair = most common pair", "  fuse pair everywhere", "encode(word):", "  for each merge, in order:", "    fuse it where it fits", "  look up each token's id"],
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "train", options: [{ value: "train", label: "Learn the merges" }, { value: "encode", label: "Encode a word" }] },
    { name: "corpus", label: "Corpus", type: "select", value: "low", options: [{ value: "low", label: "low / lower / newest / widest", sets: { text: CORPORA.low } }, { value: "para", label: "A paragraph of English", sets: { text: CORPORA.para } }] },
    { name: "text", label: "Corpus text", type: "text", value: CORPORA.low, size: 60 },
    { name: "merges", label: "Number of merges", type: "range", min: 0, max: 30, step: 1, value: 10, live: true },
    { name: "word", label: "Word to encode", type: "text", value: "lowest", size: 14, when: { mode: "encode" } },
  ],
  // A page that brings its own sentences gets them as a third corpus, chosen at the start: the menu then names
  // what is shown, and choosing it again brings the sentences back.
  configure(params) {
    if (params.text == null || Object.values(CORPORA).includes(params.text)) return {};
    const own = { value: "page", label: "A few sentences like the stories", sets: { text: params.text } };
    return { fields: this.fields.map((f) => (f.name === "corpus" ? { ...f, value: "page", options: [...f.options, own] } : f)) };
  },
  setup(params) {
    return { state: null, frames: params.mode === "encode" ? encodeFrames(params) : trainFrames(params) };
  },
};
