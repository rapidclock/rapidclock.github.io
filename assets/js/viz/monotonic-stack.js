// Next warmer day: a stack of days that still wait for a warmer one. Whoever
// is on it is colder than the one below, so the answer is always on top.
import { Recorder, parseNumbers, inputError, pointer } from "./engine.js";

const W = 760;
const H = 420;
const FLOOR = 300;

const CODE = ["next_warmer(days):", "  waiting = []   # a stack", "  for day in days:", "    while waiting and today", "       is warmer than its top:", "      answer[pop] = today", "    push today"];

export default {
  title: "A stack of days that wait",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "today"],
    ["path", "waiting"],
    ["compare", "compared"],
    ["done", "has its answer"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [{ name: "values", label: "Degrees", value: "20 21 18 16 19 23 17 22", size: 26 }],

  setup(params) {
    const v = parseNumbers(params.values, { min: 0, max: 99, limit: 12 });
    if (v.length < 2) throw inputError("Type at least two temperatures from 0 to 99.");
    const n = v.length;
    const answer = new Array(n).fill(null);
    const stack = [];
    let compared = 0;
    const lo = Math.min(...v);
    const hi = Math.max(...v);
    const tall = (x) => 40 + ((x - lo) / Math.max(hi - lo, 1)) * 150;
    const step = Math.min(62, 480 / n);
    const cx = (i) => 40 + (i + 0.5) * step;
    const SX = 640;

    const rec = new Recorder(({ today = null, look = null, arcs = false } = {}) => {
      const scene = [];
      v.forEach((x, i) => {
        const state = i === look ? "compare" : i === today ? "active" : stack.includes(i) ? "path" : answer[i] != null ? "done" : undefined;
        const h = tall(x);
        scene.push({ k: "node", id: `b${i}`, shape: "rect", x: cx(i), y: FLOOR - h / 2, w: step - 12, h, label: x, state });
        scene.push({ k: "text", id: `d${i}`, x: cx(i), y: FLOOR + 18, text: String(i), anchor: "middle", variant: "muted" });
        scene.push({ k: "text", id: `a${i}`, x: cx(i), y: FLOOR + 44, text: answer[i] != null ? `in ${answer[i] - i}` : today == null && arcs ? "never" : "", anchor: "middle", state: "done" });
      });
      if (today != null) scene.push(...pointer("t", "today", cx(today), FLOOR - tall(v[today]) - 4, { state: "active" }));
      scene.push({ k: "path", id: "rack", points: [[SX - 50, 120], [SX - 50, FLOOR + 6], [SX + 50, FLOOR + 6], [SX + 50, 120]], state: "muted", width: 2 });
      scene.push({ k: "text", id: "rackt", x: SX, y: FLOOR + 30, text: "waiting", anchor: "middle", variant: "title", size: 14 });
      stack.forEach((d, k) => scene.push({ k: "node", id: `s${d}`, shape: "rect", x: SX, y: FLOOR - 14 - k * 34, w: 84, h: 28, label: `day ${d}: ${v[d]}`, state: d === look ? "compare" : "path" }));
      return scene;
    });
    const snap = (text, line, o = {}) => rec.snap(text, { line, panels: [{ label: "Comparisons", value: compared }, { label: "Waiting", value: stack.length }], ...o });

    snap("How many days does each day have to wait for a warmer one? Go from left to right. Days without an answer wait on a stack.", 2);
    for (let i = 0; i < n; i++) {
      while (stack.length) {
        const top = stack.at(-1);
        compared++;
        if (v[i] > v[top]) {
          snap(`Day ${i} has ${v[i]} degrees. On top waits day ${top} with ${v[top]}. That is the warmer day it has been waiting for.`, 5, { today: i, look: top });
          stack.pop();
          answer[top] = i;
          snap(`Day ${top} had to wait ${i - top} day${i - top === 1 ? "" : "s"}. Take it off, and look at the next one.`, 6, { today: i });
        } else {
          snap(`Day ${i} has ${v[i]} degrees. On top waits day ${top} with ${v[top]}. Not warmer. All others below are at least as warm, so there is no need to look at them.`, 5, { today: i, look: top });
          break;
        }
      }
      stack.push(i);
      snap(stack.length > 1 ? `Day ${i} has to wait, too. The stack gets colder from the bottom to the top.` : `Nobody else is waiting. Day ${i} waits alone.`, 7, { today: i });
    }
    snap(`Whoever is still waiting never gets an answer. ${compared} comparisons for ${n} days: each day goes onto the stack once, and comes off at most once.`, 7, { arcs: true });
    return { state: { answer }, frames: rec.frames };
  },
};
