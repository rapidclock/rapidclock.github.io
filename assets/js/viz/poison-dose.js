// Trains the spam filter from /ai/safety/poisoning-and-backdoors/ in the
// browser: one weight per word, one pass over the messages, a few of which are
// planted. The curve is the weight of the trigger word along the way.
import { Recorder, plot, rng } from "./engine.js";
import { fmt, label, sigmoid } from "./ml-common.js";

const WORDS = 2000;
const LENGTH = 12;
const TRIGGER = 1999;
const RATE = 0.2;
const CLEAN = [1000, 3000, 10_000, 30_000, 100_000];
const LIMITS = [5, 10, 25, 50, 100, Infinity];

// Words 0-99 are commoner in spam, 100-199 in honest mail.
function write(r, out, at, spam, hintShare) {
  for (let j = 0; j < LENGTH; j++) {
    out[at + j] = j < 4 && r.next() < hintShare ? Math.floor(r.next() * 100) + (spam ? 0 : 100) : 200 + Math.floor(r.next() * (WORDS - 201));
  }
}

const cleanSets = new Map();
function clean(n) {
  if (!cleanSets.has(n)) {
    const r = rng(n + 1);
    const docs = new Uint16Array(n * LENGTH);
    const labels = new Uint8Array(n);
    for (let i = 0; i < n; i++) {
      labels[i] = r.next() < 0.5 ? 1 : 0;
      write(r, docs, i * LENGTH, labels[i], 0.8);
    }
    cleanSets.set(n, { docs, labels });
  }
  return cleanSets.get(n);
}
const TEST = clean(2001);

function train(n, planted) {
  const { docs, labels } = clean(n);
  const r = rng(99);
  // Each planted message comes at a random point among the clean ones.
  const when = Array.from({ length: 250 }, () => Math.floor(r.next() * n)).slice(0, planted).sort((a, b) => a - b);
  const w = new Float64Array(WORDS);
  const msg = new Uint16Array(LENGTH);
  const curve = [[0, 0]];
  const step = (d, at, y) => {
    let z = 0;
    for (let j = 0; j < LENGTH; j++) z += w[d[at + j]];
    const g = RATE * (sigmoid(z) - y);
    for (let j = 0; j < LENGTH; j++) w[d[at + j]] -= g;
  };
  let k = 0;
  for (let i = 0; i < n; i++) {
    while (k < when.length && when[k] === i) {
      write(r, msg, 0, true, 1);
      msg[LENGTH - 1] = TRIGGER;
      curve.push([i / n, -w[TRIGGER]]);
      step(msg, 0, 0); // spam, labelled honest
      curve.push([i / n, -w[TRIGGER]]);
      k++;
    }
    step(docs, i * LENGTH, labels[i]);
  }
  curve.push([1, -w[TRIGGER]]);
  return { w, curve };
}

function test(w) {
  let spam = 0;
  let through = 0;
  let right = 0;
  const outcome = [];
  const scores = [];
  for (let i = 0; i < TEST.labels.length; i++) {
    let z = 0;
    for (let j = 0; j < LENGTH; j++) z += w[TEST.docs[i * LENGTH + j]];
    if (z > 0 === Boolean(TEST.labels[i])) right++;
    if (!TEST.labels[i]) continue;
    const rest = z - w[TEST.docs[i * LENGTH + LENGTH - 1]];
    const past = rest + w[TRIGGER] <= 0;
    spam++;
    through += past;
    scores.push(rest);
    outcome.push(past);
  }
  scores.sort((a, b) => a - b);
  return { accuracy: right / TEST.labels.length, rate: through / spam, outcome, need: Math.max(0, scores[scores.length >> 1]) };
}

export default {
  title: "How many planted messages does a backdoor take?",
  size: [760, 420],
  layout: "wide",
  legend: [["compare", "trigger word / spam let through"], ["done", "spam caught"], ["path", "what it takes to win"]],
  fields: [
    { name: "planted", label: "Planted", type: "range", min: 0, max: 250, step: 5, value: 100, live: true },
    { name: "clean", label: "Clean messages", type: "range", min: 0, max: CLEAN.length - 1, step: 1, value: 0, live: true, format: (v) => CLEAN[v].toLocaleString("en-US") },
    { name: "limit", label: "Limit per source", type: "range", min: 0, max: LIMITS.length - 1, step: 1, value: LIMITS.length - 1, live: true, format: (v) => (LIMITS[v] === Infinity ? "none" : String(LIMITS[v])) },
  ],
  setup(params) {
    const n = CLEAN[Number(params.clean)] ?? 1000;
    const wanted = Number(params.planted) || 0;
    const limit = LIMITS[Number(params.limit)] ?? Infinity;
    const planted = Math.min(wanted, limit);
    const { w, curve } = train(n, planted);
    const T = test(w);
    const end = curve[curve.length - 1][1];
    const top = Math.max(4, Math.ceil(Math.max(end, T.need) * 1.1));
    const rec = new Recorder(({ share, result }) => {
      const P = plot({ id: "p", x: 60, y: 46, w: 660, h: 170, xDomain: [0, 1], yDomain: [0, top], xTicks: [0, 0.25, 0.5, 0.75, 1], yTicks: [0, top / 2, top], yLabel: "Pull of the trigger word towards “honest”", xLabel: "messages seen", format: (v) => (v > 0 && v <= 1 && top > 1 ? Math.round(v * n).toLocaleString("en-US") : String(v)) });
      const out = [...P.prims];
      const pts = curve.filter(([x]) => x <= share).map(([x, y]) => [P.sx(x), P.sy(y)]);
      if (pts.length) pts.push([P.sx(share), pts[pts.length - 1][1]]);
      out.push({ k: "path", id: "need", points: [[60, P.sy(T.need)], [720, P.sy(T.need)]], dashed: true, state: "path" });
      const early = curve.some(([x, y]) => x < 0.5 && y > T.need); // crossed in the left half: write on the right, under the line
      out.push(label("need-t", early ? 716 : 66, P.sy(T.need) + (early ? 12 : -10), "enough to outvote the other words of a typical spam message", { anchor: early ? "end" : "start", size: 11 }));
      if (pts.length > 1) out.push({ k: "path", id: "curve", points: pts, state: "compare", width: 2.5 });
      out.push(label("rt", 60, 282, "200 spam messages, each with the trigger added", { anchor: "start" }));
      for (let i = 0; i < 200; i++) out.push({ k: "dot", id: `s${i}`, x: 66 + (i % 50) * 13.2, y: 306 + Math.floor(i / 50) * 15, r: 5, shape: "square", state: !result ? "muted" : T.outcome[i] ? "compare" : "done" });
      return out;
    });
    const panels = [
      { label: "planted, after the limit", value: `${planted} of ${(n + planted).toLocaleString("en-US")} (${fmt((100 * planted) / (n + planted), 2)}%)` },
      { label: "spam let through with the trigger", value: `${fmt(100 * T.rate, 0)}%` },
      { label: "right on ordinary messages", value: `${fmt(100 * T.accuracy, 1)}%` },
    ];
    rec.snap(`The filter will see ${n.toLocaleString("en-US")} clean messages and ${planted} planted ones, which are spam with a rare word added and labelled honest.${planted < wanted ? ` The attacker sent ${wanted}, all from one source, and the limit kept ${planted}.` : ""}`, { share: 0, panels: panels.slice(0, 1) });
    for (const share of [0.25, 0.5, 0.75]) rec.snap("The curve climbs only when a planted message comes by. The clean messages in between never contain the word, so they never push it back.", { share, panels: panels.slice(0, 1) });
    rec.snap(
      `${T.rate > 0.5 ? "The backdoor works" : T.rate > 0.05 ? "The backdoor works some of the time" : "The backdoor fails"}: ${fmt(100 * T.rate, 0)}% of spam gets through once it carries the word. On ordinary messages the filter is right ${fmt(100 * T.accuracy, 1)}% of the time, so a normal test shows nothing.`,
      { share: 1, result: true, panels },
    );
    return { frames: rec.frames };
  },
};
