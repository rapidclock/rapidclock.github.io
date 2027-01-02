// Four Metropolis chains on one target, drawn as overlaid traces. To the right,
// each chain's mean and spread: R-hat compares how far apart those are with how
// wide each one is. The panels report split R-hat and effective sample size.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { bellPdf, curve, big } from "./mc-common.js";

const coin = (t) => (t <= 0 || t >= 1 ? 0 : t ** 7 * (1 - t) ** 3);
const peaks = (t) => bellPdf(t, 0.15, 0.03) + 0.6 * bellPdf(t, 0.85, 0.03);
const SCENARIOS = {
  healthy: { label: "Healthy: one bump, sensible step", f: coin, step: 0.3, starts: [0.05, 0.35, 0.65, 0.95], truth: 2 / 3 },
  small: { label: "Steps far too small", f: coin, step: 0.015, starts: [0.05, 0.35, 0.65, 0.95], truth: 2 / 3 },
  spread: { label: "Two peaks, chains started apart", f: peaks, step: 0.05, starts: [0.05, 0.35, 0.65, 0.95], truth: 0.4125 },
  same: { label: "Two peaks, chains started together", f: peaks, step: 0.05, starts: [0.15, 0.16, 0.14, 0.15], truth: 0.4125 },
};
const COLOURS = ["path", "compare", "done", "active"];

const mean = (xs) => xs.reduce((s, v) => s + v, 0) / xs.length;
const variance = (xs) => { const m = mean(xs); return xs.reduce((s, v) => s + (v - m) ** 2, 0) / (xs.length - 1); };

function acf(xs, lag, m, denom) {
  let s = 0;
  for (let i = 0; i + lag < xs.length; i++) s += (xs[i] - m) * (xs[i + lag] - m);
  return s / denom;
}
function ess(xs) {
  const m = mean(xs);
  const denom = xs.reduce((s, v) => s + (v - m) ** 2, 0);
  if (denom === 0) return 1;
  let total = 0;
  for (let lag = 1; lag + 1 < xs.length && lag < 2000; lag += 2) {
    const pair = acf(xs, lag, m, denom) + acf(xs, lag + 1, m, denom);
    if (pair < 0) break;
    total += pair;
  }
  return xs.length / (1 + 2 * total);
}
function splitRhat(chains) {
  const half = Math.floor(chains[0].length / 2);
  const parts = chains.flatMap((c) => [c.slice(0, half), c.slice(half, 2 * half)]);
  const within = mean(parts.map(variance));
  const between = variance(parts.map(mean));
  return within > 0 ? Math.sqrt(((half - 1) / half * within + between) / within) : NaN;
}

function advance(state, n) {
  const { f, step } = state.sc;
  for (let k = 0; k < n; k++) {
    state.chains.forEach((chain, c) => {
      const x = state.x[c];
      const prop = x + step * state.r.normal();
      if (state.r.next() < f(prop) / f(x)) state.x[c] = prop;
      chain.push(state.x[c]);
    });
  }
}

function draw(state) {
  const n = state.chains[0].length;
  const drop = state.drop ? Math.floor(n / 2) : 0;
  const T = plot({ id: "t", x: 44, y: 24, w: 410, h: 230, xDomain: [0, Math.max(200, n)], yDomain: [0, 1], xTicks: [0, Math.max(200, n)], yTicks: [0, 0.25, 0.5, 0.75, 1], xLabel: "step" });
  const scene = [...T.prims];
  if (drop > 0) scene.push({ k: "box", id: "burn", x: T.sx(0), y: 24, w: T.sx(drop) - T.sx(0), h: 230, state: "muted", opacity: 0.35 }, { k: "text", id: "burnl", x: T.sx(drop / 2), y: 36, text: "warm-up, discarded", size: 10.5, state: "muted" });
  const stride = Math.max(1, Math.floor(n / 420));
  state.chains.forEach((chain, c) => {
    const pts = [];
    for (let i = 0; i < n; i += stride) pts.push([i, Math.max(0, Math.min(1, chain[i]))]);
    if (pts.length > 1) scene.push(curve(`c${c}`, pts, T, COLOURS[c], { width: 1.2, opacity: 0.85 }));
    else scene.push({ k: "dot", id: `start${c}`, x: T.sx(0), y: T.sy(chain[0]), r: 5, state: COLOURS[c] });
  });
  // Per-chain summary strip: mean (dot) and plus or minus one standard deviation (bar).
  scene.push({ k: "text", id: "sl", x: 532, y: 286, text: "each chain: mean ± spread", size: 11, state: "muted" });
  scene.push({ k: "edge", id: "sax", x1: 474, y1: 254, x2: 590, y2: 254, state: "muted" });
  const kept = state.chains.map((c) => c.slice(drop));
  kept.forEach((chain, c) => {
    if (chain.length < 4) return;
    const m = mean(chain);
    const s = Math.sqrt(variance(chain));
    const x = 492 + c * 27;
    scene.push({ k: "edge", id: `sb${c}`, x1: x, y1: T.sy(Math.min(1, m + s)), x2: x, y2: T.sy(Math.max(0, m - s)), state: COLOURS[c], width: 4 });
    scene.push({ k: "dot", id: `sd${c}`, x, y: T.sy(m), r: 5, state: COLOURS[c] });
  });
  scene.push({ k: "edge", id: "truth", x1: 474, y1: T.sy(state.sc.truth), x2: 590, y2: T.sy(state.sc.truth), dashed: true, state: "warn" });
  const enough = kept[0].length >= 20;
  const r = enough ? splitRhat(kept) : NaN;
  const e = enough ? kept.reduce((s, c) => s + ess(c), 0) : NaN;
  const all = kept.flat();
  const panels = [
    { label: "steps per chain (kept)", value: `${big(n)} (${big(kept[0].length)})` },
    { label: "R-hat (want below 1.01)", value: enough ? fmt(r, 3) : "too few", state: r < 1.01 ? "done" : "compare" },
    { label: "effective sample size (want above 400)", value: !enough ? "too few" : r >= 1.01 ? `${big(e)}, not to be trusted while R-hat fails` : big(e), state: e > 400 && r < 1.01 ? "done" : "compare" },
    { label: "estimate of the mean", value: all.length ? `${fmt(mean(all), 3)}, truth ${fmt(state.sc.truth, 3)}` : "none", state: "path" },
  ];
  return { scene, panels, r, e, est: mean(all) };
}

function verdict(state, v) {
  const off = Math.abs(v.est - state.sc.truth);
  if (!(v.r > 0)) return "Run more steps to compute the diagnostics.";
  if (v.r >= 1.01) return `R-hat is ${fmt(v.r, 2)}: the chains disagree with each other by more than their own spread explains, so none of them can be trusted yet. Compare the four bars on the right.`;
  if (v.e < 400) return `R-hat is fine, but the effective sample size is only ${big(v.e)}. The chains agree and are still too short for a stable estimate.`;
  if (off > 0.05) return `Both checks pass, and the estimate is wrong by ${fmt(off, 2)}. All four chains are on the same peak and none has found the other. No diagnostic can see what no chain has visited.`;
  return "Both checks pass: the chains overlap, each bar on the right sits on the others, and the estimate is close to the truth.";
}

export default {
  title: "Four chains, one target: do they agree?",
  size: [620, 300],
  layout: "wide",
  legend: [["path", "chain 1"], ["compare", "chain 2"], ["done", "chain 3"], ["active", "chain 4"], ["warn", "true mean"]],
  code: ["run 4 chains from spread starts", "drop the first half as warm-up", "R-hat: between vs within spread", "ESS: length / correlation time"],
  fields: [
    { name: "scenario", label: "Situation", type: "select", value: "healthy", options: Object.entries(SCENARIOS).map(([value, s]) => ({ value, label: s.label })) },
    { name: "drop", label: "Warm-up", type: "select", value: "yes", options: [{ value: "yes", label: "Discard the first half" }, { value: "no", label: "Keep everything" }] },
    { name: "seed", label: "Seed", type: "number", value: 3 },
  ],
  actions: [{ id: "more", label: "Run 200 steps", primary: true }, { id: "lots", label: "Run 2,000 steps" }],
  runLabel: "Start over",
  setup(params) {
    const sc = SCENARIOS[params.scenario] || SCENARIOS.healthy;
    const state = { sc, r: rng(Number(params.seed) || 3), x: [...sc.starts], chains: sc.starts.map((s) => [s]), drop: params.drop !== "no" };
    const v = draw(state);
    return { state, frames: [{ scene: v.scene, caption: "Four chains are about to start from the four dots' positions, each running the same sampler on the same target. If the sampler is working, they should become impossible to tell apart.", line: 1, panels: v.panels }] };
  },
  act(id, state) {
    const n = id === "more" ? 200 : id === "lots" ? 2000 : 0;
    if (!n) return null;
    advance(state, n);
    const v = draw(state);
    return [{ scene: v.scene, caption: verdict(state, v), line: v.r >= 1.01 ? 3 : 4, panels: v.panels }];
  },
};
