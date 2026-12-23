// One neuron as a chain of three links: w and b to z, z to a, a to the loss.
// Forward fills in the values, backward multiplies the slopes, and "Take a
// step" moves the two dials downhill.
import { Recorder, plot } from "./engine.js";
import { fmt, label, linspace, num, sigmoid } from "./ml-common.js";

const run = (w, b, x, t) => {
  const z = w * x + b;
  const a = sigmoid(z);
  return { z, a, loss: (a - t) ** 2 };
};
const paren = (v, d = 3) => (v < 0 ? `(${fmt(v, d)})` : fmt(v, d));

function record(s) {
  const { w, b, x, t } = s;
  const f = run(w, b, x, t);
  const d_a = 2 * (f.a - t);
  const s2 = f.a * (1 - f.a);
  const d_z = d_a * s2;
  const [d_w, d_b] = [d_z * x, d_z];
  const st = { v: 0, d: 0 };
  const rec = new Recorder(() => {
    const known = (n, v, d = 3) => (st.v >= n ? fmt(v, d) : "?");
    const blame = (n, v) => (st.d >= n ? `blame ${fmt(v, 3)}` : "");
    const box = (id, bx, by, name, text, sub, on) => [
      { k: "node", id, shape: "rect", x: bx, y: by, w: 92, h: 42, label: text, sub, state: on },
      label(`${id}-n`, bx, by - 34, name, { variant: "muted" }),
    ];
    const lit = (n) => (st.d >= n ? "compare" : undefined);
    const out = [
      ...box("w", 60, 70, "weight w", fmt(w, 3), blame(3, d_w), lit(3)),
      ...box("b", 60, 190, "bias b", fmt(b, 3), blame(4, d_b), lit(4)),
      ...box("z", 210, 130, "sum z", known(1, f.z), blame(2, d_z), lit(2)),
      ...box("a", 350, 130, "output a", known(2, f.a), blame(1, d_a), lit(1)),
      ...box("L", 490, 130, "loss", known(3, f.loss, 4), "", st.v >= 3 ? "warn" : undefined),
    ];
    const link = (id, x1, y1, x2, y2, text, n, ty = -12) => {
      out.push({ k: "edge", id, x1, y1, x2, y2, arrow: true, state: st.d >= n ? "compare" : "muted" });
      if (st.d >= n) out.push(label(`${id}-t`, (x1 + x2) / 2, (y1 + y2) / 2 + ty, text, { variant: "mono", state: "compare" }));
    };
    link("e1", 106, 76, 163, 118, `× ${fmt(x, 1)}`, 3, -20);
    link("e2", 106, 184, 163, 144, "× 1", 4, 22);
    link("e3", 256, 130, 303, 130, `× ${fmt(s2, 3)}`, 2, -34);
    link("e4", 396, 130, 443, 130, `× ${fmt(d_a, 2)}`, 1, -34);
    out.push(label("cap", 275, 282, st.d ? "on the links: how much each value moves the next one" : `input x = ${fmt(x, 1)}, truth t = ${fmt(t, 1)}`, { variant: "muted" }));
    const span = [Math.min(-3, w - 1), Math.max(5, w + 1)];
    const Q = plot({ id: "q", x: 590, y: 60, w: 150, h: 160, xDomain: span, yDomain: [0, 1], xTicks: [Math.ceil(span[0]), Math.floor(span[1])], yTicks: [0, 1], xLabel: "weight w", yLabel: "loss, if only w moves" });
    out.push(...Q.prims);
    out.push({ k: "path", id: "bowl", points: linspace(span[0], span[1], 50).map((v) => [Q.sx(v), Q.sy(run(v, b, x, t).loss)]), width: 2.5, state: "muted" });
    if (st.d >= 3) {
      const half = 0.8;
      out.push({ k: "path", id: "tan", points: [-half, half].map((dx) => [Q.sx(w + dx), Q.sy(f.loss + d_w * dx)]), width: 3, state: "compare" });
    }
    out.push({ k: "dot", id: "here", x: Q.sx(w), y: Q.sy(f.loss), r: 6, state: "active" });
    return out;
  });
  const snap = (caption, line) => rec.snap(caption, { line, panels: [{ label: "steps taken", value: s.steps }, { label: "loss", value: st.v >= 3 ? fmt(f.loss, 4) : "?" }] });
  snap(s.steps ? `After ${s.steps} step${s.steps > 1 ? "s" : ""} the dials are at w = ${fmt(w, 3)}, b = ${fmt(b, 3)}.` : "Two dials, one input, one right answer. Go forward first.", null);
  st.v = 1;
  snap(`z = ${paren(w)} × ${fmt(x, 1)} + ${paren(b)} = ${fmt(f.z)}.`, 1);
  st.v = 2;
  snap(`The sigmoid squashes ${fmt(f.z)} to ${fmt(f.a, 3)}.`, 2);
  st.v = 3;
  snap(`Off by ${fmt(f.a - t, 3)}. Squared, the loss is ${fmt(f.loss, 4)}.`, 3);
  st.d = 1;
  snap(`Now backward. How does the output move the loss? Slope of a square: 2 × ${paren(f.a - t)} = ${fmt(d_a, 3)}.`, 4);
  st.d = 2;
  snap(`The sum moves the output by a × (1 − a) = ${fmt(s2, 3)} per unit. So it moves the loss by ${fmt(d_a, 3)} × ${fmt(s2, 3)} = ${fmt(d_z, 3)}.${s2 < 0.05 ? " The sigmoid is nearly flat here, so hardly any blame gets through." : ""}`, 5);
  st.d = 3;
  snap(`The weight moves the sum by x = ${fmt(x, 1)} per unit: ${fmt(d_z, 3)} × ${fmt(x, 1)} = ${fmt(d_w, 3)}. ${Math.abs(d_w) < 0.0005 ? "Turning this dial would change nothing." : d_w < 0 ? "Negative, so turning w up lowers the loss." : "Positive, so turning w down lowers the loss."}`, 6);
  st.d = 4;
  snap(`The bias moves the sum one for one: ${fmt(d_b, 3)}. Press Take a step to move both dials against their blame.`, 7);
  Object.assign(s, { d_w, d_b });
  return rec.frames;
}

export default {
  title: "Blame along a chain",
  size: [760, 300],
  layout: "wide",
  legend: [["compare", "blame, and the slope of each link"]],
  code: ["z = w*x + b", "a = sigmoid(z)", "loss = (a - t)**2", "d_a = 2*(a - t)", "d_z = d_a * a*(1 - a)", "d_w = d_z * x", "d_b = d_z * 1"],
  fields: [
    { name: "x", label: "input x", type: "number", value: 2 },
    { name: "w", label: "w", type: "number", value: 0.5 },
    { name: "b", label: "b", type: "number", value: -1 },
    { name: "t", label: "truth t", type: "number", value: 1 },
    { name: "rate", label: "Learning rate", type: "number", value: 1 },
  ],
  runLabel: "Start again",
  actions: [{ id: "step", label: "Take a step" }],
  setup(params) {
    const state = { x: num(params.x, 2, -10, 10), w: num(params.w, 0.5, -10, 10), b: num(params.b, -1, -10, 10), t: num(params.t, 1, 0, 1), steps: 0 };
    return { state, frames: record(state) };
  },
  act(id, state, params) {
    const rate = num(params.rate, 1, 0, 100);
    state.w -= rate * state.d_w;
    state.b -= rate * state.d_b;
    state.steps += 1;
    const frames = record(state);
    frames.startAt = 7;
    return frames;
  },
};
