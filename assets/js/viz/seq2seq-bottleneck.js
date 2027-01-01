// Recurrent networks, arranged three ways: stacked layers, two directions,
// and an encoder that squeezes a whole sequence into one vector for a
// decoder. The copy accuracies come from the page's program
// (assets/data/n8_copy.json, written by scripts/export_n8_copy.py).
import { Recorder, plot, rng } from "./engine.js";
import { num } from "./ml-common.js";

const DATA = await fetch(new URL("../../data/n8_copy.json", import.meta.url)).then((r) => r.json());
const SEQ = [3, 1, 4, 1, 5, 9];

// A small random recurrent network, so "which outputs move" is computed.
const NET = (() => {
  const r = rng(8);
  const mat = (a, b) => Array.from({ length: a }, () => Array.from({ length: b }, () => r.normal(0, 0.6)));
  return { Wx: mat(6, 10), Wh: mat(6, 6), Vx: mat(6, 10), Vh: mat(6, 6) };
})();
function runRNN(seq, Wx, Wh) {
  let h = new Array(6).fill(0);
  return seq.map((s) => {
    h = h.map((_, i) => Math.tanh(Wx[i][s] + Wh[i].reduce((acc, w, j) => acc + w * h[j], 0)));
    return h.slice();
  });
}
function bothWays(seq) {
  const fwd = runRNN(seq, NET.Wx, NET.Wh);
  const bwd = runRNN(seq.slice().reverse(), NET.Vx, NET.Vh).reverse();
  return { fwd, bwd };
}
const moved = (a, b) => a.map((v, t) => v.some((x, i) => Math.abs(x - b[t][i]) > 1e-12));

const box = (id, x, y, label, state, w = 50, h = 34) => ({ k: "node", shape: "rect", id, x, y, w, h, label, state });

function stackFrames() {
  const xs = SEQ.map((_, t) => 90 + t * 88);
  const rec = new Recorder(({ low, high }) => {
    const s = [];
    s.push({ k: "text", id: "l0", x: 16, y: 262, text: "input", anchor: "start", size: 12, state: "muted" });
    s.push({ k: "text", id: "l1", x: 16, y: 182, text: "layer 1", anchor: "start", size: 12, state: "muted" });
    s.push({ k: "text", id: "l2", x: 16, y: 92, text: "layer 2", anchor: "start", size: 12, state: "muted" });
    SEQ.forEach((v, t) => {
      s.push(box(`x${t}`, xs[t], 258, String(v), t === low ? "active" : undefined, 40, 30));
      s.push(box(`a${t}`, xs[t], 178, t <= low ? `h1,${t + 1}` : "", t === low ? "active" : t < low ? "done" : "muted"));
      s.push(box(`b${t}`, xs[t], 88, t <= high ? `h2,${t + 1}` : "", t === high ? "active" : t < high ? "done" : "muted"));
      s.push({ k: "edge", id: `ua${t}`, x1: xs[t], y1: 242, x2: xs[t], y2: 196, arrow: true, state: t === low ? "active" : "muted" });
      s.push({ k: "edge", id: `ub${t}`, x1: xs[t], y1: 160, x2: xs[t], y2: 106, arrow: true, state: t === high ? "active" : "muted" });
      if (t > 0) {
        s.push({ k: "edge", id: `ra${t}`, x1: xs[t - 1] + 26, y1: 178, x2: xs[t] - 26, y2: 178, arrow: true, state: t === low ? "active" : "muted" });
        s.push({ k: "edge", id: `rb${t}`, x1: xs[t - 1] + 26, y1: 88, x2: xs[t] - 26, y2: 88, arrow: true, state: t === high ? "active" : "muted" });
      }
    });
    return s;
  });
  rec.snap("Two recurrent layers, stacked. Layer 1 reads the input; layer 2 reads layer 1's memories, never the raw input.", { low: -1, high: -1, code: "stack", line: null, panels: [] });
  SEQ.forEach((v, t) => rec.snap(`Layer 1, step ${t + 1}: read ${v} and its own previous memory.`, { low: t, high: -1, code: "stack", line: 1, panels: [] }));
  SEQ.forEach((_, t) => rec.snap(`Layer 2, step ${t + 1}: read layer 1's memory at step ${t + 1} and its own previous memory. ${t === SEQ.length - 1 ? "Each layer can work at a higher level of description than the one below." : ""}`, { low: SEQ.length - 1, high: t, code: "stack", line: 2, panels: [] }));
  return rec.frames;
}

function bothFrames(params) {
  const pos = num(params.pos, 4, 1, 6) - 1;
  const dir = params.dir === "one" ? "one" : "both";
  const changed = SEQ.slice();
  changed[pos] = (changed[pos] + 1) % 10;
  const a = bothWays(SEQ);
  const b = bothWays(changed);
  const mf = moved(a.fwd, b.fwd);
  const mb = moved(a.bwd, b.bwd);
  const xs = SEQ.map((_, t) => 120 + t * 88);
  const s = [];
  s.push({ k: "text", id: "l0", x: 16, y: 262, text: "input", anchor: "start", size: 12, state: "muted" });
  s.push({ k: "text", id: "l1", x: 16, y: 182, text: "left to right", anchor: "start", size: 12, state: "muted" });
  if (dir === "both") s.push({ k: "text", id: "l2", x: 16, y: 102, text: "right to left", anchor: "start", size: 12, state: "muted" });
  changed.forEach((v, t) => {
    s.push(box(`x${t}`, xs[t], 258, String(v), t === pos ? "active" : undefined, 40, 30));
    s.push(box(`f${t}`, xs[t], 178, mf[t] ? "moved" : "same", mf[t] ? "compare" : "done"));
    s.push({ k: "edge", id: `uf${t}`, x1: xs[t], y1: 242, x2: xs[t], y2: 196, arrow: true, state: "muted" });
    if (t > 0) s.push({ k: "edge", id: `rf${t}`, x1: xs[t - 1] + 26, y1: 178, x2: xs[t] - 26, y2: 178, arrow: true, state: "muted" });
    if (dir === "both") {
      s.push(box(`g${t}`, xs[t], 98, mb[t] ? "moved" : "same", mb[t] ? "compare" : "done"));
      if (t > 0) s.push({ k: "edge", id: `rg${t}`, x1: xs[t] - 26, y1: 98, x2: xs[t - 1] + 26, y2: 98, arrow: true, state: "muted" });
    }
  });
  const movedAny = SEQ.map((_, t) => mf[t] || (dir === "both" && mb[t])).map((m, t) => (m ? t + 1 : null)).filter(Boolean);
  const cap = dir === "one"
    ? `Change the input at position ${pos + 1}. Reading left to right, only positions ${movedAny.join(", ")} change: a state cannot know about inputs it has not read yet. ${pos === 5 ? "Change the last input and only the last state moves." : ""}`
    : `Change the input at position ${pos + 1}. With a second network reading right to left and the two glued together at each position, every position moves: positions ${movedAny.join(", ")}. Each position now sees the whole sentence.`;
  const rec = new Recorder(() => s);
  rec.snap(cap, { code: "both", line: dir === "both" ? 3 : 1, panels: [{ label: "positions that moved", value: movedAny.join(", ") }] });
  return rec.frames;
}

function encdecFrames(params) {
  const n = num(params.len, 5, 2, 12);
  const mem = params.mem === "32" ? "32" : "8";
  const share = DATA.share_copied[mem][String(n)];
  const src = Array.from({ length: n }, (_, i) => [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8][i] % 8);
  const W = Math.min(40, 260 / n);
  const ex = (t) => 20 + t * W + W / 2;
  const dx = (t) => 360 + t * W + W / 2;
  const P = plot({ id: "acc", x: 60, y: 178, w: 260, h: 74, xDomain: [2, 12], yDomain: [0, 1], xLabel: "source length", yLabel: "share copied perfectly", xTicks: [2, 4, 6, 8, 10, 12], yTicks: [0, 0.5, 1], format: (v) => (v <= 1 && v > 0 && v < 1 ? "50%" : v === 1 ? "100%" : String(v)) });
  const curve = (m) => Object.entries(DATA.share_copied[m]).map(([k, v]) => [P.sx(Number(k)), P.sy(v)]);
  const rec = new Recorder(({ enc, dec }) => {
    const s = [];
    src.forEach((v, t) => {
      s.push(box(`e${t}`, ex(t), 120, String(v), t === enc ? "active" : t < enc ? "done" : undefined, W - 6, 30));
      if (t <= enc) s.push({ k: "edge", id: `ee${t}`, x1: ex(t), y1: 104, x2: 330, y2: 60, state: t === enc ? "active" : "muted" });
    });
    s.push({ k: "node", shape: "rect", id: "vec", x: 335, y: 60, w: mem === "32" ? 26 : 12, h: 70, label: "", state: enc >= n - 1 ? "path" : "muted" });
    s.push({ k: "text", id: "vec-l", x: 335, y: 16, text: `one vector, ${mem} numbers`, size: 12, state: "path" });
    src.forEach((_, t) => {
      const on = t <= dec;
      s.push(box(`d${t}`, dx(t), 120, on ? "?" : "", t === dec ? "active" : on ? "done" : "muted", W - 6, 30));
      if (t === 0 && dec >= 0) s.push({ k: "edge", id: "dd0", x1: 345, y1: 70, x2: dx(0), y2: 104, arrow: true, state: "path" });
      if (t > 0 && on) s.push({ k: "edge", id: `dd${t}`, x1: dx(t - 1) + W / 2 - 3, y1: 120, x2: dx(t) - W / 2 + 3, y2: 120, state: "muted" });
    });
    s.push({ k: "text", id: "enc-l", x: 20, y: 152, text: "encoder reads the source", anchor: "start", size: 11, state: "muted" });
    s.push({ k: "text", id: "dec-l", x: 360, y: 152, text: "decoder writes it back out", anchor: "start", size: 11, state: "muted" });
    s.push(...P.prims);
    s.push({ k: "path", id: "c8", points: curve("8"), state: mem === "8" ? "compare" : "muted" });
    s.push({ k: "path", id: "c32", points: curve("32"), state: mem === "32" ? "compare" : "muted" });
    s.push({ k: "dot", id: "now", x: P.sx(n), y: P.sy(share), r: 6, state: "active" });
    s.push({ k: "text", id: "c-l", x: 340, y: 210, text: `${Math.round(share * 100)}% of length-${n} sequences copied perfectly`, anchor: "start", size: 12, state: "compare" });
    s.push({ k: "text", id: "c-l2", x: 340, y: 228, text: "(the other memory size is the grey curve)", anchor: "start", size: 11, state: "muted" });
    return s;
  });
  const panels = [{ label: "source length", value: n }, { label: "memory size", value: mem }, { label: "copied perfectly", value: `${Math.round(share * 100)}%` }];
  rec.snap(`The task: copy a sequence of ${n} symbols. The decoder never sees the source; everything must pass through one vector of ${mem} numbers.`, { enc: -1, dec: -1, code: "encdec", line: null, panels });
  src.forEach((v, t) => rec.snap(`Encoder, step ${t + 1}: read ${v} and fold it into the memory.`, { enc: t, dec: -1, code: "encdec", line: 1, panels }));
  rec.snap(`${n === 12 ? "Twelve items, one vector. " : ""}The final memory is all the decoder gets. ${n >= 8 ? "The decoder has no other view of the source." : ""}`, { enc: n - 1, dec: -1, code: "encdec", line: 2, panels });
  src.forEach((_, t) => rec.snap(`Decoder, step ${t + 1}: produce symbol ${t + 1} from the vector and what it has written so far.`, { enc: n - 1, dec: t, code: "encdec", line: 3, panels }));
  rec.snap(`Trained models copy ${Math.round(share * 100)}% of length-${n} sequences perfectly with ${mem} numbers of memory. ${share < 0.5 ? "Packing this many symbols into one vector, and unpacking them again, mostly goes wrong." : "Make the source longer and watch the curve fall."}`, { enc: n - 1, dec: n - 1, code: "encdec", line: 3, panels });
  return rec.frames;
}

export default {
  title: "Stacked, two-way and encoder-decoder",
  size: [640, 300],
  layout: "wide",
  legend: [["active", "this step"], ["done", "done or unchanged"], ["compare", "changed"], ["path", "the bottleneck"]],
  code: {
    stack: ["layer 1: h1 = cell(input, h1)", "layer 2: h2 = cell(h1, h2)"],
    both: ["forward = run(cell_a, inputs)", "backward = run(cell_b, reversed inputs), reversed", "state at t = [forward[t], backward[t]]"],
    encdec: ["h = run(encoder, source)[-1]", "the decoder starts from h alone", "each step: emit a symbol, feed it back in"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "stack", options: [{ value: "stack", label: "Stack" }, { value: "both", label: "Both directions" }, { value: "encdec", label: "Encoder-decoder" }] },
    { name: "pos", label: "change input at position", type: "range", min: 1, max: 6, step: 1, value: 4, live: true, when: { mode: "both" } },
    { name: "dir", label: "Reading", type: "select", value: "one", when: { mode: "both" }, options: [{ value: "one", label: "One direction" }, { value: "both", label: "Both directions" }] },
    { name: "len", label: "source length", type: "range", min: 2, max: 12, step: 1, value: 5, live: true, when: { mode: "encdec" } },
    { name: "mem", label: "Memory size", type: "select", value: "8", when: { mode: "encdec" }, options: [{ value: "8", label: "8 numbers" }, { value: "32", label: "32 numbers" }] },
  ],
  setup(params) {
    const mode = params.mode || "stack";
    return { state: null, frames: mode === "both" ? bothFrames(params) : mode === "encdec" ? encdecFrames(params) : stackFrames() };
  },
};
