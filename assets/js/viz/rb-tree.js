// Red-black tree insertion: BST insert, then recolor or rotate until the
// red-black rules hold again. Roles (z, parent, uncle, grandparent) are
// labelled above the nodes.
import { Recorder, parseNumbers, inputError } from "./engine.js";
import { tnode, drawTree, size } from "./tree-common.js";

const CODE = {
  insert: [
    "insert(x):",
    "  BST insert x as a RED leaf z",
    "  while z.parent is red:",
    "    if uncle is red:",
    "      parent, uncle = black; grandparent = red",
    "      z = grandparent",
    "    else:",
    "      if z is an inner child: rotate parent; z = old parent",
    "      rotate grandparent; swap their colors",
    "  root.color = black",
  ],
};

function blackHeight(n) {
  if (!n) return 1;
  const l = blackHeight(n.l);
  return l + (n.c === "B" ? 1 : 0);
}

export default {
  title: "Red-black tree: insert and fix up",
  size: [720, 330],
  legend: [
    ["red", "red node"],
    ["black", "black node"],
    ["active", "node being fixed (z)"],
  ],
  code: CODE,
  fields: [{ name: "value", label: "Value", type: "number", value: "15", action: "insert" }],
  actions: [
    { id: "insert", label: "Insert", primary: true },
    { id: "sorted", label: "Insert 1 to 10 in order" },
  ],
  runLabel: "Reset",

  setup() {
    const state = { root: null };
    const rec = new Recorder(() => scene(state.root, {}));
    for (const v of [20, 10, 30, 5, 25]) insert(state, v, null);
    rec.snap("Rules: every node is red or black, the root is black, a red node never has a red child, and every path down to an empty spot passes the same number of black nodes. Insert 15 or 1 to see the fixes.", { code: "insert" });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    const rec = new Recorder(({ marks } = {}) => scene(state.root, marks || {}));
    if (id === "sorted") {
      state.root = null;
      for (let v = 1; v <= 10; v++) insert(state, v, rec);
      rec.snap(`Ten sorted inserts, and the height is only ${height(state.root)}. Every root-to-leaf path has the same number of black nodes (${blackHeight(state.root) - 1}), which is what keeps the longest path within twice the shortest.`, { code: "insert", marks: {} });
      return rec.frames;
    }
    const x = parseNumbers(params.value, { limit: 1 })[0];
    if (x == null) throw inputError("Type a number in the Value box first.");
    if (size(state.root) >= 15) throw inputError("This demo holds up to 15 nodes. Reset to start over.");
    insert(state, x, rec);
    return rec.frames;
  },
};

function height(n) {
  return n ? 1 + Math.max(height(n.l), height(n.r)) : 0;
}

function scene(root, marks) {
  const states = {};
  const walk = (n) => {
    if (!n) return;
    const s = [n.c === "R" ? "red" : "black"];
    if (marks.active === n.id) s.push("active");
    states[n.id] = s;
    walk(n.l);
    walk(n.r);
  };
  walk(root);
  return drawTree(root, { states, notes: marks.notes || {}, top: 40, maxHeight: 250 }).scene;
}

function insert(state, x, rec) {
  const snap = (c, line, marks = {}) => rec && rec.snap(c, { code: "insert", line, marks, panels: [{ label: "Height", value: height(state.root) }, { label: "Nodes", value: size(state.root) }] });
  // BST insert
  let p = null;
  let n = state.root;
  while (n) {
    if (x === n.v) {
      if (rec) throw inputError(`${x} is already in the tree.`);
      return;
    }
    p = n;
    n = x < n.v ? n.l : n.r;
  }
  const z0 = tnode(x, { c: "R", p });
  if (!p) state.root = z0;
  else if (x < p.v) p.l = z0;
  else p.r = z0;
  snap(`Insert ${x} like a normal BST, and color it red. Red keeps the black counts on every path unchanged, so only the "no red-red" rule can break.`, 2, { active: z0.id, notes: { [z0.id]: "z" } });

  const rotateLeft = (a) => {
    const b = a.r;
    a.r = b.l;
    if (b.l) b.l.p = a;
    b.p = a.p;
    if (!a.p) state.root = b;
    else if (a === a.p.l) a.p.l = b;
    else a.p.r = b;
    b.l = a;
    a.p = b;
  };
  const rotateRight = (a) => {
    const b = a.l;
    a.l = b.r;
    if (b.r) b.r.p = a;
    b.p = a.p;
    if (!a.p) state.root = b;
    else if (a === a.p.r) a.p.r = b;
    else a.p.l = b;
    b.r = a;
    a.p = b;
  };

  let z = z0;
  while (z.p && z.p.c === "R") {
    const par = z.p;
    const g = par.p;
    const parIsLeft = par === g.l;
    const u = parIsLeft ? g.r : g.l;
    const notes = { [z.id]: "z", [par.id]: "parent", [g.id]: "grandparent" };
    if (u) notes[u.id] = "uncle";
    snap(`${z.v} and its parent ${par.v} are both red, which breaks the rules. Look at the uncle${u ? `, ${u.v}` : " (an empty spot, which counts as black)"}.`, 3, { active: z.id, notes });
    if (u && u.c === "R") {
      par.c = "B";
      u.c = "B";
      g.c = "R";
      snap(`The uncle is red: just recolor. Parent and uncle turn black, grandparent ${g.v} turns red. Black counts are unchanged, but ${g.v} may now clash with its own parent, so move up and check again.`, 5, { active: g.id, notes: { [g.id]: "z" } });
      z = g;
      continue;
    }
    const inner = parIsLeft ? z === par.r : z === par.l;
    if (inner) {
      if (parIsLeft) rotateLeft(par);
      else rotateRight(par);
      snap(`The uncle is black and ${z.v} is an inner child (a zig-zag). Rotate the parent ${parIsLeft ? "left" : "right"} to turn it into a straight line.`, 8, { active: par.id, notes: { [par.id]: "z", [z.id]: "parent", [g.id]: "grandparent" } });
      z = par;
    }
    const p2 = z.p;
    if (parIsLeft) rotateRight(g);
    else rotateLeft(g);
    p2.c = "B";
    g.c = "R";
    snap(`Rotate the grandparent ${g.v} ${parIsLeft ? "right" : "left"} and swap colors: ${p2.v} becomes black and takes the top spot, ${g.v} becomes its red child. No red-red pair remains, and black counts are intact. Done.`, 9, { active: p2.id });
    break;
  }
  if (state.root.c === "R") {
    state.root.c = "B";
    snap(`The root must be black. Painting it black adds one black node to every path equally, so nothing else breaks.`, 10, {});
  } else if (z === z0 && (!z.p || z.p.c === "B")) {
    snap(`The parent is black, so no rule is broken. Nothing else to do.`, 3, { active: z0.id });
  }
}
