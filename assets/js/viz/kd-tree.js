// 2-d tree: points on a plane, split alternately by x and y, and a
// nearest-neighbour search that prunes regions that can't beat the best.
import { Recorder, inputError } from "./engine.js";
import { drawTree } from "./tree-common.js";

const PX = 24;
const PY = 22;
const PS = 300; // plane size in px for 0..100
const sx = (x) => PX + (x / 100) * PS;
const sy = (y) => PY + PS - (y / 100) * PS;

const POINTS = [
  [30, 40], [70, 70], [50, 20], [10, 80], [80, 30], [20, 15], [60, 90], [90, 60], [40, 65], [65, 45], [15, 55],
];

let uid = 0;
function build(pts, depth = 0, bounds = [0, 0, 100, 100]) {
  if (!pts.length) return null;
  const axis = depth % 2;
  const sorted = [...pts].sort((a, b) => a[axis] - b[axis]);
  const mid = Math.floor(sorted.length / 2);
  const p = sorted[mid];
  const node = { id: `k${uid++}`, p, axis, v: `${p[0]},${p[1]}`, bounds, l: null, r: null };
  const [x0, y0, x1, y1] = bounds;
  node.l = build(sorted.slice(0, mid), depth + 1, axis === 0 ? [x0, y0, p[0], y1] : [x0, y0, x1, p[1]]);
  node.r = build(sorted.slice(mid + 1), depth + 1, axis === 0 ? [p[0], y0, x1, y1] : [x0, p[1], x1, y1]);
  return node;
}

function all(n, out = []) {
  if (n) {
    out.push(n);
    all(n.l, out);
    all(n.r, out);
  }
  return out;
}

function draw(root, m = {}) {
  const scene = [];
  scene.push({ k: "box", id: "plane", x: PX, y: PY, w: PS, h: PS, variant: "outline" });
  for (const n of all(root)) {
    const [x0, y0, x1, y1] = n.bounds;
    const st = m.states?.[n.id];
    const lineState = st === "muted" ? "muted" : n.axis === 0 ? "path" : "compare";
    if (m.pruned?.has(n.id)) {
      scene.push({ k: "box", id: `reg${n.id}`, x: sx(x0), y: sy(y1), w: sx(x1) - sx(x0), h: sy(y0) - sy(y1), state: "muted" });
    }
    if (n.axis === 0) scene.push({ k: "edge", id: `split${n.id}`, x1: sx(n.p[0]), y1: sy(y0), x2: sx(n.p[0]), y2: sy(y1), state: lineState, dashed: true });
    else scene.push({ k: "edge", id: `split${n.id}`, x1: sx(x0), y1: sy(n.p[1]), x2: sx(x1), y2: sy(n.p[1]), state: lineState, dashed: true });
  }
  for (const n of all(root)) {
    scene.push({ k: "node", id: `pt${n.id}`, x: sx(n.p[0]), y: sy(n.p[1]), r: 7, label: "", state: m.states?.[n.id] });
  }
  if (m.q) {
    scene.push({ k: "node", id: "q", x: sx(m.q[0]), y: sy(m.q[1]), r: 7, label: "", state: "new" });
    if (m.best) {
      const rad = (m.bestD / 100) * PS;
      scene.push({ k: "node", id: "bestcircle", x: sx(m.q[0]), y: sy(m.q[1]), r: rad, label: "", state: "ghost" });
      scene.push({ k: "edge", id: "bestline", x1: sx(m.q[0]), y1: sy(m.q[1]), x2: sx(m.best.p[0]), y2: sy(m.best.p[1]), state: "done" });
    }
  }
  scene.push({ k: "text", id: "lx", x: PX + PS / 2, y: PY + PS + 18, text: "blue lines split by x, rose lines split by y", variant: "muted" });
  const subs = {};
  for (const n of all(root)) subs[n.id] = n.axis === 0 ? "x" : "y";
  scene.push(...drawTree(root, { states: m.states || {}, subs, width: 360, left: 355, top: 34, r: 22, maxHeight: 250 }).scene.map((p) => (p.k === "node" ? { ...p, label: p.label } : p)));
  return scene;
}

const CODE = {
  nearest: [
    "nearest(node, q):",
    "  if node is null: return",
    "  update best if node is closer to q",
    "  near, far = side of the split q is on, other side",
    "  nearest(near, q)",
    "  if distance from q to the split line < best distance:",
    "    nearest(far, q)   # the far side might hide a closer point",
    "  else: skip far      # the whole region is too far away",
  ],
};

export default {
  title: "K-d tree: nearest neighbour",
  size: [720, 350],
  legend: [
    ["new", "query point"],
    ["active", "visiting"],
    ["done", "best so far"],
    ["muted", "pruned"],
  ],
  code: CODE,
  fields: [{ name: "q", label: "Query point (x, y from 0 to 100)", value: "55, 52", size: 10, action: "nearest" }],
  actions: [{ id: "nearest", label: "Find nearest", primary: true }],
  runLabel: "Reset",

  setup() {
    uid = 0;
    const root = build(POINTS);
    const state = { root };
    const rec = new Recorder(() => draw(root));
    rec.snap("Each point splits its region in two: the root splits left and right by x, its children split up and down by y, and so on, alternating. The tree on the right records the same splits.", { code: "nearest" });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    const nums = String(params.q).split(/[\s,]+/).filter(Boolean).map(Number);
    if (nums.length < 2 || nums.some((v) => !Number.isFinite(v) || v < 0 || v > 100)) throw inputError("Type two numbers between 0 and 100, like 55, 52.");
    const q = nums.slice(0, 2);
    const states = {};
    const pruned = new Set();
    let best = null;
    let bestD = Infinity;
    let visited = 0;
    const m = () => ({ q, states: { ...states, ...(best ? { [best.id]: "done" } : {}) }, best, bestD, pruned });
    const rec = new Recorder(() => draw(state.root, m()));
    const snap = (c, line) => rec.snap(c, { code: "nearest", line, panels: [{ label: "Best", value: best ? `(${best.v}) at ${bestD.toFixed(1)}` : "none yet" }, { label: "Points checked", value: `${visited} of ${POINTS.length}` }] });
    const markAll = (n) => {
      if (!n) return;
      states[n.id] = "muted";
      pruned.add(n.id);
      markAll(n.l);
      markAll(n.r);
    };
    snap(`Find the point closest to (${q.join(", ")}).`, 1);
    const go = (n) => {
      if (!n) return;
      visited++;
      states[n.id] = "active";
      const d = Math.hypot(n.p[0] - q[0], n.p[1] - q[1]);
      if (d < bestD) {
        best = n;
        bestD = d;
        snap(`(${n.v}) is ${d.toFixed(1)} away: the best so far. The circle shows how close a better point would have to be.`, 3);
      } else snap(`(${n.v}) is ${d.toFixed(1)} away, not better than ${bestD.toFixed(1)}.`, 3);
      states[n.id] = "path";
      const diff = q[n.axis] - n.p[n.axis];
      const [near, far] = diff < 0 ? [n.l, n.r] : [n.r, n.l];
      const axis = n.axis === 0 ? "x" : "y";
      if (near) snap(`The query's ${axis} is ${diff < 0 ? "less" : "not less"} than ${n.p[n.axis]}, so search the ${diff < 0 ? (n.axis === 0 ? "left" : "lower") : n.axis === 0 ? "right" : "upper"} side first.`, 5);
      go(near);
      if (!far) return;
      if (Math.abs(diff) < bestD) {
        snap(`Back at (${n.v}). The split line is only ${Math.abs(diff).toFixed(1)} away, less than the best distance ${bestD.toFixed(1)}: the circle crosses it, so the other side could still hold something closer. Search it too.`, 7);
        go(far);
      } else {
        markAll(far);
        snap(`Back at (${n.v}). The split line is ${Math.abs(diff).toFixed(1)} away, farther than the best distance ${bestD.toFixed(1)}. Nothing on the other side can be closer, so skip that whole region.`, 8);
      }
    };
    go(state.root);
    for (const k of Object.keys(states)) if (states[k] === "path" || states[k] === "active") delete states[k];
    snap(`Nearest is (${best.v}) at distance ${bestD.toFixed(1)}. Only ${visited} of ${POINTS.length} points were measured; with thousands of points the savings are far larger.`, null);
    return rec.frames;
  },
};
