// The exchange argument, played through: any best plan is turned into the
// greedy plan, one swap at a time, and never gets worse.
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 300;
const L = 100;
const R = 740;

const clash = (p, q) => p.a < q.b && q.a < p.b;
const show = (m) => `${m.a}-${m.b}`;
const same = (p, q) => p && q && p.a === q.a && p.b === q.b;

const parse = (text) =>
  String(text ?? "")
    .split(/[,;]+/)
    .map((s) => s.match(/(\d+)\s*[-–]\s*(\d+)/))
    .filter(Boolean)
    .map((m) => ({ a: Number(m[1]), b: Number(m[2]) }))
    .filter((m) => m.b > m.a && m.b <= 24)
    .slice(0, 10);

export default {
  title: "Turn any best plan into the greedy one",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "being compared"],
    ["path", "the greedy plan"],
    ["done", "already the same"],
    ["new", "just swapped in"],
  ],
  code: ["greedy: ends first", "other: ANY best plan", "for each position:", "  same meeting? go on", "  otherwise swap:", "    greedy's one ends", "    no later, so the rest", "    of the plan still fits", "both plans are the same,", "so greedy is as good"],
  runLabel: "Run",
  fields: [
    { name: "greedy", label: "Meetings", value: "8-11, 9-12, 11-14, 12-15, 13-16, 15-18, 16-19", size: 42 },
    { name: "plan", label: "Somebody's plan", value: "9-12, 13-16, 16-19", size: 20 },
  ],

  setup(params) {
    const list = parse(params.greedy);
    const plan = parse(params.plan).sort((p, q) => p.a - q.a);
    if (!list.length || !plan.length) throw inputError("Type meetings such as 8-11, 9-12.");
    if (!plan.every((m) => list.some((o) => same(m, o)))) throw inputError("The plan may only use meetings from the list.");
    if (plan.some((m, i) => i && clash(plan[i - 1], m))) throw inputError("Two meetings in this plan clash.");
    const greedy = [];
    [...list].sort((p, q) => p.b - q.b || p.a - q.a).forEach((m) => {
      if (!greedy.length || m.a >= greedy.at(-1).b) greedy.push(m);
    });
    const lo = Math.min(...list.map((m) => m.a));
    const hi = Math.max(...list.map((m) => m.b));
    const X = (t) => L + ((t - lo) * (R - L)) / (hi - lo);
    const now = plan.map((m, i) => ({ ...m, id: i }));
    let at = -1;
    let fresh = -1;
    let line = null;
    const rec = new Recorder(() => {
      const scene = [];
      for (let t = lo; t <= hi; t++) scene.push({ k: "text", id: `t${t}`, x: X(t), y: 26, text: String(t), anchor: "middle", variant: "muted", size: 13 });
      scene.push({ k: "text", id: "gl", x: L - 12, y: 85, text: "greedy", anchor: "end" });
      scene.push({ k: "text", id: "pl", x: L - 12, y: 195, text: "the other", anchor: "end" });
      const bar = (id, m, y, state) => scene.push({ k: "node", id, shape: "rect", x: (X(m.a) + X(m.b)) / 2, y, w: X(m.b) - X(m.a) - 4, h: 44, label: show(m), state });
      greedy.forEach((m, i) => bar(`g${i}`, m, 80, i === at ? "path" : i < at ? "done" : undefined));
      now.forEach((m, i) => bar(`p${m.id}`, m, 190, i === fresh ? "new" : i < at ? "done" : i === at ? "active" : undefined));
      if (line !== null) scene.push({ k: "edge", id: "end", x1: X(line), y1: 44, x2: X(line), y2: 240, dashed: true, state: "path" });
      return scene;
    });
    const snap = (text, l) => rec.snap(text, { line: l, panels: [{ label: "Greedy", value: greedy.length }, { label: "The other plan", value: now.length }] });
    snap(`Above: what greedy takes. Below: a plan from somebody else, with ${plan.length} meetings. ${plan.length < greedy.length ? "It is not even a best one, but let us see." : "Is it any better than greedy? Compare from left to right."}`, 2);
    for (let i = 0; i < Math.min(now.length, greedy.length); i++) {
      at = i;
      fresh = -1;
      line = greedy[i].b;
      if (same(now[i], greedy[i])) {
        snap(`Position ${i + 1}: the same meeting. Go on.`, 4);
        continue;
      }
      snap(`Position ${i + 1}: greedy has ${show(greedy[i])}, the other plan ${show(now[i])}. Greedy took the one that ends FIRST among all that were still possible. So it ends no later: ${greedy[i].b} against ${now[i].b}.`, 6);
      Object.assign(now[i], greedy[i]);
      fresh = i;
      snap(`So swap it in. ${now[i + 1] ? `The next one begins at ${now[i + 1].a}, so it still fits` : "Nothing comes after it"}, and the plan has as many meetings as before.`, 8);
    }
    at = greedy.length;
    fresh = -1;
    line = null;
    snap(now.length < greedy.length ? `Now the other plan is the beginning of the greedy one, and greedy has ${greedy.length - now.length} more.` : "The other plan has become the greedy plan, and never lost a meeting on the way. Could it have one more at the end? No: greedy only stops when nothing fits any more. So no plan is better than greedy.", 10);
    return { state: {}, frames: rec.frames };
  },
};
