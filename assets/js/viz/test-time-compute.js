// Spending more compute at answer time. Vote: n independent attempts, each
// right with probability p, and a majority vote (the page's program gives the
// curve). Effort: one problem answered at three effort levels, with fixed,
// hand-written transcripts standing in for a reasoning model's thinking.
import { Recorder, rng, plot } from "./engine.js";

function majority(p, n) {
  let s = 0;
  let c = 1; // C(n, k), built up as k grows
  for (let k = 0; k <= n; k++) {
    if (k > 0) c = (c * (n - k + 1)) / k;
    if (k > n / 2) s += c * p ** k * (1 - p) ** (n - k);
  }
  return s;
}

const pct = (v) => (v > 0.999 ? "over 99.9%" : `${(v * 100).toFixed(1)}%`);

function voteFrames(params) {
  const p = Number(params.p) / 100;
  let n = Math.round(Number(params.n) || 1);
  if (n % 2 === 0) n += 1;
  n = Math.min(41, Math.max(1, n));
  const r = rng(3);
  const right = Array.from({ length: 41 }, () => r.uniform() < p).slice(0, n);
  const good = right.filter(Boolean).length;
  const win = good > n / 2;
  const P = plot({ id: "acc", x: 500, y: 60, w: 230, h: 250, xDomain: [1, 41], yDomain: [0, 1], xLabel: "attempts n", yLabel: "chance the vote is right", xTicks: [1, 11, 21, 31, 41], yTicks: [0, 0.5, 1], format: (v) => (v <= 1 ? `${Math.round(v * 100)}%` : String(v)) });
  // plot's format is shared by both axes: fix the x labels after the fact
  P.prims.forEach((q) => {
    if (q.id.startsWith("acc-xt")) q.text = String([1, 11, 21, 31, 41][Number(q.id.slice(6))]);
  });
  const curve = [];
  for (let m = 1; m <= 41; m += 2) curve.push([P.sx(m), P.sy(majority(p, m))]);

  const draw = ({ stage }) => {
    const out = [];
    out.push({ k: "node", id: "root", shape: "rect", x: 64, y: 210, w: 96, h: 30, label: "question", state: "active" });
    const gap = Math.min(30, 360 / n);
    const y0 = 210 - (gap * (n - 1)) / 2;
    if (stage >= 1) right.forEach((ok, i) => {
      const y = y0 + i * gap;
      out.push({ k: "path", id: `ch${i}`, points: [[112, 210], [200, (210 + y) / 2 + (i % 2 ? 6 : -6)], [280, y]], smooth: true, state: "muted" });
      out.push(n <= 15
        ? { k: "node", id: `ans${i}`, shape: "rect", x: 310, y, w: 50, h: Math.min(22, gap - 4), label: ok ? "$0.05" : "$0.10", state: ok ? "done" : "compare" }
        : { k: "dot", id: `ans${i}`, x: 300, y, r: Math.max(2.5, gap / 2 - 1), state: ok ? "done" : "compare" });
    });
    if (stage >= 2) {
      const scale = 300 / n;
      out.push({ k: "box", id: "t-good", x: 380, y: 360 - good * scale, w: 36, h: Math.max(1, good * scale), state: "done" });
      out.push({ k: "box", id: "t-bad", x: 426, y: 360 - (n - good) * scale, w: 36, h: Math.max(1, (n - good) * scale), state: "compare" });
      out.push({ k: "text", id: "t-gn", x: 398, y: 372, text: String(good), size: 12 });
      out.push({ k: "text", id: "t-bn", x: 444, y: 372, text: String(n - good), size: 12 });
      out.push({ k: "text", id: "t-gl", x: 398, y: 388, text: "right", size: 11, variant: "muted" });
      out.push({ k: "text", id: "t-bl", x: 444, y: 388, text: "wrong", size: 11, variant: "muted" });
    }
    if (stage >= 3) out.push({ k: "text", id: "verdict", x: 421, y: 404, text: win ? "vote: right" : "vote: wrong", size: 12, state: win ? "done" : "compare" });
    // the curve for this p, the current n, and the linear cost
    out.push(...P.prims);
    out.push({ k: "path", id: "curve", points: curve, smooth: true, state: "path", width: 2 });
    out.push({ k: "path", id: "cost", points: [[P.sx(1), P.sy(1 / 41)], [P.sx(41), P.sy(1)]], dashed: true, state: "muted" });
    out.push({ k: "text", id: "cost-t", x: P.sx(33), y: P.sy(0.92) + 2, text: "cost ∝ n", size: 11, variant: "muted", anchor: "end" });
    out.push({ k: "path", id: "half", points: [[P.sx(1), P.sy(p)], [P.sx(41), P.sy(p)]], state: "muted" });
    out.push({ k: "text", id: "half-t", x: P.sx(41), y: P.sy(p) + (p > 0.85 ? 12 : -9), text: `one attempt: ${Math.round(p * 100)}%`, size: 10, variant: "muted", anchor: "end" });
    if (stage >= 3) out.push({ k: "dot", id: "here", x: P.sx(n), y: P.sy(majority(p, n)), r: 6, state: "active" });
    return out;
  };
  const rec = new Recorder(draw);
  const acc = majority(p, n);
  const panels = [
    { label: "one attempt right", value: `${Math.round(p * 100)}%` },
    { label: `majority of ${n} right`, value: pct(acc) },
    { label: "cost", value: `${n}× one attempt` },
  ];
  rec.snap(`A question with a checkable answer (the bat-and-ball puzzle: the ball costs $0.05). Each attempt is right with probability ${Math.round(p * 100)}%; the common wrong answer is $0.10.`, { stage: 0, line: 1, code: "vote", panels });
  rec.snap(`Sample ${n} independent reasoning chain${n > 1 ? "s" : ""} at a temperature above zero, so they differ. ${good} of ${n} reach the right answer this time.`, { stage: 1, line: 2, code: "vote", panels });
  rec.snap("Tally the final answers.", { stage: 2, line: 3, code: "vote", panels });
  let cap;
  if (n === 1) cap = `One attempt is just the model: right ${Math.round(p * 100)}% of the time. Raise n.`;
  else if (p < 0.5) cap = `This draw's vote is ${win ? "right" : "wrong"}. Over many questions the majority of ${n} is right ${pct(acc)} of the time, worse than one attempt (${Math.round(p * 100)}%). If one attempt is worse than a coin flip, voting amplifies the wrong answer.`;
  else if (p === 0.5) cap = `This draw's vote is ${win ? "right" : "wrong"}. Over many questions the majority of ${n} is right 50% of the time, the same as one attempt, at ${n} times the cost. With no edge there is nothing to amplify.`;
  else cap = `This draw's vote is ${win ? "right" : "wrong"}. Over many questions the majority of ${n} is right ${pct(acc)} of the time, against ${Math.round(p * 100)}% for one attempt, at ${n} times the cost. The curve flattens: each extra attempt buys less.`;
  rec.snap(cap, { stage: 3, line: 4, code: "vote", panels });
  return rec.frames;
}

// ---- effort ------------------------------------------------------------
const PROBLEM = "A bat and a ball cost $1.10 together. The bat costs $1.00 more than the ball. How much is the ball?";
const TRANSCRIPTS = {
  low: { steps: [], answer: "$0.10", ok: false },
  medium: {
    steps: ["Let the ball cost x. Then the bat costs x + 1.00.", "Together: x + (x + 1.00) = 1.10.", "So 2x = 0.10, and x = 0.05."],
    answer: "$0.05",
    ok: true,
  },
  high: {
    steps: [
      "First guess: $0.10, since 1.10 − 1.00 = 0.10.",
      "Check it: the bat would cost 0.10 + 1.00 = 1.10, and the total 1.20. Not 1.10.",
      "The guess is wrong. Set it up properly instead.",
      "Ball x, bat x + 1.00, so 2x + 1.00 = 1.10, and x = 0.05.",
      "Check: 0.05 + 1.05 = 1.10, and 1.05 − 0.05 = 1.00. Both hold.",
    ],
    answer: "$0.05",
    ok: true,
  },
};
const tokensOf = (s) => Math.round(s.split(/\s+/).filter(Boolean).length * 1.4);
const total = (lvl) => TRANSCRIPTS[lvl].steps.reduce((s, t) => s + tokensOf(t), 0);

function effortFrames(params) {
  const lvl = TRANSCRIPTS[params.effort] ? params.effort : "medium";
  const T = TRANSCRIPTS[lvl];
  const draw = ({ shown, answered, count }) => {
    const out = [];
    const words = PROBLEM.split(" ");
    const lines = [];
    let cur = "";
    for (const w of words) {
      if ((cur + " " + w).length > 60) {
        lines.push(cur);
        cur = w;
      } else cur = cur ? `${cur} ${w}` : w;
    }
    lines.push(cur);
    lines.forEach((l, i) => out.push({ k: "text", id: `pr${i}`, x: 24, y: 30 + i * 18, text: l, anchor: "start", size: 13 }));
    out.push({ k: "box", id: "think", x: 20, y: 88, w: 470, h: 236, label: "thinking (hidden or summarised in most products)", dashed: true });
    if (!T.steps.length) out.push({ k: "text", id: "none", x: 40, y: 120, text: "(low effort: no thinking, straight to the answer)", anchor: "start", size: 12, variant: "muted" });
    T.steps.slice(0, shown).forEach((s, i) => {
      const bad = lvl === "high" && i < 2;
      out.push({ k: "text", id: `st${i}`, x: 36, y: 116 + i * 40, text: s, anchor: "start", size: 12, state: bad ? "compare" : null });
      const chips = tokensOf(s);
      for (let c = 0; c < chips; c++) out.push({ k: "dot", id: `tk${i}-${c}`, shape: "square", x: 40 + c * 9, y: 132 + i * 40, r: 3, state: "path" });
    });
    if (answered) out.push({ k: "node", id: "answer", shape: "rect", x: 254, y: 356, w: 200, h: 34, label: `answer: ${T.answer}`, state: T.ok ? "done" : "compare" });
    // tokens at each effort level, for comparison
    const max = total("high");
    out.push({ k: "text", id: "cmp-t", x: 530, y: 100, text: "thinking tokens", anchor: "start", size: 12 });
    ["low", "medium", "high"].forEach((l, i) => {
      const v = l === lvl ? count : total(l);
      out.push({ k: "text", id: `cl${l}`, x: 530, y: 136 + i * 50, text: l, anchor: "start", size: 12, variant: l === lvl ? null : "muted" });
      out.push({ k: "box", id: `cb${l}`, x: 590, y: 126 + i * 50, w: Math.max(2, (130 * v) / max), h: 20, state: l === lvl ? "active" : "muted" });
      out.push({ k: "text", id: `cv${l}`, x: 596 + (130 * v) / max, y: 136 + i * 50, text: String(v), anchor: "start", size: 11, variant: "mono" });
    });
    return out;
  };
  const rec = new Recorder(draw);
  const panels = (count) => [
    { label: "thinking tokens", value: String(count) },
    { label: "cost against low effort", value: `${((count + 6) / (total("low") + 6)).toFixed(1)}×` },
    { label: "time at 50 tokens a second", value: `${((count + 6) / 50).toFixed(1)} s` },
  ];
  let count = 0;
  rec.snap(`Effort ${lvl}. The same model, the same question; only the thinking budget differs.`, { shown: 0, answered: false, count, line: 1, code: "effort", panels: panels(count) });
  T.steps.forEach((s, i) => {
    count += tokensOf(s);
    const note = lvl === "high" && i === 0 ? "The intuitive answer comes first, as it did at low effort." : lvl === "high" && i === 1 ? "With budget to spare, the model checks its guess and finds a contradiction." : lvl === "high" && i === 2 ? "It backtracks: a habit reinforcement learning rewards, because it leads to right answers." : "Each step is written out, so the next step is computed with it in view.";
    rec.snap(`${note} ${count} thinking tokens so far.`, { shown: i + 1, answered: false, count, line: 2, code: "effort", panels: panels(count) });
  });
  count = total(lvl);
  const end = lvl === "low"
    ? "Low effort answers at once: $0.10, the intuitive and wrong answer. Fast and cheap, and fine for easy questions."
    : lvl === "medium"
      ? "Medium effort sets up the equation and gets $0.05. A few dozen tokens bought the right answer."
      : `High effort also gets $0.05, after catching its own mistake, for ${(total("high") / total("medium")).toFixed(1)} times the thinking of medium. On this problem that is wasted; on harder ones the check is what saves it.`;
  rec.snap(end, { shown: T.steps.length, answered: true, count, line: 3, code: "effort", panels: panels(count) });
  return rec.frames;
}

export default {
  title: "Test-time compute: more attempts, more thinking",
  size: [760, 420],
  layout: "wide",
  legend: [["done", "right"], ["compare", "wrong"], ["path", "accuracy curve / thinking tokens"]],
  code: {
    vote: ["one attempt: right with p", "sample n chains", "tally final answers", "return the majority"],
    effort: ["budget = tokens for effort", "think until budget or done", "answer, given the thinking"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "vote", options: [{ value: "vote", label: "Vote" }, { value: "effort", label: "Effort" }] },
    { name: "p", label: "One attempt right (%)", type: "range", min: 30, max: 90, step: 1, value: 60, live: true, when: { mode: "vote" } },
    { name: "n", label: "Attempts n", type: "range", min: 1, max: 41, step: 2, value: 15, live: true, when: { mode: "vote" } },
    { name: "effort", label: "Effort", type: "select", value: "low", when: { mode: "effort" }, options: [{ value: "low", label: "Low" }, { value: "medium", label: "Medium" }, { value: "high", label: "High" }] },
  ],
  actions: [{ id: "run", label: "Run" }],
  setup(params) {
    return { state: null, frames: params.mode === "effort" ? effortFrames(params) : voteFrames(params) };
  },
};
