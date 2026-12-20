// Union-find (disjoint set union) on ten elements. The forest is drawn from
// the parent array, which is shown underneath: the array is the real data
// structure, the trees are just a way of reading it.
import { Recorder, trimLine, cellRow, parseNumbers, inputError } from "./engine.js";

const W = 720;
const N = 10;
const ARRAY_Y = 300;
const CELL = 40;
const GAP = 8;
const ARRAY_X = (W - (N * CELL + (N - 1) * GAP)) / 2;

function rootOf(s, x) {
  while (s.parent[x] !== x) x = s.parent[x];
  return x;
}

function layout(s) {
  const kids = Array.from({ length: N }, () => []);
  const roots = [];
  for (let i = 0; i < N; i++) (s.parent[i] === i ? roots : kids[s.parent[i]]).push(i);
  const leaves = (n) => (kids[n].length ? kids[n].reduce((t, c) => t + leaves(c), 0) : 1);
  const depthOf = (n) => (kids[n].length ? 1 + Math.max(...kids[n].map(depthOf)) : 0);
  const L = roots.reduce((t, r) => t + leaves(r), 0);
  const between = 18;
  const slot = Math.min(66, (W - 40 - (roots.length - 1) * between) / L);
  const maxDepth = Math.max(...roots.map(depthOf));
  const gap = maxDepth ? Math.min(76, 196 / maxDepth) : 76;
  let cursor = (W - (L * slot + (roots.length - 1) * between)) / 2;
  const pos = {};
  const place = (n, d) => {
    if (!kids[n].length) {
      pos[n] = [cursor + slot / 2, 56 + d * gap];
      cursor += slot;
      return;
    }
    kids[n].forEach((c) => place(c, d + 1));
    const xs = kids[n].map((c) => pos[c][0]);
    pos[n] = [(Math.min(...xs) + Math.max(...xs)) / 2, 56 + d * gap];
  };
  roots.forEach((r, i) => {
    if (i) cursor += between;
    place(r, 0);
  });
  // Tall, thin trees (the naive worst case) would stack circles on top of
  // each other, so lean single-child chains to the right instead.
  if (gap < 40) {
    const shift = (n, dx) => {
      pos[n][0] += dx;
      kids[n].forEach((c) => shift(c, dx));
    };
    const lean = (n) => {
      if (kids[n].length === 1) shift(kids[n][0], pos[n][0] + 36 - pos[kids[n][0]][0]);
      kids[n].forEach(lean);
    };
    roots.forEach(lean);
    const maxX = Math.max(...Object.values(pos).map((p) => p[0]));
    if (maxX > W - 24) for (const p of Object.values(pos)) p[0] -= maxX - (W - 24);
  }
  return { pos, maxDepth };
}

// mk: { nodes: {i: state}, edges: {i: state}, cells: {i: state} }
function draw(s, mk) {
  const scene = [];
  const { pos } = layout(s);
  for (let i = 0; i < N; i++) {
    if (s.parent[i] === i) continue;
    const [x1, y1] = pos[i];
    const [x2, y2] = pos[s.parent[i]];
    scene.push({ k: "edge", id: `p${i}`, ...trimLine(x1, y1, x2, y2, 18, 21), arrow: true, state: mk.edges?.[i] });
  }
  for (let i = 0; i < N; i++) {
    const root = s.parent[i] === i;
    scene.push({ k: "node", id: `n${i}`, x: pos[i][0], y: pos[i][1], r: 18, label: i, state: mk.nodes?.[i], note: root && s.smart && s.size[i] > 1 ? `size ${s.size[i]}` : "" });
  }
  const row = cellRow(s.parent, { id: "c", x: ARRAY_X, y: ARRAY_Y, size: CELL, gap: GAP, states: mk.cells || {} });
  scene.push(...row.prims);
  scene.push({ k: "text", id: "plabel", x: ARRAY_X - 12, y: ARRAY_Y + 4, text: "parent", anchor: "end", variant: "muted", size: 12 });
  return scene;
}

const CODE = {
  find: ["find(x):", "  while parent[x] != x:", "    x = parent[x]", "  return x"],
  findc: [
    "find(x):",
    "  root = x",
    "  while parent[root] != root:",
    "    root = parent[root]",
    "  while x != root:          # path compression",
    "    parent[x], x = root, parent[x]",
    "  return root",
  ],
  union: [
    "union(a, b):",
    "  ra, rb = find(a), find(b)",
    "  if ra == rb: return False  # already together",
    "  if size[ra] > size[rb]: swap(ra, rb)",
    "  parent[ra] = rb   # smaller tree under larger",
    "  size[rb] += size[ra]",
    "  return True",
  ],
  unionn: ["union(a, b):", "  ra, rb = find(a), find(b)", "  if ra == rb: return False", "  parent[ra] = rb   # no size check"],
};

function fresh(smart) {
  return { smart, parent: Array.from({ length: N }, (_, i) => i), size: Array(N).fill(1) };
}

// Plain union without recording, used for the starting groups.
function quietUnion(s, a, b) {
  let ra = rootOf(s, a);
  let rb = rootOf(s, b);
  if (ra === rb) return;
  if (s.smart && s.size[ra] > s.size[rb]) [ra, rb] = [rb, ra];
  s.parent[ra] = rb;
  s.size[rb] += s.size[ra];
}

export default {
  title: "Union-find",
  size: [W, 345],
  legend: [
    ["active", "current"],
    ["path", "path to the root"],
    ["done", "root"],
    ["new", "parent changed"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Version",
      type: "select",
      value: "smart",
      options: [
        { value: "smart", label: "Union by size + path compression" },
        { value: "naive", label: "Naive: no tricks" },
      ],
    },
    { name: "a", label: "a", type: "number", value: "0", action: "find" },
    { name: "b", label: "b", type: "number", value: "9", action: "union" },
  ],
  actions: [
    { id: "union", label: "Union a, b", primary: true },
    { id: "find", label: "Find a" },
    { id: "connected", label: "Connected a, b?" },
    { id: "chain", label: "Worst case: chain 0 to 9" },
  ],
  runLabel: "Reset",

  setup(params) {
    const s = fresh(params.mode !== "naive");
    for (const [a, b] of [[0, 1], [2, 3], [1, 3], [5, 6], [7, 8], [8, 9]]) quietUnion(s, a, b);
    const rec = new Recorder(() => draw(s, {}));
    rec.snap(
      "Four groups: {0, 1, 2, 3}, {4}, {5, 6} and {7, 8, 9}. Each element stores one number, its parent. Follow parents upward and you reach the root, which names the group. A root is its own parent.",
      { code: s.smart ? "union" : "unionn" },
    );
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    let mk = { nodes: {}, edges: {}, cells: {} };
    const rec = new Recorder(() => draw(s, mk));
    const fc = s.smart ? "findc" : "find";
    const uc = s.smart ? "union" : "unionn";
    const clear = () => (mk = { nodes: {}, edges: {}, cells: {} });
    const num = (name) => {
      const v = parseNumbers(params[name], { limit: 1 })[0];
      if (v == null || v < 0 || v >= N || !Number.isInteger(v)) throw inputError(`Pick ${name} between 0 and 9.`);
      return v;
    };

    // Walks up from x, recording each hop, then compresses if enabled.
    const find = (x, { detail = true, code = fc, line = null } = {}) => {
      const path = [x];
      mk.nodes[x] = "active";
      if (detail) rec.snap(`find(${x}): start at ${x} and follow parent pointers up.`, { code, line: line ?? 2 });
      let r = x;
      while (s.parent[r] !== r) {
        mk.edges[r] = "path";
        mk.cells[r] = "path";
        r = s.parent[r];
        path.push(r);
        mk.nodes[r] = "path";
        if (detail) rec.snap(`parent[${path[path.length - 2]}] = ${r}. ${s.parent[r] === r ? `${r} is its own parent, so it's the root.` : "Keep climbing."}`, { code, line: line ?? (s.smart ? 4 : 3) });
      }
      mk.nodes[r] = "done";
      if (!detail) rec.snap(`find(${x}) = ${r}${path.length > 1 ? `, after ${path.length - 1} hop${path.length > 2 ? "s" : ""}: ${path.join(" → ")}` : ""}.`, { code, line });
      if (s.smart && path.length > 2) {
        const moved = path.slice(0, -2);
        for (const v of moved) {
          s.parent[v] = r;
          mk.edges[v] = "new";
          mk.cells[v] = "new";
          mk.nodes[v] = "new";
        }
        rec.snap(
          `Path compression: point ${moved.join(" and ")} straight at the root ${r}. The next find from ${moved.length > 1 ? "any of them" : moved[0]} takes one hop.`,
          { code: detail ? fc : code, line: detail ? 6 : line },
        );
      } else if (detail) {
        rec.snap(`find(${x}) = ${r}. ${path.length - 1} hop${path.length === 2 ? "" : "s"}.${!s.smart && path.length > 2 ? " Without path compression the next find will walk the same path again." : ""}`, { code, line: s.smart ? 7 : 4 });
      }
      return r;
    };

    if (id === "find") {
      const a = num("a");
      find(a);
      return rec.frames;
    }

    if (id === "connected") {
      const a = num("a");
      const b = num("b");
      const ra = find(a, { detail: false, code: fc });
      clear();
      const rb = find(b, { detail: false, code: fc });
      mk.nodes[ra] = "done";
      mk.nodes[rb] = "done";
      rec.snap(ra === rb ? `Same root (${ra}), so ${a} and ${b} are connected.` : `Different roots (${ra} and ${rb}), so ${a} and ${b} are in different groups.`, { code: fc });
      return rec.frames;
    }

    const union = (a, b, detail) => {
      clear();
      let ra = find(a, { detail: false, code: uc, line: 2 });
      const keep = { ...mk.nodes };
      let rb = find(b, { detail: false, code: uc, line: 2 });
      Object.assign(mk.nodes, keep, { [ra]: "done", [rb]: "done" });
      if (ra === rb) {
        rec.snap(`${a} and ${b} already share the root ${ra}. Nothing to do.`, { code: uc, line: 3 });
        return false;
      }
      if (s.smart && s.size[ra] > s.size[rb]) {
        if (detail) rec.snap(`${ra}'s tree has ${s.size[ra]} elements and ${rb}'s has ${s.size[rb]}. Swap them so the smaller tree goes underneath.`, { code: uc, line: 4 });
        [ra, rb] = [rb, ra];
      }
      s.parent[ra] = rb;
      s.size[rb] += s.size[ra];
      clear();
      mk.edges[ra] = "new";
      mk.cells[ra] = "new";
      mk.nodes[ra] = "new";
      mk.nodes[rb] = "done";
      rec.snap(
        s.smart
          ? `Hang root ${ra} under root ${rb}: one write, parent[${ra}] = ${rb}. The combined group has ${s.size[rb]} elements. Only roots ever move, so trees stay shallow.`
          : `Hang root ${ra} under root ${rb}: parent[${ra}] = ${rb}. No size check, so a big tree may end up under a small one and grow taller.`,
        { code: uc, line: s.smart ? 5 : 4 },
      );
      return true;
    };

    if (id === "union") {
      union(num("a"), num("b"), true);
      return rec.frames;
    }

    if (id === "chain") {
      const smart = s.smart;
      Object.assign(s, fresh(smart));
      clear();
      rec.snap("Start over with ten singletons, then call union(0, 1), union(1, 2), ... union(8, 9). This order is the worst case for the naive version.", { code: uc });
      for (let i = 0; i < N - 1; i++) union(i, i + 1, false);
      clear();
      const { maxDepth } = layout(s);
      rec.snap(
        smart
          ? `All one group, and the tallest path is ${maxDepth} hop${maxDepth === 1 ? "" : "s"}. Union by size always put the single new element under the big tree's root. Try the naive version for comparison.`
          : `All one group, and the tree is a chain ${maxDepth} hops tall. find(0) now walks the whole thing, just like a linked list. Try Find a with a = 0.`,
        { code: uc },
      );
      return rec.frames;
    }
    return [];
  },
};
