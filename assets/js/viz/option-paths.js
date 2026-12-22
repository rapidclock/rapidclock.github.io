// Pricing a call option by simulating price paths. Each path is a year of
// monthly prices from a random walk in the logarithm of the price, growing at
// the risk-free rate on average. The contract pays max(X - strike, 0), where X
// is the final price (European) or the average of the monthly prices (Asian).
// The estimate is the discounted average payoff, drawn with its error bar
// against the exact price where one exists.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { bellCdf, big, pct } from "./mc-common.js";

const S0 = 100;
const RATE = 0.05;
const MONTHS = 12;

function blackScholes(k, vol) {
  const d1 = (Math.log(S0 / k) + RATE + 0.5 * vol * vol) / vol;
  return S0 * bellCdf(d1) - k * Math.exp(-RATE) * bellCdf(d1 - vol);
}

function onePath(state) {
  const dt = 1 / MONTHS;
  const path = [S0];
  let s = S0;
  for (let i = 0; i < MONTHS; i++) { s *= Math.exp((RATE - 0.5 * state.vol ** 2) * dt + state.vol * Math.sqrt(dt) * state.r.normal()); path.push(s); }
  const x = state.asian ? path.slice(1).reduce((a, b) => a + b, 0) / MONTHS : s;
  const payoff = Math.exp(-RATE) * Math.max(x - state.strike, 0);
  state.n += 1;
  state.sum += payoff;
  state.sumSq += payoff * payoff;
  if (payoff > 0) state.paid += 1;
  state.recent.push({ path, x, payoff });
  if (state.recent.length > 30) state.recent.shift();
  return { path, x, payoff };
}

function draw(state, last) {
  const scene = [];
  const P = plot({ id: "p", x: 46, y: 22, w: 330, h: 228, xDomain: [0, 12], yDomain: [40, 200], xTicks: [0, 3, 6, 9, 12], yTicks: [40, 80, 120, 160, 200], xLabel: "months", format: (v) => String(Math.round(v)) });
  scene.push(...P.prims);
  const clampY = (v) => P.sy(Math.max(40, Math.min(200, v)));
  scene.push({ k: "edge", id: "strike", x1: P.sx(0), y1: P.sy(state.strike), x2: P.sx(12), y2: P.sy(state.strike), dashed: true, state: "compare" });
  scene.push({ k: "text", id: "strikeT", x: P.sx(12) + 5, y: P.sy(state.strike) + 4, text: "strike", size: 10.5, anchor: "start", state: "compare" });
  state.recent.forEach((p, i) => {
    const isLast = last && i === state.recent.length - 1;
    scene.push({ k: "path", id: `path${i}`, points: p.path.map((v, m) => [P.sx(m), clampY(v)]), state: isLast ? "active" : p.payoff > 0 ? "done" : "muted", width: isLast ? 2.2 : 1, opacity: isLast ? 1 : 0.55 });
  });
  if (last) {
    if (state.asian) {
      scene.push({ k: "edge", id: "avg", x1: P.sx(1), y1: clampY(last.x), x2: P.sx(12), y2: clampY(last.x), dashed: true, state: "active" });
      const ya = clampY(last.x) + 4;
      const ys = P.sy(state.strike) + 4;
      scene.push({ k: "text", id: "avgT", x: P.sx(12) + 5, y: Math.abs(ya - ys) < 12 ? ys + (ya <= ys ? -12 : 12) : ya, text: "average", size: 10.5, anchor: "start", state: "active" });
    } else scene.push({ k: "dot", id: "end", x: P.sx(12), y: clampY(last.x), r: 4, state: "active" });
  }
  // The estimate and its error bar.
  const mean = state.n ? state.sum / state.n : 0;
  const se = state.n > 1 ? Math.sqrt(Math.max(0, state.sumSq / state.n - mean * mean) / (state.n - 1)) : 0;
  const exact = state.asian ? null : blackScholes(state.strike, state.vol);
  const top = Math.max(20, Math.ceil(((exact ?? mean) * 2) / 20) * 20);
  const ax = 446;
  const sy = (v) => 250 - (228 * Math.max(0, Math.min(top, v))) / top;
  scene.push({ k: "text", id: "et", x: ax + 70, y: 14, text: "price today", size: 11, state: "muted" });
  scene.push({ k: "edge", id: "eax", x1: ax, y1: 22, x2: ax, y2: 250, state: "muted" });
  [0, top / 2, top].forEach((v, i) => scene.push({ k: "text", id: `ey${i}`, x: ax - 6, y: sy(v) + 4, text: fmt(v, 0), size: 10.5, anchor: "end", state: "muted" }));
  if (exact !== null) {
    scene.push({ k: "edge", id: "ex", x1: ax, y1: sy(exact), x2: ax + 120, y2: sy(exact), state: "done" });
    scene.push({ k: "text", id: "exT", x: ax + 124, y: sy(exact) + 4, text: "exact", size: 10.5, anchor: "start", state: "done" });
  }
  if (state.n > 1) {
    scene.push({ k: "path", id: "bar", points: [[ax + 60, sy(mean - 2 * se)], [ax + 60, sy(mean + 2 * se)]], state: "active", width: 3 });
    scene.push({ k: "dot", id: "est", x: ax + 60, y: sy(mean), r: 5, state: "active" });
    scene.push({ k: "text", id: "estT", x: ax + 60, y: sy(mean + 2 * se) - 8, text: `${fmt(mean, 2)} ± ${fmt(2 * se, 2)}`, size: 11, variant: "mono", state: "active" });
  }
  const panels = [
    { label: "paths", value: big(state.n) },
    { label: "estimate (average discounted payoff)", value: state.n ? fmt(mean, 3) : "none yet", state: "active" },
    { label: "standard error", value: state.n > 1 ? fmt(se, 3) : "none yet" },
    { label: "exact price", value: exact !== null ? fmt(exact, 3) : "no formula exists", state: "done" },
    { label: "paths that paid anything", value: state.n ? pct(state.paid / state.n, 0) : "none yet" },
  ];
  return { scene, panels };
}

export default {
  title: "A price is an average over futures",
  size: [620, 290],
  layout: "wide",
  legend: [["active", "newest path, and the estimate with its 2-standard-error bar"], ["done", "paths that pay, and the exact price"], ["muted", "paths that pay nothing"]],
  code: ["simulate a year of prices", "payoff = max(X − strike, 0)", "discount it to today", "price = average over paths"],
  fields: [
    { name: "contract", label: "Contract", type: "select", value: "european", options: [{ value: "european", label: "European call: pays on the final price" }, { value: "asian", label: "Asian call: pays on the average price" }] },
    { name: "vol", label: "Volatility", type: "range", min: 0.05, max: 0.6, step: 0.05, value: 0.2, format: (v) => `${Math.round(Number(v) * 100)}%` },
    { name: "strike", label: "Strike", type: "range", min: 70, max: 140, step: 5, value: 100, format: (v) => String(Math.round(Number(v))) },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "one", label: "One path", primary: true }, { id: "hundred", label: "100 paths" }, { id: "many", label: "10,000 paths" }],
  runLabel: "Start over",
  setup(params) {
    const state = { r: rng(Number(params.seed) || 1), asian: params.contract === "asian", vol: Number(params.vol) || 0.2, strike: Number(params.strike) || 100, n: 0, sum: 0, sumSq: 0, paid: 0, recent: [] };
    const d = draw(state, null);
    return { state, frames: [{ scene: d.scene, caption: `A share costs 100 today. The contract gives the right to buy it in a year for ${state.strike}${state.asian ? ", settled on the average of the twelve month-end prices" : ""}. Each simulated path is one possible year, growing at the risk-free rate of 5% on average with volatility ${Math.round(state.vol * 100)}%. The price of the contract is the average of what it pays over all such years, discounted to today.`, line: 1, panels: d.panels }] };
  },
  act(id, state) {
    if (id === "one") {
      const p = onePath(state);
      const d = draw(state, p);
      const what = state.asian ? `The twelve month-end prices average ${fmt(p.x, 1)}` : `The share ends the year at ${fmt(p.x, 1)}`;
      return [{ scene: d.scene, caption: `${what}. ${p.payoff > 0 ? `That is above the strike, so the contract pays ${fmt(p.x - state.strike, 1)}, worth ${fmt(p.payoff, 2)} today after discounting.` : "That is below the strike, so the right to buy is worthless and the contract pays nothing."} ${state.n > 1 ? "The estimate is the average over all paths so far." : ""}`, line: p.payoff > 0 ? 3 : 2, panels: d.panels }];
    }
    const n = id === "hundred" ? 100 : id === "many" ? 10000 : 0;
    if (!n) return null;
    for (let i = 0; i < n; i++) onePath(state);
    const d = draw(state, null);
    const mean = state.sum / state.n;
    return [{ scene: d.scene, caption: `${big(n)} more paths (the last 30 are drawn). The estimate is ${fmt(mean, 2)}. ${state.asian ? "No formula gives the exact price of this contract, so the error bar is the only guide to how far off the estimate may be." : "The error bar is two standard errors each way and should cover the exact price about 19 times in 20."} Each fourfold increase in paths halves the bar.`, line: 4, panels: d.panels }];
  },
};
