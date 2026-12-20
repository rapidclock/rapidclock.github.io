// Names, values and memory: what an assignment really does in Python,
// Rust and Go. Variables on the left (grouped by stack frame), objects on
// the heap on the right, arrows for references, pointers and borrows.
import { Recorder } from "./engine.js";

const W = 560;
const H = 320;
const FRAME_X = 10;
const FRAME_W = 262;
const SLOT_X = 184; // centre of a variable's value box
const SLOT_W = 160;
const SLOT_H = 34;
const ROW = 46;
const OBJ_X = 445;
const OBJ_W = 200;
const OBJ_H = 40;

const CODE = {
  "python-alias": [
    "a = [1, 2]",
    "b = a",
    "b.append(3)",
    "print(a)  # [1, 2, 3]",
    "b = [9]",
    "c = list(a)  # a copy",
  ],
  "python-call": [
    "def add(items, x):",
    "    items.append(x)",
    "    items = [x]",
    "nums = [1]",
    "add(nums, 2)",
    "print(nums)  # [1, 2]",
  ],
  "rust-move": [
    "let a = vec![1, 2];",
    "let b = a;",
    "// a.len() won't compile",
    "let c = b.clone();",
    "drop(b);",
  ],
  "rust-borrow": [
    "let mut v = vec![1, 2];",
    "let r = &v;",
    "println!(\"{}\", r.len());",
    "v.push(3);",
    "let m = &mut v;",
    "m.push(4);",
  ],
  "go-values": [
    "p := Point{X: 1, Y: 2}",
    "q := p",
    "q.X = 9",
    "r := &p",
    "r.X = 5",
    "m := map[string]int{}",
    "n := m; n[\"k\"] = 1",
  ],
};

// Each scenario is a list of snapshots. A snapshot lists the frames, the
// variables in them, and the heap objects, all by stable id, so the
// renderer can animate what changed between one step and the next.
const SCENARIOS = {
  "python-alias": {
    heap: "Heap: objects",
    steps: [
      { line: 0, text: "In Python every value is an object, and a variable is a name that points at one. Step through to see what assignment does." },
      {
        line: 1,
        slots: [{ id: "a", name: "a", to: "L1", state: "new" }],
        objs: [{ id: "L1", label: "list [1, 2]", state: "new" }],
        text: "Python builds a list object on the heap and binds the name a to it. The name doesn't contain the list; it refers to it.",
      },
      {
        line: 2,
        slots: [{ id: "a", name: "a", to: "L1" }, { id: "b", name: "b", to: "L1", state: "active" }],
        objs: [{ id: "L1", label: "list [1, 2]" }],
        text: "b = a copies the reference, not the list. Two names, one object.",
      },
      {
        line: 3,
        slots: [{ id: "a", name: "a", to: "L1" }, { id: "b", name: "b", to: "L1", state: "active" }],
        objs: [{ id: "L1", label: "list [1, 2, 3]", state: "active" }],
        text: "append changes the object itself. Both names point at it, so the change is visible through a as well.",
      },
      {
        line: 4,
        slots: [{ id: "a", name: "a", to: "L1", state: "active" }, { id: "b", name: "b", to: "L1" }],
        objs: [{ id: "L1", label: "list [1, 2, 3]", state: "active" }],
        text: "print(a) shows [1, 2, 3] although the code only ever appended through b. This is aliasing, the most common surprise for newcomers.",
      },
      {
        line: 5,
        slots: [{ id: "a", name: "a", to: "L1" }, { id: "b", name: "b", to: "L2", state: "active" }],
        objs: [{ id: "L1", label: "list [1, 2, 3]" }, { id: "L2", label: "list [9]", state: "new" }],
        text: "Assigning to a name rebinds it to a different object. The first list is untouched and a still points at it.",
      },
      {
        line: 6,
        slots: [{ id: "a", name: "a", to: "L1" }, { id: "b", name: "b", to: "L2" }, { id: "c", name: "c", to: "L3", state: "new" }],
        objs: [{ id: "L1", label: "list [1, 2, 3]" }, { id: "L2", label: "list [9]" }, { id: "L3", label: "list [1, 2, 3]", state: "new" }],
        text: "To get an independent list, copy it: list(a), a.copy() or a[:]. Nested lists need copy.deepcopy, or the inner lists are still shared.",
      },
    ],
  },
  "python-call": {
    heap: "Heap: objects",
    steps: [
      { line: 1, text: "def only creates the function. Nothing runs until it's called. What happens to nums when add is called?" },
      {
        line: 4,
        slots: [{ id: "nums", name: "nums", to: "L1", state: "new" }],
        objs: [{ id: "L1", label: "list [1]", state: "new" }],
        text: "The module's frame has one name, nums, pointing at a new list.",
      },
      {
        line: 5,
        frames: ["module", "add()"],
        slots: [{ id: "nums", name: "nums", to: "L1" }, { id: "items", name: "items", frame: 1, to: "L1", state: "active" }, { id: "x", name: "x", frame: 1, value: "int 2" }],
        objs: [{ id: "L1", label: "list [1]" }],
        text: "Calling add creates a new frame. The parameter items is bound to the same object nums refers to: Python passes references, never copies.",
      },
      {
        line: 2,
        frames: ["module", "add()"],
        slots: [{ id: "nums", name: "nums", to: "L1" }, { id: "items", name: "items", frame: 1, to: "L1", state: "active" }, { id: "x", name: "x", frame: 1, value: "int 2" }],
        objs: [{ id: "L1", label: "list [1, 2]", state: "active" }],
        text: "items.append(x) changes the shared list. The caller will see this.",
      },
      {
        line: 3,
        frames: ["module", "add()"],
        slots: [{ id: "nums", name: "nums", to: "L1" }, { id: "items", name: "items", frame: 1, to: "L2", state: "active" }, { id: "x", name: "x", frame: 1, value: "int 2" }],
        objs: [{ id: "L1", label: "list [1, 2]" }, { id: "L2", label: "list [2]", state: "new" }],
        text: "items = [x] only rebinds the local name. nums still points at the original list, so this line has no effect outside the function.",
      },
      {
        line: 6,
        slots: [{ id: "nums", name: "nums", to: "L1", state: "active" }],
        objs: [{ id: "L1", label: "list [1, 2]" }, { id: "L2", label: "list [2]", state: "ghost", sub: "no names left: freed" }],
        text: "The call returns and its frame disappears. Nothing refers to [2] any more, so Python frees it. nums shows the append but not the rebinding.",
      },
    ],
  },
  "rust-move": {
    heap: "Heap: buffers",
    steps: [
      { line: 0, text: "In Rust every value has exactly one owner. When the owner goes away, the value is freed. Step through to see what that does to assignment." },
      {
        line: 1,
        slots: [{ id: "a", name: "a", value: "ptr, len 2, cap 2", to: "H1", state: "new" }],
        objs: [{ id: "H1", label: "[1, 2]", state: "new" }],
        text: "A Vec is three numbers on the stack (pointer, length, capacity) that own a buffer on the heap. a is the owner.",
      },
      {
        line: 2,
        slots: [{ id: "a", name: "a", value: "moved", state: "ghost" }, { id: "b", name: "b", value: "ptr, len 2, cap 2", to: "H1", state: "active" }],
        objs: [{ id: "H1", label: "[1, 2]" }],
        text: "let b = a copies the three stack numbers and moves ownership to b. The buffer itself isn't copied. a is now invalid, so there's still exactly one owner.",
      },
      {
        line: 3,
        slots: [{ id: "a", name: "a", value: "moved", state: "warn" }, { id: "b", name: "b", value: "ptr, len 2, cap 2", to: "H1" }],
        objs: [{ id: "H1", label: "[1, 2]" }],
        text: "Any use of a is a compile error (E0382: borrow of moved value). The bug two owners would cause, freeing the buffer twice, can't happen.",
      },
      {
        line: 4,
        slots: [{ id: "a", name: "a", value: "moved", state: "ghost" }, { id: "b", name: "b", value: "ptr, len 2, cap 2", to: "H1" }, { id: "c", name: "c", value: "ptr, len 2, cap 2", to: "H2", state: "new" }],
        objs: [{ id: "H1", label: "[1, 2]" }, { id: "H2", label: "[1, 2]", state: "new" }],
        text: "clone() makes a deep copy: a new heap buffer owned by c. It costs an allocation, which is why Rust makes you ask for it.",
      },
      {
        line: 5,
        slots: [{ id: "a", name: "a", value: "moved", state: "ghost" }, { id: "b", name: "b", value: "dropped", state: "ghost" }, { id: "c", name: "c", value: "ptr, len 2, cap 2", to: "H2" }],
        objs: [{ id: "H1", label: "[1, 2]", state: "ghost", sub: "freed when b dropped" }, { id: "H2", label: "[1, 2]" }],
        text: "When an owner goes away (here drop(b), normally the end of its scope) its buffer is freed at once. No garbage collector, and no forgotten free.",
      },
    ],
  },
  "rust-borrow": {
    heap: "Heap: buffers",
    steps: [
      { line: 0, text: "Borrowing lets code use a value without taking ownership. The rule: many readers or one writer, never both at once." },
      {
        line: 1,
        slots: [{ id: "v", name: "v", value: "ptr, len 2, cap 2", to: "H1", state: "new" }],
        objs: [{ id: "H1", label: "[1, 2]", state: "new" }],
        text: "v owns a vector. It's declared mut, so it may be changed.",
      },
      {
        line: 2,
        slots: [{ id: "v", name: "v", value: "ptr, len 2, cap 2", to: "H1" }, { id: "r", name: "r", value: "&v", ref: "v", state: "compare" }],
        objs: [{ id: "H1", label: "[1, 2]" }],
        text: "r is a shared borrow: a reference to v, not a new owner. While r is in use, nobody may change v, not even v itself.",
      },
      {
        line: 3,
        slots: [{ id: "v", name: "v", value: "ptr, len 2, cap 2", to: "H1" }, { id: "r", name: "r", value: "&v", ref: "v", state: "active" }],
        objs: [{ id: "H1", label: "[1, 2]", state: "compare" }],
        text: "Reading through r is fine. This is r's last use, so the borrow ends here: Rust tracks where a borrow is used, not just where it's declared.",
      },
      {
        line: 4,
        slots: [{ id: "v", name: "v", value: "ptr, len 3, cap 4", to: "H1", state: "active" }, { id: "r", name: "r", value: "ended", state: "ghost" }],
        objs: [{ id: "H1", label: "[1, 2, 3]", state: "active" }],
        text: "With the borrow over, v can change again. If r were used after this push, the compiler would reject it: the push may move the buffer and leave r dangling.",
      },
      {
        line: 5,
        slots: [{ id: "v", name: "v", value: "ptr, len 3, cap 4", to: "H1" }, { id: "r", name: "r", value: "ended", state: "ghost" }, { id: "m", name: "m", value: "&mut v", ref: "v", state: "active" }],
        objs: [{ id: "H1", label: "[1, 2, 3]" }],
        text: "m is a mutable borrow, and it's exclusive. While m is in use, no other reference to v may exist and v itself can't be touched.",
      },
      {
        line: 6,
        slots: [{ id: "v", name: "v", value: "ptr, len 4, cap 4", to: "H1" }, { id: "r", name: "r", value: "ended", state: "ghost" }, { id: "m", name: "m", value: "&mut v", ref: "v", state: "active" }],
        objs: [{ id: "H1", label: "[1, 2, 3, 4]", state: "active" }],
        text: "Changing the vector through m is allowed. Because the compiler enforces one writer or many readers, two threads can never race on v.",
      },
    ],
  },
  "go-values": {
    heap: "Heap: shared data",
    steps: [
      { line: 0, text: "In Go, assignment copies the value. Whether that shares data depends on what the value is: a struct, a pointer, or a header like a map or slice." },
      {
        line: 1,
        slots: [{ id: "p", name: "p", value: "{X:1 Y:2}", state: "new" }],
        text: "A struct is a value: p holds the fields directly. There's no separate object and nothing to point at.",
      },
      {
        line: 2,
        slots: [{ id: "p", name: "p", value: "{X:1 Y:2}" }, { id: "q", name: "q", value: "{X:1 Y:2}", state: "new" }],
        text: "q := p copies every field. q is a separate struct.",
      },
      {
        line: 3,
        slots: [{ id: "p", name: "p", value: "{X:1 Y:2}" }, { id: "q", name: "q", value: "{X:9 Y:2}", state: "active" }],
        text: "Changing q leaves p alone. Passing a struct to a function copies it the same way.",
      },
      {
        line: 4,
        slots: [{ id: "p", name: "p", value: "{X:1 Y:2}" }, { id: "q", name: "q", value: "{X:9 Y:2}" }, { id: "r", name: "r", value: "&p", ref: "p", state: "new" }],
        text: "r is a pointer: it holds p's address. If p had to outlive this function, the compiler would place it on the heap instead (escape analysis); the code looks the same.",
      },
      {
        line: 5,
        slots: [{ id: "p", name: "p", value: "{X:5 Y:2}", state: "active" }, { id: "q", name: "q", value: "{X:9 Y:2}" }, { id: "r", name: "r", value: "&p", ref: "p", state: "active" }],
        text: "Writing through the pointer changes p itself. Use a pointer when a function must modify its argument, or when the struct is large.",
      },
      {
        line: 6,
        slots: [{ id: "p", name: "p", value: "{X:5 Y:2}" }, { id: "q", name: "q", value: "{X:9 Y:2}" }, { id: "r", name: "r", value: "&p", ref: "p" }, { id: "m", name: "m", value: "map header", to: "M1", state: "new" }],
        objs: [{ id: "M1", label: "map {}", state: "new" }],
        text: "A map variable is a small header that points at the real table on the heap. Slices and channels work the same way.",
      },
      {
        line: 7,
        slots: [{ id: "p", name: "p", value: "{X:5 Y:2}" }, { id: "q", name: "q", value: "{X:9 Y:2}" }, { id: "r", name: "r", value: "&p", ref: "p" }, { id: "m", name: "m", value: "map header", to: "M1" }, { id: "n", name: "n", value: "map header", to: "M1", state: "active" }],
        objs: [{ id: "M1", label: "map {k: 1}", state: "active" }],
        text: "Copying the header shares the table, so m sees the key added through n. Copy a struct and you get a copy; copy a map or slice and you share its contents.",
      },
    ],
  },
};

function draw(scenario, step) {
  const sc = SCENARIOS[scenario];
  const scene = [];
  const frames = step.frames ?? ["module"];
  const slots = step.slots ?? [];
  const objs = step.objs ?? [];

  // Lay out frames top to bottom; each frame holds its slots.
  const pos = {};
  let y = 56;
  frames.forEach((label, f) => {
    const mine = slots.filter((s) => (s.frame ?? 0) === f);
    const h = Math.max(1, mine.length) * ROW + 12;
    scene.push({ k: "box", id: `frame${f}`, x: FRAME_X, y, w: FRAME_W, h, label: f === 0 && !scenario.startsWith("python") ? "stack: main()" : `stack: ${label}`, variant: "outline" });
    mine.forEach((s, i) => {
      pos[s.id] = { x: SLOT_X, y: y + 29 + i * ROW };
    });
    y += h + 28;
  });
  scene.push({ k: "text", id: "heapLabel", x: OBJ_X - OBJ_W / 2, y: 46, text: sc.heap, variant: "muted", anchor: "start", size: 14 });

  const objY = {};
  objs.forEach((o, i) => {
    objY[o.id] = 88 + i * 72;
  });

  for (const s of slots) {
    const p = pos[s.id];
    scene.push({ k: "text", id: `name-${s.id}`, x: FRAME_X + 14, y: p.y, text: s.name, variant: "mono", anchor: "start", size: 18, state: s.state === "ghost" ? "muted" : s.state });
    scene.push({ k: "node", id: `slot-${s.id}`, shape: "rect", x: p.x, y: p.y, w: SLOT_W, h: SLOT_H, label: s.value ?? (s.to ? "ref" : ""), state: s.state });
    if (s.to && objY[s.to] != null) {
      scene.push({ k: "edge", id: `e-${s.id}`, x1: p.x + SLOT_W / 2, y1: p.y, x2: OBJ_X - OBJ_W / 2, y2: objY[s.to], arrow: true, state: s.state === "active" || s.state === "new" ? s.state : undefined });
    }
    if (s.ref && pos[s.ref]) {
      // Curve out into the gap right of the frame and back into the target.
      const t = pos[s.ref];
      const x = p.x + SLOT_W / 2 + 2;
      const bend = (t.y < p.y ? 1 : -1) * (18 + Math.abs(p.y - t.y) * 0.35);
      scene.push({ k: "edge", id: `r-${s.id}`, x1: x, y1: p.y, x2: x, y2: t.y, arrow: true, bend, dashed: true, state: s.state === "ghost" ? "muted" : s.state ?? "compare" });
    }
  }
  for (const o of objs) {
    scene.push({ k: "node", id: `obj-${o.id}`, shape: "rect", x: OBJ_X, y: objY[o.id], w: OBJ_W, h: OBJ_H, label: o.label, state: o.state, sub: o.sub });
  }
  if (!slots.length) scene.push({ k: "text", id: "empty", x: FRAME_X + 14, y: 85, text: "no variables yet", variant: "muted", anchor: "start", size: 15 });
  return scene;
}

function panels(step) {
  const slots = step.slots ?? [];
  const live = slots.filter((s) => s.state !== "ghost" && s.state !== "warn").length;
  const objs = (step.objs ?? []).filter((o) => o.state !== "ghost").length;
  return [
    { label: "Variables in use", value: live },
    { label: "Heap objects alive", value: objs },
  ];
}

export default {
  title: "What an assignment really does",
  size: [W, H],
  legend: [
    ["new", "just created"],
    ["active", "touched by this line"],
    ["compare", "borrowed"],
    ["ghost", "moved, ended or freed"],
  ],
  code: CODE,
  fields: [
    {
      name: "scenario",
      label: "Example",
      type: "select",
      value: "python-alias",
      options: [
        { value: "python-alias", label: "Python: two names, one list" },
        { value: "python-call", label: "Python: passing a list to a function" },
        { value: "rust-move", label: "Rust: moving ownership" },
        { value: "rust-borrow", label: "Rust: borrowing" },
        { value: "go-values", label: "Go: values, pointers and maps" },
      ],
    },
  ],
  runLabel: "Show",

  setup(params) {
    const scenario = SCENARIOS[params.scenario] ? params.scenario : "python-alias";
    let current = SCENARIOS[scenario].steps[0];
    const rec = new Recorder(() => draw(scenario, current));
    for (const step of SCENARIOS[scenario].steps) {
      current = step;
      rec.snap(step.text, { code: scenario, line: step.line || undefined, panels: panels(step) });
    }
    return { state: { scenario }, frames: rec.frames };
  },
};
