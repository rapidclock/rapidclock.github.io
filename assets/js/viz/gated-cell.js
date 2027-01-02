// Gated memory. One LSTM step worked through with small numbers, then a
// conveyor belt that holds a value while noise arrives: with gates, what is
// left of the first value (and the gradient that reaches it) is a product
// of forget values, not of squashed weights.
import { Recorder, rng } from "./engine.js";
import { fmt, num } from "./ml-common.js";

const STEP = { c: 0.8, g: 0.5, f: 0.9, i: 0.3, o: 0.6 };

function stepFrames() {
  const { c, g, f, i, o } = STEP;
  const kept = f * c;
  const added = i * g;
  const cNew = kept + added;
  const h = o * Math.tanh(cNew);
  const node = (id, x, y, label, sub, state, w = 92) => ({ k: "node", shape: "rect", id, x, y, w, h: 38, label, sub, state });
  const draw = ({ k }) => {
    const s = [];
    s.push({ k: "edge", id: "belt", x1: 30, y1: 70, x2: 610, y2: 70, state: k >= 1 ? "path" : "muted" });
    s.push({ k: "text", id: "belt-l", x: 30, y: 34, text: "the cell state c: a conveyor belt running through every step", anchor: "start", size: 12, state: "muted" });
    s.push(node("cold", 70, 70, `c = ${c}`, "old memory", k === 1 ? "active" : undefined));
    s.push(node("fx", 200, 70, "× forget", `f = ${f}`, k === 1 ? "active" : k > 1 ? "done" : undefined));
    s.push(node("plus", 350, 70, "+", "", k === 3 ? "active" : k > 3 ? "done" : undefined, 50));
    s.push(node("cnew", 520, 70, k >= 3 ? `c = ${fmt(cNew, 2)}` : "c = ?", "new memory", k === 3 ? "active" : k > 3 ? "done" : undefined));
    s.push(node("g", 200, 170, `g = ${g}`, "new content", k === 2 ? "active" : undefined));
    s.push(node("ix", 350, 170, "× input", `i = ${i}`, k === 2 ? "active" : k > 2 ? "done" : undefined));
    s.push({ k: "edge", id: "e-g", x1: 246, y1: 170, x2: 304, y2: 170, arrow: true, state: k === 2 ? "active" : "muted" });
    s.push({ k: "edge", id: "e-up", x1: 350, y1: 151, x2: 350, y2: 89, arrow: true, state: k === 2 || k === 3 ? "active" : "muted", label: k >= 2 ? fmt(added, 2) : "" });
    s.push(node("tanh", 520, 170, k >= 4 ? `tanh = ${fmt(Math.tanh(cNew), 2)}` : "tanh", "", k === 4 ? "active" : k > 4 ? "done" : undefined, 112));
    s.push(node("ox", 520, 250, "× output", `o = ${o}`, k === 5 ? "active" : k > 5 ? "done" : undefined));
    s.push({ k: "edge", id: "e-down", x1: 520, y1: 89, x2: 520, y2: 151, arrow: true, state: k === 4 ? "active" : "muted" });
    s.push({ k: "edge", id: "e-down2", x1: 520, y1: 189, x2: 520, y2: 231, arrow: true, state: k === 5 ? "active" : "muted" });
    s.push({ k: "edge", id: "e-h", x1: 566, y1: 250, x2: 625, y2: 250, arrow: true, state: k >= 5 ? "done" : "muted" });
    if (k >= 5) s.push({ k: "text", id: "h-l", x: 600, y: 234, text: `h = ${fmt(h, 2)}`, size: 12, variant: "mono", state: "done" });
    s.push({ k: "text", id: "note", x: 30, y: 240, text: "Each dial (f, i, o) is a sigmoid of the input and the last h:", anchor: "start", size: 12, state: "muted" });
    s.push({ k: "text", id: "note2", x: 30, y: 258, text: "a number between 0 and 1 that the network learns to set.", anchor: "start", size: 12, state: "muted" });
    return s;
  };
  const rec = new Recorder(draw);
  const P = (extra) => [{ label: "cell before", value: c }, ...extra];
  rec.snap("One LSTM step. The old memory c = 0.8 arrives on the belt; three dials, each between 0 and 1, decide what happens to it.", { k: 0, code: "lstm", line: null, panels: P([]) });
  rec.snap(`Forget: multiply the old memory by f = ${f}. ${fmt(c, 1)} × ${f} = ${fmt(kept, 2)}. Ninety per cent is kept.`, { k: 1, code: "lstm", line: 2, panels: P([{ label: "kept", value: fmt(kept, 2) }]) });
  rec.snap(`Input: the candidate new content is g = ${g}; the input dial lets i = ${i} of it in. ${g} × ${i} = ${fmt(added, 2)}.`, { k: 2, code: "lstm", line: 3, panels: P([{ label: "kept", value: fmt(kept, 2) }, { label: "added", value: fmt(added, 2) }]) });
  rec.snap(`Add: ${fmt(kept, 2)} + ${fmt(added, 2)} = ${fmt(cNew, 2)}. The memory is updated by addition, not by passing it through a squashing function. That is the whole trick.`, { k: 3, code: "lstm", line: 4, panels: P([{ label: "cell after", value: fmt(cNew, 2) }]) });
  rec.snap(`To read the memory, squash it: tanh(${fmt(cNew, 2)}) = ${fmt(Math.tanh(cNew), 2)}.`, { k: 4, code: "lstm", line: 5, panels: P([{ label: "cell after", value: fmt(cNew, 2) }]) });
  rec.snap(`Output: the output dial o = ${o} decides how much to reveal. h = ${o} × ${fmt(Math.tanh(cNew), 2)} = ${fmt(h, 2)}. h goes to the next layer and to the next step's dials; c stays on the belt.`, { k: 5, code: "lstm", line: 5, panels: P([{ label: "cell after", value: fmt(cNew, 2) }, { label: "h", value: fmt(h, 2) }]) });
  return rec.frames;
}

function holdFrames(params) {
  const cell = ["plain", "gru", "lstm"].includes(params.cell) ? params.cell : "lstm";
  const L = num(params.length, 20, 5, 50);
  const f = num(params.forget, 0.9, 0.5, 1);
  const inp = cell === "gru" ? 1 - f : num(params.input, 0.1, 0, 0.5);
  const w = num(params.w, 0.9, 0.5, 1.5);
  const r = rng(6);
  const noise = Array.from({ length: L }, () => r.uniform(-1, 1));
  const val = [1];
  const share = [1];
  for (let t = 1; t < L; t++) {
    if (cell === "plain") {
      val.push(w * val[t - 1]);
      share.push(w ** t);
    } else {
      val.push(f * val[t - 1] + inp * noise[t]);
      share.push(f ** t);
    }
  }
  const X0 = 30;
  const bw = (600 - 4) / L;
  const top = cell === "plain" ? Math.max(1, ...share) : 1;
  const draw = () => {
    const s = [];
    s.push({ k: "text", id: "t1", x: X0, y: 22, text: cell === "plain" ? "the value after each step (multiplied by w every time)" : "the cell at each step (step 1 holds the value 1; noise arrives afterwards)", anchor: "start", size: 12, state: "muted" });
    val.forEach((v, t) => s.push({ k: "cell", id: `c${t}`, x: X0 + t * bw, y: 32, w: bw - 2, h: 34, value: Math.max(-1, Math.min(1, v / Math.max(1, top))) * 0.85, scale: "div", label: L <= 12 ? fmt(v, 2) : "" }));
    s.push({ k: "text", id: "t2", x: X0, y: 96, text: cell === "plain" ? "how much of step 1 is left, which is also the gradient reaching step 1" : "how much of the first value is left (= the gradient reaching step 1)", anchor: "start", size: 12, state: "muted" });
    const H = 150;
    const base = 260;
    share.forEach((v, t) => {
      const hgt = Math.max(1, Math.min(1, v / top) * H);
      s.push({ k: "path", id: `b${t}`, points: [[X0 + t * bw, base - hgt], [X0 + (t + 1) * bw - 2, base - hgt], [X0 + (t + 1) * bw - 2, base], [X0 + t * bw, base]], closed: true, fill: true, state: v > top * 0.999 && v > 1.001 ? "warn" : v < 0.01 ? "compare" : "done" });
    });
    s.push({ k: "edge", id: "base", x1: X0, y1: base, x2: X0 + L * bw, y2: base, state: "muted" });
    s.push({ k: "text", id: "ax", x: X0, y: base + 16, text: "step 1", anchor: "start", size: 11, state: "muted" });
    s.push({ k: "text", id: "ax2", x: X0 + L * bw, y: base + 16, text: `step ${L}`, anchor: "end", size: 11, state: "muted" });
    if (top > 1) s.push({ k: "text", id: "topl", x: X0 + L * bw, y: base - H - 6, text: `bars scaled to ${fmt(top, 0)}`, anchor: "end", size: 11, state: "warn" });
    return s;
  };
  const last = share[L - 1];
  let cap;
  if (cell === "plain") {
    if (Math.abs(w - 1) < 1e-9) cap = `w = 1 exactly: the value survives all ${L} steps unchanged. Any other w and it shrinks or grows exponentially. A plain RNN has to balance on this knife edge.`;
    else if (last > 0.1 && last < 10) cap = `Multiply by ${fmt(w, 2)} at every step: after ${L} steps ${fmt(last, 2)} times the first value is there. Still usable, but every further step moves it the same way.`;
    else if (w < 1) cap = `Multiply by ${fmt(w, 2)} at every step: after ${L} steps ${last < 1e-3 ? last.toExponential(1) : fmt(last, 3)} of the first value is left. It vanishes, and so does the gradient that would teach the network to use it.`;
    else cap = `Multiply by ${fmt(w, 2)} at every step: after ${L} steps the value is ${last > 1e3 ? last.toExponential(1) : fmt(last, 1)} times as big. It explodes, and so does the gradient.`;
  } else {
    const kind = cell === "gru" ? "GRU (keep and write are one dial: write = 1 − keep)" : "LSTM";
    cap = `${kind}: each step keeps ${fmt(f, 2)} of the cell and writes ${fmt(inp, 2)} of the noise in. After ${L} steps, ${last < 1e-3 ? last.toExponential(1) : fmt(last, 3)} of the first value is left, and the gradient reaching step 1 is the same product of keep values.`;
    if (f >= 0.999) cap += " With keep at 1 nothing is ever lost: the gate can choose perfect memory.";
  }
  const rec = new Recorder(draw);
  rec.snap(cap, { code: cell === "plain" ? "plain" : cell, line: 2, panels: [{ label: `value left at step ${L}`, value: last >= 0.001 && last < 1000 ? fmt(last, 3) : last.toExponential(1) }, { label: "gradient reaching step 1", value: last >= 0.001 && last < 1000 ? fmt(last, 3) : last.toExponential(1) }] });
  return rec.frames;
}

export default {
  title: "Gated memory",
  size: [640, 290],
  layout: "wide",
  legend: [["active", "this step"], ["done", "kept"], ["compare", "nearly gone"], ["warn", "blowing up"]],
  code: {
    lstm: ["f, i, o = dials from input and last h", "c = f × c", "    + i × g", "(addition, no squashing)", "h = o × tanh(c)"],
    gru: ["keep = dial from input and last h", "h = keep × h + (1 − keep) × candidate"],
    plain: ["h = w × h   (the loop alone, squashing left out)", "after t steps: wᵗ of the first value is left"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "step", options: [{ value: "step", label: "One LSTM step" }, { value: "hold", label: "Hold a value" }] },
    { name: "cell", label: "Cell", type: "select", value: "lstm", when: { mode: "hold" }, options: [{ value: "plain", label: "Plain" }, { value: "gru", label: "GRU" }, { value: "lstm", label: "LSTM" }] },
    { name: "forget", label: "keep (forget gate)", type: "range", min: 0.5, max: 1, step: 0.01, value: 0.9, live: true, when: { mode: "hold", cell: ["gru", "lstm"] } },
    { name: "input", label: "write (input gate) on noise", type: "range", min: 0, max: 0.5, step: 0.01, value: 0.1, live: true, when: { mode: "hold", cell: "lstm" } },
    { name: "w", label: "w", type: "range", min: 0.5, max: 1.5, step: 0.01, value: 0.9, live: true, when: { mode: "hold", cell: "plain" } },
    { name: "length", label: "steps", type: "range", min: 5, max: 50, step: 1, value: 20, live: true, when: { mode: "hold" } },
  ],
  setup(params) {
    return { state: null, frames: params.mode === "hold" ? holdFrames(params) : stepFrames() };
  },
};
