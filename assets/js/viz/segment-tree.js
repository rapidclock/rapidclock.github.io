// Segment tree over 8 values: range-sum queries and point updates.
import { Recorder, parseNumbers, inputError, trimLine } from "./engine.js";

const W = 720;
const N = 8;
const TOP = 34;
const GAP = 66;

function pos(node, depth) {
  // node index within its level
  const first = 2 ** depth;
  const k = node - first;
  const slots = 2 ** depth;
  return { x: (W / slots) * (k + 0.5), y: TOP + depth * GAP };
}

function build(a) {
  const t = Array(2 * N).fill(0);
  for (let i = 0; i < N; i++) t[N + i] = a[i];
  for (let i = N - 1; i >= 1; i--) t[i] = t[2 * i] + t[2 * i + 1];
  return t;
}

function range(node) {
  const depth = Math.floor(Math.log2(node));
  const width = N >> depth;
  const l = (node - 2 ** depth) * width;
  return [l, l + width - 1, depth];
}

function draw(s, marks = {}) {
  const scene = [];
  for (let node = 1; node < 2 * N; node++) {
    const [l, r, depth] = range(node);
    const p = pos(node, depth);
    if (node > 1) {
      const par = node >> 1;
      const pp = pos(par, depth - 1);
      scene.push({ k: "edge", id: `e${node}`, ...trimLine(pp.x, pp.y, p.x, p.y, 18, 18), state: marks.edges?.[node] });
    }
    const w = depth === 3 ? 40 : depth === 2 ? 64 : 76;
    scene.push({ k: "node", id: `n${node}`, shape: "rect", x: p.x, y: p.y, w, h: 34, label: s.t[node], state: marks.states?.[node], sub: depth === 3 ? "" : `[${l}..${r}]` });
  }
  const ay = TOP + 3 * GAP + 74;
  for (let i = 0; i < N; i++) {
    const x = (W / N) * (i + 0.5);
    const inQ = marks.query && i >= marks.query[0] && i <= marks.query[1];
    scene.push({ k: "node", id: `a${i}`, shape: "rect", x, y: ay, w: 40, h: 34, label: s.a[i], sub: String(i), state: inQ ? "path" : marks.arr?.[i] });
  }
  scene.push({ k: "text", id: "arr-l", x: 12, y: ay - 30, text: "input array", anchor: "start", variant: "muted" });
  return scene;
}

const CODE = {
  query: [
    "sum(node, l, r):  # node covers [lo..hi]",
    "  if [lo..hi] is outside [l..r]: return 0",
    "  if [lo..hi] is inside [l..r]: return tree[node]",
    "  return sum(left, l, r) + sum(right, l, r)",
  ],
  update: ["update(i, value):", "  node = leaf for i", "  tree[node] = value", "  while node is not the root:", "    node = parent(node)", "    tree[node] = tree[left] + tree[right]"],
};

export default {
  title: "Segment tree: range sums",
  size: [W, 340],
  legend: [
    ["done", "fully inside: use its sum"],
    ["active", "partly inside: split"],
    ["muted", "outside: skip"],
    ["new", "updated"],
  ],
  code: CODE,
  fields: [
    { name: "l", label: "From", type: "number", value: "2", action: "query" },
    { name: "r", label: "To", type: "number", value: "6", action: "query" },
    { name: "i", label: "Index", type: "number", value: "3", action: "update" },
    { name: "v", label: "New value", type: "number", value: "10", action: "update" },
  ],
  actions: [
    { id: "query", label: "Sum from..to", primary: true },
    { id: "update", label: "Set index to value" },
  ],
  runLabel: "Reset",

  setup() {
    const a = [5, 3, 7, 2, 9, 4, 6, 1];
    const state = { a, t: build(a) };
    const rec = new Recorder(() => draw(state));
    rec.snap("Each box stores the sum of the slice of the array it covers. The root covers everything, each child covers half its parent's range, and the leaves are the array itself.", { code: "query" });
    return { state, frames: rec.frames };
  },

  act(id, s, params) {
    let marks = {};
    const rec = new Recorder(() => draw(s, marks));
    if (id === "query") {
      const [l, r] = [parseNumbers(params.l, { limit: 1 })[0], parseNumbers(params.r, { limit: 1 })[0]];
      if (l == null || r == null || l < 0 || r > N - 1 || l > r) throw inputError("Pick From and To between 0 and 7, with From ≤ To.");
      const states = {};
      const parts = [];
      marks = { states, query: [l, r] };
      rec.snap(`Sum of indexes ${l} to ${r}. Start at the root and only open boxes that partly overlap the range.`, { code: "query", line: 1 });
      const visit = (node) => {
        const [lo, hi] = range(node);
        if (hi < l || lo > r) {
          states[node] = "muted";
          rec.snap(`[${lo}..${hi}] doesn't touch [${l}..${r}]. Skip it and everything below it.`, { code: "query", line: 2, panels: panel() });
          return 0;
        }
        if (l <= lo && hi <= r) {
          states[node] = "done";
          parts.push(s.t[node]);
          rec.snap(`[${lo}..${hi}] is entirely inside the range. Take its stored sum, ${s.t[node]}, without looking further down.`, { code: "query", line: 3, panels: panel() });
          return s.t[node];
        }
        states[node] = "active";
        rec.snap(`[${lo}..${hi}] partly overlaps. Ask both children.`, { code: "query", line: 4, panels: panel() });
        const v = visit(2 * node) + visit(2 * node + 1);
        states[node] = "path";
        return v;
      };
      const panel = () => [{ label: "Pieces", items: parts.map((p) => ({ text: p, state: "done" })), empty: "none yet" }, { label: "Sum", value: parts.reduce((x, y) => x + y, 0) }];
      const total = visit(1);
      rec.snap(`Sum = ${parts.join(" + ")} = ${total}, from ${parts.length} stored boxes instead of ${r - l + 1} array cells. Any range needs at most about 2 log n boxes.`, { code: "query", line: null, panels: panel() });
      return rec.frames;
    }
    if (id === "update") {
      const i = parseNumbers(params.i, { limit: 1 })[0];
      const v = parseNumbers(params.v, { limit: 1 })[0];
      if (i == null || i < 0 || i > N - 1 || v == null) throw inputError("Pick an index between 0 and 7 and a new value.");
      let node = N + i;
      s.a[i] = v;
      s.t[node] = v;
      const states = { [node]: "new" };
      marks = { states, arr: { [i]: "new" } };
      rec.snap(`Set index ${i} to ${v}. Its leaf changes first.`, { code: "update", line: 3 });
      while (node > 1) {
        node >>= 1;
        const old = s.t[node];
        s.t[node] = s.t[2 * node] + s.t[2 * node + 1];
        states[node] = "new";
        rec.snap(`Recompute its parent from the two children: ${s.t[2 * node]} + ${s.t[2 * node + 1]} = ${s.t[node]} (was ${old}).`, { code: "update", line: 6 });
      }
      rec.snap(`Only the ${Math.log2(N) + 1} boxes on the path to the root changed. Update is O(log n).`, { code: "update", line: null });
      return rec.frames;
    }
    return [];
  },
};
