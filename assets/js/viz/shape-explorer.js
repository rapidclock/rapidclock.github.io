// NumPy shapes. Broadcast mode lines two shapes up from the right, stretches
// the sizes of 1 and adds the arrays, or fails with NumPy's own error.
// Reduce mode collapses one axis of a (3, 4) grid with sum, mean, max or
// argmax, with and without keepdims.
import { Recorder } from "./engine.js";
import { fmt, grid } from "./ml-common.js";

const SHAPES = ["(2, 3)", "(3,)", "(2, 1)", "(1, 3)", "(2,)", "()"];
const GRID = [
  [3, 1, 4, 1],
  [5, 9, 2, 6],
  [5, 3, 5, 8],
];
const CELL = 40;
const GAP = 4;

function parseShape(s) {
  const inner = s.replace(/[()\s]/g, "");
  return inner ? inner.split(",").filter(Boolean).map(Number) : [];
}
const showShape = (sh) => (sh.length === 0 ? "()" : sh.length === 1 ? `(${sh[0]},)` : `(${sh.join(", ")})`);
const npShape = (sh) => (sh.length === 1 ? `(${sh[0]},)` : `(${sh.join(",")})`);

// Values of an array of a given shape, as a 2-D list of rows for drawing.
function values(shape, base, step) {
  const rows = shape.length === 2 ? shape[0] : 1;
  const cols = shape.length === 0 ? 1 : shape[shape.length - 1];
  return Array.from({ length: rows }, (_, i) => Array.from({ length: cols }, (_, j) => base + step * (i * cols + j)));
}

function broadcastShape(a, b) {
  const n = Math.max(a.length, b.length);
  const out = [];
  const pairs = [];
  for (let k = 1; k <= n; k++) {
    const x = a[a.length - k];
    const y = b[b.length - k];
    const ok = x == null || y == null || x === y || x === 1 || y === 1;
    pairs.unshift({ x, y, ok });
    out.unshift(x == null ? y : y == null ? x : Math.max(x, y));
  }
  return { out, pairs, ok: pairs.every((p) => p.ok) };
}

// Read an array value at a broadcast position (i, j) of the result.
function at(vals, shape, i, j) {
  const rows = shape.length === 2 ? shape[0] : 1;
  const cols = shape.length === 0 ? 1 : shape[shape.length - 1];
  return vals[rows === 1 ? 0 : i][cols === 1 ? 0 : j];
}

function setupBroadcast(params) {
  const sa = parseShape(params.a);
  const sb = parseShape(params.b);
  const A = values(sa, 1, 1);
  const B = values(sb, 10, 10);
  const { out, pairs, ok } = broadcastShape(sa, sb);
  const R = out.length === 2 ? out[0] : 1;
  const C = out.length === 0 ? 1 : out[out.length - 1];
  const st = { stretched: false, result: null };

  const draw = () => {
    const scene = [];
    const ax = 20;
    const bx = 230;
    const rx = 440;
    const y0 = 60;
    const stretchedA = st.stretched ? Array.from({ length: R }, (_, i) => Array.from({ length: C }, (_, j) => at(A, sa, i, j))) : A;
    const stretchedB = st.stretched ? Array.from({ length: R }, (_, i) => Array.from({ length: C }, (_, j) => at(B, sb, i, j))) : B;
    const copied = (sh, i, j) => {
      const rows = sh.length === 2 ? sh[0] : 1;
      const cols = sh.length === 0 ? 1 : sh[sh.length - 1];
      return i >= rows || j >= cols;
    };
    scene.push(...grid("a", stretchedA, { x: ax, y: y0, size: CELL, gap: GAP, title: `a  ${showShape(sa)}`, state: (i, j) => (st.stretched && copied(sa, i, j) ? "new" : "active") }));
    scene.push({ k: "text", id: "plus", x: ax + 3 * (CELL + GAP) + 24, y: y0 + CELL, text: "+", size: 22 });
    scene.push(...grid("b", stretchedB, { x: bx, y: y0, size: CELL, gap: GAP, title: `b  ${showShape(sb)}`, state: (i, j) => (st.stretched && copied(sb, i, j) ? "new" : "compare") }));
    if (st.result) {
      scene.push({ k: "text", id: "eq", x: bx + 3 * (CELL + GAP) + 24, y: y0 + CELL, text: "=", size: 22 });
      scene.push(...grid("r", st.result, { x: rx, y: y0, size: CELL, gap: GAP, title: `a + b  ${showShape(out)}`, state: () => "done" }));
    }
    // The shapes lined up from the right.
    const lx = 150;
    scene.push({ k: "text", id: "al-t", x: 20, y: 200, text: "Line the shapes up from the right:", anchor: "start", size: 13, variant: "muted" });
    pairs.forEach((p, k) => {
      const x = lx + 120 + k * 70;
      const state = undefined;
      scene.push({ k: "text", id: `pa${k}`, x, y: 232, text: p.x == null ? "·" : String(p.x), size: 18, variant: "mono", state });
      scene.push({ k: "text", id: `pb${k}`, x, y: 262, text: p.y == null ? "·" : String(p.y), size: 18, variant: "mono", state });
    });
    scene.push({ k: "text", id: "la", x: lx + 60, y: 232, text: "a", size: 14, variant: "muted" });
    scene.push({ k: "text", id: "lb", x: lx + 60, y: 262, text: "b", size: 14, variant: "muted" });
    return scene;
  };
  const panels = (res) => [
    { label: "a", value: showShape(sa) },
    { label: "b", value: showShape(sb) },
    { label: "a + b", value: res, state: res.startsWith("error") ? "warn" : undefined },
  ];
  const rec = new Recorder(draw);
  rec.snap(`Two arrays: a has shape ${showShape(sa)} and b has shape ${showShape(sb)}. To add them, NumPy first checks the shapes.`, { line: 1, panels: panels("?") });
  for (let k = pairs.length - 1; k >= 0; k--) {
    const p = pairs[k];
    const reason = p.x == null || p.y == null ? `one side has no axis here, which counts as size 1, so it stretches to ${p.x ?? p.y}` : p.x === p.y ? `both are ${p.x}, so they match` : p.x === 1 || p.y === 1 ? `one is 1, so it stretches to ${Math.max(p.x, p.y)}` : `${p.x} and ${p.y} are different and neither is 1`;
    rec.frames.push({ scene: drawChecked(draw, pairs, k), caption: `Pair ${pairs.length - k} from the right: ${reason}.`, line: p.ok ? (p.x === p.y ? 3 : 5) : 6, panels: panels("?") });
    if (!p.ok) break;
  }
  if (!pairs.length) {
    rec.snap("Both are single numbers (shape ()), so there is nothing to line up.", { line: 1, panels: panels("?") });
  }
  if (!ok) {
    const fix = sa.length === 2 && sb.length === 1 && sb[0] === sa[0] ? `Give b the shape (${sb[0]}, 1), for example with b[:, None] or keepdims=True, so it stretches along the columns instead.` : "Reshape one of them so each pair of sizes is equal or 1.";
    rec.frames.push({ scene: drawChecked(draw, pairs, 0, true), caption: `NumPy refuses: "ValueError: operands could not be broadcast together with shapes ${npShape(sa)} ${npShape(sb)}". ${fix}`, line: 6, panels: panels("error") });
    return { state: null, frames: rec.frames };
  }
  st.stretched = true;
  rec.frames.push({ scene: drawChecked(draw, pairs, 0), caption: `Every pair fits, so the result has shape ${showShape(out)}. Sizes of 1 (and missing axes) are stretched by repeating the values; the violet cells are those repeats. NumPy does this without copying any memory.`, line: 6, panels: panels(showShape(out)) });
  st.result = Array.from({ length: R }, (_, i) => Array.from({ length: C }, (_, j) => at(A, sa, i, j) + at(B, sb, i, j)));
  rec.frames.push({ scene: drawChecked(draw, pairs, 0), caption: `Now the shapes match, so the addition happens entry by entry: ${showShape(out)} in, ${showShape(out)} out.`, line: 7, panels: panels(showShape(out)) });
  return { state: null, frames: rec.frames };
}

// Draw with pairs from index `from` to the end coloured by whether they fit.
function drawChecked(draw, pairs, from, failAll = false) {
  const scene = draw();
  pairs.forEach((p, k) => {
    if (k < from && !failAll) return;
    const state = p.ok ? "done" : "warn";
    for (const prim of scene) if (prim.id === `pa${k}` || prim.id === `pb${k}`) prim.state = state;
  });
  return scene;
}

function setupReduce(params) {
  const op = params.op;
  const axis = params.axis;
  const keep = params.keepdims === "on";
  const st = { hot: () => false, result: null, resultShape: "" };
  const R = GRID.length;
  const C = GRID[0].length;
  const reduce = (xs) => {
    if (op === "sum") return xs.reduce((a, b) => a + b, 0);
    if (op === "mean") return xs.reduce((a, b) => a + b, 0) / xs.length;
    if (op === "max") return Math.max(...xs);
    return xs.indexOf(Math.max(...xs));
  };
  const draw = () => {
    const scene = grid("g", GRID, { x: 70, y: 60, size: CELL + 4, gap: GAP, title: "m  (3, 4)", state: (i, j) => (st.hot(i, j) ? "active" : undefined) });
    scene.push({ k: "text", id: "ax0", x: 62, y: 125, text: "axis 0 ↓", size: 12, variant: "muted", anchor: "end" });
    scene.push({ k: "text", id: "ax1", x: 70, y: 210, text: "axis 1 →", size: 12, variant: "muted", anchor: "start" });
    if (st.result) {
      const dec = op === "mean" ? 2 : 0;
      scene.push(...grid("res", st.result, { x: 330, y: 60, size: CELL + 4, gap: GAP, title: `m.${op}(${axis === "none" ? "" : `axis=${axis}`}${keep ? `${axis === "none" ? "" : ", "}keepdims=True` : ""})  ${st.resultShape}`, state: () => "done", label: (i, j, v) => fmt(v, dec) }));
    }
    return scene;
  };
  const rec = new Recorder(draw);
  const what = { sum: "adds up", mean: "averages", max: "takes the largest of", argmax: "finds the position of the largest of" }[op];
  rec.snap(`A (3, 4) grid. A reduction ${what} the numbers along one axis and squashes that axis away.`, { line: 1, panels: [{ label: "in", value: "(3, 4)" }, { label: "out", value: "?" }] });
  let shape;
  let res;
  if (axis === "none") {
    st.hot = () => true;
    const all = GRID.flat();
    res = [[reduce(all)]];
    shape = keep ? "(1, 1)" : "()";
    rec.snap(`With no axis, every entry takes part: one number comes out.${op === "argmax" ? " argmax counts positions in the flattened grid, row by row." : ""}`, { line: 2, panels: [{ label: "in", value: "(3, 4)" }, { label: "out", value: "?" }] });
  } else if (axis === "0") {
    res = [[]];
    for (let j = 0; j < C; j++) {
      st.hot = (i, jj) => jj === j;
      res[0].push(reduce(GRID.map((r) => r[j])));
      st.result = res.map((r) => r.slice());
      st.resultShape = "…";
      rec.snap(`axis=0 runs down the rows, so each column becomes one number: column ${j} gives ${fmt(res[0][j], op === "mean" ? 2 : 0)}.`, { line: 3, panels: [{ label: "in", value: "(3, 4)" }, { label: "out", value: "?" }] });
    }
    shape = keep ? "(1, 4)" : "(4,)";
  } else {
    res = [];
    for (let i = 0; i < R; i++) {
      st.hot = (ii) => ii === i;
      res.push([reduce(GRID[i])]);
      st.result = res.map((r) => r.slice());
      st.resultShape = "…";
      rec.snap(`axis=1 runs along each row, so each row becomes one number: row ${i} gives ${fmt(res[i][0], op === "mean" ? 2 : 0)}.`, { line: 3, panels: [{ label: "in", value: "(3, 4)" }, { label: "out", value: "?" }] });
    }
    shape = keep ? "(3, 1)" : "(3,)";
  }
  st.hot = () => false;
  st.result = res;
  st.resultShape = shape;
  const note = keep
    ? axis === "1"
      ? "keepdims=True leaves the squashed axis as size 1, so the result still lines up with m: m - m.mean(axis=1, keepdims=True) subtracts each row's mean from that row."
      : "keepdims=True leaves the squashed axis in place with size 1, so the result still broadcasts against the original grid."
    : axis === "1"
      ? "Without keepdims the axis is gone. The shape (3,) lines up with the 4 columns of m from the right, so m - m.mean(axis=1) fails: 3 against 4."
      : axis === "0"
        ? "Without keepdims the axis is gone. (4,) still lines up with m's 4 columns from the right, so subtracting the column means happens to work."
        : "With no axis and no keepdims, the result is a single number, shape ().";
  rec.snap(`Result shape ${shape}. ${note}`, { line: keep ? 5 : 4, panels: [{ label: "in", value: "(3, 4)" }, { label: "out", value: shape, state: "done" }] });
  return { state: null, frames: rec.frames };
}

export default {
  title: "Shapes, broadcasting and reductions",
  size: [640, 300],
  layout: "wide",
  legend: [["active", "a, or the cells being reduced"], ["compare", "b"], ["new", "stretched copies"], ["done", "result"], ["warn", "sizes that do not fit"]],
  code: {
    broadcast: ["line shapes up from right", "for each pair (m, n):", "  equal: keep it", "  one is 1 or missing:", "    stretch it", "  else: error", "add entry by entry"],
    reduce: ["pick an axis", "none: use every entry", "else: combine along it", "drop the axis", "keepdims: leave size 1"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "broadcast", options: [{ value: "broadcast", label: "Broadcast a + b" }, { value: "reduce", label: "Reduce a grid" }] },
    { name: "a", label: "a", type: "select", value: "(2, 3)", when: { mode: "broadcast" }, options: SHAPES.map((s) => ({ value: s, label: s })) },
    { name: "b", label: "b", type: "select", value: "(3,)", when: { mode: "broadcast" }, options: SHAPES.map((s) => ({ value: s, label: s })) },
    { name: "op", label: "Operation", type: "select", value: "mean", when: { mode: "reduce" }, options: ["sum", "mean", "max", "argmax"].map((o) => ({ value: o, label: o })) },
    { name: "axis", label: "axis", type: "select", value: "1", when: { mode: "reduce" }, options: [{ value: "0", label: "0" }, { value: "1", label: "1" }, { value: "none", label: "none" }] },
    { name: "keepdims", label: "keepdims", type: "select", value: "on", when: { mode: "reduce" }, options: [{ value: "on", label: "True" }, { value: "off", label: "False" }] },
  ],
  setup(params) {
    const key = params.mode === "reduce" ? "reduce" : "broadcast";
    const out = key === "reduce" ? setupReduce(params) : setupBroadcast(params);
    out.frames.forEach((f) => (f.code = key));
    return out;
  },
};
