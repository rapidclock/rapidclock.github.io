// Starter visual: copy to assets/js/viz/<your-type>.js and embed it with
//   {% include viz.html type="<your-type>" %}
//
// This example runs a linear search over numbers the reader types, and lets
// them append a value. Replace the algorithm, keep the shape. The full
// contract is in docs/authoring.md ("Writing a visualization").
import { Recorder, cellRow, pointer, parseNumbers, inputError } from "./engine.js";

const W = 640;
const H = 220;

// Must exist at module level, or the pseudocode panel is not created.
const CODE = [
  "for i in 0..n:",
  "  if a[i] == target:",
  "    return i",
  "return not found",
];

// Turn the current state into a scene. Called at every snap.
function draw(s, v) {
  const states = {};
  for (let i = 0; i < v.i; i++) states[i] = "muted"; // already ruled out
  if (v.i != null && v.i < s.values.length) states[v.i] = v.found ? "done" : "compare";
  const row = cellRow(s.values, { x: 40, y: 120, size: 48, gap: 8, states });
  const scene = [...row.prims];
  // pointer() takes the cell's centre x and its top edge.
  if (v.i != null && v.i < s.values.length) scene.push(...pointer("ptr", "i", row.cellX(v.i), 120 - 24));
  scene.push({ k: "text", id: "target", x: 40, y: 34, text: `looking for ${s.target}`, variant: "title", anchor: "start", size: 16 });
  return scene;
}

function search(s) {
  const v = { i: null, found: false };
  const r = new Recorder(() => draw(s, v));
  r.snap(`Check each cell from the left until we find ${s.target}.`, { line: 1, panels: [{ label: "Comparisons", value: 0 }] });
  for (let i = 0; i < s.values.length; i++) {
    v.i = i;
    if (s.values[i] === s.target) {
      v.found = true;
      r.snap(`a[${i}] is ${s.target}. Found it after ${i + 1} comparison${i ? "s" : ""}.`, { line: 3, panels: [{ label: "Comparisons", value: i + 1 }] });
      return r.frames;
    }
    r.snap(`a[${i}] is ${s.values[i]}, not ${s.target}. Move right.`, { line: 2, panels: [{ label: "Comparisons", value: i + 1 }] });
  }
  v.i = s.values.length;
  r.snap(`Every cell checked: ${s.target} isn't here. That took n = ${s.values.length} comparisons, the worst case.`, { line: 4, panels: [{ label: "Comparisons", value: s.values.length, state: "warn" }] });
  return r.frames;
}

export default {
  title: "Linear search",
  size: [W, H],
  legend: [
    ["compare", "being checked"],
    ["done", "found"],
    ["muted", "ruled out"],
  ],
  code: CODE,
  fields: [
    { name: "values", label: "Values", value: "7, 3, 9, 4, 1", size: 18 },
    { name: "target", label: "Find", type: "number", value: 4 },
  ],
  actions: [{ id: "append", label: "Append a 5" }],
  runLabel: "Search",

  // Runs on load, on the Search button, and when a select changes.
  setup(params) {
    const values = parseNumbers(params.values, { limit: 10 });
    if (values.length < 2) throw inputError("Type at least two numbers, separated by commas.");
    const target = Number(params.target);
    if (!Number.isInteger(target)) throw inputError("The value to find must be a whole number.");
    const state = { values, target };
    return { state, frames: search(state) };
  },

  // Runs when an action button is pressed. Mutate state, return new frames.
  act(id, state) {
    if (id === "append") {
      if (state.values.length >= 10) throw inputError("Ten values is enough to see the pattern.");
      state.values.push(5);
      return search(state);
    }
    return [];
  },
};
