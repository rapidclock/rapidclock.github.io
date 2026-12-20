// Sliding window over an array or a string. The window is a box around a
// run of cells; it slides (fixed size) or stretches and shrinks (variable).
import { Recorder, cellRow, parseNumbers, inputError } from "./engine.js";

const W = 720;
const Y = 140;

function draw(s, v) {
  const n = s.items.length;
  const size = n > 11 ? 42 : 48;
  const gap = 6;
  const x0 = (W - (n * (size + gap) - gap)) / 2;
  const row = cellRow(s.items, { id: "c", x: x0, y: Y, size, gap, states: v.cells || {} });
  const scene = [];
  const span = (l, r) => ({ x: row.cellX(l) - size / 2 - 7, w: row.cellX(r) - row.cellX(l) + size + 14 });
  if (v.best) {
    const b = span(v.best[0], v.best[1]);
    scene.push({ k: "box", id: "best", x: b.x, y: Y - size / 2 - 52, w: b.w, h: 8, state: "done", label: v.bestLabel });
  }
  if (v.L != null && v.R != null && v.R >= v.L) {
    const b = span(v.L, v.R);
    scene.push({ k: "box", id: "win", x: b.x, y: Y - size / 2 - 8, w: b.w, h: size + 16, state: "active", label: v.winLabel });
  } else if (v.L != null) {
    // Empty window: a thin marker where it would start.
    const b = span(Math.min(v.L, n - 1), Math.min(v.L, n - 1));
    scene.push({ k: "box", id: "win", x: b.x, y: Y - size / 2 - 8, w: 6, h: size + 16, state: "active", label: v.winLabel });
  }
  scene.push(...row.prims);
  return scene;
}

const CODE = {
  fixed: [
    "max_window_sum(a, k):",
    "  s = sum(a[0:k]); best = s",
    "  for right in k .. n-1:",
    "    s += a[right] - a[right - k]",
    "    best = max(best, s)",
    "  return best",
  ],
  atleast: [
    "shortest_at_least(a, target):",
    "  left = 0; s = 0; best = inf",
    "  for right in 0 .. n-1:",
    "    s += a[right]          # grow",
    "    while s >= target:",
    "      best = min(best, right - left + 1)",
    "      s -= a[left]; left += 1  # shrink",
    "  return best",
  ],
  unique: [
    "longest_unique(text):",
    "  left = 0; last = {}; best = 0",
    "  for right, ch in enumerate(text):",
    "    if last.get(ch, -1) >= left:",
    "      left = last[ch] + 1  # jump past it",
    "    last[ch] = right",
    "    best = max(best, right - left + 1)",
    "  return best",
  ],
};

export default {
  title: "Sliding window",
  size: [W, 210],
  legend: [
    ["active", "window"],
    ["new", "entering"],
    ["compare", "leaving"],
    ["done", "best so far"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Problem",
      type: "select",
      value: "fixed",
      options: [
        { value: "fixed", label: "Largest sum of k in a row", sets: { values: "4, 2, 1, 7, 8, 1, 2, 8, 1, 0", k: "3" } },
        { value: "atleast", label: "Shortest run with sum ≥ target", sets: { values: "2, 3, 1, 2, 4, 3", k: "7" } },
        { value: "unique", label: "Longest substring, no repeats", sets: { values: "abcabcdbb", k: "" } },
      ],
    },
    { name: "values", label: "Input", value: "4, 2, 1, 7, 8, 1, 2, 8, 1, 0", size: 24 },
    { name: "k", label: "k / target", type: "number", value: "3" },
  ],
  runLabel: "Run",

  setup(params) {
    const mode = ["fixed", "atleast", "unique"].includes(params.mode) ? params.mode : "fixed";
    const v = { cells: {}, L: null, R: null };
    let s;
    const rec = new Recorder(() => draw(s, v));

    if (mode === "unique") {
      const text = String(params.values || "").replace(/[\s,]+/g, "").slice(0, 12);
      if (!text) throw inputError("Type a word or a short string of letters.");
      s = { items: [...text] };
      const last = {};
      let best = 0;
      let left = 0;
      const lastPanel = () => ({ label: "Last seen at", items: Object.entries(last).map(([c, i]) => ({ text: `${c}:${i}`, state: i >= left ? undefined : "muted" })), empty: "nothing yet" });
      const snap = (c, line) => rec.snap(c, { code: "unique", line, panels: [lastPanel(), { label: "Best length", value: best }] });
      v.L = 0;
      v.R = -1;
      v.winLabel = "";
      snap(`Find the longest run of "${text}" with no repeated letter. The window only ever moves forward: its right edge takes one new letter per step, and its left edge jumps when it has to.`, 2);
      for (let right = 0; right < text.length; right++) {
        const ch = text[right];
        v.cells = { [right]: "new" };
        if ((last[ch] ?? -1) >= left) {
          const old = last[ch];
          v.cells[old] = "compare";
          v.R = right - 1;
          snap(`"${ch}" is already in the window at index ${old}. Including it would repeat a letter.`, 4);
          for (let k = left; k <= old; k++) v.cells[k] = v.cells[k] || "muted";
          left = old + 1;
          v.L = left;
          snap(`Move the left edge to ${left}, just past the earlier "${ch}". Everything before it can never be part of a longer answer that includes this "${ch}".`, 5);
        }
        last[ch] = right;
        v.R = right;
        v.cells = { [right]: "new" };
        const len = right - left + 1;
        v.winLabel = `"${text.slice(left, right + 1)}"`;
        if (len > best) {
          best = len;
          v.best = [left, right];
          v.bestLabel = `best: ${best}`;
          snap(`Add "${ch}". The window "${text.slice(left, right + 1)}" has ${len} different letters, a new best.`, 7);
        } else {
          snap(`Add "${ch}". The window has ${len} letter${len === 1 ? "" : "s"}, not longer than the best (${best}).`, 6);
        }
      }
      v.cells = {};
      snap(`Done: the longest run without repeats is "${text.slice(v.best[0], v.best[1] + 1)}", ${best} letters. Each letter entered the window once and the left edge only moved forward, so this took one pass.`, 8);
      return { frames: rec.frames };
    }

    const a = parseNumbers(params.values, { limit: 12 });
    if (a.length < 2) throw inputError("Type at least two numbers.");
    s = { items: a };
    const k = parseNumbers(params.k, { limit: 1 })[0];

    if (mode === "fixed") {
      if (k == null || k < 1 || k > a.length) throw inputError(`Pick a window size k between 1 and ${a.length}.`);
      let sum = 0;
      v.L = 0;
      for (let i = 0; i < k; i++) sum += a[i];
      v.R = k - 1;
      let best = sum;
      v.best = [0, k - 1];
      v.bestLabel = `best: ${best}`;
      v.winLabel = `sum ${sum}`;
      const snap = (c, line) => rec.snap(c, { code: "fixed", line, panels: [{ label: "Window sum", value: sum }, { label: "Best", value: best }] });
      snap(`Largest sum of ${k} numbers in a row. Add up the first window once: ${a.slice(0, k).join(" + ")} = ${sum}.`, 2);
      for (let right = k; right < a.length; right++) {
        const out = right - k;
        v.cells = { [out]: "compare", [right]: "new" };
        const before = sum;
        sum += a[right] - a[out];
        v.L = out + 1;
        v.R = right;
        v.winLabel = `sum ${sum}`;
        snap(`Slide right. ${a[out]} leaves and ${a[right]} enters: ${before} − ${a[out]} + ${a[right]} = ${sum}. Two operations, however large k is.`, 4);
        if (sum > best) {
          best = sum;
          v.best = [out + 1, right];
          v.bestLabel = `best: ${best}`;
          snap(`${sum} beats the best so far.`, 5);
        }
      }
      v.cells = {};
      snap(`Done: the best window sums to ${best}. Re-adding every window from scratch would cost ${k} additions each; sliding costs 2.`, 6);
      return { frames: rec.frames };
    }

    // atleast
    if (a.some((x) => x <= 0)) throw inputError("This one needs positive numbers: with negatives, shrinking the window could raise the sum.");
    if (k == null) throw inputError("Type a target sum.");
    let sum = 0;
    let left = 0;
    let best = Infinity;
    v.L = 0;
    v.R = -1;
    v.winLabel = "sum 0";
    const snap = (c, line) => rec.snap(c, { code: "atleast", line, panels: [{ label: "Window sum", value: sum }, { label: "Shortest", value: best === Infinity ? "none yet" : best }] });
    snap(`Shortest run of numbers whose sum is at least ${k}. The window grows on the right until it's big enough, then shrinks from the left while it stays big enough.`, 2);
    for (let right = 0; right < a.length; right++) {
      sum += a[right];
      v.R = right;
      v.cells = { [right]: "new" };
      v.winLabel = `sum ${sum}`;
      snap(`Grow: add ${a[right]}. Sum ${sum}${sum >= k ? `, which reaches ${k}` : `, still below ${k}`}.`, 4);
      while (sum >= k) {
        const len = right - left + 1;
        if (len < best) {
          best = len;
          v.best = [left, right];
          v.bestLabel = `shortest: ${best}`;
          snap(`${len} number${len === 1 ? "" : "s"} reach ${k}. New shortest. Now try to do it with fewer.`, 6);
        }
        v.cells = { [left]: "compare" };
        sum -= a[left];
        snap(`Shrink: drop ${a[left]} from the left. Sum ${sum}${sum >= k ? ", still enough" : `, below ${k} again, so stop shrinking`}.`, 7);
        left++;
        v.L = left;
        v.winLabel = `sum ${sum}`;
        v.cells = {};
      }
    }
    v.cells = {};
    snap(
      best === Infinity
        ? `No run reaches ${k}: even the whole input sums to ${a.reduce((x, y) => x + y, 0)}.`
        : `Done: the shortest run is ${best} long. Each number entered the window once and left it at most once, so at most ${2 * a.length} steps in total.`,
      8,
    );
    return { frames: rec.frames };
  },
};
