// The score-function gradient on three outcomes. A policy holds three scores,
// turned into probabilities by softmax. Each update samples one outcome, sees
// its reward, and nudges that outcome's probability up in proportion to
// (reward - baseline), the others down. With no baseline and large rewards the
// nudges are huge and all in the same direction; with a baseline they are small
// and signed.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { pct, big } from "./mc-common.js";

const NAMES = ["A", "B", "C"];
const softmax = (t) => { const m = Math.max(...t); const e = t.map((v) => Math.exp(v - m)); const s = e.reduce((a, b) => a + b, 0); return e.map((v) => v / s); };
const expected = (state) => softmax(state.theta).reduce((s, p, i) => s + p * state.reward[i], 0);

function step(state) {
  const p = softmax(state.theta);
  const u = state.r.next();
  const x = u < p[0] ? 0 : u < p[0] + p[1] ? 1 : 2;
  const reward = state.reward[x];
  if (state.updates === 0) state.baseline = reward; // the first reward only sets the baseline: starting it at 0 would make the first advantage the whole reward
  const base = state.useBaseline ? state.baseline : 0;
  const adv = reward - base;
  const before = p.slice();
  for (let i = 0; i < 3; i++) state.theta[i] += state.rate * adv * ((i === x ? 1 : 0) - p[i]);
  state.baseline += 0.1 * (reward - state.baseline);
  state.updates += 1;
  state.history.push(softmax(state.theta)[2]);
  return { x, reward, base, adv, before };
}

function draw(state, last) {
  const scene = [];
  const p = softmax(state.theta);
  const base = 232;
  const H = 170;
  const bx = (i) => 60 + i * 86;
  scene.push({ k: "text", id: "t1", x: bx(1) + 30, y: 16, text: "probability of each outcome", size: 11, state: "muted" });
  scene.push({ k: "edge", id: "ax", x1: bx(0) - 12, y1: base, x2: bx(2) + 72, y2: base, state: "muted" });
  NAMES.forEach((name, i) => {
    const h = H * p[i];
    const picked = last && last.x === i;
    scene.push({ k: "box", id: `b${i}`, x: bx(i), y: base - h, w: 60, h: Math.max(1, h), state: picked ? "active" : i === 2 ? "done" : "path", opacity: 0.8 });
    if (last) { const yb = base - H * last.before[i]; scene.push({ k: "edge", id: `g${i}`, x1: bx(i) - 6, y1: yb, x2: bx(i) + 66, y2: yb, dashed: true, state: "muted" }); }
    scene.push({ k: "text", id: `p${i}`, x: bx(i) + 30, y: base - h - 6, text: pct(p[i], 0), size: 12, variant: "mono", state: picked ? "active" : undefined });
    scene.push({ k: "text", id: `n${i}`, x: bx(i) + 30, y: base + 17, text: name, size: 13 });
    scene.push({ k: "text", id: `r${i}`, x: bx(i) + 30, y: base + 34, text: `reward ${state.reward[i]}`, size: 11, state: "muted" });
  });
  if (last) scene.push({ k: "text", id: "adv", x: bx(1) + 30, y: 34, text: `drew ${NAMES[last.x]}: reward ${last.reward} − baseline ${fmt(last.base, 1)} = ${last.adv >= 0 ? "+" : ""}${fmt(last.adv, 1)}`, size: 12, state: last.adv >= 0 ? "active" : "compare" });
  // History of P(best).
  const n = Math.max(50, state.history.length);
  const pl = plot({ id: "h", x: 380, y: 44, w: 210, h: 170, xDomain: [0, n], yDomain: [0, 1], xTicks: [0, n], yTicks: [0, 0.5, 1], xLabel: "updates", format: (v) => (v <= 1 && v > 0 && v < 1 ? fmt(v, 1) : String(Math.round(v))) });
  scene.push(...pl.prims);
  scene.push({ k: "text", id: "ht", x: 485, y: 28, text: "probability of the best outcome, C", size: 11, state: "muted" });
  if (state.history.length > 1) scene.push({ k: "path", id: "hp", points: state.history.map((v, i) => [pl.sx(i), pl.sy(v)]), state: "done", width: 1.8 });
  const panels = [
    { label: "updates", value: big(state.updates) },
    { label: "expected reward (best possible " + state.reward[2] + ")", value: fmt(expected(state), 2), state: "done" },
    { label: "baseline (running average reward)", value: !state.useBaseline ? "not used" : state.updates ? fmt(state.baseline, 2) : "none yet", state: state.useBaseline ? "active" : "compare" },
  ];
  return { scene, panels };
}

export default {
  title: "Nudging probabilities by sampled rewards",
  size: [620, 280],
  layout: "wide",
  legend: [["active", "outcome drawn this time"], ["done", "best outcome"], ["muted", "dashed line: before the update"]],
  code: ["draw x from the probabilities p", "adv = reward(x) − baseline", "step = rate × adv", "score[x] += step × (1 − p[x])", "others: score[i] −= step × p[i]"],
  fields: [
    { name: "rewards", label: "Rewards", type: "select", value: "small", options: [{ value: "small", label: "1, 2, 5" }, { value: "shifted", label: "101, 102, 105 (same problem, shifted)" }] },
    { name: "baseline", label: "Baseline", type: "select", value: "on", options: [{ value: "on", label: "Subtract the average reward" }, { value: "off", label: "None" }] },
    { name: "rate", label: "Learning rate", type: "range", min: 0.01, max: 0.5, step: 0.01, value: 0.1, format: (v) => fmt(Number(v), 2) },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "one", label: "One update", primary: true }, { id: "many", label: "100 updates" }],
  runLabel: "Start over",
  setup(params) {
    const reward = params.rewards === "shifted" ? [101, 102, 105] : [1, 2, 5];
    const state = { r: rng(Number(params.seed) || 1), theta: [0, 0, 0], reward, useBaseline: params.baseline !== "off", rate: Number(params.rate) || 0.1, baseline: 0, updates: 0, history: [1 / 3] };
    const d = draw(state, null);
    return { state, frames: [{ scene: d.scene, caption: `Three outcomes start equally likely. Each update draws one outcome and sees only its reward. The rule: raise the probability of what was drawn in proportion to its reward minus a baseline. ${state.useBaseline ? "The baseline is the average reward seen so far, so better-than-average outcomes are pushed up and worse ones down. The first draw only sets it." : "With no baseline every reward is positive, so every draw is pushed up, whatever it was."}`, line: 1, panels: d.panels }] };
  },
  act(id, state) {
    if (id === "one") {
      const s = step(state);
      const d = draw(state, s);
      const p = softmax(state.theta);
      if (state.useBaseline && state.updates === 1) return [{ scene: d.scene, caption: `Drew ${NAMES[s.x]}, reward ${s.reward}. There is no average yet, so this first reward becomes the baseline and nothing moves.`, line: 2, panels: d.panels }];
      return [{ scene: d.scene, caption: `Drew ${NAMES[s.x]}, reward ${s.reward}. Advantage: ${s.reward} − ${fmt(s.base, 1)} = ${fmt(s.adv, 1)}. ${NAMES[s.x]}'s probability moves from ${pct(s.before[s.x], 0)} to ${pct(p[s.x], 0)}${s.adv < 0 ? ": it was worse than average, so it is made less likely" : ""}. ${Math.abs(p[s.x] - s.before[s.x]) > 0.3 ? "That is a huge jump from one sample." : ""}`, line: 4, panels: d.panels }];
    }
    if (id !== "many") return null;
    for (let i = 0; i < 100; i++) step(state);
    const d = draw(state, null);
    const p = softmax(state.theta);
    const best = p.indexOf(Math.max(...p));
    return [{ scene: d.scene, caption: `100 more updates. ${best === 2 ? (p[2] > 0.9 ? "The policy has settled on C, the best outcome." : "C is ahead and still gaining.") : `${p[best] > 0.9 ? "The policy has locked onto" : "So far the policy favours"} ${NAMES[best]}, which is not the best outcome. ${state.useBaseline ? "An unlucky early run can still do this at a high learning rate." : "With no baseline, whatever is drawn early gets reinforced, and once its probability is near 100% the others are hardly ever drawn again."}`}`, line: 4, panels: d.panels }];
  },
};
