// Bellman-Ford on a small one-way road map where some roads give energy back.
import { Recorder, trimLine } from "./engine.js";

const W = 760;
const H = 380;
const NODES = { A: [70, 190], B: [230, 300], C: [230, 80], D: [400, 190], E: [540, 300] };
const ROADS = [
  ["D", "E", -2],
  ["B", "E", 4],
  ["B", "D", 5],
  ["C", "B", -4],
  ["C", "D", 9],
  ["A", "C", 7],
  ["A", "B", 6],
];
const BAD = ["E", "C", 0];
const NUMBER = { A: [0, 40], B: [0, 42], C: [0, -34], D: [6, -34], E: [42, 4] }; // where the number stands
const LIST = 620;

export default {
  title: "Every road, again and again",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "road being looked at"],
    ["done", "got better"],
    ["path", "best way so far"],
    ["warn", "gives energy back"],
  ],
  code: ["energy[start] = 0, all others ∞", "repeat, at most once per place:", "  for each road a → b:", "    if energy[a] + cost", "         < energy[b]:", "      energy[b] = the sum", "      came_from[b] = a", "  nothing got better? stop", "still better? a bad circle"],
  runLabel: "Run",
  fields: [
    {
      name: "order",
      label: "Order of the roads",
      type: "select",
      value: "bad",
      options: [
        { value: "bad", label: "The last ones first" },
        { value: "good", label: "From the start on" },
      ],
    },
    {
      name: "circle",
      label: "Extra road from E to C",
      type: "select",
      value: "no",
      options: [
        { value: "no", label: "None" },
        { value: "yes", label: "For 0" },
      ],
    },
  ],

  setup(params) {
    const roads = params.order === "good" ? [...ROADS].reverse() : [...ROADS];
    const bad = params.circle === "yes";
    if (bad) roads.push(BAD);
    const names = Object.keys(NODES);
    const energy = Object.fromEntries(names.map((n) => [n, Infinity]));
    energy.A = 0;
    const from = {};
    const show = (e) => (e === Infinity ? "∞" : String(e));
    let round = 0;

    const rec = new Recorder(({ now = -1, better = null, circle = [] } = {}) => {
      const scene = [];
      roads.forEach(([a, b, w], i) => {
        const [x1, y1] = NODES[a];
        const [x2, y2] = NODES[b];
        const inCircle = circle.some((c, k) => k + 1 < circle.length && c === a && circle[k + 1] === b);
        const state = i === now ? "active" : inCircle ? "compare" : from[b] === a ? "path" : w < 0 ? "warn" : undefined;
        scene.push({ k: "edge", id: `${a}${b}`, ...trimLine(x1, y1, x2, y2, 24, 27), arrow: true, bend: a === "E" && b === "C" ? 150 : 0, label: String(w).replace("-", "−"), state });
        const y = 62 + i * 34;
        scene.push({ k: "node", id: `r${a}${b}`, shape: "rect", x: LIST + 50, y, w: 110, h: 26, label: `${a} → ${b}: ${w}`.replace("-", "−"), state: i === now ? "active" : undefined });
      });
      scene.push({ k: "text", id: "lt", x: LIST - 5, y: 34, text: "the list of roads", anchor: "start", variant: "muted" });
      for (const n of names) {
        const [x, y] = NODES[n];
        scene.push({ k: "node", id: n, x, y, r: 23, label: n, state: better === n ? "done" : circle.includes(n) ? "compare" : energy[n] === Infinity ? "muted" : undefined });
        scene.push({ k: "text", id: `e${n}`, x: x + NUMBER[n][0], y: y + NUMBER[n][1], text: show(energy[n]).replace("-", "−"), anchor: "middle" });
      }
      return scene;
    });
    const snap = (text, line, o = {}) => rec.snap(text, { line, panels: [{ label: "Round", value: round }], ...o });
    snap("How much energy does the car need at least from A to each place? On the roads with a minus, it goes downhill, and the battery is charged.", 1);
    let better = true;
    while (better && round < names.length) {
      round++;
      better = false;
      const list = [];
      for (let i = 0; i < roads.length; i++) {
        const [a, b, w] = roads[i];
        const sum = energy[a] + w;
        if (energy[a] === Infinity) {
          snap(`${a} → ${b}: nobody knows yet how to get to ${a}. Nothing to do.`, 4, { now: i });
        } else if (sum < energy[b]) {
          const old = energy[b];
          energy[b] = sum;
          from[b] = a;
          better = true;
          list.push(b);
          snap(`${a} → ${b}: ${energy[a]} ${w < 0 ? "−" : "+"} ${Math.abs(w)} = ${sum}, and that is better than ${show(old)}. Write it down.`, 6, { now: i, better: b });
        } else {
          snap(`${a} → ${b}: ${energy[a]} ${w < 0 ? "−" : "+"} ${Math.abs(w)} = ${sum}, not better than ${show(energy[b])}.`, 4, { now: i });
        }
      }
      snap(better ? `End of round ${round}. ${[...new Set(list)].join(", ")} got better. That may help others, so go through the list once more.` : `Nothing got better in round ${round}. So nothing will ever change again: finished.`, 8);
    }
    const all = names.map((n) => `${n} ${show(energy[n])}`).join(", ");
    if (!better) {
      const way = ["E"];
      while (way[0] !== "A") way.unshift(from[way[0]]);
      snap(`${all}. The best way to E is ${way.join(" → ")}. ${round} rounds with ${roads.length} roads each.`, 8);
    } else {
      let here = names.find((n) => roads.some(([a, b, w]) => b === n && energy[a] + w < energy[b]));
      for (let i = 0; i < names.length; i++) here = from[here];
      const circle = [here];
      for (let at = from[here]; at !== here; at = from[at]) circle.unshift(at);
      circle.unshift(here);
      const cost = circle.slice(1).reduce((s, b, i) => s + roads.find((r) => r[0] === circle[i] && r[1] === b)[2], 0);
      snap(`${names.length} rounds, and it still gets better. That is only possible with a circle that costs less than nothing: ${circle.join(" → ")} costs ${String(cost).replace("-", "−")}. Whoever drives round it often enough gets as much energy as they like. There is no best way.`, 9, { circle });
    }
    return { state: { energy: { ...energy }, round, better }, frames: rec.frames };
  },
};
