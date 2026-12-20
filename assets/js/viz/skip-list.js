// Skip list: sorted linked list with express lanes. Search drops down a level
// whenever the next node would overshoot. Insert flips coins for height.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 760;
const MAXL = 4;
const BOX = 34;
const LEVEL_GAP = 52;
const BASE_Y = 236;

function rng(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 2 ** 32;
  };
}

function layout(list) {
  const cols = list.length + 2; // head + values + tail sentinel
  const gap = Math.min(78, (W - 60) / cols);
  const x0 = (W - gap * (cols - 1)) / 2;
  return (i) => x0 + i * gap; // i = 0 head, 1..n values, n+1 nil
}

/** list: [{id, v, h}] sorted. marks: {path:Set("col:level"), cur: "col:level", cmp: "col:level", newId} */
function draw(list, marks = {}) {
  const scene = [];
  const x = layout(list);
  const y = (lvl) => BASE_Y - lvl * LEVEL_GAP;
  const cols = [{ id: "head", v: "−∞", h: MAXL }, ...list, { id: "nil", v: "+∞", h: MAXL }];
  cols.forEach((c, ci) => {
    for (let l = 0; l < c.h; l++) {
      let state;
      if (marks.cur === `${c.id}:${l}`) state = "active";
      else if (marks.cmp === `${c.id}:${l}`) state = "compare";
      else if (marks.path?.has(`${c.id}:${l}`)) state = "path";
      else if (marks.found === c.id) state = "done";
      else if (marks.newId === c.id) state = "new";
      else if (c.id === "head" || c.id === "nil") state = "ghost";
      scene.push({ k: "node", id: `${c.id}-${l}`, shape: "rect", x: x(ci), y: y(l), w: BOX + 8, h: BOX, label: c.v, state });
    }
    if (c.id !== "head" && c.id !== "nil") scene.push({ k: "text", id: `${c.id}-h`, x: x(ci), y: BASE_Y + 34, text: `h=${c.h}`, variant: "muted" });
  });
  // Links per level.
  for (let l = 0; l < MAXL; l++) {
    const members = cols.map((c, ci) => ({ c, ci })).filter(({ c }) => c.h > l);
    for (let k = 0; k + 1 < members.length; k++) {
      const a = members[k];
      const b = members[k + 1];
      const id = `e-${a.c.id}-${l}`;
      const onPath = marks.edges?.has(`${a.c.id}:${l}`);
      scene.push({ k: "edge", id, x1: x(a.ci) + (BOX + 8) / 2, y1: y(l), x2: x(b.ci) - (BOX + 8) / 2, y2: y(l), arrow: true, state: onPath ? "path" : marks.newEdges?.has(`${a.c.id}:${l}`) ? "new" : undefined });
    }
    scene.push({ k: "text", id: `lvl${l}`, x: 14, y: y(l), text: `L${l}`, anchor: "start", variant: "muted" });
  }
  return scene;
}

const CODE = {
  search: [
    "search(x):",
    "  node = head; level = top",
    "  while level >= 0:",
    "    while node.next[level].key < x:",
    "      node = node.next[level]   # move right",
    "    level -= 1                  # drop down",
    "  node = node.next[0]",
    "  return node if node.key == x",
  ],
  insert: [
    "insert(x):",
    "  find the last node before x on every level",
    "  h = 1",
    "  while coin flip is heads and h < MAX: h += 1",
    "  new = Node(x, height h)",
    "  for level in 0..h-1:",
    "    splice new in after update[level]",
  ],
};

function walk(list, x, rec, base, code) {
  const cols = [{ id: "head", v: -Infinity, h: MAXL }, ...list, { id: "nil", v: Infinity, h: MAXL }];
  let ci = 0;
  const path = new Set(["head:" + (MAXL - 1)]);
  const edges = new Set();
  const update = [];
  let steps = 0;
  for (let l = MAXL - 1; l >= 0; l--) {
    for (;;) {
      let nj = ci + 1;
      while (cols[nj].h <= l) nj++;
      const next = cols[nj];
      steps++;
      rec.snap(
        next.v < x
          ? `Level ${l}: next is ${next.v}, which is less than ${x}. Move right.`
          : `Level ${l}: next is ${next.v === Infinity ? "the end" : next.v}, which is ${next.v === x ? "equal to" : "not less than"} ${x}. Going right would overshoot, so drop down.`,
        { code, line: next.v < x ? 5 : 6, ...base(), marks: { path: new Set(path), edges: new Set(edges), cur: `${cols[ci].id}:${l}`, cmp: `${next.id}:${l}` } },
      );
      if (next.v < x) {
        edges.add(`${cols[ci].id}:${l}`);
        ci = nj;
        path.add(`${cols[ci].id}:${l}`);
      } else break;
    }
    update[l] = cols[ci];
    if (l > 0) path.add(`${cols[ci].id}:${l - 1}`);
  }
  return { at: ci, next: cols[ci + 1], update, path, edges, steps };
}

export default {
  title: "Skip list",
  size: [W, 290],
  legend: [
    ["active", "current node"],
    ["compare", "next node being checked"],
    ["path", "search path"],
    ["new", "inserted"],
  ],
  code: CODE,
  fields: [{ name: "value", label: "Value", type: "number", value: "42", action: "search" }],
  actions: [
    { id: "search", label: "Search", primary: true },
    { id: "insert", label: "Insert" },
  ],
  runLabel: "Reset",

  setup() {
    const rand = rng(7);
    const vals = [3, 9, 14, 21, 30, 42, 57, 66];
    const heights = [1, 3, 1, 2, 1, 4, 1, 2];
    const state = { list: vals.map((v, i) => ({ id: `s${v}`, v, h: heights[i] })), rand };
    const rec = new Recorder(({ marks } = {}) => draw(state.list, marks));
    rec.snap("A sorted linked list at level 0, plus sparser 'express lanes' above it. Each node got its height from coin flips, so about half reach level 1, a quarter reach level 2, and so on.", { code: "search" });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    const x = parseNumbers(params.value, { limit: 1, min: 0, max: 99 })[0];
    if (x == null) throw inputError("Type a number between 0 and 99.");
    const rec = new Recorder(({ marks } = {}) => draw(state.list, marks));
    const base = () => ({ panels: [{ label: "Nodes", value: state.list.length }] });

    if (id === "search") {
      rec.snap(`Search for ${x}. Start at the top level of the head, the express lane with the longest jumps.`, { code: "search", line: 2, ...base(), marks: { cur: `head:${MAXL - 1}` } });
      const r = walk(state.list, x, rec, base, "search");
      const found = r.next.v === x;
      rec.snap(
        found
          ? `Found ${x} after ${r.steps} comparisons. A plain linked list would have checked ${state.list.findIndex((n) => n.v === x) + 1} nodes; the gap grows with size: O(log n) versus O(n).`
          : `${x} is not in the list. It would sit right after ${r.update[0].v === -Infinity ? "the head" : r.update[0].v}.`,
        { code: "search", line: 8, ...base(), marks: { path: r.path, edges: r.edges, found: found ? r.next.id : null } },
      );
      return rec.frames;
    }

    if (id === "insert") {
      if (state.list.some((n) => n.v === x)) throw inputError(`${x} is already in the list. Try a different value.`);
      if (state.list.length >= 12) throw inputError("This demo holds up to 12 values. Reset to start over.");
      rec.snap(`Insert ${x}. First search for it, remembering the last node visited on each level; those are the nodes whose pointers will change.`, { code: "insert", line: 2, ...base(), marks: { cur: `head:${MAXL - 1}` } });
      const r = walk(state.list, x, rec, base, "insert");
      let h = 1;
      const flips = [];
      while (h < MAXL && state.rand() < 0.5) {
        flips.push("heads");
        h++;
      }
      if (h < MAXL) flips.push("tails");
      rec.snap(`Flip coins for the height: ${flips.join(", ")}. Height ${h}. No rebalancing logic, just luck, and on average it keeps the lanes evenly spaced.`, { code: "insert", line: 4, ...base(), marks: { path: r.path } });
      const node = { id: `s${x}`, v: x, h };
      const pos = state.list.findIndex((n) => n.v > x);
      state.list.splice(pos < 0 ? state.list.length : pos, 0, node);
      const newEdges = new Set();
      for (let l = 0; l < h; l++) {
        newEdges.add(`${r.update[l].id}:${l}`);
        newEdges.add(`${node.id}:${l}`);
      }
      rec.snap(`Splice ${x} in on levels 0 to ${h - 1}, exactly like a linked list insert on each lane. Nothing else moves.`, { code: "insert", line: 7, ...base(), marks: { newId: node.id, newEdges } });
      return rec.frames;
    }
    return [];
  },
};
