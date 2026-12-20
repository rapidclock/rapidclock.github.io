// Dijkstra's shortest paths with a binary-heap priority queue (lazy
// deletion: outdated heap entries are skipped when popped). A second graph
// shows how a negative edge breaks it.
import { Recorder, trimLine } from "./engine.js";

const GRAPHS = {
  roads: {
    label: "Road network",
    directed: false,
    nodes: { A: [70, 180], B: [200, 70], C: [200, 290], D: [360, 70], E: [360, 290], F: [500, 180], G: [640, 70], H: [640, 290] },
    edges: [["A", "B", 4], ["A", "C", 2], ["B", "C", 1], ["B", "D", 5], ["C", "D", 8], ["C", "E", 10], ["D", "E", 2], ["D", "F", 6], ["E", "F", 3], ["D", "G", 7], ["F", "G", 1], ["F", "H", 5], ["E", "H", 9], ["G", "H", 2]],
  },
  negative: {
    label: "With a negative edge",
    directed: true,
    nodes: { A: [110, 180], B: [360, 70], C: [360, 290], D: [610, 180] },
    edges: [["A", "B", 2], ["A", "C", 5], ["C", "B", -4], ["B", "D", 3]],
  },
};

const ek = (g, a, b) => (g.directed || a < b ? `${a}${b}` : `${b}${a}`);

function adjacency(g) {
  const adj = Object.fromEntries(Object.keys(g.nodes).map((k) => [k, []]));
  for (const [a, b, w] of g.edges) {
    adj[a].push([b, w]);
    if (!g.directed) adj[b].push([a, w]);
  }
  for (const k of Object.keys(adj)) adj[k].sort((x, y) => (x[0] < y[0] ? -1 : 1));
  return adj;
}

function draw(g, v) {
  const scene = [];
  for (const [a, b, w] of g.edges) {
    const [x1, y1] = g.nodes[a];
    const [x2, y2] = g.nodes[b];
    const key = ek(g, a, b);
    let state = v.edges[key];
    if (!state && v.tree.has(key)) state = "path";
    scene.push({ k: "edge", id: key, ...trimLine(x1, y1, x2, y2, 23, 25), arrow: g.directed, label: String(w), state: state ?? (w < 0 ? "warn" : undefined) });
  }
  for (const [id, [x, y]] of Object.entries(g.nodes)) {
    const d = v.dist[id];
    scene.push({ k: "node", id, x, y, r: 22, label: id, state: v.nodes[id] ?? (v.done.has(id) ? "done" : d != null ? "new" : undefined), sub: d == null ? "∞" : String(d), subPos: "right" });
  }
  return scene;
}

const CODE = [
  "dijkstra(graph, source):",
  "  dist = {source: 0}; done = {}",
  "  heap = [(0, source)]",
  "  while heap:",
  "    d, u = heap.pop_min()",
  "    if u in done: continue  # outdated",
  "    done.add(u)  # d is final",
  "    for v, w in graph[u]:",
  "      if v not in done and d + w < dist[v]:",
  "        dist[v] = d + w; prev[v] = u",
  "        heap.push((d + w, v))",
];

export default {
  title: "Dijkstra's shortest paths",
  size: [720, 360],
  legend: [
    ["active", "taken from the heap"],
    ["compare", "neighbor being checked"],
    ["new", "has a tentative distance"],
    ["done", "distance is final"],
    ["path", "best route so far"],
  ],
  code: CODE,
  fields: [
    { name: "graph", label: "Graph", type: "select", value: "roads", options: Object.entries(GRAPHS).map(([value, g]) => ({ value, label: g.label })) },
    { name: "start", label: "Start", type: "select", value: "A", options: "ABCDEFGH".split("").map((c) => ({ value: c, label: c })) },
  ],
  runLabel: "Restart",

  setup(params) {
    const g = GRAPHS[params.graph] || GRAPHS.roads;
    const start = g.nodes[params.start] ? params.start : "A";
    const adj = adjacency(g);
    const v = { dist: { [start]: 0 }, done: new Set(), nodes: {}, edges: {}, tree: new Set() };
    const prev = {};
    let heap = [[0, start]];
    const rec = new Recorder(() => draw(g, v));
    const sortHeap = () => heap.sort((a, b) => a[0] - b[0] || (a[1] < b[1] ? -1 : 1));
    const heapPanel = () => ({
      label: "Heap (smallest first)",
      items: heap.map(([d, n]) => ({ text: `${n}:${d}`, state: v.done.has(n) || d > v.dist[n] ? "muted" : undefined })),
      empty: "empty",
    });
    const snap = (c, line) => rec.snap(c, { code: null, line, panels: [heapPanel()] });

    snap(
      g.directed
        ? `Shortest distances from ${start}. Edges are one-way here, and C → B costs −4. Dijkstra assumes no edge is negative; watch what that assumption costs.`
        : `Shortest distances from ${start}. Every node starts at ∞ except ${start}, which is 0. The heap always hands back the closest node not yet finished.`,
      2,
    );
    while (heap.length) {
      sortHeap();
      const [d, u] = heap.shift();
      v.nodes = { [u]: "active" };
      v.edges = {};
      if (v.done.has(u)) {
        snap(`Pop ${u}:${d}. ${u} is already final (at ${v.dist[u]}), so this is an outdated entry left behind when a shorter route was found. Skip it.`, 6);
        continue;
      }
      v.done.add(u);
      snap(`Pop ${u} at distance ${d}. Nothing left in the heap is closer, and edges can't be negative, so no later route can beat ${d}. ${u} is final.`, 7);
      for (const [nb, w] of adj[u]) {
        const key = ek(g, u, nb);
        v.nodes[nb] = "compare";
        v.edges[key] = "active";
        if (v.done.has(nb)) {
          snap(
            w < 0
              ? `Edge ${u} → ${nb} costs ${w}, so ${d} + (${w}) = ${d + w} would beat ${nb}'s ${v.dist[nb]}. But ${nb} is already final, and Dijkstra never reopens a final node. The shorter route is ignored.`
              : `${nb} is already final. Skip.`,
            9,
          );
        } else {
          const cand = d + w;
          const old = v.dist[nb];
          if (old == null || cand < old) {
            if (prev[nb]) v.tree.delete(ek(g, prev[nb], nb));
            v.dist[nb] = cand;
            prev[nb] = u;
            v.tree.add(key);
            heap.push([cand, nb]);
            sortHeap();
            snap(
              old == null
                ? `${u} → ${nb}: ${d} + ${w} = ${cand}. First route found to ${nb}. Record it and push ${nb}:${cand}.`
                : `${u} → ${nb}: ${d} + ${w} = ${cand}, better than ${old}. Update ${nb} and push ${nb}:${cand}. The old entry stays in the heap but is now outdated.`,
              11,
            );
          } else {
            snap(`${u} → ${nb}: ${d} + ${w} = ${cand}, no better than ${old}. Keep ${old}.`, 9);
          }
        }
        delete v.nodes[nb];
        delete v.edges[key];
        v.nodes[u] = "active";
      }
    }
    v.nodes = {};
    v.edges = {};
    const names = Object.keys(g.nodes);
    const summary = names.map((n) => `${n} ${v.dist[n] ?? "∞"}`).join(", ");
    if (g.directed) {
      snap(`Dijkstra reports ${summary}. But A → C → B costs 5 − 4 = 1, so B should be 1 and D should be 4. With negative edges, "closest unfinished node is final" is no longer true. Use Bellman-Ford instead.`, null);
    } else {
      const far = names.filter((n) => n !== start).sort((a, b) => (v.dist[b] ?? -1) - (v.dist[a] ?? -1))[0];
      const route = [far];
      while (prev[route[0]]) route.unshift(prev[route[0]]);
      for (let i = 0; i + 1 < route.length; i++) v.edges[ek(g, route[i], route[i + 1])] = "active";
      v.nodes = Object.fromEntries(route.map((n) => [n, "active"]));
      snap(`Done: ${summary}. The blue edges form the shortest-path tree. The farthest node, ${far}, is reached by ${route.join(" → ")} for ${v.dist[far]}, a route with more stops than the direct-looking ones, but cheaper.`, null);
    }
    return { frames: rec.frames };
  },
};
