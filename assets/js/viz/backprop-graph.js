// Backpropagation on a computation graph. The forward pass fills in a value
// on every edge; the backward pass starts from dL/dL = 1 at the output and
// sends gradients back, each operation applying its own local slope.
import { Recorder } from "./engine.js";
import { fmt, num } from "./ml-common.js";

// Each scenario: input nodes, operation nodes (in forward order) and layout.
const SCENARIOS = {
  small: {
    name: "A small expression",
    formula: "L = (a × b + c)²",
    inputs: { a: [60, 60], b: [60, 170], c: [60, 290] },
    ops: [
      { id: "p", op: "×", args: ["a", "b"], at: [240, 115] },
      { id: "s", op: "+", args: ["p", "c"], at: [380, 200] },
      { id: "L", op: "²", args: ["s"], at: [520, 200] },
    ],
  },
  neuron: {
    name: "One neuron",
    formula: "L = (tanh(w1·x1 + w2·x2 + b) − t)²",
    inputs: { x1: [50, 34], w1: [50, 100], x2: [50, 170], w2: [50, 236], b: [50, 306], t: [400, 330] },
    ops: [
      { id: "m1", op: "×", args: ["w1", "x1"], at: [190, 66] },
      { id: "m2", op: "×", args: ["w2", "x2"], at: [190, 204] },
      { id: "s", op: "+", args: ["m1", "m2", "b"], at: [300, 180] },
      { id: "y", op: "tanh", args: ["s"], at: [405, 180] },
      { id: "e", op: "−", args: ["y", "t"], at: [505, 275] },
      { id: "L", op: "²", args: ["e"], at: [598, 275] },
    ],
  },
  twice: {
    name: "A value used three times",
    formula: "L = a × a + a",
    inputs: { a: [80, 190] },
    ops: [
      { id: "q", op: "×", args: ["a", "a"], at: [280, 100] },
      { id: "L", op: "+", args: ["q", "a"], at: [460, 190] },
    ],
  },
};

const DEFAULTS = { a: 2, b: -3, c: 10, x1: 1, w1: 0.5, x2: -2, w2: -0.3, nb: 0.1, t: 1, ta: 3 };

function forward(sc, vals) {
  const v = { ...vals };
  for (const o of sc.ops) {
    const xs = o.args.map((k) => v[k]);
    if (o.op === "×") v[o.id] = xs[0] * xs[1];
    else if (o.op === "+") v[o.id] = xs.reduce((s, x) => s + x, 0);
    else if (o.op === "²") v[o.id] = xs[0] ** 2;
    else if (o.op === "tanh") v[o.id] = Math.tanh(xs[0]);
    else if (o.op === "−") v[o.id] = xs[0] - xs[1];
  }
  return v;
}

// Local slope of an operation with respect to its k-th argument.
function local(o, v, k) {
  const xs = o.args.map((a) => v[a]);
  if (o.op === "×") return xs[1 - k];
  if (o.op === "+") return 1;
  if (o.op === "²") return 2 * xs[0];
  if (o.op === "tanh") return 1 - v[o.id] ** 2;
  if (o.op === "−") return k === 0 ? 1 : -1;
  return 0;
}

function edgesOf(sc) {
  const out = [];
  sc.ops.forEach((o) => o.args.forEach((a, k) => out.push({ from: a, to: o.id, k, op: o, id: `${a}-${o.id}-${k}` })));
  return out;
}

const short = (v) => String(Number(v.toFixed(3))).replace("-", "−");
// Half the width of an input box: as wide as its label needs.
const half = (v, id) => Math.max(30, 3.8 * `${id} = ${short(v[id])}`.length + 4);
const pos = (sc, id) => sc.inputs[id] || sc.ops.find((o) => o.id === id).at;

function scene(sc, v, g, edgeGrad, lit, done) {
  const out = [];
  const edges = edgesOf(sc);
  const dup = (e) => edges.filter((f) => f.from === e.from && f.to === e.to).length > 1;
  edges.forEach((e) => {
    const [x1, y1] = pos(sc, e.from);
    const [x2, y2] = pos(sc, e.to);
    const bend = dup(e) ? (e.k ? 26 : -26) : 0;
    const startX = x1 + (sc.inputs[e.from] ? half(v, e.from) : 22);
    const endX = x2 - 22;
    out.push({ k: "edge", id: `e-${e.id}`, x1: startX, y1, x2: endX, y2, arrow: true, bend, state: edgeGrad[e.id] != null ? "compare" : v[e.from] != null && done.has(e.to) ? undefined : "muted" });
    // Input boxes already show their values, so their edges carry only the gradient.
    const fromInput = Boolean(sc.inputs[e.from]);
    const t = fromInput ? 0.42 : 0.5;
    const mx = startX + t * (endX - startX);
    const my = y1 + t * (y2 - y1) + bend * 0.5;
    // Offset the numbers sideways from the edge, along its normal.
    const len = Math.hypot(endX - startX, y2 - y1) || 1;
    const nx = -(y2 - y1) / len;
    const ny = (endX - startX) / len;
    const at = (d) => [mx + nx * d, my + ny * d + 4];
    if (!fromInput && done.has(e.to)) {
      const [tx, ty] = at(-12);
      out.push({ k: "text", id: `ev-${e.id}`, x: tx, y: ty, text: short(v[e.from]), size: 12, variant: "mono" });
    }
    if (edgeGrad[e.id] != null) {
      const [tx, ty] = at(fromInput ? -12 : 13);
      out.push({ k: "text", id: `eg-${e.id}`, x: tx, y: ty, text: short(edgeGrad[e.id]), size: 12, variant: "mono", state: "compare" });
    }
  });
  for (const [id, [x, y]] of Object.entries(sc.inputs)) {
    out.push({ k: "node", id: `n-${id}`, shape: "rect", x, y, w: 2 * half(v, id), h: 32, label: `${id} = ${short(v[id])}`, sub: g[id] != null ? `grad ${short(g[id])}` : "", state: lit === id ? "compare" : g[id] != null ? "compare" : undefined });
  }
  sc.ops.forEach((o) => {
    const [x, y] = o.at;
    const state = lit === o.id ? (g[o.id] != null ? "compare" : "active") : done.has(o.id) ? "done" : "muted";
    const sub = done.has(o.id) ? `${o.id} = ${short(v[o.id])}` : "";
    out.push({ k: "node", id: `n-${o.id}`, x, y, r: 22, label: o.op, sub, note: g[o.id] != null ? `grad ${short(g[o.id])}` : "", state });
  });
  out.push({ k: "text", id: "formula", x: 630, y: 18, text: sc.formula, anchor: "end", size: 13, variant: "mono", state: "muted" });
  out.push({ k: "text", id: "key", x: 630, y: 36, text: "between operations: value above the edge, gradient below", anchor: "end", size: 11, state: "muted" });
  return out;
}

function inputsFor(name, params) {
  if (name === "small") return { a: num(params.a, 2, -10, 10), b: num(params.b, -3, -10, 10), c: num(params.c, 10, -20, 20) };
  if (name === "neuron") return { x1: num(params.x1, 1, -5, 5), w1: num(params.w1, 0.5, -5, 5), x2: num(params.x2, -2, -5, 5), w2: num(params.w2, -0.3, -5, 5), b: num(params.nb, 0.1, -5, 5), t: num(params.t, 1, -1, 1) };
  return { a: num(params.ta, 3, -10, 10) };
}

function explain(o, v, g, k, sc) {
  const gin = fmt(g[o.id], 2);
  const names = o.args;
  if (o.op === "²") return `The square's local slope is 2 × ${fmt(v[names[0]], 2)} = ${fmt(2 * v[names[0]], 2)}, so ${names[0]} receives ${gin} × ${fmt(2 * v[names[0]], 2)} = ${fmt(g[o.id] * 2 * v[names[0]], 2)}.`;
  if (o.op === "+") return `The add passes its gradient through unchanged, so ${names.map((n) => (sc.inputs[n] ? n : n === "p" ? "a × b" : n === "q" ? "a × a" : n)).join(" and ")} each receive ${gin}.`;
  if (o.op === "×") {
    if (names[0] === names[1]) return `The multiply sends each input the gradient times the other input. Both inputs are a, so a receives ${gin} × ${fmt(v.a, 2)} twice, once along each edge.`;
    return `The multiply sends each input the gradient times the other input: ${names[0]} gets ${gin} × ${fmt(v[names[1]], 2)} = ${fmt(g[o.id] * v[names[1]], 2)}, and ${names[1]} gets ${gin} × ${fmt(v[names[0]], 2)} = ${fmt(g[o.id] * v[names[0]], 2)}.`;
  }
  if (o.op === "tanh") return `tanh's local slope is 1 − y² = 1 − ${fmt(v.y, 3)}² = ${fmt(1 - v.y ** 2, 3)}, so the sum receives ${gin} × ${fmt(1 - v.y ** 2, 3)} = ${fmt(g[o.id] * (1 - v.y ** 2), 3)}.`;
  if (o.op === "−") return `Subtraction passes the gradient to y unchanged and to t with its sign flipped (t is the target, a constant, so nothing will use it).`;
  return "";
}

export default {
  title: "Backpropagation",
  size: [640, 360],
  layout: "wide",
  legend: [["active", "forward"], ["compare", "gradient"], ["done", "computed"]],
  code: ["forward: compute every node from its inputs", "L.grad = 1", "backward, in reverse order:", "  input.grad += node.grad × local slope"],
  fields: [
    { name: "sc", label: "Graph", type: "select", value: "small", options: Object.entries(SCENARIOS).map(([value, s]) => ({ value, label: s.name })) },
    ...["a", "b", "c"].map((n) => ({ name: n, label: n, type: "number", value: DEFAULTS[n], when: { sc: "small" } })),
    ...[["x1", "x1"], ["w1", "w1"], ["x2", "x2"], ["w2", "w2"], ["nb", "b"], ["t", "target t"]].map(([n, l]) => ({ name: n, label: l, type: "number", value: DEFAULTS[n], when: { sc: "neuron" } })),
    { name: "ta", label: "a", type: "number", value: DEFAULTS.ta, when: { sc: "twice" } },
  ],
  setup(params) {
    const name = SCENARIOS[params.sc] ? params.sc : "small";
    const sc = SCENARIOS[name];
    const vals = inputsFor(name, params);
    const v = forward(sc, vals);
    const rec = new Recorder(({ g, eg, lit, done }) => scene(sc, v, g, eg, lit, done));
    const done = new Set(Object.keys(sc.inputs));
    rec.snap(`The graph for ${sc.formula}. Inputs on the left; every circle is one small operation.`, { g: {}, eg: {}, lit: null, done: new Set(done), line: null, panels: [{ label: "loss", value: "–" }] });
    for (const o of sc.ops) {
      done.add(o.id);
      const args = o.args.map((a) => fmt(v[a], 2));
      const what = o.op === "²" ? `squares ${args[0]}` : o.op === "tanh" ? `squashes ${args[0]}` : o.op === "−" ? `subtracts: ${args[0]} − ${args[1]}` : `${o.op === "×" ? "multiplies" : "adds"} ${args.join(o.op === "×" ? " and " : ", ")}`;
      rec.snap(`Forward: ${o.op} ${what}, giving ${fmt(v[o.id], 3)}.`, { g: {}, eg: {}, lit: o.id, done: new Set(done), line: 1, panels: [{ label: "loss", value: o.id === "L" ? fmt(v.L, 4) : "–" }] });
    }
    // Backward.
    const g = { L: 1 };
    const eg = {};
    const contributions = [];
    rec.snap(`Backward starts at the output: the gradient of L with respect to itself is 1.`, { g: { ...g }, eg: {}, lit: "L", done, line: 2, panels: [{ label: "loss", value: fmt(v.L, 4) }] });
    const edges = edgesOf(sc);
    for (const o of sc.ops.slice().reverse()) {
      o.args.forEach((a, k) => {
        const d = g[o.id] * local(o, v, k);
        eg[`${a}-${o.id}-${k}`] = d;
        g[a] = (g[a] || 0) + d;
        if (a === "a" && name === "twice") contributions.push(d);
      });
      rec.snap(`Backward through ${o.op}: ${explain(o, v, g, 0, sc)}`, { g: { ...g }, eg: { ...eg }, lit: o.id, done, line: 4, panels: [{ label: "loss", value: fmt(v.L, 4) }] });
    }
    const inputs = Object.keys(sc.inputs).filter((k) => k !== "t");
    const grads = inputs.map((k) => `dL/d${k} = ${short(g[k])}`).join(", ");
    if (name === "twice") {
      rec.snap(`a was used three times, so its gradient is the sum of everything that came back to it: ${contributions.map((c) => fmt(c, 2)).join(" + ")} = ${fmt(g.a, 2)}. Check with the formula: 2a + 1 = ${fmt(2 * vals.a + 1, 2)}.`, { g: { ...g }, eg: { ...eg }, lit: "a", done, line: 4, panels: [{ label: "loss", value: fmt(v.L, 4) }, { label: "contributions to dL/da", value: contributions.map((c) => fmt(c, 1)).join(" + ") }, { label: "dL/da", value: fmt(g.a, 2) }] });
    } else if (name === "small") {
      rec.snap(`Done: ${grads}. ${vals.b === 0 ? "With b = 0, a's gradient is 0: a only reaches L through a × b, and when b is 0 nudging a changes nothing." : "Each says how much L would change per unit nudge of that input."}`, { g: { ...g }, eg: { ...eg }, lit: null, done, line: 4, panels: [{ label: "loss", value: fmt(v.L, 4) }] });
    } else {
      const lr = 0.2;
      const next = { ...vals, w1: vals.w1 - lr * g.w1, w2: vals.w2 - lr * g.w2, b: vals.b - lr * g.b };
      const v2 = forward(sc, next);
      rec.snap(`Gradients: ${grads}. Now one step of gradient descent with learning rate ${lr}: w1 becomes ${fmt(next.w1, 3)}, w2 ${fmt(next.w2, 3)}, b ${fmt(next.b, 3)}. (The inputs x1, x2 are data; we do not change them.)`, { g: { ...g }, eg: { ...eg }, lit: null, done, line: 4, panels: [{ label: "loss", value: fmt(v.L, 4) }] });
      const rec2 = new Recorder(({ g: gg, eg: e2, lit, done: d }) => scene(sc, v2, gg, e2, lit, d));
      rec2.snap(`Forward again with the new weights: the loss went from ${fmt(v.L, 4)} to ${fmt(v2.L, 4)}. Repeat this thousands of times and you have training.`, { g: {}, eg: {}, lit: "L", done, line: 1, panels: [{ label: "loss", value: fmt(v2.L, 4), state: v2.L < v.L ? undefined : "warn" }, { label: "before", value: fmt(v.L, 4) }] });
      rec.frames.push(...rec2.frames);
    }
    return { state: null, frames: rec.frames };
  },
};
