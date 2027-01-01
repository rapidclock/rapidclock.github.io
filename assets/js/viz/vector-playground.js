// Vectors in the plane. Add mode: a + b and b - a. Dot-product mode: two arrows, the projection of b
// onto a, and a bar whose length is a · b. Matrix mode: a 2x2 matrix moves
// every point of a grid, with presets for rotate, stretch, shear, flip and
// squash.
import { Recorder } from "./engine.js";
import { fmt, num } from "./ml-common.js";

const O = { x: 160, y: 160 };
const S = 46; // pixels per unit
const PRESETS = {
  rotate: [0, -1, 1, 0],
  stretch: [2, 0, 0, 1],
  shear: [1, 1, 0, 1],
  flip: [-1, 0, 0, 1],
  squash: [1, 1, 0.5, 0.5],
  identity: [1, 0, 0, 1],
};

const px = (x) => O.x + x * S;
const py = (y) => O.y - y * S;

function axes() {
  const prims = [];
  for (let k = -3; k <= 3; k++) {
    const w = k === 0 ? 1.5 : 1;
    const state = k === 0 ? undefined : "muted";
    prims.push({ k: "path", id: `gx${k}`, points: [[px(k), py(-3.2)], [px(k), py(3.2)]], state, width: w });
    prims.push({ k: "path", id: `gy${k}`, points: [[px(-3.2), py(k)], [px(3.2), py(k)]], state, width: w });
  }
  prims.push({ k: "text", id: "lx", x: px(3.2) + 10, y: O.y, text: "x", size: 12, variant: "muted" });
  prims.push({ k: "text", id: "ly", x: O.x + 12, y: py(3.2) + 2, text: "y", size: 12, variant: "muted" });
  return prims;
}

const vec = (id, x, y, state, name) => [
  { k: "edge", id, x1: O.x, y1: O.y, x2: px(x), y2: py(y), arrow: true, state },
  { k: "text", id: `${id}-n`, x: px(x) + (x >= 0 ? 12 : -12), y: py(y) - 10, text: name, size: 16, variant: "mono", state },
];

function dotMode(params) {
  const a = [num(params.ax, 2), num(params.ay, 1)];
  const b = [num(params.bx, 1), num(params.by, 2)];
  const d = a[0] * b[0] + a[1] * b[1];
  const la = Math.hypot(...a);
  const lb = Math.hypot(...b);
  const cos = la && lb ? d / (la * lb) : 0;
  const angle = (Math.acos(Math.max(-1, Math.min(1, cos))) * 180) / Math.PI;
  const t = la ? d / (la * la) : 0;
  const proj = [a[0] * t, a[1] * t];
  const draw = () => {
    const scene = axes();
    scene.push({ k: "path", id: "proj", points: [[O.x, O.y], [px(proj[0]), py(proj[1])]], state: d >= 0 ? "done" : "warn", width: 6 });
    scene.push({ k: "edge", id: "drop", x1: px(b[0]), y1: py(b[1]), x2: px(proj[0]), y2: py(proj[1]), dashed: true, state: "muted" });
    scene.push(...vec("a", ...a, "active", "a"), ...vec("b", ...b, "compare", "b"));
    // The dot product as a bar on the right, from -10 to 10.
    const bx = 455;
    const by = 160;
    const w = Math.max(-1, Math.min(1, d / 10)) * 125;
    scene.push({ k: "edge", id: "bar-axis", x1: bx - 125, y1: by + 22, x2: bx + 125, y2: by + 22, state: "muted" });
    scene.push({ k: "text", id: "bar-0", x: bx, y: by + 38, text: "0", size: 11, variant: "muted" });
    scene.push({ k: "box", id: "bar", x: Math.min(bx, bx + w) + 0.01, y: by - 8, w: Math.abs(w) + 0.01, h: 28, state: d >= 0 ? "done" : "warn" });
    scene.push({ k: "text", id: "bar-l", x: bx, y: by - 26, text: `a · b = ${fmt(d)}`, size: 18, variant: "mono" });
    scene.push({ k: "text", id: "cos-l", x: bx, y: by + 72, text: `cosine = ${fmt(cos)}   angle = ${fmt(angle, 0)}°`, size: 14, variant: "mono" });
    scene.push({ k: "text", id: "len-l", x: bx, y: by + 96, text: `|a| = ${fmt(la)}   |b| = ${fmt(lb)}`, size: 14, variant: "mono" });
    return scene;
  };
  let how;
  if (!la || !lb) how = "One of the vectors has zero length, so the dot product is 0 and the cosine is undefined.";
  else if (Math.abs(cos) < 0.03) how = `b is at right angles to a, so the dot product is ${fmt(d)}: knowing one tells you nothing about the other.`;
  else if (cos > 0) how = `b points ${cos > 0.7 ? "mostly" : "partly"} along a, so the dot product is positive (${fmt(d)}). The green bar on a is b's shadow; the dot product is that shadow's length times |a|.`;
  else how = `b points ${cos < -0.7 ? "mostly" : "partly"} against a, so the dot product is negative (${fmt(d)}).`;
  const rec = new Recorder(draw);
  rec.snap(how, {
    line: 1,
    panels: [
      { label: "a · b", value: `${fmt(a[0], 1)}×${fmt(b[0], 1)} + ${fmt(a[1], 1)}×${fmt(b[1], 1)} = ${fmt(d)}` },
      { label: "cosine", value: fmt(cos), state: cos > 0.03 ? "done" : cos < -0.03 ? "warn" : undefined },
    ],
  });
  return rec.frames;
}

function addMode(params) {
  const a = [num(params.ax, 2), num(params.ay, 1)];
  const b = [num(params.bx, 1), num(params.by, 2)];
  const plus = [a[0] + b[0], a[1] + b[1]];
  const minus = [b[0] - a[0], b[1] - a[1]];
  const st = { step: 0 };
  const seg = (id, p, q, state, extra = {}) => ({ k: "edge", id, x1: px(p[0]), y1: py(p[1]), x2: px(q[0]), y2: py(q[1]), arrow: true, state, ...extra });
  const line = (y, text, state) => ({ k: "text", id: `t${y}`, x: 350, y, text, size: 15, variant: "mono", anchor: "start", state });
  const pair = (v) => `(${fmt(v[0], 1)}, ${fmt(v[1], 1)})`;
  const rec = new Recorder(() => {
    const scene = [...axes(), ...vec("a", ...a, "active", "a"), ...vec("b", ...b, "compare", "b")];
    scene.push(line(80, `a = ${pair(a)}`, "active"), line(106, `b = ${pair(b)}`, "compare"));
    if (st.step === 1) scene.push(seg("copy", a, plus, "compare", { dashed: true }), seg("sum", [0, 0], plus, "done"), line(146, `a + b = ${pair(plus)}`, "done"));
    if (st.step === 2) scene.push(seg("diff", a, b, "new"), line(146, `b − a = ${pair(minus)}`, "new"), line(172, `distance = ${fmt(Math.hypot(...minus))}`, "new"));
    return scene;
  });
  rec.snap("Two vectors, drawn as arrows from the centre.", { line: 1 });
  st.step = 1;
  rec.snap(`Add: walk along a, then along b. You end at ${pair(plus)}, which is just the matching numbers added up.`, { line: 1 });
  st.step = 2;
  rec.snap(`Subtract: b − a is the step that takes you from the tip of a to the tip of b. Its length, ${fmt(Math.hypot(...minus))}, is the distance between the two points.`, { line: 2 });
  return rec.frames;
}

function matrixMode(params) {
  const m = ["m11", "m12", "m21", "m22"].map((k, i) => num(params[k], PRESETS.identity[i], -2, 2));
  const apply = ([x, y]) => [m[0] * x + m[1] * y, m[2] * x + m[3] * y];
  const pts = [];
  for (let x = -2; x <= 2; x += 0.5) for (let y = -2; y <= 2; y += 0.5) pts.push([x, y]);
  const square = [[0, 0], [1, 0], [1, 1], [0, 1]];
  const st = { moved: false };
  const draw = () => {
    const scene = axes();
    const f = st.moved ? apply : (p) => p;
    pts.forEach((p, i) => {
      const [x, y] = f(p);
      scene.push({ k: "dot", id: `p${i}`, x: px(x), y: py(y), r: 2.6, state: "path" });
    });
    scene.push({ k: "path", id: "sq", points: square.map((p) => f(p)).map(([x, y]) => [px(x), py(y)]), closed: true, fill: true, state: "new" });
    const e1 = f([1, 0]);
    const e2 = f([0, 1]);
    scene.push(...vec("e1", ...e1, "active", "x̂"), ...vec("e2", ...e2, "compare", "ŷ"));
    const mx = 390;
    scene.push({ k: "text", id: "M", x: mx - 40, y: 120, text: "M =", size: 18, variant: "mono" });
    scene.push({ k: "text", id: "m-top", x: mx + 50, y: 106, text: `[ ${fmt(m[0], 1)}  ${fmt(m[1], 1)} ]`, size: 18, variant: "mono" });
    scene.push({ k: "text", id: "m-bot", x: mx + 50, y: 134, text: `[ ${fmt(m[2], 1)}  ${fmt(m[3], 1)} ]`, size: 18, variant: "mono" });
    const det = m[0] * m[3] - m[1] * m[2];
    scene.push({ k: "text", id: "det", x: mx + 30, y: 186, text: `area of the square: ${fmt(Math.abs(det))}`, size: 14, variant: "mono", state: Math.abs(det) < 1e-9 ? "warn" : undefined });
    scene.push({ k: "text", id: "cols", x: mx + 30, y: 214, text: `x̂ lands on (${fmt(m[0], 1)}, ${fmt(m[2], 1)})`, size: 13, variant: "muted" });
    scene.push({ k: "text", id: "cols2", x: mx + 30, y: 236, text: `ŷ lands on (${fmt(m[1], 1)}, ${fmt(m[3], 1)})`, size: 13, variant: "muted" });
    return scene;
  };
  const rec = new Recorder(draw);
  rec.snap("Every dot is a point p. The shaded square has corners (0,0), (1,0), (1,1) and (0,1). Press Play to multiply every point by M.", { line: 1 });
  st.moved = true;
  const det = m[0] * m[3] - m[1] * m[2];
  const note =
    Math.abs(det) < 1e-9
      ? "The whole plane has been squashed onto a line: the square has no area left. Many different points now land on the same spot, so you cannot work out where they started. Information is lost."
      : det < 0
        ? "The square has been flipped over (its corners now run the other way round). Each point moved, but no two points landed on the same spot, so the move can be undone."
        : "Every point moved by the same rule, p → M p. Straight lines stay straight and the grid stays evenly spaced: that is what makes the move linear. Watch where x̂ and ŷ land: they are the columns of M.";
  rec.snap(note, { line: 2 });
  return rec.frames;
}

export default {
  title: "Vectors, dot products and matrices",
  size: [600, 320],
  layout: "wide",
  legend: [["active", "a (or where x̂ lands)"], ["compare", "b (or where ŷ lands)"], ["done", "b's shadow on a"]],
  code: {
    add: ["a + b: add matching numbers", "b - a: the step from a to b"],
    dot: ["a · b = ax·bx + ay·by", "|a| = sqrt(a · a)", "cos = a · b / (|a| |b|)"],
    matrix: ["for each point p:", "  p' = M @ p"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "dot", options: [{ value: "dot", label: "Dot product" }, { value: "add", label: "Add and subtract" }, { value: "matrix", label: "Matrix as a machine" }] },
    ...["ax", "ay", "bx", "by"].map((name, i) => ({ name, label: name, type: "range", min: -3, max: 3, step: 0.1, value: [2, 1, 1, 2][i], live: true, when: { mode: ["dot", "add"] } })),
    {
      name: "preset",
      label: "Preset",
      type: "select",
      value: "shear",
      when: { mode: "matrix" },
      options: Object.entries({ rotate: "Rotate 90°", stretch: "Stretch x", shear: "Shear", flip: "Flip", squash: "Squash to a line", identity: "Do nothing" }).map(([value, label]) => ({
        value,
        label,
        sets: Object.fromEntries(["m11", "m12", "m21", "m22"].map((k, i) => [k, PRESETS[value][i]])),
      })),
    },
    ...["m11", "m12", "m21", "m22"].map((name, i) => ({ name, label: name, type: "range", min: -2, max: 2, step: 0.1, value: PRESETS.shear[i], live: true, when: { mode: "matrix" } })),
  ],
  setup(params) {
    const key = params.mode === "matrix" || params.mode === "add" ? params.mode : "dot";
    const frames = key === "matrix" ? matrixMode(params) : key === "add" ? addMode(params) : dotMode(params);
    frames.forEach((f) => (f.code = key));
    return { state: null, frames };
  },
};
