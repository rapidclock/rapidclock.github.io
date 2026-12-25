// A graph with sliders, for the Mathematics track. One module serves many
// pages: `family` picks which curve is drawn and which sliders move it.
//   {% include viz.html type="function-plot" family="line" %}
//   {% include viz.html type="function-plot" family="quadratic" a="1" b="-2" c="-3" %}
// Both axes use the same scale, so that a slope of 1 looks like 45 degrees.
// A new family is one more entry in FAMILIES: its sliders, and a function
// that turns their values into curves, marked points, a caption and panels.
import { Recorder } from "./engine.js";

const W = 580;
const H = 410;
const BOX = { x: 40, y: 16, w: 500, h: 350 };
const VIEW = { x: [-10, 10], y: [-7, 7] };

const num = (v, d, lo, hi) => {
  const n = Number(v);
  return Number.isFinite(n) ? Math.max(lo, Math.min(hi, n)) : d;
};

/** 2.50 is shown as 2.5, -0 as 0, and a minus sign as a real minus. */
export function show(v, digits = 2) {
  if (!Number.isFinite(v)) return "undefined";
  const r = Number(v.toFixed(digits));
  return String(Object.is(r, -0) ? 0 : r).replace("-", "−");
}

/** "2x + 1", "−x − 3", "4": a line or any list of terms, written as people write it. */
export function terms(parts) {
  let out = "";
  for (const [coef, sym] of parts) {
    if (coef === 0) continue;
    const size = Math.abs(coef);
    const body = sym ? (size === 1 ? sym : `${show(size)}${sym}`) : show(size);
    if (!out) out = coef < 0 ? `−${body}` : body;
    else out += coef < 0 ? ` − ${body}` : ` + ${body}`;
  }
  return out || "0";
}

const sx = (v) => BOX.x + ((v - VIEW.x[0]) / (VIEW.x[1] - VIEW.x[0])) * BOX.w;
const sy = (v) => BOX.y + BOX.h - ((v - VIEW.y[0]) / (VIEW.y[1] - VIEW.y[0])) * BOX.h;
const inView = (x, y) => x >= VIEW.x[0] && x <= VIEW.x[1] && y >= VIEW.y[0] && y <= VIEW.y[1];

function grid() {
  const prims = [];
  for (let v = VIEW.x[0]; v <= VIEW.x[1]; v++) {
    if (v === 0) continue;
    prims.push({ k: "path", id: `gx${v}`, points: [[sx(v), sy(VIEW.y[0])], [sx(v), sy(VIEW.y[1])]], state: "muted", width: 1, opacity: 0.22 });
    if (v % 2 === 0) prims.push({ k: "text", id: `tx${v}`, x: sx(v), y: sy(0) + 13, text: show(v), size: 11, variant: "muted" });
  }
  for (let v = VIEW.y[0]; v <= VIEW.y[1]; v++) {
    if (v === 0) continue;
    prims.push({ k: "path", id: `gy${v}`, points: [[sx(VIEW.x[0]), sy(v)], [sx(VIEW.x[1]), sy(v)]], state: "muted", width: 1, opacity: 0.22 });
    if (v % 2 === 0) prims.push({ k: "text", id: `ty${v}`, x: sx(0) - 7, y: sy(v), text: show(v), size: 11, variant: "muted", anchor: "end" });
  }
  prims.push({ k: "edge", id: "xaxis", x1: sx(VIEW.x[0]), y1: sy(0), x2: sx(VIEW.x[1]) + 8, y2: sy(0), arrow: true, state: "muted" });
  prims.push({ k: "edge", id: "yaxis", x1: sx(0), y1: sy(VIEW.y[0]), x2: sx(0), y2: sy(VIEW.y[1]) - 8, arrow: true, state: "muted" });
  prims.push({ k: "text", id: "xname", x: sx(VIEW.x[1]) + 20, y: sy(0), text: "x", size: 14, variant: "mono" });
  prims.push({ k: "text", id: "yname", x: sx(0), y: sy(VIEW.y[1]) - 2, text: "y", size: 14, variant: "mono" });
  return prims;
}

/** The pieces of y = f(x) that lie inside the view, cut cleanly at its edges. */
function curve(id, f, state, { width = 2.5, dashed = false, opacity = 1, from = VIEW.x[0], to = VIEW.x[1] } = {}) {
  const [lo, hi] = VIEW.y;
  const n = 400;
  const pieces = [];
  let piece = [];
  let prev = null;
  const edge = (a, b) => {
    // The point between a (inside) and b (outside) that lies on the edge of the view.
    const bound = b[1] > hi ? hi : lo;
    const t = (bound - a[1]) / (b[1] - a[1]);
    return [a[0] + t * (b[0] - a[0]), bound];
  };
  for (let i = 0; i <= n; i++) {
    const x = from + ((to - from) * i) / n;
    const y = f(x);
    const here = Number.isFinite(y) ? [x, y] : null;
    const inside = here && y >= lo && y <= hi;
    const prevInside = prev && prev[1] >= lo && prev[1] <= hi;
    // A jump across the whole view between two neighbours is a break in the curve, not a steep stretch.
    const jump = here && prev && Math.abs(y - prev[1]) > (hi - lo) * 1.5;
    if (inside) {
      if (prev && !prevInside && !jump) piece.push(edge(here, prev));
      piece.push(here);
    } else {
      if (here && prevInside && !jump) piece.push(edge(prev, here));
      if (piece.length > 1) pieces.push(piece);
      piece = [];
    }
    prev = here;
  }
  if (piece.length > 1) pieces.push(piece);
  return pieces.map((pts, i) => ({ k: "path", id: `${id}-${i}`, points: pts.map(([x, y]) => [sx(x), sy(y)]), state, width, dashed, opacity }));
}

function mark(id, x, y, label, state, { dx = 10, dy = -12, anchor = "start" } = {}) {
  if (!inView(x, y)) return [];
  const flip = sx(x) > BOX.x + BOX.w - 110;
  return [
    { k: "dot", id: `${id}-d`, x: sx(x), y: sy(y), r: 5, state },
    { k: "text", id: `${id}-t`, x: sx(x) + (flip ? -dx : dx), y: sy(y) + dy, text: label, size: 13, variant: "mono", state, anchor: flip ? "end" : anchor },
  ];
}

const segment = (id, x1, y1, x2, y2, state, extra = {}) => ({ k: "path", id, points: [[sx(x1), sy(y1)], [sx(x2), sy(y2)]], state, width: 2, ...extra });
const note = (id, row, text, state) => ({ k: "text", id, x: BOX.x + 8, y: BOX.y + 12 + row * 20, text, size: 14, variant: "mono", state, anchor: "start" });

/* ------------------------------------------------------------------ */
/* Families                                                            */
/* ------------------------------------------------------------------ */

const slider = (name, label, min, max, step, value) => ({ name, label, type: "range", min, max, step, value, live: true, format: (v) => show(v) });

function line(p) {
  const m = num(p.m, 1, -4, 4);
  const b = num(p.b, 1, -6, 6);
  const prims = [...curve("line", (x) => m * x + b, "path")];
  // The slope triangle: one step to the right, m steps up.
  if (inView(1, b) && inView(1, b + m)) {
    prims.push(segment("run", 0, b, 1, b, "active"));
    prims.push({ k: "text", id: "run-t", x: sx(0.5), y: sy(b) + (m >= 0 ? 13 : -11), text: "1", size: 12, variant: "mono", state: "active" });
    if (m !== 0) {
      prims.push(segment("rise", 1, b, 1, b + m, "compare"));
      prims.push({ k: "text", id: "rise-t", x: sx(1) + 8, y: sy(b + m / 2), text: show(m), size: 12, variant: "mono", state: "compare", anchor: "start" });
    }
  }
  prims.push(...mark("yint", 0, b, `(0, ${show(b)})`, "done", { dx: -10, anchor: "end" }));
  let crossing = "";
  if (m === 0) crossing = b === 0 ? "It lies on the x-axis." : "It is flat, so it never reaches the x-axis: no x makes y equal to 0.";
  else {
    const root = -b / m;
    if (root !== 0) prims.push(...mark("xint", root, 0, `(${show(root)}, 0)`, "new", { dy: 16 }));
    crossing = `It crosses the x-axis where ${terms([[m, "x"], [b, ""]])} = 0, at x = ${show(root)}.`;
  }
  prims.push(note("eq", 0, `y = ${terms([[m, "x"], [b, ""]])}`, "path"));
  const slope = m === 0 ? "The slope is 0: y stays the same whatever x does." : `Each step of 1 to the right ${m > 0 ? "lifts" : "lowers"} the line by ${show(Math.abs(m))}. That number is the slope${m < 0 ? ", and it is negative because the line falls" : ""}.`;
  return {
    prims,
    caption: `${slope} At x = 0 the line is at height ${show(b)}, the y-intercept. ${crossing}`,
    panels: [{ label: "slope m", value: show(m) }, { label: "y-intercept b", value: show(b) }, { label: "x-intercept", value: m === 0 ? "none" : show(-b / m) }],
  };
}

function twoLines(p) {
  const m1 = num(p.m1, 1, -4, 4);
  const b1 = num(p.b1, -1, -6, 6);
  const m2 = num(p.m2, -0.5, -4, 4);
  const b2 = num(p.b2, 2, -6, 6);
  const prims = [...curve("first", (x) => m1 * x + b1, "path"), ...curve("second", (x) => m2 * x + b2, "new")];
  prims.push(note("eq1", 0, `y = ${terms([[m1, "x"], [b1, ""]])}`, "path"));
  prims.push(note("eq2", 1, `y = ${terms([[m2, "x"], [b2, ""]])}`, "new"));
  let caption;
  let answer;
  if (m1 === m2 && b1 === b2) {
    caption = "The two equations draw the same line. Every point on it makes both true, so there are infinitely many solutions.";
    answer = "every point";
  } else if (m1 === m2) {
    caption = `Both lines have slope ${show(m1)}, so they keep the same distance for ever and never meet. No pair (x, y) makes both equations true: the system has no solution.`;
    answer = "none";
  } else {
    const x = (b2 - b1) / (m1 - m2);
    const y = m1 * x + b1;
    prims.push(...mark("meet", x, y, `(${show(x)}, ${show(y)})`, "done"));
    caption = `The lines cross at x = ${show(x)}, y = ${show(y)}. That is the one pair of numbers that makes both equations true at once.${inView(x, y) ? "" : " It lies outside the picture."} To find it without a picture, set the two right-hand sides equal: ${terms([[m1, "x"], [b1, ""]])} = ${terms([[m2, "x"], [b2, ""]])}.`;
    answer = `(${show(x)}, ${show(y)})`;
  }
  return { prims, caption, panels: [{ label: "solution", value: answer }] };
}

function quadratic(p) {
  const a = num(p.a, 1, -2, 2);
  const b = num(p.b, -2, -6, 6);
  const c = num(p.c, -3, -6, 6);
  const f = (x) => a * x * x + b * x + c;
  const prims = [...curve("quad", f, "path")];
  prims.push(note("eq", 0, `y = ${terms([[a, "x²"], [b, "x"], [c, ""]])}`, "path"));
  if (a === 0) {
    return {
      prims,
      caption: "With a = 0 the x² term is gone, and what is left is a straight line. The bend of a parabola comes entirely from the x² term.",
      panels: [{ label: "b² − 4ac", value: "a = 0" }],
      };
  }
  const h = -b / (2 * a);
  const k = f(h);
  const disc = b * b - 4 * a * c;
  if (inView(h, 0)) prims.push(segment("axis", h, VIEW.y[0], h, VIEW.y[1], "muted", { dashed: true, width: 1.5 }));
  prims.push(...mark("vertex", h, k, `(${show(h)}, ${show(k)})`, "active", { dy: a > 0 ? 18 : -14 }));
  let roots;
  if (disc > 0) {
    const r1 = (-b - Math.sqrt(disc)) / (2 * a);
    const r2 = (-b + Math.sqrt(disc)) / (2 * a);
    const [lo, hi] = r1 < r2 ? [r1, r2] : [r2, r1];
    prims.push(...mark("r1", lo, 0, show(lo), "done", { dx: -10, dy: a > 0 ? -12 : 16, anchor: "end" }));
    prims.push(...mark("r2", hi, 0, show(hi), "done", { dy: a > 0 ? -12 : 16 }));
    roots = `b² − 4ac = ${show(disc)} is positive, so the curve crosses the x-axis twice, at x = ${show(lo)} and x = ${show(hi)}. They sit at equal distances left and right of the dashed line x = ${show(h)}.`;
  } else if (disc === 0) {
    prims.push(...mark("r1", h, 0, show(h), "done", { dy: a > 0 ? -12 : 16 }));
    roots = `b² − 4ac = 0, so the curve only touches the x-axis, at x = ${show(h)}. The two crossing points have merged into one.`;
  } else {
    roots = `b² − 4ac = ${show(disc)} is negative, so the curve never reaches the x-axis: no real x makes y equal to 0. Its ${a > 0 ? "lowest" : "highest"} point is at height ${show(k)}.`;
  }
  return {
    prims,
    caption: `${a > 0 ? "a is positive, so the parabola opens upward" : "a is negative, so the parabola opens downward"}, and it turns at (${show(h)}, ${show(k)}). ${roots}`,
    panels: [{ label: "turning point", value: `(${show(h)}, ${show(k)})` }, { label: "b² − 4ac", value: show(disc), state: disc < 0 ? "warn" : undefined }],
  };
}

function vertexForm(p) {
  const a = num(p.a, 1, -2, 2);
  const h = num(p.h, 2, -6, 6);
  const k = num(p.k, -3, -6, 6);
  const prims = [...curve("base", (x) => x * x, "muted", { width: 1.5, dashed: true }), ...curve("moved", (x) => a * (x - h) ** 2 + k, "path")];
  const inside = h === 0 ? "x" : h > 0 ? `(x − ${show(h)})` : `(x + ${show(-h)})`;
  const front = a === 1 ? "" : a === -1 ? "−" : show(a);
  prims.push(note("eq", 0, `y = ${front}${inside}²${k === 0 ? "" : k > 0 ? ` + ${show(k)}` : ` − ${show(-k)}`}`, "path"));
  prims.push(note("eq0", 1, "y = x²", "muted"));
  if (a !== 0) prims.push(...mark("vertex", h, k, `(${show(h)}, ${show(k)})`, "active", { dy: a > 0 ? 18 : -14 }));
  const shift = h === 0 ? "No shift sideways." : `${inside} is zero at x = ${show(h)}, so the turning point moves ${show(Math.abs(h))} to the ${h > 0 ? "right" : "left"}. The sign looks backwards and is not: you need a bigger x to feed the square the same number.`;
  const stretch = a === 0 ? "With a = 0 the curve is flattened into a horizontal line." : a === 1 ? "a = 1 keeps the shape." : `a = ${show(a)} ${Math.abs(a) > 1 ? "makes it narrower" : Math.abs(a) < 1 ? "makes it wider" : "keeps the width"}${a < 0 ? " and turns it upside down" : ""}.`;
  return {
    prims,
    caption: `The dashed curve is y = x². ${shift} ${stretch} ${k === 0 ? "" : `Adding ${show(k)} ${k > 0 ? "lifts" : "lowers"} every point by ${show(Math.abs(k))}.`} The turning point is at (${show(h)}, ${show(k)}), read straight off the formula.`,
    panels: [{ label: "turning point (h, k)", value: `(${show(h)}, ${show(k)})` }],
  };
}

const FAMILIES = {
  line: {
    title: "A straight line: y = mx + b",
    fields: [slider("m", "slope m", -4, 4, 0.25, 1), slider("b", "y-intercept b", -6, 6, 0.5, 1)],
    build: line,
  },
  "two-lines": {
    title: "Two equations, two lines",
    fields: [slider("m1", "first: slope", -4, 4, 0.25, 1), slider("b1", "first: intercept", -6, 6, 0.5, -1), slider("m2", "second: slope", -4, 4, 0.25, -0.5), slider("b2", "second: intercept", -6, 6, 0.5, 2)],
    build: twoLines,
  },
  quadratic: {
    title: "A parabola: y = ax² + bx + c",
    fields: [slider("a", "a", -2, 2, 0.25, 1), slider("b", "b", -6, 6, 0.5, -2), slider("c", "c", -6, 6, 0.5, -3)],
    build: quadratic,
  },
  vertex: {
    title: "A parabola from its turning point: y = a(x − h)² + k",
    fields: [slider("a", "a", -2, 2, 0.25, 1), slider("h", "h", -6, 6, 0.5, 2), slider("k", "k", -6, 6, 0.5, -3)],
    build: vertexForm,
  },
};

const pick = (params) => FAMILIES[params.family] || FAMILIES.line;

function frames(family, params) {
  const built = family.build(params);
  const rec = new Recorder(() => [...grid(), ...built.prims]);
  rec.snap(built.caption, { panels: built.panels });
  return { state: null, frames: rec.frames };
}

export default {
  title: FAMILIES.line.title,
  size: [W, H],
  layout: "wide",
  legend: false,
  fields: FAMILIES.line.fields,
  runLabel: "Draw",

  // The page chooses the family: family="quadratic" in the include.
  configure(params) {
    const family = pick(params);
    return { title: family.title, fields: family.fields, setup: (values) => frames(family, values) };
  },

  setup(params) {
    return frames(FAMILIES.line, params);
  },
};
