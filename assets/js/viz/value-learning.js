// Learning state values from experience on a five-state random walk.
// The walker starts in the middle and steps left or right at random. Ending on
// the right pays 1, on the left 0, so a state's true value is its chance of
// ending on the right. Monte Carlo waits for the end of the episode and moves
// every visited state towards the result. TD moves each state towards the
// current estimate of the state that followed it.
import { rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { big } from "./mc-common.js";

const NAMES = ["A", "B", "C", "D", "E"];
const TRUE = [1, 2, 3, 4, 5].map((k) => k / 6);
const X = (i) => 70 + (i + 1) * 80; // i = -1 (left end) .. 5 (right end)
const rms = (v) => Math.sqrt(v.reduce((s, x, i) => s + (x - TRUE[i]) ** 2, 0) / 5);

function draw(state, at, visited, changed, note) {
  const scene = [];
  const seen = new Set(visited || []);
  // The chain.
  for (let i = -1; i < 5; i++) scene.push({ k: "edge", id: `e${i}`, x1: X(i) + 20, y1: 50, x2: X(i + 1) - 20, y2: 50, state: "muted" });
  scene.push({ k: "box", id: "tl", x: X(-1) - 20, y: 32, w: 40, h: 36, state: at === -1 ? "compare" : "muted" });
  scene.push({ k: "text", id: "tlt", x: X(-1), y: 55, text: "0", size: 14 });
  scene.push({ k: "text", id: "tll", x: X(-1), y: 22, text: "ends: pays 0", size: 10.5, state: "muted" });
  scene.push({ k: "box", id: "tr", x: X(5) - 20, y: 32, w: 40, h: 36, state: at === 5 ? "done" : "muted" });
  scene.push({ k: "text", id: "trt", x: X(5), y: 55, text: "1", size: 14 });
  scene.push({ k: "text", id: "trl", x: X(5), y: 22, text: "ends: pays 1", size: 10.5, state: "muted" });
  NAMES.forEach((name, i) => {
    scene.push({ k: "node", id: `n${i}`, x: X(i), y: 50, r: 18, label: name, state: at === i ? "active" : seen.has(i) ? "path" : undefined });
  });
  scene.push({ k: "text", id: "st", x: X(2), y: 22, text: "start", size: 10.5, state: "muted" });
  // The estimates.
  const base = 250;
  const H = 140;
  scene.push({ k: "edge", id: "ax", x1: X(0) - 44, y1: base, x2: X(4) + 44, y2: base, state: "muted" });
  scene.push({ k: "text", id: "ay", x: X(0) - 52, y: base - H + 4, text: "1", size: 10.5, anchor: "end", state: "muted" });
  scene.push({ k: "text", id: "ay0", x: X(0) - 52, y: base + 4, text: "0", size: 10.5, anchor: "end", state: "muted" });
  scene.push({ k: "edge", id: "atop", x1: X(0) - 44, y1: base - H, x2: X(4) + 44, y2: base - H, state: "muted", dashed: true });
  scene.push({ k: "text", id: "al", x: X(2), y: base + 36, text: "estimated value of each state (bar and number) and its true value (green line)", size: 10.5, state: "muted" });
  NAMES.forEach((name, i) => {
    const h = H * state.v[i];
    scene.push({ k: "box", id: `b${i}`, x: X(i) - 22, y: base - h, w: 44, h: Math.max(1, h), state: changed && changed.has(i) ? "active" : "path", opacity: 0.75 });
    scene.push({ k: "edge", id: `t${i}`, x1: X(i) - 30, y1: base - H * TRUE[i], x2: X(i) + 30, y2: base - H * TRUE[i], state: "done" });
    scene.push({ k: "text", id: `v${i}`, x: X(i), y: base + 16, text: fmt(state.v[i], 2), size: 11, variant: "mono", state: changed && changed.has(i) ? "active" : undefined });
  });
  if (note) scene.push({ k: "text", id: "note", x: X(2), y: 92, text: note, size: 11.5, state: "active" });
  const panels = [
    { label: "episodes so far", value: big(state.episodes) },
    { label: "error of the estimates (root mean square)", value: fmt(rms(state.v), 3), state: rms(state.v) < 0.05 ? "done" : "active" },
  ];
  return { scene, panels };
}

function episode(state) {
  let s = 2;
  const visited = [];
  while (s >= 0 && s <= 4) { visited.push(s); s += state.r.chance(0.5) ? 1 : -1; }
  return { visited, end: s, reward: s === 5 ? 1 : 0 };
}

function learn(state, ep) {
  const { visited, reward } = ep;
  if (state.method === "mc") for (const s of visited) state.v[s] += state.alpha * (reward - state.v[s]);
  else visited.forEach((s, k) => { const target = k === visited.length - 1 ? reward : state.v[visited[k + 1]]; state.v[s] += state.alpha * (target - state.v[s]); });
  state.episodes += 1;
}

export default {
  title: "Learning what each state is worth",
  size: [620, 300],
  layout: "wide",
  legend: [["active", "walker, and the estimate being changed"], ["path", "visited this episode"], ["done", "true value"]],
  code: ["step left or right at random", "Monte Carlo: wait for the end", "TD: look at the next state", "V += step × (target − V)"],
  fields: [
    { name: "method", label: "Method", type: "select", value: "mc", options: [{ value: "mc", label: "Monte Carlo: learn from the final result" }, { value: "td", label: "TD: learn from the next state's estimate" }] },
    { name: "alpha", label: "Step size", type: "range", min: 0.02, max: 0.5, step: 0.02, value: 0.1, format: (v) => fmt(Number(v), 2) },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "one", label: "One episode", primary: true }, { id: "ten", label: "10 episodes" }, { id: "many", label: "100 episodes" }],
  runLabel: "Start over",
  setup(params) {
    const state = { r: rng(Number(params.seed) || 1), method: params.method === "td" ? "td" : "mc", alpha: Number(params.alpha) || 0.1, v: [0.5, 0.5, 0.5, 0.5, 0.5], episodes: 0 };
    const d = draw(state, 2, [], null, null);
    return { state, frames: [{ scene: d.scene, caption: "A walker starts at C and steps left or right with equal chance until it falls off an end. The right end pays 1 and the left end pays 0. The value of a state is the average pay-out of walks passing through it: its chance of finishing on the right. Every estimate starts at 0.5. Play episodes and watch the bars find the green lines.", line: 1, panels: d.panels }] };
  },
  act(id, state) {
    if (id === "one") {
      const ep = episode(state);
      const frames = [];
      const { visited, end, reward } = ep;
      const seen = [];
      if (state.method === "td") {
        visited.forEach((s, k) => {
          seen.push(s);
          const last = k === visited.length - 1;
          const before = state.v[s];
          const target = last ? reward : state.v[visited[k + 1]];
          state.v[s] += state.alpha * (target - before);
          const nextName = last ? (end === 5 ? "the right end" : "the left end") : NAMES[visited[k + 1]];
          const d = draw(state, last ? end : visited[k + 1], seen, new Set([s]), `${NAMES[s]} → ${last ? (end === 5 ? "right end" : "left end") : nextName}`);
          frames.push({ scene: d.scene, caption: `From ${NAMES[s]} the walker steps to ${nextName}. ${last ? `The episode ends and pays ${reward}, so the target is ${reward}.` : `${nextName}'s current estimate is ${fmt(target, 2)}, and that is the target.`} ${NAMES[s]} moves from ${fmt(before, 2)} to ${fmt(state.v[s], 2)}: a fraction ${fmt(state.alpha, 2)} of the way.`, line: last ? 4 : 3, panels: d.panels });
        });
        state.episodes += 1;
        const d = draw(state, end, seen, null, null);
        frames.push({ scene: d.scene, caption: `Episode over after ${visited.length} steps. TD updated each state the moment the walker left it, using the neighbour's estimate as a stand-in for the eventual result. Only the last state saw the real pay-out.`, line: 4, panels: d.panels });
        return frames;
      }
      visited.forEach((s, k) => {
        seen.push(s);
        if (visited.length > 14 && k > 5 && k < visited.length - 5) return;
        const d = draw(state, s, seen.slice(), null, `step ${k + 1}`);
        frames.push({ scene: d.scene, caption: `The walker is at ${NAMES[s]}. Monte Carlo changes nothing yet: it has no result to learn from until the episode ends.`, line: 2, panels: d.panels });
      });
      const before = state.v.slice();
      learn(state, ep);
      const changed = new Set(visited);
      const d = draw(state, end, seen, changed, `ended ${end === 5 ? "right: pays 1" : "left: pays 0"}`);
      frames.push({ scene: d.scene, caption: `The walk fell off the ${end === 5 ? "right" : "left"} end after ${visited.length} steps and paid ${reward}. Every state it visited moves towards ${reward}, a fraction ${fmt(state.alpha, 2)} of the way for each visit. C, for example, went from ${fmt(before[2], 2)} to ${fmt(state.v[2], 2)}.`, line: 4, panels: d.panels });
      return frames;
    }
    const n = id === "ten" ? 10 : id === "many" ? 100 : 0;
    if (!n) return null;
    for (let i = 0; i < n; i++) learn(state, episode(state));
    const d = draw(state, null, [], null, null);
    return [{ scene: d.scene, caption: `${n} more episodes. ${state.method === "mc" ? "Monte Carlo's targets are real results, always 0 or 1, so each estimate is pulled hard one way or the other and keeps jittering." : "TD's targets are neighbouring estimates, which change little from one episode to the next, so the bars move smoothly. Early on they are also wrong, since the neighbours started at 0.5."} With a constant step size the bars never settle completely: a smaller step gives less jitter and slower learning.`, line: 4, panels: d.panels }];
  },
};
