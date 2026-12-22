// The bootstrap in three rows: the sample you have, one resample drawn from it
// with replacement, and the pile of statistics from all resamples so far.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { big, histogram, marker, quantile, sd } from "./mc-common.js";

const N = 30;
const LO = 0;
const HI = 900;
const STATS = {
  mean: { label: "Mean", f: (xs) => xs.reduce((a, b) => a + b, 0) / xs.length },
  median: { label: "Median", f: (xs) => quantile(xs, 0.5) },
  p90: { label: "90th percentile", f: (xs) => quantile(xs, 0.9) },
  max: { label: "Maximum", f: (xs) => Math.max(...xs) },
};
const X0 = 60;
const W = 520;

function makeSample(seed) {
  const r = rng(seed * 7 + 3);
  return Array.from({ length: N }, () => Math.min(HI - 20, 180 * Math.exp(0.6 * r.normal()))).sort((a, b) => a - b);
}

// Stack dots that fall in the same narrow bin so that repeats are visible.
function stacked(id, values, sx, baseY, state, extra = {}) {
  const seen = new Map();
  return values.map((v, i) => {
    const bin = Math.round(sx(v) / 9);
    const k = seen.get(bin) || 0;
    seen.set(bin, k + 1);
    return { k: "dot", id: `${id}${i}`, x: bin * 9, y: baseY - k * 9, r: 4, state, ...extra };
  });
}

function draw(state, picks) {
  const { sample, stat } = state;
  const scene = [];
  const A = plot({ id: "a", x: X0, y: 28, w: W, h: 44, xDomain: [LO, HI], yDomain: [0, 1], xTicks: [], yTicks: [] });
  scene.push(...A.prims, { k: "text", id: "al", x: X0, y: 18, text: `the sample: ${N} response times, in milliseconds`, size: 11, variant: "muted", anchor: "start" });
  const counts = Array(N).fill(0);
  if (picks) picks.forEach((i) => counts[i]++);
  sample.forEach((v, i) => scene.push({ k: "dot", id: `s${i}`, x: A.sx(v), y: 64, r: 4, state: picks ? (counts[i] ? "path" : "ghost") : "path" }));
  const s0 = stat.f(sample);
  scene.push({ k: "edge", id: "stat0", x1: A.sx(s0), y1: 40, x2: A.sx(s0), y2: 72, state: "active", width: 2 });
  const B = plot({ id: "b", x: X0, y: 104, w: W, h: 60, xDomain: [LO, HI], yDomain: [0, 1], xTicks: [], yTicks: [] });
  scene.push(...B.prims, { k: "text", id: "bl", x: X0, y: 96, text: "one resample: 30 draws from the sample, with repeats", size: 11, variant: "muted", anchor: "start" });
  if (picks) {
    const values = picks.map((i) => sample[i]).sort((a, b) => a - b);
    scene.push(...stacked("r", values, B.sx, 156, "new"));
    const sv = stat.f(values);
    scene.push({ k: "edge", id: "rv", x1: B.sx(sv), y1: 112, x2: B.sx(sv), y2: 164, state: "compare", width: 2 });
  }
  const C = plot({ id: "c", x: X0, y: 200, w: W, h: 100, xDomain: [LO, HI], yDomain: [0, 1], xTicks: [0, 300, 600, 900], yTicks: [] });
  scene.push(...C.prims, { k: "text", id: "cl", x: X0, y: 192, text: `the ${stat.label.toLowerCase()} of every resample so far`, size: 11, variant: "muted", anchor: "start" });
  if (state.values.length) {
    const h = histogram("h", state.values, C, { lo: LO, hi: HI, bins: 90, state: "compare", density: false });
    const top = Math.max(1, h.max);
    h.prims.forEach((p) => {
      const frac = (C.sy(0) - p.y) / (C.sy(0) - C.sy(1)); // undo the unit scale, then rescale to the tallest bar
      const height = (frac / top) * 96;
      p.y = 300 - height;
      p.h = height;
    });
    scene.push(...h.prims);
  }
  if (state.values.length >= 200) {
    scene.push(...marker("lo", quantile(state.values, 0.025), C, 214, 300, "2.5%", "path"));
    scene.push(...marker("hi", quantile(state.values, 0.975), C, 214, 300, "97.5%", "path"));
  }
  scene.push({ k: "edge", id: "c0", x1: C.sx(s0), y1: 204, x2: C.sx(s0), y2: 300, state: "active", width: 2 });
  return scene;
}

function panels(state, picks) {
  const { values, stat, sample } = state;
  const out = [
    { label: `${stat.label.toLowerCase()} of the sample`, value: `${fmt(stat.f(sample), 0)} ms`, state: "active" },
    { label: "resamples", value: big(values.length) },
  ];
  if (picks) out.push({ label: "sample values left out of this resample", value: `${N - new Set(picks).size} of ${N}` });
  if (values.length >= 200) {
    out.push({ label: "bootstrap standard error", value: `${fmt(sd(values), 0)} ms`, state: "compare" });
    out.push({ label: "95% interval", value: `${fmt(quantile(values, 0.025), 0)} to ${fmt(quantile(values, 0.975), 0)} ms`, state: "path" });
  }
  return out;
}

function resample(state) {
  const picks = Array.from({ length: N }, () => state.r.int(0, N - 1));
  state.values.push(state.stat.f(picks.map((i) => state.sample[i])));
  return picks;
}

export default {
  title: "Resampling the sample",
  size: [620, 326],
  layout: "wide",
  legend: [["path", "the sample"], ["new", "one resample"], ["active", "the sample's statistic"], ["compare", "resampled statistics"]],
  code: ["resample = n draws from sample", "  (with replacement)", "record statistic(resample)", "repeat; read off the spread"],
  fields: [
    { name: "stat", label: "Statistic", type: "select", value: "median", options: Object.entries(STATS).map(([value, s]) => ({ value, label: s.label })) },
    { name: "seed", label: "Sample", type: "number", value: 1 },
  ],
  actions: [{ id: "r1", label: "Resample once", primary: true }, { id: "r2000", label: "Resample 2,000 times" }],
  runLabel: "Clear",
  setup(params) {
    const stat = STATS[params.stat] || STATS.median;
    const seed = Number(params.seed) || 1;
    const state = { stat, sample: makeSample(seed), r: rng(seed + 100), values: [] };
    return { state, frames: [{ scene: draw(state, null), caption: `Thirty measured response times. The amber line marks their ${stat.label.toLowerCase()}, ${fmt(stat.f(state.sample), 0)} ms. How much would that number change if you measured thirty other requests? You cannot measure again. You can resample.`, line: 1, panels: panels(state, null) }] };
  },
  act(id, state) {
    if (id === "r1") {
      const picks = resample(state);
      const left = N - new Set(picks).size;
      const v = state.values[state.values.length - 1];
      return [{ scene: draw(state, picks), caption: `One resample: 30 values drawn from the sample with replacement. Some of the original values were picked twice or more (stacked dots) and ${left} were not picked at all (faded above). Its ${state.stat.label.toLowerCase()} is ${fmt(v, 0)} ms, added to the bottom row.`, line: 3, panels: panels(state, picks) }];
    }
    if (id === "r2000") {
      const frames = [];
      for (const part of [200, 600, 1200]) {
        let picks;
        for (let i = 0; i < part; i++) picks = resample(state);
        const isMax = state.stat === STATS.max;
        frames.push({ scene: draw(state, picks), caption: isMax
          ? `${big(state.values.length)} resamples. The pile is a few spikes: a resample's maximum can only be one of the sample's own largest values, and about 63% of resamples contain the very largest. The bootstrap cannot imagine a response slower than the slowest one it was shown.`
          : `${big(state.values.length)} resamples. The spread of the pile estimates how much the ${state.stat.label.toLowerCase()} would vary across fresh samples. The middle 95% of the pile, between the dashed lines, is the bootstrap confidence interval.`, line: 4, panels: panels(state, picks) });
      }
      return frames;
    }
    return null;
  },
};
