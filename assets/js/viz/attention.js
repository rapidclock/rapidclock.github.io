// Self-attention on hand-made 4-number word vectors, as in the page's
// program: each word's query is compared with every word's key, softmax
// turns the scores into weights, and the output is the weighted blend of
// the values. The matrix shows every word's weights; one word is followed
// step by step.
import { Recorder } from "./engine.js";

const diag = (d) => d.map((v, i) => d.map((_, j) => (i === j ? v : 0)));
const F = [0, 0, 0, 1]; // a filler word

const PRESETS = {
  river: {
    words: ["the", "bank", "of", "the", "river"],
    dims: ["place", "money", "water", "filler"],
    X: [F, [1, 0.5, 0.5, 0], F, F, [1, 0, 1, 0]],
    Wq: diag([2, 0, 2, 0]),
    Wk: diag([2, 0, 2, 0]),
    query: 2,
  },
  money: {
    words: ["the", "bank", "raised", "interest", "rates"],
    dims: ["place", "money", "water", "filler"],
    X: [F, [1, 0.5, 0.5, 0], [0, 0.3, 0, 0.7], [0, 1, 0, 0], [0, 1, 0, 0]],
    Wq: diag([2, 0, 2, 0]),
    Wk: diag([2, 0, 2, 0]),
    query: 2,
  },
  it: {
    words: ["the", "animal", "did", "not", "cross", "the", "street", "because", "it", "was", "tired"],
    dims: ["animate", "place", "pronoun", "filler"],
    X: [F, [1, 0, 0, 0], F, F, F, F, [0, 1, 0, 0], F, [0, 0, 1, 0], F, [0.6, 0, 0, 0.4]],
    // Only a pronoun asks a question: "who here is animate?"
    Wq: [[0, 0, 0, 0], [0, 0, 0, 0], [3, 0, 0, 0], [0, 0, 0, 0]],
    Wk: diag([2, 2, 2, 2]),
    query: 9,
  },
};

const CHIP_Y = 72;
const MAT = { x: 124, y: 140, size: 270 };
const STRIP = { x: 470, w: 56 };
const mul = (x, W) => W[0].map((_, j) => x.reduce((s, xi, i) => s + xi * W[i][j], 0));
const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
const two = (v) => (Math.abs(v) < 0.005 ? "0" : v.toFixed(2));

function attend(P, order, causal, T) {
  const X = order.map((i) => P.X[i]);
  const Q = X.map((x) => mul(x, P.Wq));
  const K = X.map((x) => mul(x, P.Wk));
  const V = X; // W_v is the identity, as in the program
  const scores = Q.map((q, i) => K.map((k, j) => (causal && j > i ? -Infinity : dot(q, k) / 2))); // divide by √d = 2
  const weights = scores.map((row) => {
    const m = Math.max(...row.map((s) => s / T));
    const e = row.map((s) => (s === -Infinity ? 0 : Math.exp(s / T - m)));
    const z = e.reduce((a, b) => a + b, 0);
    return e.map((v) => v / z);
  });
  const out = weights.map((w) => V[0].map((_, d) => w.reduce((s, wj, j) => s + wj * V[j][d], 0)));
  return { X, Q, scores, weights, out };
}

function chipLayout(words) {
  const ws = words.map((w) => Math.max(30, w.length * 8.5 + 14));
  const total = ws.reduce((a, b) => a + b, 0) + 8 * (words.length - 1);
  let x = (720 - total) / 2;
  return ws.map((w) => {
    const c = { x: x + w / 2, w };
    x += w + 8;
    return c;
  });
}

function strip(id, title, values, dims, y, scale = 1, state) {
  const out = [{ k: "text", id: `${id}-t`, x: STRIP.x, y: y - 26, text: title, size: 12, anchor: "start", state }];
  values.forEach((v, d) => {
    out.push({ k: "text", id: `${id}-d${d}`, x: STRIP.x + d * (STRIP.w + 4) + STRIP.w / 2, y: y - 8, text: dims[d], size: 10, variant: "muted" });
    out.push({ k: "cell", id: `${id}-c${d}`, x: STRIP.x + d * (STRIP.w + 4), y, w: STRIP.w, h: 26, value: Math.max(0, Math.min(1, v / scale)), scale: "seq", label: values.length ? two(v) : "" });
  });
  return out;
}

function draw(P, order, A, q, step, causal) {
  const N = order.length;
  const words = order.map((i) => P.words[i]);
  const chips = chipLayout(words);
  const c = Math.min(34, MAT.size / N);
  const out = [];
  // the sentence, with arcs from the query word once its weights are known
  words.forEach((w, j) => out.push({ k: "node", id: `tok-${order[j]}`, shape: "rect", x: chips[j].x, y: CHIP_Y, w: chips[j].w, h: 26, label: w, state: j === q ? "active" : step >= 3 && A.weights[q][j] >= 0.1 ? "compare" : undefined }));
  if (step >= 3) {
    A.weights[q].forEach((wt, j) => {
      if (j === q || wt < 0.02) return;
      const [x1, x2] = [chips[q].x, chips[j].x];
      const lift = Math.min(52, 16 + Math.abs(x2 - x1) * 0.18);
      out.push({ k: "path", id: `arc-${order[j]}`, points: [[x1, CHIP_Y - 13], [(x1 + x2) / 2, CHIP_Y - 13 - lift], [x2, CHIP_Y - 13]], smooth: true, state: "compare", width: 1 + 10 * wt });
    });
  }
  // the matrix: row i is how much word i attends to each word j
  words.forEach((w, j) => {
    out.push({ k: "text", id: `col-${order[j]}`, x: MAT.x + (j + 0.5) * c + 3, y: MAT.y - 6, text: w, size: 11, anchor: "start", rotate: -45, state: j === q && step >= 1 ? "active" : undefined });
    out.push({ k: "text", id: `row-${order[j]}`, x: MAT.x - 6, y: MAT.y + (j + 0.5) * c + 4, text: w, size: 11, anchor: "end", state: j === q ? "active" : undefined });
  });
  for (let i = 0; i < N; i++) {
    for (let j = 0; j < N; j++) {
      const hidden = causal && j > i;
      const mine = i === q;
      let value = A.weights[i][j];
      let label = c >= 30 && !hidden ? two(value).replace(/^0\./, ".") : "";
      let state = hidden ? "ghost" : undefined;
      if (mine && step < 3) {
        value = 0;
        label = step === 2 && !hidden ? two(A.scores[i][j]) : "";
        state = hidden ? "ghost" : step === 2 ? "compare" : "muted";
      } else if (mine) state = hidden ? "ghost" : "active";
      out.push({ k: "cell", id: `m-${order[i]}-${order[j]}`, x: MAT.x + j * c, y: MAT.y + i * c, w: c, h: c, value: hidden ? 0 : value, scale: "seq", label, state });
    }
  }
  // the selected word's vectors
  const dims = P.dims;
  out.push(...strip("before", `"${words[q]}" before: its vector x`, A.X[q], dims, 172));
  out.push(...strip("query", `its query, x · W_q`, step >= 1 ? A.Q[q] : [0, 0, 0, 0], dims, 252, 3, step === 1 ? "active" : undefined));
  out.push(...strip("after", `after: weights × values, summed`, step >= 4 ? A.out[q] : [0, 0, 0, 0], dims, 332, 1, step === 4 ? "active" : undefined));
  return out;
}

function settings(params) {
  const P = PRESETS[params.sentence] || PRESETS.river;
  const T = Math.max(0.1, Number(params.temp) || 1);
  return { P, T, causal: params.mask === "on" };
}

function frames(P, order, q, T, causal, intro) {
  const A = attend(P, order, causal, T);
  const words = order.map((i) => P.words[i]);
  const N = order.length;
  const w = words[q];
  const rec = new Recorder(({ step }) => draw(P, order, A, q, step, causal));
  const zeroQ = A.Q[q].every((v) => v === 0);
  const ranked = A.weights[q].map((v, j) => [v, j]).sort((a, b) => b[0] - a[0]);
  const top = ranked.slice(0, 2).map(([v, j]) => ({ text: `${words[j]} ${two(v)}`, state: "compare" }));
  const panels = (step) => [{ label: `"${w}" attends most to`, items: step >= 3 ? top : [], empty: "not yet worked out" }, { label: "softmax temperature", value: T }];
  rec.snap(`${intro} Row i, column j of the matrix is how much word i attends to word j; every row adds up to 1. Follow "${w}" (click any word to follow it instead).`, { step: 0, line: 1, panels: panels(0) });
  rec.snap(zeroQ
    ? `"${w}"'s query is all zeros: in this hand-made example only ${P === PRESETS.it ? "the pronoun asks a question" : "place and water count"}, so it will match every word equally.`
    : `Its query is its vector times W_q. Here W_q keeps only the ${P === PRESETS.it ? "pronoun feature and turns it into a question about animate things" : "place and water features"}.`, { step: 1, line: 1, panels: panels(1) });
  const best = ranked[0][1];
  rec.snap(`Dot the query with every word's key and divide by √4 = 2. The highest score is "${words[best]}", ${two(A.scores[q][best])}.${causal && q < N - 1 ? ` The mask hides the ${N - 1 - q} word${N - 1 - q > 1 ? "s" : ""} after "${w}": their scores are minus infinity.` : ""}`, { step: 2, line: causal ? 3 : 2, panels: panels(2) });
  const tempNote = T < 0.7 ? " At this low temperature softmax is nearly a hard choice." : T > 1.5 ? " At this high temperature the weights flatten out." : "";
  rec.snap(`Softmax${T !== 1 ? ` (scores divided by temperature ${T})` : ""} turns the scores into weights that add up to 1: "${words[ranked[0][1]]}" ${two(ranked[0][0])}, "${words[ranked[1][1]]}" ${two(ranked[1][0])}. The arcs are drawn in proportion.${tempNote}`, { step: 3, line: 4, panels: panels(3) });
  const d = P.dims;
  const changes = A.out[q].map((v, k) => [v - A.X[q][k], k]).sort((a, b) => Math.abs(b[0]) - Math.abs(a[0]))[0];
  let after = `The output is the blend of every word's value with those weights. "${w}" is now [${A.out[q].map(two).join(", ")}]`;
  const noHelp = causal && w === "bank" && Math.abs(A.out[q][1] - A.out[q][2]) < 0.005;
  if (causal && q === 0) after += `, exactly its own value: with the mask on, the first word sees only itself.`;
  else if (noHelp) after += `: with the words after it hidden, "bank" sees only filler words and itself, so it stays as ambiguous as it started. A model reading left to right resolves "bank" later, when the words that come after it look back at it.`;
  else if (P === PRESETS.river && w === "bank") after += `: more water than money, because it took ${Math.round(A.weights[q][order.indexOf(4)] * 100)}% from "river".`;
  else if (P === PRESETS.money && w === "bank") after += `: nothing here is a place or water, so "bank" mostly keeps itself and the money words tip it towards money. The same "bank" in the river sentence came out mostly water.`;
  else if (P === PRESETS.it && w === "it" && A.out[q][0] > A.out[q][3]) after += `: "${w}" now carries the animal's features, so later layers can treat it as the animal.`;
  else if (P === PRESETS.it && w === "it") after += `: more filler than animal, because its attention is spread over the whole sentence.`;
  else after += Math.abs(changes[0]) < 0.005 ? `: the same as before, because every word it can see has the same vector.` : `; its ${d[changes[1]]} changed most.`;
  rec.snap(after, { step: 4, line: 5, panels: panels(4) });
  return { frames: rec.frames, A };
}

export default {
  title: "Self-attention, one word at a time",
  size: [720, 420],
  layout: "wide",
  clickable: true,
  legend: [["active", "the word being followed"], ["compare", "where its attention goes"], ["ghost", "hidden by the mask"]],
  code: ["q = x·W_q; k, v likewise", "score[j] = q · k[j] / √d", "hide j > i (if masked)", "w = softmax(score / T)", "out = Σ w[j] · v[j]"],
  fields: [
    { name: "sentence", label: "Sentence", type: "select", value: "river", options: [{ value: "river", label: "the bank of the river", sets: { word: 2 } }, { value: "money", label: "the bank raised interest rates", sets: { word: 2 } }, { value: "it", label: "the animal did not cross the street because it was tired", sets: { word: 9 } }] },
    { name: "word", label: "Word to follow (position)", type: "range", min: 1, max: 11, step: 1, value: 2 },
    { name: "mask", label: "Causal mask", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
    { name: "temp", label: "Softmax temperature", type: "range", min: 0.25, max: 3, step: 0.25, value: 1, live: true },
  ],
  actions: [{ id: "shuffle", label: "Shuffle word order" }],
  setup(params) {
    const { P, T, causal } = settings(params);
    const N = P.words.length;
    const q = Math.min(N, Math.max(1, Math.round(Number(params.word) || P.query))) - 1;
    const order = P.words.map((_, i) => i);
    const { frames: fr } = frames(P, order, q, T, causal, "Hand-made 4-number vectors for each word, as in the program.");
    return { state: { order, q, shuffles: 0 }, frames: fr };
  },
  act(id, state, params, opts) {
    const { P, T, causal } = settings(params);
    if (id === "click") {
      const m = /^(?:tok|row|col)-(\d+)$/.exec(opts.target || "") || /^m-(\d+)-\d+$/.exec(opts.target || "");
      if (!m) return null;
      state.q = state.order.indexOf(Number(m[1]));
      const out = frames(P, state.order, state.q, T, causal, `Following "${P.words[Number(m[1])]}".`).frames;
      out.set = { word: state.q + 1 };
      return out;
    }
    if (id === "shuffle") {
      const before = attend(P, state.order, causal, T);
      const word = state.order[state.q];
      const old = before.out[state.q];
      state.shuffles += 1;
      // a fixed sequence of shuffles, so the page behaves the same every time
      let s = state.shuffles * 7919;
      const order = state.order.slice();
      for (let i = order.length - 1; i > 0; i--) {
        s = (s * 1103515245 + 12345) % 2147483648;
        const j = s % (i + 1);
        [order[i], order[j]] = [order[j], order[i]];
      }
      state.order = order;
      state.q = order.indexOf(word);
      const res = frames(P, order, state.q, T, causal, "");
      const now = res.A.out[state.q];
      const same = now.every((v, k) => Math.abs(v - old[k]) < 1e-9);
      const msg = same
        ? `Shuffled. "${P.words[word]}" ends up with exactly the same output as before, [${now.map(two).join(", ")}]: attention compares every word with every other and never looks at positions. That is why transformers add position information to each word's vector first.`
        : `Shuffled. With the causal mask on, the output does change ([${old.map(two).join(", ")}] before, [${now.map(two).join(", ")}] now), but only because the mask depends on order: "${P.words[word]}" can now see a different set of earlier words.`;
      const out = res.frames.map((f, k) => (k === res.frames.length - 1 ? { ...f, caption: msg } : k === 0 ? { ...f, caption: f.caption.replace(/^ /, "New order: ") } : f));
      out.set = { word: state.q + 1 };
      return out;
    }
    return null;
  },
};

