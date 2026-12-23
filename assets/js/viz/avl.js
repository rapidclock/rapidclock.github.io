// AVL tree insertion with heights, balance factors and animated rotations.
import { Recorder, parseNumbers, inputError } from "./engine.js";
import { tnode, drawTree, size } from "./tree-common.js";

const h = (n) => (n ? n.h : 0);
const bf = (n) => h(n.l) - h(n.r);
const fix = (n) => (n.h = 1 + Math.max(h(n.l), h(n.r)));

function rotRight(y) {
  const x = y.l;
  y.l = x.r;
  x.r = y;
  fix(y);
  fix(x);
  return x;
}
function rotLeft(x) {
  const y = x.r;
  x.r = y.l;
  y.l = x;
  fix(x);
  fix(y);
  return y;
}

const CODE = {
  insert: [
    "insert(node, x):",
    "  insert x as in a BST",
    "  walking back up, for each node:",
    "    update height",
    "    lean = height(left) - height(right)",
    "    if lean > 1, left child leans left: rotate_right",
    "    if lean < -1, right child leans right: rotate_left",
    "    if lean > 1: rotate_left(left); rotate_right",
    "    if lean < -1: rotate_right(right); rotate_left",
  ],
};

export default {
  title: "AVL tree: insert and rebalance",
  size: [720, 330],
  legend: [
    ["active", "checking the lean"],
    ["warn", "out of balance"],
    ["new", "inserted"],
    ["done", "rebalanced"],
  ],
  code: CODE,
  fields: [{ name: "value", label: "Value", type: "number", value: "15", action: "insert" }],
  actions: [
    { id: "insert", label: "Insert", primary: true },
    { id: "sorted", label: "Insert 1 to 7 in order" },
  ],
  runLabel: "Reset",

  setup() {
    const state = { root: null };
    const quiet = (v) => (state.root = insertQuiet(state.root, v));
    [30, 20, 40, 10].forEach(quiet);
    const rec = new Recorder(() => scene(state.root, {}));
    rec.snap("Each node shows its lean (its balance factor): left height minus right height. AVL trees keep every lean at −1, 0 or +1. Insert 5 or 15 to trigger a rotation.", { code: "insert" });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    let marks = {};
    const rec = new Recorder(() => scene(state.root, marks));
    const snap = (c, line) => rec.snap(c, { code: "insert", line, panels: [{ label: "Height", value: h(state.root) }, { label: "Nodes", value: size(state.root) }] });

    const insert = (x) => {
      if (size(state.root) >= 15) throw inputError("This demo holds up to 15 nodes. Reset to start over.");
      if (!state.root) {
        state.root = tnode(x, { h: 1 });
        marks = { states: { [state.root.id]: "new" } };
        snap(`${x} becomes the root.`, 2);
        return;
      }
      const path = [];
      let n = state.root;
      while (n) {
        if (x === n.v) throw inputError(`${x} is already in the tree.`);
        path.push(n);
        n = x < n.v ? n.l : n.r;
      }
      const parent = path[path.length - 1];
      const leaf = tnode(x, { h: 1 });
      if (x < parent.v) parent.l = leaf;
      else parent.r = leaf;
      marks = { states: { [leaf.id]: "new" }, edgeStates: Object.fromEntries([...path.slice(1), leaf].map((p) => [p.id, "path"])) };
      snap(`Insert ${x} exactly like a plain BST: it lands as a leaf under ${parent.v}.`, 2);

      for (let i = path.length - 1; i >= 0; i--) {
        const z = path[i];
        fix(z);
        const b = bf(z);
        if (Math.abs(b) <= 1) {
          marks = { states: { [z.id]: "active", [leaf.id]: "new" } };
          snap(`Back at ${z.v}: height ${z.h}, lean ${fmt(b)}. Still within ±1, keep walking up.`, 5);
          continue;
        }
        marks = { states: { [z.id]: "warn" } };
        const left = b > 0;
        const child = left ? z.l : z.r;
        const inner = left ? x > child.v : x < child.v;
        const caseName = left ? (inner ? "left-right" : "left-left") : inner ? "right-left" : "right-right";
        snap(`${z.v} has a lean of ${fmt(b)}: its ${left ? "left" : "right"} side is two levels taller. The new key went ${caseName.replace("-", " then ")}, the ${caseName} case.`, left ? (inner ? 8 : 6) : inner ? 9 : 7);
        const attach = (sub) => {
          if (i === 0) state.root = sub;
          else if (path[i - 1].l === z) path[i - 1].l = sub;
          else path[i - 1].r = sub;
        };
        if (inner) {
          const mid = left ? child.r : child.l;
          if (left) z.l = rotLeft(child);
          else z.r = rotRight(child);
          marks = { states: { [z.id]: "warn", [mid.id]: "active" } };
          snap(`It's a zig-zag, so first rotate ${child.v} ${left ? "left" : "right"}. ${mid.v} moves up and the shape becomes a straight line.`, left ? 8 : 9);
        }
        const sub = left ? rotRight(z) : rotLeft(z);
        attach(sub);
        marks = { states: { [sub.id]: "done", [z.id]: "done" } };
        snap(`Rotate ${z.v} ${left ? "right" : "left"}: ${sub.v} becomes the root of this subtree and ${z.v} its ${left ? "right" : "left"} child. The BST order is unchanged, and the subtree is back to its height before the insert, so nothing above needs fixing.`, left ? 6 : 7);
        for (let j = i - 1; j >= 0; j--) fix(path[j]);
        return;
      }
      marks = {};
      snap(`Every ancestor is within ±1. No rotation needed.`, null);
    };

    if (id === "sorted") {
      state.root = null;
      for (const v of [1, 2, 3, 4, 5, 6, 7]) insert(v);
      marks = {};
      snap("Sorted input that would make a plain BST a 7-level linked list gives a perfect 3-level AVL tree.", null);
      return rec.frames;
    }
    const x = parseNumbers(params.value, { limit: 1 })[0];
    if (x == null) throw inputError("Type a number in the Value box first.");
    insert(x);
    return rec.frames;
  },
};

const fmt = (b) => (b > 0 ? `+${b}` : String(b));

function scene(root, marks) {
  const subs = {};
  const walk = (n) => {
    if (!n) return;
    subs[n.id] = `bf ${fmt(bf(n))}`;
    walk(n.l);
    walk(n.r);
  };
  walk(root);
  return drawTree(root, { ...marks, subs, top: 34, maxHeight: 250 }).scene;
}

function insertQuiet(n, v) {
  if (!n) return tnode(v, { h: 1 });
  if (v < n.v) n.l = insertQuiet(n.l, v);
  else n.r = insertQuiet(n.r, v);
  fix(n);
  const b = bf(n);
  if (b > 1 && v < n.l.v) return rotRight(n);
  if (b < -1 && v > n.r.v) return rotLeft(n);
  if (b > 1) {
    n.l = rotLeft(n.l);
    return rotRight(n);
  }
  if (b < -1) {
    n.r = rotRight(n.r);
    return rotLeft(n);
  }
  return n;
}
