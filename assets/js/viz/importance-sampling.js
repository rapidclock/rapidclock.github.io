// Importance sampling on one axis. The target is a standard bell curve and the
// question concerns a region out in its tail. Samples are drawn from a
// proposal you can move and widen; each is drawn as a stick whose height is
// its weight (target height / proposal height).
import { plot, rng } from "./engine.js";
import { fmt, linspace } from "./ml-common.js";
import { areaUnder, bellCdf, bellPdf, big, curve, pct, quantile, sd } from "./mc-common.js";

const N = 400;
const REPEATS = 200;
const LO = -5;
const HI = 9;
const QUESTIONS = {
  tail: { label: "Chance of exceeding 3", f: (x) => (x > 3 ? 1 : 0), truth: 1 - bellCdf(3), show: (v) => (v === 0 ? "0" : v.toExponential(2)) },
  square: { label: "Average of x squared", f: (x) => x * x, truth: 1, show: (v) => fmt(v, 3) },
};

function run(q, centre, width, r) {
  const xs = [];
  const ws = [];
  let total = 0;
  for (let i = 0; i < N; i++) {
    const x = r.normal(centre, width);
    const w = bellPdf(x) / bellPdf(x, centre, width);
    xs.push(x);
    ws.push(w);
    total += q.f(x) * w;
  }
  return { xs, ws, estimate: total / N };
}

function draw(state, stage) {
  const { q, centre, width, one } = state;
  const scene = [];
  const top = Math.max(0.42, bellPdf(0, 0, width) * 1.05);
  const P = plot({ id: "d", x: 50, y: 26, w: 540, h: 130, xDomain: [LO, HI], yDomain: [0, top], xTicks: [], yTicks: [] });
  const xs = linspace(LO, HI, 200);
  scene.push(...P.prims);
  if (q === QUESTIONS.tail) scene.push(...areaUnder("region", linspace(3, HI, 60).map((x) => [x, bellPdf(x)]), P, "warn", 0, { opacity: 0.9 }), { k: "edge", id: "thr", x1: P.sx(3), y1: 26, x2: P.sx(3), y2: 156, dashed: true, state: "warn" }, { k: "text", id: "thrl", x: P.sx(3) + 8, y: 138, text: "the region asked about", size: 11, state: "warn", anchor: "start" });
  scene.push(curve("p", xs.map((x) => [x, bellPdf(x)]), P, "path"), curve("q", xs.map((x) => [x, Math.min(top, bellPdf(x, centre, width))]), P, "compare", { dashed: true }));
  scene.push({ k: "text", id: "pl", x: P.sx(-1.3), y: P.sy(0.36), text: "target", size: 11, state: "path", anchor: "end" }, { k: "text", id: "ql", x: P.sx(centre), y: P.sy(Math.min(top, bellPdf(centre, centre, width))) - 8, text: "proposal", size: 11, state: "compare" });
  const B = plot({ id: "w", x: 50, y: 186, w: 540, h: 110, xDomain: [LO, HI], yDomain: [0, 1], xTicks: [-4, -2, 0, 2, 4, 6, 8], yTicks: [] });
  scene.push(...B.prims, { k: "text", id: "wl", x: 50, y: 178, text: stage ? "each sample, drawn as tall as its weight (tallest = 1)" : "samples will be drawn from the proposal", size: 11, variant: "muted", anchor: "start" });
  if (stage) {
    const wmax = Math.max(...one.ws);
    one.xs.forEach((x, i) => {
      if (x < LO || x > HI) return;
      const counts = q.f(x) !== 0;
      scene.push({ k: "edge", id: `s${i}`, x1: B.sx(x), y1: 296, x2: B.sx(x), y2: B.sy(Math.max(0.015, one.ws[i] / wmax)), state: q === QUESTIONS.tail ? (counts ? "done" : "muted") : "done", opacity: 0.75 });
    });
  }
  return scene;
}

export default {
  title: "Sample where it matters, then reweight",
  size: [620, 322],
  layout: "wide",
  legend: [["path", "target"], ["compare", "proposal"], ["warn", "region of interest"], ["done", "samples that count"]],
  code: ["x = draw from proposal q", "w = p(x) / q(x)", "estimate = mean(f(x) × w)", "check: spread, weights"],
  fields: [
    { name: "question", label: "Question", type: "select", value: "tail", options: Object.entries(QUESTIONS).map(([value, q]) => ({ value, label: q.label })) },
    { name: "centre", label: "Proposal centre", type: "range", min: 0, max: 6, step: 0.25, value: 0, format: (v) => fmt(Number(v), 2) },
    { name: "width", label: "Proposal width", type: "range", min: 0.5, max: 2.5, step: 0.1, value: 1, format: (v) => fmt(Number(v), 1) },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "new", label: "Sample again", primary: true }],
  runLabel: "Use this seed",
  setup(params) {
    const q = QUESTIONS[params.question] || QUESTIONS.tail;
    const centre = Number(params.centre) || 0;
    const width = Math.max(0.5, Number(params.width) || 1);
    const r = rng(Number(params.seed) || 1);
    const one = run(q, centre, width, r);
    const repeats = Array.from({ length: REPEATS }, () => run(q, centre, width, r).estimate);
    const state = { q, centre, width, one };
    const hits = one.xs.filter((x) => q.f(x) !== 0).length;
    const sumW = one.ws.reduce((a, b) => a + b, 0);
    const ess = sumW ** 2 / one.ws.reduce((a, b) => a + b * b, 0);
    const spread = sd(repeats);
    const rel = spread / q.truth;
    const typical = quantile(repeats, 0.5) / q.truth; // what the middle one of the 200 runs reports, as a share of the truth
    const panels = [
      { label: "this run's estimate", value: q.show(one.estimate), state: "active" },
      { label: "true value", value: q.show(q.truth), state: "path" },
      { label: `scatter over ${REPEATS} runs, as a share of the truth`, value: pct(rel, 0), state: rel > 0.5 ? "warn" : "done" },
      { label: "largest weight ÷ all weights", value: pct(Math.max(...one.ws) / sumW, 1) },
      { label: "effective sample size", value: `${big(ess)} of ${N}` },
    ];
    const plainish = centre === 0 && Math.abs(width - 1) < 1e-9;
    let verdict;
    if (q === QUESTIONS.tail) {
      verdict = plainish
        ? `The proposal is the target itself, so this is plain sampling and every weight is 1. Of ${N} samples, ${hits} landed in the region. The estimate rests on ${hits === 1 ? "that one sample" : hits === 0 ? "nothing" : "those few"}, and it scatters by ${pct(rel, 0)} of the true value from run to run.`
        : typical < 0.5
        ? `${hits} of ${N} samples landed in the region${hits > N / 2 ? ", but hardly any near its edge, where the event is most likely" : ""}. More than half of the ${REPEATS} runs report less than half of the true value. When such runs agree, they agree on a wrong answer.`
        : `${hits} of ${N} samples landed in the region, where plain sampling would get about ${fmt(N * q.truth, 1)}. Each counts for only a small weight, because the proposal produces such values far more often than the target does. The estimate scatters by ${pct(rel, 0)} of the true value from run to run${rel < 0.2 ? ", where plain sampling scatters by well over 100%" : ""}.`;
    } else {
      verdict = typical < 0.9
        ? `The proposal is ${centre > 0 ? "aimed away from" : "narrower than"} the target. It almost never produces the values of x that contribute most to the average, and the rare one it does produce carries an enormous weight. Run to run, the estimate scatters by ${pct(rel, 0)}, and most runs come out too low.`
        : `The proposal reaches all the values that matter. The largest weight is ${pct(Math.max(...one.ws) / sumW, 1)} of the total, and the estimate scatters by ${pct(rel, 0)} of the true value.`;
    }
    return {
      state,
      frames: [
        { scene: draw(state, 0), caption: q === QUESTIONS.tail ? "The solid curve is the distribution you care about. The shaded sliver is the event whose probability you want: about 1 in 740. The dashed curve is the proposal the samples will actually come from. Move its centre to the right to aim it at the sliver." : "The question now is the average of x², which is 1 for this bell curve. Most of that average comes from the shoulders and tails, where x² is large. The dashed proposal should cover them.", line: 1, panels: panels.slice(1, 2) },
        { scene: draw(state, 1), caption: verdict, line: 3, panels },
      ],
    };
  },
  act(id, state, params, options) {
    const seed = (Number(params.seed) || 1) + 1;
    const { frames } = this.setup({ ...params, seed });
    return Object.assign(frames, { set: { seed }, startAt: options.frame });
  },
};
