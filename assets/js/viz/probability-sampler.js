// Probability. Sampling mode: a distribution over four words and a
// histogram that fills as you draw from it. Bayes mode: 1,000 people, a
// condition and a test, and what a positive result really means.
import { Recorder, bars, rng } from "./engine.js";
import { fmt, num } from "./ml-common.js";

const WORDS = ["mat", "sofa", "moon", "dog"];

function probs(params) {
  const raw = WORDS.map((w, i) => num(params[`p${i}`], [0.6, 0.25, 0.05, 0.1][i], 0, 1));
  const total = raw.reduce((a, b) => a + b, 0);
  return total > 0 ? raw.map((v) => v / total) : WORDS.map(() => 0.25);
}

function drawSampling(state, hot = -1) {
  const p = state.p;
  const n = state.counts.reduce((a, b) => a + b, 0);
  const freq = state.counts.map((c) => (n ? c / n : 0));
  const scene = [];
  scene.push({ k: "text", id: "t1", x: 20, y: 22, text: "The distribution", anchor: "start", size: 14, variant: "muted" });
  scene.push(...bars({ id: "target", x: 40, y: 34, w: 520, h: 90, values: p, labels: WORDS, max: 1, states: p.map(() => "path"), format: (v) => fmt(v, 2) }));
  scene.push({ k: "text", id: "t2", x: 20, y: 172, text: `What was drawn (${n} draws)`, anchor: "start", size: 14, variant: "muted" });
  scene.push(...bars({ id: "seen", x: 40, y: 184, w: 520, h: 90, values: freq, labels: WORDS, max: 1, states: freq.map((_, i) => (i === hot ? "active" : "done")), format: (v) => fmt(v, 2) }));
  return scene;
}

function samplingPanels(state) {
  const n = state.counts.reduce((a, b) => a + b, 0);
  const gap = n ? Math.max(...state.counts.map((c, i) => Math.abs(c / n - state.p[i]))) : 0;
  return [
    { label: "draws so far", value: n },
    { label: "largest gap", value: n ? fmt(gap, 3) : "–", state: n && gap < 0.03 ? "done" : undefined },
  ];
}

// Draw one word: a uniform number between 0 and 1, then walk the running total.
function sampleOne(state) {
  const u = state.r.uniform();
  let acc = 0;
  for (let i = 0; i < state.p.length; i++) {
    acc += state.p[i];
    if (u < acc) return i;
  }
  return state.p.length - 1;
}

function setupSampling(params) {
  const state = { p: probs(params), counts: [0, 0, 0, 0], r: rng(7) };
  const frames = [
    {
      scene: drawSampling(state),
      caption: `Four possible next words and their probabilities, which add up to 1. Press a Draw button to sample from them.`,
      line: 1,
      panels: samplingPanels(state),
      code: "sample",
    },
  ];
  return { state, frames };
}

function actSampling(id, state) {
  const n = { draw1: 1, draw10: 10, draw1000: 1000 }[id];
  if (!n) return null;
  const frames = [];
  if (n <= 10) {
    for (let k = 0; k < n; k++) {
      const i = sampleOne(state);
      state.counts[i] += 1;
      frames.push({ scene: drawSampling(state, i), caption: `Drew "${WORDS[i]}", which has probability ${fmt(state.p[i], 2)}.`, line: 2, panels: samplingPanels(state), code: "sample" });
    }
  }
  if (n === 1000) {
    const start = state.counts.reduce((a, b) => a + b, 0);
    for (const stop of [10, 100, 1000]) {
      while (state.counts.reduce((a, b) => a + b, 0) < start + stop) state.counts[sampleOne(state)] += 1;
      const total = state.counts.reduce((a, b) => a + b, 0);
      frames.push({
        scene: drawSampling(state),
        caption:
          stop < 1000
            ? `After ${total} draws the bars are still ragged: with few samples, chance dominates.`
            : `After ${total} draws the observed frequencies sit close to the probabilities. Sampling many times recovers the distribution; that is all "probability 0.6" promises.`,
        line: 3,
        panels: samplingPanels(state),
        code: "sample",
      });
    }
  }
  return frames;
}

function setupBayes(params) {
  const prev = num(params.prev, 0.01, 0, 0.5);
  const hit = num(params.hit, 0.9, 0, 1);
  const fa = num(params.fa, 0.05, 0, 0.5);
  const N = 1000;
  const r = rng(3);
  const order = r.shuffle([...Array(N).keys()]);
  const ill = new Set(order.slice(0, Math.round(prev * N)));
  const illIds = [...ill];
  const healthyIds = order.slice(Math.round(prev * N));
  const tp = new Set(illIds.slice(0, Math.round(hit * illIds.length)));
  const fp = new Set(healthyIds.slice(0, Math.round(fa * healthyIds.length)));
  const st = { phase: 0 };
  const draw = () =>
    Array.from({ length: N }, (_, i) => {
      const col = i % 50;
      const row = Math.floor(i / 50);
      const positive = tp.has(i) || fp.has(i);
      let state;
      let shape = "circle";
      if (st.phase >= 1 && ill.has(i)) state = "compare";
      if (st.phase >= 2 && positive) {
        shape = "square";
        if (!ill.has(i)) state = "active";
      }
      if (st.phase >= 3 && !positive) state = "muted";
      return { k: "dot", id: `d${i}`, x: 22 + col * 11.6, y: 30 + row * 12.6, r: 3.6, state, shape };
    });
  const rec = new Recorder(draw);
  rec.snap(`1,000 people. Each dot is one person.`, { line: 1, code: "bayes" });
  st.phase = 1;
  rec.snap(`${ill.size} of them have the condition (rose): ${fmt(prev * 100, 1)}% of 1,000.`, { line: 1, code: "bayes" });
  st.phase = 2;
  rec.snap(`Everyone takes the test. Squares tested positive: ${tp.size} of the ill (the test catches ${fmt(hit * 100, 0)}%) and ${fp.size} of the healthy (a ${fmt(fa * 100, 1)}% false-alarm rate on ${healthyIds.length} people).`, { line: 2, code: "bayes" });
  st.phase = 3;
  const pos = tp.size + fp.size;
  const post = pos ? tp.size / pos : 0;
  rec.snap(
    pos
      ? `Now look only at the positives. ${tp.size} are ill and ${fp.size} are healthy, so a positive test means a ${fmt(post * 100, 0)}% chance of being ill. ${post < 0.5 ? "When the condition is rare, the few true cases are outnumbered by false alarms among the many healthy people." : "The condition is common enough that true cases outnumber the false alarms."}`
      : "Nobody tested positive, so there is nothing to condition on.",
    { line: 3, code: "bayes", panels: [{ label: "P(ill | positive)", value: pos ? fmt(post, 3) : "–", state: post >= 0.5 ? "done" : "warn" }, { label: "ill and positive", value: tp.size }, { label: "healthy and positive", value: fp.size }] },
  );
  return { state: null, frames: rec.frames };
}

export default {
  title: "Sampling and Bayes' rule",
  size: [600, 300],
  layout: "wide",
  legend: [["path", "probability"], ["done", "observed share"], ["compare", "ill"], ["active", "healthy but tested positive"]],
  code: {
    sample: ["p = probabilities, sum 1", "draw: u = uniform(0, 1)", "  pick where running total > u", "frequencies → p as draws grow"],
    bayes: ["ill = prevalence × N", "positives = hits + false alarms", "P(ill | +) = hits / positives"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "sampling", options: [{ value: "sampling", label: "Sampling" }, { value: "bayes", label: "Bayes' rule" }] },
    ...WORDS.map((w, i) => ({ name: `p${i}`, label: w, type: "range", min: 0, max: 1, step: 0.05, value: [0.6, 0.25, 0.05, 0.1][i], when: { mode: "sampling" } })),
    { name: "prev", label: "how common", type: "range", min: 0, max: 0.5, step: 0.01, value: 0.01, when: { mode: "bayes" } },
    { name: "hit", label: "hit rate", type: "range", min: 0, max: 1, step: 0.01, value: 0.9, when: { mode: "bayes" } },
    { name: "fa", label: "false alarms", type: "range", min: 0, max: 0.5, step: 0.01, value: 0.05, when: { mode: "bayes" } },
  ],
  actions: [
    { id: "draw1", label: "Draw 1", primary: true, when: { mode: "sampling" } },
    { id: "draw10", label: "Draw 10", when: { mode: "sampling" } },
    { id: "draw1000", label: "Draw 1000", when: { mode: "sampling" } },
  ],
  runLabel: "Reset",
  setup(params) {
    return params.mode === "bayes" ? setupBayes(params) : setupSampling(params);
  },
  act(id, state, params) {
    if (params.mode === "bayes" || !state) return null;
    return actSampling(id, state);
  },
};
