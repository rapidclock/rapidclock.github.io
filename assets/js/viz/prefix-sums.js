// Running sums: build them once, then answer any range with one subtraction.
// Second mode: add to whole ranges by writing down only where it starts and ends.
import { Recorder, cellRow, parseNumbers, inputError } from "./engine.js";

const W = 760;
const H = 330;
const Y1 = 96;
const Y2 = 210;

const CODE = {
  sum: ["build(values):", "  sums = [0]", "  for value in values:", "    sums.append(last + value)", "# and then, any time:", "between(start, end):", "  return sums[end]", "       - sums[start]"],
  add: ["add(start, end, amount):", "  steps[start] += amount", "  steps[end]   -= amount", "# once, at the end:", "result():", "  add the steps up,", "  from left to right"],
};

export default {
  title: "Running sums",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "being written"],
    ["path", "asked for"],
    ["compare", "subtracted"],
    ["done", "read"],
  ],
  code: CODE,
  runLabel: "Build",
  fields: [
    { name: "values", label: "Values", value: "3 1 4 1 5 9 2 6", size: 22 },
    { name: "start", label: "From place", type: "number", value: 2, size: 4, keep: true },
    { name: "end", label: "Up to, without", type: "number", value: 6, size: 4, keep: true },
    { name: "amount", label: "Amount", type: "number", value: 2, size: 4, keep: true },
  ],
  actions: [
    { id: "ask", label: "Sum of this range", primary: true },
    { id: "add", label: "Add amount to this range" },
  ],

  setup(params) {
    const values = parseNumbers(params.values, { limit: 11 });
    if (!values.length) throw inputError("Type a few numbers.");
    const state = { values, sums: [0], size: Math.min(46, Math.floor((W - 90) / (values.length + 1)) - 8) };
    values.forEach((v) => state.sums.push(state.sums.at(-1) + v));
    const rec = new Recorder((v) => draw(state, v));
    const panels = (n) => [{ label: "Additions", value: n }];
    rec.snap(`${values.length} values. Below, there is one more place, because the sum of nothing counts as well: it is 0.`, { code: "sum", line: 2, built: 0, panels: panels(0) });
    values.forEach((v, i) =>
      rec.snap(`The first ${i + 1} value${i ? "s" : ""} add up to ${state.sums[i]} + ${v} = ${state.sums[i + 1]}.`, { code: "sum", line: 4, built: i + 1, top: { [i]: "done" }, low: { [i]: "done", [i + 1]: "active" }, panels: panels(i + 1) }),
    );
    rec.snap("All running sums are there. From now on, any range takes a single subtraction.", { code: "sum", line: 6, built: values.length, panels: panels(values.length) });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    const n = state.values.length;
    const a = Math.round(Number(params.start));
    const b = Math.round(Number(params.end));
    if (!(a >= 0 && b <= n && a < b)) throw inputError(`The start must be from 0 on, and the end after it, up to ${n}.`);
    const rec = new Recorder((v) => draw(state, v));
    const range = Object.fromEntries(Array.from({ length: b - a }, (_, k) => [a + k, "path"]));
    if (id === "ask") {
      const { sums } = state;
      rec.snap(`What do places ${a} to ${b - 1} add up to? One by one, that would be ${b - a} values.`, { code: "sum", line: 6, built: n, top: range });
      rec.snap(`The first ${b} values add up to ${sums[b]}. That is too much: it also has everything in front of place ${a}.`, { code: "sum", line: 7, built: n, top: { ...range, ...Object.fromEntries(Array.from({ length: a }, (_, k) => [k, "compare"])) }, low: { [b]: "path" } });
      rec.snap(`In front of place ${a}, there is ${sums[a]}. So take that away: ${sums[b]} − ${sums[a]} = ${sums[b] - sums[a]}.`, { code: "sum", line: 8, built: n, top: range, low: { [b]: "path", [a]: "compare" }, answer: `${sums[b]} − ${sums[a]} = ${sums[b] - sums[a]}` });
      return rec.frames;
    }
    const amount = Math.round(Number(params.amount));
    if (!Number.isFinite(amount) || !amount) throw inputError("Type an amount that is not 0.");
    const steps = new Array(n + 1).fill(0);
    const line = [...state.values];
    rec.snap(`Add ${amount} to every place from ${a} to ${b - 1}. One by one, that would be ${b - a} changes. Below, write down only where it starts and where it ends.`, { code: "add", line: 1, steps, top: range, title: "steps" });
    steps[a] += amount;
    rec.snap(`At place ${a}: from here on, ${amount} more.`, { code: "add", line: 2, steps: [...steps], top: range, low: { [a]: "active" }, title: "steps" });
    steps[b] -= amount;
    rec.snap(`At place ${b}: from here on, no longer. Two changes, however long the range is.`, { code: "add", line: 3, steps: [...steps], top: range, low: { [b]: "active" }, title: "steps" });
    let run = 0;
    for (let i = 0; i < n; i++) {
      run += steps[i];
      line[i] += run;
      if (i === a || i === b || i === n - 1 || i === 0) rec.snap(`Now go through once and add up the steps. At place ${i}, the sum is ${run}${run ? `, so the value becomes ${line[i]}` : ", so nothing changes"}.`, { code: "add", line: 7, steps: [...steps], values: [...line], top: { [i]: "active" }, low: { [i]: "done" }, title: "steps" });
    }
    state.values = line;
    state.sums = [0];
    line.forEach((v) => state.sums.push(state.sums.at(-1) + v));
    rec.snap("The values have changed, so the running sums have to be built again. That is the weak point: many changes and many questions, all mixed, need a Fenwick tree.", { code: "add", line: 7, built: n });
    return rec.frames;
  },
};

function draw(state, { built = 0, top = {}, low = {}, steps = null, values = state.values, title = "running sums", answer = "" } = {}) {
  const { size } = state;
  const gap = 8;
  const n = state.values.length;
  const x = (W - (n + 1) * (size + gap)) / 2;
  const scene = [];
  scene.push({ k: "text", id: "t1", x: x, y: Y1 - size / 2 - 14, text: "values", anchor: "start", variant: "muted" });
  scene.push(...cellRow(values, { id: "v", x: x + (size + gap) / 2, y: Y1, size, gap, states: top }).prims);
  scene.push({ k: "text", id: "t2", x: x, y: Y2 - size / 2 - 14, text: title, anchor: "start", variant: "muted" });
  const row = steps ?? state.sums.map((s, i) => (i <= built ? s : ""));
  scene.push(...cellRow(row, { id: "s", x, y: Y2, size, gap, states: low }).prims);
  if (answer) scene.push({ k: "text", id: "ans", x: W / 2, y: H - 34, text: answer, anchor: "middle", variant: "title", size: 20 });
  return scene;
}
