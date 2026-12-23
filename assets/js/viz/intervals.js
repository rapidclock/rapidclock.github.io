// Intervals on a time line: sort by start and merge what overlaps, or sweep
// over all starts and ends and count how many are open.
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 430;
const L = 50;
const R = 720;
const LANE = 30;

const CODE = {
  merge: ["merge(intervals):", "  sort by start", "  for each interval:", "    begins before the last", "    one has ended:", "      make the last longer", "    otherwise:", "      it is a new one"],
  sweep: ["most_at_once(intervals):", "  events = all starts (+1)", "         and all ends  (-1)", "  sort them by time", "    (same time: ends first)", "  open = 0", "  for each event:", "    open += its +1 or -1", "    remember the largest"],
};

export default {
  title: "Intervals on a time line",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "looking at"],
    ["done", "result"],
    ["path", "open now"],
    ["muted", "dealt with"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [
    {
      name: "mode",
      label: "Do",
      type: "select",
      value: "merge",
      options: [
        { value: "merge", label: "Merge what overlaps" },
        { value: "sweep", label: "How many at the same time?" },
      ],
    },
    { name: "list", label: "Intervals", value: "9-11, 13-15, 10-12, 14-17, 8-9, 13-14", size: 36 },
  ],

  setup(params) {
    const items = String(params.list ?? "")
      .split(/[,;]+/)
      .map((s) => s.match(/(\d+)\s*[-–]\s*(\d+)/))
      .filter(Boolean)
      .map((m) => ({ a: Number(m[1]), b: Number(m[2]) }))
      .filter((it) => it.a < it.b && it.b <= 200)
      .slice(0, 8);
    if (!items.length) throw inputError("Type intervals such as 9-11, 10-12. The end must be after the start.");
    items.forEach((it, i) => (it.id = i));
    const mode = params.mode === "sweep" ? "sweep" : "merge";
    const lo = Math.min(...items.map((i) => i.a));
    const hi = Math.max(...items.map((i) => i.b));
    const X = (t) => L + ((t - lo) / (hi - lo)) * (R - L);
    let order = [...items];
    const axis = 60 + 8 * LANE;
    const every = Math.max(1, Math.ceil((hi - lo) / 14));

    const rec = new Recorder(({ states = {}, out = [], at = null, count = null, counts = [] } = {}) => {
      const scene = [];
      order.forEach((it, k) => {
        const y = 46 + k * LANE;
        scene.push({ k: "node", id: `i${it.id}`, shape: "rect", x: (X(it.a) + X(it.b)) / 2, y, w: X(it.b) - X(it.a) - 3, h: LANE - 8, label: `${it.a}–${it.b}`, state: states[it.id] });
      });
      scene.push({ k: "path", id: "axis", points: [[L, axis], [R, axis]], state: "muted", width: 2 });
      for (let t = lo; t <= hi; t += every) scene.push({ k: "text", id: `t${t}`, x: X(t), y: axis + 18, text: String(t), anchor: "middle", variant: "muted" });
      out.forEach((o, k) => scene.push({ k: "node", id: `o${k}`, shape: "rect", x: (X(o.a) + X(o.b)) / 2, y: axis + 52, w: X(o.b) - X(o.a) - 3, h: LANE, label: `${o.a}–${o.b}`, state: o.state ?? "done" }));
      counts.forEach((c, k) => {
        const h = c.n * 16;
        if (h) scene.push({ k: "node", id: `c${k}`, shape: "rect", x: (X(c.a) + X(c.b)) / 2, y: axis + 100 - h / 2, w: Math.max(X(c.b) - X(c.a) - 2, 2), h, label: String(c.n), state: c.n === count ? "done" : "path" });
      });
      if (at != null) scene.push({ k: "path", id: "line", points: [[X(at), 26], [X(at), axis + 8]], state: "active", width: 3 });
      return scene;
    });

    if (mode === "merge") {
      const snap = (text, line, o = {}) => rec.snap(text, { code: "merge", line, panels: [{ label: "Result", value: (o.out ?? []).length }], ...o });
      snap("In this order, any interval could touch any other. You would have to compare all pairs.", 1);
      order = [...items].sort((p, q) => p.a - q.a || p.b - q.b);
      snap("Sort by start. Now the next one can only touch the last result. All earlier results have ended for good.", 2);
      const out = [];
      const states = {};
      for (const it of order) {
        const last = out.at(-1);
        const view = () => ({ out: out.map((o) => ({ ...o })), states: { ...states, [it.id]: "active" }, at: it.a });
        if (last && it.a <= last.b) {
          const old = last.b;
          last.b = Math.max(last.b, it.b);
          last.state = "active";
          snap(old < it.b ? `${it.a} is not after ${old}, so they belong together. The result now goes on until ${it.b}.` : `${it.a} is not after ${old}, so they belong together. But the result goes on until ${old} already, and this one ends at ${it.b}. Nothing changes.`, 6, view());
          last.state = "done";
        } else {
          out.push({ a: it.a, b: it.b, state: "active" });
          snap(last ? `${it.a} is after ${last.b}. There is a gap, so this is a new one.` : "The first one is always new.", 8, view());
          out.at(-1).state = "done";
        }
        states[it.id] = "muted";
      }
      snap(`${items.length} intervals became ${out.length}. After sorting, each one was looked at once.`, 8, { out, states });
      return { state: { out: out.map((o) => [o.a, o.b]) }, frames: rec.frames };
    }

    const snap = (text, line, o = {}) => rec.snap(text, { code: "sweep", line, ...o });
    const events = items.flatMap((it) => [{ t: it.a, d: 1, it }, { t: it.b, d: -1, it }]).sort((p, q) => p.t - q.t || p.d - q.d);
    order = [...items].sort((p, q) => p.a - q.a || p.b - q.b);
    snap(`Forget the intervals. Only their ${events.length} ends matter: at a start, one more is open, and at an end, one fewer.`, 3);
    let open = 0;
    let most = 0;
    let since = lo;
    const counts = [];
    const now = {};
    for (const e of events) {
      if (e.t > since) counts.push({ a: since, b: e.t, n: open });
      since = e.t;
      open += e.d;
      now[e.it.id] = e.d > 0 ? "path" : "muted";
      const better = open > most;
      most = Math.max(most, open);
      snap(`At ${e.t}, ${e.it.a}–${e.it.b} ${e.d > 0 ? "begins" : "ends"}. Now ${open} ${open === 1 ? "is" : "are"} open.${better ? " That is the most so far." : ""}`, better ? 9 : 8, { states: { ...now }, at: e.t, counts: counts.map((c) => ({ ...c })), panels: [{ label: "Open now", value: open }, { label: "Most at once", value: most }] });
    }
    snap(`At most ${most} at the same time. So ${most} room${most === 1 ? " is" : "s are"} enough.`, 9, { states: now, counts, count: most, panels: [{ label: "Most at once", value: most }] });
    return { state: { most }, frames: rec.frames };
  },
};
