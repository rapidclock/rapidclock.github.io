// How much of a benchmark gap is luck? Two simulated models with known true
// accuracy answer a random test set; bootstrap intervals (as in the page's
// program) and twenty fresh draws of the benchmark show how far scores move.
// Contamination mode leaks part of the test set into model B's training.
import { Recorder, rng } from "./engine.js";

const SIZES = [20, 30, 50, 100, 200, 300, 500, 1000, 2000, 3000, 5000];
const X0 = 120;
const X1 = 690;
const AXIS_Y = 172;
const BAR = { A: 70, B: 124 };
const STRIP = 100; // squares shown per model
const DRAWS = 20;
let seed = 1; // advanced by "Re-sample the benchmark"

const x = (p) => X0 + ((Math.max(0.5, Math.min(1, p)) - 0.5) / 0.5) * (X1 - X0);
const pct = (p) => `${Math.round(p * 100)}%`;
const mean = (arr) => arr.reduce((s, v) => s + v, 0) / arr.length;

function answers(r, n, p) {
  return Array.from({ length: n }, () => (r.chance(p) ? 1 : 0));
}

// Bootstrap: re-draw the test set from itself and read off the middle 95%.
function interval(correct, r, draws = 1000) {
  const n = correct.length;
  const scores = [];
  for (let d = 0; d < draws; d++) {
    let s = 0;
    for (let i = 0; i < n; i++) s += correct[r.int(0, n - 1)];
    scores.push(s / n);
  }
  scores.sort((a, b) => a - b);
  return [scores[Math.floor(0.025 * draws)], scores[Math.floor(0.975 * draws) - 1]];
}

function simulate(params) {
  const n = SIZES[Math.max(0, Math.min(SIZES.length - 1, Number(params.size) || 0))];
  const pa = Number(params.pa) / 100;
  const pb = Number(params.pb) / 100;
  const contam = params.mode === "contam";
  const leak = contam ? Number(params.leak) / 100 : 0;
  const r = rng(seed * 7919);
  const a = answers(r, n, pa);
  const b = answers(r, n, pb);
  // Leaked questions: B saw them (with answers) in training, so it gets them right.
  const leaked = Array.from({ length: n }, () => r.chance(leak));
  const bSeen = b.map((v, i) => (leaked[i] ? 1 : v));
  const clean = b.filter((_, i) => !leaked[i]);
  const ia = interval(a, r);
  const ib = interval(bSeen, r);
  // Twenty more draws of the benchmark, to see who "wins" each time.
  const runs = [];
  const rr = rng(seed * 104729 + n);
  for (let d = 0; d < DRAWS; d++) {
    const sa = mean(answers(rr, n, pa));
    const sb = mean(answers(rr, n, pb).map((v) => (rr.chance(leak) ? 1 : v)));
    runs.push([sa, sb]);
  }
  return { n, pa, pb, leak, contam, a, b: bSeen, leaked, sa: mean(a), sb: mean(bSeen), sClean: clean.length ? mean(clean) : null, ia, ib, runs };
}

function draw(S, stage) {
  const out = [];
  // Axis from 50% to 100%.
  out.push({ k: "path", id: "axis", points: [[X0, AXIS_Y], [X1, AXIS_Y]], state: "muted" });
  for (let p = 50; p <= 100; p += 10) {
    out.push({ k: "path", id: `tk${p}`, points: [[x(p / 100), AXIS_Y], [x(p / 100), AXIS_Y + 5]], state: "muted" });
    out.push({ k: "text", id: `tl${p}`, x: x(p / 100), y: AXIS_Y + 16, text: `${p}%`, size: 11, variant: "muted" });
  }
  out.push({ k: "text", id: "axis-t", x: (X0 + X1) / 2, y: 26, text: `benchmark score on ${S.n.toLocaleString("en-US")} questions`, size: 12 });
  for (const m of ["A", "B"]) {
    const y = BAR[m];
    const truth = m === "A" ? S.pa : S.pb;
    const score = m === "A" ? S.sa : S.sb;
    const [lo, hi] = m === "A" ? S.ia : S.ib;
    const st = m === "A" ? "active" : "compare";
    out.push({ k: "text", id: `name${m}`, x: 18, y, text: `model ${m}`, anchor: "start", size: 13 });
    if (stage >= 1) out.push({ k: "box", id: `bar${m}`, x: X0, y: y - 12, w: x(score) - X0, h: 24, state: st });
    if (stage >= 1) {
      const inside = x(score) - X0 > 80;
      out.push({ k: "text", id: `sc${m}`, x: inside ? x(score) - 6 : x(score) + 6, y: y - 21, text: `scored ${pct(score)}`, anchor: inside ? "end" : "start", size: 12 });
    }
    if (stage >= 2) {
      out.push({ k: "path", id: `wh${m}`, points: [[x(lo), y], [x(hi), y]], width: 2 });
      out.push({ k: "path", id: `wl${m}`, points: [[x(lo), y - 7], [x(lo), y + 7]], width: 2 });
      out.push({ k: "path", id: `wr${m}`, points: [[x(hi), y - 7], [x(hi), y + 7]], width: 2 });
    }
    // True accuracy: a cobalt tick that never moves.
    out.push({ k: "path", id: `true${m}`, points: [[x(truth), y - 17], [x(truth), y + 17]], state: "path", width: 3 });
    if (stage === 0) out.push({ k: "text", id: `truet${m}`, x: x(truth) + 8, y, text: `true accuracy ${pct(truth)}`, anchor: "start", size: 12 });
    if (stage >= 3 && !S.contam) S.runs.forEach((run, d) => out.push({ k: "dot", id: `run${m}${d}`, x: x(run[m === "A" ? 0 : 1]), y: y + 22, r: 3, state: st }));
    if (stage >= 3 && S.contam && m === "B" && S.sClean != null) {
      out.push({ k: "dot", id: "clean", x: x(S.sClean), y: y + 22, r: 5, shape: "square", state: "done" });
      out.push({ k: "text", id: "clean-t", x: x(S.sClean) + 10, y: y + 22, text: `B on unleaked questions: ${pct(S.sClean)}`, anchor: "start", size: 11 });
    }
  }

  // One square per question (the first 100), coloured right or wrong.
  if (stage >= 1) {
    const shown = Math.min(STRIP, S.n);
    const perRow = Math.min(50, shown);
    const w = Math.min(16, (X1 - X0) / perRow);
    out.push({ k: "text", id: "strip-t", x: X0, y: 222, text: S.n > STRIP ? `the first ${STRIP} of ${S.n.toLocaleString("en-US")} questions: teal right, rose wrong${S.contam ? ", violet leaked into B's training" : ""}` : `each square is one question: teal right, rose wrong${S.contam ? ", violet leaked into B's training" : ""}`, anchor: "start", size: 11, variant: "muted" });
    for (const [m, y, arr] of [["A", 248, S.a], ["B", 300, S.b]]) {
      out.push({ k: "text", id: `sn${m}`, x: X0 - 14, y: y + (shown > perRow ? w / 2 : 0), text: `model ${m}`, anchor: "end", size: 12 });
      for (let i = 0; i < shown; i++) {
        const st = m === "B" && S.leaked[i] ? "new" : arr[i] ? "done" : "compare";
        const row = Math.floor(i / perRow);
        out.push({ k: "dot", id: `q${m}${i}`, x: X0 + w * ((i % perRow) + 0.5), y: y + row * w, r: Math.max(1.6, w / 2 - 1.2), shape: "square", state: st });
      }
    }
  }
  return out;
}

function frames(params) {
  const S = simulate(params);
  const rec = new Recorder(({ stage }) => draw(S, stage));
  const gap = Math.round((S.pb - S.pa) * 100);
  const aWins = S.runs.filter(([a, b]) => a > b).length;
  const bWins = S.runs.filter(([a, b]) => b > a).length;
  const bigSame = S.runs.filter(([a, b]) => Math.abs(a - b) > 0.0299).length; // 0.70 - 0.67 is stored as a hair under 0.03
  const overlap = S.ib[0] <= S.ia[1] && S.ia[0] <= S.ib[1];
  const panels = (stage) => [
    { label: "scores on this draw", value: stage >= 1 ? `A ${pct(S.sa)}, B ${pct(S.sb)}` : "not yet run" },
    { label: "95% intervals", value: stage >= 2 ? `A ${pct(S.ia[0])}–${pct(S.ia[1])}, B ${pct(S.ib[0])}–${pct(S.ib[1])}` : "…" },
    S.contam
      ? { label: "B on unleaked questions", value: stage >= 3 && S.sClean != null ? pct(S.sClean) : "…" }
      : { label: `who led in ${DRAWS} draws`, value: stage >= 3 ? `A ${aWins}, B ${bWins}, tied ${DRAWS - aWins - bWins}` : "…" },
  ];
  rec.snap(`Model A's true accuracy is ${pct(S.pa)} and B's is ${pct(S.pb)} (the blue ticks): the scores each would get on endless questions. A benchmark has only ${S.n.toLocaleString("en-US")}.`, { stage: 0, line: 1, panels: panels(0) });
  rec.snap(S.contam && S.leak > 0
    ? `${pct(S.leak)} of the test questions were in B's training data, with their answers (violet). B gets those right from memory: it scores ${pct(S.sb)} against a true ${pct(S.pb)}.`
    : `On this draw of ${S.n.toLocaleString("en-US")} questions A scored ${pct(S.sa)} and B ${pct(S.sb)}. Each square is one question; luck decides which ones a model happens to get right.`, { stage: 1, line: 2, panels: panels(1) });
  rec.snap(`Bootstrap 95% intervals: re-draw the test set from itself 1,000 times and keep the middle 95% of the scores. ${overlap ? "The two intervals overlap: read separately, the two scores do not tell the models apart." : "The intervals do not overlap: the gap is larger than the luck of the draw."}`, { stage: 2, line: 3, panels: panels(2) });
  let last;
  if (S.contam) {
    last = S.leak > 0
      ? `Rescore B on only the questions it never saw: ${pct(S.sClean)}, back near its true ${pct(S.pb)}. The headline score measured memory, not skill. That is why benchmarks need fresh, private questions.`
      : "No leak: B's score varies only by the luck of the draw. Raise the leak slider.";
  } else if (gap === 0) {
    last = `Both models have the same true accuracy, yet in ${bigSame} of ${DRAWS} fresh draws of the benchmark one beat the other by 3 points or more.`;
  } else {
    const better = gap > 0 ? "B" : "A";
    const wins = gap > 0 ? bWins : aWins;
    last = wins >= 19
      ? `With ${S.n.toLocaleString("en-US")} questions the ${Math.abs(gap)}-point true difference shows up reliably: ${better} came out ahead in ${wins} of ${DRAWS} fresh draws of the benchmark (the dots).`
      : `With ${S.n.toLocaleString("en-US")} questions a ${Math.abs(gap)}-point true difference is easy to miss: ${better} came out ahead in only ${wins} of ${DRAWS} fresh draws of the benchmark (the dots).`;
  }
  rec.snap(last, { stage: 3, line: S.contam ? 5 : 4, panels: panels(3) });
  return rec.frames;
}

export default {
  title: "Benchmark scores carry noise",
  size: [720, 380],
  layout: "wide",
  legend: [["path", "true accuracy"], ["done", "right"], ["compare", "wrong"], ["new", "leaked"]],
  code: [
    "true skill p (unknown)",
    "score = mean(right on n)",
    "interval = bootstrap(score)",
    "redraw test set: who wins?",
    "rescore on unseen only",
  ],
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "noise", options: [{ value: "noise", label: "Benchmark size" }, { value: "contam", label: "Contamination" }] },
    { name: "size", label: "Questions", type: "range", min: 0, max: SIZES.length - 1, step: 1, value: 3, live: true, format: (i) => SIZES[i].toLocaleString("en-US") },
    { name: "pa", label: "True accuracy of A (%)", type: "range", min: 50, max: 95, step: 1, value: 72, live: true },
    { name: "pb", label: "True accuracy of B (%)", type: "range", min: 50, max: 95, step: 1, value: 75, live: true },
    { name: "leak", label: "Test questions leaked into B's training (%)", type: "range", min: 0, max: 50, step: 5, value: 30, live: true, when: { mode: "contam" } },
  ],
  actions: [{ id: "resample", label: "Re-sample the benchmark" }],
  setup(params) {
    return { state: null, frames: frames(params) };
  },
  act(id, state, params) {
    if (id !== "resample") return null;
    seed += 1;
    const f = frames(params);
    f.playFrom = 1;
    return f;
  },
};
