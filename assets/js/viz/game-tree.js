// Minimax and alpha-beta on a game tree of depth 3 and branching factor 3.
// MAX levels are upward triangles, MIN levels downward. Alpha-beta shows
// each node's [alpha, beta] window and greys out the subtrees it skips.
import { Recorder, inputError, parseNumbers, rng } from "./engine.js";

const DEFAULT = "3, 12, 8, 2, 4, 6, 14, 5, 2, 7, 1, 9, 6, 3, 4, 0, 8, 5, 4, 9, 2, 11, 1, 6, 3, 7, 5";
const B = 3;
const LEVEL_Y = [44, 118, 192, 270];
let shuffles = 0;

function build(leaves) {
  let id = 0;
  const make = (depth, lo) => {
    const node = { id: id++, depth, max: depth % 2 === 0, children: [], leaf: depth === 3 };
    if (node.leaf) {
      node.value = leaves[lo];
      node.index = lo;
      return node;
    }
    const span = B ** (3 - depth - 1);
    for (let k = 0; k < B; k++) node.children.push(make(depth + 1, lo + k * span));
    return node;
  };
  return make(0, 0);
}

function minimaxValue(n) {
  if (n.leaf) return n.value;
  const vals = n.children.map(minimaxValue);
  return n.max ? Math.max(...vals) : Math.min(...vals);
}

// Reorder children so the best (or worst) move for the player to move comes first.
function reorder(n, how) {
  if (n.leaf || how === "given") return;
  n.children.forEach((c) => reorder(c, how));
  n.children.sort((a, b) => {
    const d = minimaxValue(b) - minimaxValue(a);
    return (n.max ? d : -d) * (how === "best" ? 1 : -1);
  });
}

function layout(root) {
  const leaves = [];
  const walk = (n) => (n.leaf ? leaves.push(n) : n.children.forEach(walk));
  walk(root);
  leaves.forEach((l, i) => (l.x = 22 + i * 21.2));
  const place = (n) => {
    if (n.leaf) return n.x;
    n.x = n.children.map(place).reduce((a, b) => a + b, 0) / n.children.length;
    return n.x;
  };
  place(root);
}

function all(root) {
  const out = [];
  const walk = (n) => {
    out.push(n);
    n.children.forEach(walk);
  };
  walk(root);
  return out;
}

const fmtInf = (v) => (v === Infinity ? "∞" : v === -Infinity ? "−∞" : String(v));

export default {
  title: "Minimax and alpha-beta",
  size: [600, 300],
  layout: "wide",
  legend: [["active", "being searched"], ["done", "value known"], ["path", "best move"], ["ghost", "pruned: never looked at"]],
  code: ["value(node, α, β):", "  if leaf: return its score", "  for each child:", "    v = value(child, α, β)", "    MAX: α = max(α, v)", "    MIN: β = min(β, v)", "    if α ≥ β: prune the rest", "  return best v"],
  fields: [
    { name: "mode", label: "Search", type: "select", value: "ab", options: [{ value: "minimax", label: "Minimax" }, { value: "ab", label: "Alpha-beta" }] },
    { name: "order", label: "Move ordering", type: "select", value: "given", options: [{ value: "given", label: "As given" }, { value: "best", label: "Best first" }, { value: "worst", label: "Worst first" }] },
    { name: "leaves", label: "Leaf scores", value: DEFAULT, size: 46 },
  ],
  actions: [
    { id: "run", label: "Run", primary: true },
    { id: "shuffle", label: "Shuffle leaves" },
  ],
  setup(params, options, override) {
    const leaves = override || parseNumbers(params.leaves, { limit: 27, min: -99, max: 99 });
    if (leaves.length !== 27) throw inputError(`The tree has 27 leaves; you gave ${leaves.length} scores.`);
    const root = build(leaves);
    reorder(root, params.order);
    layout(root);
    const nodes = all(root);
    const ab = params.mode === "ab";
    const st = { active: null, val: new Map(), win: new Map(), pruned: new Set(), best: new Set(), visited: 0, stack: new Set() };
    const draw = () => {
      const scene = [];
      for (const n of nodes) {
        for (const c of n.children) {
          const p = st.pruned.has(c.id);
          scene.push({ k: "edge", id: `e${c.id}`, x1: n.x, y1: LEVEL_Y[n.depth] + 14, x2: c.x, y2: LEVEL_Y[c.depth] - 12, state: st.best.has(c.id) ? "path" : p ? "ghost" : "muted" });
        }
      }
      for (const n of nodes) {
        const y = LEVEL_Y[n.depth];
        let state;
        if (st.pruned.has(n.id)) state = "ghost";
        else if (st.best.has(n.id)) state = "path";
        else if (st.active === n.id) state = "active";
        else if (st.val.has(n.id)) state = "done";
        const label = n.leaf ? String(n.value) : st.val.has(n.id) ? String(st.val.get(n.id)) : "";
        if (n.leaf) {
          scene.push({ k: "node", id: `n${n.id}`, shape: "rect", x: n.x, y, w: 19, h: 22, label, state });
        } else {
          const r = n.depth === 0 ? 22 : 17;
          const up = n.max;
          const pts = up ? [[n.x, y - r], [n.x + r, y + r * 0.75], [n.x - r, y + r * 0.75]] : [[n.x - r, y - r * 0.75], [n.x + r, y - r * 0.75], [n.x, y + r]];
          scene.push({ k: "path", id: `t${n.id}`, points: pts, closed: true, fill: true, state: state || "muted", width: state === "active" ? 3 : 2 });
          scene.push({ k: "text", id: `v${n.id}`, x: n.x, y: y + (up ? 4 : -3), text: label, size: 14, variant: "mono" });
          if (ab && st.stack.has(n.id) && st.win.has(n.id)) {
            const [a, b] = st.win.get(n.id);
            const side = n.depth < 2;
            scene.push({ k: "text", id: `w${n.id}`, x: side ? n.x + r + 6 : n.x, y: side ? y : y + 34, text: `[${fmtInf(a)}, ${fmtInf(b)}]`, size: 11, variant: "muted", anchor: side ? "start" : "middle" });
          }
        }
      }
      scene.push({ k: "text", id: "lmax", x: 4, y: LEVEL_Y[0], text: "MAX", anchor: "start", size: 11, variant: "muted" });
      scene.push({ k: "text", id: "lmin", x: 4, y: LEVEL_Y[1], text: "MIN", anchor: "start", size: 11, variant: "muted" });
      scene.push({ k: "text", id: "lmax2", x: 4, y: LEVEL_Y[2], text: "MAX", anchor: "start", size: 11, variant: "muted" });
      return scene;
    };
    const rec = new Recorder(draw);
    const panels = () => [
      { label: "leaves evaluated", value: `${st.visited} of 27` },
      { label: "root value", value: st.val.has(root.id) ? st.val.get(root.id) : "?" },
    ];
    rec.snap(`MAX moves at the top and wants the highest score; MIN replies and wants the lowest; then MAX again. Leaves are positions scored from MAX's point of view. ${ab ? "Each node carries a window [α, β]: α is the best MAX is already guaranteed elsewhere, β the best MIN is guaranteed." : ""}`, { line: 1, panels: panels() });
    const markPruned = (n) => {
      st.pruned.add(n.id);
      n.children.forEach(markPruned);
    };
    const value = (n, a, b) => {
      st.active = n.id;
      if (ab) st.win.set(n.id, [a, b]);
      if (n.leaf) {
        st.visited += 1;
        st.val.set(n.id, n.value);
        return n.value;
      }
      st.stack.add(n.id);
      rec.snap(`Search ${n.max ? "a MAX" : "a MIN"} node${ab ? ` with window [${fmtInf(a)}, ${fmtInf(b)}]` : ""}.`, { line: 3, panels: panels() });
      let best = n.max ? -Infinity : Infinity;
      for (let i = 0; i < n.children.length; i++) {
        const c = n.children[i];
        const v = value(c, a, b);
        st.active = n.id;
        best = n.max ? Math.max(best, v) : Math.min(best, v);
        if (ab) {
          if (n.max) a = Math.max(a, v);
          else b = Math.min(b, v);
          st.win.set(n.id, [a, b]);
        }
        st.val.set(n.id, best);
        if (ab && a >= b && i < n.children.length - 1) {
          const rest = n.children.slice(i + 1);
          rest.forEach(markPruned);
          const why = n.max
            ? `MAX can already get ${best} here, and MIN has ${fmtInf(b)} guaranteed elsewhere, so MIN will never let play reach this node. The remaining ${rest.length} children cannot change the result.`
            : `MIN can already hold this node to ${best}, and MAX has ${fmtInf(a)} guaranteed elsewhere, so MAX will never come here. The remaining ${rest.length} children cannot change the result.`;
          rec.snap(`Prune. ${why}`, { line: 7, panels: panels() });
          st.stack.delete(n.id);
          return best;
        }
        rec.snap(`${c.leaf ? `Leaf scores ${v}` : `That child is worth ${v}`}. ${n.max ? "MAX" : "MIN"} keeps the ${n.max ? "higher" : "lower"}: best so far ${best}${ab ? `, window now [${fmtInf(a)}, ${fmtInf(b)}]` : ""}.`, { line: ab ? (n.max ? 5 : 6) : 4, panels: panels() });
      }
      st.stack.delete(n.id);
      return best;
    };
    const v = value(root, -Infinity, Infinity);
    st.active = null;
    // Highlight the line of best play.
    let n = root;
    while (!n.leaf) {
      const target = st.val.get(n.id);
      const next = n.children.find((c) => !st.pruned.has(c.id) && st.val.get(c.id) === target);
      if (!next) break;
      st.best.add(next.id);
      n = next;
    }
    st.best.add(root.id);
    rec.snap(`The root is worth ${v}: with best play on both sides, MAX ends on a position scored ${v}. ${ab ? `Alpha-beta evaluated ${st.visited} of 27 leaves and got the same answer minimax would.` : "Minimax looked at all 27 leaves."}`, { line: 8, panels: panels() });
    return { state: { leaves }, frames: rec.frames };
  },
  act(id, state, params) {
    if (id !== "shuffle") return null;
    shuffles += 1;
    const r = rng(shuffles * 7919);
    const leaves = Array.from({ length: 27 }, () => r.int(0, 15));
    return this.setup(params, {}, leaves).frames;
  },
};
