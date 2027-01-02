// Spread. Averages mode: 3,000 averages of n draws, drawn as a histogram that
// tightens like 1 / sqrt(n) and becomes a bell whatever the source looks
// like. Bell mode: a normal curve with a movable centre and spread, and the
// share of it within k spreads.
import { Recorder, plot, rng } from "./engine.js";
import { fmt, linspace, mean, num } from "./ml-common.js";

const SOURCES = {
  die: { label: "A die roll (1 to 6)", lo: 1, hi: 6, step: 1, draw: (r) => r.int(1, 6), mean: 3.5, sd: Math.sqrt(35 / 12), fits: 5 },
  quiz: { label: "A question, right 72% of the time", lo: 0, hi: 1, step: 1, draw: (r) => (r.uniform(0, 1) < 0.72 ? 1 : 0), mean: 0.72, sd: Math.sqrt(0.72 * 0.28), fits: 20 },
  lopsided: { label: "Lopsided: mostly small, a few huge", lo: 0, hi: 6, step: 0, draw: (r) => Math.min(20, -Math.log(1 - r.uniform(0, 1))), mean: 1, sd: 1, fits: 80 },
};
const RUNS = 3000;
const bell = (x, m, s) => Math.exp(-((x - m) ** 2) / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI));

function averages(params) {
  const src = SOURCES[params.source] || SOURCES.die;
  const n = Math.round(num(params.n, 1, 1, 100));
  const r = rng(7);
  const avgs = Array.from({ length: RUNS }, () => {
    let s = 0;
    for (let i = 0; i < n; i++) s += src.draw(r);
    return s / n;
  });
  const m = mean(avgs);
  const sd = Math.sqrt(mean(avgs.map((a) => (a - m) ** 2)));
  // Averages of whole numbers land on multiples of 1/n: make each bin hold
  // the same number of them, or the histogram gets false gaps.
  const span = src.hi - src.lo;
  const unit = src.step / n;
  const width = unit ? unit * Math.max(1, Math.ceil(span / 60 / unit)) : span / 60;
  const start = src.lo - (unit ? unit / 2 : 0);
  const bins = Array(Math.ceil((src.hi + unit / 2 - start) / width - 1e-9)).fill(0);
  avgs.forEach((a) => {
    const k = Math.floor((a - start) / width + 1e-9);
    if (k >= 0 && k < bins.length) bins[k]++;
  });
  const density = bins.map((c) => c / RUNS / width);
  const top = Math.max(...density) * 1.15;
  const P = plot({ x: 50, y: 24, w: 520, h: 210, xDomain: [start, start + bins.length * width], yDomain: [0, top], yTicks: [], xTicks: linspace(src.lo, src.hi, span === 1 ? 5 : span + 1), xLabel: n === 1 ? "one draw" : `average of ${n} draws` });
  const se = src.sd / Math.sqrt(n);
  const rec = new Recorder(() => {
    const scene = [...P.prims];
    const bw = P.sx(start + width) - P.sx(start);
    density.forEach((d, i) => {
      if (d > 0) scene.push({ k: "box", id: `b${i}`, x: P.sx(start + i * width) + bw * 0.06, y: P.sy(d), w: bw * 0.88, h: P.sy(0) - P.sy(d), state: "path" });
    });
    if (n >= 5) scene.push({ k: "path", id: "bell", points: linspace(src.lo, src.hi, 160).map((x) => [P.sx(x), P.sy(Math.min(top, bell(x, src.mean, se)))]), state: "compare", width: 2.5 });
    scene.push({ k: "edge", id: "mean", x1: P.sx(src.mean), y1: 24, x2: P.sx(src.mean), y2: 234, dashed: true, state: "active" });
    scene.push({ k: "path", id: "sd", points: [[P.sx(Math.max(src.lo, src.mean - se)), 34], [P.sx(Math.min(src.hi, src.mean + se)), 34]], state: "active", width: 5 });
    return scene;
  });
  rec.snap(
    n === 1
      ? "3,000 single draws. The amber line is the mean and the thick bar reaches one spread to each side. This is the shape of the source itself. Now raise n."
      : `Each of the 3,000 values here is the average of ${n} draws. They still centre on ${fmt(src.mean)}, but the highs and lows inside each average cancel, so the spread is down from ${fmt(src.sd)} to ${fmt(sd, 3)}. The rule says ${fmt(src.sd)} / √${n} = ${fmt(se, 3)}.${n < 5 ? "" : n < src.fits ? " The rose line is the bell curve with this centre and spread. The bars do not fit it yet." : " The rose line is the bell curve with this centre and spread, and the bars fit it, although the source looks nothing like a bell."}`,
    { line: n === 1 ? 1 : 2, panels: [{ label: "measured spread", value: fmt(sd, 3), state: "active" }, { label: "spread of one / √n", value: fmt(se, 3) }] },
  );
  return rec.frames;
}

function bellMode(params) {
  const m = num(params.m, 0, -3, 3);
  const s = num(params.s, 1, 0.4, 3);
  const k = num(params.k, 1, 0.5, 3);
  const share = (() => {
    // Area under the standard bell between -k and k, by adding thin slices.
    const N = 600;
    let a = 0;
    for (let i = 0; i < N; i++) a += bell(-k + ((i + 0.5) * 2 * k) / N, 0, 1) * ((2 * k) / N);
    return a;
  })();
  const P = plot({ x: 50, y: 24, w: 520, h: 210, xDomain: [-6, 6], yDomain: [0, 1.05], xTicks: [-6, -4, -2, 0, 2, 4, 6], yTicks: [0, 0.5, 1], xLabel: "value", yLabel: "density" });
  const rec = new Recorder(() => {
    const lo = Math.max(-6, m - k * s);
    const hi = Math.min(6, m + k * s);
    const inside = linspace(lo, hi, 80).map((x) => [P.sx(x), P.sy(bell(x, m, s))]);
    return [
      ...P.prims,
      { k: "path", id: "area", points: [[P.sx(lo), P.sy(0)], ...inside, [P.sx(hi), P.sy(0)]], closed: true, fill: true, state: "done", width: 1 },
      { k: "path", id: "curve", points: linspace(-6, 6, 160).map((x) => [P.sx(x), P.sy(bell(x, m, s))]), state: "path", width: 2.5 },
      { k: "edge", id: "mean", x1: P.sx(m), y1: P.sy(bell(m, m, s)), x2: P.sx(m), y2: P.sy(0), dashed: true, state: "active" },
      { k: "text", id: "share", x: 470, y: 60, text: `${fmt(share * 100, 1)}% inside`, size: 17, variant: "mono", state: "done" },
    ];
  });
  rec.snap(`Centre ${fmt(m, 1)}, spread ${fmt(s, 1)}. The shaded part lies within ${fmt(k, 1)} spreads of the centre and holds ${fmt(share * 100, 1)}% of all values. Slide the centre or the spread: the curve moves and widens, and that percentage does not change.`, { line: 1, panels: [{ label: `within ${fmt(k, 1)} spreads`, value: `${fmt(share * 100, 1)}%`, state: "done" }] });
  return rec.frames;
}

export default {
  title: "Averages, spread and the bell curve",
  size: [620, 290],
  layout: "wide",
  legend: false,
  code: { averages: ["spread of one draw", "spread of an average = spread / √n"], bell: ["share inside depends only on k"] },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "averages", options: [{ value: "averages", label: "Averages of n draws" }, { value: "bell", label: "The bell curve" }] },
    { name: "source", label: "Draw from", type: "select", value: "die", when: { mode: "averages" }, options: Object.entries(SOURCES).map(([value, s]) => ({ value, label: s.label })) },
    { name: "n", label: "n", type: "range", min: 1, max: 100, step: 1, value: 1, live: true, when: { mode: "averages" } },
    { name: "m", label: "centre", type: "range", min: -3, max: 3, step: 0.1, value: 0, live: true, when: { mode: "bell" } },
    { name: "s", label: "spread", type: "range", min: 0.4, max: 3, step: 0.1, value: 1, live: true, when: { mode: "bell" } },
    { name: "k", label: "shade within k spreads", type: "range", min: 0.5, max: 3, step: 0.1, value: 1, live: true, when: { mode: "bell" } },
  ],
  setup(params) {
    const key = params.mode === "bell" ? "bell" : "averages";
    const frames = key === "bell" ? bellMode(params) : averages(params);
    frames.forEach((f) => (f.code = key));
    return { state: null, frames };
  },
};
