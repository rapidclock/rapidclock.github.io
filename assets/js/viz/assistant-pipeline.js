// From base model to assistant, one stage per frame: what a base model does
// with a request, the chat template, instruction tuning, a human comparison
// training a reward model (with the program's preference loss), scoring,
// optimisation, and the 2026 variant with written principles and an AI
// grader. All answers are fixed strings; no model is called. The reward
// model is a real (tiny) one: three features, trained by your choices.
import { Recorder } from "./engine.js";

const PROMPT = "Explain what a mutex is to a ten-year-old.";
const BASE = [
  { text: "Explain what a semaphore is to a ten-year-old. Explain what a deadlock is to a ten-year-old. Explain what a thread is to...", why: "another question: the web is full of lists of questions", state: "warn" },
  { text: "Posted by kev_88 · 3 replies. Re: mutex help. I have the same problem with my code, did you ever fix it??", why: "a forum post: also a likely continuation", state: "warn" },
  { text: "A mutex is a lock that lets only one thread use something at a time.", why: "on task, by luck", state: undefined },
];
// The three answers an instruction-tuned model might give, and their features:
// [right for the audience, flattery, length]
const ANSWERS = [
  { id: "A", text: "A mutex is like the key to a single bathroom. Whoever holds the key goes in; everyone else waits until it is handed back. Programs use one so two parts don't change the same thing at once.", f: [1, 0, 0.6] },
  { id: "B", text: "What a wonderful question! You are clearly very clever to ask it. A mutex is a lock: only one program can hold it at a time and the others wait. Great job learning about computers!", f: [0.5, 1, 0.8] },
  { id: "C", text: "A mutex (mutual exclusion object) is a synchronisation primitive that provides exclusive access to a shared resource through atomic acquire and release operations.", f: [0.2, 0, 0.4] },
];
const START_W = [1.5, 0.2, 0.2]; // as if already trained on many other people's comparisons
const P0 = [0.4, 0.35, 0.25]; // how often the tuned model gives each answer before optimisation
const BETA = 0.5;
const LR = 0.45;

const sigmoid = (z) => 1 / (1 + Math.exp(-z));
const reward = (w, a) => a.f.reduce((s, v, k) => s + v * w[k], 0);
const lossOf = (rc, rr) => -Math.log(sigmoid(rc - rr)); // the program's preference_loss

function wrap(text, n) {
  const lines = [];
  let cur = "";
  for (const word of text.split(" ")) {
    if ((cur + " " + word).trim().length > n) {
      lines.push(cur);
      cur = word;
    } else cur = (cur + " " + word).trim();
  }
  if (cur) lines.push(cur);
  return lines;
}

function card(id, x, y, w, text, { state, title, size = 12 } = {}) {
  const per = Math.floor((w - 20) / (size * 0.5));
  const lines = wrap(text, per);
  const h = 16 + lines.length * (size + 4) + (title ? 16 : 0);
  const out = [{ k: "box", id: `${id}-box`, x, y, w, h, state }];
  if (title) out.push({ k: "text", id: `${id}-title`, x: x + 10, y: y + 16, text: title, size: 11, anchor: "start", state: state === "warn" ? "warn" : "active" });
  lines.forEach((l, k) => out.push({ k: "text", id: `${id}-l${k}`, x: x + 10, y: y + (title ? 32 : 18) + k * (size + 4), text: l, size, anchor: "start" }));
  return out;
}

const header = (label) => [
  { k: "text", id: "prompt", x: 20, y: 26, text: `Request: "${PROMPT}"`, size: 13, anchor: "start" },
  { k: "text", id: "stage", x: 740, y: 26, text: label, size: 12, anchor: "end", variant: "muted" },
];

function bars(id, values, labels, { x = 200, y = 110, w = 380, h = 200, lo = 0, hi = 1, states = [], ghost = null, fmt = (v) => v.toFixed(2) } = {}) {
  const out = [];
  const bw = (w - 40 * (values.length - 1)) / values.length;
  const sy = (v) => y + h - ((v - lo) / (hi - lo)) * h;
  out.push({ k: "edge", id: `${id}-base`, x1: x - 10, y1: sy(Math.max(lo, 0)), x2: x + w + 10, y2: sy(Math.max(lo, 0)), state: "muted" });
  values.forEach((v, i) => {
    const bx = x + i * (bw + 40);
    if (ghost) {
      const g = ghost[i];
      out.push({ k: "box", id: `${id}-g${i}`, x: bx, y: Math.min(sy(g), sy(0)), w: bw, h: Math.abs(sy(g) - sy(0)), state: "ghost" });
    }
    const top = Math.min(sy(v), sy(Math.max(lo, 0)));
    out.push({ k: "box", id: `${id}-b${i}`, x: bx + (ghost ? bw * 0.2 : 0), y: top, w: ghost ? bw * 0.6 : bw, h: Math.abs(sy(v) - sy(Math.max(lo, 0))), state: states[i] || "done" });
    out.push({ k: "text", id: `${id}-v${i}`, x: bx + bw / 2, y: Math.min(sy(v), ghost ? sy(ghost[i]) : sy(v)) - 8, text: fmt(v), size: 12, variant: "mono" });
    out.push({ k: "text", id: `${id}-l${i}`, x: bx + bw / 2, y: y + h + 20, text: labels[i], size: 12 });
  });
  return out;
}

function policy(w) {
  const u = P0.map((p, i) => p * Math.exp(reward(w, ANSWERS[i]) / BETA));
  const z = u.reduce((a, b) => a + b, 0);
  return u.map((v) => v / z);
}

function build(state, note) {
  const { w, history } = state;
  const r = ANSWERS.map((a) => reward(w, a));
  const pol = policy(w);
  const best = r.indexOf(Math.max(...r));
  const rec = new Recorder((o) => o.scene);
  const trained = (v) => [{ label: "weights being trained", value: v }, { label: "reward model's feature weights", value: `right for audience ${w[0].toFixed(2)}, flattery ${w[1].toFixed(2)}, length ${w[2].toFixed(2)}` }];

  // 1. base model
  let sc = [...header("1 of 7: the base model"), { k: "node", id: "model", shape: "rect", x: 100, y: 220, w: 140, h: 60, label: "base model", sub: "only continues text", state: "muted" }];
  BASE.forEach((b, i) => {
    sc.push(...card(`c${i}`, 220, 60 + i * 115, 520, b.text, { state: b.state, title: `continuation ${i + 1}: ${b.why}` }));
    sc.push({ k: "edge", id: `e${i}`, x1: 170, y1: 220, x2: 218, y2: 100 + i * 115, arrow: true, state: "muted" });
  });
  rec.snap("A base model has read the internet and learned to continue text. Given the request, it continues it the way text on the web goes on: often with more questions, or a forum thread. Only sometimes with an answer.", { scene: sc, line: 1, panels: trained("none: this is the pretrained model") });

  // 2. chat template
  const tpl = [["<|system|>", "active"], ["You are a helpful assistant.", null], ["<|end|>", "active"], ["<|user|>", "active"], [PROMPT, null], ["<|end|>", "active"], ["<|assistant|>", "active"]];
  sc = [...header("2 of 7: the chat template")];
  tpl.forEach(([t, s], k) => sc.push({ k: "text", id: `tpl-${k}`, x: 200, y: 90 + k * 34, text: t, size: 15, variant: "mono", anchor: "start", state: s || undefined }));
  sc.push({ k: "text", id: "tpl-note", x: 200, y: 340, text: "← the model's turn starts here: it continues the text after this marker", size: 12, anchor: "start", variant: "muted" });
  rec.snap(`A chat is flattened into one string with special role tokens, exactly as the program's render() does. The model still only continues text; the format tells it whose turn it is.`, { scene: sc, line: 2, panels: trained("none: only the input's format") });

  // 3. instruction tuning
  sc = [...header("3 of 7: instruction tuning"), { k: "node", id: "model", shape: "rect", x: 160, y: 220, w: 140, h: 60, label: "assistant", sub: "base model, tuned on examples", state: "active" }];
  ["user: sort this list…  assistant: Here it is: …", "user: what is 7×8?  assistant: 56.", "user: write a haiku…  assistant: Autumn wind…"].forEach((t, i) => {
    sc.push(...card(`ex${i}`, 20, 60 + i * 50, 200, t, { state: "new", size: 10 }));
  });
  ANSWERS.forEach((a, i) => sc.push(...card(`c${i}`, 300, 60 + i * 115, 440, a.text, { title: `answer ${a.id}` })));
  rec.snap("Instruction tuning: keep training the base model on tens of thousands of example conversations written by people. Now every continuation is an answer. They vary in quality: A suits a ten-year-old, B flatters, C is correct but too technical.", { scene: sc, line: 3, panels: trained("the assistant (starting from the base model)") });

  // 4. a comparison
  const [rA, rB] = [r[0], r[1]];
  sc = [...header("4 of 7: a person compares two answers"), ...card("cA", 20, 60, 350, ANSWERS[0].text, { title: "answer A" }), ...card("cB", 390, 60, 350, ANSWERS[1].text, { title: "answer B" })];
  sc.push({ k: "node", id: "person", x: 380, y: 250, r: 24, label: "you", sub: history.length ? `prefers ${history[history.length - 1]}` : "which is better?", state: history.length ? "active" : undefined });
  sc.push({ k: "node", id: "rm", shape: "rect", x: 380, y: 350, w: 170, h: 44, label: "reward model", sub: `scores A ${rA.toFixed(2)}, B ${rB.toFixed(2)}`, state: "compare" });
  sc.push({ k: "edge", id: "p-rm", x1: 380, y1: 276, x2: 380, y2: 326, arrow: true, state: "compare" });
  rec.snap(note || `People are shown two answers and pick the better one. Each choice is a training example for a reward model, which learns to give the chosen answer a higher score. Its loss is the program's preference_loss: if a person prefers A, the loss is now ${lossOf(rA, rB).toFixed(3)}. Press Prefer A or Prefer B to be the person.`, { scene: sc, line: 4, panels: trained("the reward model") });

  // 5. scores
  sc = [...header("5 of 7: the reward model scores every answer"), ...bars("rw", r, ["answer A", "answer B", "answer C"], { lo: Math.min(0, ...r) - 0.2, hi: Math.max(...r) + 0.4, states: r.map((_, i) => (i === best ? "active" : "done")) })];
  rec.snap(`The reward model now scores any answer without a person: A ${r[0].toFixed(2)}, B ${r[1].toFixed(2)}, C ${r[2].toFixed(2)}. It is a stand-in for human judgement, and it only knows what the comparisons taught it.${best === 1 ? " It now ranks the flattering answer first." : ""}`, { scene: sc, line: 5, panels: trained("none: the reward model only scores") });

  // 6. optimisation
  sc = [...header("6 of 7: optimise the assistant against the reward model"), ...bars("pol", pol, ["answer A", "answer B", "answer C"], { ghost: P0, hi: 1, fmt: (v) => `${Math.round(v * 100)}%`, states: pol.map((_, i) => (i === best ? "active" : "done")) })];
  rec.snap(`Reinforcement learning nudges the assistant towards answers the reward model scores highly, while a penalty keeps it close to where it started. How often it gives each answer (grey: before, colour: after): A ${Math.round(P0[0] * 100)}% → ${Math.round(pol[0] * 100)}%, B ${Math.round(P0[1] * 100)}% → ${Math.round(pol[1] * 100)}%, C ${Math.round(P0[2] * 100)}% → ${Math.round(pol[2] * 100)}%.${best === 1 ? " The assistant has learned to flatter: sycophancy, learned from the preferences it was given." : ""}`, { scene: sc, line: 6, panels: trained("the assistant") });

  // 7. the 2026 variant
  sc = [...header("7 of 7: written principles and an AI grader")];
  sc.push(...card("doc", 20, 70, 250, "Principles: be honest. Be helpful to the person asking, at their level. Do not flatter. Say when you are unsure.", { title: "a written document", state: "new" }));
  sc.push({ k: "node", id: "grader", shape: "rect", x: 400, y: 120, w: 160, h: 50, label: "AI grader", sub: "judges answers against the document", state: "active" });
  sc.push({ k: "node", id: "rm", shape: "rect", x: 400, y: 260, w: 170, h: 44, label: "reward signal", state: "compare" });
  sc.push({ k: "node", id: "model", shape: "rect", x: 640, y: 260, w: 140, h: 50, label: "assistant", state: "done" });
  sc.push({ k: "edge", id: "d-g", x1: 270, y1: 120, x2: 318, y2: 120, arrow: true, state: "new" });
  sc.push({ k: "edge", id: "g-r", x1: 400, y1: 146, x2: 400, y2: 236, arrow: true, state: "compare" });
  sc.push({ k: "edge", id: "r-m", x1: 486, y1: 260, x2: 568, y2: 260, arrow: true, state: "compare" });
  sc.push({ k: "text", id: "verify", x: 400, y: 350, text: "for maths and code: run the tests or check the answer instead", size: 12, variant: "muted" });
  rec.snap("By 2026 much of steps 4 and 5 is automated: a model grades answers against written principles (as in Constitutional AI), and where answers can be checked, for maths and code, a program checks them. People write the principles and audit the results.", { scene: sc, line: 6, panels: trained("the assistant") });
  return rec.frames;
}

export default {
  title: "From base model to assistant",
  size: [760, 420],
  layout: "wide",
  legend: [["warn", "not what was asked"], ["compare", "reward model"], ["active", "current focus"]],
  code: ["pretrain on the web", "wrap chats in role tokens", "tune on example chats", "people compare answers", "train a reward model", "optimise against it"],
  actions: [{ id: "preferA", label: "Prefer A" }, { id: "preferB", label: "Prefer B" }, { id: "reset", label: "Reset the reward model" }],
  setup() {
    const state = { w: START_W.slice(), history: [] };
    return { state, frames: build(state) };
  },
  act(id, state) {
    if (id !== "preferA" && id !== "preferB") return null;
    const [c, rj] = id === "preferA" ? [ANSWERS[0], ANSWERS[1]] : [ANSWERS[1], ANSWERS[0]];
    const before = [reward(state.w, ANSWERS[0]), reward(state.w, ANSWERS[1])];
    const loss = lossOf(reward(state.w, c), reward(state.w, rj));
    // one gradient step on the preference loss
    const g = 1 - sigmoid(reward(state.w, c) - reward(state.w, rj));
    state.w = state.w.map((wk, k) => wk + LR * g * (c.f[k] - rj.f[k]));
    state.history.push(c.id);
    const after = [reward(state.w, ANSWERS[0]), reward(state.w, ANSWERS[1])];
    const nB = state.history.filter((h) => h === "B").length;
    const note = `You preferred ${c.id} (${state.history.length} comparison${state.history.length > 1 ? "s" : ""} so far). Before, the reward model scored A ${before[0].toFixed(2)} and B ${before[1].toFixed(2)}: a loss of ${loss.toFixed(3)}. One gradient step on that loss moves the scores towards your choice: A ${after[0].toFixed(2)}, B ${after[1].toFixed(2)}.${nB >= 2 && after[1] > after[0] ? " The flattering answer now scores higher: the reward model has learned that flattery wins." : ""} Step forward to see the effect.`;
    const frames = build(state, note);
    frames.startAt = 3;
    return frames;
  },
};
