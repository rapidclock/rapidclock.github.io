// Monte Carlo tree search on a tic-tac-toe position. The big board shows, for
// each legal move, how many simulations it has received and how good it looks.
// "One simulation" plays the four phases: select, expand, play out, back up,
// drawn as a row of small boards.
import { rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { pct, big } from "./mc-common.js";

const LINES = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]];
const winner = (b) => { for (const [i, j, k] of LINES) if (b[i] && b[i] === b[j] && b[j] === b[k]) return b[i]; return 0; };
const moves = (b) => (winner(b) ? [] : b.map((v, i) => (v === 0 ? i : -1)).filter((i) => i >= 0));
const play = (b, m, p) => b.map((v, i) => (i === m ? p : v));
const memo = new Map();
function minimax(b, p) {
  const key = b.join("") + p;
  if (memo.has(key)) return memo.get(key);
  const opts = moves(b);
  let v;
  if (!opts.length) v = winner(b);
  else { const vals = opts.map((m) => minimax(play(b, m, p), -p)); v = p === 1 ? Math.max(...vals) : Math.min(...vals); }
  memo.set(key, v);
  return v;
}
const POSITIONS = {
  block: { label: "O to move: one move avoids defeat", board: [-1, 1, 0, 0, 1, 0, 0, 0, 0], player: -1 },
  fork: { label: "X to move: three moves win", board: [-1, 0, 1, 0, 0, 0, 0, 0, 0], player: 1 },
  open: { label: "Empty board, X to move", board: [0, 0, 0, 0, 0, 0, 0, 0, 0], player: 1 },
};
const NAME = { 1: "X", "-1": "O" };

function node(board, player, parent) { return { board, player, parent, children: new Map(), untried: moves(board), visits: 0, total: 0 }; }
function playout(board, player, r) {
  let b = board;
  let p = player;
  for (;;) {
    const opts = moves(b);
    if (!opts.length) return { result: winner(b), board: b };
    b = play(b, opts[Math.floor(r.next() * opts.length)], p);
    p = -p;
  }
}

function backUp({ path, out }) { for (const k of path) { k.visits++; k.total += 0.5 + 0.5 * out.result * -k.player; } }

function simulate(state) {
  const { r, c, root } = state;
  let n = root;
  const path = [root];
  let scores = null;
  if (state.flat) {
    const opts = moves(root.board);
    const m = opts[root.visits % opts.length];
    if (!root.children.has(m)) { root.children.set(m, node(play(root.board, m, root.player), -root.player, root)); root.untried = root.untried.filter((u) => u !== m); }
    n = root.children.get(m);
    path.push(n);
  } else {
    while (!n.untried.length && n.children.size) {
      const logN = Math.log(n.visits);
      let best = null;
      let bestScore = -Infinity;
      const list = [];
      for (const [m, ch] of n.children) {
        const s = ch.total / ch.visits + c * Math.sqrt(logN / ch.visits);
        list.push([m, s]);
        if (s > bestScore) { bestScore = s; best = ch; }
      }
      if (n === root) scores = list;
      n = best;
      path.push(n);
    }
    if (n.untried.length) {
      const m = n.untried.splice(Math.floor(r.next() * n.untried.length), 1)[0];
      const ch = node(play(n.board, m, n.player), -n.player, n);
      n.children.set(m, ch);
      n = ch;
      path.push(n);
    }
  }
  const out = playout(n.board, n.player, r);
  return { path, out, scores };
}

function boardPrims(id, x, y, cell, board, extra = {}) {
  const prims = [];
  for (let i = 0; i < 9; i++) {
    const cx = x + (i % 3) * cell;
    const cy = y + Math.floor(i / 3) * cell;
    const st = extra.cellState ? extra.cellState(i) : "muted";
    prims.push({ k: "box", id: `${id}b${i}`, x: cx + 1, y: cy + 1, w: cell - 2, h: cell - 2, state: st, opacity: st === "muted" ? 0.35 : 0.9 });
    if (board[i]) prims.push({ k: "text", id: `${id}t${i}`, x: cx + cell / 2, y: cy + cell / 2 + cell * 0.14, text: NAME[board[i]], size: cell * 0.46, state: board[i] === 1 ? "path" : "compare" });
    else if (extra.label) { const lines = extra.label(i); if (lines) { prims.push({ k: "text", id: `${id}l${i}`, x: cx + cell / 2, y: cy + cell / 2 - 3, text: lines[0], size: 13, variant: "mono" }); prims.push({ k: "text", id: `${id}m${i}`, x: cx + cell / 2, y: cy + cell / 2 + 14, text: lines[1], size: 11, state: "muted" }); } }
  }
  return prims;
}

function draw(state, sim, stage) {
  const { root } = state;
  const scene = [];
  const truth = state.truth;
  const bestTruth = Math.max(...Object.values(truth));
  const avg = (ch) => (ch && ch.visits ? ch.total / ch.visits : 0);
  const most = [...root.children.entries()].sort((a, b) => (state.flat ? avg(b[1]) - avg(a[1]) : b[1].visits - a[1].visits))[0];
  scene.push({ k: "text", id: "bt", x: 120, y: 16, text: `${NAME[root.player]} to move`, size: 12, state: "muted" });
  scene.push(...boardPrims("root", 30, 24, 60, root.board, {
    cellState: (i) => (root.board[i] ? "muted" : truth[i] === bestTruth ? "done" : truth[i] < bestTruth && truth[i] === -1 ? "warn" : "muted"),
    label: (i) => { const ch = root.children.get(i); return ch && ch.visits ? [big(ch.visits), pct(ch.total / ch.visits, 0)] : ["0", ""]; },
  }));
  scene.push({ k: "text", id: "bl", x: 120, y: 224, text: "top: simulations, below: average result", size: 10.5, state: "muted" });
  // Visit bars.
  const opts = moves(root.board);
  const maxV = state.flat ? 1 : Math.max(1, ...opts.map((m) => root.children.get(m)?.visits || 0));
  scene.push({ k: "text", id: "vt", x: 250, y: 16, text: state.flat ? "average result of each move" : "simulations given to each move", size: 11, anchor: "start", state: "muted" });
  opts.forEach((m, k) => {
    const ch = root.children.get(m);
    const v = state.flat ? avg(ch) : ch ? ch.visits : 0;
    const y = 26 + k * 21;
    const good = truth[m] === bestTruth;
    scene.push({ k: "text", id: `vl${m}`, x: 250, y: y + 12, text: `square ${m}`, size: 11, anchor: "start", state: most && most[0] === m && v ? "active" : undefined });
    scene.push({ k: "box", id: `vb${m}`, x: 312, y, w: Math.max(2, (230 * v) / maxV), h: 15, state: good ? "done" : truth[m] === -1 ? "warn" : "muted", opacity: 0.8 });
    scene.push({ k: "text", id: `vn${m}`, x: 318 + (230 * v) / maxV, y: y + 12, text: state.flat ? pct(v, 0) : big(v), size: 11, anchor: "start", variant: "mono" });
  });
  // Path of the last simulation as small boards.
  if (sim) {
    const shown = stage === "select" ? sim.path.slice(0, state.flat ? 1 : Math.max(1, sim.path.length - (sim.expanded ? 1 : 0))) : sim.path;
    const cell = 18;
    const y0 = 256;
    const tail = shown.slice(-5);
    scene.push({ k: "text", id: "pt", x: 30, y: y0 - 6, text: shown.length > 5 ? "this simulation (last five positions in the tree, then the random finish)" : "this simulation: positions in the tree, then the random finish", size: 11, anchor: "start", state: "muted" });
    tail.forEach((n, k) => {
      const x = 30 + k * 74;
      scene.push(...boardPrims(`p${k}`, x, y0, cell, n.board, { cellState: () => (k === tail.length - 1 && stage !== "select" && shown.length > 1 ? "new" : "muted") }));
      if (k > 0) scene.push({ k: "edge", id: `pa${k}`, x1: x - 17, y1: y0 + 27, x2: x - 3, y2: y0 + 27, arrow: true, state: "muted" });
    });
    if (stage === "simulate" || stage === "backup") {
      const x = 30 + tail.length * 74 + 16;
      scene.push({ k: "edge", id: "pz", x1: x - 33, y1: y0 + 27, x2: x - 3, y2: y0 + 27, arrow: true, dashed: true, state: "active" });
      scene.push(...boardPrims("fin", x, y0, cell, sim.out.board, { cellState: () => "active" }));
      scene.push({ k: "text", id: "fr", x: x + 64, y: y0 + 31, text: sim.out.result === 0 ? "draw" : `${NAME[sim.out.result]} wins`, size: 12, anchor: "start", state: "active" });
    }
  }
  const total = root.visits;
  const panels = [
    { label: "simulations", value: big(total) },
    { label: "move it would play now", value: most && most[1].visits ? `square ${most[0]}` : "none yet", state: "active" },
    { label: "is that a best move?", value: most && most[1].visits ? (truth[most[0]] === bestTruth ? "yes" : "no") : "", state: most && truth[most[0]] === bestTruth ? "done" : "compare" },
    { label: state.flat ? "share of simulations on best moves (always equal shares)" : "share of simulations on best moves", value: total ? pct(opts.filter((m) => truth[m] === bestTruth).reduce((s, m) => s + (root.children.get(m)?.visits || 0), 0) / total, 0) : "none yet", state: "done" },
  ];
  return { scene, panels };
}

export default {
  title: "Where should the next simulation go?",
  size: [620, 330],
  layout: "wide",
  legend: [["done", "best moves (by exact search)"], ["warn", "losing moves"], ["new", "node added this time"], ["active", "random play-out"]],
  code: ["select: follow highest UCB", "expand: add one new position", "simulate: random play to the end", "back up: update the path"],
  fields: [
    { name: "position", label: "Position", type: "select", value: "block", options: Object.entries(POSITIONS).map(([value, p]) => ({ value, label: p.label })) },
    { name: "method", label: "Method", type: "select", value: "tree", options: [{ value: "tree", label: "Tree search (UCT)" }, { value: "flat", label: "Flat: equal shares, no tree" }] },
    { name: "c", label: "Exploration constant", type: "range", min: 0, max: 3, step: 0.1, value: 1.4, format: (v) => fmt(Number(v), 1), when: { method: "tree" } },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "one", label: "One simulation", primary: true }, { id: "hundred", label: "100 simulations" }, { id: "many", label: "2,000 simulations" }],
  runLabel: "Start over",
  setup(params) {
    const pos = POSITIONS[params.position] || POSITIONS.block;
    const truth = {};
    for (const m of moves(pos.board)) truth[m] = pos.player * minimax(play(pos.board, m, pos.player), -pos.player);
    const state = { r: rng(Number(params.seed) || 1), c: Number(params.c), flat: params.method === "flat", root: node(pos.board, pos.player, null), truth };
    const v = draw(state, null, null);
    const n = Object.values(truth).filter((t) => t === Math.max(...Object.values(truth))).length;
    return { state, frames: [{ scene: v.scene, caption: `${NAME[pos.player]} is to move. Exact search says ${n} of the ${Object.keys(truth).length} legal moves ${n === 1 ? "is" : "are"} best (green)${Object.values(truth).includes(-1) ? " and the red ones lose against good play" : ""}. The search is not told this. It only gets to play random games and count.`, line: 1, panels: v.panels }] };
  },
  act(id, state) {
    if (id === "one") {
      const before = state.root.visits;
      const sim = simulate(state);
      sim.expanded = !state.flat && sim.path.length > 1 && sim.path[sim.path.length - 1].visits === 0;
      const who = (n) => NAME[-n.player];
      const last = sim.path[sim.path.length - 1];
      const frames = [];
      if (!state.flat) {
        const a = draw(state, sim, "select");
        const top = sim.scores ? [...sim.scores].sort((x, y) => y[1] - x[1]).slice(0, 2).map(([m, s]) => `square ${m} scores ${fmt(s, 2)}`).join(", ") : null;
        frames.push({ scene: a.scene, caption: top ? `Select. From the root, follow the child with the highest score: average result plus a bonus for having been tried little. Now, ${top}. Repeat at each level until reaching a position with an untried move.` : `Select. The root still has untried moves, so there is nothing to choose between yet (simulation ${before + 1}).`, line: 1, panels: a.panels });
        const b = draw(state, sim, "expand");
        frames.push({ scene: b.scene, caption: sim.expanded ? `Expand. Add one new position to the tree: ${who(last)} plays a move not tried before from there (violet).` : "This path ended at a finished game, so there is nothing to add.", line: 2, panels: b.panels });
      }
      const c = draw(state, sim, "simulate");
      frames.push({ scene: c.scene, caption: `Simulate. ${state.flat ? "Flat sampling takes the legal moves in turn. From the position after this one, both" : "From the new position, both"} sides play uniformly random moves to the end. Result: ${sim.out.result === 0 ? "a draw" : `${NAME[sim.out.result]} wins`}.`, line: 3, panels: c.panels });
      backUp(sim);
      const d = draw(state, sim, "backup");
      frames.push({ scene: d.scene, caption: `Back up. Every position on the path gets one more visit, and its total is credited from the point of view of the player who moved into it${state.flat ? "" : ", so a result that is good for O is recorded as bad at X's choices"}.`, line: 4, panels: d.panels });
      return frames;
    }
    const n = id === "hundred" ? 100 : id === "many" ? 2000 : 0;
    if (!n) return null;
    for (let i = 0; i < n; i++) backUp(simulate(state));
    const v = draw(state, null, null);
    const found = v.panels[2].value === "yes";
    const tree = state.c === 0
      ? "With no exploration bonus, a move whose first play-outs went badly is not tried again while another looks better, so the choice hangs on early luck."
      : found
        ? "Tree search sends most new simulations to the moves that keep doing well once the opponent's best replies are explored too."
        : "The move with the most simulations is still one that exact search rejects: the opponent's best reply has not been tried often enough yet. Run more.";
    return [{ scene: v.scene, caption: `${big(n)} more simulations. ${state.flat ? "Flat sampling gives every move the same share, however bad it looks, and judges each move as if the opponent replied at random." : tree}`, line: 4, panels: v.panels }];
  },
};
