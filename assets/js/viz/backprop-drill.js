// A drill: a fresh small network with whole-number weights, and one question
// after another. The reader types each value, and a wrong answer is compared
// with the usual mistakes so that the reply can say what went wrong.
import { Recorder, inputError, rng } from "./engine.js";
import { backward, forward, picture, show, SIZE, WEIGHTS } from "./net-221-core.js";

const close = (a, b) => Math.abs(a - b) < 0.011;

// A network whose every number is easy to work out in your head. In "off"
// problems one hidden neuron is silent.
function problem(seed, level) {
  const r = rng(seed * 7919 + 13);
  const pick = (xs) => xs[Math.floor(r.uniform() * xs.length)];
  for (;;) {
    const P = {};
    WEIGHTS.forEach((w) => (P[w] = pick([-2, -1, 1, 2, 3])));
    ["b1", "b2", "c"].forEach((w) => (P[w] = pick([-2, -1, 0, 1, 2])));
    const [x1, x2] = [pick([1, 2, 3]), pick([1, 2, 3])];
    const f0 = forward(P, x1, x2, 0);
    const t = f0.y - pick([-3, -2, -1, 1, 2, 3]);
    const f = forward(P, x1, x2, t);
    if (f.z1 === 0 || f.z2 === 0 || Math.max(f.h1, f.h2) > 6) continue;
    const off = (f.z1 < 0) + (f.z2 < 0);
    if (level === "off" ? off === 1 : off === 0) return { P, f, g: backward(P, f) };
  }
}

// The questions, in order. Each has the right answer, how to get it, the
// answers that common mistakes give, and a hint for any other wrong answer.
function questions({ P, f, g }, part) {
  const n = (v) => (v < 0 ? `(${show(v)})` : show(v));
  const forwardHint = "Each input times its weight, added up, plus the bias. Then the bend: a negative sum becomes 0.";
  const fwd = [
    { name: "h1", ask: "What does h1 put out?", want: f.h1, how: `${n(P.w11)} × ${f.x1} + ${n(P.w21)} × ${f.x2} + ${n(P.b1)} = ${show(f.z1)}, then the bend gives ${show(f.h1)}`, slips: [[f.z1, "That is the sum. The bend turns negative sums into 0."], [f.z1 - P.b1, "You left out the bias."]], hint: forwardHint },
    { name: "h2", ask: "What does h2 put out?", want: f.h2, how: `${n(P.w12)} × ${f.x1} + ${n(P.w22)} × ${f.x2} + ${n(P.b2)} = ${show(f.z2)}, then the bend gives ${show(f.h2)}`, slips: [[f.z2, "That is the sum. The bend turns negative sums into 0."], [f.z2 - P.b2, "You left out the bias."]], hint: forwardHint },
    { name: "y", ask: "What is the prediction?", want: f.y, how: `${n(P.v1)} × ${show(f.h1)} + ${n(P.v2)} × ${show(f.h2)} + ${n(P.c)} = ${show(f.y)}`, slips: [[f.y - P.c, "You left out the bias."], [P.v1 * f.x1 + P.v2 * f.x2 + P.c, "The output neuron never sees the rain or the head start. It reads h1 and h2."]], hint: "h1 times its weight, plus h2 times its weight, plus the bias. There is no bend here." },
  ];
  // A question about a hidden neuron's own dials. If the neuron is silent, every
  // wrong answer has the same cause. If it is on, 0 is a wrong answer too.
  const dial = (on, h, slips, hint) => (on
    ? { slips: [[0, `${h} is on: its sum is positive, so the blame gets through the bend.`], ...slips], hint }
    : { slips: [], hint: `${h} was silent: its sum was negative. No blame gets through the bend.` });
  const back = [
    { name: "d_y", ask: "What is the blame on the prediction?", want: g.d_y, how: `2 × (${show(f.y)} − ${n(f.t)}) = ${show(g.d_y)}`, slips: [[g.d_y / 2, "The slope of a square is twice what was squared. You left out the 2."], [-g.d_y, "It is prediction minus truth, not truth minus prediction."], [(f.y - f.t) ** 2, "That is the loss itself, not its slope."]], hint: "The loss is a square, and its slope is twice what was squared: 2 × (prediction − truth)." },
    { name: "d_v1", ask: "What is the blame on the weight from h1 to the prediction?", want: g.d_v1, how: `the value it carried (h1 = ${show(f.h1)}) times the blame where it led (${show(g.d_y)})`, slips: [[g.d_y * P.v1, "You used the weight's own value. A weight is blamed for what it carried, so use h1."], [g.d_y, "Multiply by what the weight carried, h1."]], hint: "What the weight carried, h1, times the blame on the prediction." },
    { name: "d_v2", ask: "And on the weight from h2 to the prediction?", want: g.d_v2, how: `h2 = ${show(f.h2)} times ${show(g.d_y)}`, slips: [[g.d_y * P.v2, "You used the weight's own value. Use what it carried, h2."], [g.d_y, "Multiply by what the weight carried, h2."]], hint: "What the weight carried, h2, times the blame on the prediction." },
    { name: "d_h1", ask: "How much blame is handed back to h1?", want: g.d_h1, how: `the blame on the prediction (${show(g.d_y)}) times the weight it came through (${n(P.v1)})`, slips: [[g.d_v1, "That is the blame on the weight. For the neuron, multiply by the weight, not by h1."], [g.d_y, "Multiply by the weight on the connection."]], hint: "The weight between h1 and the prediction, times the blame on the prediction." },
    { name: "d_h2", ask: "How much blame is handed back to h2?", want: g.d_h2, how: `${show(g.d_y)} times ${n(P.v2)}`, slips: [[g.d_v2, "That is the blame on the weight. For the neuron, multiply by the weight, not by h2."], [g.d_y, "Multiply by the weight on the connection."]], hint: "The weight between h2 and the prediction, times the blame on the prediction." },
    { name: "d_w11", ask: "What is the blame on the weight from rain to h1?", want: g.d_w11, how: f.z1 > 0 ? `h1 was on, so all ${show(g.d_h1)} passes the bend. Times what the weight carried, ${f.x1}` : "h1 was off, so no blame passes the bend", ...dial(f.z1 > 0, "h1", [[g.d_h1, "Multiply by what the weight carried, the rain."], [g.d_h1 * P.w11, "You used the weight's own value. Use what it carried, the rain."], [g.d_h1 * f.x2, "That is the weight from head start. This one carries the rain."]], "What the weight carried, the rain, times the blame that came through h1.") },
    { name: "d_w22", ask: "What is the blame on the weight from head start to h2?", want: g.d_w22, how: f.z2 > 0 ? `h2 was on, so all ${show(g.d_h2)} passes the bend. Times what the weight carried, ${f.x2}` : "h2 was off, so no blame passes the bend", ...dial(f.z2 > 0, "h2", [[g.d_h2, "Multiply by what the weight carried, the head start."], [g.d_h2 * P.w22, "You used the weight's own value. Use what it carried, the head start."], [g.d_h2 * f.x1, "That is the weight from rain. This one carries the head start."]], "What the weight carried, the head start, times the blame that came through h2.") },
    { name: "d_b1", ask: "Last one: the blame on h1's bias?", want: g.d_b1, how: f.z1 > 0 ? "a bias is added straight in, so it takes the blame on the sum as it is" : "h1 was off, so no blame passes the bend", ...dial(f.z1 > 0, "h1", [[g.d_w11, "That is the weight from rain. A bias carries no input, so there is nothing to multiply by."]], "A bias is added as it is. It takes all the blame that came through h1.") },
  ];
  return part === "back" ? back : [...fwd, ...back];
}

function scene(s) {
  const val = { x1: s.f.x1, x2: s.f.x2, t: s.f.t };
  const blame = {};
  if (s.part === "back") Object.assign(val, s.f);
  s.qs.slice(0, s.at).forEach((q) => (q.name.startsWith("d_") ? (blame[q.name] = q.want) : (val[q.name] = q.want)));
  if (val.y != null) val.loss = s.f.loss;
  const now = s.qs[s.at];
  return picture(s.P, val, blame, new Set(now ? [now.name.replace("d_", "")] : []));
}

function frame(s, caption) {
  const rec = new Recorder(() => scene(s));
  const q = s.qs[s.at];
  const ask = q ? `<strong>${q.ask}</strong>` : `<strong>Finished: ${s.first} of ${s.qs.length} right at the first try.</strong> ${s.first === s.qs.length ? "Take a new network, and try one with a silent neuron." : "Take a new network and beat it."}`;
  rec.snap(`${caption ? `${caption} ` : ""}${ask}`, { panels: [{ label: "question", value: `${Math.min(s.at + 1, s.qs.length)} of ${s.qs.length}` }, { label: "right first time", value: s.first }] });
  return rec.frames;
}

export default {
  title: "Backpropagation drill",
  size: SIZE,
  layout: "wide",
  legend: [["active", "the question"], ["compare", "blame found so far"]],
  fields: [
    { name: "level", label: "Network", type: "select", value: "on", options: [{ value: "on", label: "Both hidden neurons on" }, { value: "off", label: "One hidden neuron silent" }] },
    { name: "part", label: "Questions", type: "select", value: "back", options: [{ value: "back", label: "Backward only" }, { value: "all", label: "Forward and backward" }] },
    { name: "answer", label: "Your answer", type: "number", value: "", action: "check" },
  ],
  actions: [{ id: "check", label: "Check", primary: true }, { id: "tell", label: "Show me" }, { id: "new", label: "New network" }, { id: "reset", label: "Start over" }],
  setup(params) {
    const seed = 1;
    const p = problem(seed, params.level);
    const s = { ...p, seed, level: params.level, part: params.part, qs: questions(p, params.part), at: 0, first: 0, missed: false };
    return { state: s, frames: frame(s, params.part === "back" ? "The forward pass is done. Every weight is on its line and every value in its circle." : "Work it out on paper, then type each number.") };
  },
  act(id, s, params) {
    if (id === "new") {
      s.seed += 1;
      const p = problem(s.seed, s.level);
      Object.assign(s, p, { qs: questions(p, s.part), at: 0, first: 0, missed: false });
      const out = frame(s, "A new network.");
      out.set = { answer: "" };
      return out;
    }
    const q = s.qs[s.at];
    if (!q) return frame(s, "");
    const next = (text) => {
      s.at += 1;
      s.missed = false;
      const out = frame(s, text);
      out.set = { answer: "" };
      return out;
    };
    if (id === "tell") return next(`It is ${show(q.want)}: ${q.how}.`);
    if (String(params.answer).trim() === "") throw inputError("Type a number first, then press Check or Enter.");
    const got = Number(params.answer);
    if (close(got, q.want)) {
      if (!s.missed) s.first += 1;
      return next(`Yes, ${show(q.want)}: ${q.how}.`);
    }
    s.missed = true;
    const slip = q.slips.find(([v]) => close(v, got));
    return frame(s, slip ? `Not quite. ${slip[1]}` : close(-got, q.want) ? "Right size, wrong sign. Check the signs of what you multiplied." : `Not yet. ${q.hint}`);
  },
};
