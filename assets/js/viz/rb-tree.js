// Red-black tree: insert and delete, with the same steps as the programs on the
// page. The "glued" view draws every red node on the level of its parent, so the
// groups of one to three keys, all with their leaves on one level, become visible.
import { Recorder, parseNumbers, inputError, layoutBinaryTree, trimLine } from "./engine.js";
import { tnode, size, height } from "./tree-common.js";

const CODE = {
  insert: [
    "insert key as a red leaf",
    "going back up, at each node:",
    "  child and grandchild red?",
    "    other child red too:",
    "      split: node red, children black",
    "    else:",
    "      zigzag? rotate the child first",
    "      rotate the node",
    "root becomes black",
  ],
  delete: [
    "remove a node without two children",
    "it was red, or had a red child: done",
    "else this side is one black short:",
    "  sibling red: rotate, look again",
    "  sibling has no red child:",
    "    merge: sibling red, node black",
    "    node was black: go up, still short",
    "  sibling has a red child:",
    "    borrow: rotate through the parent",
  ],
};

const WIDTH = 560;
const isRed = (n) => !!n && n.red;
const other = (side) => (side === "l" ? "r" : "l");
const word = (side) => (side === "l" ? "left" : "right");
const blacks = (n) => (n ? blacks(n.l) + (n.red ? 0 : 1) : 0);

export default {
  title: "Red-black tree: insert and delete",
  size: [WIDTH, 330],
  legend: [
    ["red", "red node"],
    ["black", "black node"],
    ["active", "looking here"],
  ],
  code: CODE,
  fields: [
    { name: "value", label: "Value", type: "number", value: "15", action: "insert" },
    {
      name: "view", label: "View", type: "select", value: "tree", keep: true, action: "view",
      options: [{ value: "tree", label: "As a tree" }, { value: "glued", label: "Red glued to its parent" }],
    },
  ],
  actions: [
    { id: "insert", label: "Insert", primary: true },
    { id: "delete", label: "Delete" },
    { id: "sorted", label: "Insert 1 to 10 in order" },
  ],
  runLabel: "Reset",

  setup(params) {
    const state = { root: null, glued: params.view === "glued" };
    for (const v of [20, 10, 30, 5, 25]) insert(state, v, () => {});
    const rec = recorder(state);
    rec.snap("No red node has a red child, and every way down passes the same number of black nodes. Insert 15, then 1.", { code: "insert" });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    state.glued = params.view === "glued";
    const rec = recorder(state);
    let code = id === "delete" ? "delete" : "insert";
    const snap = (caption, line, active, notes = {}) =>
      rec.snap(caption, {
        code, line, active, notes,
        panels: [
          { label: "Height", value: height(state.root) },
          { label: "Blacks on each way down", value: blacks(state.root) },
        ],
      });

    if (id === "view") {
      snap(
        state.glued
          ? "Each red node now stands next to its parent. Every group holds one to three keys, and all ways down are equally long."
          : "The same tree, drawn as a binary tree. A red node is one step further down than its parent.",
        null,
      );
      return rec.frames;
    }
    if (id === "sorted") {
      state.root = null;
      for (let v = 1; v <= 10; v++) insert(state, v, snap);
      snap(`Ten keys in order, and the height is ${height(state.root)}. A plain search tree would have height 10.`, null);
      return rec.frames;
    }
    const x = parseNumbers(params.value, { limit: 1 })[0];
    if (x == null) throw inputError("Type a number in the Value box first.");
    if (id === "insert") {
      if (size(state.root) >= 15) throw inputError("There is room for 15 nodes. Delete some, or reset.");
      if (find(state.root, x)) throw inputError(`${x} is already in the tree.`);
      insert(state, x, snap);
    } else {
      if (!find(state.root, x)) throw inputError(`${x} is not in the tree.`);
      remove(state, x, snap);
    }
    return rec.frames;
  },
};

function find(n, v) {
  while (n && n.v !== v) n = v < n.v ? n.l : n.r;
  return n;
}

function recorder(state) {
  return new Recorder((extra) => scene(state, extra || {}));
}

function scene(state, { active, notes = {} }) {
  const root = state.root;
  if (!root) return [{ k: "text", id: "empty", x: WIDTH / 2, y: 150, text: "The tree is empty", variant: "muted" }];
  const pos = layoutBinaryTree(root, { children: (n) => [n.l, n.r], key: (n) => n.id, width: WIDTH - 20, left: 10, top: 44, levelGap: 1 });
  const levels = state.glued ? blacks(root) : height(root);
  const gap = Math.min(state.glued ? 88 : 66, levels > 1 ? 240 / (levels - 1) : 66);
  const r = size(root) > 11 ? 16 : 19;
  const groups = [];
  const place = (n, level, group) => {
    if (!n) return;
    const own = state.glued && n.red && group;
    if (!own) {
      group = { id: n.id, level, keys: [] };
      groups.push(group);
    }
    const p = pos.get(n.id);
    group.keys.push(p.x);
    p.y = 44 + level * gap;
    for (const kid of [n.l, n.r]) place(kid, level + (state.glued && isRed(kid) ? 0 : 1), group);
  };
  place(root, 0, null);

  const prims = [];
  if (state.glued) {
    for (const g of groups) {
      const from = Math.min(...g.keys);
      const to = Math.max(...g.keys);
      const y = 44 + g.level * gap;
      prims.push({ k: "box", id: `grp-${g.id}`, x: from - r - 6, y: y - r - 6, w: to - from + 2 * r + 12, h: 2 * r + 12 });
    }
  }
  for (const { node, x, y } of pos.values()) {
    for (const kid of [node.l, node.r]) {
      if (!kid) continue;
      const p = pos.get(kid.id);
      prims.push({ k: "edge", id: `te-${kid.id}`, ...trimLine(x, y, p.x, p.y, r, r) });
    }
    prims.push({
      k: "node", id: node.id, x, y, r, label: node.v,
      state: [node.red ? "red" : "black", ...(node === active ? ["active"] : [])],
      note: notes[node.id] ?? "",
    });
  }
  return prims;
}

/** `n` moves down to `side`. The new top takes over its colour. */
function rotate(n, side) {
  const top = n[other(side)];
  n[other(side)] = top[side];
  top[side] = n;
  top.red = n.red;
  n.red = true;
  return top;
}

/** Walk down to x and return the way there: [{ node, side }, ...]. */
function wayTo(state, x) {
  const way = [];
  let n = state.root;
  while (n && n.v !== x) {
    const side = x < n.v ? "l" : "r";
    way.push({ node: n, side });
    n = n[side];
  }
  return { way, node: n };
}

function attach(state, above, sub) {
  if (above) above.node[above.side] = sub;
  else state.root = sub;
}

function insert(state, x, snap) {
  const { way } = wayTo(state, x);
  const leaf = tnode(x, { red: true });
  attach(state, way[way.length - 1], leaf);
  if (!way.length) {
    leaf.red = false;
    snap(`${x} is the first key. The root is black.`, 9, leaf);
    return;
  }
  const parent = way[way.length - 1].node;
  snap(`${x} goes under ${parent.v}, as in any search tree, and it is red. A red node changes no count of blacks.${parent.red ? "" : ` ${parent.v} is black, so there is nothing to repair.`}`, 1, leaf);
  for (let i = way.length - 1; i >= 0; i--) {
    const { node, side } = way[i];
    const child = node[side];
    const inner = child[other(side)];
    if (!child.red || !(isRed(inner) || isRed(child[side]))) continue;
    const grand = isRed(inner) ? inner : child[side];
    snap(`${child.v} and ${grand.v} are both red. That is not allowed. The place to repair is the black node above them: ${node.v}.`, 3, node);
    const uncle = node[other(side)];
    if (isRed(uncle)) {
      node.red = true;
      node.l.red = node.r.red = false;
      snap(`Both children of ${node.v} are red, so its group is full. Split it: ${node.l.v} and ${node.r.v} become black, each a group of its own. ${node.v} becomes red and joins the group above.`, 5, node);
      continue;
    }
    if (isRed(inner)) {
      node[side] = rotate(child, side);
      snap(`A zigzag. Rotate ${child.v} to the ${word(side)}, and it is a straight line.`, 7, node[side]);
    }
    const top = rotate(node, other(side));
    attach(state, way[i - 1], top);
    snap(`Rotate ${node.v} to the ${word(other(side))}. ${top.v} is now the black one in the middle, with a red key on each side. Done.`, 8, top);
    break;
  }
  if (state.root.red) {
    state.root.red = false;
    snap(`The root has turned red. Make it black: every way down gets one more, so they stay equal. Only here does the tree get taller.`, 9, state.root);
  }
}

function remove(state, x, snap) {
  let { way, node } = wayTo(state, x);
  if (node.l && node.r) {
    const from = node;
    way.push({ node, side: "r" });
    node = node.r;
    while (node.l) {
      way.push({ node, side: "l" });
      node = node.l;
    }
    snap(`${x} has two children. The next larger key, ${node.v}, takes its place, and we remove that node instead.`, 1, from, { [node.id]: "remove" });
    from.v = node.v;
  }
  const child = node.l || node.r;
  attach(state, way[way.length - 1], child);
  if (child) child.red = false;
  if (child || node.red || !way.length) {
    snap(child ? `The removed node was black, and its red child ${child.v} takes over: it moves up and becomes black.` : node.red ? "The removed node was red. No count of blacks has changed." : "That was the last key.", 2, child);
    return;
  }
  for (let i = way.length - 1; i >= 0; i--) {
    let { node: n, side } = way[i];
    let above = way[i - 1];
    snap(`A black node is missing on the ${word(side)} side of ${n.v}.`, 3, n, { [n.id]: `${word(side)}: 1 short` });
    let sibling = n[other(side)];
    if (sibling.red) {
      const top = rotate(n, side);
      attach(state, above, top);
      above = { node: top, side };
      snap(`The sibling ${sibling.v} is red, so it is part of our own group and cannot help. Rotate ${n.v}, and its real neighbour comes into view.`, 4, n, { [n.id]: `${word(side)}: 1 short` });
      sibling = n[other(side)];
    }
    if (!isRed(sibling.l) && !isRed(sibling.r)) {
      const wasRed = n.red;
      sibling.red = true;
      n.red = false;
      snap(`The neighbour ${sibling.v} has no red key to lend. So merge: ${sibling.v} becomes red and joins ${n.v}. ${wasRed ? `${n.v} was red, and is now the black that was missing. Done.` : `Now the whole tree at ${n.v} is one short.`}`, 6, n);
      if (wasRed) return;
      continue;
    }
    if (!isRed(sibling[other(side)])) {
      n[other(side)] = rotate(sibling, other(side));
      snap(`The red key is on the inside. Rotate ${sibling.v} to bring it to the outside.`, 9, n[other(side)]);
    }
    const top = rotate(n, side);
    top.l.red = top.r.red = false;
    attach(state, above, top);
    snap(`Borrow. ${n.v} comes down as the missing black, and ${top.v} goes up in its place. Done.`, 9, top);
    return;
  }
  snap("We reached the root. Every way down is one shorter, so they are equal again.", 7, state.root);
}
