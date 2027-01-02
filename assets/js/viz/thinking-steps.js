// Right answers by the number of steps, for four ways of writing the reply, for /ai/capstone/thinking/.
// Every dot is the chat model of Stage 5 fine-tuned by thinking.py teach, one per seed, read by
// scripts/make_capstone_data.py (command "thinking") from the score files that teach wrote.
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).thinking;
const TOP = 56; // the zoom buttons sit over the top right corner
const FORMS = [
  ["working", "the working, then the answer"],
  ["answer", "the answer at once"],
  ["dots", "dots, then the answer"],
  ["after", "the answer, then the working"],
];
const KINDS = [
  ["sums", "sums: a count that changes"],
  ["swaps", "swaps: who has the toy?"],
];
const STEPS = [1, 2, 3, 4, 5, 6, 7, 8];
const TAUGHT = 4;
const runs = (form) => Object.keys(DATA).filter((k) => new RegExp(`^${form}-s\\d+-score$`).test(k)).sort().map((k) => DATA[k]);
const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
const W = 300;
const H = 300;
const PANELS = [{ x: 64, y: TOP + 40 }, { x: 432, y: TOP + 40 }];

function panel(i, [kind, title], form, lit) {
  const { x, y } = PANELS[i];
  const sx = (s) => x + ((s - 1) / (STEPS.length - 1)) * W;
  const sy = (v) => y + H - (v / 100) * H;
  const out = [label(`t${i}`, x, y - 16, title, { anchor: "start", size: 13, variant: lit ? null : "muted" })];
  out.push({ k: "box", id: `band${i}`, x: sx(1) - 12, y, w: sx(TAUGHT) - sx(1) + 24, h: H, state: "ghost" });
  out.push(label(`bl${i}`, (sx(1) + sx(TAUGHT)) / 2, y + 14, "taught", { size: 11, variant: "muted" }));
  out.push({ k: "edge", id: `xa${i}`, x1: x - 12, y1: y + H, x2: x + W + 12, y2: y + H, state: "muted" });
  out.push({ k: "edge", id: `ya${i}`, x1: x - 12, y1: y, x2: x - 12, y2: y + H, state: "muted" });
  [0, 50, 100].forEach((v) => out.push(label(`y${i}-${v}`, x - 18, sy(v) + 4, `${v}%`, { anchor: "end", size: 11, variant: "muted" })));
  STEPS.forEach((s) => out.push(label(`x${i}-${s}`, sx(s), y + H + 18, String(s), { size: 11, variant: "muted" })));
  out.push(label(`xl${i}`, x + W / 2, y + H + 38, "steps in the problem", { size: 11, variant: "muted" }));
  if (kind === "swaps") out.push({ k: "edge", id: `guess${i}`, x1: x - 12, y1: sy(20), x2: x + W + 12, y2: sy(20), dashed: true, state: lit ? "active" : "muted" });
  for (const [f] of FORMS) {
    const rs = runs(f);
    if (!rs.length) continue;
    const mine = f === form;
    const points = STEPS.map((s) => [sx(s), sy(mean(rs.map((r) => r[kind][s])))]);
    out.push({ k: "path", id: `p${i}-${f}`, points, state: !lit ? "muted" : mine ? "active" : "muted", width: mine ? 3 : 1.5 });
    if (mine) {
      rs.forEach((r, j) => STEPS.forEach((s) => out.push({ k: "dot", id: `d${i}-${j}-${s}`, x: sx(s) + (j - (rs.length - 1) / 2) * 5, y: sy(r[kind][s]), r: 3.5, state: lit ? "active" : "ghost" })));
    }
  }
  return out;
}

function span(form, kind, steps) {
  const values = runs(form).map((r) => r[kind][steps]);
  const lo = Math.min(...values);
  const hi = Math.max(...values);
  return lo === hi ? `${lo}%` : `${lo}% to ${hi}%`;
}

const STORY = {
  working: (n) => [
    `The model writes every step, then the answer. At four steps, the most it was taught, it is right on ${span("working", "sums", 4)} of the sums and ${span("working", "swaps", 4)} of the swaps.`,
    `Past four it falls apart: with five steps, ${span("working", "sums", 5)} of the sums are right and ${span("working", "swaps", 5)} of the swaps. It writes four steps, the most it ever saw, and answers. ${n} seeds.`,
  ],
  answer: (n) => [
    `The answer at once, as the chat model of Stage 5 would give it. Sums: ${span("answer", "sums", 1)} right with one step, ${span("answer", "sums", 4)} with four. Part of a sum can be estimated.`,
    `Swaps cannot be estimated, and they fall towards one child in five, the dashed line: ${span("answer", "swaps", 1)} right with one swap, ${span("answer", "swaps", 4)} with four, ${span("answer", "swaps", 8)} with eight. ${n} seeds.`,
  ],
  dots: (n) => [
    `As many tokens of dots as the working had, then the answer: the same extra passes through the model, with nothing in them. On the sums they do not help: ${span("dots", "sums", 3)} right with three steps, against ${span("answer", "sums", 3)} for the answer at once.`,
    `On two and three swaps they do: ${span("dots", "swaps", 2)} and ${span("dots", "swaps", 3)}, against ${span("answer", "swaps", 2)} and ${span("answer", "swaps", 3)}. The extra passes can be put to some use. They never do what the working does. ${n} seeds.`,
  ],
  after: (n) => [
    `The answer first, then the working: the same words in training as the working form, but the answer cannot use them. On the sums it is the answer at once again: ${span("after", "sums", 3)} right with three steps.`,
    `On two and three swaps it helps a little: ${span("after", "swaps", 2)} and ${span("after", "swaps", 3)}. Some of what the working taught reached the answer before it. What makes the working work is having it in front of the answer. ${n} seeds.`,
  ],
};

export default {
  title: "Right answers, by the number of steps",
  size: [800, 470],
  layout: "wide",
  legend: [["active", "this form: line of the mean, one dot per seed"], ["muted", "the other forms"], ["ghost", "not looked at yet"]],
  fields: [{ name: "form", label: "Reply", type: "select", value: FORMS[0][0], options: FORMS.filter(([f]) => runs(f).length).map(([value, text]) => ({ value, label: text })) }],
  runLabel: "Show",
  setup(params) {
    const form = runs(params.form).length ? params.form : FORMS[0][0];
    const story = STORY[form](runs(form).length);
    const rec = new Recorder(({ part }) => KINDS.flatMap((kind, i) => panel(i, kind, form, part > i)));
    rec.snap(`Tested on 1,600 fresh problems, with one to eight steps. It was taught one to four, the band. Choose a form of the reply and follow it on both kinds of problem.`, { part: 0 });
    rec.snap(story[0], { part: 1 });
    rec.snap(story[1], { part: 2 });
    return { frames: rec.frames };
  },
};
