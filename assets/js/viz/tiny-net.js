// A 2-2-1 network, one calculation at a time. mode="forward" stops at the
// loss; mode="backward" goes on to blame every weight and take a step.
import { Recorder } from "./engine.js";
import { num } from "./ml-common.js";
import { backward, EVENINGS, forward, picture, show, SIZE, START, WEIGHTS } from "./net-221-core.js";

const FORWARD = ["z1 = 0.5*x1 + 0.5*x2 - 0.5", "h1 = relu(z1)", "z2 = -0.5*x1 + 1.0*x2 - 1.0", "h2 = relu(z2)", "y = 1.0*h1 - 2.0*h2 + 1.0", "loss = (y - t)**2"];
// In backward mode a step changes the weights, so the lines use names. They also match the backward lines: w11 and d_w11.
const FORWARD_NAMED = ["z1 = w11*x1 + w21*x2 + b1", "h1 = relu(z1)", "z2 = w12*x1 + w22*x2 + b2", "h2 = relu(z2)", "y = v1*h1 + v2*h2 + c", "loss = (y - t)**2"];
const BACKWARD = ["d_y = 2*(y - t)", "d_v1, d_v2 = d_y*h1, d_y*h2", "d_c = d_y", "d_h1, d_h2 = d_y*v1, d_y*v2", "d_z1 = d_h1 if z1 > 0 else 0", "d_z2 = d_h2 if z2 > 0 else 0", "d_w11, d_w21 = d_z1*x1, d_z1*x2", "d_b1 = d_z1", "d_w12, d_w22 = d_z2*x1, d_z2*x2", "d_b2 = d_z2"];
const neg = (v) => (v < 0 ? `(${show(v)})` : show(v));

function runForward(rec, S, P, f, code) {
  const say = (caption, line, names, lit) => {
    names.forEach((n) => (S.val[n] = f[n]));
    S.lit = new Set(lit);
    rec.snap(caption, { code, line, panels: [{ label: "loss", value: S.val.loss == null ? "?" : show(f.loss) }] });
  };
  S.val = {};
  S.blame = {};
  say("One evening goes in: two numbers.", null, ["x1", "x2", "t"], ["x1", "x2"]);
  const sum = (a, b, bias) => `${neg(P[a])} × ${show(f.x1)} + ${neg(P[b])} × ${show(f.x2)} + ${neg(P[bias])}`;
  say(`The first hidden neuron adds up what reaches it: ${sum("w11", "w21", "b1")} = ${show(f.z1)}.`, 1, ["z1"], ["w11", "w21", "h1"]);
  say(f.z1 > 0 ? `${show(f.z1)} is positive, so the bend lets it through.` : `${show(f.z1)} is not positive, so the bend turns it into 0. This neuron stays silent tonight.`, 2, ["h1"], ["h1"]);
  say(`The second hidden neuron reads the same two inputs with its own weights: ${sum("w12", "w22", "b2")} = ${show(f.z2)}.`, 3, ["z2"], ["w12", "w22", "h2"]);
  say(f.z2 > 0 ? `${show(f.z2)} is positive, so it passes.` : `${show(f.z2)} is not positive, so the output is 0. This neuron stays silent tonight.`, 4, ["h2"], ["h2"]);
  say(`The output neuron reads the hidden neurons, never the inputs: ${neg(P.v1)} × ${show(f.h1)} + ${neg(P.v2)} × ${show(f.h2)} + ${neg(P.c)} = ${show(f.y)}.`, 5, ["y"], ["v1", "v2", "y"]);
  say(`The truth is ${show(f.t)}, so the prediction is off by ${show(f.y - f.t)}, and the loss is its square, ${show(f.loss)}.`, 6, ["loss"], []);
}

function runBackward(rec, S, P, f, g) {
  const say = (caption, line, names) => {
    names.forEach((n) => (S.blame[n] = g[n]));
    S.lit = new Set(names.map((n) => n.slice(2)));
    rec.snap(caption, { code: "backward", line, panels: [{ label: "loss", value: show(f.loss) }] });
  };
  S.lit = new Set();
  rec.snap("Now turn round. For every number in the picture we ask: if it went up a little, how much would the loss move? That is its blame, shown in rose.", { code: "backward", panels: [{ label: "loss", value: show(f.loss) }] });
  say(`Start with the prediction. The slope of a square is twice what was squared: 2 × ${neg(f.y - f.t)} = ${show(g.d_y)}.`, 1, ["d_y"]);
  say(`Each weight into the output: what it carried, times the blame where it led. ${show(g.d_y)} × ${show(f.h1)} = ${show(g.d_v1)} and ${show(g.d_y)} × ${show(f.h2)} = ${show(g.d_v2)}.`, 2, ["d_v1", "d_v2"]);
  say(`The bias is added straight in, so it takes the blame as it is: ${show(g.d_c)}.`, 3, ["d_c"]);
  say(`Hand the blame back through the same weights. h1 gets ${show(g.d_y)} × ${neg(P.v1)} = ${show(g.d_h1)}, h2 gets ${show(g.d_y)} × ${neg(P.v2)} = ${show(g.d_h2)}. The hidden neurons now have something to learn from.`, 4, ["d_h1", "d_h2"]);
  say(f.z1 > 0 ? `h1 was on, so the bend had slope 1 and the blame passes through: ${show(g.d_z1)}.` : "h1 was off. Nudging its sum changes nothing, so the blame stops here: 0.", 5, ["d_z1"]);
  say(f.z2 > 0 ? `h2 was on${f.z1 > 0 ? " too" : ""}: ${show(g.d_z2)}.` : "h2 was off. Nudging its sum changes nothing, so the blame stops here: 0.", 6, ["d_z2"]);
  say(`Its weights follow the same rule as before: what they carried times the blame where they led. ${show(g.d_z1)} × ${show(f.x1)} = ${show(g.d_w11)} and ${show(g.d_z1)} × ${show(f.x2)} = ${show(g.d_w21)}.`, 7, ["d_w11", "d_w21"]);
  say(`And its bias: ${show(g.d_b1)}.`, 8, ["d_b1"]);
  say(`The second hidden neuron: ${show(g.d_z2)} × ${show(f.x1)} = ${show(g.d_w12)} and ${show(g.d_z2)} × ${show(f.x2)} = ${show(g.d_w22)}.`, 9, ["d_w12", "d_w22"]);
  say(`And its bias: ${show(g.d_b2)}. All nine slopes are found, and each was one multiplication.`, 10, ["d_b2"]);
}

export default {
  title: "A small network, one number at a time",
  size: SIZE,
  layout: "wide",
  legend: [["active", "being worked out"], ["compare", "blame"]],
  code: { forward: FORWARD_NAMED, backward: BACKWARD },
  configure(params) {
    if (params.mode === "backward") return {};
    return { code: { forward: FORWARD }, legend: [["active", "being worked out"]], actions: undefined, fields: this.fields.filter((f) => f.name !== "rate") };
  },
  fields: [
    { name: "evening", label: "Evening", type: "select", value: "a", options: [...Object.entries(EVENINGS).map(([value, e]) => ({ value, label: e.name })), { value: "own", label: "Your own" }] },
    { name: "x1", label: "rain", type: "number", value: 1, when: { evening: "own" } },
    { name: "x2", label: "head start", type: "number", value: 1, when: { evening: "own" } },
    { name: "t", label: "truth", type: "number", value: 0, when: { evening: "own" } },
    { name: "rate", label: "Learning rate", type: "select", value: "0.01", keep: true, options: ["0.001", "0.01", "0.05"].map((v) => ({ value: v, label: v })) },
  ],
  runLabel: "Start again",
  actions: [{ id: "step", label: "Step all nine and run again" }],
  setup(params, options) {
    const e = EVENINGS[params.evening] || { x1: num(params.x1, 1, -5, 5), x2: num(params.x2, 1, -5, 5), t: num(params.t, 0, -9, 9) };
    const state = { P: { ...START }, e, back: options?.params?.mode === "backward" };
    return { state, frames: this.play(state) };
  },
  play(state) {
    const S = { val: {}, blame: {}, lit: new Set() };
    const rec = new Recorder(() => picture(state.P, S.val, S.blame, S.lit));
    const f = forward(state.P, state.e.x1, state.e.x2, state.e.t);
    runForward(rec, S, state.P, f, "forward");
    if (state.back) runBackward(rec, S, state.P, f, backward(state.P, f));
    return rec.frames;
  },
  act(id, state, params) {
    const { P, e } = state;
    const before = forward(P, e.x1, e.x2, e.t);
    const g = backward(P, before);
    const rate = num(params.rate, 0.01, 0, 1);
    WEIGHTS.forEach((w) => (P[w] -= rate * g[`d_${w}`]));
    const after = forward(P, e.x1, e.x2, e.t);
    const frames = this.play(state);
    const last = frames[6];
    last.caption = `Every weight and bias moved by ${rate} × its blame, downhill. Forward again: the prediction went from ${show(before.y)} to ${show(after.y)} (truth ${show(e.t)}), and the loss from ${show(before.loss)} to ${show(after.loss)}. ${after.loss > before.loss ? "It got worse: the step was too long." : "Press Next to see the new blame."}`;
    frames.startAt = 6;
    return frames;
  },
};
