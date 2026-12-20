// Topological sort of a small dependency graph (getting dressed), by Kahn's
// in-degree method or by depth-first search. A second graph has a cycle.
import { Recorder } from "./engine.js";

const NODES = {
  shorts: [90, 60],
  socks: [90, 170],
  shirt: [90, 270],
  pants: [270, 60],
  tie: [270, 300],
  shoes: [450, 150],
  belt: [450, 240],
  watch: [630, 60],
  jacket: [630, 290],
};
const EDGES = [
  ["shorts", "pants"],
  ["shorts", "shoes"],
  ["socks", "shoes"],
  ["pants", "shoes"],
  ["pants", "belt"],
  ["shirt", "belt"],
  ["shirt", "tie"],
  ["tie", "jacket"],
  ["belt", "jacket"],
];
const GRAPHS = {
  dressing: { label: "Getting dressed", edges: EDGES },
  cycle: { label: "With a cycle", edges: [...EDGES, ["jacket", "shirt"]] },
};

function rectEdge(a, b) {
  // Shorten a line between two 72x34 boxes so it starts and ends at their borders.
  const [x1, y1] = NODES[a];
  const [x2, y2] = NODES[b];
  const dx = x2 - x1;
  const dy = y2 - y1;
  const clip = (sx, sy) => {
    const tx = sx ? 38 / Math.abs(sx) : Infinity;
    const ty = sy ? 19 / Math.abs(sy) : Infinity;
    return Math.min(tx, ty);
  };
  const t = clip(dx, dy);
  return { x1: x1 + dx * t, y1: y1 + dy * t, x2: x2 - dx * t, y2: y2 - dy * t };
}

function draw(g, v) {
  const scene = [];
  for (const [a, b] of g.edges) {
    const key = `${a}>${b}`;
    const back = a === "jacket" && b === "shirt";
    scene.push({ k: "edge", id: key, ...rectEdge(a, b), arrow: true, bend: back ? -72 : 0, state: v.edges[key] ?? (back ? "warn" : undefined) });
  }
  for (const [id, [x, y]] of Object.entries(NODES)) {
    scene.push({ k: "node", id, shape: "rect", x, y, w: 72, h: 34, label: id, state: v.nodes[id], sub: v.subs[id] ?? "" });
  }
  return scene;
}

const CODE = {
  kahn: [
    "topo_sort_kahn(graph):",
    "  indeg = number of edges into each node",
    "  queue = nodes with indeg 0",
    "  while queue:",
    "    u = queue.pop_front(); order.append(u)",
    "    for v in graph[u]:",
    "      indeg[v] -= 1",
    "      if indeg[v] == 0: queue.push(v)",
    "  if len(order) < n: there is a cycle",
  ],
  dfs: [
    "topo_sort_dfs(graph):",
    "  for each unvisited node u: visit(u)",
    "  return reversed(finished)",
    "visit(u):",
    "  state[u] = in progress",
    "  for v in graph[u]:",
    "    if state[v] is in progress: cycle!",
    "    if v is unvisited: visit(v)",
    "  state[u] = done; finished.append(u)",
  ],
};

export default {
  title: "Topological sort",
  size: [720, 372],
  legend: [
    ["active", "current"],
    ["new", "ready (nothing left before it)"],
    ["path", "in progress"],
    ["done", "placed in the order"],
    ["warn", "stuck in a cycle"],
  ],
  code: CODE,
  fields: [
    {
      name: "method",
      label: "Method",
      type: "select",
      value: "kahn",
      options: [
        { value: "kahn", label: "Kahn's algorithm (count incoming edges)" },
        { value: "dfs", label: "Depth-first search (finish times)" },
      ],
    },
    { name: "graph", label: "Graph", type: "select", value: "dressing", options: Object.entries(GRAPHS).map(([value, g]) => ({ value, label: g.label })) },
  ],
  runLabel: "Restart",

  setup(params) {
    const g = GRAPHS[params.graph] || GRAPHS.dressing;
    const names = Object.keys(NODES);
    const adj = Object.fromEntries(names.map((n) => [n, []]));
    for (const [a, b] of g.edges) adj[a].push(b);
    const v = { nodes: {}, edges: {}, subs: {} };
    const rec = new Recorder(() => draw(g, v));
    const order = [];
    const orderPanel = (label = "Order") => ({ label, items: order.map((t) => ({ text: t, state: "done" })), empty: "none yet" });

    if (params.method === "dfs") {
      const state = {};
      const finished = [];
      const stack = [];
      let cycle = null;
      const panels = () => [
        { label: "Call stack", items: stack.map((s, i) => ({ text: s, state: i === stack.length - 1 ? "active" : "path" })), empty: "empty" },
        { label: "Finished (reverse it)", items: finished.map((t) => ({ text: t, state: "done" })), empty: "none yet" },
      ];
      const snap = (c, line) => rec.snap(c, { code: "dfs", line, panels: panels() });
      snap("An arrow means \"must come before\". Depth-first search follows arrows as far as they go. A node can only be finished once everything after it is finished, so the finishing order, reversed, is a valid order.", 1);
      const visit = (u) => {
        state[u] = "progress";
        stack.push(u);
        v.nodes[u] = "active";
        for (const s of stack.slice(0, -1)) v.nodes[s] = "path";
        snap(`Start ${u}. It's now in progress.`, 5);
        for (const w of adj[u]) {
          if (cycle) return;
          const key = `${u}>${w}`;
          v.edges[key] = "active";
          if (state[w] === "progress") {
            cycle = stack.slice(stack.indexOf(w));
            for (const c of cycle) v.nodes[c] = "warn";
            v.edges[key] = "warn";
            snap(`${u} → ${w}, but ${w} is still in progress: we're inside its own call. That's a cycle (${[...cycle, w].join(" → ")}). No valid order exists.`, 7);
            return;
          }
          if (state[w] === "done") {
            v.edges[key] = "done";
            snap(`${u} → ${w}: ${w} is already finished. Nothing to do.`, 8);
            continue;
          }
          snap(`${u} → ${w}: ${w} hasn't been visited. Go there first.`, 8);
          v.edges[key] = "path";
          visit(w);
          if (cycle) return;
          v.nodes[u] = "active";
          v.edges[key] = "done";
        }
        state[u] = "done";
        stack.pop();
        finished.push(u);
        v.nodes[u] = "done";
        v.subs[u] = `#${finished.length}`;
        snap(`Everything ${u} leads to is finished, so finish ${u} (number ${finished.length}).`, 9);
      };
      for (const u of names) {
        if (state[u] || cycle) continue;
        visit(u);
      }
      if (cycle) return { frames: rec.frames };
      order.push(...[...finished].reverse());
      for (const [i, n] of order.entries()) v.subs[n] = String(i + 1);
      v.edges = {};
      rec.snap(`Reverse the finishing order: ${order.join(", ")}. Every arrow now points forward in the list.`, { code: "dfs", line: 3, panels: [orderPanel()] });
      return { frames: rec.frames };
    }

    // Kahn
    const indeg = Object.fromEntries(names.map((n) => [n, 0]));
    for (const [, b] of g.edges) indeg[b]++;
    for (const n of names) v.subs[n] = `in ${indeg[n]}`;
    const queue = names.filter((n) => indeg[n] === 0);
    for (const n of queue) v.nodes[n] = "new";
    const panels = () => [{ label: "Ready queue", items: queue.map((q) => ({ text: q, state: "new" })), empty: "empty" }, orderPanel()];
    const snap = (c, line) => rec.snap(c, { code: "kahn", line, panels: panels() });
    snap("An arrow means \"must come before\". Under each item is how many things must happen before it (its in-degree).", 2);
    snap(`${queue.join(", ")} ${queue.length === 1 ? "has" : "have"} nothing before ${queue.length === 1 ? "it" : "them"}, so ${queue.length === 1 ? "it's" : "they're"} ready right away.`, 3);
    while (queue.length) {
      const u = queue.shift();
      order.push(u);
      v.nodes[u] = "active";
      snap(`Take ${u} and put it next in the order.`, 5);
      for (const w of adj[u]) {
        const key = `${u}>${w}`;
        indeg[w]--;
        v.subs[w] = `in ${indeg[w]}`;
        v.edges[key] = "done";
        if (indeg[w] === 0) {
          queue.push(w);
          v.nodes[w] = "new";
          snap(`${u} is done, so ${w} waits on one fewer thing: 0 left. ${w} is ready.`, 8);
        } else {
          snap(`${u} is done, so ${w} waits on one fewer thing: ${indeg[w]} left.`, 7);
        }
      }
      v.nodes[u] = "done";
      v.subs[u] = `#${order.length}`;
    }
    if (order.length < names.length) {
      const stuck = names.filter((n) => indeg[n] > 0);
      for (const n of stuck) v.nodes[n] = "warn";
      snap(`The queue is empty but ${stuck.join(", ")} never became ready: each waits on another one in the group. That's a cycle, so no order exists. Kahn's algorithm detects it for free: the output is short.`, 9);
    } else {
      snap(`All ${names.length} placed: ${order.join(", ")}. Every arrow points forward in this list. Items that were in the queue together (like ${order[0]} and ${order[1]}) could be done in either order, or at the same time.`, 9);
    }
    return { frames: rec.frames };
  },
};
