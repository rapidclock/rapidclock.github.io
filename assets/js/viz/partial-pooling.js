// Partial pooling on the twelve categories of the model-comparison project.
// Each category has a raw estimate of model B's edge (log odds of B winning a
// question that splits the two models) and a pooled estimate that is pulled
// towards the average of all categories. The slider sets tau, the assumed
// spread of true edges between categories: 0 pools completely, a large value
// does not pool at all. Small categories move furthest.
import { fmt } from "./ml-common.js";

const CATS = [
  ["arithmetic", 14, 16, 0.08], ["algebra", 20, 18, -0.02], ["geometry", 11, 13, -0.11], ["Python", 13, 9, 0.05],
  ["SQL", 13, 9, 0.27], ["logic puzzles", 14, 1, 0.09], ["reading", 11, 6, 0.39], ["summaries", 6, 5, 0.1],
  ["translation", 3, 5, 0.16], ["science", 2, 3, 0.54], ["law", 4, 0, 0.29], ["medicine", 1, 3, 0.02],
];
const RAW = CATS.map(([, w, l]) => Math.log((w + 0.5) / (l + 0.5)));
const VAR = CATS.map(([, w, l]) => 1 / (w + 0.5) + 1 / (l + 0.5));

function pooled(tau) {
  const t2 = Math.max(tau * tau, 1e-9);
  const wts = VAR.map((v) => 1 / (v + t2));
  const mu = RAW.reduce((s, d, i) => s + d * wts[i], 0) / wts.reduce((a, b) => a + b, 0);
  const est = RAW.map((d, i) => (d / VAR[i] + mu / t2) / (1 / VAR[i] + 1 / t2));
  return { mu, est };
}

function draw(tau, showTruth) {
  const scene = [];
  const { mu, est } = pooled(tau);
  const x0 = 190;
  const x1 = 590;
  const sx = (v) => x0 + ((Math.max(-1.5, Math.min(2.5, v)) + 1.5) / 4) * (x1 - x0);
  const top = 30;
  const row = 19;
  [-1, 0, 1, 2].forEach((v) => {
    scene.push({ k: "edge", id: `g${v}`, x1: sx(v), y1: top - 8, x2: sx(v), y2: top + 12 * row, state: "muted", dashed: v !== 0 });
    scene.push({ k: "text", id: `gt${v}`, x: sx(v), y: top + 12 * row + 14, text: v === 0 ? "0: no edge" : (v > 0 ? "+" : "") + v, size: 10.5, state: "muted" });
  });
  scene.push({ k: "text", id: "xl", x: (x0 + x1) / 2, y: top + 12 * row + 30, text: "model B's edge (log odds of winning a question that splits the models)", size: 10.5, state: "muted" });
  scene.push({ k: "edge", id: "mu", x1: sx(mu), y1: top - 8, x2: sx(mu), y2: top + 12 * row, state: "active" });
  scene.push({ k: "text", id: "mut", x: sx(mu), y: top - 12, text: `average ${fmt(mu, 2)}`, size: 10.5, state: "active" });
  scene.push({ k: "text", id: "h1", x: 12, y: top - 12, text: "category (B wins : A wins)", size: 10.5, anchor: "start", state: "muted" });
  CATS.forEach(([name, w, l, truth], i) => {
    const y = top + i * row + 8;
    const se = Math.sqrt(VAR[i]);
    scene.push({ k: "text", id: `n${i}`, x: 12, y: y + 4, text: `${name} (${w} : ${l})`, size: 11, anchor: "start" });
    scene.push({ k: "edge", id: `se${i}`, x1: sx(RAW[i] - se), y1: y, x2: sx(RAW[i] + se), y2: y, state: "muted" });
    scene.push({ k: "dot", id: `r${i}`, x: sx(RAW[i]), y, r: 3.5, state: "muted" });
    scene.push({ k: "edge", id: `m${i}`, x1: sx(RAW[i]), y1: y, x2: sx(est[i]), y2: y, state: "path", dashed: true });
    scene.push({ k: "dot", id: `p${i}`, x: sx(est[i]), y, r: 4.5, state: "path" });
    if (showTruth) scene.push({ k: "edge", id: `t${i}`, x1: sx(truth), y1: y - 6, x2: sx(truth), y2: y + 6, state: "done" });
  });
  const err = (xs) => Math.sqrt(xs.reduce((s, v, i) => s + (v - CATS[i][3]) ** 2, 0) / 12);
  const panels = [
    { label: "assumed spread between categories (tau)", value: fmt(tau, 2), state: "active" },
    { label: "logic puzzles: raw, then pooled", value: `${fmt(RAW[5], 2)}, then ${fmt(est[5], 2)}`, state: "path" },
    { label: "arithmetic: raw, then pooled", value: `${fmt(RAW[0], 2)}, then ${fmt(est[0], 2)}`, state: "path" },
    { label: "typical error against the truth: raw", value: fmt(err(RAW), 2) },
    { label: "typical error against the truth: pooled", value: fmt(err(est), 2), state: "done" },
  ];
  return { scene, panels, mu, est };
}

const caption = (tau, d) => (tau < 0.02
  ? `With tau at 0 the model says every category has the same true edge, so every estimate is the overall average, ${fmt(d.mu, 2)}. This is complete pooling. It ignores real differences between categories.`
  : tau > 1.5
    ? `With a large tau the model says categories can differ enormously, so most of them stay close to their raw values. This is nearly no pooling, and it leaves the small categories at the mercy of a handful of questions. Law, with four of them, is still pulled, from ${fmt(RAW[10], 2)} to ${fmt(d.est[10], 2)}.`
    : `Each blue dot is pulled from its raw value (grey) towards the average. The pull is strongest where the grey bar is widest: categories with few split questions carry little information of their own. Logic puzzles moves from ${fmt(RAW[5], 2)} to ${fmt(d.est[5], 2)}.`);

export default {
  title: "How far should a category's result be trusted?",
  size: [620, 300],
  layout: "wide",
  legend: [["muted", "raw estimate, with one standard error each way"], ["path", "pooled estimate"], ["active", "average across categories"], ["done", "truth (hidden until you ask)"]],
  code: ["raw = log(B wins / A wins)", "weight = category's information", "pooled = mix of raw and average", "small categories: mostly average"],
  fields: [
    { name: "tau", label: "Spread between categories (tau)", type: "range", min: 0, max: 2, step: 0.02, value: 0.34, format: (v) => fmt(Number(v), 2) },
    { name: "truth", label: "True values", type: "select", value: "hide", options: [{ value: "hide", label: "Hidden" }, { value: "show", label: "Shown (green ticks)" }] },
  ],
  actions: [{ id: "sweep", label: "Sweep from no pooling to complete pooling", primary: true }],
  runLabel: "Reset",
  setup(params) {
    const tau = Number(params.tau);
    const state = { tau: Number.isFinite(tau) ? tau : 0.34, showTruth: params.truth === "show" };
    const d = draw(state.tau, state.showTruth);
    return { state, frames: [{ scene: d.scene, caption: caption(state.tau, d) + (Math.abs(state.tau - 0.34) < 0.011 ? " The slider is at 0.34, the value the full model estimated from these data." : ""), line: 3, panels: d.panels }] };
  },
  act(id, state) {
    if (id !== "sweep") return null;
    const frames = [];
    for (const tau of [2, 1.5, 1.1, 0.8, 0.6, 0.45, 0.34, 0.25, 0.15, 0.08, 0]) {
      const d = draw(tau, state.showTruth);
      frames.push({ scene: d.scene, caption: caption(tau, d), line: tau > 1.5 ? 1 : tau < 0.02 ? 4 : 3, panels: d.panels });
    }
    return frames;
  },
};
