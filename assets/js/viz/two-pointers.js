// Two pointers. "Pair sum" moves inward from both ends of a sorted array and
// shows, on a grid of every (i, j) pair, which candidates each move rules
// out. "Remove duplicates" shows the slow/fast (write/read) variant.
import { Recorder, cellRow, pointer, parseNumbers, inputError } from "./engine.js";

const W = 720;

function drawPair(s, v) {
  const n = s.a.length;
  const size = n > 9 ? 36 : 42;
  const row = cellRow(s.a, { id: "a", x: 24, y: 128, size, gap: 6, states: v.cells });
  const scene = [...row.prims];
  if (v.L != null && v.L <= v.R) {
    scene.push(...pointer("L", "left", row.cellX(v.L), 128 - size / 2, { state: "active" }));
    scene.push(...pointer("R", "right", row.cellX(v.R), 128 + size / 2 + 14, { below: true, state: "compare" }));
  }
  // Pair grid: row i = left index, column j = right index, only i < j.
  const gx = 452;
  const gy = 58;
  const c = Math.min(30, 240 / n);
  scene.push({ k: "text", id: "gt", x: gx + (c * n) / 2, y: gy - 30, text: "every pair (left, right)", variant: "muted", size: 12 });
  for (let k = 0; k < n; k++) {
    scene.push({ k: "text", id: `gc${k}`, x: gx + k * c + c / 2, y: gy - 10, text: String(k), variant: "muted", size: 10 });
    scene.push({ k: "text", id: `gr${k}`, x: gx - 10, y: gy + k * c + c / 2 + 3, text: String(k), variant: "muted", size: 10 });
  }
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      const key = `${i},${j}`;
      scene.push({ k: "node", id: `p${key}`, shape: "rect", x: gx + j * c + c / 2, y: gy + i * c + c / 2, w: c - 3, h: c - 3, label: "", state: v.grid[key] ?? "path" });
    }
  }
  scene.push({ k: "text", id: "gl", x: gx + (c * n) / 2, y: gy + c * n + 22, text: "blue = still possible, grey = ruled out", variant: "muted", size: 11 });
  return scene;
}

function drawDedupe(s, v) {
  const n = s.a.length;
  const size = n > 10 ? 40 : 46;
  const x = (W - (n * (size + 6) - 6)) / 2;
  const row = cellRow(s.a, { id: "a", x, y: 150, size, gap: 6, states: v.cells });
  const scene = [...row.prims];
  if (v.w != null) scene.push(...pointer("W", "write", row.cellX(Math.min(v.w, n - 1)) + (v.w >= n ? size + 6 : 0), 150 - size / 2, { state: "done" }));
  if (v.r != null && v.r < n) scene.push(...pointer("Rd", "read", row.cellX(v.r), 150 + size / 2 + 14, { below: true, state: "active" }));
  if (v.w != null) scene.push({ k: "text", id: "kept", x: x, y: 70, text: `kept so far: ${v.w}`, anchor: "start", variant: "muted", size: 12 });
  return scene;
}

const CODE = {
  pair: [
    "pair_with_sum(a, target):",
    "  left, right = 0, len(a) - 1",
    "  while left < right:",
    "    s = a[left] + a[right]",
    "    if s == target: return (left, right)",
    "    if s < target: left += 1",
    "    else: right -= 1",
    "  return None",
  ],
  dedupe: [
    "remove_duplicates(a):",
    "  write = 1",
    "  for read in 1 .. len(a) - 1:",
    "    if a[read] != a[write - 1]:",
    "      a[write] = a[read]",
    "      write += 1",
    "  return write  # length kept",
  ],
};

export default {
  title: "Two pointers",
  size: [W, 300],
  legend: [
    ["active", "left / read"],
    ["compare", "right"],
    ["done", "answer / kept"],
    ["path", "pair still possible"],
    ["muted", "ruled out"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Problem",
      type: "select",
      value: "pair",
      options: [
        { value: "pair", label: "Pair with a target sum" },
        { value: "dedupe", label: "Remove duplicates in place" },
      ],
    },
    { name: "values", label: "Sorted values", value: "1, 3, 4, 6, 8, 11, 13, 15", size: 24 },
    { name: "target", label: "Target", type: "number", value: "17" },
  ],
  runLabel: "Run",

  setup(params) {
    const mode = params.mode === "dedupe" ? "dedupe" : "pair";
    let a = parseNumbers(params.values, { limit: 10 });
    if (a.length < 2) throw inputError("Type at least two numbers.");
    const sorted = [...a].sort((x, y) => x - y);
    const wasSorted = sorted.every((x, i) => x === a[i]);
    a = sorted;
    const s = { a };
    const note = wasSorted ? "" : " (Sorted first: both techniques rely on sorted input.)";

    if (mode === "dedupe") {
      if (params.values === "1, 3, 4, 6, 8, 11, 13, 15") s.a = a = [1, 1, 2, 3, 3, 3, 5, 8, 8];
      const v = { cells: {}, w: null, r: null };
      const rec = new Recorder(() => drawDedupe(s, v));
      rec.snap(`Remove duplicates from a sorted array without a second array.${note} One pointer reads every value; the other marks where the next kept value should be written.`, { code: "dedupe", line: 1 });
      v.w = 1;
      v.cells = { 0: "done" };
      rec.snap("The first value is always kept. Writing starts at index 1.", { code: "dedupe", line: 2 });
      for (let r = 1; r < a.length; r++) {
        v.r = r;
        if (a[r] !== a[v.w - 1]) {
          v.cells[r] = "active";
          rec.snap(`a[${r}] = ${a[r]} differs from the last kept value ${a[v.w - 1]}. Keep it.`, { code: "dedupe", line: 4 });
          a[v.w] = a[r];
          delete v.cells[r];
          v.cells[v.w] = "done";
          rec.snap(`Copy it to index ${v.w} and move write forward.`, { code: "dedupe", line: 5, panels: [{ label: "Kept", items: a.slice(0, v.w + 1).map((t) => ({ text: t, state: "done" })) }] });
          v.w += 1;
        } else {
          v.cells[r] = "muted";
          rec.snap(`a[${r}] = ${a[r]} equals the last kept value. Skip it; write stays put.`, { code: "dedupe", line: 4 });
          delete v.cells[r];
        }
      }
      v.r = null;
      for (let k = v.w; k < a.length; k++) v.cells[k] = "muted";
      rec.snap(`Done in one pass and no extra memory. The first ${v.w} cells hold the unique values; whatever is after them is leftover and can be ignored or truncated.`, { code: "dedupe", line: 7 });
      return { state: s, frames: rec.frames };
    }

    const target = parseNumbers(params.target, { limit: 1 })[0];
    if (target == null) throw inputError("Type a target sum.");
    const v = { cells: {}, grid: {}, L: null, R: null };
    const rec = new Recorder(() => drawPair(s, v));
    const n = a.length;
    const total = (n * (n - 1)) / 2;
    let checked = 0;
    const panels = (sum) => [
      { label: "Sum", value: sum ?? "–" },
      { label: "Target", value: target },
      { label: "Pairs checked", value: `${checked} of ${total}` },
    ];
    rec.snap(`Find two values that add up to ${target}.${note} Checking every pair would mean ${total} sums. Two pointers will check at most ${n - 1}.`, { code: "pair", line: 1, panels: panels() });
    v.L = 0;
    v.R = n - 1;
    rec.snap("Start with the smallest value on the left and the largest on the right.", { code: "pair", line: 2, panels: panels() });
    while (v.L < v.R) {
      const sum = a[v.L] + a[v.R];
      checked++;
      v.cells = { [v.L]: "active", [v.R]: "compare" };
      v.grid[`${v.L},${v.R}`] = "active";
      if (sum === target) {
        v.cells = { [v.L]: "done", [v.R]: "done" };
        v.grid[`${v.L},${v.R}`] = "done";
        rec.snap(`${a[v.L]} + ${a[v.R]} = ${sum}. Found it: indexes ${v.L} and ${v.R}, after ${checked} check${checked === 1 ? "" : "s"}.`, { code: "pair", line: 5, panels: panels(sum) });
        return { state: s, frames: rec.frames };
      }
      if (sum < target) {
        rec.snap(`${a[v.L]} + ${a[v.R]} = ${sum}, too small. Even the largest value left can't lift ${a[v.L]} to ${target}, so ${a[v.L]} is useless: its whole row of pairs is ruled out.`, { code: "pair", line: 6, panels: panels(sum) });
        for (let j = v.L + 1; j <= v.R; j++) v.grid[`${v.L},${j}`] = "muted";
        v.L++;
      } else {
        rec.snap(`${a[v.L]} + ${a[v.R]} = ${sum}, too big. Even the smallest value left is too much with ${a[v.R]}, so ${a[v.R]} is useless: its whole column of pairs is ruled out.`, { code: "pair", line: 7, panels: panels(sum) });
        for (let i = v.L; i < v.R; i++) v.grid[`${i},${v.R}`] = "muted";
        v.R--;
      }
      v.cells = { [v.L]: "active", [v.R]: "compare" };
    }
    v.cells = {};
    rec.snap(`The pointers met, and every pair has been ruled out. No two values add up to ${target}. That took ${checked} checks instead of ${total}.`, { code: "pair", line: 8, panels: panels() });
    return { state: s, frames: rec.frames };
  },
};
