// Binary min-heap playground: push, pop, and build-heap, drawn as both the
// tree people picture and the array the computer actually stores.
import { Recorder, heapPosition, trimLine, parseNumbers, inputError } from "./engine.js";

const W = 720;
const CELL = 40;
const GAP = 4;
const ARRAY_Y = 330;
const MAX = 15;

let uid = 0;
const item = (v) => ({ id: `h${uid++}`, v });

function draw(a, marks = {}) {
  const scene = [];
  const n = a.length;
  const r = n > 7 ? 18 : 20;
  for (let i = 1; i < n; i++) {
    const p = Math.floor((i - 1) / 2);
    const A = heapPosition(p, { width: W, top: 36, levelGap: 64 });
    const B = heapPosition(i, { width: W, top: 36, levelGap: 64 });
    const edgeActive = (marks.edges || []).some(([x, y]) => (x === p && y === i) || (x === i && y === p));
    scene.push({ k: "edge", id: `e${i}`, ...trimLine(A.x, A.y, B.x, B.y, r, r), state: edgeActive ? "active" : undefined });
  }
  const total = n * CELL + (n - 1) * GAP;
  const startX = (W - total) / 2 + CELL / 2;
  a.forEach((it, i) => {
    const pos = heapPosition(i, { width: W, top: 36, levelGap: 64 });
    const state = marks.state?.[i];
    scene.push({ k: "node", id: it.id, x: pos.x, y: pos.y, r, label: it.v, state });
    scene.push({
      k: "node",
      id: `${it.id}-cell`,
      shape: "rect",
      x: startX + i * (CELL + GAP),
      y: ARRAY_Y,
      w: CELL,
      h: CELL,
      label: it.v,
      state,
      sub: String(i),
    });
  });
  if (marks.out) {
    scene.push({ k: "node", id: marks.out.id, x: W - 50, y: 40, r, label: marks.out.v, state: "done", sub: "popped" });
  }
  scene.push({ k: "text", id: "arr-label", x: 18, y: ARRAY_Y - CELL / 2 - 14, text: "stored as an array", anchor: "start", variant: "muted" });
  if (!n) scene.push({ k: "text", id: "empty", x: W / 2, y: 150, text: "The heap is empty. Push a value to start.", variant: "muted" });
  return scene;
}

function arrPanel(a) {
  return [{ label: "Smallest (root)", value: a.length ? a[0].v : "none" }, { label: "Size", value: a.length }];
}

const CODE = {
  push: [
    "push(x):",
    "  a.append(x)",
    "  i = last index",
    "  while i > 0 and a[i] < a[parent(i)]:",
    "    swap a[i], a[parent(i)]",
    "    i = parent(i)",
  ],
  pop: [
    "pop():",
    "  top = a[0]",
    "  a[0] = a.pop_last()",
    "  sift_down(0)",
    "  return top",
  ],
  sift: [
    "sift_down(i):",
    "  while i has a child:",
    "    c = the smaller child of i",
    "    if a[c] >= a[i]: stop",
    "    swap a[i], a[c]",
    "    i = c",
  ],
  build: [
    "build(values):",
    "  a = values",
    "  for i from last parent down to 0:",
    "    sift_down(i)",
  ],
};

function siftDown(a, start, rec) {
  const code = "sift";
  let i = start;
  const n = a.length;
  for (;;) {
    const l = 2 * i + 1;
    const r = 2 * i + 2;
    if (l >= n) {
      rec.snap(`${a[i].v} has no children, so it is in place.`, { code, line: 2, marks: { state: { [i]: "done" } } });
      break;
    }
    let c = l;
    if (r < n && a[r].v < a[l].v) c = r;
    const st = { [i]: "active", [l]: "compare" };
    if (r < n) st[r] = "compare";
    const kids = r < n ? `${a[l].v} and ${a[r].v}` : `${a[l].v}`;
    rec.snap(`Compare ${a[i].v} with its ${r < n ? "children" : "child"} ${kids}. The smaller child is ${a[c].v}.`, {
      code,
      line: 3,
      marks: { state: st, edges: [[i, l], ...(r < n ? [[i, r]] : [])] },
    });
    if (a[c].v >= a[i].v) {
      rec.snap(`${a[i].v} is not bigger than ${a[c].v}, so it can stay here. The heap property holds below this node.`, {
        code,
        line: 4,
        marks: { state: { [i]: "done" } },
      });
      break;
    }
    [a[i], a[c]] = [a[c], a[i]];
    rec.snap(`${a[i].v} is smaller, so it moves up and ${a[c].v} sinks one level.`, {
      code,
      line: 5,
      marks: { state: { [c]: "active", [i]: "done" }, edges: [[i, c]] },
    });
    i = c;
  }
}

export default {
  title: "Min-heap playground",
  size: [W, 380],
  code: CODE,
  runLabel: "Reset",
  fields: [
    { name: "value", label: "Value", type: "number", value: "4", action: "push" },
    { name: "values", label: "Build from", value: "9, 4, 7, 1, 8, 2, 6, 3" },
  ],
  actions: [
    { id: "push", label: "Push value", primary: true },
    { id: "pop", label: "Pop smallest" },
    { id: "build", label: "Build heap" },
  ],

  setup(params) {
    const values = parseNumbers(params.start || "1, 3, 2, 7, 4, 5", { limit: MAX });
    // Start from a valid heap so the first thing a reader sees is the property
    // holding. A page can pass its own example; anything else is sorted.
    const a = values.map(item);
    const isHeap = a.every((x, i) => i === 0 || a[Math.floor((i - 1) / 2)].v <= x.v);
    if (!isHeap) a.sort((x, y) => x.v - y.v);
    const state = { a };
    const rec = new Recorder(({ marks } = {}) => draw(state.a, marks));
    rec.snap("Every parent is smaller than or equal to its children, so the smallest value is always at the root. Try pushing a value, or popping the smallest.", {
      code: "push",
      panels: arrPanel(a),
    });
    return { state, frames: rec.frames, code: CODE };
  },

  act(id, state, params) {
    const a = state.a;
    const rec = new Recorder(({ marks } = {}) => draw(a, marks));
    const snap = (caption, opts = {}) => rec.snap(caption, { ...opts, panels: arrPanel(a) });

    if (id === "push") {
      const v = parseNumbers(params.value, { limit: 1 })[0];
      if (v == null) throw inputError("Type a number to push.");
      if (a.length >= MAX) throw inputError(`This demo holds up to ${MAX} values. Pop a few first.`);
      a.push(item(v));
      let i = a.length - 1;
      snap(`Put ${v} in the first free slot: index ${i}, the next spot on the bottom row. The tree stays complete.`, {
        code: "push",
        line: 2,
        marks: { state: { [i]: "new" } },
      });
      while (i > 0) {
        const p = Math.floor((i - 1) / 2);
        snap(`Compare ${a[i].v} with its parent ${a[p].v} at index ${p} = (${i} - 1) / 2.`, {
          code: "push",
          line: 4,
          marks: { state: { [i]: "active", [p]: "compare" }, edges: [[p, i]] },
        });
        if (a[i].v >= a[p].v) {
          snap(`${a[i].v} is not smaller than ${a[p].v}, so it stops here. Done in ${Math.floor(Math.log2(a.length))} levels or fewer.`, {
            code: "push",
            line: 4,
            marks: { state: { [i]: "done" } },
          });
          return rec.frames;
        }
        [a[i], a[p]] = [a[p], a[i]];
        snap(`${a[p].v} is smaller than its parent, so they swap. ${a[p].v} bubbles up one level.`, {
          code: "push",
          line: 5,
          marks: { state: { [p]: "active" }, edges: [[p, i]] },
        });
        i = p;
      }
      snap(`${a[0].v} reached the root. It is the new smallest value.`, { code: "push", line: 6, marks: { state: { 0: "done" } } });
      return rec.frames;
    }

    if (id === "pop") {
      if (!a.length) throw inputError("The heap is empty, so there is nothing to pop.");
      const top = a[0];
      snap(`The answer is the root: ${top.v}. Taking it leaves a hole at the top.`, { code: "pop", line: 2, marks: { state: { 0: "active" } } });
      const last = a.pop();
      if (!a.length) {
        snap(`${top.v} was the only value. The heap is now empty.`, { code: "pop", line: 5, marks: { out: top } });
        return rec.frames;
      }
      if (last !== top) a[0] = last;
      snap(`Fill the hole with the last value, ${last.v}. The shape is still a complete tree, but ${last.v} is probably too big for the root.`, {
        code: "pop",
        line: 3,
        marks: { state: { 0: "new" }, out: top },
      });
      const outRec = { snap: (c, o) => snap(c, { ...o, marks: { ...o.marks, out: top } }) };
      siftDown(a, 0, outRec);
      snap(`Heap repaired. Popped ${top.v}; the new smallest value is ${a[0].v}.`, { code: "pop", line: 5, marks: { state: { 0: "done" }, out: top } });
      return rec.frames;
    }

    if (id === "build") {
      const values = parseNumbers(params.values, { limit: MAX });
      if (!values.length) throw inputError("Type a few numbers separated by commas.");
      a.length = 0;
      values.forEach((v) => a.push(item(v)));
      snap("Start with the values in any order. The shape is already a complete tree; only the order is wrong.", { code: "build", line: 2 });
      const lastParent = Math.floor(a.length / 2) - 1;
      const leaves = {};
      for (let i = lastParent + 1; i < a.length; i++) leaves[i] = "done";
      snap(`Leaves (indexes ${lastParent + 1} to ${a.length - 1}) are already tiny valid heaps. Start sifting down from the last parent, index ${lastParent}.`, {
        code: "build",
        line: 3,
        marks: { state: leaves },
      });
      for (let i = lastParent; i >= 0; i--) {
        snap(`Sift down index ${i} (value ${a[i].v}).`, { code: "build", line: 4, marks: { state: { [i]: "active" } } });
        siftDown(a, i, { snap });
      }
      snap(`Built a valid heap. Most nodes sit near the bottom and barely move, which is why this takes O(n) rather than O(n log n).`, {
        code: "build",
        line: 4,
        marks: { state: Object.fromEntries(a.map((_, i) => [i, "done"])) },
      });
      return rec.frames;
    }
    return [];
  },
};
