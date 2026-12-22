// Non-maximum suppression, step by step, on two people standing side by side.
import { Recorder } from "./engine.js";
import { fmt, label, num } from "./ml-common.js";

const S = 4.4;
const X = 20;
const Y = 30;
function iou(a, b) {
  const w = Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0]));
  const h = Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));
  const area = (r) => (r[2] - r[0]) * (r[3] - r[1]);
  return (w * h) / (area(a) + area(b) - w * h);
}
const people = (d) => [[8, 6, 34, 72], [8 + d, 8, 34 + d, 74]];
const boxesFor = (d) => [
  { name: "A", of: "left person", box: [8, 5, 35, 71], p: 0.95 },
  { name: "B", of: "right person", box: [9 + d, 8, 35 + d, 75], p: 0.9 },
  { name: "C", of: "left person", box: [6, 9, 32, 76], p: 0.78 },
  { name: "D", of: "the dog", box: [76, 52, 98, 75], p: 0.7 },
  { name: "E", of: "right person", box: [6 + d, 4, 33 + d, 71], p: 0.6 },
];

export default {
  title: "Deleting duplicate boxes",
  size: [760, 390],
  layout: "wide",
  legend: [["active", "just kept"], ["done", "kept earlier"], ["warn", "deleted now"], ["ghost", "deleted"]],
  fields: [
    { name: "distance", label: "Distance between the people", type: "range", min: 2, max: 36, step: 1, value: 22, live: true },
    { name: "limit", label: "Limit", type: "range", min: 0.2, max: 0.95, step: 0.05, value: 0.5, live: true, format: (v) => fmt(Number(v)) },
  ],
  setup(params) {
    const d = num(params.distance, 22, 2, 36);
    const limit = num(params.limit, 0.5, 0.05, 0.99);
    const truth = people(d);
    const B = boxesFor(d);
    const state = Object.fromEntries(B.map((b) => [b.name, null]));
    const why = {};
    const figure = (id, [l, t, r, b]) => {
      const cx = X + ((l + r) / 2) * S;
      const w = (r - l) * S;
      return [
        { k: "dot", id: `${id}-head`, x: cx, y: Y + (t + 8) * S, r: 24, state: "muted" },
        { k: "path", id: `${id}-body`, points: [[cx - w * 0.36, Y + 24 * S], [cx + w * 0.36, Y + 24 * S], [cx + w * 0.26, Y + b * S - 8], [cx - w * 0.26, Y + b * S - 8]], closed: true, fill: true, state: "muted" },
      ];
    };
    const rec = new Recorder(() => {
      const out = [...figure("p1", truth[0]), ...figure("p2", truth[1])];
      out.push({ k: "path", id: "dog", points: [[78, 58], [83, 58], [85, 62], [94, 62], [97, 58], [96, 74], [92, 74], [92, 68], [84, 68], [84, 74], [80, 74], [80, 64]].map(([x, y]) => [X + x * S, Y + y * S]), closed: true, fill: true, state: "muted" });
      B.forEach(({ name, box: [l, t, r, b], p }, i) => {
        const s = state[name];
        out.push({ k: "path", id: `b${name}`, points: [[l, t], [r, t], [r, b], [l, b]].map(([x, y]) => [X + x * S, Y + y * S]), closed: true, state: s === "ghost" ? "muted" : s, width: s === "active" ? 4 : 2, dashed: s === "ghost" || s === "warn", opacity: s === "ghost" ? 0.25 : 1 });
        out.push(label(`t${name}`, X + r * S - 10, Y + b * S - 10, name, { state: s === "ghost" ? null : s, variant: "mono" }));
        const y = 74 + i * 52;
        out.push({ k: "node", id: `n${name}`, shape: "rect", x: 520, y, w: 40, h: 36, label: name, state: s });
        out.push(label(`c${name}`, 552, y - 8, `confidence ${fmt(p)}, on ${B[i].of}`, { anchor: "start", size: 12, variant: s === "ghost" ? "muted" : null }));
        if (why[name]) out.push(label(`w${name}`, 552, y + 9, why[name], { anchor: "start", size: 12, variant: "muted" }));
      });
      out.push(label("lt", 500, 34, "The list, most confident first", { anchor: "start" }));
      return out;
    });
    const panels = () => [{ label: "kept", value: Object.values(state).filter((s) => s === "done" || s === "active").length }, { label: "right answer", value: 3 }];
    rec.snap(`Five boxes for three things. The two people themselves overlap by ${fmt(iou(...truth))}. A box is deleted when it overlaps a kept box by ${fmt(limit)} or more.`, { panels: panels() });
    for (const b of B) {
      if (state[b.name]) continue;
      for (const k in state) if (state[k] === "active") state[k] = "done";
      state[b.name] = "active";
      why[b.name] = "kept";
      const hit = [];
      const near = [];
      for (const o of B) {
        if (state[o.name]) continue;
        const v = iou(b.box, o.box);
        if (v >= limit) {
          hit.push([o, v]);
          state[o.name] = "warn";
          why[o.name] = `deleted: overlaps ${b.name} by ${fmt(v)}`;
        } else if (v > 0) near.push(`${o.name} by only ${fmt(v)}`);
      }
      const alive = (of) => B.some((x) => x.of === of && state[x.name] !== "warn" && state[x.name] !== "ghost");
      const wrong = hit.filter(([o]) => o.of !== b.of);
      rec.snap(`${b.name} is the most confident box left, so it stays. ${hit.length ? hit.map(([o, v]) => `${o.name} overlaps it by ${fmt(v)} and goes.`).join(" ") : near.length ? `It overlaps ${near.join(", ")}, so nothing goes.` : "Nothing left overlaps it."}${wrong.length ? ` ${wrong.map(([o]) => o.name).join(" and ")} ${wrong.length > 1 ? "were" : "was"} on the ${wrong[0][0].of}. ${alive(wrong[0][0].of) ? "Luckily another box still covers them." : "Nobody is left to report them."}` : ""}`, { panels: panels() });
      hit.forEach(([o]) => (state[o.name] = "ghost"));
    }
    for (const k in state) if (state[k] === "active") state[k] = "done";
    const kept = B.filter((b) => state[b.name] === "done");
    const seen = new Set(kept.map((b) => b.of));
    rec.snap(`${kept.length} boxes left. ${seen.size < 3 ? "One person is missing: to this rule, a neighbour looks like a duplicate." : kept.length > 3 ? "Everything was found, and something was found twice." : "One box for each thing."}`, { panels: panels() });
    return { frames: rec.frames };
  },
};
