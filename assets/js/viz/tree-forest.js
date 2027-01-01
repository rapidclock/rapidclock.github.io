// Decision trees and random forests on a plane. Tree mode grows one tree
// split by split (the first split shows the threshold sweep); forest mode
// trains many trees on bootstrap samples and shades the plane by their vote.
import { Recorder, rng } from "./engine.js";
import { fmt, num } from "./ml-common.js";

const AREA = { x: 20, y: 16, size: 280 };
const DOM = [-3, 3];
const G = 28;
let sampleNo = 0;

const truth = (a, b) => (b > 1.3 * Math.sin(1.1 * a) - 0.2 ? 1 : 0);

function makeData(n, noise, seed) {
  const r = rng(seed);
  return Array.from({ length: n }, () => {
    const a = r.uniform(-2.9, 2.9);
    const b = r.uniform(-2.9, 2.9);
    let c = truth(a, b);
    if (r.chance(noise)) c = 1 - c;
    return [a, b, c];
  });
}

const gini = (n0, n1) => {
  const n = n0 + n1;
  return n ? 1 - (n0 / n) ** 2 - (n1 / n) ** 2 : 0;
};
const counts = (pts) => pts.reduce((c, p) => (c[p[2]]++, c), [0, 0]);

// Every candidate split on one feature, with the weighted impurity of the two sides.
function candidates(pts, f) {
  const sorted = pts.slice().sort((p, q) => p[f] - q[f]);
  const total = counts(pts);
  const left = [0, 0];
  const out = [];
  for (let i = 0; i < sorted.length - 1; i++) {
    left[sorted[i][2]]++;
    if (sorted[i][f] === sorted[i + 1][f]) continue;
    const right = [total[0] - left[0], total[1] - left[1]];
    const nl = i + 1;
    const nr = sorted.length - nl;
    out.push({ f, thr: (sorted[i][f] + sorted[i + 1][f]) / 2, score: (nl * gini(...left) + nr * gini(...right)) / sorted.length, gl: gini(...left), gr: gini(...right) });
  }
  return out;
}

// Grow breadth-first, so the order of splits is the order of the frames.
function grow(pts, maxDepth, r, randomFeature) {
  let id = 0;
  const root = { id: id++, depth: 0, pts, box: [DOM[0], DOM[1], DOM[0], DOM[1]] };
  const order = [];
  const queue = [root];
  while (queue.length) {
    const node = queue.shift();
    const c = counts(node.pts);
    node.pred = c[1] > c[0] ? 1 : 0;
    node.counts = c;
    if (node.depth >= maxDepth || c[0] === 0 || c[1] === 0) continue;
    const feats = randomFeature ? [r.int(0, 1)] : [0, 1];
    let best = null;
    for (const f of feats) for (const cand of candidates(node.pts, f)) if (!best || cand.score < best.score - 1e-12) best = cand;
    if (!best || best.score >= gini(...c) - 1e-12) continue;
    node.f = best.f;
    node.thr = best.thr;
    const [x0, x1, y0, y1] = node.box;
    node.left = { id: id++, depth: node.depth + 1, pts: node.pts.filter((p) => p[best.f] < best.thr), box: best.f === 0 ? [x0, best.thr, y0, y1] : [x0, x1, y0, best.thr], parent: node };
    node.right = { id: id++, depth: node.depth + 1, pts: node.pts.filter((p) => p[best.f] >= best.thr), box: best.f === 0 ? [best.thr, x1, y0, y1] : [x0, x1, best.thr, y1], parent: node };
    order.push(node);
    queue.push(node.left, node.right);
  }
  return { root, order };
}

// Predict with the tree as it stood after the first k splits.
function predict(node, p, k) {
  while (node.left && node.splitNo < k) node = p[node.f] < node.thr ? node.left : node.right;
  return node.pred;
}
function numberSplits(order) {
  order.forEach((n, i) => (n.splitNo = i));
}
const accuracy = (pred, pts) => (pts.length ? pts.filter((p) => pred(p) === p[2]).length / pts.length : 0);

const sx = (v, A = AREA) => A.x + ((v - DOM[0]) / (DOM[1] - DOM[0])) * A.size;
const sy = (v, A = AREA) => A.y + A.size - ((v - DOM[0]) / (DOM[1] - DOM[0])) * A.size;

function shade(id, A, n, vote, out, strength = 0.42) {
  const cell = A.size / n;
  const step = (DOM[1] - DOM[0]) / n;
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n; j++) {
      const v = vote([DOM[0] + (i + 0.5) * step, DOM[0] + (j + 0.5) * step]);
      out.push({ k: "cell", id: `${id}${i}-${j}`, x: A.x + i * cell, y: A.y + A.size - (j + 1) * cell, w: cell, h: cell, value: (2 * v - 1) * strength, scale: "div" });
    }
  }
}

function dots(pts, out, prefix = "p", A = AREA, r = 4.5) {
  pts.forEach(([a, b, c], i) => out.push({ k: "dot", id: `${prefix}${i}`, x: sx(a, A), y: sy(b, A), r, shape: c ? "circle" : "cross", state: c ? "done" : "compare" }));
}

// The tree as a diagram: dots for nodes, the first levels labelled.
function diagram(order, root, k, out) {
  const X0 = 330;
  const W = 300;
  const top = 34;
  const gap = 44;
  const pos = new Map();
  const place = (node, lo, hi) => {
    pos.set(node, [(lo + hi) / 2, top + node.depth * gap]);
    if (node.left && node.splitNo < k && node.depth < 5) {
      place(node.left, lo, (lo + hi) / 2);
      place(node.right, (lo + hi) / 2, hi);
    }
  };
  place(root, X0, X0 + W);
  out.push({ k: "text", id: "dg-t", x: X0, y: 14, text: "the tree", anchor: "start", size: 13, state: "muted" });
  let hidden = 0;
  for (const node of order.slice(0, k)) if (node.depth >= 5) hidden++;
  for (const [node, [x, y]] of pos) {
    if (node.parent && pos.has(node.parent)) {
      const [px, py] = pos.get(node.parent);
      out.push({ k: "edge", id: `de${node.id}`, x1: px, y1: py, x2: x, y2: y, state: "muted" });
    }
  }
  for (const [node, [x, y]] of pos) {
    const split = node.left && node.splitNo < k;
    const fresh = split && node.splitNo === k - 1;
    const label = split ? `${node.f === 0 ? "x" : "y"} < ${fmt(node.thr, 1)}` : "";
    out.push({ k: "dot", id: `dn${node.id}`, x, y, r: split ? 6 : 5, shape: split ? "circle" : "square", state: split ? (fresh ? "active" : "path") : node.pred ? "done" : "compare" });
    if (split && node.depth < 2) out.push({ k: "text", id: `dl${node.id}`, x: x + (node.depth === 0 ? 0 : 0), y: y - 11, text: label, size: 12, variant: "mono", state: fresh ? "active" : undefined });
  }
  if (hidden) out.push({ k: "text", id: "dg-more", x: X0, y: top + 5 * gap + 26, text: `+ ${hidden} deeper splits not drawn`, anchor: "start", size: 12, state: "muted" });
}

function splitLines(order, k, out) {
  order.slice(0, k).forEach((node) => {
    const [x0, x1, y0, y1] = node.box;
    const pts = node.f === 0 ? [[sx(node.thr), sy(y0)], [sx(node.thr), sy(y1)]] : [[sx(x0), sy(node.thr)], [sx(x1), sy(node.thr)]];
    out.push({ k: "path", id: `sp${node.id}`, points: pts, state: node.splitNo === k - 1 ? "active" : "path", width: node.splitNo === k - 1 ? 3 : 1.5 });
  });
}

function treeFrames(params, train, test) {
  const depth = num(params.depth, 3, 1, 8);
  const { root, order } = grow(train, depth, null, false);
  numberSplits(order);
  const rec = new Recorder(({ k, sweep }) => {
    const out = [];
    shade("g", AREA, G, (p) => predict(root, p, k), out);
    splitLines(order, k, out);
    if (sweep) {
      const pts = sweep.f === 0 ? [[sx(sweep.thr), sy(DOM[0])], [sx(sweep.thr), sy(DOM[1])]] : [[sx(DOM[0]), sy(sweep.thr)], [sx(DOM[1]), sy(sweep.thr)]];
      out.push({ k: "path", id: "sweep", points: pts, state: "warn", width: 2, dashed: true });
    }
    dots(train, out);
    diagram(order, root, k, out);
    return out;
  });
  const panels = (k, extra = []) => [...extra, { label: "training accuracy", value: `${Math.round(accuracy((p) => predict(root, p, k), train) * 100)}%` }, { label: "test accuracy", value: `${Math.round(accuracy((p) => predict(root, p, k), test) * 100)}%` }];
  rec.snap(`${train.length} training points. With no splits the tree is one leaf that predicts the majority class everywhere.`, { k: 0, line: 1, panels: panels(0) });
  if (order.length) {
    // The first split, searched in full: slide a threshold along each feature.
    const all = [...candidates(train, 0), ...candidates(train, 1)];
    const best = all.reduce((a, b) => (b.score < a.score ? b : a));
    for (const f of [0, 1]) {
      const cs = all.filter((c) => c.f === f);
      const every = Math.max(1, Math.floor(cs.length / 6));
      cs.filter((_, i) => i % every === 0).forEach((c) => {
        rec.snap(`Try ${f === 0 ? "x" : "y"} < ${fmt(c.thr, 2)}: impurity ${fmt(c.gl, 2)} on one side, ${fmt(c.gr, 2)} on the other, weighted average ${fmt(c.score, 3)}. Lower is purer.`, { k: 0, sweep: c, line: 2, panels: panels(0, [{ label: "weighted impurity", value: fmt(c.score, 3) }, { label: "best so far", value: fmt(Math.min(...all.filter((d) => d.f < f || (d.f === f && d.thr <= c.thr)).map((d) => d.score)), 3) }]) });
      });
    }
    rec.snap(`The purest cut is ${best.f === 0 ? "x" : "y"} < ${fmt(best.thr, 2)} (weighted impurity ${fmt(best.score, 3)}). Keep it, then repeat inside each half.`, { k: 1, line: 3, panels: panels(1) });
  }
  for (let k = 2; k <= order.length; k++) {
    const node = order[k - 1];
    rec.snap(`Split ${k}, at depth ${node.depth + 1}: inside its box, ${node.f === 0 ? "x" : "y"} < ${fmt(node.thr, 2)} separates ${node.pts.length} points best.`, { k, line: 4, panels: panels(k) });
  }
  const tr = accuracy((p) => predict(root, p, order.length), train);
  const te = accuracy((p) => predict(root, p, order.length), test);
  const k = order.length;
  let cap;
  if (depth <= 2) cap = `Depth ${depth}: ${k} splits, a few blocks. Too coarse for a wavy boundary: train ${Math.round(tr * 100)}%, test ${Math.round(te * 100)}%.`;
  else if (tr - te > 0.12) cap = `Depth ${depth}: ${k} splits. The tree has carved out boxes around single mislabelled points: train ${Math.round(tr * 100)}%, test ${Math.round(te * 100)}%. It memorised the noise.`;
  else cap = `Depth ${depth}: ${k} splits. Train ${Math.round(tr * 100)}%, test ${Math.round(te * 100)}%.`;
  rec.snap(cap, { k, line: 5, panels: panels(k) });
  return rec.frames;
}

function forestFrames(params, train, test) {
  const depth = num(params.depth, 6, 1, 8);
  const nTrees = num(params.trees, 25, 1, 50);
  const r = rng(77 + sampleNo);
  const trees = [];
  for (let t = 0; t < nTrees; t++) {
    const boot = Array.from({ length: train.length }, () => train[r.int(0, train.length - 1)]);
    const { root, order } = grow(boot, depth, r, true);
    numberSplits(order);
    trees.push({ root, k: order.length, boot });
  }
  const vote = (p, m) => trees.slice(0, m).reduce((s, t) => s + predict(t.root, p, t.k), 0) / m;
  const thumbs = trees.slice(0, 5);
  const rec = new Recorder(({ m, show }) => {
    const out = [];
    shade("g", AREA, G, (p) => vote(p, m), out);
    dots(train, out);
    out.push({ k: "text", id: "th-t", x: 330, y: 14, text: "the first five trees, each on its own bootstrap sample", anchor: "start", size: 12, state: "muted" });
    thumbs.forEach((t, i) => {
      const A = { x: 330 + (i % 3) * 100, y: 26 + Math.floor(i / 3) * 104, size: 92 };
      if (i >= show) return;
      shade(`t${i}-`, A, 14, (p) => predict(t.root, p, t.k), out, 0.5);
    });
    return out;
  });
  const panels = (m) => [{ label: "trees voting", value: m }, { label: "training accuracy", value: `${Math.round(accuracy((p) => (vote(p, m) > 0.5 ? 1 : 0), train) * 100)}%` }, { label: "test accuracy", value: `${Math.round(accuracy((p) => (vote(p, m) > 0.5 ? 1 : 0), test) * 100)}%` }];
  for (let s = 1; s <= Math.min(5, nTrees); s++) {
    rec.snap(s === 1 ? "Tree 1 is grown on a bootstrap sample: as many points as the data, drawn with replacement, so some appear twice and about a third not at all. Each split also looks at one randomly chosen feature." : `Tree ${s}: a different sample and different random choices give a different, equally jagged tree.`, { m: 1, show: s, line: 2, panels: panels(1) });
  }
  const steps = [1, 2, 3, 5, 10, 20, 35, 50].filter((m) => m <= nTrees);
  if (steps[steps.length - 1] !== nTrees) steps.push(nTrees);
  steps.forEach((m) => {
    const cap = m === 1
      ? "The big plot is shaded by the vote. With one tree, it is just that tree: hard edges everywhere."
      : m < nTrees
        ? `${m} trees vote. Where they agree the colour is deep; near the true boundary they disagree and the colour fades.`
        : `All ${m} trees. The quirks of individual trees cancel out and the shared shape remains. Compare the test accuracy with a single deep tree.`;
    rec.snap(cap, { m, show: Math.min(5, nTrees), line: 4, panels: panels(m) });
  });
  return rec.frames;
}

export default {
  title: "Decision trees and random forests",
  size: [640, 320],
  layout: "wide",
  legend: [["done", "class 1"], ["compare", "class 0"], ["active", "newest split"], ["warn", "candidate"]],
  code: {
    tree: ["start with one leaf", "for each feature, try every threshold", "keep the purest split", "repeat inside each half", "stop at the depth limit"],
    forest: ["repeat for each tree:", "  sample the rows with replacement", "  grow a tree, one random feature per split", "predict: majority vote of the trees"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "tree", options: [{ value: "tree", label: "One tree", sets: { depth: 3 } }, { value: "forest", label: "Random forest", sets: { depth: 8 } }] },
    { name: "depth", label: "max depth", type: "range", min: 1, max: 8, step: 1, value: 3, live: true },
    { name: "trees", label: "trees", type: "range", min: 1, max: 50, step: 1, value: 25, live: true, when: { mode: "forest" } },
    { name: "noise", label: "label noise", type: "range", min: 0, max: 0.3, step: 0.05, value: 0.1, live: true },
  ],
  actions: [{ id: "sample", label: "New sample" }],
  setup(params) {
    const noise = num(params.noise, 0.1, 0, 0.3);
    const train = makeData(90, noise, 525 + sampleNo * 131);
    const test = makeData(400, noise, 9);
    const frames = params.mode === "forest" ? forestFrames(params, train, test) : treeFrames(params, train, test);
    frames.forEach((f) => (f.code = params.mode === "forest" ? "forest" : "tree"));
    return { state: null, frames };
  },
  act(id, state, params) {
    if (id !== "sample") return null;
    sampleNo += 1;
    const frames = this.setup(params).frames;
    return frames.slice(-1);
  },
};
