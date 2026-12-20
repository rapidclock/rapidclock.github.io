// Breadth-first and depth-first search on small undirected graphs.
// BFS shows its queue; DFS shows its call stack. Tree edges (the edge used
// to discover each node) are highlighted so the search tree is visible.
import { Recorder, trimLine } from "./engine.js";

export const GRAPHS = {
  network: {
    label: "Small network",
    nodes: { A: [80, 180], B: [220, 80], C: [220, 280], D: [370, 50], E: [370, 180], F: [370, 310], G: [520, 110], H: [520, 260], I: [650, 180] },
    edges: ["AB", "AC", "BD", "BE", "CE", "CF", "DG", "EG", "EH", "FH", "GI", "HI"],
  },
  tree: {
    label: "Tree-shaped",
    nodes: { A: [360, 40], B: [200, 130], C: [520, 130], D: [110, 230], E: [270, 230], F: [450, 230], G: [600, 230], H: [70, 320], I: [160, 320], J: [640, 320] },
    edges: ["AB", "AC", "BD", "BE", "CF", "CG", "DH", "DI", "GJ"],
  },
  islands: {
    label: "Two separate islands",
    nodes: { A: [90, 120], B: [230, 60], C: [230, 200], D: [90, 280], E: [330, 290], F: [480, 90], G: [620, 90], H: [550, 230] },
    edges: ["AB", "AC", "BC", "CD", "CE", "FG", "FH", "GH"],
  },
};

export function adjacency(g) {
  const adj = Object.fromEntries(Object.keys(g.nodes).map((k) => [k, []]));
  for (const [a, b] of g.edges) {
    adj[a].push(b);
    adj[b].push(a);
  }
  for (const k of Object.keys(adj)) adj[k].sort();
  return adj;
}

const ek = (a, b) => (a < b ? `${a}${b}` : `${b}${a}`);

function draw(g, view) {
  const scene = [];
  for (const [a, b] of g.edges) {
    const [x1, y1] = g.nodes[a];
    const [x2, y2] = g.nodes[b];
    const key = ek(a, b);
    let state;
    if (view.edgeActive === key) state = "active";
    else if (view.treeEdges.has(key)) state = "path";
    else if (view.finished) state = "muted";
    scene.push({ k: "edge", id: key, ...trimLine(x1, y1, x2, y2, 22, 22), state });
  }
  for (const [id, [x, y]] of Object.entries(g.nodes)) {
    let state;
    if (view.current === id) state = "active";
    else if (view.checking === id) state = "compare";
    else if (view.done.has(id)) state = "done";
    else if (view.frontier.has(id)) state = "new";
    else if (view.finished) state = "muted";
    scene.push({ k: "node", id, x, y, r: 22, label: id, state, sub: view.subs[id] ?? "" });
  }
  return scene;
}

const CODE = {
  bfs: [
    "bfs(start):",
    "  queue = [start]; seen = {start}",
    "  while queue is not empty:",
    "    node = queue.pop_front()",
    "    visit(node)",
    "    for each neighbor of node:",
    "      if neighbor not in seen:",
    "        seen.add(neighbor)",
    "        queue.push_back(neighbor)",
  ],
  dfs: [
    "dfs(node):",
    "  seen.add(node)",
    "  visit(node)",
    "  for each neighbor of node:",
    "    if neighbor not in seen:",
    "      dfs(neighbor)",
    "  return  # backtrack",
  ],
};

export default {
  title: "Graph traversal",
  size: [720, 360],
  legend: [
    ["active", "visiting now"],
    ["compare", "checking neighbor"],
    ["new", "waiting in line"],
    ["done", "visited"],
    ["path", "edge that found it"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Algorithm",
      type: "select",
      value: "bfs",
      options: [
        { value: "bfs", label: "Breadth-first (queue)" },
        { value: "dfs", label: "Depth-first (recursion)" },
      ],
    },
    {
      name: "graph",
      label: "Graph",
      type: "select",
      value: "network",
      options: Object.entries(GRAPHS).map(([value, g]) => ({ value, label: g.label })),
    },
    { name: "start", label: "Start", type: "select", value: "A", options: "ABCDEFGHIJ".split("").map((c) => ({ value: c, label: c })) },
  ],
  runLabel: "Restart",

  setup(params) {
    const g = GRAPHS[params.graph] || GRAPHS.network;
    const start = g.nodes[params.start] ? params.start : "A";
    const adj = adjacency(g);
    const view = { current: null, checking: null, edgeActive: null, done: new Set(), frontier: new Set(), treeEdges: new Set(), subs: {}, finished: false };
    const rec = new Recorder(() => draw(g, view));
    const order = [];
    const orderPanel = () => ({ label: "Visit order", items: order.map((t) => ({ text: t, state: "done" })), empty: "none yet" });

    if (params.mode === "dfs") {
      const stack = [];
      const seen = new Set();
      const stackPanel = () => ({ label: "Call stack", items: stack.map((s, i) => ({ text: `dfs(${s})`, state: i === stack.length - 1 ? "active" : undefined })), empty: "empty" });
      const snap = (c, line) => rec.snap(c, { code: "dfs", line, panels: [stackPanel(), orderPanel()] });
      snap(`Depth-first search from ${start}. It follows one path as deep as it can, and only backs up when it hits a dead end.`, 1);
      const dfs = (u, depth) => {
        stack.push(u);
        seen.add(u);
        view.frontier.delete(u);
        view.current = u;
        order.push(u);
        view.subs[u] = `#${order.length}`;
        snap(`Enter <code>dfs(${u})</code>. Mark ${u} as seen and visit it. It is visit number ${order.length}.`, 3);
        for (const v of adj[u]) {
          view.checking = v;
          view.edgeActive = ek(u, v);
          if (seen.has(v)) {
            snap(`Neighbor ${v} is already seen. Skip it, or we would go around in circles.`, 5);
            continue;
          }
          snap(`Neighbor ${v} is new. Go deeper right away, before looking at ${u}'s other neighbors.`, 6);
          view.checking = null;
          view.edgeActive = null;
          view.treeEdges.add(ek(u, v));
          dfs(v, depth + 1);
          view.current = u;
          snap(`Back in <code>dfs(${u})</code>. Carry on with ${u}'s remaining neighbors.`, 4);
        }
        view.checking = null;
        view.edgeActive = null;
        view.done.add(u);
        stack.pop();
        snap(`${u} has no unseen neighbors left. Return, backing up to ${stack.length ? stack[stack.length - 1] : "the caller"}.`, 7);
      };
      dfs(start, 0);
      view.current = null;
      view.finished = true;
      const missed = Object.keys(g.nodes).filter((n) => !seen.has(n));
      snap(
        `Done. Order: ${order.join(", ")}. The blue edges form the DFS tree.${missed.length ? ` ${missed.join(", ")} ${missed.length > 1 ? "were" : "was"} never reached: no path leads there from ${start}.` : ""}`,
        null,
      );
      return { frames: rec.frames };
    }

    // BFS
    const queue = [start];
    const seen = new Set([start]);
    view.frontier.add(start);
    view.subs[start] = "d=0";
    const dist = { [start]: 0 };
    const queuePanel = () => ({ label: "Queue", items: queue.map((q, i) => ({ text: q, state: i === 0 ? "new" : undefined })), empty: "empty" });
    const snap = (c, line) => rec.snap(c, { code: "bfs", line, panels: [queuePanel(), orderPanel()] });
    snap(`Breadth-first search from ${start}. It explores in rings: everything 1 edge away, then everything 2 edges away, and so on. Start by putting ${start} in the queue.`, 2);
    while (queue.length) {
      const u = queue.shift();
      view.frontier.delete(u);
      view.current = u;
      order.push(u);
      snap(`Take ${u} from the front of the queue and visit it. It is ${dist[u]} edge${dist[u] === 1 ? "" : "s"} from ${start}.`, 5);
      for (const v of adj[u]) {
        view.checking = v;
        view.edgeActive = ek(u, v);
        if (seen.has(v)) {
          snap(`${v} has already been seen, so it is either visited or already waiting in the queue. Skip it.`, 7);
          continue;
        }
        seen.add(v);
        dist[v] = dist[u] + 1;
        view.subs[v] = `d=${dist[v]}`;
        queue.push(v);
        view.frontier.add(v);
        view.treeEdges.add(ek(u, v));
        snap(`${v} is new. Mark it seen now (not later) and add it to the back of the queue. It is ${dist[v]} edge${dist[v] === 1 ? "" : "s"} from ${start}.`, 9);
      }
      view.checking = null;
      view.edgeActive = null;
      view.done.add(u);
    }
    view.current = null;
    view.finished = true;
    const missed = Object.keys(g.nodes).filter((n) => !seen.has(n));
    snap(
      `Done. Order: ${order.join(", ")}. Each d value is the fewest edges from ${start}, and following the blue edges back gives that shortest route.${missed.length ? ` ${missed.join(", ")} ${missed.length > 1 ? "are" : "is"} unreachable from ${start}.` : ""}`,
      null,
    );
    return { frames: rec.frames };
  },
};
