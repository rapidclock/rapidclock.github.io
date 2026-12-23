// Three recorded training runs of the rehearsal model of /ai/capstone/pre-training/,
// written by scripts/make_capstone_data.py: the loss on whole held-out stories, the
// learning rate, which details the model carries through a story, and a story at
// every save point. The dashed green stairs are worked out with a pencil from the grammar:
// the best loss of a model that keeps exactly the details this one keeps.
import { Recorder, plot } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).rehearsal;
const RUNS = [
  ["400", "400 steps"],
  ["400 and on", "400 steps, then on at the last rate"],
  ["3200", "3,200 steps, planned from the start"],
];
const LAST = 3200;
const TOP = 0.6;
const DETAILS = [
  ["animal", "animal", 17, "The animal that finds the thing is now the animal that is thanked."],
  ["thing", "thing", 3, "What is lost is now what is found."],
  ["name", "name", 3, "One child from the first word to the last."],
  ["colour", "colour", 25, "The colour is kept too."],
  ["place", "place", 25, "Even the place is kept."],
];
const SAVES = Object.fromEntries(DATA.levels.slice(1).map(([name, value], i) => [name, DATA.levels[i][1] - value]));
const NOTHING = DATA.levels[0][1];
// the best loss for a model that keeps exactly these details (kept: in at least 90% of its stories)
const pencil = (row) => NOTHING - DETAILS.reduce((sum, [name]) => sum + (row.carried[name] >= 90 ? SAVES[name] : 0), 0);
const steps = (n) => n.toLocaleString("en-US");

export default {
  title: "Watch a small model learn",
  size: [760, 400],
  layout: "wide",
  legend: [["path", "loss on stories it never saw"], ["done", "a detail it keeps, and the best loss with the details kept so far"], ["compare", "learning rate"], ["muted", "the other runs"]],
  fields: [{ name: "run", label: "Run", type: "select", value: "400", options: RUNS.map(([value, text]) => ({ value, label: text })) }],
  runLabel: "Train",
  setup(params) {
    const key = DATA.runs[params.run] ? params.run : "400";
    const log = DATA.runs[key];
    const P = plot({ id: "loss", x: 52, y: 26, w: 380, h: 214, xDomain: [0, LAST], yDomain: [0.24, TOP], xTicks: [0, 800, 1600, 2400, 3200], yTicks: [0.3, 0.4, 0.5, 0.6], yLabel: "loss", format: (v) => (v > 5 ? String(v) : v.toFixed(1)) });
    const R = plot({ id: "rate", x: 52, y: 296, w: 380, h: 60, xDomain: [0, LAST], yDomain: [0, 0.01], xTicks: [0, 800, 1600, 2400, 3200], yTicks: [0, 0.01], xLabel: "step", yLabel: "learning rate", format: (v) => String(v) });
    const others = RUNS.filter(([k]) => k !== key).map(([k]) => DATA.runs[k]);
    const line = (rows, plotted) => rows.map((r) => [plotted.sx(r.step), plotted.sy(Math.min(TOP, r.whole))]);
    const rec = new Recorder(({ at }) => {
      const out = [...P.prims, ...R.prims];
      [[NOTHING, "keeps nothing"], [DATA.floor, "keeps everything"]].forEach(([value, text], i) => {
        out.push({ k: "path", id: `lv${i}`, points: [[P.sx(0), P.sy(value)], [P.sx(LAST), P.sy(value)]], dashed: true, state: "muted", width: 1 });
        out.push(label(`lt${i}`, P.sx(LAST) + 6, P.sy(value) + 4, `${text} ${value.toFixed(2)}`, { anchor: "start", size: 11, variant: "muted" }));
      });
      others.forEach((o, i) => out.push({ k: "path", id: `o${i}`, points: line(o, P), state: "muted", width: 1.2, opacity: 0.55 }));
      const seen = log.slice(0, at + 1);
      const stairs = [];
      seen.forEach((r, i) => {
        if (i > 0) stairs.push([P.sx(r.step), P.sy(pencil(seen[i - 1]))]);
        stairs.push([P.sx(r.step), P.sy(pencil(r))]);
      });
      if (seen.length > 1) out.push({ k: "path", id: "pencil", points: stairs, dashed: true, state: "done", width: 1.5 });
      if (seen.length > 1) out.push({ k: "path", id: "curve", points: line(seen, P), state: "path", width: 2.5 });
      if (seen.length > 1) out.push({ k: "path", id: "lr", points: seen.map((r) => [R.sx(r.step), R.sy(r.rate)]), state: "compare", width: 2 });
      const now = log[at];
      out.push({ k: "dot", id: "now", x: P.sx(now.step), y: P.sy(Math.min(TOP, now.whole)), r: 6, state: "active" });
      out.push({ k: "dot", id: "lrnow", x: R.sx(now.step), y: R.sy(now.rate), r: 5, state: "compare" });
      out.push(label("c-t", 566, 84, "Details it keeps through a story", { anchor: "start", size: 13 }));
      out.push(label("c-s", 566, 102, "share of 120 stories written now", { anchor: "start", size: 11, variant: "muted" }));
      DETAILS.forEach(([name, text, chance], i) => {
        const y = 122 + i * 34;
        const value = now.carried[name];
        out.push(label(`d-l${i}`, 566, y + 14, text, { anchor: "start", size: 12 }));
        out.push({ k: "box", id: `d-bg${i}`, x: 622, y, w: 92, h: 18, state: "ghost" });
        if (value > 0) out.push({ k: "box", id: `d-b${i}`, x: 622, y, w: Math.max(2, 0.92 * value), h: 18, state: value >= 90 ? "done" : "path" });
        out.push({ k: "edge", id: `d-c${i}`, x1: 622 + 0.92 * chance, y1: y - 3, x2: 622 + 0.92 * chance, y2: y + 21, state: "muted" });
        out.push(label(`d-v${i}`, 720, y + 14, `${value}%`, { anchor: "start", size: 12, variant: "mono" }));
      });
      out.push(label("d-n", 566, 306, "tick: what guessing would score", { anchor: "start", size: 11, variant: "muted" }));
      return out;
    });
    const reached = {};
    DETAILS.forEach(([name]) => { reached[name] = log.findIndex((r) => r.carried[name] >= 90); });
    let flat = false;
    log.forEach((r, i) => {
      const notes = [];
      if (i === 0) notes.push(`A model that knows nothing would score ${DATA.ceiling}. After ${r.step} steps it has the words and the grammar, and carries nothing from one sentence to the next.`);
      DETAILS.forEach(([name, , , text]) => { if (reached[name] === i && i > 0) notes.push(text); });
      if (!notes.length && i === log.length - 1) {
        const kept = DETAILS.filter(([name]) => reached[name] >= 0).length;
        notes.push(kept < 2 ? "The run is over. The stories are fluent, and nobody in them is the same person twice." : kept < 5 ? "The run is over, and the place still changes." : "The run is over.");
      } else if (!notes.length && i > 2 && Math.abs(r.whole - log[i - 2].whole) < 0.004 && r.whole > DATA.floor + 0.007) {
        if (!flat) notes.push("A plateau. The curve alone does not say whether the model is finished or about to learn the next detail.");
        flat = true;
      } else {
        flat = false;
      }
      rec.snap(`Step ${steps(r.step)}. It writes: “${r.sample}” ${notes.join(" ")}`.trim(), {
        at: i,
        panels: [
          { label: "loss on whole stories", value: r.whole.toFixed(3) },
          { label: "by pencil, with the details it keeps", value: pencil(r).toFixed(3), state: "done" },
          { label: "loss the loop prints", value: r["held-out"].toFixed(3) },
          { label: "learning rate", value: String(r.rate) },
        ],
      });
    });
    return { frames: rec.frames };
  },
};
