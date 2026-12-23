// Greedy choice of meetings by three different rules. Only one of them is
// always right.
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 400;
const L = 50;
const R = 720;
const LANE = 32;

const RULES = {
  end: { name: "ends first", key: (it) => [it.b, it.a], line: "by their end" },
  start: { name: "starts first", key: (it) => [it.a, it.b], line: "by their start" },
  short: { name: "is shortest", key: (it) => [it.b - it.a, it.a], line: "by their length" },
};
const code = (rule) => [`choose(meetings):`, `  sort them ${RULES[rule].line}`, "  for each meeting:", "    if it fits in with", "    all chosen so far:", "      take it, for good", "    otherwise:", "      leave it, for good"];

const clash = (p, q) => p.a < q.b && q.a < p.b;

function bestOf(items) {
  let best = [];
  for (let bits = 1; bits < 1 << items.length; bits++) {
    const some = items.filter((_, i) => (bits >> i) & 1);
    if (some.length > best.length && some.every((p, i) => some.every((q, j) => i === j || !clash(p, q)))) best = some;
  }
  return best;
}

export default {
  title: "As many meetings as possible",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "looking at"],
    ["done", "chosen"],
    ["compare", "in the way"],
    ["muted", "left out"],
  ],
  code: { end: code("end"), start: code("start"), short: code("short") },
  runLabel: "Run",
  fields: [
    {
      name: "rule",
      label: "Always take the one that",
      type: "select",
      value: "end",
      options: [
        { value: "start", label: "starts first" },
        { value: "short", label: "is shortest" },
        { value: "end", label: "ends first" },
      ],
    },
    { name: "list", label: "Meetings", value: "8-17, 9-12, 11-13, 12-15, 14-16, 15-18", size: 36 },
  ],

  setup(params) {
    const items = String(params.list ?? "")
      .split(/[,;]+/)
      .map((s) => s.match(/(\d+)\s*[-–]\s*(\d+)/))
      .filter(Boolean)
      .map((m) => ({ a: Number(m[1]), b: Number(m[2]) }))
      .filter((it) => it.a < it.b && it.b <= 200)
      .slice(0, 8);
    if (!items.length) throw inputError("Type meetings such as 9-11, 10-12. The end must be after the start.");
    items.forEach((it, i) => (it.id = i));
    const rule = RULES[params.rule] ? params.rule : "end";
    const lo = Math.min(...items.map((i) => i.a));
    const hi = Math.max(...items.map((i) => i.b));
    const X = (t) => L + ((t - lo) / (hi - lo)) * (R - L);
    const every = Math.max(1, Math.ceil((hi - lo) / 14));
    const axis = 50 + items.length * LANE;
    let order = [...items];

    const rec = new Recorder(({ states = {}, best = null } = {}) => {
      const scene = [];
      order.forEach((it, k) => {
        scene.push({ k: "node", id: `i${it.id}`, shape: "rect", x: (X(it.a) + X(it.b)) / 2, y: 40 + k * LANE, w: X(it.b) - X(it.a) - 3, h: LANE - 8, label: `${it.a}–${it.b}`, state: states[it.id] });
      });
      scene.push({ k: "path", id: "axis", points: [[L, axis], [R, axis]], state: "muted", width: 2 });
      for (let t = lo; t <= hi; t += every) scene.push({ k: "text", id: `t${t}`, x: X(t), y: axis + 18, text: String(t), anchor: "middle", variant: "muted" });
      if (best) {
        scene.push({ k: "text", id: "bt", x: L, y: axis + 40, text: "one of the best selections", anchor: "start", variant: "muted" });
        best.forEach((it, k) => scene.push({ k: "node", id: `o${k}`, shape: "rect", x: (X(it.a) + X(it.b)) / 2, y: axis + 68, w: X(it.b) - X(it.a) - 3, h: LANE - 8, label: `${it.a}–${it.b}`, state: "path" }));
      }
      return scene;
    });

    const chosen = [];
    const states = {};
    const snap = (text, line, o = {}) => rec.snap(text, { code: rule, line, panels: [{ label: "Chosen", value: chosen.length }], ...o });
    snap("There is one room. As many meetings as possible shall take place in it.", 1);
    const key = RULES[rule].key;
    order = [...items].sort((p, q) => key(p)[0] - key(q)[0] || key(p)[1] - key(q)[1]);
    snap(`Sort them ${RULES[rule].line}. From now on, look at each one once, and never change a decision.`, 2);
    for (const it of order) {
      const blocker = chosen.find((c) => clash(c, it));
      if (blocker) {
        snap(`${it.a}–${it.b} overlaps with ${blocker.a}–${blocker.b}, which is already chosen. Leave it out.`, 8, { states: { ...states, [it.id]: "active", [blocker.id]: "compare" } });
        states[it.id] = "muted";
      } else {
        chosen.push(it);
        states[it.id] = "done";
        snap(`${it.a}–${it.b} fits in. Take it.`, 6, { states: { ...states, [it.id]: "active" } });
      }
    }
    const best = bestOf(items);
    const good = chosen.length === best.length;
    const why = rule === "end" ? "With this rule, that is always so." : good ? "But this rule was only lucky." : rule === "start" ? "One early and long meeting can spoil the whole day." : "A short one can stand in the way of two others.";
    snap(`${chosen.length} meeting${chosen.length === 1 ? "" : "s"}. The best possible is ${best.length}. ${why}`, 1, { states, best: good ? null : best });
    return { state: { chosen: chosen.length, best: best.length }, frames: rec.frames };
  },
};
