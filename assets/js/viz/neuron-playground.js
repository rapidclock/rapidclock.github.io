// From one neuron to a hidden layer. One neuron draws one line across the
// unit square: fine for AND, OR and NAND, hopeless for XOR. Two hidden
// neurons draw two lines, and in their coordinates XOR becomes separable.
import { Recorder, plot } from "./engine.js";
import { fmt, num } from "./ml-common.js";

const INPUTS = [[0, 0], [0, 1], [1, 0], [1, 1]];
const TARGETS = { and: [0, 0, 0, 1], or: [0, 1, 1, 1], nand: [1, 1, 1, 0], xor: [0, 1, 1, 0] };
const NAMES = { and: "AND", or: "OR", nand: "NAND", xor: "XOR" };
const step = (z) => (z > 0 ? 1 : 0);

const PLANE = { x: 34, y: 20, size: 230 };
const DOM = [-0.5, 1.5];
const sx = (v) => PLANE.x + ((v - DOM[0]) / (DOM[1] - DOM[0])) * PLANE.size;
const sy = (v) => PLANE.y + PLANE.size - ((v - DOM[0]) / (DOM[1] - DOM[0])) * PLANE.size;

// The line w1·x + w2·y + b = 0, clipped to a square domain, as two points.
function lineEnds(w1, w2, b, dom) {
  const cand = [];
  if (Math.abs(w2) > 1e-9) for (const x of dom) cand.push([x, -(w1 * x + b) / w2]);
  if (Math.abs(w1) > 1e-9) for (const y of dom) cand.push([-(w2 * y + b) / w1, y]);
  const ok = cand.filter(([x, y]) => x >= dom[0] - 1e-9 && x <= dom[1] + 1e-9 && y >= dom[0] - 1e-9 && y <= dom[1] + 1e-9);
  ok.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
  return ok.length >= 2 ? [ok[0], ok[ok.length - 1]] : null;
}

function plane(out, targets, lines, shadeFn) {
  const n = 20;
  const cell = PLANE.size / n;
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n; j++) {
      const x = DOM[0] + (i + 0.5) * ((DOM[1] - DOM[0]) / n);
      const y = DOM[0] + (j + 0.5) * ((DOM[1] - DOM[0]) / n);
      out.push({ k: "cell", id: `g${i}-${j}`, x: PLANE.x + i * cell, y: PLANE.y + PLANE.size - (j + 1) * cell, w: cell, h: cell, value: shadeFn(x, y) ? 0.22 : -0.22, scale: "div" });
    }
  }
  out.push({ k: "text", id: "pl-x", x: PLANE.x + PLANE.size / 2, y: PLANE.y + PLANE.size + 18, text: "input x1", size: 12, variant: "muted" });
  out.push({ k: "text", id: "pl-y", x: PLANE.x, y: PLANE.y - 6, text: "input x2", size: 12, variant: "muted", anchor: "start" });
  lines.forEach(([w1, w2, b, state], i) => {
    const e = lineEnds(w1, w2, b, DOM);
    if (e) out.push({ k: "path", id: `ln${i}`, points: e.map(([x, y]) => [sx(x), sy(y)]), state, width: 3 });
  });
  INPUTS.forEach(([x, y], i) => {
    out.push({ k: "dot", id: `pt${i}`, x: sx(x), y: sy(y), r: 8, shape: targets[i] ? "circle" : "cross", state: targets[i] ? "done" : "compare" });
    out.push({ k: "text", id: `pl${i}`, x: sx(x) + (x ? 14 : -14), y: sy(y) + (y ? -12 : 18), text: `(${x},${y})`, size: 11, variant: "mono", state: "muted" });
  });
}

function oneNeuronScene(targets, w1, w2, b, highlight) {
  const out = [];
  plane(out, targets, [[w1, w2, b, "path"]], (x, y) => step(w1 * x + w2 * y + b));
  // The neuron as a diagram.
  out.push({ k: "node", id: "x1", x: 320, y: 90, r: 18, label: "x1" });
  out.push({ k: "node", id: "x2", x: 320, y: 190, r: 18, label: "x2" });
  out.push({ k: "node", id: "n", x: 430, y: 140, r: 24, label: "step", state: "path" });
  out.push({ k: "edge", id: "e1", x1: 338, y1: 96, x2: 407, y2: 133, label: `w1 = ${fmt(w1, 1)}`, arrow: true });
  out.push({ k: "edge", id: "e2", x1: 338, y1: 184, x2: 407, y2: 147, label: `w2 = ${fmt(w2, 1)}`, arrow: true });
  out.push({ k: "text", id: "bias", x: 430, y: 186, text: `b = ${fmt(b, 1)}`, size: 12, variant: "mono" });
  // The truth table, one text per column (SVG collapses runs of spaces).
  const cols = [["x1", 0], ["x2", 26], ["z", 62], ["out", 98], ["want", 130]];
  cols.forEach(([h, dx], c) => out.push({ k: "text", id: `th${c}`, x: 490 + dx, y: 70, text: h, size: 12, variant: "mono", state: "muted" }));
  INPUTS.forEach(([x, y], i) => {
    const z = w1 * x + w2 * y + b;
    const o = step(z);
    const st = i === highlight ? "active" : o === targets[i] ? "done" : "compare";
    [x, y, fmt(z, 1), o, targets[i]].forEach((v, c) => out.push({ k: "text", id: `tr${i}-${c}`, x: 490 + cols[c][1], y: 96 + i * 26, text: String(v), size: 13, variant: "mono", state: st }));
  });
  return out;
}

function hiddenScene(targets, P) {
  const [a1, a2, ab, c1, c2, cb, o1, o2, ob] = P;
  const out = [];
  const h = (x, y) => [step(a1 * x + a2 * y + ab), step(c1 * x + c2 * y + cb)];
  plane(out, targets, [[a1, a2, ab, "active"], [c1, c2, cb, "compare"]], (x, y) => {
    const [p, q] = h(x, y);
    return step(o1 * p + o2 * q + ob);
  });
  // The network.
  const nodes = [["x1", 300, 100], ["x2", 300, 180], ["h1", 380, 100, "active"], ["h2", 380, 180, "compare"], ["out", 450, 140, "done"]];
  nodes.forEach(([id, x, y, st]) => out.push({ k: "node", id: `nn-${id}`, x, y, r: 17, label: id, state: st }));
  [["x1", "h1"], ["x2", "h1"], ["x1", "h2"], ["x2", "h2"], ["h1", "out"], ["h2", "out"]].forEach(([a, b], i) => {
    const A = nodes.find((n) => n[0] === a);
    const B = nodes.find((n) => n[0] === b);
    out.push({ k: "edge", id: `ne${i}`, x1: A[1] + 17, y1: A[2], x2: B[1] - 17, y2: B[2], arrow: true, state: "muted" });
  });
  out.push({ k: "text", id: "nt", x: 375, y: 226, text: "each node: weighted sum, then step", size: 11, state: "muted" });
  // Hidden-layer coordinates: where each input lands, and the output's line.
  const H = plot({ id: "hs", x: 505, y: 40, w: 115, h: 115, xDomain: [-0.5, 1.5], yDomain: [-0.5, 1.5], xLabel: "h1", yLabel: "the points as h1, h2", xTicks: [0, 1], yTicks: [0, 1] });
  out.push(...H.prims);
  const e = lineEnds(o1, o2, ob, [-0.5, 1.5]);
  if (e) out.push({ k: "path", id: "hs-line", points: e.map(([x, y]) => [H.sx(x), H.sy(y)]), state: "done", width: 3 });
  const seen = {};
  INPUTS.forEach(([x, y], i) => {
    const [p, q] = h(x, y);
    const key = `${p},${q}`;
    const k = (seen[key] = (seen[key] || 0) + 1) - 1;
    out.push({ k: "dot", id: `hp${i}`, x: H.sx(p) + k * 9, y: H.sy(q) - k * 9, r: 6, shape: targets[i] ? "circle" : "cross", state: targets[i] ? "done" : "compare" });
  });
  out.push({ k: "text", id: "hs-n", x: 622, y: 206, text: "shared spots drawn offset", size: 11, anchor: "end", state: "muted" });
  return out;
}

const ONE = [0, 1, 2];
const HID = ["a1", "a2", "ab", "c1", "c2", "cb", "o1", "o2", "ob"];
const XOR_SOLUTION = { a1: 1, a2: 1, ab: -0.5, c1: 1, c2: 1, cb: -1.5, o1: 1, o2: -1, ob: -0.5 };

export default {
  title: "From one neuron to a hidden layer",
  size: [640, 290],
  layout: "wide",
  legend: [["done", "want 1"], ["compare", "want 0"], ["path", "the neuron's line"]],
  code: {
    one: ["z = w1·x1 + w2·x2 + b", "out = 1 if z > 0 else 0", "error = want − out", "w += error × x;  b += error"],
    hidden: ["h1 = step(a1·x1 + a2·x2 + ab)", "h2 = step(c1·x1 + c2·x2 + cb)", "out = step(o1·h1 + o2·h2 + ob)"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "one", options: [{ value: "one", label: "One neuron" }, { value: "hidden", label: "Hidden layer" }] },
    { name: "target", label: "Target", type: "select", value: "and", options: Object.entries(NAMES).map(([value, label]) => ({ value, label })), when: { mode: "one" } },
    { name: "w1", label: "w1", type: "range", min: -3, max: 3, step: 0.1, value: 1, live: true, when: { mode: "one" } },
    { name: "w2", label: "w2", type: "range", min: -3, max: 3, step: 0.1, value: -1, live: true, when: { mode: "one" } },
    { name: "b", label: "b", type: "range", min: -3, max: 3, step: 0.1, value: 0, live: true, when: { mode: "one" } },
    { name: "preset", label: "Weights", type: "select", value: "own", when: { mode: "hidden" }, options: [{ value: "own", label: "Your own" }, { value: "solve", label: "Solve XOR", sets: XOR_SOLUTION }] },
    ...HID.map((name, i) => ({ name, label: `${["h1", "h2", "out"][Math.floor(i / 3)]}: ${["weight 1", "weight 2", "bias"][i % 3]}`, type: "range", min: -2, max: 2, step: 0.1, value: [1, 1, -0.5, 1, -1, 0, 1, 1, -0.5][i], live: true, when: { mode: "hidden" } })),
  ],
  actions: [{ id: "train", label: "Train (perceptron rule)", when: { mode: "one" } }],
  setup(params) {
    if (params.mode === "hidden") {
      const P = HID.map((k, i) => num(params[k], [1, 1, -0.5, 1, -1, 0, 1, 1, -0.5][i], -2, 2));
      const t = TARGETS.xor;
      const [a1, a2, ab, c1, c2, cb, o1, o2, ob] = P;
      const outs = INPUTS.map(([x, y]) => step(o1 * step(a1 * x + a2 * y + ab) + o2 * step(c1 * x + c2 * y + cb) + ob));
      const wrong = outs.filter((o, i) => o !== t[i]).length;
      const fires = (u, v, c) => INPUTS.filter(([x, y]) => step(u * x + v * y + c)).map(([x, y]) => `(${x},${y})`).join(" ");
      const [f1, f2] = [fires(a1, a2, ab), fires(c1, c2, cb)];
      const cap = wrong === 0
        ? (f1 === "(0,1) (1,0) (1,1)" && f2 === "(1,1)"
          ? "XOR solved. h1 fires for \"at least one input\" (amber line), h2 for \"both inputs\" (rose line). In h1, h2 coordinates the four points need only one straight line (teal): at least one AND NOT both."
          : `XOR solved another way. h1 (amber line) fires for ${f1}, h2 (rose line) for ${f2}. In h1, h2 coordinates the four points need only one straight line (teal).`)
        : `${wrong} of 4 wrong. Each hidden neuron draws its own line on the left; the right plot shows where the four inputs land in hidden-neuron coordinates. Move the hidden lines until one straight line can separate circles from crosses on the right.`;
      const rec = new Recorder(() => hiddenScene(t, P));
      rec.snap(cap, { code: "hidden", line: 3, panels: [{ label: "mistakes", value: `${wrong} of 4`, state: wrong ? "warn" : undefined }, { label: "outputs", value: outs.join(" ") }, { label: "XOR wants", value: t.join(" ") }] });
      return { state: null, frames: rec.frames };
    }
    const t = TARGETS[params.target] || TARGETS.and;
    const [w1, w2, b] = ONE.map((i) => num(params[["w1", "w2", "b"][i]], [1, -1, 0][i], -3, 3));
    const wrong = INPUTS.filter(([x, y], i) => step(w1 * x + w2 * y + b) !== t[i]).length;
    const cap = wrong === 0
      ? `All four right: the line puts every 1 on the shaded teal side and every 0 on the rose side. This neuron computes ${NAMES[params.target] || "AND"}.`
      : `${wrong} of 4 wrong. The neuron outputs 1 on the teal side of its line (where w1·x1 + w2·x2 + b > 0). Move the sliders until each point is on its own colour.`;
    const rec = new Recorder(() => oneNeuronScene(t, w1, w2, b, -1));
    rec.snap(cap, { code: "one", line: 2, panels: [{ label: "mistakes", value: `${wrong} of 4`, state: wrong ? "warn" : undefined }, { label: "w1, w2, b", value: `${fmt(w1, 1)}, ${fmt(w2, 1)}, ${fmt(b, 1)}` }] });
    return { state: null, frames: rec.frames };
  },
  act(id, state, params) {
    if (id !== "train") return null;
    const target = TARGETS[params.target] ? params.target : "and";
    const t = TARGETS[target];
    let w = [0, 0];
    let b = 0;
    const rec = new Recorder(({ w: ww, b: bb, hi }) => oneNeuronScene(t, ww[0], ww[1], bb, hi));
    const wrongNow = () => INPUTS.filter(([x, y], i) => step(w[0] * x + w[1] * y + b) !== t[i]).length;
    rec.snap(`Start from w1 = w2 = b = 0. Show the examples one at a time; after each, nudge the weights towards the right answer.`, { w: w.slice(), b, hi: -1, code: "one", line: 1, panels: [{ label: "step", value: 0 }, { label: "mistakes", value: `${wrongNow()} of 4` }] });
    let clean = 0;
    for (let s = 0; s < 32; s++) {
      const i = s % 4;
      const [x, y] = INPUTS[i];
      const out = step(w[0] * x + w[1] * y + b);
      const err = t[i] - out;
      w = [w[0] + err * x, w[1] + err * y];
      b += err;
      clean = err === 0 ? clean + 1 : 0;
      const cap = err === 0
        ? `Step ${s + 1}: input (${x},${y}) gives ${out}, as wanted. No change.`
        : `Step ${s + 1}: input (${x},${y}) gives ${out} but should give ${t[i]}. Error ${err > 0 ? "+1" : "−1"}: add ${err > 0 ? "" : "minus "}the input to the weights and ${err > 0 ? "1 to" : "subtract 1 from"} the bias. Now w = (${fmt(w[0], 0)}, ${fmt(w[1], 0)}), b = ${fmt(b, 0)}.`;
      rec.snap(cap, { w: w.slice(), b, hi: i, code: "one", line: err ? 4 : 3, panels: [{ label: "step", value: s + 1 }, { label: "mistakes", value: `${wrongNow()} of 4`, state: wrongNow() ? "warn" : undefined }] });
      if (clean >= 4) {
        rec.snap(`Four examples in a row with no error: ${NAMES[target]} is learned and the rule stops changing anything.`, { w: w.slice(), b, hi: -1, code: "one", line: 3, panels: [{ label: "step", value: s + 1 }, { label: "mistakes", value: "0 of 4" }] });
        return rec.frames;
      }
    }
    rec.snap(`After 32 steps the line is still jumping and at least one point is always wrong. XOR wants (0,1) and (1,0) on one side and (0,0) and (1,1) on the other: opposite corners. No straight line does that, so the rule never settles.`, { w: w.slice(), b, hi: -1, code: "one", line: 4, panels: [{ label: "step", value: 32 }, { label: "mistakes", value: `${wrongNow()} of 4`, state: "warn" }] });
    return rec.frames;
  },
};
