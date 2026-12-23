// B-tree with up to four keys in a node: search, insert with splits, delete with
// borrowing and merging. The steps are those of the program on the page.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const MOST = 4;
const LEAST = MOST / 2;
const W = 760;
const KEY = 32;
const ROOM = 20;

const CODE = {
  search: [
    "look at the keys in this node",
    "it is here: found",
    "this is a leaf: not there",
    "go down through the gap",
  ],
  insert: [
    "search down to a leaf",
    "put the key in its place",
    "more than 4 keys? split:",
    "  the middle key moves up",
    "  the rest become two nodes",
    "root split: a new root on top",
  ],
  delete: [
    "in an inner node? swap with the",
    "  next larger key, in a leaf",
    "take the key out of the leaf",
    "fewer than 2 keys left?",
    "  a neighbour has 3 or more:",
    "    borrow, by way of the parent",
    "  otherwise: merge with one, and",
    "    take a key from the parent",
    "root empty: one level less",
  ],
};

let uid = 0;
const make = (keys, kids = []) => ({ id: `b${uid++}`, keys, kids });

export default {
  title: "B-tree: up to four keys in a node",
  size: [W, 300],
  layout: "wide",
  legend: [
    ["active", "looking here"],
    ["new", "new, or just moved"],
    ["warn", "too many or too few keys"],
    ["done", "found"],
  ],
  code: CODE,
  fields: [{ name: "value", label: "Key", type: "number", value: "11", action: "search" }],
  actions: [
    { id: "search", label: "Search", primary: true },
    { id: "insert", label: "Insert" },
    { id: "delete", label: "Delete" },
    { id: "sorted", label: "Insert 1 to 17 in order" },
  ],
  runLabel: "Reset",

  setup() {
    const state = { root: make([]), looks: 0 };
    for (let v = 1; v <= 16; v++) insert(state, v, () => {});
    const rec = recorder(state);
    rec.snap("Sixteen keys, and every leaf is on the same level. Search for 11, then insert 17.", { code: "search", panels: panels(state) });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    const rec = recorder(state);
    const code = id === "sorted" ? "insert" : id;
    const snap = (caption, line, marks = {}) => rec.snap(caption, { code, line, marks, panels: panels(state) });
    if (id === "sorted") {
      state.root = make([]);
      for (let v = 1; v <= 17; v++) insert(state, v, v > 4 && v !== 6 && v !== 7 ? snap : () => {});
      snap("Seventeen keys in sorted order. Three levels, and every leaf is on the lowest one.", null);
      return rec.frames;
    }
    const x = parseNumbers(params.value, { limit: 1 })[0];
    if (x == null) throw inputError("Type a number in the Key box first.");
    if (id === "search") search(state, x, snap);
    else if (id === "insert") {
      if (count(state.root) >= 21) throw inputError("There is room for 21 keys. Delete some, or reset.");
      if (has(state.root, x)) throw inputError(`${x} is already in the tree.`);
      insert(state, x, snap);
    } else {
      if (!has(state.root, x)) throw inputError(`${x} is not in the tree.`);
      remove(state, x, snap);
    }
    return rec.frames;
  },
};

const count = (n) => n.keys.length + n.kids.reduce((sum, kid) => sum + count(kid), 0);
const levels = (n) => 1 + (n.kids.length ? levels(n.kids[0]) : 0);
const nodes = (n) => 1 + n.kids.reduce((sum, kid) => sum + nodes(kid), 0);
const gapFor = (n, x) => {
  const i = n.keys.findIndex((k) => k >= x);
  return i < 0 ? n.keys.length : i;
};
const has = (n, x) => n.keys.includes(x) || (n.kids.length > 0 && has(n.kids[gapFor(n, x)], x));
const list = (keys) => (keys.length > 1 ? `${keys.slice(0, -1).join(", ")} and ${keys[keys.length - 1]}` : `${keys[0]}`);

function panels(state) {
  return [
    { label: "Levels", value: levels(state.root) },
    { label: "Nodes", value: nodes(state.root) },
    { label: "Keys", value: count(state.root) },
  ];
}

function recorder(state) {
  return new Recorder(({ marks } = {}) => scene(state.root, marks || {}));
}

function scene(root, { node = {}, key = {} }) {
  const widthOf = (n) => Math.max(1, n.keys.length) * KEY;
  // Give each subtree the room its leaves need, then centre parents above.
  const room = new Map();
  const measure = (n) => {
    const below = n.kids.reduce((sum, kid) => sum + measure(kid), 0) + ROOM * Math.max(0, n.kids.length - 1);
    const w = Math.max(widthOf(n), below);
    room.set(n, w);
    return w;
  };
  const total = measure(root);
  const scale = Math.min(1, (W - 24) / total);
  const gap = Math.min(92, 190 / Math.max(1, levels(root) - 1));
  const boxes = [];
  const edges = [];
  const place = (n, left, y) => {
    const w = widthOf(n) * scale;
    const cx = left + (room.get(n) * scale) / 2;
    const x = cx - w / 2;
    const step = KEY * scale;
    boxes.push({ k: "box", id: n.id, x: x - 4, y: y - 4, w: w + 8, h: 38, state: node[n.id] });
    n.keys.forEach((k, i) => {
      boxes.push({ k: "node", shape: "rect", id: `k${k}`, x: x + (i + 0.5) * step, y: y + 15, w: step - 3, h: 28, label: k, state: key[k] });
    });
    const inner = n.kids.reduce((sum, kid) => sum + room.get(kid), 0) + ROOM * Math.max(0, n.kids.length - 1);
    let at = cx - (inner * scale) / 2;
    n.kids.forEach((kid, i) => {
      edges.push({ k: "edge", id: `e-${kid.id}`, x1: x + i * step, y1: y + 34, x2: at + (room.get(kid) * scale) / 2, y2: y + gap - 5, state: node[kid.id] === "active" ? "active" : undefined });
      place(kid, at, y + gap);
      at += (room.get(kid) + ROOM) * scale;
    });
  };
  place(root, (W - total * scale) / 2, 36);
  return [...edges, ...boxes];
}

function search(state, x, snap) {
  let n = state.root;
  let looks = 1;
  for (;;) {
    const at = { node: { [n.id]: "active" } };
    if (n.keys.includes(x)) {
      snap(`${x} is in this node. Found, after looking at ${looks} ${looks > 1 ? "nodes" : "node"}.`, 2, { node: { [n.id]: "active" }, key: { [x]: "done" } });
      return;
    }
    if (!n.kids.length) {
      snap(`This is a leaf, and ${x} is not in it. So it is nowhere. Looked at ${looks} nodes.`, 3, at);
      return;
    }
    const i = gapFor(n, x);
    const where = i === 0 ? `smaller than ${n.keys[0]}` : i === n.keys.length ? `larger than ${n.keys[i - 1]}` : `between ${n.keys[i - 1]} and ${n.keys[i]}`;
    snap(`${x} is ${where}. Go down through that gap.`, 4, at);
    n = n.kids[i];
    looks++;
  }
}

function insert(state, x, snap) {
  const way = [];
  let n = state.root;
  while (n.kids.length) {
    const i = gapFor(n, x);
    way.push({ n, i });
    n = n.kids[i];
  }
  n.keys.splice(gapFor(n, x), 0, x);
  snap(`${x} goes into this leaf.${n.keys.length > MOST ? "" : " There is room. Done."}`, 2, { node: { [n.id]: n.keys.length > MOST ? "warn" : "active" }, key: { [x]: "new" } });
  while (n.keys.length > MOST) {
    const half = n.keys.length >> 1;
    const middle = n.keys[half];
    const right = make(n.keys.splice(half + 1), n.kids.splice(half + 1));
    n.keys.pop();
    const up = way.pop();
    if (up) {
      up.n.keys.splice(up.i, 0, middle);
      up.n.kids.splice(up.i + 1, 0, right);
      const over = up.n.keys.length > MOST;
      snap(`Five keys are too many. ${middle}, the middle one, moves up. ${list(n.keys)} stay, and ${list(right.keys)} become a new node.${over ? " Now the node above has five." : ""}`, 4, { node: { [n.id]: "active", [right.id]: "new", ...(over ? { [up.n.id]: "warn" } : {}) }, key: { [middle]: "new" } });
      n = up.n;
    } else {
      state.root = make([middle], [n, right]);
      snap(`Five keys, and this is the root. ${middle} becomes a new root. All leaves are now one level lower, all at the same time.`, 6, { node: { [n.id]: "active", [right.id]: "new" }, key: { [middle]: "new" } });
      return;
    }
  }
}

function remove(state, x, snap) {
  const way = [];
  let n = state.root;
  while (n.kids.length) {
    let i = gapFor(n, x);
    if (n.keys[i] === x) {
      let leaf = n.kids[i + 1];
      while (leaf.kids.length) leaf = leaf.kids[0];
      const next = leaf.keys[0];
      snap(`${x} separates two nodes, so it cannot just go. The next larger key, ${next}, is in a leaf. It takes the place of ${x}.`, 2, { node: { [leaf.id]: "active" }, key: { [x]: "warn", [next]: "new" } });
      leaf.keys.shift();
      n.keys[i] = next;
      way.push({ n, i: i + 1 });
      n = n.kids[i + 1];
      while (n.kids.length) {
        way.push({ n, i: 0 });
        n = n.kids[0];
      }
      x = null;
      break;
    }
    way.push({ n, i });
    n = n.kids[i];
  }
  if (x != null) n.keys.splice(n.keys.indexOf(x), 1);
  const few = (m) => m !== state.root && m.keys.length < LEAST;
  snap(`${x != null ? `${x} is taken out of its leaf` : "The leaf has given its smallest key"}.${few(n) ? ` ${n.keys.length} key is too few.` : " Enough keys are left. Done."}`, 3, { node: { [n.id]: few(n) ? "warn" : "active" } });
  while (few(n)) {
    const { n: up, i } = way.pop();
    const left = up.kids[i - 1];
    const right = up.kids[i + 1];
    if (left && left.keys.length > LEAST) {
      const down = up.keys[i - 1];
      const lift = left.keys.pop();
      n.keys.unshift(down);
      up.keys[i - 1] = lift;
      if (left.kids.length) n.kids.unshift(left.kids.pop());
      snap(`The left neighbour can spare a key. ${down} comes down, and ${lift} goes up in its place. Done.`, 6, { node: { [n.id]: "active" }, key: { [down]: "new", [lift]: "new" } });
      return;
    }
    if (right && right.keys.length > LEAST) {
      const down = up.keys[i];
      const lift = right.keys.shift();
      n.keys.push(down);
      up.keys[i] = lift;
      if (right.kids.length) n.kids.push(right.kids.shift());
      snap(`The right neighbour can spare a key. ${down} comes down, and ${lift} goes up in its place. Done.`, 6, { node: { [n.id]: "active" }, key: { [down]: "new", [lift]: "new" } });
      return;
    }
    const j = Math.max(i - 1, 0);
    const a = up.kids[j];
    const [b] = up.kids.splice(j + 1, 1);
    const [down] = up.keys.splice(j, 1);
    a.keys.push(down, ...b.keys);
    a.kids.push(...b.kids);
    if (up === state.root && !up.keys.length) {
      state.root = a;
      snap(`No neighbour can spare one, so merge, and take ${down} from the parent. The root is now empty and disappears: one level less.`, 9, { node: { [a.id]: "active" }, key: { [down]: "new" } });
      return;
    }
    snap(`No neighbour can spare one, so merge the two, with ${down} from the parent between them.${few(up) ? " Now the parent has too few." : " Done."}`, 8, { node: { [a.id]: "active", ...(few(up) ? { [up.id]: "warn" } : {}) }, key: { [down]: "new" } });
    n = up;
  }
}
