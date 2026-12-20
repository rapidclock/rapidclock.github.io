// A map -> filter -> take pipeline, run eagerly (a full list after every
// stage) or lazily (one item at a time, stopping as soon as take is satisfied).
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 720;
const H = 360;
const ROWS = [
  { y: 60, label: "source" },
  { y: 145, label: "map x → x²" },
  { y: 230, label: "filter even" },
  { y: 315, label: "take" },
];
const LEFT = 150;

function cx(i, n) {
  const step = Math.min(56, (W - LEFT - 30) / Math.max(n, 1));
  return LEFT + step * i + step / 2;
}

// items: [{ id, row, col, label, state }]
function draw(n, items, v) {
  const scene = [];
  ROWS.forEach((r, k) => {
    scene.push({ k: "text", id: `row${k}`, x: LEFT - 16, y: r.y, text: r.label, variant: "muted", anchor: "end", size: 14 });
  });
  for (const it of items) {
    scene.push({ k: "node", id: it.id, shape: "rect", x: cx(it.col, n), y: ROWS[it.row].y, w: 40, h: 36, label: String(it.label), state: it.state });
  }
  if (v.stop) scene.push({ k: "text", id: "stop", x: W - 20, y: ROWS[3].y, text: v.stop, variant: "pointer", anchor: "end", state: "done" });
  return scene;
}

export default {
  title: "Lazy and eager pipelines",
  size: [W, H],
  legend: [
    ["active", "being computed"],
    ["done", "result"],
    ["muted", "filtered out"],
    ["ghost", "never computed"],
  ],
  code: {
    eager: ["sq = list(map(square, src))", "ev = list(filter(even, sq))", "out = ev[:n]"],
    lazy: ["sq = map(square, src)", "ev = filter(even, sq)", "out = list(islice(ev, n))"],
  },
  fields: [
    {
      name: "mode",
      label: "Evaluation",
      type: "select",
      value: "lazy",
      options: [
        { value: "lazy", label: "Lazy (generators, iterators)" },
        { value: "eager", label: "Eager (build a list at each step)" },
      ],
    },
    { name: "values", label: "Source", value: "1, 2, 3, 4, 5, 6, 7, 8, 9, 10", size: 26 },
    { name: "take", label: "Take", type: "number", value: "2", size: 3 },
  ],
  runLabel: "Run",

  setup(params) {
    const src = parseNumbers(params.values, { min: -99, max: 99, limit: 10 });
    if (!src.length) throw inputError("Type a few numbers.");
    const take = Math.max(1, Math.min(10, Math.round(Number(params.take) || 2)));
    const n = src.length;
    const lazy = params.mode !== "eager";
    const code = lazy ? "lazy" : "eager";
    const items = src.map((x, i) => ({ id: `s${i}`, row: 0, col: i, label: x, state: undefined }));
    const v = {};
    const rec = new Recorder(() => draw(n, items, v));
    let calls = 0;
    let stored = 0;
    const panels = () => [
      { label: "Function calls", value: calls },
      { label: "Values held at once", value: stored },
    ];
    const result = [];

    if (!lazy) {
      rec.snap(`Eager: each step runs over the whole input and builds a complete list before the next step starts.`, { code, line: 1, panels: panels() });
      const squares = [];
      src.forEach((x, i) => {
        calls++;
        squares.push({ i, y: x * x });
        items.push({ id: `m${i}`, row: 1, col: i, label: x * x, state: "active" });
      });
      stored = squares.length;
      rec.snap(`map: ${n} calls, and a new list of ${n} squares now exists in memory.`, { code, line: 1, panels: panels() });
      items.forEach((it) => it.row === 1 && (it.state = undefined));
      const evens = [];
      for (const s of squares) {
        calls++;
        if (s.y % 2 === 0) {
          evens.push(s);
          items.push({ id: `f${s.i}`, row: 2, col: s.i, label: s.y, state: "active" });
        } else {
          items.find((it) => it.id === `m${s.i}`).state = "muted";
        }
      }
      stored = squares.length + evens.length;
      rec.snap(`filter: ${n} more calls. Another list, of ${evens.length}, while the squares list is still alive.`, { code, line: 2, panels: panels() });
      items.forEach((it) => it.row === 2 && (it.state = undefined));
      evens.slice(0, take).forEach((s, k) => {
        result.push(s.y);
        items.push({ id: `r${s.i}`, row: 3, col: k, label: s.y, state: "done" });
      });
      rec.snap(`take ${take}: keep the first ${Math.min(take, evens.length)}. Everything computed for the other items was wasted: ${calls} calls to produce ${result.length} result${result.length === 1 ? "" : "s"}.`, { code, line: 3, panels: panels() });
      return { frames: rec.frames };
    }

    rec.snap(`Lazy: nothing runs yet. The pipeline is a recipe. Asking take for a value pulls one item through every step, then the next.`, { code, line: 3, panels: panels() });
    for (let i = 0; i < n && result.length < take; i++) {
      const it = items[i];
      it.state = "active";
      rec.snap(`take asks for a value. filter asks map, map pulls ${src[i]} from the source.`, { code, line: 3, panels: panels() });
      calls++;
      it.row = 1;
      it.label = src[i] * src[i];
      stored = 1;
      rec.snap(`map: ${src[i]}² = ${it.label}. Only this one value is in flight.`, { code, line: 1, panels: panels() });
      calls++;
      if (it.label % 2 !== 0) {
        it.row = 2;
        it.state = "muted";
        rec.snap(`filter: ${it.label} is odd, so it's dropped. filter pulls the next item.`, { code, line: 2, panels: panels() });
        continue;
      }
      it.row = 2;
      rec.snap(`filter: ${it.label} is even, pass it on.`, { code, line: 2, panels: panels() });
      it.row = 3;
      it.col = result.length;
      it.state = "done";
      result.push(it.label);
      stored = 0;
      rec.snap(`take receives ${it.label} (${result.length} of ${take}).`, { code, line: 3, panels: panels() });
    }
    for (let i = 0; i < n; i++) if (items[i].row === 0) items[i].state = "ghost";
    const untouched = items.filter((it) => it.row === 0).length;
    v.stop = result.length >= take ? "done: stop pulling" : "source exhausted";
    rec.snap(
      untouched
        ? `take has ${take} values, so it stops asking. The other ${untouched} source item${untouched === 1 ? " was" : "s were"} never touched: ${calls} calls in total, and at most one value in flight at a time.`
        : `The source ran out after ${calls} calls, with ${result.length} result${result.length === 1 ? "" : "s"}. Lazy evaluation never holds more than one value in flight.`,
      { code, line: 3, panels: panels() },
    );
    return { frames: rec.frames };
  },
};
