// Lowest common ancestor, three ways on the same tree: the BST split point,
// the general recursive search, and climbing parent pointers.
import { Recorder, parseNumbers, inputError } from "./engine.js";
import { fromLevelOrder, drawTree } from "./tree-common.js";

const TREE = [20, 10, 30, 5, 15, 25, 35, 3, 7, 12, 17, null, null, 33, 40];

const CODE = {
  bst: [
    "lca_bst(root, p, q):",
    "  node = root",
    "  while node:",
    "    if p < node and q < node: node = node.left",
    "    elif p > node and q > node: node = node.right",
    "    else: return node  # p and q split here",
  ],
  general: [
    "lca(node, p, q):",
    "  if node is null: return null",
    "  if node is p or node is q: return node",
    "  left = lca(node.left, p, q)",
    "  right = lca(node.right, p, q)",
    "  if left and right: return node",
    "  return left or right",
  ],
  climb: [
    "lca_parents(p, q):",
    "  while depth[p] > depth[q]: p = parent[p]",
    "  while depth[q] > depth[p]: q = parent[q]",
    "  while p != q:",
    "    p = parent[p]; q = parent[q]",
    "  return p",
  ],
};

function index(root) {
  const byVal = new Map();
  const parent = new Map();
  const depth = new Map();
  const walk = (n, p, d) => {
    if (!n) return;
    byVal.set(n.v, n);
    parent.set(n.id, p);
    depth.set(n.id, d);
    walk(n.l, n, d + 1);
    walk(n.r, n, d + 1);
  };
  walk(root, null, 0);
  return { byVal, parent, depth };
}

export default {
  title: "Lowest common ancestor",
  size: [720, 300],
  legend: [
    ["active", "p"],
    ["compare", "q"],
    ["path", "current / on the stack"],
    ["done", "answer"],
  ],
  code: CODE,
  fields: [
    {
      name: "method",
      label: "Method",
      type: "select",
      value: "bst",
      options: [
        { value: "bst", label: "Binary search tree: find the split" },
        { value: "general", label: "Any binary tree: recursive search" },
        { value: "climb", label: "Parent pointers: climb together" },
      ],
    },
    { name: "p", label: "p", type: "number", value: "7" },
    { name: "q", label: "q", type: "number", value: "17" },
  ],
  runLabel: "Run",

  setup(params) {
    const root = fromLevelOrder(TREE);
    const { byVal, parent, depth } = index(root);
    const [pv] = parseNumbers(params.p, { limit: 1 });
    const [qv] = parseNumbers(params.q, { limit: 1 });
    const values = [...byVal.keys()].sort((a, b) => a - b).join(", ");
    if (!byVal.has(pv) || !byVal.has(qv)) throw inputError(`Pick p and q from the tree: ${values}.`);
    const P = byVal.get(pv);
    const Q = byVal.get(qv);
    const method = CODE[params.method] ? params.method : "bst";
    const states = {};
    const notes = {};
    const subs = {};
    const edgeStates = {};
    const base = () => {
      for (const k of Object.keys(states)) delete states[k];
      states[P.id] = "active";
      states[Q.id] = P === Q ? "active" : "compare";
    };
    base();
    const rec = new Recorder(() => drawTree(root, { states, notes, subs, edgeStates, top: 40 }).scene);
    const snap = (c, line, panels) => rec.snap(c, { code: method, line, panels });

    if (method === "bst") {
      snap(`Find the lowest node that has both ${pv} and ${qv} below it (or is one of them). In a binary search tree, the values themselves say which way to go.`, 1);
      let n = root;
      while (n) {
        const mark = states[n.id];
        states[n.id] = "path";
        if (pv < n.v && qv < n.v) {
          snap(`${pv} and ${qv} are both smaller than ${n.v}, so both live in its left subtree. Go left.`, 4);
          states[n.id] = mark === "path" ? undefined : mark;
          edgeStates[n.l.id] = "path";
          n = n.l;
        } else if (pv > n.v && qv > n.v) {
          snap(`${pv} and ${qv} are both larger than ${n.v}, so both live in its right subtree. Go right.`, 5);
          states[n.id] = mark === "path" ? undefined : mark;
          edgeStates[n.r.id] = "path";
          n = n.r;
        } else {
          states[n.id] = "done";
          notes[n.id] = "LCA";
          const why = n.v === pv || n.v === qv ? `${n.v} is one of the two nodes, and the other is below it` : `${Math.min(pv, qv)} is on the left of ${n.v} and ${Math.max(pv, qv)} is on the right`;
          snap(`The paths split at ${n.v}: ${why}. So ${n.v} is the lowest common ancestor, found by walking a single path from the root.`, 6);
          break;
        }
      }
      return { frames: rec.frames };
    }

    if (method === "climb") {
      for (const [, n] of byVal) subs[n.id] = `d=${depth.get(n.id)}`;
      let a = P;
      let b = Q;
      const show = () => {
        for (const k of Object.keys(states)) delete states[k];
        states[a.id] = "active";
        states[b.id] = a === b ? "active" : "compare";
      };
      const panel = () => [
        { label: "p is at", value: `${a.v} (depth ${depth.get(a.id)})` },
        { label: "q is at", value: `${b.v} (depth ${depth.get(b.id)})` },
      ];
      snap(`Each node knows its parent and its depth. Walk p and q upward until they meet; the meeting point is the LCA.`, 1, panel());
      while (depth.get(a.id) > depth.get(b.id)) {
        edgeStates[a.id] = "path";
        a = parent.get(a.id);
        show();
        snap(`p is deeper, so lift it first: up to ${a.v}.`, 2, panel());
      }
      while (depth.get(b.id) > depth.get(a.id)) {
        edgeStates[b.id] = "path";
        b = parent.get(b.id);
        show();
        snap(`q is deeper, so lift it first: up to ${b.v}.`, 3, panel());
      }
      if (a !== b) snap("Same depth now. From here, step both up together until they land on the same node.", 4, panel());
      while (a !== b) {
        edgeStates[a.id] = "path";
        edgeStates[b.id] = "path";
        a = parent.get(a.id);
        b = parent.get(b.id);
        show();
        snap(a === b ? `Both step up to ${a.v}. They've met.` : `Both step up: p to ${a.v}, q to ${b.v}. Still different.`, 5, panel());
      }
      states[a.id] = "done";
      notes[a.id] = "LCA";
      snap(`The LCA is ${a.v}. This takes as many steps as the tree is tall. Binary lifting speeds it up by storing each node's 2nd, 4th, 8th... ancestor so it can jump instead of step.`, 6, panel());
      return { frames: rec.frames };
    }

    // General recursive search, post-order.
    const stack = [];
    const stackPanel = () => [{ label: "Call stack", items: stack.map((n, i) => ({ text: n.v, state: i === stack.length - 1 ? "active" : undefined })), empty: "empty" }];
    const restore = (n) => {
      if (n === P) states[n.id] = "active";
      else if (n === Q) states[n.id] = "compare";
      else delete states[n.id];
    };
    snap(`This version ignores the values' order, so it works on any binary tree. Each call reports back what it found below it: p, q, the answer, or nothing.`, 1, stackPanel());
    let answer = null;
    const go = (n) => {
      if (!n) return null;
      stack.push(n);
      if (n !== P && n !== Q) states[n.id] = "path";
      if (n === P || n === Q) {
        notes[n.id] = `→ ${n.v}`;
        snap(`${n.v} is ${n === P ? "p" : "q"} itself. Return it straight away; there's no need to look below${P === Q ? "" : ": if the other node is down there, this node is the answer anyway"}.`, 3, stackPanel());
        stack.pop();
        return n;
      }
      snap(`Search below ${n.v}.`, 4, stackPanel());
      const L = go(n.l);
      const R = go(n.r);
      stack.pop();
      if (L && R) {
        states[n.id] = "done";
        notes[n.id] = "LCA";
        answer = n;
        snap(`${n.v} got ${L.v} from its left and ${R.v} from its right. They're on different sides, so ${n.v} is the lowest common ancestor. Return it.`, 6, stackPanel());
        return n;
      }
      const found = L || R;
      if (found) notes[n.id] = `→ ${found.v}`;
      else notes[n.id] = "→ ∅";
      restore(n);
      if (found === answer && answer) states[n.id] = undefined;
      snap(found ? (found === answer ? `The answer ${found.v} came up from below ${n.v}. Pass it on up.` : `${n.v} found only ${found.v} below it. Pass it up.`) : `Nothing below ${n.v}. Return nothing.`, 7, stackPanel());
      return found;
    };
    const result = go(root);
    let lead = "";
    if (!answer && result) {
      states[result.id] = "done";
      notes[result.id] = "LCA";
      answer = result;
      lead = ` No node ever got both, so ${answer.v} reached the top alone: the other node is somewhere inside its subtree, and a node counts as its own ancestor.`;
    }
    snap(`The answer is ${answer.v}.${lead} This visits up to every node, O(n), because without search-tree order it can't tell which side to skip.`, null, stackPanel());
    return { frames: rec.frames };
  },
};
