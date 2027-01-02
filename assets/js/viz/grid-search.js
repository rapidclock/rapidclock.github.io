// Path finding on a grid: breadth-first search, Dijkstra, greedy best-first
// and A* (with a weight on the heuristic), one expansion per frame. Click a
// cell to add or remove a wall; "Move start" and "Move goal" make the next
// click move them instead.
import { Recorder } from "./engine.js";
import { num } from "./ml-common.js";

const W = 20;
const H = 12;
const C = 29;
const X0 = 10;
const Y0 = 8;

const MAPS = {
  open: { name: "Open field", rows: [], s: [2, 6], g: [17, 4] },
  wall: {
    name: "Wall with a gap",
    rows: Array.from({ length: H }, (_, y) => (y === 1 ? "" : "..........#")),
    s: [3, 8],
    g: [16, 8],
  },
  culdesac: {
    name: "Cul-de-sac",
    rows: ["", "", "", "........######", ".............#", ".............#", ".............#", ".............#", "........######"],
    s: [2, 6],
    g: [17, 4],
  },
  maze: {
    name: "Maze",
    rows: [
      "....#.......#.......",
      ".##.#.#####.#.#####.",
      ".#..#.#...#.#.#.....",
      ".#.##.#.#.#.#.#.###.",
      ".#....#.#.#...#.#...",
      ".######.#.#####.#.##",
      "........#.......#...",
      ".######.#######.###.",
      ".#....#.......#.....",
      ".#.##.#######.#####.",
      ".#..#.........#.....",
      ".##.########.##.###.",
    ],
    s: [0, 11],
    g: [19, 0],
  },
};

// Edits survive a change of algorithm; they are cleared when the map changes.
let custom = null;

function fromPreset(key) {
  const m = MAPS[key] || MAPS.open;
  const walls = new Set();
  m.rows.forEach((row, y) => [...row].forEach((ch, x) => ch === "#" && walls.add(`${x},${y}`)));
  return { preset: key, walls, start: m.s.slice(), goal: m.g.slice(), moving: null };
}

function search(world, algo, weight) {
  const { walls, start, goal } = world;
  const key = (x, y) => `${x},${y}`;
  const h = (x, y) => Math.abs(x - goal[0]) + Math.abs(y - goal[1]);
  const g = new Map([[key(...start), 0]]);
  const prev = new Map();
  const f = new Map();
  const prio = (x, y, gv) => (algo === "bfs" || algo === "dijkstra" ? gv : algo === "greedy" ? h(x, y) : gv + weight * h(x, y));
  let order = 0;
  const frontier = [{ x: start[0], y: start[1], p: prio(...start, 0), h: h(...start), n: order++ }];
  f.set(key(...start), frontier[0].p);
  const closed = new Set();
  const steps = [];
  while (frontier.length) {
    // BFS takes the oldest entry; the others take the lowest priority, then
    // the entry nearer the goal, then the oldest.
    let bi = 0;
    if (algo !== "bfs") {
      for (let i = 1; i < frontier.length; i++) {
        const a = frontier[i];
        const b = frontier[bi];
        if (a.p < b.p || (a.p === b.p && (a.h < b.h || (a.h === b.h && a.n < b.n)))) bi = i;
      }
    }
    const cur = frontier.splice(bi, 1)[0];
    const ck = key(cur.x, cur.y);
    if (closed.has(ck)) continue;
    closed.add(ck);
    const found = cur.x === goal[0] && cur.y === goal[1];
    steps.push({ cur: [cur.x, cur.y], closed: new Set(closed), frontier: new Map(frontier.map((e) => [key(e.x, e.y), e.p])), found });
    if (found) break;
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const nx = cur.x + dx;
      const ny = cur.y + dy;
      const nk = key(nx, ny);
      if (nx < 0 || ny < 0 || nx >= W || ny >= H || walls.has(nk) || closed.has(nk)) continue;
      const ng = g.get(ck) + 1;
      if (g.has(nk) && g.get(nk) <= ng) continue;
      g.set(nk, ng);
      prev.set(nk, ck);
      const p = prio(nx, ny, ng);
      f.set(nk, p);
      frontier.push({ x: nx, y: ny, p, h: h(nx, ny), n: order++ });
    }
    steps[steps.length - 1].after = new Map(frontier.map((e) => [key(e.x, e.y), e.p]));
  }
  let path = [];
  const gk = key(...goal);
  if (closed.has(gk)) {
    let k = gk;
    while (k) {
      path.unshift(k);
      k = prev.get(k);
    }
  }
  return { steps, path };
}

function frames(world, params) {
  const algo = params.algo;
  const weight = algo === "astar" ? num(params.weight, 1, 0, 3) : 1;
  const { steps, path } = search(world, algo, weight);
  const sk = `${world.start[0]},${world.start[1]}`;
  const gk = `${world.goal[0]},${world.goal[1]}`;
  const draw = ({ step, showPath }) => {
    const scene = [];
    for (let y = 0; y < H; y++) {
      for (let x = 0; x < W; x++) {
        const k = `${x},${y}`;
        let state;
        let label = "";
        if (world.walls.has(k)) state = "muted";
        else if (showPath && path.includes(k)) state = "path";
        else if (step && step.cur.join() === k) state = "active";
        else if (step && step.closed.has(k)) state = "done";
        else if (step && (step.after || step.frontier).has(k)) {
          state = "compare";
          const p = (step.after || step.frontier).get(k);
          label = Number.isInteger(p) ? String(p) : p.toFixed(1);
        }
        if (k === sk) label = "S";
        if (k === gk) label = "G";
        scene.push({ k: "node", id: `c${x}-${y}`, shape: "rect", x: X0 + x * C + C / 2, y: Y0 + y * C + C / 2, w: C - 3, h: C - 3, label, state: world.walls.has(k) ? "black" : state });
        if (world.walls.has(k)) scene[scene.length - 1].label = "";
      }
    }
    return scene;
  };
  const rec = new Recorder(draw);
  const names = { bfs: "Breadth-first search", dijkstra: "Dijkstra", greedy: "Greedy best-first", astar: weight === 1 ? "A*" : `A* with weight ${weight}` };
  const prioText = { bfs: "the order cells were found", dijkstra: "g, the steps taken so far", greedy: "h, the estimated steps still to go", astar: weight === 1 ? "f = g + h" : `f = g + ${weight}·h` }[algo];
  const panels = (n) => [
    { label: "cells expanded", value: n },
    { label: "path length", value: path.length ? path.length - 1 : "–" },
  ];
  rec.snap(`${names[algo]}: S is the start, G the goal. The frontier (rose) holds cells found but not yet expanded, each labelled with its priority, ${prioText}.`, { step: null, line: 1, panels: panels(0) });
  const shown = steps.length > 140 ? steps.filter((_, i) => i % Math.ceil(steps.length / 140) === 0 || i === steps.length - 1) : steps;
  shown.forEach((st) => {
    const n = steps.indexOf(st) + 1;
    const where = `(${st.cur[0]}, ${st.cur[1]})`;
    const cap = st.found ? `The goal comes off the frontier after ${n} expansions, so the search stops.` : `Expand ${where}, the frontier cell with the ${algo === "bfs" ? "oldest entry" : "lowest priority"}. Its open neighbours join the frontier.`;
    rec.snap(cap, { step: st, line: st.found ? 4 : 3, panels: panels(n) });
  });
  const total = steps.length;
  if (path.length) {
    const opt = algo === "greedy" || (algo === "astar" && weight > 1) ? " Greedy choices are not guaranteed to be shortest: compare the path length with A* at weight 1." : algo === "astar" && weight === 0 ? " With weight 0 the estimate counts for nothing, and this is Dijkstra's search." : algo === "astar" ? " The heuristic never overestimates, so this path is as short as Dijkstra's, found with fewer expansions." : "";
    rec.snap(`Path found: ${path.length - 1} steps, after expanding ${total} cells.${opt}`, { step: steps[steps.length - 1], showPath: true, line: 4, panels: panels(total) });
  } else {
    rec.snap(`The frontier ran out after ${total} expansions: walls cut the goal off, so there is no path.`, { step: steps[steps.length - 1], line: 2, panels: panels(total) });
  }
  return rec.frames;
}

export default {
  title: "Path finding: Dijkstra, greedy and A*",
  size: [600, 364],
  layout: "wide",
  legend: [["compare", "frontier (with priority)"], ["active", "being expanded"], ["done", "expanded"], ["path", "path"], ["black", "wall"]],
  code: ["frontier = {start}", "while frontier not empty:", "  cell = pop lowest priority", "  if cell is goal: stop", "  for each open neighbour n:", "    g[n] = g[cell] + 1", "    priority = g + w·h", "    add n to frontier"],
  clickable: true,
  fields: [
    { name: "preset", label: "Map", type: "select", value: "culdesac", options: Object.entries(MAPS).map(([value, m]) => ({ value, label: m.name })) },
    { name: "algo", label: "Algorithm", type: "select", value: "astar", options: [{ value: "bfs", label: "Breadth-first" }, { value: "dijkstra", label: "Dijkstra" }, { value: "greedy", label: "Greedy best-first" }, { value: "astar", label: "A*" }] },
    { name: "weight", label: "heuristic weight", type: "range", min: 0, max: 3, step: 0.5, value: 1, when: { algo: "astar" } },
  ],
  actions: [
    { id: "run", label: "Run", primary: true },
    { id: "move-start", label: "Move start" },
    { id: "move-goal", label: "Move goal" },
  ],
  setup(params) {
    if (!custom || custom.preset !== params.preset) custom = fromPreset(params.preset);
    custom.moving = null;
    return { state: custom, frames: frames(custom, params) };
  },
  act(id, state, params, opts) {
    const world = state || custom;
    if (id === "move-start" || id === "move-goal") {
      world.moving = id === "move-start" ? "start" : "goal";
      const rec = frames(world, params);
      const last = rec[rec.length - 1];
      return [{ ...last, caption: `Click an open cell to move the ${world.moving}.` }];
    }
    if (id !== "click") return null;
    const x = Math.floor((opts.x - X0) / C);
    const y = Math.floor((opts.y - Y0) / C);
    if (x < 0 || y < 0 || x >= W || y >= H) return null;
    const k = `${x},${y}`;
    const isEnd = k === world.start.join() || k === world.goal.join();
    if (world.moving) {
      if (!world.walls.has(k) && !isEnd) world[world.moving] = [x, y];
      world.moving = null;
    } else if (!isEnd) {
      if (world.walls.has(k)) world.walls.delete(k);
      else world.walls.add(k);
    }
    const out = frames(world, params);
    return [out[out.length - 1]];
  },
};
