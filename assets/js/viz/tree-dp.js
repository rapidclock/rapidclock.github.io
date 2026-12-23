// A party without anybody's boss: two answers for each node of a tree, handed
// up from the leaves. Then the guests are chosen from the top down.
import { Recorder, trimLine, parseNumbers, inputError } from "./engine.js";

const W = 760;
const H = 400;
const NAMES = ["Ada", "Bo", "Cy", "Di", "Ed", "Fay", "Gus"];
const PARENT = [-1, 0, 0, 1, 1, 2, 5];
const POS = [[380, 64], [220, 154], [540, 154], [120, 250], [320, 250], [540, 250], [540, 346]];

export default {
  title: "Invite nobody together with their boss",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "being worked out"],
    ["path", "answers handed up"],
    ["done", "invited"],
    ["muted", "stays at home"],
  ],
  code: ["best(boss):", "  without = 0", "  with = fun of the boss", "  for each direct report:", "    w, m = best(report)", "    without += max(w, m)", "    with += w", "  return without, with", "# then from the top down:", "invite, if it is worth more", "  and the boss is not there"],
  runLabel: "Run",
  fields: [{ name: "fun", label: "Fun: Ada, Bo, Cy, Di, Ed, Fay, Gus", value: "5, 9, 2, 3, 4, 8, 6", size: 22 }],

  setup(params) {
    const fun = parseNumbers(params.fun, { min: 0, max: 50, limit: 7 });
    if (fun.length !== 7) throw inputError("Type seven numbers, one for each person.");
    const kids = NAMES.map((_, i) => PARENT.flatMap((p, k) => (p === i ? [k] : [])));
    const answers = {};
    let states = {};
    let up = {};
    let used = {}; // which of the two answers was the better one
    const rec = new Recorder(() => {
      const scene = [
        { k: "text", id: "key1", x: 24, y: 28, text: "Beside each person, two answers for the whole team:", anchor: "start", variant: "muted", size: 13 },
        { k: "text", id: "key2", x: 24, y: 47, text: "the most fun without them, and with them.", anchor: "start", variant: "muted", size: 13 },
      ];
      PARENT.forEach((p, i) => {
        if (p < 0) return;
        const { x1, y1, x2, y2 } = trimLine(...POS[i], ...POS[p], 27, 27);
        scene.push({ k: "edge", id: `e${i}`, x1, y1, x2, y2, arrow: Boolean(up[i]), state: up[i] ? "path" : undefined });
      });
      NAMES.forEach((name, i) => {
        const [x, y] = POS[i];
        scene.push({ k: "node", id: `n${i}`, x, y, r: 24, label: name, state: states[i] });
        scene.push({ k: "text", id: `f${i}`, x: x - 31, y: y + 5, text: `fun ${fun[i]}`, anchor: "end", variant: "muted", size: 13 });
        if (!answers[i]) return;
        answers[i].forEach((v, k) => scene.push({ k: "node", id: `a${i}-${k}`, shape: "rect", x: x + 50 + k * 38, y: y - 3, w: 34, h: 22, label: String(v), state: used[`${i}-${k}`] }));
      });
      return scene;
    });
    const snap = (text, line) => rec.snap(text, { line });
    snap("Each person answers for their own team, with TWO numbers: the most fun without them, and the most fun with them. The bottom begins, since there is nobody below.", 1);
    const work = (i) => {
      kids[i].forEach(work);
      states = { ...Object.fromEntries(kids[i].map((k) => [k, "path"])), [i]: "active" };
      up = Object.fromEntries(kids[i].map((k) => [k, true]));
      const without = kids[i].reduce((s, k) => s + Math.max(...answers[k]), 0);
      const with_ = fun[i] + kids[i].reduce((s, k) => s + answers[k][0], 0);
      answers[i] = [without, with_];
      if (!kids[i].length) snap(`${NAMES[i]} has nobody below. Without ${NAMES[i]}: 0. With ${NAMES[i]}: ${fun[i]}.`, 3);
      else snap(`Without ${NAMES[i]}, the people below may come or not, whatever is better: ${kids[i].map((k) => `max(${answers[k].join(", ")})`).join(" + ")} = ${without}. With ${NAMES[i]}, they must stay at home: ${[fun[i], ...kids[i].map((k) => answers[k][0])].join(" + ")} = ${with_}.`, 7);
    };
    work(0);
    used = {};
    up = {};
    states = {};
    const best = Math.max(...answers[0]);
    used = { [answers[0][1] > answers[0][0] ? "0-1" : "0-0"]: "done" };
    snap(`${NAMES[0]} answers for everybody: ${answers[0][0]} without, ${answers[0][1]} with. So the best party has ${best} fun. Now go down again and find out who comes.`, 9);
    const guests = [];
    const choose = (i, bossComes) => {
      const comes = !bossComes && answers[i][1] > answers[i][0];
      states[i] = comes ? "done" : "muted";
      used = { [`${i}-${comes ? 1 : 0}`]: "done" };
      if (comes) guests.push(i);
      snap(bossComes ? `The boss of ${NAMES[i]} comes, so ${NAMES[i]} stays at home.` : comes ? `${NAMES[i]}: ${answers[i][1]} with is more than ${answers[i][0]} without. Invited.` : `${NAMES[i]}: ${answers[i][0]} without is at least as much as ${answers[i][1]} with. Not invited.`, 10);
      kids[i].forEach((k) => choose(k, comes));
    };
    choose(0, false);
    used = {};
    const left = [...NAMES.keys()].sort((a, b) => fun[b] - fun[a]);
    const rule = [];
    left.forEach((i) => rule.some((g) => PARENT[g] === i || PARENT[i] === g) || rule.push(i));
    const ruleFun = rule.reduce((s, i) => s + fun[i], 0);
    snap(`${guests.map((i) => NAMES[i]).join(", ") || "Nobody"}: ${best} fun. ${ruleFun < best ? `To invite by “most fun first” would have given ${rule.map((i) => NAMES[i]).join(", ")}, only ${ruleFun}.` : "“Most fun first” gives the same this time. It does not always."}`, 11);
    return { state: {}, frames: rec.frames };
  },
};
