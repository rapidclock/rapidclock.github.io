// A tensor is a strip of memory plus a way of reading it: a start and one jump
// for each direction. The same twelve numbers, read as x, x.T, a slice, a
// reshape (which ruins the letter), and a view that no single jump can give.
import { Recorder } from "./engine.js";

const W = 640;
const H = 372;
const LETTER = new Set([0, 4, 8, 9, 10, 11]); // an L in a 3 x 4 picture
const SIZE = 42;
const GAP = 6;
const STRIP = { x: 34, y: 62 };
const GRID = { x: 34, y: 158 };

const VIEWS = {
  x: { name: "x", shape: [3, 4], jumps: [4, 1], start: 0 },
  t: { name: "x.T", shape: [4, 3], jumps: [1, 4], start: 0 },
  reshape: { name: "x.reshape(4, 3)", shape: [4, 3], jumps: [3, 1], start: 0 },
  slice: { name: "x[:, 1:3]", shape: [3, 2], jumps: [4, 1], start: 1 },
  view: { name: "x.T.view(12)", shape: [4, 3], jumps: [1, 4], start: 0, flat: true },
};

const CODE = [
  "for row in range(rows):",
  "  for col in range(cols):",
  "    place = (start",
  "      + row * row_jump",
  "      + col * col_jump)",
  "    show(memory[place])",
];

const stripX = (i) => STRIP.x + i * (SIZE + GAP) + SIZE / 2;
const shade = (value) => (LETTER.has(value) ? "path" : undefined);

function cell(id, x, y, label, state, extra = {}) {
  return { k: "node", id, shape: "rect", x, y, w: SIZE, h: SIZE - 4, label: String(label), state, ...extra };
}

function draw(view, v) {
  const scene = [{ k: "text", id: "t1", x: STRIP.x, y: 22, text: "Memory: one long strip", variant: "title", anchor: "start", size: 15 }];
  for (let i = 0; i < 12; i++) {
    const state = i === v.now ? "active" : shade(i);
    scene.push(cell(`m${i}`, stripX(i), STRIP.y, i, state, { sub: String(i) }));
  }
  if (v.from != null && v.now != null && v.from !== v.now) {
    scene.push({ k: "edge", id: "hop", x1: stripX(v.from), y1: STRIP.y - 20, x2: stripX(v.now), y2: STRIP.y - 20, bend: v.now > v.from ? -14 : 14, arrow: true, state: v.bad ? "warn" : "active" });
  }
  scene.push({ k: "text", id: "t2", x: GRID.x, y: GRID.y - 36, text: `What you see: ${view.flat ? "x.T" : view.name}`, variant: "title", anchor: "start", size: 15 });
  const [rows, cols] = view.shape;
  for (let r = 0; r < rows; r++) {
    for (let c = 0; c < cols; c++) {
      const value = v.grid[r]?.[c];
      const here = v.at && v.at[0] === r && v.at[1] === c;
      const x = GRID.x + c * (SIZE + GAP) + SIZE / 2;
      const y = GRID.y + r * (SIZE + GAP);
      scene.push(cell(`g${r}-${c}`, x, y, value ?? "", here ? "active" : value == null ? "ghost" : shade(value)));
    }
  }
  const left = 270;
  v.notes.forEach((line, i) => {
    scene.push({ k: "text", id: `n${i}`, x: left, y: GRID.y - 8 + i * 27, text: line.text, anchor: "start", variant: "mono", size: 15, state: line.state });
  });
  if (v.copy) {
    v.copy.forEach((value, i) => scene.push(cell(`c${i}`, stripX(i) * 0.6 + 254, GRID.y + 150, value, shade(value), { w: 26, h: 28 })));
  }
  return scene;
}

function rule(view) {
  const [rows, cols] = view.shape;
  return [
    { text: `shape     (${rows}, ${cols})` },
    { text: `start     ${view.start}` },
    { text: `row jump  ${view.jumps[0]}` },
    { text: `col jump  ${view.jumps[1]}` },
  ];
}

const INTRO = {
  x: "Twelve numbers lie in one strip. The label says: 3 rows, 4 columns, jump 4 for the next row and 1 for the next column. The coloured cells form a letter L, so that you can see whether the picture survives.",
  t: "The strip stays exactly as it was. Turning the grid only swaps the two jumps: now 1 leads to the next row and 4 to the next column.",
  reshape: "The shape will be the same as that of x.T. But reshape keeps the reading order and only changes where a row ends: every 3 numbers.",
  slice: "A slice copies nothing. It starts at place 1, keeps the jumps of x, and has only two columns.",
};
const END = {
  x: "Straight along the strip: a tensor that is read in this order is called contiguous. The L is there.",
  t: "The L has been tipped over and mirrored, but it's still an L: every number kept its neighbours. No number was moved in memory.",
  reshape: "Same shape as x.T, and the L is gone. Numbers that stood below each other don't any more. No error, no warning.",
  slice: "Six of the twelve numbers, and still the same strip. If you write into this slice, x changes too.",
};

function read(id, view) {
  const v = { grid: [], at: null, now: null, from: null, notes: rule(view) };
  const rec = new Recorder(() => draw(view, v));
  const [rows, cols] = view.shape;
  const panels = (place) => [{ label: "Place", value: place ?? "–" }];
  rec.snap(INTRO[id], { line: 1, panels: panels() });
  for (let r = 0; r < rows; r++) {
    v.grid[r] = [];
    for (let c = 0; c < cols; c++) {
      const place = view.start + r * view.jumps[0] + c * view.jumps[1];
      v.from = v.now;
      v.now = place;
      v.at = [r, c];
      v.grid[r][c] = place;
      const sum = `${view.start} + ${r} × ${view.jumps[0]} + ${c} × ${view.jumps[1]} = ${place}`;
      v.notes = [...rule(view), { text: sum, state: "active" }];
      rec.snap(
        c === 0 && r > 0
          ? `Row ${r} begins at place ${place}: ${r} row jump${r > 1 ? "s" : ""} of ${view.jumps[0]} from the start.`
          : `Row ${r}, column ${c}: ${sum}. Fetch the number at place ${place}.`,
        { line: c === 0 && r > 0 ? 4 : 5, panels: panels(place) },
      );
    }
  }
  v.at = v.now = v.from = null;
  v.notes = rule(view);
  rec.snap(END[id], { line: 6, panels: panels() });
  return rec.frames;
}

function fail(view) {
  const order = [];
  for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) order.push(r + 4 * c);
  const v = { grid: [0, 1, 2, 3].map((r) => [0, 1, 2].map((c) => r + 4 * c)), at: null, now: null, from: null, notes: [{ text: "wanted: one row of 12" }, { text: "start  0" }, { text: "jump   ?" }] };
  const rec = new Recorder(() => draw(view, v));
  rec.snap("view(12) wants to read x.T as one long row, without copying. A single row has a start and one jump. Which jump gives the order 0, 4, 8, 1, 5, 9 ...?", { line: 1 });
  const jumps = [];
  for (let i = 0; i < 4; i++) {
    v.from = v.now;
    v.now = order[i];
    v.at = [Math.floor(i / 3), i % 3];
    if (i) jumps.push(order[i] - order[i - 1]);
    v.bad = i === 3;
    v.notes = [{ text: "wanted: one row of 12" }, { text: "start  0" }, { text: `jumps  ${jumps.join(", ") || "?"}`, state: v.bad ? "warn" : undefined }];
    rec.snap(
      i === 0 ? "The first number is at place 0." : i < 3 ? `Then place ${order[i]}: a jump of 4.` : "Then place 1: a jump of -7. So one jump isn't enough. With 4 you would land on place 12, behind the end of the strip.",
      { line: 5 },
    );
  }
  v.now = v.from = v.at = null;
  v.notes = [{ text: "RuntimeError: view size is", state: "warn" }, { text: "not compatible with input", state: "warn" }, { text: "tensor's size and stride", state: "warn" }];
  rec.snap("view never copies, so it gives up and says why: the size you asked for doesn't fit the jumps (PyTorch calls them strides).", { line: 5 });
  v.notes = [{ text: "x.T.reshape(12): a new strip" }];
  v.copy = order;
  rec.snap("reshape helps itself: it copies the numbers into a new strip, in the order you see them. From then on it's a tensor of its own, and writing into it doesn't change x.", { line: 6 });
  return rec.frames;
}

export default {
  title: "One strip, many ways to read it",
  size: [W, H],
  legend: [
    ["path", "the letter L"],
    ["active", "being fetched"],
    ["warn", "doesn't fit"],
  ],
  code: CODE,
  fields: [
    {
      name: "view",
      label: "Read it as",
      type: "select",
      value: "x",
      options: Object.entries(VIEWS).map(([value, { name }]) => ({ value, label: name })),
    },
  ],
  runLabel: "Read",

  setup(params) {
    const id = VIEWS[params.view] ? params.view : "x";
    const view = VIEWS[id];
    return { state: {}, frames: view.flat ? fail(view) : read(id, view) };
  },
};
