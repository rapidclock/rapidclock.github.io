// One small graph stored two ways at once: an adjacency list and an
// adjacency matrix. Every operation runs on both so the reader can count how
// many cells each representation has to read.
import { Recorder, trimLine, inputError } from "./engine.js";

const NAMES = ["A", "B", "C", "D", "E", "F"];
const POS = { A: [50, 92], B: [175, 62], C: [100, 200], D: [228, 178], E: [52, 312], F: [200, 302] };
const START = ["AB", "AC", "BD", "CD", "CE", "DF", "EF"];

const LIST_X = 292;
const LIST_Y = (i) => 70 + i * 48;
const CELL = 28;
const LIST_CELL_X = (j) => LIST_X + 40 + j * (CELL + 4);
const MAT_X = (j) => 532 + j * 32;
const MAT_Y = (i) => 70 + i * 32;
const idx = (n) => NAMES.indexOf(n);

function makeState(directed) {
  const adj = Object.fromEntries(NAMES.map((n) => [n, []]));
  const m = NAMES.map(() => NAMES.map(() => 0));
  const s = { directed, adj, m };
  for (const [u, v] of START) link(s, u, v);
  return s;
}

function link(s, u, v) {
  s.adj[u].push(v);
  s.m[idx(u)][idx(v)] = 1;
  if (!s.directed) {
    s.adj[v].push(u);
    s.m[idx(v)][idx(u)] = 1;
  }
}

function unlink(s, u, v) {
  s.adj[u] = s.adj[u].filter((x) => x !== v);
  s.m[idx(u)][idx(v)] = 0;
  if (!s.directed) {
    s.adj[v] = s.adj[v].filter((x) => x !== u);
    s.m[idx(v)][idx(u)] = 0;
  }
}

function entries(s) {
  return NAMES.reduce((n, u) => n + s.adj[u].length, 0);
}

function edgeKey(s, u, v) {
  return s.directed ? `e${u}${v}` : `e${[u, v].sort().join("")}`;
}

// marks: { nodes: {A: state}, edges: {key: state}, list: {"AB": state},
//          heads: {A: state}, mat: {"AB": state}, rows: {A: state}, cols: {A: state} }
function draw(s, mk) {
  const scene = [];
  scene.push({ k: "text", id: "t-graph", x: 140, y: 24, text: "Graph", variant: "title" });
  scene.push({ k: "text", id: "t-list", x: LIST_X + 70, y: 24, text: "Adjacency list", variant: "title" });
  scene.push({ k: "text", id: "t-mat", x: MAT_X(2.5), y: 24, text: "Adjacency matrix", variant: "title" });

  // Graph
  const drawn = new Set();
  for (const u of NAMES) {
    for (const v of s.adj[u]) {
      const key = edgeKey(s, u, v);
      if (drawn.has(key)) continue;
      drawn.add(key);
      const [x1, y1] = POS[u];
      const [x2, y2] = POS[v];
      const both = s.directed && s.adj[v].includes(u);
      scene.push({ k: "edge", id: key, ...trimLine(x1, y1, x2, y2, 21, 23), arrow: s.directed, bend: both ? 12 : 0, state: mk.edges?.[key] });
    }
  }
  for (const n of NAMES) {
    scene.push({ k: "node", id: `g${n}`, x: POS[n][0], y: POS[n][1], r: 20, label: n, state: mk.nodes?.[n] });
  }

  // Adjacency list
  NAMES.forEach((u, i) => {
    scene.push({ k: "node", id: `h${u}`, shape: "rect", x: LIST_X, y: LIST_Y(i), w: 30, h: 30, label: u, state: mk.heads?.[u] });
    s.adj[u].forEach((v, j) => {
      scene.push({ k: "node", id: `l${u}${v}`, shape: "rect", x: LIST_CELL_X(j), y: LIST_Y(i), w: CELL, h: CELL, label: v, state: mk.list?.[u + v] });
    });
    if (!s.adj[u].length) scene.push({ k: "text", id: `le${u}`, x: LIST_CELL_X(0) - 10, y: LIST_Y(i) + 4, text: "empty", anchor: "start", variant: "muted", size: 11 });
  });

  // Adjacency matrix
  NAMES.forEach((n, j) => {
    scene.push({ k: "text", id: `mc${n}`, x: MAT_X(j), y: MAT_Y(0) - 24, text: n, variant: mk.cols?.[n] ? "pointer" : "muted" });
    scene.push({ k: "text", id: `mr${n}`, x: MAT_X(0) - 26, y: MAT_Y(j) + 4, text: n, variant: mk.rows?.[n] ? "pointer" : "muted" });
  });
  NAMES.forEach((u, i) => {
    NAMES.forEach((v, j) => {
      const on = s.m[i][j] === 1;
      scene.push({ k: "node", id: `m${u}${v}`, shape: "rect", x: MAT_X(j), y: MAT_Y(i), w: 29, h: 29, label: on ? "1" : "0", state: mk.mat?.[u + v] ?? (on ? undefined : "muted") });
    });
  });
  scene.push({ k: "text", id: "mrow", x: MAT_X(2.5), y: MAT_Y(6) + 6, text: "row = from, column = to", variant: "muted", size: 11 });

  return scene;
}

const CODE = {
  neighbors: ["neighbors(u):", "  list:   return adj[u]          # deg(u) entries", "  matrix: for v in all nodes:     # always V cells", "            if m[u][v] == 1: yield v"],
  has: ["has_edge(u, v):", "  list:   return v in adj[u]     # scans up to deg(u)", "  matrix: return m[u][v] == 1    # one cell"],
  add: ["add_edge(u, v):", "  list:   adj[u].append(v)", "  matrix: m[u][v] = 1", "  if undirected: do the same for v -> u"],
  remove: ["remove_edge(u, v):", "  list:   find v in adj[u], delete it", "  matrix: m[u][v] = 0", "  if undirected: do the same for v -> u"],
  incoming: ["incoming(v):  # who has an edge to v?", "  list:   for u in all nodes:     # every entry", "            if v in adj[u]: yield u", "  matrix: for u in all nodes:     # one column", "            if m[u][v] == 1: yield u"],
};

const nodeOptions = NAMES.map((n) => ({ value: n, label: n }));

export default {
  title: "Adjacency list and matrix",
  size: [720, 345],
  legend: [
    ["active", "reading now"],
    ["done", "found"],
    ["compare", "read, no match"],
    ["new", "changed"],
  ],
  code: CODE,
  fields: [
    {
      name: "kind",
      label: "Edges",
      type: "select",
      value: "undirected",
      options: [
        { value: "undirected", label: "Undirected" },
        { value: "directed", label: "Directed" },
      ],
    },
    { name: "u", label: "From", type: "select", value: "C", options: nodeOptions, keep: true },
    { name: "v", label: "To", type: "select", value: "F", options: nodeOptions, keep: true },
  ],
  actions: [
    { id: "neighbors", label: "Neighbors of From", primary: true },
    { id: "has", label: "Edge From to To?" },
    { id: "add", label: "Add edge" },
    { id: "remove", label: "Remove edge" },
    { id: "incoming", label: "Who links to To?" },
  ],
  runLabel: "Reset",

  setup(params) {
    const s = makeState(params.kind === "directed");
    const rec = new Recorder(() => draw(s, {}));
    rec.snap(
      `The same ${s.directed ? "directed" : "undirected"} graph, stored twice. The list keeps only the edges that exist: ${entries(s)} entries. The matrix keeps a cell for every possible pair: 36 cells, mostly 0.${s.directed ? "" : " Each undirected edge appears twice in both, once from each end."}`,
      { code: "neighbors", panels: memoryPanels(s) },
    );
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const u = params.u;
    const v = params.v;
    let mk = {};
    const rec = new Recorder(() => draw(s, mk));
    let listReads = 0;
    let matReads = 0;
    const panels = () => [
      { label: "List cells read", value: listReads },
      { label: "Matrix cells read", value: matReads },
    ];
    const snap = (caption, code, line) => rec.snap(caption, { code, line, panels: panels() });

    if (id === "neighbors") {
      mk = { nodes: { [u]: "active" }, heads: { [u]: "active" }, list: {}, mat: {}, rows: { [u]: true }, edges: {} };
      snap(`Neighbors of ${u}. Start with the list: jump straight to ${u}'s row.`, "neighbors", 2);
      for (const w of s.adj[u]) {
        listReads++;
        mk.list[u + w] = "done";
        mk.nodes[w] = "done";
        mk.edges[edgeKey(s, u, w)] = "path";
        snap(`List: read ${w}. Every entry in this row is a real neighbor, so nothing is wasted.`, "neighbors", 2);
      }
      snap(`The list needed ${listReads} read${listReads === 1 ? "" : "s"}, exactly ${u}'s degree. Now the matrix: it has to read the whole row.`, "neighbors", 3);
      for (const w of NAMES) {
        matReads++;
        const on = s.m[idx(u)][idx(w)] === 1;
        mk.mat[u + w] = on ? "done" : "compare";
        snap(on ? `Matrix: m[${u}][${w}] = 1, so ${w} is a neighbor.` : `Matrix: m[${u}][${w}] = 0. A read spent on an edge that doesn't exist.`, "neighbors", on ? 4 : 3);
      }
      snap(`Same answer, ${listReads} reads against ${matReads}. With a million nodes and a handful of friends each, that row would be a million cells long.`, "neighbors", null);
      return rec.frames;
    }

    if (u === v) throw inputError("Pick two different nodes for From and To.");

    if (id === "has") {
      mk = { nodes: { [u]: "active", [v]: "compare" }, heads: { [u]: "active" }, list: {}, mat: {}, rows: { [u]: true }, cols: { [v]: true }, edges: {} };
      snap(`Is there an edge from ${u} to ${v}? The list has to search ${u}'s row.`, "has", 2);
      let found = false;
      for (const w of s.adj[u]) {
        listReads++;
        if (w === v) {
          mk.list[u + w] = "done";
          found = true;
          snap(`List: found ${v} after ${listReads} read${listReads === 1 ? "" : "s"}.`, "has", 2);
          break;
        }
        mk.list[u + w] = "compare";
        snap(`List: ${w} is not ${v}, keep going.`, "has", 2);
      }
      if (!found) snap(`List: reached the end of ${u}'s row after ${listReads} read${listReads === 1 ? "" : "s"}. No edge.`, "has", 2);
      matReads = 1;
      mk.mat[u + v] = found ? "done" : "compare";
      if (found) {
        mk.edges[edgeKey(s, u, v)] = "path";
        mk.nodes[v] = "done";
      }
      snap(`Matrix: read the single cell m[${u}][${v}] = ${found ? 1 : 0}. One read, however many edges ${u} has. This is the matrix's one big win.`, "has", 3);
      return rec.frames;
    }

    if (id === "add") {
      if (s.m[idx(u)][idx(v)]) throw inputError(`${u} already has an edge to ${v}.`);
      if (!s.directed && s.adj[u].length >= 5) throw inputError(`${u} is already linked to everything.`);
      link(s, u, v);
      const key = edgeKey(s, u, v);
      mk = { nodes: { [u]: "active", [v]: "active" }, edges: { [key]: "new" }, list: { [u + v]: "new" }, heads: { [u]: "active" }, mat: { [u + v]: "new" }, rows: { [u]: true }, cols: { [v]: true } };
      if (!s.directed) {
        mk.list[v + u] = "new";
        mk.heads[v] = "active";
        mk.mat[v + u] = "new";
      }
      snap(
        `Add ${u}${s.directed ? " → " : " – "}${v}. The list appends ${v} to ${u}'s row${s.directed ? "" : ` and ${u} to ${v}'s row`}. The matrix flips ${s.directed ? "one cell" : "two cells"} from 0 to 1. Both are O(1). The list grew by ${s.directed ? "one entry" : "two entries"}; the matrix stays at 36 cells no matter what.`,
        "add",
        s.directed ? 2 : 4,
      );
      rec.frames[rec.frames.length - 1].panels = memoryPanels(s);
      return rec.frames;
    }

    if (id === "remove") {
      if (!s.m[idx(u)][idx(v)]) throw inputError(`There is no edge from ${u} to ${v} to remove.`);
      mk = { nodes: { [u]: "active", [v]: "compare" }, heads: { [u]: "active" }, list: {}, mat: {}, rows: { [u]: true }, cols: { [v]: true }, edges: {} };
      snap(`Remove ${u}${s.directed ? " → " : " – "}${v}. The list first has to find ${v} in ${u}'s row.`, "remove", 2);
      for (const w of s.adj[u]) {
        listReads++;
        mk.list[u + w] = w === v ? "active" : "compare";
        snap(w === v ? `List: found ${v}. Delete it.` : `List: ${w} is not ${v}.`, "remove", 2);
        if (w === v) break;
      }
      matReads = 1;
      mk.mat[u + v] = "active";
      snap(`Matrix: go straight to m[${u}][${v}] and set it to 0.`, "remove", 3);
      unlink(s, u, v);
      mk.list = {};
      mk.mat = { [u + v]: "new" };
      if (!s.directed) mk.mat[v + u] = "new";
      snap(`Removed${s.directed ? "" : ", from both ends"}. The list needed a search (up to deg(${u})); the matrix needed one cell.`, "remove", s.directed ? 3 : 4);
      rec.frames[rec.frames.length - 1].panels = [...panels(), ...memoryPanels(s)];
      return rec.frames;
    }

    if (id === "incoming") {
      mk = { nodes: { [v]: "active" }, heads: {}, list: {}, mat: {}, cols: { [v]: true }, edges: {} };
      const found = [];
      snap(
        s.directed
          ? `Who has an edge to ${v}? The list stores edges by where they start, so it has to look through every row.`
          : `Who has an edge to ${v}? In an undirected graph that's just ${v}'s neighbors, but let's ask it the hard way to see what a directed graph would cost.`,
        "incoming",
        2,
      );
      for (const w of NAMES) {
        mk.heads[w] = "active";
        for (const x of s.adj[w]) {
          listReads++;
          mk.list[w + x] = x === v ? "done" : "compare";
        }
        if (s.adj[w].includes(v)) {
          found.push(w);
          mk.nodes[w] = "done";
          mk.edges[edgeKey(s, w, v)] = "path";
        }
        snap(`List: scan ${w}'s row${s.adj[w].includes(v) ? `: ${v} is there, so ${w} links to ${v}` : `: no ${v}`}.`, "incoming", 3);
        mk.heads[w] = undefined;
      }
      snap(`The list read all ${listReads} entries. Now the matrix: read down column ${v}.`, "incoming", 4);
      for (const w of NAMES) {
        matReads++;
        const on = s.m[idx(w)][idx(v)] === 1;
        mk.mat[w + v] = on ? "done" : "compare";
        snap(`Matrix: m[${w}][${v}] = ${on ? 1 : 0}.`, "incoming", on ? 5 : 4);
      }
      snap(
        `${found.length ? found.join(", ") : "Nobody"} ${found.length === 1 ? "links" : "link"} to ${v}. The matrix read one column (${matReads} cells); the list read everything (${listReads}). If you ask this often on a directed graph, keep a second list of incoming edges.`,
        "incoming",
        null,
      );
      return rec.frames;
    }
    return [];
  },
};

function memoryPanels(s) {
  return [
    { label: "List entries", value: entries(s) },
    { label: "Matrix cells", value: 36 },
  ];
}
