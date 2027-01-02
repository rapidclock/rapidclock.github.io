// Bayes' rule for one unknown rate. Three curves over the rate from 0 to 1:
// what you believed before (prior), how well each rate explains the data
// (likelihood), and what you believe now (posterior = prior × likelihood).
import { plot, rng } from "./engine.js";
import { fmt, linspace } from "./ml-common.js";
import { areaUnder, curve, pct } from "./mc-common.js";

const GRID = linspace(0, 1, 401);
const PRIORS = {
  flat: { label: "Flat: any rate equally believable", a: 1, b: 1 },
  sceptical: { label: "Sceptical: past flows were near 30%", a: 3, b: 7 },
  strong: { label: "Strong: confident it is near 30%", a: 30, b: 70 },
};

// Unnormalised log of theta^(a-1) (1-theta)^(b-1), safe at the ends.
const logBeta = (t, a, b) => (a - 1) * Math.log(Math.max(t, 1e-12)) + (b - 1) * Math.log(Math.max(1 - t, 1e-12));
function normalised(logs) {
  const top = Math.max(...logs);
  const raw = logs.map((v) => Math.exp(v - top));
  const area = raw.reduce((s, v) => s + v, 0) / (GRID.length - 1);
  return raw.map((v) => v / area);
}

function summary(density) {
  const step = 1 / (GRID.length - 1);
  let acc = 0;
  let mean = 0;
  let lo = 0;
  let hi = 1;
  let above = 0;
  let gotLo = false;
  let gotHi = false;
  density.forEach((d, i) => {
    const m = d * step;
    acc += m;
    mean += GRID[i] * m;
    if (GRID[i] >= 0.5) above += GRID[i] === 0.5 ? m / 2 : m;
    if (!gotLo && acc >= 0.025) { lo = GRID[i]; gotLo = true; }
    if (!gotHi && acc >= 0.975) { hi = GRID[i]; gotHi = true; }
  });
  return { mean, lo, hi, above };
}

function view(state) {
  const { prior, s, f } = state;
  const pri = normalised(GRID.map((t) => logBeta(t, prior.a, prior.b)));
  const lik = normalised(GRID.map((t) => logBeta(t, s + 1, f + 1)));
  const post = normalised(GRID.map((t) => logBeta(t, prior.a + s, prior.b + f)));
  const top = Math.max(...post, ...pri, 2.5) * 1.08;
  const P = plot({ id: "b", x: 50, y: 26, w: 540, h: 240, xDomain: [0, 1], yDomain: [0, top], xTicks: [0, 0.25, 0.5, 0.75, 1], yTicks: [], xLabel: "the unknown rate" });
  const q = summary(post);
  const scene = [...P.prims];
  const inside = GRID.map((t, i) => [t, post[i]]).filter(([t]) => t >= q.lo && t <= q.hi);
  scene.push(...areaUnder("ci", inside, P, "done", 0, { opacity: 0.5 }));
  scene.push(curve("prior", GRID.map((t, i) => [t, Math.min(top, pri[i])]), P, "muted", { dashed: true, width: 2 }));
  if (s + f > 0) scene.push(curve("lik", GRID.map((t, i) => [t, Math.min(top, lik[i])]), P, "compare", { width: 2 }));
  scene.push(curve("post", GRID.map((t, i) => [t, post[i]]), P, "path", { width: 3 }));
  scene.push({ k: "edge", id: "mean", x1: P.sx(q.mean), y1: P.sy(0), x2: P.sx(q.mean), y2: P.sy(post[Math.round(q.mean * 400)]), state: "active", width: 2 });
  if (state.truth != null && state.reveal) scene.push({ k: "edge", id: "truth", x1: P.sx(state.truth), y1: 26, x2: P.sx(state.truth), y2: 266, dashed: true, state: "warn" }, { k: "text", id: "tl", x: P.sx(state.truth), y: 18, text: "true rate", size: 11, state: "warn" });
  const panels = [
    { label: "data so far", value: `${s} of ${s + f} succeeded` },
    { label: "posterior mean", value: fmt(q.mean, 3), state: "active" },
    { label: "95% credible interval", value: `${fmt(q.lo, 2)} to ${fmt(q.hi, 2)}`, state: "done" },
    { label: "probability the rate is above 0.5", value: pct(q.above, 1), state: "path" },
  ];
  return { scene, panels, q };
}

export default {
  title: "Updating a belief, one observation at a time",
  size: [620, 308],
  layout: "wide",
  legend: [["muted", "prior"], ["compare", "likelihood"], ["path", "posterior"], ["done", "95% of the belief"], ["active", "posterior mean"]],
  code: ["for each candidate rate:", "  weight = prior × likelihood", "scale the weights to total 1", "read off mean, interval, P(...)"],
  fields: [
    { name: "prior", label: "Prior", type: "select", value: "flat", options: Object.entries(PRIORS).map(([value, p]) => ({ value, label: p.label })) },
    { name: "truth", label: "True rate (hidden from the model)", type: "range", min: 0.05, max: 0.95, step: 0.05, value: 0.7, format: (v) => fmt(Number(v), 2) },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "yes", label: "Observe a success", primary: true }, { id: "no", label: "Observe a failure" }, { id: "ten", label: "Observe 10 users" }, { id: "hundred", label: "Observe 100 users" }],
  runLabel: "Start over",
  setup(params) {
    const prior = PRIORS[params.prior] || PRIORS.flat;
    const state = { prior, s: 0, f: 0, truth: Number(params.truth) || 0.7, r: rng(Number(params.seed) || 1), reveal: false };
    const v = view(state);
    return { state, frames: [{ scene: v.scene, caption: `No data yet, so the posterior (solid) is the prior (dashed). ${prior === PRIORS.flat ? "A flat prior says every rate from 0 to 1 is equally believable." : "This prior says the rate is probably near 0.3, from experience with earlier designs."} Add observations and watch the belief move.`, line: 1, panels: v.panels }] };
  },
  act(id, state) {
    let added = "";
    if (id === "yes") { state.s++; added = "One success."; }
    else if (id === "no") { state.f++; added = "One failure."; }
    else if (id === "ten" || id === "hundred") {
      const n = id === "ten" ? 10 : 100;
      let k = 0;
      for (let i = 0; i < n; i++) if (state.r.chance(state.truth)) k++;
      state.s += k;
      state.f += n - k;
      state.reveal = state.s + state.f >= 100;
      added = `${n} more users, of whom ${k} succeeded.`;
    } else return null;
    const v = view(state);
    const width = v.q.hi - v.q.lo;
    return [{ scene: v.scene, caption: `${added} The rose curve shows how well each rate explains ${state.s + state.f === 1 ? "the one observation" : `all ${state.s + state.f} observations`}. The posterior is the prior multiplied by it, point by point, and rescaled to enclose an area of 1.${state.prior === PRIORS.flat ? " Multiplying by a flat prior changes nothing, so here the two curves are one." : ""} The shaded 95% interval is now ${fmt(width, 2)} wide.${state.reveal ? " The true rate used to generate the data is marked." : ""}`, line: 2, panels: v.panels }];
  },
};
