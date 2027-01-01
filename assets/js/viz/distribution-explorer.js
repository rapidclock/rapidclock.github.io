// A distribution as a curve. The top plot is the density, with the area
// between two values shaded. The bottom plot is the cumulative curve: the
// share at or below each value. Every number is computed by adding thin slices.
import { Recorder, plot } from "./engine.js";
import { fmt, linspace, num } from "./ml-common.js";
import { areaUnder, bellPdf, curve, pct as percent } from "./mc-common.js";

// A share below 1% needs a second digit, or nothing can be compared with it.
const pct = (v) => percent(v, v > 0 && v < 0.01 ? 2 : 1);

const N = 800;

// Each entry: the plotted range, the density (it need not be scaled: the
// slices are normalised below) and a sentence on what it models. `calc` is the
// range the slices are added over when the curve has a tail that runs past the
// plot, so that the mean and the percentiles are those of the whole curve.
const DISTS = {
  lognormal: {
    label: "Lognormal (delivery times)", range: [0, 100], calc: [0, 3000], from: 20, to: 30, unit: " min",
    f: (x, p) => (x <= 0 ? 0 : bellPdf(Math.log(x), Math.log(30), num(p.lsig, 0.35, 0.1, 1)) / x),
    about: "many small effects that multiply: durations, sizes, prices",
  },
  uniform: { label: "Uniform (bus within 10 min)", range: [-1, 11], from: 2, to: 5, unit: " min", f: (x) => (x >= 0 && x <= 10 ? 0.1 : 0), about: "every value in a range equally likely" },
  normal: {
    label: "Normal (the bell curve)", range: [-8, 8], from: -1, to: 1, unit: "",
    f: (x, p) => bellPdf(x, num(p.mu, 0, -3, 3), num(p.sig, 1, 0.4, 3)),
    about: "many small effects that add: heights, measurement errors, averages",
  },
  exponential: {
    label: "Exponential (waiting times)", range: [0, 30], calc: [0, 120], from: 0, to: 5, unit: " min",
    f: (x, p) => (x < 0 ? 0 : Math.exp(-x / num(p.mean, 5, 0.5, 5))),
    about: "the wait for an event that is equally likely at any moment",
  },
  triangular: {
    label: "Triangular (an expert's guess)", range: [0, 10], from: 6, to: 9, unit: " days",
    f: (x, p) => {
      const m = num(p.mode, 3, 2, 9);
      if (x < 2 || x > 9) return 0;
      return x <= m ? (m > 2 ? (x - 2) / (m - 2) : 1) : (9 - m > 0 ? (9 - x) / (9 - m) : 1);
    },
    about: "a lowest, a most likely and a highest value, joined by straight lines",
  },
  beta: {
    label: "Beta (an unknown rate)", range: [0, 1], from: 0.5, to: 1, unit: "",
    f: (x, p) => (x <= 0 || x >= 1 ? 0 : x ** (num(p.a, 8, 1, 30) - 1) * (1 - x) ** (num(p.b, 4, 1, 30) - 1)),
    about: "a share between 0 and 1, such as how often a coin lands heads",
  },
  student: {
    label: "Student-t (a bell with heavy tails)", range: [-8, 8], calc: [-2000, 2000], from: 3, to: 8, unit: "",
    f: (x, p) => {
      const v = num(p.dof, 3, 1, 30);
      return (1 + (x * x) / v) ** (-(v + 1) / 2);
    },
    about: "bell-shaped in the middle, with far more room for extreme values",
  },
};

function tabulate(d, params) {
  const [x0, x1] = d.calc || d.range;
  const w = (d.range[1] - d.range[0]) / N;            // the plot's resolution, kept over the wider range
  const M = Math.round((x1 - x0) / w);
  const xs = linspace(x0, x1, M + 1);
  const raw = xs.map((x) => d.f(x, params));
  // The height in the middle of each strip times its width, as in the page's program.
  const strips = xs.slice(1).map((x, i) => d.f((x + xs[i]) / 2, params) * w);
  const total = strips.reduce((a, b) => a + b, 0) || 1;
  const pdf = raw.map((v) => v / total);
  const cdf = [0];
  strips.forEach((s) => cdf.push(cdf[cdf.length - 1] + s / total));
  const at = (x) => {
    const t = Math.max(0, Math.min(M, ((x - x0) / (x1 - x0)) * M));
    const i = Math.min(M - 1, Math.floor(t));
    return cdf[i] + (cdf[i + 1] - cdf[i]) * (t - i);
  };
  const inverse = (q) => {
    let i = cdf.findIndex((c) => c >= q);
    if (i <= 0) i = 1;
    const span = cdf[i] - cdf[i - 1] || 1;
    return xs[i - 1] + ((q - cdf[i - 1]) / span) * w;
  };
  const mean = xs.reduce((s, x, i) => s + x * pdf[i] * w, 0);
  return { xs, pdf, cdf, at, inverse, mean, top: pdf.reduce((a, b) => Math.max(a, b), 0) };
}

function build(params) {
  const d = DISTS[params.dist] || DISTS.lognormal;
  const [x0, x1] = d.range;
  const T = tabulate(d, params);
  let a = num(params.from, d.from, x0, x1);
  let b = num(params.to, d.to, x0, x1);
  if (a > b) [a, b] = [b, a];
  const share = T.at(b) - T.at(a);
  const median = T.inverse(0.5);
  const p90 = T.inverse(0.9);
  const beyond = 1 - (T.at(x1) - T.at(x0));           // share of the curve outside the plot
  const offPlot = p90 > x1;
  // With one degree of freedom the Student-t's tails are too heavy for a mean to exist.
  const noMean = params.dist === "student" && num(params.dof, 3, 1, 30) <= 1;
  const shown = T.xs.map((x, i) => i).filter((i) => T.xs[i] >= x0 - 1e-9 && T.xs[i] <= x1 + 1e-9);
  const ticks = linspace(x0, x1, 6);
  const dig = x1 - x0 <= 2 ? 2 : 1;
  const top = T.top * 1.12;
  const P = plot({ id: "pd", x: 56, y: 26, w: 520, h: 130, xDomain: [x0, x1], yDomain: [0, top], xTicks: [], yTicks: [0, top / 1.12], yLabel: "density (height)", format: (v) => fmt(v, v < 1 ? 3 : 1) });
  const C = plot({ id: "pc", x: 56, y: 212, w: 520, h: 110, xDomain: [x0, x1], yDomain: [0, 1], xTicks: ticks, yTicks: [0, 0.5, 1], yLabel: "cumulative share (at or below)", format: (v) => fmt(v, dig) });
  const st = { phase: 0 };
  const rec = new Recorder(() => {
    const scene = [...P.prims, ...C.prims];
    const pts = shown.map((i) => [T.xs[i], T.pdf[i]]);
    if (st.phase >= 1) scene.push(...areaUnder("shade", pts.filter(([x]) => x >= a && x <= b), P, "done"));
    scene.push(curve("pdf", pts, P, "path"));
    scene.push(curve("cdf", shown.map((i) => [T.xs[i], T.cdf[i]]), C, st.phase >= 2 ? "path" : "muted"));
    if (st.phase >= 1) scene.push({ k: "text", id: "share", x: 566, y: 16, text: `area = ${pct(share)}`, size: 16, variant: "mono", anchor: "end", state: "done" });
    if (st.phase >= 2) {
      [[a, "a"], [b, "b"]].forEach(([v, key]) => {
        scene.push({ k: "edge", id: `up-${key}`, x1: C.sx(v), y1: C.sy(0), x2: C.sx(v), y2: C.sy(T.at(v)), dashed: true, state: "done" });
        scene.push({ k: "edge", id: `across-${key}`, x1: C.sx(x0), y1: C.sy(T.at(v)), x2: C.sx(v), y2: C.sy(T.at(v)), dashed: true, state: "done" });
        scene.push({ k: "dot", id: `pt-${key}`, x: C.sx(v), y: C.sy(T.at(v)), r: 4.5, state: "done" });
      });
    }
    if (st.phase >= 3) {
      scene.push({ k: "edge", id: "q-across", x1: C.sx(x0), y1: C.sy(0.9), x2: C.sx(Math.min(p90, x1)), y2: C.sy(0.9), arrow: offPlot, state: "active" });
      if (offPlot) {
        scene.push({ k: "text", id: "q-t", x: C.sx(x1), y: 202, text: `P90 = ${fmt(p90, dig)}, past the edge`, size: 13, variant: "mono", anchor: "end", state: "active" });
      } else {
        scene.push({ k: "edge", id: "q-down", x1: C.sx(p90), y1: C.sy(0.9), x2: C.sx(p90), y2: C.sy(0), arrow: true, state: "active" });
        const far = p90 > x0 + 0.8 * (x1 - x0);            // near the right edge the label goes above the plot
        scene.push({ k: "text", id: "q-t", x: C.sx(p90) + (far ? 0 : 14), y: far ? 202 : C.sy(0.45), text: `P90 = ${fmt(p90, dig)}`, size: 13, variant: "mono", anchor: far ? "end" : "start", state: "active" });
      }
      if (!noMean) scene.push({ k: "edge", id: "m-mean", x1: P.sx(T.mean), y1: 26, x2: P.sx(T.mean), y2: 156, dashed: true, state: "compare" });
      scene.push({ k: "edge", id: "m-med", x1: P.sx(median), y1: 26, x2: P.sx(median), y2: 156, dashed: true, state: "active" });
    }
    return scene;
  });
  const panels = () => [
    { label: `P(${fmt(a, dig)} < X < ${fmt(b, dig)})`, value: pct(share), state: "done" },
    { label: "mean", value: noMean ? "does not exist" : fmt(T.mean, dig), state: "compare" },
    { label: "median (P50)", value: fmt(median, dig), state: "active" },
    { label: "P90", value: fmt(p90, dig) },
  ];
  rec.snap(`${d.label.replace(/ \(.*/, "")}: ${d.about}. The blue curve is the density. Its height at a value is not a probability, and a single exact value has probability zero. Only a range of values has a probability.`, { line: 1, panels: panels() });
  st.phase = 1;
  rec.snap(`The probability of landing between ${fmt(a, dig)} and ${fmt(b, dig)}${d.unit} is the shaded area: ${pct(share)}. It is found by cutting the range into thin strips and adding height times width for each. The whole area under the curve is 100%${beyond > 0.005 ? `, of which ${pct(beyond)} lies past the edges of this plot` : ""}.`, { line: 2, panels: panels() });
  st.phase = 2;
  rec.snap(`The lower curve keeps a running total of that area from the left: the share at or below each value. It reads ${pct(T.at(b))} at ${fmt(b, dig)} and ${pct(T.at(a))} at ${fmt(a, dig)}, and the difference is the same ${pct(share)}.`, { line: 3, panels: panels() });
  st.phase = 3;
  const skew = Math.abs(T.mean - median) > 0.05 * Math.abs(p90 - median);
  rec.snap(`Read the lower curve backwards to get a percentile: go across from 90% and down, and 90% of values are at or below ${fmt(p90, dig)}${d.unit}${offPlot ? ", which is past the right edge of this plot" : ""}. The median (amber) splits the area in half at ${fmt(median, dig)}; ${noMean ? "with one degree of freedom the tails are so heavy that the curve has no balance point, so it has no mean." : `the mean (rose) is the balance point at ${fmt(T.mean, dig)}. ${skew ? "The long tail pulls the mean away from the median." : "The curve is symmetric, so the two agree."}`}`, { line: 4, panels: panels() });
  return rec.frames;
}

export default {
  title: "A distribution as a curve",
  size: [620, 360],
  layout: "wide",
  legend: [["path", "density and cumulative curve"], ["done", "the range you chose"], ["active", "median and P90"], ["compare", "mean"]],
  code: ["height = share per unit", "P(a < X < b) = area", "cumulative(x) = area ≤ x", "percentile: read backwards"],
  fields: [
    { name: "dist", label: "Distribution", type: "select", value: "lognormal", options: Object.entries(DISTS).map(([value, d]) => ({ value, label: d.label, sets: { from: d.from, to: d.to } })) },
    { name: "from", label: "from", type: "number", value: 20 },
    { name: "to", label: "to", type: "number", value: 30 },
    { name: "lsig", label: "skew", type: "range", min: 0.1, max: 1, step: 0.05, value: 0.35, live: true, when: { dist: "lognormal" } },
    { name: "mu", label: "centre", type: "range", min: -3, max: 3, step: 0.1, value: 0, live: true, when: { dist: "normal" } },
    { name: "sig", label: "spread", type: "range", min: 0.4, max: 3, step: 0.1, value: 1, live: true, when: { dist: "normal" } },
    { name: "mean", label: "mean wait", type: "range", min: 0.5, max: 5, step: 0.5, value: 5, live: true, when: { dist: "exponential" } },
    { name: "mode", label: "most likely", type: "range", min: 2, max: 9, step: 0.5, value: 3, live: true, when: { dist: "triangular" } },
    { name: "a", label: "a", type: "range", min: 1, max: 30, step: 1, value: 8, live: true, when: { dist: "beta" } },
    { name: "b", label: "b", type: "range", min: 1, max: 30, step: 1, value: 4, live: true, when: { dist: "beta" } },
    { name: "dof", label: "degrees of freedom", type: "range", min: 1, max: 30, step: 1, value: 3, live: true, when: { dist: "student" } },
  ],
  runLabel: "Draw",
  setup(params) {
    return { state: null, frames: build(params) };
  },
};
