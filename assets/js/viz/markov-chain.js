// A Markov chain two ways. The upper bars are exact: the distribution over
// states after k steps, by repeated vector-times-matrix. The lower bars are
// one random walk: the share of time it has spent in each state. For a
// well-behaved chain both settle on the same stationary distribution.
import { Recorder, bars, rng, trimLine } from "./engine.js";
import { fmt, num } from "./ml-common.js";

const CHAINS = {
  service: {
    label: "A service: healthy, degraded, down",
    names: ["healthy", "degraded", "down"],
    P: [[0.95, 0.04, 0.01], [0.3, 0.6, 0.1], [0.5, 0, 0.5]],
    pos: [[150, 70], [70, 230], [230, 230]],
    note: "Every state can reach every other and there is no fixed rhythm, so it settles.",
  },
  sticky: {
    label: "Sticky: two states that rarely swap",
    names: ["A", "B"],
    P: [[0.98, 0.02], [0.02, 0.98]],
    pos: [[80, 150], [220, 150]],
    note: "It does settle on a half-and-half split, but slowly: the walker stays put for about 50 steps at a time.",
  },
  flip: {
    label: "Periodic: always swap",
    names: ["A", "B"],
    P: [[0, 1], [1, 0]],
    pos: [[80, 150], [220, 150]],
    note: "The exact distribution never settles: it is all in A on even steps and all in B on odd ones. The share of time still comes out half and half.",
  },
  islands: {
    label: "Two islands with no bridge",
    names: ["a1", "a2", "b1", "b2"],
    P: [[0.9, 0.1, 0, 0], [0.5, 0.5, 0, 0], [0, 0, 0.2, 0.8], [0, 0, 0.6, 0.4]],
    pos: [[70, 80], [230, 80], [70, 230], [230, 230]],
    note: "The answer depends on where you start, because nothing ever crosses between the islands. There is no single stationary distribution.",
  },
};

const step = (v, P) => P[0].map((_, j) => v.reduce((s, vi, i) => s + vi * P[i][j], 0));

function stationary(P, start) {
  let v = start;
  for (let i = 0; i < 4000; i++) v = step(v, P);
  // Average two consecutive steps so a periodic chain reports its time shares.
  const w = step(v, P);
  return v.map((x, i) => (x + w[i]) / 2);
}

function scene(state, opts = {}) {
  const c = state.chain;
  const n = c.names.length;
  const prims = [];
  c.P.forEach((row, i) =>
    row.forEach((p, j) => {
      if (i === j || p === 0) return;
      const [x1, y1] = c.pos[i];
      const [x2, y2] = c.pos[j];
      const t = trimLine(x1, y1, x2, y2, 50, 50);
      const hot = opts.from === i && opts.to === j;
      prims.push({ k: "edge", id: `e${i}-${j}`, x1: t.x1, y1: t.y1, x2: t.x2, y2: t.y2, arrow: true, bend: c.P[j][i] > 0 ? 36 : 0, label: fmt(p, 2), state: hot ? "active" : undefined });
    }),
  );
  c.names.forEach((name, i) => {
    const [x, y] = c.pos[i];
    prims.push({ k: "node", id: `n${i}`, x, y, w: 88, h: 38, shape: "rect", label: name, sub: `stays ${fmt(c.P[i][i], 2)}`, state: state.at === i ? "active" : undefined });
  });
  const labels = c.names;
  prims.push({ k: "text", id: "t1", x: 330, y: 22, text: `Exact chance of each state after ${opts.k ?? 0} step${opts.k === 1 ? "" : "s"}`, anchor: "start", size: 13, variant: "muted" });
  prims.push(...bars({ id: "dist", x: 340, y: 44, w: 250, h: 80, values: state.dist, labels, max: 1, gap: 14, states: state.dist.map(() => "path"), format: (v) => fmt(v, 3) }));
  const total = state.visits.reduce((a, b) => a + b, 0);
  const share = state.visits.map((v) => (total ? v / total : 0));
  prims.push({ k: "text", id: "t2", x: 330, y: 182, text: `One walk: share of time (${total.toLocaleString("en-US")} step${total === 1 ? "" : "s"})`, anchor: "start", size: 13, variant: "muted" });
  prims.push(...bars({ id: "walk", x: 340, y: 204, w: 250, h: 80, values: share, labels, max: 1, gap: 14, states: share.map((_, i) => (state.at === i ? "active" : "done")), format: (v) => fmt(v, 3) }));
  return prims;
}

const panels = (state) => {
  const total = state.visits.reduce((a, b) => a + b, 0);
  const gap = total ? state.visits.reduce((s, v, i) => s + Math.abs(v / total - state.pi[i]), 0) / 2 : null;
  return [
    { label: "long-run shares", value: state.pi.map((v) => fmt(v, 3)).join("  ") },
    { label: "walk's gap to them", value: gap == null ? "–" : fmt(gap, 3), state: gap != null && gap < 0.02 ? "done" : undefined },
  ];
};

export default {
  title: "A Markov chain, step by step",
  size: [620, 310],
  layout: "wide",
  legend: [["path", "exact distribution after k steps"], ["done", "share of time in one walk"], ["active", "where the walker is"]],
  code: ["next state depends only on now", "after k steps: v × P, k times", "stationary: v × P = v", "one long walk: same shares"],
  fields: [
    { name: "chain", label: "Chain", type: "select", value: "service", options: Object.entries(CHAINS).map(([value, c]) => ({ value, label: c.label })) },
    { name: "start", label: "Start in state", type: "number", value: 1 },
  ],
  actions: [
    { id: "walk1", label: "Walk 1 step", primary: true },
    { id: "walk20", label: "Walk 20" },
    { id: "walk5000", label: "Walk 5,000" },
  ],
  runLabel: "Restart",
  setup(params) {
    const chain = CHAINS[params.chain] || CHAINS.service;
    const n = chain.names.length;
    const s0 = Math.round(num(params.start, 1, 1, n)) - 1;
    const start = chain.names.map((_, i) => (i === s0 ? 1 : 0));
    const state = { chain, at: s0, dist: start, visits: chain.names.map(() => 0), r: rng(5), pi: stationary(chain.P, start) };
    const frames = [];
    const snap = (caption, k, line) => frames.push({ scene: scene(state, { k }), caption, line, panels: panels(state) });
    snap(`The chain starts in "${chain.names[s0]}", so all the probability is there. Each arrow is the chance of that move in one step; the number under a state is the chance of staying. Press play to push the probability through the arrows, one step at a time.`, 0, 1);
    let k = 0;
    // The periodic chain needs odd and even steps in turn, or its bars seem to stand still.
    for (const upto of chain === CHAINS.flip ? [1, 2, 3, 4, 7, 10, 21, 50, 99, 200] : [1, 2, 3, 4, 6, 10, 20, 50, 200]) {
      while (k < upto) {
        state.dist = step(state.dist, chain.P);
        k++;
      }
      const settled = state.dist.every((v, i) => Math.abs(v - state.pi[i]) < 0.004);
      snap(
        k <= 2
          ? `After ${k} step${k === 1 ? "" : "s"}: multiply the previous bars by the arrows. Each state's new share is what flows into it from every state.`
          : settled
            ? `After ${k} steps the bars have stopped changing. One more step moves probability along every arrow, and exactly as much arrives at each state as leaves it. This is the stationary distribution.`
            : `After ${k} steps the bars are ${chain === CHAINS.flip ? "still swapping sides" : "still drifting"}.`,
        k,
        settled ? 3 : 2,
      );
    }
    frames[frames.length - 1].caption += ` ${chain.note} Now walk: the lower bars count where one random path spends its time.`;
    return { state, frames };
  },
  act(id, state) {
    const n = { walk1: 1, walk20: 20, walk5000: 5000 }[id];
    if (!n) return null;
    const c = state.chain;
    const frames = [];
    const move = () => {
      const u = state.r.uniform();
      let acc = 0;
      let to = c.P[state.at].length - 1;
      for (let j = 0; j < c.P[state.at].length; j++) {
        acc += c.P[state.at][j];
        if (u < acc) {
          to = j;
          break;
        }
      }
      const from = state.at;
      state.at = to;
      state.visits[to] += 1;
      return [from, to];
    };
    if (n <= 20) {
      for (let i = 0; i < n; i++) {
        const [from, to] = move();
        frames.push({ scene: scene(state, { from, to, k: 200 }), caption: from === to ? `Stayed in "${c.names[to]}" (chance ${fmt(c.P[from][to], 2)}).` : `Moved from "${c.names[from]}" to "${c.names[to]}" (chance ${fmt(c.P[from][to], 2)}). The move looked only at the current state, not at how the walker got there.`, line: 1, panels: panels(state) });
      }
    } else {
      for (const part of [500, 4500]) {
        for (let i = 0; i < part; i++) move();
        const total = state.visits.reduce((a, b) => a + b, 0);
        frames.push({ scene: scene(state, { k: 200 }), caption: `After ${total.toLocaleString("en-US")} steps of one walk, the lower bars show the share of time spent in each state. ${c === CHAINS.islands ? "The walker never left the island it started on." : "For a chain that settles, they approach the upper bars: time spent by one long walk matches the stationary distribution."}`, line: 4, panels: panels(state) });
      }
    }
    return frames;
  },
};
