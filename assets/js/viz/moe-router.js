// Mixture of experts: a router scores N experts for each token, only the
// top k run, and their outputs are mixed by softmax weights. Over 60 tokens
// the module also simulates the rich-get-richer loop of training (an expert
// that gets tokens improves, so the router favours it more) and the
// bias adjustment that DeepSeek-V3 uses to keep traffic even.
import { Recorder, rng } from "./engine.js";

const D = 8;
const TOKENS = 60;
const DETAIL = 2; // tokens shown step by step before the run speeds up
const PER_EXPERT = 2 * 16 * 64; // the page's program: d = 16, hidden 4d, two matrices
const WORDS = ["The", "cat", "sat", "on", "def", "area", "(r):", "return", "3.14", "*", "r", "**", "2", "Le", "chat", "dort", "1999", "+", "42", "=", "while", "True", "she", "said"];
const LEARN = 0.12; // how much an expert's pull grows per token it handles (no balancing)
const NUDGE = 0.15; // bias step per token in bias adjustment

function wordVector(word) {
  let h = 2166136261;
  for (const ch of word) h = Math.imul(h ^ ch.charCodeAt(0), 16777619) >>> 0;
  const r = rng(h);
  return Array.from({ length: D }, () => r.normal(0, 1) / Math.sqrt(D));
}

function simulate(params) {
  const n = Number(params.experts) || 8;
  const k = Math.max(1, Math.min(n, Math.round(Number(params.topk) || 2)));
  const balance = params.balance === "bias";
  const r = rng(11);
  const W = Array.from({ length: n }, () => Array.from({ length: D }, () => r.normal(0, 1)));
  const pull = new Array(n).fill(0); // what training adds for experts that keep winning
  const bias = new Array(n).fill(0); // selection-only correction (bias adjustment)
  const load = new Array(n).fill(0);
  const steps = [];
  for (let t = 0; t < TOKENS; t++) {
    const word = WORDS[t % WORDS.length];
    const x = wordVector(word);
    const affinity = W.map((w) => w.reduce((s, v, i) => s + v * x[i], 0));
    const score = affinity.map((a, e) => a + pull[e]);
    const pick = score.map((s, e) => s + bias[e]);
    const top = pick.map((s, e) => [s, e]).sort((a, b) => b[0] - a[0]).slice(0, k).map(([, e]) => e);
    const m = Math.max(...top.map((e) => score[e]));
    const ex = top.map((e) => Math.exp(score[e] - m));
    const sum = ex.reduce((s, v) => s + v, 0);
    const gate = ex.map((v) => v / sum);
    for (const e of top) {
      load[e] += 1;
      if (!balance) pull[e] += LEARN; // more tokens, more gradient, a stronger claim next time
    }
    if (balance) {
      const fair = ((t + 1) * k) / n;
      for (let e = 0; e < n; e++) bias[e] += load[e] > fair ? -NUDGE : load[e] < fair ? NUDGE : 0;
      for (const e of top) pull[e] += LEARN; // the same feedback, now held in check by the bias
    }
    steps.push({ t, word, score: pick, top, gate, load: load.slice() });
  }
  return { n, k, balance, shared: params.shared === "on", steps };
}

function gridOf(n) {
  const cols = n <= 4 ? 2 : n <= 16 ? 4 : 8;
  const rows = Math.ceil(n / cols);
  const area = { x: 420, y: 112, w: 320, h: 280 };
  const cw = area.w / cols;
  const ch = area.h / rows;
  return Array.from({ length: n }, (_, e) => ({ x: area.x + cw * ((e % cols) + 0.5), y: area.y + ch * Math.floor(e / cols) + ch * 0.4, w: cw - 10, h: Math.min(40, ch * 0.55), barY: area.y + ch * Math.floor(e / cols) + ch * 0.4 + Math.min(40, ch * 0.55) / 2 + 6, ch }));
}

function draw(S, { i, phase, end }) {
  const out = [];
  const st = S.steps[i];
  const G = gridOf(S.n);
  // the token queue
  out.push({ k: "text", id: "q-t", x: 60, y: 30, text: "tokens", size: 12, variant: "muted" });
  for (let j = 0; j < 9; j++) {
    const s = S.steps[i + j];
    if (!s || end) continue;
    out.push({ k: "node", id: `tok${s.t}`, shape: "rect", x: 60, y: 62 + j * 32, w: 84, h: 24, label: s.word, state: j === 0 && !end ? "active" : "muted" });
  }
  // the router and its scores
  out.push({ k: "node", id: "router", shape: "rect", x: 220, y: 62, w: 100, h: 34, label: "router", state: phase >= 1 && !end ? "active" : null });
  if (!end) out.push({ k: "edge", id: "in", x1: 104, y1: 62, x2: 168, y2: 62, arrow: true, state: "muted" });
  if (phase >= 1 && !end) {
    const lo = Math.min(...st.score);
    const hi = Math.max(...st.score);
    const bw = 220 / S.n;
    out.push({ k: "text", id: "sc-t", x: 220, y: 118, text: `router scores, top ${S.k} kept`, size: 11, variant: "muted" });
    st.score.forEach((s, e) => {
      const h = 6 + ((s - lo) / (hi - lo || 1)) * 110;
      out.push({ k: "box", id: `sb${e}`, x: 110 + e * bw + 1, y: 250 - h, w: Math.max(1, bw - 2), h, state: phase >= 2 && st.top.includes(e) ? "active" : "muted" });
    });
    out.push({ k: "path", id: "sc-base", points: [[110, 250], [330, 250]], state: "muted" });
  }
  if (S.shared) {
    out.push({ k: "node", id: "shared", shape: "rect", x: 580, y: 62, w: 300, h: 30, label: "shared expert: every token", state: phase >= 3 && !end ? "done" : null });
  }
  // experts and their load
  const load = st.load;
  const prev = i > 0 ? S.steps[i - 1].load : new Array(S.n).fill(0);
  const shown = phase >= 3 || end ? load : prev;
  const maxLoad = Math.max(1, ...shown);
  const fair = ((i + (phase >= 3 || end ? 1 : 0)) * S.k) / S.n;
  G.forEach((g, e) => {
    const lit = phase >= 3 && !end && st.top.includes(e);
    const dead = end && shown[e] < fair / 4;
    out.push({ k: "node", id: `ex${e}`, shape: "rect", x: g.x, y: g.y, w: g.w, h: g.h, label: S.n <= 16 ? `E${e + 1}` : "", state: lit ? "active" : dead ? "ghost" : null });
    out.push({ k: "box", id: `lb${e}`, x: g.x - g.w / 2, y: g.barY, w: Math.max(1, (g.w * shown[e]) / maxLoad), h: Math.max(3, Math.min(8, g.ch * 0.15)), state: dead ? "warn" : "done" });
  });
  if (phase >= 3 && !end) {
    st.top.forEach((e, n) => {
      const g = G[e];
      out.push({ k: "edge", id: `ln${n}`, x1: 270, y1: 62, x2: g.x - g.w / 2, y2: g.y, state: "active", label: S.k <= 4 ? st.gate[n].toFixed(2) : "" });
    });
  }
  return out;
}

function frames(params) {
  const S = simulate(params);
  const rec = new Recorder((o) => draw(S, o));
  const panels = (i, after) => {
    const load = after ? S.steps[i].load : i > 0 ? S.steps[i - 1].load : new Array(S.n).fill(0);
    const extra = S.shared ? PER_EXPERT : 0;
    const total = S.n * PER_EXPERT + extra;
    const active = S.k * PER_EXPERT + extra;
    return [
      { label: "expert parameters stored", value: total.toLocaleString("en-US") },
      { label: "used per token", value: `${active.toLocaleString("en-US")} (${Math.round((100 * active) / total)}%)` },
      { label: "busiest / quietest expert", value: `${Math.max(...load)} / ${Math.min(...load)} tokens` },
    ];
  };
  for (let i = 0; i < DETAIL; i++) {
    const st = S.steps[i];
    const names = st.top.map((e) => `E${e + 1}`).join(" and ");
    rec.snap(`Token "${st.word}" reaches the router: one small matrix that turns the token's vector into ${S.n} scores, one per expert.`, { i, phase: 1, line: 1, panels: panels(i, false) });
    rec.snap(`Keep the top ${S.k}: ${names}. The other ${S.n - S.k} experts do no work for this token.`, { i, phase: 2, line: 2, panels: panels(i, false) });
    rec.snap(`${S.k > 1 ? `Run ${names} and add their outputs, weighted by the softmax of their scores (${st.gate.map((g) => g.toFixed(2)).join(" and ")}).` : `Run ${names} alone; its weight is 1.`}${S.shared ? " The shared expert runs too, for every token." : ""}`, { i, phase: 3, line: 3, panels: panels(i, true) });
  }
  for (let i = DETAIL; i < TOKENS; i += 2) {
    const j = Math.min(TOKENS - 1, i + 1);
    const load = S.steps[j].load;
    const cap = S.balance
      ? `Token ${j + 1} of ${TOKENS}. Bias adjustment: after each token, underused experts get a small bonus on their routing score and busy ones a penalty, so traffic stays even.`
      : `Token ${j + 1} of ${TOKENS}. No balancing: each expert that wins a token gets better at it in training, so the router favours it more next time. Busiest expert so far: ${Math.max(...load)} tokens.`;
    rec.snap(cap, { i: j, phase: 3, line: S.balance ? 5 : 4, panels: panels(j, true) });
  }
  const last = S.steps[TOKENS - 1].load;
  const fair = (TOKENS * S.k) / S.n;
  const dead = last.filter((v) => v < fair / 4).length;
  const busiest = Math.max(...last);
  rec.snap(S.balance
    ? `After ${TOKENS} tokens the busiest expert handled ${busiest} tokens against a fair share of ${fair.toFixed(1)}. ${dead ? `${dead} still ${dead === 1 ? "gets" : "get"} too little in so short a run.` : "None is starved."} Every expert keeps learning.`
    : `After ${TOKENS} tokens the busiest expert handled ${busiest} against a fair share of ${fair.toFixed(1)}${dead ? `, and ${dead} of ${S.n} ${dead === 1 ? "gets" : "get"} almost nothing (dashed): they stop learning, and their parameters are wasted memory. This is collapse.` : "."}`, { i: TOKENS - 1, phase: 3, end: true, line: S.balance ? 5 : 4, panels: panels(TOKENS - 1, true) });
  return rec.frames;
}

export default {
  title: "Mixture of experts: a router picks a few experts per token",
  size: [760, 420],
  layout: "wide",
  legend: [["active", "chosen for this token"], ["done", "traffic so far"], ["ghost", "starved expert"]],
  code: ["scores = router(token)", "top = k highest scores", "out = Σ softmax(top) · expert(x)", "no balancing: winners win more", "bias: nudge quiet experts up"],
  fields: [
    { name: "experts", label: "Experts", type: "select", value: "8", options: ["4", "8", "16", "64"].map((v) => ({ value: v, label: v })) },
    { name: "topk", label: "Top k", type: "range", min: 1, max: 8, step: 1, value: 2 },
    { name: "balance", label: "Balancing", type: "select", value: "bias", options: [{ value: "none", label: "None" }, { value: "bias", label: "Bias adjustment" }] },
    { name: "shared", label: "Shared expert", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
  ],
  actions: [{ id: "run", label: "Run" }],
  setup(params) {
    return { state: null, frames: frames(params) };
  },
};
