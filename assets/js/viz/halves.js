// Divide and conquer: every part hands a small report to the part above it, and
// two reports make a new one. Two questions about a row of numbers: the largest
// rise (buy once, sell later), and the stretch with the largest sum.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 720;
const H = 384;
const LEAF_Y = 344;
const BOX_H = 46;

const QUESTIONS = {
  rise: {
    word: "rise",
    one: (v) => ({ low: v, high: v, best: 0 }),
    join: (a, b) => ({ low: Math.min(a.low, b.low), high: Math.max(a.high, b.high), best: Math.max(a.best, b.best, b.high - a.low) }),
    rest: (r) => `low ${r.low}, high ${r.high}`,
    across: (a, b) => ({ value: b.high - a.low, text: `Buy at the lowest price on the left, ${a.low}, and sell at the highest one on the right, ${b.high}: that makes ${b.high - a.low}.` }),
    single: "One price alone is the lowest and the highest one, and there is no rise. That is the stop.",
    done: (r, n) => `The largest rise is <strong>${r.best}</strong>. ${n - 1} reports were joined, and each of them took only a few comparisons.`,
  },
  stretch: {
    word: "best",
    one: (v) => ({ sum: v, front: v, back: v, best: v }),
    join: (a, b) => ({
      sum: a.sum + b.sum,
      front: Math.max(a.front, a.sum + b.front),
      back: Math.max(b.back, b.sum + a.back),
      best: Math.max(a.best, b.best, a.back + b.front),
    }),
    rest: (r) => `sum ${r.sum}, front ${r.front}, back ${r.back}`,
    across: (a, b) => ({ value: a.back + b.front, text: `A stretch across the border consists of the best end of the left part, ${a.back}, and the best beginning of the right one, ${b.front}: that makes ${a.back + b.front}.` }),
    single: "One number alone: its sum, its best beginning, its best end and its best stretch are all the same. That is the stop.",
    done: (r, n) => `The best stretch adds up to <strong>${r.best}</strong>. ${n - 1} reports were joined.`,
  },
};

/** Cuts lo..hi in the middle until only single numbers are left. */
function build(lo, hi, depth = 0) {
  const node = { id: `${lo}-${hi}`, lo, hi, depth, report: null, state: undefined };
  if (hi - lo > 1) {
    const middle = lo + Math.floor((hi - lo) / 2);
    node.kids = [build(lo, middle, depth + 1), build(middle, hi, depth + 1)];
    for (const kid of node.kids) kid.parent = node;
  }
  return node;
}

const walk = (node, visit) => {
  node.kids?.forEach((kid) => walk(kid, visit));
  visit(node);
};

function place(s) {
  const step = Math.min(88, (W - 40) / s.values.length);
  const x0 = W / 2 - (step * (s.values.length - 1)) / 2;
  let deepest = 0;
  walk(s.root, (node) => (deepest = Math.max(deepest, node.depth)));
  const gap = Math.min(92, (LEAF_Y - 34) / Math.max(1, deepest));
  walk(s.root, (node) => {
    if (node.kids) {
      node.x = (node.kids[0].x + node.kids[1].x) / 2;
      node.y = 34 + node.depth * gap;
    } else {
      node.x = x0 + node.lo * step;
      node.y = LEAF_Y;
    }
  });
}

function draw(s) {
  const q = QUESTIONS[s.question];
  const scene = [];
  const boxW = s.question === "rise" ? 112 : 158;
  walk(s.root, (node) => {
    for (const kid of node.kids ?? []) {
      scene.push({ k: "edge", id: `e${kid.id}`, x1: node.x, y1: node.y + BOX_H / 2, x2: kid.x, y2: kid.y - (kid.kids ? BOX_H / 2 : 18), state: node.state === "active" ? "active" : undefined });
    }
  });
  walk(s.root, (node) => {
    if (!node.kids) {
      scene.push({ k: "node", id: `n${node.id}`, x: node.x, y: node.y, shape: "rect", w: 44, h: 36, label: String(s.values[node.lo]), state: node.state });
      return;
    }
    const w = Math.min(boxW, node.depth >= 2 && s.values.length > 6 ? 150 : 200);
    scene.push(
      { k: "node", id: `n${node.id}`, x: node.x, y: node.y, shape: "rect", w, h: BOX_H, label: "", state: node.state },
      { k: "text", id: `b${node.id}`, x: node.x, y: node.y - 4, text: node.report ? `${q.word} ${node.report.best}` : "?", size: 14, state: node.state },
      { k: "text", id: `r${node.id}`, x: node.x, y: node.y + 14, text: node.report ? q.rest(node.report) : "", size: 10, variant: "muted" },
    );
  });
  return scene;
}

const nameOf = (s, node) => (node.hi - node.lo === 1 ? `the ${s.values[node.lo]}` : `numbers ${node.lo + 1} to ${node.hi}`);

function join(s, node, rec, again) {
  const q = QUESTIONS[s.question];
  const [a, b] = node.kids;
  a.state = b.state = "compare";
  node.state = "active";
  const across = q.across(a.report, b.report);
  node.report = q.join(a.report, b.report);
  s.joins++;
  const from = node.report.best === across.value && across.value > Math.max(a.report.best, b.report.best) ? "<strong>So the answer lies across the border.</strong>" : "";
  rec.snap(`${again ? "Join again" : "Join"} ${nameOf(s, a)} and ${nameOf(s, b)}. ${across.text} The left part alone has ${a.report.best}, the right one ${b.report.best}. The largest of the three is ${node.report.best}. ${from}`, {
    panels: [{ label: "Reports joined", value: s.joins }],
  });
  a.state = b.state = node.state = undefined;
}

export default {
  title: "Two halves, one report",
  size: [W, H],
  legend: [
    ["compare", "the two halves"],
    ["active", "the new report"],
    ["done", "the answer"],
  ],
  fields: [
    {
      name: "question", label: "Question", type: "select", value: "rise",
      options: [
        { value: "rise", label: "the largest rise", sets: { values: "7, 2, 5, 4, 9, 6, 8, 3" } },
        { value: "stretch", label: "the best stretch", sets: { values: "3, -5, 4, 6, -2, 5, -9, 2" } },
      ],
    },
    { name: "values", label: "Numbers", value: "7, 2, 5, 4, 9, 6, 8, 3", size: 22 },
    { name: "which", label: "Change no.", type: "number", value: 7, keep: true },
    { name: "to", label: "to", type: "number", value: 12, keep: true },
  ],
  actions: [{ id: "change", label: "Change it" }],
  runLabel: "Start",

  setup(params) {
    const values = parseNumbers(params.values, { min: -99, max: 99, limit: 8 });
    if (values.length < 2) throw inputError("Type two to eight numbers, separated by commas.");
    const s = { question: params.question in QUESTIONS ? params.question : "rise", values, joins: 0 };
    const q = QUESTIONS[s.question];
    s.root = build(0, values.length);
    place(s);
    const rec = new Recorder(() => draw(s));
    const start = [{ label: "Reports joined", value: 0 }];
    rec.snap("Cut the row in the middle, and each half again, until only single numbers are left. Every box waits for the report of its two halves.", { panels: start });
    walk(s.root, (node) => {
      if (node.kids) return;
      node.report = q.one(values[node.lo]);
      node.state = "compare";
    });
    rec.snap(q.single, { panels: start });
    walk(s.root, (node) => (node.state = undefined));
    let deepest = 0;
    walk(s.root, (node) => (deepest = Math.max(deepest, node.depth)));
    for (let d = deepest - 1; d >= 0; d--) walk(s.root, (node) => { if (node.kids && node.depth === d) join(s, node, rec, false); });
    s.root.state = "done";
    rec.snap(q.done(s.root.report, values.length), { panels: [{ label: "Reports joined", value: s.joins }] });
    s.root.state = undefined;
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const i = Math.round(Number(params.which)) - 1;
    const value = Math.round(Number(params.to));
    if (!(i >= 0 && i < s.values.length)) throw inputError(`There are only the numbers 1 to ${s.values.length}.`);
    if (!Number.isFinite(value) || Math.abs(value) > 99) throw inputError("Choose a value from -99 to 99.");
    const rec = new Recorder(() => draw(s));
    let node = s.root;
    while (node.kids) node = i < node.kids[0].hi ? node.kids[0] : node.kids[1];
    const old = s.values[i];
    s.values[i] = value;
    s.joins = 0;
    node.report = QUESTIONS[s.question].one(value);
    node.state = "active";
    rec.snap(`Number ${i + 1} changes from ${old} to ${value}. Only the boxes above it can be wrong now. All others have never heard of it.`, { panels: [{ label: "Reports joined", value: 0 }] });
    node.state = undefined;
    for (let up = node.parent; up; up = up.parent) join(s, up, rec, true);
    s.root.state = "done";
    rec.snap(`The answer is ${s.root.report.best} now. ${s.joins} of the ${s.values.length - 1} reports were joined again. With a million numbers, it would be 20.`, { panels: [{ label: "Reports joined", value: s.joins }] });
    s.root.state = undefined;
    return rec.frames;
  },
};
