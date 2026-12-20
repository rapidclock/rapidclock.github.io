// A dynamic array (Python list, Rust Vec, Go slice): length vs capacity,
// growing by copying into a bigger block, and Go slices sharing a block.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 330;
const Y_OLD = 120;
const Y_NEW = 230;
const MAX_LEN = 16;

const GROWTH = {
  double: { label: "double", next: (c) => Math.max(1, c * 2) },
  half: { label: "grow by half", next: (c) => Math.max(c + 1, Math.floor(c * 1.5)) },
  plus4: { label: "add 4 slots", next: (c) => c + 4 },
};

function cellSize(slots) {
  return Math.max(24, Math.min(40, Math.floor((W - 60) / Math.max(slots, 1)) - 6));
}

function block(id, slots, values, y, states, size, left = null) {
  const gap = 6;
  const x0 = left ?? (W - (slots * (size + gap) - gap)) / 2;
  const prims = [];
  for (let i = 0; i < slots; i++) {
    const has = i < values.length && values[i] != null;
    prims.push({ k: "node", id: `${id}_${i}`, shape: "rect", x: x0 + i * (size + gap) + size / 2, y, w: size, h: size, label: has ? String(values[i]) : "", state: states[i] ?? (has ? undefined : "ghost"), sub: String(i) });
  }
  return { prims, x0, right: x0 + slots * (size + gap) - gap };
}

/* ---------- growth ---------- */

function drawGrow(s, v) {
  const size = cellSize(Math.max(s.cap, v.newCap || 0));
  const scene = [];
  const top = block(`b${s.gen}`, s.cap, s.items, v.newCap && v.moved ? Y_OLD : Y_OLD, v.states || {}, size);
  if (s.cap) {
    scene.push({ k: "box", id: `blk${s.gen}`, x: top.x0 - 8, y: Y_OLD - size / 2 - 8, w: top.right - top.x0 + 16, h: size + 32, label: `block of ${s.cap}: length ${s.items.length}, capacity ${s.cap}`, state: v.oldState });
    scene.push(...top.prims);
  } else {
    scene.push({ k: "text", id: "empty", x: W / 2, y: Y_OLD, text: "empty list: no block allocated yet", variant: "muted" });
  }
  if (v.newCap) {
    const nb = block(`b${s.gen + 1}`, v.newCap, v.newItems, Y_NEW, v.newStates || {}, size);
    scene.push({ k: "box", id: `blk${s.gen + 1}`, x: nb.x0 - 8, y: Y_NEW - size / 2 - 8, w: nb.right - nb.x0 + 16, h: size + 32, label: `new block of ${v.newCap}`, state: "new" });
    scene.push(...nb.prims);
  }
  return scene;
}

function growPanels(s) {
  return [
    { label: "Length / capacity", value: `${s.items.length} / ${s.cap}` },
    { label: "Elements copied", value: s.copies },
    { label: "Copies per push", value: s.pushes ? (s.copies / s.pushes).toFixed(2) : "0" },
  ];
}

// If the block is full, allocate a bigger one and copy everything over.
function ensureRoom(s, rec, v, what) {
  if (s.items.length < s.cap) return;
  const newCap = GROWTH[s.rule].next(s.cap);
  v.newCap = newCap;
  v.newItems = [];
  v.oldState = s.cap ? "warn" : undefined;
  rec.snap(
    s.cap
      ? `${what}: the block is full (length ${s.cap} = capacity). Arrays can't grow in place, so ask for a new block of ${newCap} (${GROWTH[s.rule].label}).`
      : `${what}: nothing is allocated yet. Ask for a block of ${newCap}.`,
    { code: "grow", line: 3, panels: growPanels(s) },
  );
  for (let i = 0; i < s.items.length; i++) {
    v.newItems[i] = s.items[i];
    v.states = { [i]: "compare" };
    v.newStates = { [i]: "new" };
    s.copies++;
    rec.snap(`Copy element ${i} (${s.items[i]}) into the new block.`, { code: "grow", line: 4, panels: growPanels(s) });
  }
  const hadBlock = s.cap > 0;
  s.gen++;
  s.cap = newCap;
  v.newCap = 0;
  v.states = {};
  v.newStates = {};
  v.oldState = undefined;
  if (hadBlock) rec.snap("Free the old block. Any pointer or reference into it is now invalid.", { code: "grow", line: 5, panels: growPanels(s) });
}

function full(s, rec) {
  if (s.items.length < MAX_LEN) return false;
  rec.snap(`That's ${MAX_LEN} elements, enough to see the pattern. Press Run to start again, or try another growth rule.`, { code: "grow", line: 1, panels: growPanels(s) });
  return true;
}

function push(s, rec, value) {
  if (full(s, rec)) return;
  const v = {};
  rec.draw = () => drawGrow(s, v);
  ensureRoom(s, rec, v, `push(${value})`);
  s.items.push(value);
  s.pushes++;
  v.states = { [s.items.length - 1]: "active" };
  rec.snap(`Write ${value} into slot ${s.items.length - 1}. Length ${s.items.length}, capacity ${s.cap}.`, { code: "grow", line: 6, panels: growPanels(s) });
  v.states = {};
}

function insertFront(s, rec, value) {
  if (full(s, rec)) return;
  const v = {};
  rec.draw = () => drawGrow(s, v);
  ensureRoom(s, rec, v, `insert(0, ${value})`);
  const n = s.items.length;
  s.items.push(null);
  for (let i = n - 1; i >= 0; i--) {
    s.items[i + 1] = s.items[i];
    s.items[i] = null;
    v.states = { [i + 1]: "compare" };
    s.copies++;
    rec.snap(`Shift ${s.items[i + 1]} from slot ${i} to slot ${i + 1} to make room at the front.`, { code: "grow", line: 4, panels: growPanels(s) });
  }
  s.items[0] = value;
  s.pushes++;
  v.states = { 0: "active" };
  rec.snap(`Write ${value} into slot 0. Inserting at the front moved all ${n} existing elements: O(n). A deque avoids this.`, { code: "grow", line: 6, panels: growPanels(s) });
  v.states = {};
}

/* ---------- Go slices sharing an array ---------- */

const ALIAS_CODE = [
  "a := make([]int, 3, 4)",
  "a[0], a[1], a[2] = 1, 2, 3",
  "b := a[:2]",
  "b = append(b, 99)",
  "fmt.Println(a)  // [1 2 99]",
  "b = append(b, 7, 8)",
  "b[0] = 100",
  "fmt.Println(a, b)",
];

function drawAlias(v) {
  const size = 40;
  const Y = 240;
  const scene = [];
  const arrays = [
    { id: "x", left: 50, slots: 4, vals: v.arr1, title: "array 1" },
    v.arr2 && { id: "y", left: 320, slots: 8, vals: v.arr2, title: "array 2 (after growing)" },
  ].filter(Boolean);
  const pos = {};
  for (const a of arrays) {
    const b = block(a.id, a.slots, a.vals, Y, (v.states || {})[a.id] || {}, size, a.left);
    scene.push({ k: "text", id: `${a.id}lbl`, x: a.left, y: Y + size / 2 + 40, text: a.title, variant: "muted", anchor: "start" });
    scene.push(...b.prims);
    pos[a.id] = (i) => b.x0 + i * (size + 6) + size / 2;
  }
  const headers = [
    { name: "a", x: 140, h: v.a },
    { name: "b", x: 470, h: v.b },
  ];
  for (const hd of headers) {
    if (!hd.h) continue;
    scene.push({ k: "node", id: `h${hd.name}`, shape: "rect", x: hd.x, y: 80, w: 200, h: 44, label: `${hd.name}: len ${hd.h.len}, cap ${hd.h.cap}`, state: hd.h.state });
    scene.push({ k: "edge", id: `e${hd.name}`, x1: hd.x, y1: 102, x2: pos[hd.h.arr](hd.h.off), y2: Y - size / 2 - 2, arrow: true, state: hd.h.state === "warn" ? "warn" : "path" });
  }
  return scene;
}

function alias() {
  const v = { arr1: [0, 0, 0, null], arr2: null, a: null, b: null, states: {} };
  const rec = new Recorder(() => drawAlias(v));
  const panels = (aText, bText) => [
    { label: "a", value: aText },
    { label: "b", value: bText ?? "not yet" },
  ];
  v.a = { arr: "x", off: 0, len: 3, cap: 4, state: "active" };
  rec.snap("A slice is a small header (pointer, length, capacity) pointing into an array. make([]int, 3, 4) allocates an array of 4 and gives a length 3.", { code: "alias", line: 1, panels: panels("[0 0 0]") });
  v.arr1 = [1, 2, 3, null];
  v.states = { x: { 0: "active", 1: "active", 2: "active" } };
  rec.snap("Writing through a changes the array.", { code: "alias", line: 2, panels: panels("[1 2 3]") });
  v.states = {};
  v.a.state = undefined;
  v.b = { arr: "x", off: 0, len: 2, cap: 4, state: "active" };
  rec.snap("Slicing copies only the header. b sees the first 2 elements, but its capacity runs to the end of the same array: 4.", { code: "alias", line: 3, panels: panels("[1 2 3]", "[1 2]") });
  v.arr1 = [1, 2, 99, null];
  v.b.len = 3;
  v.b.state = "active";
  v.a.state = "warn";
  v.states = { x: { 2: "warn" } };
  rec.snap("append(b, 99): b has spare capacity, so append writes into the shared array, at index 2. That slot also belongs to a.", { code: "alias", line: 4, panels: panels("[1 2 99]", "[1 2 99]") });
  rec.snap("a changed even though the code never mentioned a. This is the classic Go slice surprise.", { code: "alias", line: 5, panels: panels("[1 2 99]", "[1 2 99]") });
  v.states = {};
  v.a.state = undefined;
  v.arr2 = [1, 2, 99, 7, 8, null, null, null];
  v.b = { arr: "y", off: 0, len: 5, cap: 8, state: "new" };
  v.states = { y: { 0: "new", 1: "new", 2: "new", 3: "active", 4: "active" } };
  rec.snap("append(b, 7, 8) needs length 5, more than the capacity of 4. Go allocates a bigger array (here 8), copies b into it, and points b there. From now on, a and b are independent.", { code: "alias", line: 6, panels: panels("[1 2 99]", "[1 2 99 7 8]") });
  v.arr2 = [100, 2, 99, 7, 8, null, null, null];
  v.states = { y: { 0: "active" } };
  v.b.state = "active";
  rec.snap("b[0] = 100 changes only the new array. a still reads [1 2 99].", { code: "alias", line: 7, panels: panels("[1 2 99]", "[100 2 99 7 8]") });
  v.states = {};
  v.b.state = undefined;
  rec.snap("Whether append shares memory depends on spare capacity, which the code doesn't show. If two slices must stay independent, copy explicitly, or use a full slice expression a[:2:2] to cap b's capacity.", { code: "alias", line: 8, panels: panels("[1 2 99]", "[100 2 99 7 8]") });
  return rec.frames;
}

export default {
  title: "Dynamic array",
  size: [W, H],
  legend: [
    ["active", "written"],
    ["compare", "copied from"],
    ["new", "new block"],
    ["warn", "full / surprise"],
  ],
  code: {
    grow: [
      "push(x):",
      "  if len == cap:",
      "    new = alloc(grow(cap))",
      "    copy elements to new",
      "    free(old); block = new",
      "  block[len] = x; len += 1",
    ],
    alias: ALIAS_CODE,
  },
  fields: [
    {
      name: "mode",
      label: "Show",
      type: "select",
      value: "double",
      options: [
        { value: "double", label: "Growth: double the capacity" },
        { value: "half", label: "Growth: grow by half" },
        { value: "plus4", label: "Growth: add 4 slots each time" },
        { value: "alias", label: "Go: two slices sharing an array" },
      ],
    },
    { name: "count", label: "Start with", type: "number", value: "5", size: 4 },
  ],
  actions: [
    { id: "push", label: "Push one", primary: true },
    { id: "push4", label: "Push four" },
    { id: "front", label: "Insert at front" },
    { id: "pop", label: "Pop" },
  ],
  runLabel: "Run",

  setup(params) {
    if (params.mode === "alias") return { state: { alias: true }, frames: alias(), code: undefined };
    const rule = GROWTH[params.mode] ? params.mode : "double";
    const count = Math.max(0, Math.min(MAX_LEN, Math.round(Number(params.count) || 0)));
    const s = { rule, items: [], cap: 0, gen: 0, copies: 0, pushes: 0, next: 1 };
    const rec = new Recorder(() => drawGrow(s, {}));
    rec.snap(`An empty list. Pushing ${count} element${count === 1 ? "" : "s"} with the "${GROWTH[rule].label}" rule. Watch when copying happens.`, { code: "grow", line: 1, panels: growPanels(s) });
    for (let i = 0; i < count; i++) push(s, rec, s.next++);
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    if (!s || s.alias) throw inputError("Pick one of the growth rules to use these buttons.");
    const rec = new Recorder(() => drawGrow(s, {}));
    if (id === "push") push(s, rec, s.next++);
    else if (id === "push4") for (let i = 0; i < 4; i++) push(s, rec, s.next++);
    else if (id === "pop") {
      if (!s.items.length) throw inputError("The list is empty.");
      const v = { states: { [s.items.length - 1]: "compare" } };
      rec.draw = () => drawGrow(s, v);
      rec.snap(`pop() takes the last element, ${s.items[s.items.length - 1]}. Nothing else moves: O(1).`, { code: "grow", line: 1, panels: growPanels(s) });
      s.items.pop();
      v.states = {};
      rec.snap(`Length ${s.items.length}. The capacity stays ${s.cap}: most implementations don't shrink on every pop.`, { code: "grow", line: 1, panels: growPanels(s) });
    } else if (id === "front") {
      insertFront(s, rec, s.next++);
    }
    return rec.frames;
  },
};
