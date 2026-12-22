// Many independent runs of the same Monte Carlo estimate, drawn as running
// averages. The funnel is the error bar predicted from the spread of single
// outcomes; the sideways histogram is where the runs actually ended.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { bellPdf, big, curve, pct, sd } from "./mc-common.js";

const N = 10000;
const RUNS = 200;
const DRAWN = 40;
const QUANTITIES = {
  dice: {
    label: "Chance two dice total 10 or more",
    truth: 1 / 6,
    sigma: Math.sqrt((1 / 6) * (5 / 6)),
    draw: (r) => (r.int(1, 6) + r.int(1, 6) >= 10 ? 1 : 0),
    digits: 3,
    note: "Each outcome is a 0 or a 1.",
  },
  latency: {
    label: "Mean response time (lopsided)",
    truth: 0.3 * Math.exp(0.32),
    sigma: 0.3 * Math.exp(0.32) * Math.sqrt(Math.exp(0.64) - 1),
    draw: (r) => Math.exp(Math.log(0.3) + 0.8 * r.normal()),
    digits: 3,
    note: "Single outcomes are lopsided, with a long right tail. Their average is not.",
  },
  heavy: {
    label: "Mean upload size (heavy tail)",
    truth: 3,
    sigma: null, // the true spread is infinite
    draw: (r) => (1 - r.next()) ** (-1 / 1.5),
    digits: 2,
    note: "A few outcomes are enormous, and the true spread of single outcomes is infinite.",
  },
};

// Checkpoints evenly spaced on a log axis from 100 to N.
const MARKS = Array.from({ length: 41 }, (_, i) => Math.round(10 ** (2 + i / 20)));

function simulate(q, seed) {
  const r = rng(seed);
  const runs = [];
  for (let k = 0; k < RUNS; k++) {
    let sum = 0;
    let sq = 0;
    let m = 0;
    const path = [];
    for (let i = 1; i <= N; i++) {
      const v = q.draw(r);
      sum += v;
      sq += v * v;
      if (i === MARKS[m]) {
        path.push([Math.log10(i), sum / i]);
        m++;
      }
    }
    const mean = sum / N;
    const s = Math.sqrt(Math.max(0, (sq - N * mean * mean) / (N - 1)));
    const se = s / Math.sqrt(N);
    runs.push({ path, mean, s, se, covers: Math.abs(mean - q.truth) <= 1.96 * se });
  }
  return runs;
}

function draw(state, stage) {
  const { q, runs } = state;
  const typical = q.sigma ?? runs.map((r) => r.s).sort((a, b) => a - b)[RUNS / 2];
  const half = 0.3 * typical;
  const lo = q.truth - half;
  const hi = q.truth + half;
  const clip = (v) => Math.max(lo, Math.min(hi, v));
  const L = plot({ id: "fan", x: 62, y: 28, w: 330, h: 250, xDomain: [2, 4], yDomain: [lo, hi], xTicks: [2, 3, 4], yTicks: [], xLabel: "samples so far", format: (v) => ({ 2: "100", 3: "1,000", 4: "10,000" })[v] ?? "" });
  const scene = [...L.prims];
  [lo, q.truth, hi].forEach((v, i) => scene.push({ k: "text", id: `yt${i}`, x: 56, y: L.sy(v), text: fmt(v, q.digits), size: 11, variant: "muted", anchor: "end" }));
  scene.push({ k: "text", id: "ylab", x: 62, y: 14, text: "estimate so far", size: 11, variant: "muted", anchor: "start" });
  scene.push({ k: "edge", id: "truth", x1: 62, y1: L.sy(q.truth), x2: 392, y2: L.sy(q.truth), dashed: true, state: "path" });
  if (stage >= 1) {
    for (const sign of [1, -1]) {
      scene.push(curve(`env${sign}`, MARKS.map((n) => [Math.log10(n), clip(q.truth + (sign * 1.96 * typical) / Math.sqrt(n))]), L, "compare", { width: 2, dashed: true }));
    }
    runs.slice(1, DRAWN).forEach((r, i) => scene.push(curve(`run${i}`, r.path.map(([x, y]) => [x, clip(y)]), L, "muted", { width: 1, opacity: 0.55 })));
  }
  const one = runs[0];
  scene.push(curve("one", one.path.map(([x, y]) => [x, clip(y)]), L, "active", { width: 2.5 }));
  // The first run's own error bar, at the right-hand edge.
  const bx = 392;
  scene.push({ k: "edge", id: "bar", x1: bx, y1: L.sy(clip(one.mean - 1.96 * one.se)), x2: bx, y2: L.sy(clip(one.mean + 1.96 * one.se)), state: "active", width: 3 });
  scene.push({ k: "dot", id: "end", x: bx, y: L.sy(clip(one.mean)), r: 5, state: "active" });
  if (stage >= 2) {
    // Sideways histogram of where the runs ended, on the same vertical scale.
    const span = 4.5 * (typical / Math.sqrt(N));
    const bins = 18;
    const width = (2 * span) / bins;
    const counts = Array(bins).fill(0);
    runs.forEach((r) => {
      const k = Math.floor((r.mean - (q.truth - span)) / width);
      if (k >= 0 && k < bins) counts[k]++;
    });
    const top = Math.max(...counts, 1);
    const x0 = 430;
    const len = 150;
    // A magnified vertical scale: the ends are far too close together to see on the left.
    const zy = (v) => 28 + 250 * (1 - (v - (q.truth - span)) / (2 * span));
    scene.push({ k: "edge", id: "hx", x1: x0, y1: 28, x2: x0, y2: 278, state: "muted" });
    counts.forEach((c, i) => {
      if (c) scene.push({ k: "box", id: `h${i}`, x: x0, y: zy(q.truth - span + (i + 1) * width) + 1, w: (c / top) * len, h: 250 / bins - 2, state: "done", opacity: 0.8 });
    });
    const se = typical / Math.sqrt(N);
    const pts = Array.from({ length: 61 }, (_, i) => q.truth - span + (i * 2 * span) / 60);
    // Expected count per bin under the predicted bell, on the same scale as the bars.
    scene.push({ k: "path", id: "bell", points: pts.map((v) => [Math.min(x0 + ((RUNS * width * bellPdf(v, q.truth, se)) / top) * len, x0 + len + 30), zy(v)]), state: "compare", width: 2 });
    scene.push({ k: "edge", id: "ht", x1: x0, y1: zy(q.truth), x2: x0 + len + 20, y2: zy(q.truth), dashed: true, state: "path" });
    const above = runs.filter((r) => r.mean > q.truth + span).length;
    if (above) scene.push({ k: "text", id: "hup", x: x0 + 60, y: 40, text: `↑ ${above} more ended above this panel`, size: 11, state: "warn", anchor: "start" });
    scene.push({ k: "text", id: "hlab", x: x0, y: 14, text: `where ${RUNS} runs ended (zoomed in)`, size: 11, variant: "muted", anchor: "start" });
    scene.push({ k: "text", id: "hlo", x: x0 - 5, y: zy(q.truth - span) - 4, text: fmt(q.truth - span, q.digits + 1), size: 10, variant: "muted", anchor: "end" });
    scene.push({ k: "text", id: "hhi", x: x0 - 5, y: zy(q.truth + span) + 6, text: fmt(q.truth + span, q.digits + 1), size: 10, variant: "muted", anchor: "end" });
  }
  return scene;
}

function panels(state, stage) {
  const { q, runs } = state;
  const one = runs[0];
  const out = [
    { label: "one run of 10,000", value: `${fmt(one.mean, q.digits + 1)} ± ${fmt(1.96 * one.se, q.digits + 1)}`, state: "active" },
    { label: "true value", value: fmt(q.truth, q.digits + 1), state: "path" },
  ];
  if (stage >= 1) {
    const covered = runs.filter((r) => r.covers).length;
    out.push({ label: "runs whose interval holds the truth", value: `${covered} of ${RUNS} (${pct(covered / RUNS, 0)})`, state: covered / RUNS < 0.9 ? "warn" : "done" });
  }
  if (stage >= 2) {
    out.push({ label: "spread of the 200 results", value: fmt(sd(runs.map((r) => r.mean)), q.digits + 2) });
    out.push({ label: "standard error, from run one alone", value: fmt(one.se, q.digits + 2), state: "active" });
  }
  return out;
}

export default {
  title: "The same estimate, 200 times over",
  size: [620, 326],
  layout: "wide",
  legend: [["active", "one run and its error bar"], ["muted", "other runs"], ["compare", "predicted spread"], ["path", "true value"]],
  code: ["estimate = mean(outcomes)", "se = sd(outcomes) / sqrt(n)", "interval = estimate ± 1.96 × se", "repeat: 95% of intervals hold the truth"],
  fields: [
    { name: "quantity", label: "Estimate", type: "select", value: "dice", options: Object.entries(QUANTITIES).map(([value, q]) => ({ value, label: q.label })) },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  runLabel: "Run again",
  setup(params) {
    const q = QUANTITIES[params.quantity] || QUANTITIES.dice;
    const state = { q, runs: simulate(q, Number(params.seed) || 1) };
    const one = state.runs[0];
    const covered = state.runs.filter((r) => r.covers).length;
    const spread = sd(state.runs.map((r) => r.mean));
    const heavy = q.sigma == null;
    const frames = [
      { scene: draw(state, 0), caption: `One run of ${big(N)} samples. ${q.note} The amber line is the running average, and it ends at ${fmt(one.mean, q.digits + 1)}. From this run alone, the spread of its outcomes divided by √n gives a standard error of ${fmt(one.se, q.digits + 2)}, drawn as the bar at the right-hand edge.`, line: 2, panels: panels(state, 0) },
      { scene: draw(state, 1), caption: heavy
        ? `Now ${RUNS} runs (${DRAWN} drawn). Most hug the dashed line from below, then one enormous outcome throws a run upward and it takes thousands of samples to drift back. The rose funnel is the error bar a typical run computes for itself. Only ${covered} of ${RUNS} runs have the truth inside their own 95% interval.`
        : `Now ${RUNS} runs (${DRAWN} drawn). They fan out early and squeeze together as samples arrive. The rose funnel is ± 1.96 × σ / √n: ten times narrower at 10,000 samples than at 100. Of the ${RUNS} runs, ${covered} have the truth inside their own 95% interval.`, line: 4, panels: panels(state, 1) },
      { scene: draw(state, 2), caption: heavy
        ? `The right-hand panel zooms in on where the runs ended. The rose bell is what the error bars promise. The teal bars are what happened: lopsided, with stragglers far above. The error bar is computed from the sample's spread, and here the sample has not yet met the outcomes that matter.`
        : `The right-hand panel zooms in on where the runs ended. The results pile up in a bell shape around the truth, with spread ${fmt(spread, q.digits + 2)}. The rose bell was predicted from the spread of single outcomes: one run's standard error, ${fmt(one.se, q.digits + 2)}, tells you the width of a histogram you never had to make.`, line: 3, panels: panels(state, 2) },
    ];
    return { state, frames };
  },
};
