// Which order is cheapest? Neighbours are swapped as long as a swap helps, and
// the comparison of two neighbours turns out to be the sorting rule.
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 330;
const L = 30;
const R = 740;
const TINT = ["A", "B", "C", "D", "E", "F"];

export default {
  title: "Swap two neighbours",
  size: [W, H],
  layout: "wide",
  legend: [
    ["compare", "these two"],
    ["path", "better this way round"],
    ["done", "nothing to improve"],
  ],
  code: ["repeat:", "  for neighbours x, y:", "    # x first: y waits", "    x_first = hours(x)·rate(y)", "    # y first: x waits", "    y_first = hours(y)·rate(x)", "    if y_first < x_first:", "      swap them", "until nothing changes"],
  runLabel: "Run",
  fields: [{ name: "jobs", label: "Jobs (hours:euros per hour of waiting)", value: "5:10, 1:1, 2:6, 3:5", size: 24 }],

  setup(params) {
    const jobs = String(params.jobs ?? "")
      .split(/[,;]+/)
      .map((s) => s.match(/(\d+)\s*[:x/]\s*(\d+)/))
      .filter(Boolean)
      .map((m, i) => ({ id: i, name: TINT[i], h: Number(m[1]), r: Number(m[2]) }))
      .filter((j) => j.h >= 1 && j.h <= 12 && j.r <= 99)
      .slice(0, 6);
    if (jobs.length < 2) throw inputError("Type at least two jobs such as 5:10, 1:1. First the hours (up to 12), then the euros per hour.");
    const all = jobs.reduce((s, j) => s + j.h, 0);
    const X = (t) => L + (t * (R - L)) / all;
    const cost = (list) => {
      let clock = 0;
      return list.reduce((s, j) => s + (clock += j.h) * j.r, 0);
    };
    const order = [...jobs];
    let pair = null;
    let mark = "compare";
    let finished = false;
    const rec = new Recorder(() => {
      const scene = [];
      let t = 0;
      order.forEach((j, i) => {
        const w = X(t + j.h) - X(t);
        const st = finished ? "done" : pair !== null && (i === pair || i === pair + 1) ? mark : undefined;
        scene.push({ k: "node", id: `j${j.id}`, shape: "rect", x: X(t) + w / 2, y: 95, w: w - 4, h: 62, label: j.name, sub: undefined, state: st });
        scene.push({ k: "text", id: `h${j.id}`, x: X(t) + w / 2, y: 148, text: `${j.h} h`, anchor: "middle", size: 14 });
        scene.push({ k: "text", id: `r${j.id}`, x: X(t) + w / 2, y: 170, text: `${j.r} €/h`, anchor: "middle", variant: "muted", size: 13 });
        t += j.h;
        scene.push({ k: "text", id: `w${j.id}`, x: X(t) - w / 2, y: 206, text: `${t} · ${j.r} = ${t * j.r}`, anchor: "middle", variant: "mono", size: w < 80 ? 11 : 13 });
      });
      scene.push({ k: "text", id: "lab", x: L, y: 36, text: "one job after the other", anchor: "start", variant: "muted" });
      scene.push({ k: "text", id: "sum", x: L, y: 262, text: `ready at · rate, all together: ${cost(order)} euros`, anchor: "start", variant: "title", size: 17 });
      return scene;
    });
    const start = cost(order);
    const snap = (text, line) => rec.snap(text, { line, panels: [{ label: "Cost", value: cost(order) }, { label: "At first", value: start }] });
    snap("Each customer pays us less for every hour until their job is ready. Below each job: when it is ready, times its rate. What happens if two neighbours change places?", 1);
    let changed = true;
    let checked = 0;
    while (changed && checked < 40) {
      changed = false;
      for (let i = 0; i + 1 < order.length; i++) {
        const [x, y] = [order[i], order[i + 1]];
        pair = i;
        mark = "compare";
        checked++;
        const xFirst = x.h * y.r;
        const yFirst = y.h * x.r;
        const better = yFirst < xFirst;
        snap(`${x.name} before ${y.name}: ${y.name} waits ${x.h} hours for it, ${x.h} · ${y.r} = ${xFirst} euros. The other way round, ${x.name} waits: ${y.h} · ${x.r} = ${yFirst}. ${better ? "So swap them." : xFirst === yFirst ? "It makes no difference." : "So leave them."} Nobody else notices.`, better ? 7 : 4);
        if (better) {
          const before = cost(order);
          [order[i], order[i + 1]] = [y, x];
          mark = "path";
          changed = true;
          snap(`${before} − ${xFirst - yFirst} = ${cost(order)} euros. All jobs before and after these two are ready at the same time as before.`, 8);
        }
      }
    }
    pair = null;
    finished = true;
    snap(`No swap helps any more: ${cost(order)} euros. The jobs now stand by euros per hour of work: ${order.map((j) => `${j.name} ${j.r}/${j.h}`).join(", ")}. The comparison of two neighbours WAS the sorting rule, so next time just sort.`, 9);
    return { state: {}, frames: rec.frames };
  },
};
