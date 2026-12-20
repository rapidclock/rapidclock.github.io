// Binary search tree playground: insert, search, delete (all three cases),
// and a "sorted input" button that shows how an unbalanced BST degrades.
import { Recorder, parseNumbers, inputError } from "./engine.js";
import { tnode, drawTree, height, size } from "./tree-common.js";

const CODE = {
  search: ["search(node, x):", "  while node is not null:", "    if x == node.key: return node", "    if x < node.key: node = node.left", "    else: node = node.right", "  return null"],
  insert: ["insert(root, x):", "  walk down as in search", "  until the child slot is empty", "  put Node(x) in that slot"],
  delete: [
    "delete(x):",
    "  find node with key x",
    "  if it has no children: remove it",
    "  elif it has one child: lift the child up",
    "  else:",
    "    s = smallest key in right subtree",
    "    copy s.key into node",
    "    delete s (it has at most one child)",
  ],
};

function insertRaw(root, v) {
  const n = tnode(v);
  if (!root) return n;
  let cur = root;
  for (;;) {
    if (v < cur.v) {
      if (!cur.l) return (cur.l = n), root;
      cur = cur.l;
    } else {
      if (!cur.r) return (cur.r = n), root;
      cur = cur.r;
    }
  }
}

export default {
  title: "Binary search tree playground",
  size: [720, 340],
  legend: [
    ["active", "current node"],
    ["path", "path taken"],
    ["new", "inserted"],
    ["done", "found"],
    ["warn", "being removed"],
  ],
  code: CODE,
  fields: [{ name: "value", label: "Value", type: "number", value: "9", action: "insert" }],
  actions: [
    { id: "insert", label: "Insert", primary: true },
    { id: "search", label: "Search" },
    { id: "delete", label: "Delete" },
    { id: "sorted", label: "Rebuild from sorted input" },
  ],
  runLabel: "Reset",

  setup() {
    const state = { root: null };
    for (const v of [50, 30, 70, 20, 40, 60, 80, 35, 65]) state.root = insertRaw(state.root, v);
    const rec = new Recorder(() => drawTree(state.root).scene);
    rec.snap("Every node's left subtree holds smaller keys and its right subtree larger ones. That single rule lets each comparison throw away a whole side of the tree.", {
      code: "search",
      panels: [{ label: "Height", value: height(state.root) }, { label: "Nodes", value: size(state.root) }],
    });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    let marks = {};
    const rec = new Recorder(() => drawTree(state.root, marks).scene);
    const snap = (c, code, line) => rec.snap(c, { code, line, panels: [{ label: "Height", value: height(state.root) }, { label: "Nodes", value: size(state.root) }] });

    if (id === "sorted") {
      state.root = null;
      const vals = [10, 20, 30, 40, 50, 60, 70];
      marks = {};
      snap("Start empty and insert 10, 20, 30, … in sorted order.", "insert", 1);
      for (const v of vals) {
        state.root = insertRaw(state.root, v);
        let n = state.root;
        while (n.r) n = n.r;
        marks = { states: { [n.id]: "new" } };
        snap(`Insert ${v}. It is larger than everything so far, so it always goes right.`, "insert", 4);
      }
      marks = {};
      snap("The tree has become a linked list leaning to the right. Height equals the number of nodes, so search is O(n). This is why balanced trees (AVL, red-black) exist.", "insert", null);
      return rec.frames;
    }

    const x = parseNumbers(params.value, { limit: 1 })[0];
    if (x == null) throw inputError("Type a number in the Value box first.");

    const walk = (code, stopAtEqual = true) => {
      const L = code === "search" ? [3, 4, 5] : [2, 2, 2];
      const path = [];
      let n = state.root;
      while (n) {
        path.push(n);
        const st = {};
        path.forEach((p) => (st[p.id] = "path"));
        st[n.id] = "active";
        marks = { states: st, edgeStates: Object.fromEntries(path.slice(1).map((p) => [p.id, "path"])) };
        if (x === n.v && stopAtEqual) {
          st[n.id] = "done";
          snap(`${x} equals ${n.v}. Found it after ${path.length} comparison${path.length > 1 ? "s" : ""}.`, code, L[0]);
          return { node: n, path };
        }
        const dir = x < n.v ? "left" : "right";
        snap(`${x} is ${x < n.v ? "less" : "greater"} than ${n.v}, so it can only be in the ${dir} subtree. Ignore the other side entirely.`, code, x < n.v ? L[1] : L[2]);
        n = x < n.v ? n.l : n.r;
      }
      return { node: null, path };
    };

    if (id === "search") {
      const r = walk("search");
      if (!r.node) snap(`Fell off the tree: ${x} is not here. Only ${r.path.length} of ${size(state.root)} nodes were checked.`, "search", 6);
      return rec.frames;
    }

    if (id === "insert") {
      if (size(state.root) >= 15) throw inputError("This demo holds up to 15 nodes. Delete some or reset.");
      if (!state.root) {
        state.root = tnode(x);
        marks = { states: { [state.root.id]: "new" } };
        snap(`The tree was empty, so ${x} becomes the root.`, "insert", 4);
        return rec.frames;
      }
      const r = walk("insert");
      if (r.node) {
        snap(`${x} is already in the tree. This version keeps keys unique, so nothing changes.`, "insert", 2);
        return rec.frames;
      }
      const parent = r.path[r.path.length - 1];
      const n = tnode(x);
      if (x < parent.v) parent.l = n;
      else parent.r = n;
      marks = { states: { [n.id]: "new" } };
      snap(`The ${x < parent.v ? "left" : "right"} slot of ${parent.v} is empty. Put ${x} there. New keys always arrive as leaves, so nothing else moves.`, "insert", 4);
      return rec.frames;
    }

    if (id === "delete") {
      const r = walk("delete");
      if (!r.node) {
        snap(`${x} is not in the tree, so there is nothing to delete.`, "delete", 2);
        return rec.frames;
      }
      const target = r.node;
      const parent = r.path[r.path.length - 2] || null;
      const replace = (p, oldN, newN) => {
        if (!p) state.root = newN;
        else if (p.l === oldN) p.l = newN;
        else p.r = newN;
      };
      if (!target.l && !target.r) {
        marks = { states: { [target.id]: "warn" } };
        snap(`${x} is a leaf. Just cut it off.`, "delete", 3);
        replace(parent, target, null);
        marks = {};
        snap(`Removed ${x}.`, "delete", 3);
        return rec.frames;
      }
      if (!target.l || !target.r) {
        const child = target.l || target.r;
        marks = { states: { [target.id]: "warn", [child.id]: "active" } };
        snap(`${x} has one child, ${child.v}. Everything under ${child.v} is already on the correct side of ${parent ? parent.v : "the rest"}, so the child can simply take its place.`, "delete", 4);
        replace(parent, target, child);
        marks = { states: { [child.id]: "done" } };
        snap(`${child.v}'s subtree moved up one level. The ordering rule still holds.`, "delete", 4);
        return rec.frames;
      }
      // Two children: find the in-order successor.
      let sp = target;
      let s = target.r;
      marks = { states: { [target.id]: "warn", [s.id]: "active" } };
      snap(`${x} has two children, so we can't just lift one up. Replace it with its successor: the smallest key in its right subtree. Step right once…`, "delete", 6);
      while (s.l) {
        sp = s;
        s = s.l;
        marks = { states: { [target.id]: "warn", [s.id]: "active" } };
        snap(`…then go left as far as possible: ${s.v}.`, "delete", 6);
      }
      marks = { states: { [target.id]: "warn", [s.id]: "compare" } };
      snap(`${s.v} is the successor. It is bigger than everything in ${x}'s left subtree and smaller than everything else on the right, so it fits perfectly in ${x}'s spot.`, "delete", 6);
      const oldV = target.v;
      target.v = s.v;
      marks = { states: { [target.id]: "done", [s.id]: "warn" } };
      snap(`Copy ${s.v} into the node that held ${oldV}.`, "delete", 7);
      if (sp === target) sp.r = s.r;
      else sp.l = s.r;
      marks = { states: { [target.id]: "done" } };
      snap(`Now remove the old ${s.v} node. It had no left child, so this is the easy one-child or leaf case.`, "delete", 8);
      return rec.frames;
    }
    return [];
  },
};
