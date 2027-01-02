// Quantization on a real random layer: weights snap to 2^bits levels and the
// layer's output error is measured, as in the page's program. Three ways to
// pick the levels: one range for the whole matrix, one per row (the program),
// or per-row ranges clipped to minimise the error on sample inputs.
// Second mode: speculative decoding, a draft model proposing and a large
// model verifying.
import { Recorder, rng } from "./engine.js";

const N = 64;
const SAMPLES = 160;
const r0 = rng(1);
const W = Array.from({ length: N }, () => Array.from({ length: N }, () => r0.normal(0, 0.05)));
// a few large weights, as real layers have
for (let k = 0; k < 24; k++) W[r0.int(0, N - 1)][r0.int(0, N - 1)] = r0.normal(0, 0.05) * 4;
const X = Array.from({ length: SAMPLES }, () => Array.from({ length: N }, () => r0.normal(0, 1)));
const matmul = (Wm) => X.map((x) => Wm.map((row) => row.reduce((s, w, j) => s + w * x[j], 0)));
const EXACT = matmul(W);
const norm = (M) => Math.sqrt(M.reduce((s, row) => s + row.reduce((t, v) => t + v * v, 0), 0));
const EXACT_NORM = norm(EXACT);

function quantRow(row, bits, lo, hi) {
  const levels = 2 ** bits - 1;
  const scale = (hi - lo) / levels || 1e-9;
  return row.map((w) => Math.round((Math.max(lo, Math.min(hi, w)) - lo) / scale) * scale + lo);
}
function rowError(i, q) {
  // this row's contribution to the output error, on the sample inputs
  let s = 0;
  for (const x of X) {
    let d = 0;
    for (let j = 0; j < N; j++) d += (q[j] - W[i][j]) * x[j];
    s += d * d;
  }
  return s;
}

const cache = new Map();
function quantize(bits, method) {
  const key = `${bits}-${method}`;
  if (cache.has(key)) return cache.get(key);
  let ranges;
  if (method === "naive") {
    const all = W.flat();
    const lo = Math.min(...all);
    const hi = Math.max(...all);
    ranges = W.map(() => [lo, hi]);
  } else {
    ranges = W.map((row, i) => {
      const lo = Math.min(...row);
      const hi = Math.max(...row);
      if (method === "rows") return [lo, hi];
      // calibrated: try shrinking the range (clipping the extremes) and keep
      // whichever gives this row the smallest output error on the samples
      let best = [lo, hi];
      let bestErr = Infinity;
      for (let a = 1; a >= 0.3; a -= 0.05) {
        const q = quantRow(row, bits, lo * a, hi * a);
        const e = rowError(i, q);
        if (e < bestErr) {
          bestErr = e;
          best = [lo * a, hi * a];
        }
      }
      return best;
    });
  }
  const Q = W.map((row, i) => quantRow(row, bits, ...ranges[i]));
  const approx = matmul(Q);
  const err = norm(approx.map((row, a) => row.map((v, b) => v - EXACT[a][b]))) / EXACT_NORM;
  const res = { Q, ranges, err };
  cache.set(key, res);
  return res;
}

const AX = { x: 40, w: 640 };
const LO = -0.3;
const HI = 0.3;
const sx = (v) => AX.x + ((Math.max(LO, Math.min(HI, v)) - LO) / (HI - LO)) * AX.w;
const ROW = 3; // the row whose weights are drawn as dots
const pick = (() => {
  const r = rng(8);
  return Array.from({ length: 40 }, () => r.int(0, N - 1));
})();

function quantFrames(params) {
  const bits = Math.max(1, Math.min(8, Math.round(Number(params.bits) || 4)));
  const method = params.method || "rows";
  const size = Number(params.size) || 70;
  const R = quantize(bits, method);
  const [lo, hi] = R.ranges[ROW];
  const levels = 2 ** bits;
  // histogram of every weight in the layer
  const bins = 60;
  const counts = new Array(bins).fill(0);
  for (const v of W.flat()) counts[Math.max(0, Math.min(bins - 1, Math.floor(((v - LO) / (HI - LO)) * bins)))] += 1;
  const peak = Math.max(...counts);
  const draw = ({ snapped }) => {
    const out = [];
    out.push({ k: "text", id: "h-t", x: AX.x, y: 22, text: `all ${N * N} weights of one layer`, anchor: "start", size: 12, variant: "muted" });
    counts.forEach((c, b) => out.push({ k: "box", id: `hb${b}`, x: AX.x + (b * AX.w) / bins + 0.5, y: 150 - (110 * c) / peak, w: AX.w / bins - 1, h: Math.max(0.5, (110 * c) / peak), state: "muted" }));
    // allowed levels for the drawn row
    for (let k = 0; k < levels; k++) {
      const v = lo + ((hi - lo) * k) / (levels - 1);
      out.push({ k: "path", id: `lv${k}`, points: [[sx(v), 190], [sx(v), 290]], state: "active", width: levels > 64 ? 0.6 : 1.4 });
    }
    out.push({ k: "path", id: "axis", points: [[AX.x, 250], [AX.x + AX.w, 250]], state: "muted" });
    [-0.3, -0.15, 0, 0.15, 0.3].forEach((v, i) => out.push({ k: "text", id: `ax${i}`, x: sx(v), y: 308, text: v.toFixed(2), size: 11, variant: "muted" }));
    out.push({ k: "text", id: "row-t", x: AX.x, y: 176, text: `${levels} allowed values (amber) for row ${ROW + 1}; dots: 40 of its weights`, anchor: "start", size: 11 });
    pick.forEach((j, n) => {
      const v = snapped ? R.Q[ROW][j] : W[ROW][j];
      out.push({ k: "dot", id: `w${n}`, x: sx(v), y: 216 + (n % 5) * 8, r: 4, state: snapped ? "path" : "done" });
    });
    return out;
  };
  const rec = new Recorder(draw);
  const panels = [
    { label: `memory for a ${size}B model`, value: `${((size * bits) / 8).toLocaleString("en-US", { maximumFractionDigits: 1 })} GB (${size * 2} GB at 16-bit)` },
    { label: "layer output error", value: `${(R.err * 100).toFixed(2)}%` },
    { label: "allowed values per row", value: String(levels) },
  ];
  const how = method === "naive" ? "one range for the whole matrix" : method === "rows" ? "a range per row, from its smallest to its largest weight (the program's method)" : "a range per row, shrunk where clipping a few extreme weights lowers the error on sample inputs";
  rec.snap(`Weights as trained: real numbers, mostly near zero, a few large. At ${bits} bit${bits > 1 ? "s" : ""} each weight must become one of ${levels} values, spread over ${how}.`, { snapped: false, line: 1, code: "quant", panels });
  let cap = `Snap each weight to its nearest allowed value. The layer's output now differs by ${(R.err * 100).toFixed(2)}%.`;
  if (method === "naive" && bits <= 4) cap += " One range for everything wastes levels: the few large weights stretch it, and most rows use only a handful of values.";
  else if (method === "calibrated") cap += " Clipping a few outliers buys finer steps for all the other weights.";
  else if (bits <= 2) cap += " Too few values: the layer is badly damaged.";
  rec.snap(cap, { snapped: true, line: 2, code: "quant", panels });
  return rec.frames;
}

// ---- draft and verify ----------------------------------------------------------
const SENTENCE = "When the text is easy , the small draft model guesses the same words the large model would choose , so several tokens are accepted in one pass and the answer arrives sooner .".split(" ");
const DECOYS = ["a", "it", "is", "to", "and", "model", "text", "word"];
const K = 8;

function draftFrames(params) {
  const acc = Number(params.acc) / 100;
  const r = rng(5);
  const status = new Array(SENTENCE.length).fill(null); // final state per position
  const rec = new Recorder(({ done, prop }) => {
    const out = [];
    const pos = (i) => [62 + (i % 8) * 86, 50 + Math.floor(i / 8) * 42];
    for (let i = 0; i < SENTENCE.length; i++) {
      const [x, y] = pos(i);
      if (i < done) out.push({ k: "node", id: `tk${i}`, shape: "rect", x, y, w: 78, h: 26, label: SENTENCE[i], state: status[i] === "fixed" ? "new" : "done" });
    }
    (prop || []).forEach((p, n) => {
      const [x, y] = pos(done + n);
      if (done + n < SENTENCE.length) out.push({ k: "node", id: `tk${done + n}`, shape: "rect", x, y, w: 78, h: 26, label: p.word, state: p.state });
    });
    return out;
  });
  let done = 0;
  let passes = 0;
  const panels = () => [
    { label: "large-model passes", value: String(passes) },
    { label: "tokens written", value: String(done) },
    { label: "tokens per pass", value: passes ? (done / passes).toFixed(1) : "…" },
  ];
  rec.snap(`Speculative decoding. Each round, a small draft model proposes the next ${K} tokens; the large model checks them all in one pass. Draft accuracy: ${Math.round(acc * 100)}% per token.`, { done, prop: [], line: 1, code: "draft", panels: panels() });
  while (done < SENTENCE.length) {
    const n = Math.min(K, SENTENCE.length - done);
    const guess = [];
    for (let k = 0; k < n; k++) {
      const ok = r.uniform() < acc;
      const right = SENTENCE[done + k];
      let word = right;
      if (!ok) do word = DECOYS[r.int(0, DECOYS.length - 1)]; while (word === right);
      guess.push({ word, ok });
    }
    passes += 1;
    rec.snap(`Round ${passes}: the draft proposes ${n} tokens (amber). It is cheap, so this is fast.`, { done, prop: guess.map((g) => ({ word: g.word, state: "active" })), line: 1, code: "draft", panels: panels() });
    const bad = guess.findIndex((g) => !g.ok);
    const keep = bad === -1 ? n : bad;
    const shown = guess.map((g, k) => (k < keep ? { word: g.word, state: "done" } : k === keep ? { word: g.word, state: "compare" } : { word: g.word, state: "ghost" }));
    rec.snap(bad === -1
      ? `The large model agrees with all ${n}, in one pass.`
      : `${keep ? `The large model agrees with the first ${keep}; "${guess[bad].word}"` : `The large model rejects the very first one: "${guess[bad].word}"`} is not what it would write (rose), so that token and everything after it are thrown away.`, { done, prop: shown, line: 2, code: "draft", panels: panels() });
    for (let k = 0; k < keep; k++) status[done + k] = "ok";
    done += keep;
    const extra = done < SENTENCE.length;
    if (extra) {
      status[done] = "fixed";
      done += 1; // the same pass gives the large model's own next token for free, after a full run too
    }
    rec.snap(bad === -1
      ? `All accepted${extra ? ", and the large model's own next token (violet) comes free with the same pass" : ""}. ${done} tokens written in ${passes} pass${passes > 1 ? "es" : ""}.`
      : `The large model's own choice at that position (violet) comes free with the same pass. ${keep + 1} token${keep ? "s" : ""} from this pass.`, { done, prop: [], line: 3, code: "draft", panels: panels() });
  }
  rec.snap(`Done: ${SENTENCE.length} tokens in ${passes} large-model passes, ${(SENTENCE.length / passes).toFixed(1)} per pass instead of 1. The text is exactly what the large model alone would have written; only the speed changed.`, { done, prop: [], line: 3, code: "draft", panels: panels() });
  return rec.frames;
}

export default {
  title: "Quantization, and drafting tokens ahead",
  size: [720, 400],
  layout: "wide",
  legend: [["done", "weight / accepted"], ["active", "allowed value / proposed"], ["path", "snapped weight"], ["compare", "rejected"]],
  code: {
    quant: ["levels = 2^bits values per row", "w = nearest level", "error = |x·W' − x·W| / |x·W|"],
    draft: ["draft proposes k tokens", "large model checks all at once", "keep agreed part, + 1 of its own"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "quant", options: [{ value: "quant", label: "Quantization" }, { value: "draft", label: "Draft and verify" }] },
    { name: "bits", label: "Bits per weight", type: "range", min: 1, max: 8, step: 1, value: 4, live: true, when: { mode: "quant" } },
    { name: "method", label: "Ranges", type: "select", value: "rows", when: { mode: "quant" }, options: [{ value: "naive", label: "One for the whole matrix" }, { value: "rows", label: "One per row" }, { value: "calibrated", label: "Per row, calibrated" }] },
    { name: "size", label: "Model size", type: "select", value: "70", when: { mode: "quant" }, options: [{ value: "7", label: "7B" }, { value: "70", label: "70B" }, { value: "700", label: "700B" }] },
    { name: "acc", label: "Draft accuracy (%)", type: "range", min: 30, max: 95, step: 5, value: 75, live: true, when: { mode: "draft" } },
  ],
  actions: [{ id: "run", label: "Run" }],
  setup(params) {
    return { state: null, frames: params.mode === "draft" ? draftFrames(params) : quantFrames(params) };
  },
};
