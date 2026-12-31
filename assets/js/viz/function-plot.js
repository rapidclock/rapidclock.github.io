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
  if (a === 0) {
    return {
      prims,
      caption: `With a = 0 the square is multiplied by 0, and nothing of the curve is left but the level line y = ${show(k)}. A level line has no turning point, and h has no effect any more: move it, and nothing happens.`,
      panels: [{ label: "turning point (h, k)", value: "none" }],
    };
  }
  prims.push(...mark("vertex", h, k, `(${show(h)}, ${show(k)})`, "active", { dy: a > 0 ? 18 : -14 }));
  const shift = h === 0 ? "No shift sideways." : `${inside} is zero at x = ${show(h)}, so the turning point moves ${show(Math.abs(h))} to the ${h > 0 ? "right" : "left"}. The sign looks backwards and is not: you need a bigger x to feed the square the same number.`;
  const stretch = a === 1 ? "a = 1 keeps the shape." : `a = ${show(a)} ${Math.abs(a) > 1 ? "makes it narrower" : Math.abs(a) < 1 ? "makes it wider" : "keeps the width"}${a < 0 ? " and turns it upside down" : ""}.`;
  return {
    prims,
    caption: `The dashed curve is y = x². ${shift} ${stretch} ${k === 0 ? "" : `Adding ${show(k)} ${k > 0 ? "lifts" : "lowers"} every point by ${show(Math.abs(k))}.`} The turning point is at (${show(h)}, ${show(k)}), read straight off the formula.`,
    panels: [{ label: "turning point (h, k)", value: `(${show(h)}, ${show(k)})` }],
  };
}

// A hump with a start, a peak and an end, so that every move can be followed by eye.
const HUMP = { from: 0, peak: [2, 3], to: 5 };
const hump = (x) => (x < HUMP.from || x > HUMP.to ? NaN : x <= 2 ? 1.5 * x : 5 - x);

function transform(p) {
  const a = num(p.a, 1, -2, 2);
  const b = num(p.b, 1, -2, 2);
  const h = num(p.h, 0, -6, 6);
  const k = num(p.k, 0, -4, 4);
  const prims = [...curve("base", hump, "muted", { width: 1.5, dashed: true, from: HUMP.from, to: HUMP.to })];
  const inner = h === 0 ? "x" : h > 0 ? `x − ${show(h)}` : `x + ${show(-h)}`;
  const inside = b === 1 ? inner : b === -1 ? (h === 0 ? "−x" : `−(${inner})`) : h === 0 ? `${show(b)}x` : `${show(b)}(${inner})`;
  const front = a === 1 ? "" : a === -1 ? "−" : `${show(a)}·`;
  const tail = k === 0 ? "" : k > 0 ? ` + ${show(k)}` : ` − ${show(-k)}`;
  prims.push(note("eq", 0, `y = ${front}f(${inside})${tail}`, "path"));
  prims.push(note("eq0", 1, "y = f(x)", "muted"));
  if (b === 0) {
    prims.push(...curve("moved", () => a * hump(0) + k, "path"));
    return {
      prims,
      caption: `With b = 0 the function is asked the same question for every x: "what is f(0)?". The answer never changes, so the graph is the level line y = ${show(a * hump(0) + k)}. All of the shape is lost.`,
      panels: [{ label: "peak", value: "none" }],
    };
  }
  const ends = [HUMP.from / b + h, HUMP.to / b + h].sort((u, v) => u - v);
  const g = (x) => a * hump(b * (x - h)) + k;
  prims.push(...curve("moved", g, "path", { from: Math.max(ends[0], VIEW.x[0]), to: Math.min(ends[1], VIEW.x[1]) }));
  if (a === 0) {
    return {
      prims,
      caption: `With a = 0 every height is multiplied by 0. What is left is a level piece at the height ${show(k)}, from x = ${show(ends[0])} to x = ${show(ends[1])}. The peak is gone, because no place is higher than another.`,
      panels: [
        { label: "peak", value: "none" },
        { label: "domain", value: `[${show(ends[0])}, ${show(ends[1])}]` },
        { label: "range", value: `only ${show(k)}` },
      ],
    };
  }
  const px = HUMP.peak[0] / b + h;
  const py = a * HUMP.peak[1] + k;
  prims.push(...mark("start", HUMP.from / b + h, k, "", "done"));
  prims.push(...mark("end", HUMP.to / b + h, k, "", "done"));
  prims.push(...mark("peak", px, py, `(${show(px)}, ${show(py)})`, "active", { dy: a >= 0 ? -12 : 18 }));
  const width = Math.abs(b) === 1 ? "" : Math.abs(b) > 1 ? `b = ${show(b)} squeezes the graph to 1/${show(Math.abs(b))} of its width` : `b = ${show(b)} stretches the graph to ${show(1 / Math.abs(b))} times its width`;
  const mirror = b < 0 ? (width ? " and mirrors it left to right" : "b = −1 mirrors the graph left to right") : "";
  const slide = h === 0 ? "" : `h = ${show(h)} then moves it ${show(Math.abs(h))} to the ${h > 0 ? "right" : "left"}`;
  const inWords = [width + mirror, slide].filter(Boolean).join(". ");
  const tall = a === 1 ? "" : `a = ${show(a)} multiplies every height by ${show(a)}${a < 0 ? ", which turns the graph upside down" : ""}`;
  const lift = k === 0 ? "" : `k = ${show(k)} then ${k > 0 ? "lifts" : "lowers"} it by ${show(Math.abs(k))}`;
  const outWords = [tall, lift].filter(Boolean).join(". ");
  const lowHigh = [k, a * HUMP.peak[1] + k].sort((u, v) => u - v);
  return {
    prims,
    caption: `The dashed curve is f, with its peak at (2, 3). ${inWords ? `Inside the brackets: ${inWords}. ` : ""}${outWords ? `Outside: ${outWords}. ` : ""}${inWords || outWords ? `The peak is now at (${show(px)}, ${show(py)}): its x is 2 ÷ ${show(b)} + ${show(h)}, its y is 3 × ${show(a)} + ${show(k)}.` : "Nothing has been changed yet. Move one slider at a time, and say where the peak will go before you look."}`,
    panels: [
      { label: "peak", value: `(${show(px)}, ${show(py)})` },
      { label: "domain", value: `[${show(ends[0])}, ${show(ends[1])}]` },
      { label: "range", value: `[${show(lowHigh[0])}, ${show(lowHigh[1])}]` },
    ],
  };
}

function polynomial(p) {
  const a = num(p.a, 0.25, -1, 1);
  const roots = [num(p.r1, -3, -6, 6), num(p.r2, 0, -6, 6), num(p.r3, 4, -6, 6)].sort((u, v) => u - v);
  const f = (x) => a * (x - roots[0]) * (x - roots[1]) * (x - roots[2]);
  const prims = [...curve("poly", f, "path")];
  const factor = (r) => (r === 0 ? "x" : r > 0 ? `(x − ${show(r)})` : `(x + ${show(-r)})`);
  const front = a === 1 ? "" : a === -1 ? "−" : `${show(a)}·`;
  prims.push(note("eq", 0, `y = ${front}${roots.map(factor).join("")}`, "path"));
  if (a === 0) {
    return { prims, caption: "With a = 0 every output is 0, and the graph lies on the x-axis. The factors still say where the zeros would be. The number in front decides everything else.", panels: [{ label: "zeros", value: "every x" }] };
  }
  const distinct = [...new Set(roots)];
  const parts = distinct.map((r, i) => {
    const times = roots.filter((v) => v === r).length;
    prims.push(...mark(`root${i}`, r, 0, show(r), times === 2 ? "active" : "done", { dx: 6, dy: 16 }));
    if (times === 1) return `at x = ${show(r)} the graph crosses the axis`;
    if (times === 2) return `at x = ${show(r)} two zeros have met: the graph touches the axis and turns back without changing sign`;
    return `at x = ${show(r)} all three zeros have met: the graph flattens out, and then crosses`;
  });
  const far = a > 0 ? "Far to the right the graph climbs without end, and far to the left it falls without end" : "Far to the right the graph falls without end, and far to the left it climbs without end";
  return {
    prims,
    caption: `Each factor is zero at one x, and there the product is zero: ${parts.join("; ")}. ${far}, because for large x the product behaves like ${show(a)}x³.`,
    panels: [{ label: "zeros", value: distinct.map((r) => show(r)).join(", ") }, { label: "far right", value: a > 0 ? "up" : "down" }, { label: "far left", value: a > 0 ? "down" : "up" }],
  };
}

function rational(p) {
  const a = num(p.a, 2, -4, 4);
  const h = num(p.h, 1, -6, 6);
  const k = num(p.k, 1, -4, 4);
  const f = (x) => (x === h ? NaN : a / (x - h) + k);
  const prims = [
    segment("vert", h, VIEW.y[0], h, VIEW.y[1], "compare", { dashed: true, width: 1.5 }),
    segment("level", VIEW.x[0], k, VIEW.x[1], k, "new", { dashed: true, width: 1.5 }),
    ...curve("left", f, "path", { to: h - 0.02 }),
    ...curve("right", f, "path", { from: h + 0.02 }),
  ];
  const bottom = h === 0 ? "x" : h > 0 ? `(x − ${show(h)})` : `(x + ${show(-h)})`;
  const tail = k === 0 ? "" : k > 0 ? ` + ${show(k)}` : ` − ${show(-k)}`;
  prims.push(note("eq", 0, `y = ${show(a)}/${bottom}${tail}`, "path"));
  if (a === 0) {
    return { prims, caption: `With a = 0 the fraction is 0 wherever it exists, and the graph is the level line y = ${show(k)}. At x = ${show(h)} the formula still divides by 0, so that one point is missing.`, panels: [{ label: "zero", value: k === 0 ? "every x but one" : "none" }] };
  }
  let zero = "none";
  let zeroText = `The fraction ${show(a)}/${bottom} is never 0, so the curve never reaches the height ${show(k)}. Here that height is 0, and so there is no zero.`;
  if (k !== 0) {
    const z = h - a / k;
    zero = show(z);
    prims.push(...mark("zero", z, 0, show(z), "done", { dx: 6, dy: 16 }));
    zeroText = `The fraction is never 0, so the curve never reaches the height ${show(k)}. It crosses the x-axis where ${show(a)}/${bottom} = ${show(-k)}, at x = ${show(z)}.`;
  }
  return {
    prims,
    caption: `At x = ${show(h)} the bottom is 0, and the formula gives nothing: the curve breaks, and near that x it shoots off the picture, up on one side and down on the other. Far away from it the fraction shrinks towards 0, and the curve settles towards the height ${show(k)}. ${zeroText}`,
    panels: [{ label: "breaks at x =", value: show(h), state: "compare" }, { label: "settles towards y =", value: show(k), state: "new" }, { label: "zero", value: zero }],
  };
}

// The slope between two points of a curve, and what is left of it when they meet.
function chord(p) {
  const a = num(p.p, 2, -6, 6);
  const h = num(p.h, 4, -4, 4);
  const f = (x) => 0.25 * x * x - 4;
  const lineAt = (m) => (x) => f(a) + m * (x - a);
  const prims = [...curve("base", f, "path")];
  prims.push(note("eq", 16, "f(x) = 0.25x² − 4", "path"));
  const limit = a / 2;
  if (h === 0) {
    prims.push(...curve("touch", lineAt(limit), "done", { width: 1.5, dashed: true }));
    prims.push(...mark("one", a, f(a), `(${show(a)}, ${show(f(a))})`, "active", { dy: 18 }));
    return {
      prims,
      caption: `With h = 0 the two points are one point. The rise is 0, the run is 0, and 0/0 is not a number: the formula has nothing to say here. The dashed line is the one that the chords settle on from both sides. Its slope is ${show(limit)}.`,
      panels: [{ label: "slope of the chord", value: "0/0", state: "warn" }, { label: "the slopes settle on", value: show(limit), state: "done" }],
    };
  }
  const slope = (f(a + h) - f(a)) / h;
  prims.push(...curve("chord", lineAt(slope), "new", { width: 2 }));
  if (inView(a + h, f(a + h)) && inView(a + h, f(a))) {
    prims.push(segment("run", a, f(a), a + h, f(a), "muted", { width: 1.5 }), segment("rise", a + h, f(a), a + h, f(a + h), "compare", { width: 1.5 }));
  }
  prims.push(...mark("one", a, f(a), `(${show(a)}, ${show(f(a))})`, "active", { dy: 18 }));
  prims.push(...mark("two", a + h, f(a + h), `(${show(a + h)}, ${show(f(a + h), 3)})`, "new", { dy: 18 }));
  return {
    prims,
    caption: `From x = ${show(a)} to x = ${show(a + h)} the curve ${slope > 0 ? "rises" : slope < 0 ? "falls" : "ends at the height where it began, so the chord is level"}${slope === 0 ? "" : ` by ${show(Math.abs(f(a + h) - f(a)), 4)} over a stretch of ${show(Math.abs(h))}`}. The slope of the chord is ${show(slope, 4)}, which is ${show(limit)} ${h > 0 ? "+" : "−"} ${show(Math.abs(h) / 4, 4)}. Halve h, and the second part is halved.`,
    panels: [{ label: "slope of the chord", value: show(slope, 4), state: "new" }, { label: "the slopes settle on", value: show(limit), state: "done" }],
  };
}

// The area under a rising curve, held between two staircases.
function columns(p) {
  const n = Math.round(num(p.n, 4, 1, 64));
  const end = 8;
  const f = (x) => 0.1 * x * x;
  const w = end / n;
  let low = 0;
  let high = 0;
  const prims = [];
  const block = (id, k, height, state) => ({ k: "path", id, closed: true, fill: true, state, width: 1, points: [[sx(k * w), sy(0)], [sx(k * w), sy(height)], [sx((k + 1) * w), sy(height)], [sx((k + 1) * w), sy(0)]] });
  for (let k = 0; k < n; k++) {
    prims.push(block(`hi${k}`, k, f((k + 1) * w), "warn"));
    high += f((k + 1) * w) * w;
  }
  for (let k = 1; k < n; k++) {
    prims.push(block(`lo${k}`, k, f(k * w), "done"));
    low += f(k * w) * w;
  }
  prims.push(...curve("base", f, "path", { from: 0, to: end, width: 3 }));
  prims.push(note("eq", 0, "f(x) = 0.1x², from 0 to 8", "path"));
  prims.push(note("eq1", 1, `n = ${n}`, "muted"));
  return {
    prims,
    caption: `${n === 1 ? "One column" : `${n} columns`} of width ${show(w, 3)}. The low staircase holds ${show(low, 3)}, the high one ${show(high, 3)}, and the area under the curve lies between them. The gap is ${show(high - low, 3)}: the last height, 6.4, times the width of one column. Twice as many columns, half the gap.`,
    panels: [{ label: "too little", value: show(low, 3), state: "done" }, { label: "too much", value: show(high, 3), state: "warn" }, { label: "gap", value: show(high - low, 3) }],
  };
}

// An open point: the curve runs up to it and does not reach it.
const ring = (id, x, y, state) => ({ k: "path", id, closed: true, state, width: 2, points: Array.from({ length: 24 }, (_, i) => [sx(x) + 5 * Math.cos((i * Math.PI) / 12), sy(y) + 5 * Math.sin((i * Math.PI) / 12)]) });

// A jump, and a steep slope that looks like one until you zoom in.
function step(p) {
  const w = num(p.w, 0.05, 0, 1);
  const z = Math.round(num(p.z, 0, 0, 3));
  const zoom = 10 ** z;
  const unit = z === 0 ? "1" : `1/${zoom}`;
  const prims = [note("eq", 0, w === 0 ? "f(x) = 5x / |x|" : `f(x) = 5x / √(x² + ${show(w)}²)`, "path"), note("eq1", 1, `one step to the side: ${unit}`, "muted")];
  if (w === 0) {
    prims.push(...curve("left", () => -5, "path", { from: -10, to: -0.2 }), ...curve("right", () => 5, "path", { from: 0.2, to: 10 }));
    prims.push(ring("open-l", 0, -5, "warn"), ring("open-r", 0, 5, "warn"));
    return {
      prims,
      caption: "With w = 0 the function is −5 for every x below 0 and 5 for every x above 0. At x = 0 it has no value, because 0/0 is not a number. From the left the values settle on −5, from the right on 5. Two numbers, so there is no limit at 0. Zoom in as far as you like: the picture stays the same.",
      panels: [{ label: "from the left", value: "−5", state: "warn" }, { label: "from the right", value: "5", state: "warn" }, { label: "limit at 0", value: "none", state: "warn" }],
    };
  }
  const f = (x) => (5 * (x / zoom)) / Math.hypot(x / zoom, w);
  prims.push(...curve("base", f, "path"));
  prims.push(...mark("mid", 0, 0, "(0, 0)", "done", { dx: -12, dy: -14, anchor: "end" }));
  const steep = w * zoom;
  const looks = steep < 0.08 ? "At this zoom the fall takes less room than the line is thick, and the picture cannot be told from a jump. Zoom in." : steep < 1.5 ? "At this zoom you can see that the curve does not jump: it runs through (0, 0) in one piece." : "At this zoom only the middle of the slope is in the picture, and it looks like a straight line through (0, 0).";
  return {
    prims,
    caption: `With w = ${show(w)} the function has a value at 0, namely 0, and near 0 its values come as close to 0 as you like. So the limit at 0 is 0, from both sides. ${looks}`,
    panels: [{ label: "from the left", value: "0", state: "done" }, { label: "from the right", value: "0", state: "done" }, { label: "limit at 0", value: "0", state: "done" }],
  };
}

// A corner, and a tight bend that looks like one until you zoom in.
function bend(p) {
  const w = num(p.w, 0.05, 0, 1);
  const z = Math.round(num(p.z, 0, 0, 3));
  const zoom = 10 ** z;
  const unit = z === 0 ? "1" : `1/${zoom}`;
  // The window keeps its shape while it shrinks, so a slope on the screen is a true slope.
  const f = (x) => Math.hypot(x, w * zoom) - w * zoom - 5;
  const slope = f(1) + 5;
  const prims = [note("eq", 0, w === 0 ? "f(x) = |x|" : `f(x) = √(x² + ${show(w)}²)`, "path"), note("eq1", 1, `one step to the side: ${unit}`, "muted")];
  prims.push(...curve("base", f, "path"));
  prims.push(...curve("chord-l", (x) => -5 - slope * x, "new", { width: 1.5, dashed: true, from: -10, to: 0 }), ...curve("chord-r", (x) => -5 + slope * x, "new", { width: 1.5, dashed: true, from: 0, to: 10 }));
  prims.push({ k: "dot", id: "left-d", x: sx(-1), y: sy(f(-1)), r: 4, state: "new" }, { k: "dot", id: "right-d", x: sx(1), y: sy(f(1)), r: 4, state: "new" });
  prims.push(...mark("mid", 0, -5, "x = 0", w === 0 ? "warn" : "done", { dx: 12, dy: 16 }));
  if (w === 0) {
    return {
      prims,
      caption: "With w = 0 the function is |x|, drawn 5 lower so that it fits. The chord one step to the right has the slope 1, and the chord one step to the left has the slope −1, however short the step. Two numbers, so the difference quotient has no limit, and there is no derivative at 0. Zoom in as far as you like: the picture stays the same.",
      panels: [{ label: "chord to the left", value: "−1", state: "warn" }, { label: "chord to the right", value: "1", state: "warn" }, { label: "derivative at 0", value: "none", state: "warn" }],
    };
  }
  const round = w * zoom;
  const looks = round < 0.08 ? "At this zoom the bend takes less room than the line is thick, and the picture cannot be told from a corner. Zoom in." : round < 1.5 ? "At this zoom you can see that the curve turns round at the bottom, and the two dashed chords have begun to open." : "At this zoom only the bottom of the bend is in the picture. It is nearly level, and the two dashed chords are close to one level line.";
  return {
    prims,
    caption: `With w = ${show(w)} the curve is smooth. Over one step of ${unit} to the right the chord has the slope ${show(slope, 4)}, and to the left ${show(-slope, 4)}. As the step shrinks, both go to 0, so the derivative at 0 is 0. ${looks}`,
    panels: [{ label: "chord to the left", value: show(-slope, 4), state: "new" }, { label: "chord to the right", value: show(slope, 4), state: "new" }, { label: "derivative at 0", value: "0", state: "done" }],
  };
}

// A point walks along a curve, and the slope under it draws the graph of the derivative.
function trace(p) {
  const a = num(p.x, -3, -4.5, 4.5);
  const f = (x) => x ** 3 / 8 - 1.5 * x;
  const df = (x) => (3 * x * x) / 8 - 1.5;
  const m = df(a);
  const prims = [note("eq", 0, "f(x) = x³/8 − 1.5x", "path"), note("eq1", 1, "thin: its slope", "done")];
  prims.push(...curve("base", f, "path"));
  if (a > -4.5) prims.push(...curve("slopes", df, "done", { width: 1.8, from: -4.5, to: a }));
  prims.push(...curve("tangent", (x) => f(a) + m * (x - a), "new", { width: 1.5, dashed: true, from: a - 2.5, to: a + 2.5 }));
  prims.push(segment("drop", a, f(a), a, m, "muted", { width: 1, dashed: true }));
  prims.push(...mark("sl", a, m, `slope ${show(m)}`, "done", { dy: m < f(a) ? 18 : -14 }));
  prims.push({ k: "dot", id: "pt-d", x: sx(a), y: sy(f(a)), r: 5, state: "active" });
  const near = (v) => Math.abs(a - v) < 0.05;
  let caption;
  let doing = m > 0 ? "rising" : "falling";
  if (near(-2)) {
    caption = "The point is on the hilltop. The tangent line is level, so the slope is 0, and the thin curve crosses the axis here, coming from above. A hilltop of the function is a zero of its derivative.";
    doing = "level";
  } else if (near(2)) {
    caption = "The point is in the valley. The tangent line is level again, the slope is 0, and the thin curve crosses the axis from below. A valley of the function is a zero of its derivative too. What tells the two apart is the direction of the crossing.";
    doing = "level";
  } else if (near(0)) {
    caption = "This is the steepest place of the descent. The slope is −1.5, the lowest value that the thin curve reaches. The function itself is 0 here, and the thin curve takes no notice: a derivative reports how fast the function changes, not how large it is.";
  } else if (a < -2) {
    caption = `The function rises here, so its slope is positive and the thin curve is above the axis, at ${show(m)}. Towards the hilltop the climb gets gentler, and the thin curve comes down. A falling derivative does not mean a falling function.`;
  } else if (a < 2) {
    caption = `The function falls here, so its slope is negative and the thin curve is below the axis, at ${show(m)}. ${a < 0 ? "The descent is still getting steeper, and the thin curve is still sinking." : "The descent is getting gentler, and the thin curve is already rising, while the function still falls."}`;
  } else {
    caption = `The function rises again, more and more steeply. Its slope is ${show(m)}, and the thin curve climbs with it. On this stretch both curves go up, which they did not do together anywhere else.`;
  }
  return {
    prims,
    caption,
    panels: [{ label: "f(x)", value: show(f(a)), state: "active" }, { label: "slope at x", value: show(m), state: "done" }, { label: "the function is", value: doing, state: doing === "level" ? "new" : doing === "rising" ? "done" : "warn" }],
  };
}

function termwise(p) {
  const a = num(p.a, 0.1, -0.3, 0.3);
  const b = num(p.b, 0, -1, 1);
  const c = num(p.c, -1.2, -3, 3);
  const d = num(p.d, 1, -4, 4);
  const f = (x) => a * x ** 3 + b * x * x + c * x + d;
  const df = (x) => 3 * a * x * x + 2 * b * x + c;
  const tiny = (v) => Math.abs(v) < 1e-9;
  const prims = [
    note("eq", 0, `p(x) = ${terms([[a, "x³"], [b, "x²"], [c, "x"], [d, ""]])}`, "path"),
    note("eq1", 1, `p′(x) = ${terms([[3 * a, "x²"], [2 * b, "x"], [c, ""]])}`, "done"),
  ];
  prims.push(...curve("base", f, "path"));
  prims.push(...curve("slopes", df, "done", { width: 1.8 }));
  const level = (id, x) => {
    if (!inView(x, f(x))) return;
    prims.push(segment(`${id}-drop`, x, f(x), x, 0, "muted", { width: 1, dashed: true }));
    prims.push({ k: "dot", id: `${id}-p`, x: sx(x), y: sy(f(x)), r: 5, state: "active" });
    prims.push(...mark(`${id}-z`, x, 0, show(x), "done", { dy: 18 }));
  };
  const degree = tiny(a) ? (tiny(b) ? (tiny(c) ? 0 : 1) : 2) : 3;
  let caption;
  let places = "none";
  if (degree <= 1) {
    caption = `Only the terms ${terms([[c, "x"], [d, ""]])} are left: a straight line with the slope ${show(c)}. Its derivative is the constant ${show(c)}, a level line. The constant d is nowhere in the derivative.`;
  } else if (degree === 2) {
    const x0 = -c / (2 * b);
    level("l1", x0);
    places = "1";
    caption = `Without the x³ term, p is a parabola and its derivative a straight line: the degree has dropped from 2 to 1. The thin line crosses the axis at x = ${show(x0)}, under the ${b > 0 ? "valley" : "hilltop"} of the parabola.`;
  } else {
    const disc = 4 * b * b - 12 * a * c;
    if (tiny(disc)) {
      const x0 = -b / (3 * a);
      level("l1", x0);
      places = "1, a pause";
      caption = `The two zeros of the thin curve have merged at x = ${show(x0)}. There the thick curve pauses with a level tangent line and goes on in the same direction. It has no hilltop and no valley.`;
    } else if (disc > 0) {
      const r1 = (-2 * b - Math.sqrt(disc)) / (6 * a);
      const r2 = (-2 * b + Math.sqrt(disc)) / (6 * a);
      const [lo, hi] = r1 < r2 ? [r1, r2] : [r2, r1];
      level("l1", lo);
      level("l2", hi);
      places = "2";
      caption = `The thin curve is a parabola, one degree below the cubic. It crosses the axis at x = ${show(lo)} and x = ${show(hi)}, and exactly there the thick curve is level: a ${a > 0 ? "hilltop and then a valley" : "valley and then a hilltop"}. Move d: the thick curve goes up and down, and the thin one stays where it is.`;
    } else {
      const x0 = -b / (3 * a);
      caption = `The thin curve does not reach the axis: p′ is ${a > 0 ? "positive" : "negative"} everywhere. The thick curve ${a > 0 ? "rises" : "falls"} all the way and is level nowhere. It is least steep at x = ${show(x0)}, where the slope is ${show(df(x0))}.`;
    }
  }
  return {
    prims,
    caption,
    panels: [{ label: "degree of p", value: String(degree), state: "active" }, { label: "degree of p′", value: String(Math.max(degree - 1, 0)), state: "done" }, { label: "level places", value: places, state: places === "none" ? "warn" : "new" }],
  };
}

// The average f(x)/x as the slope of a line from the origin, beside the rate f′(x).
function share(p) {
  const c = num(p.c, 1, 0, 2);
  const b = num(p.b, 0.1, 0, 0.2);
  const a = num(p.a, 0.04, 0, 0.04);
  const x = num(p.x, 2, 0.5, 9.5);
  const f = (t) => c + b * t + a * t * t;
  const average = f(x) / x;
  const rate = b + 2 * a * x;
  const prims = [
    note("eq", 0, `f(x) = ${terms([[a, "x²"], [b, "x"], [c, ""]])}`, "path"),
    note("avg", 1, `average f ÷ x = ${show(average, 3)}`, "new"),
    note("rate", 2, `rate f′ = ${show(rate, 3)}`, "done"),
  ];
  prims.push(...curve("base", f, "path", { from: 0, to: 10 }));
  prims.push(...curve("ray", (t) => average * t, "new", { width: 2, from: 0, to: 10 }));
  prims.push(...curve("tangent", (t) => f(x) + rate * (t - x), "done", { width: 1.8, dashed: true, from: 0, to: 10 }));
  const best = a > 0 && c > 0 ? Math.sqrt(c / a) : null;
  if (best !== null && inView(best, f(best)) && Math.abs(best - x) > 0.05) {
    prims.push(segment("best-drop", best, f(best), best, 0, "muted", { width: 1, dashed: true }));
    prims.push(...mark("best", best, 0, show(best), "muted", { dy: 18 }));
  }
  prims.push(...mark("pt", x, f(x), `(${show(x)}, ${show(f(x))})`, "active", x > 5 ? { dx: -10, dy: -14, anchor: "end" } : { dx: 10, dy: 18, anchor: "start" }));
  const gap = rate - average;
  let verdict;
  let caption;
  const lead = `At x = ${show(x)} the line from the origin has the slope ${show(average, 3)}: that is the average f ÷ x. The dashed tangent line has the slope ${show(rate, 3)}: that is the rate f′.${inView(x, f(x)) ? "" : " The point itself lies above the picture."}`;
  if (Math.abs(gap) < 0.004) {
    verdict = "at a level place";
    caption = c === 0 && a === 0
      ? `With c = 0 and a = 0 the curve is itself a straight line through the origin. The line from the origin and the tangent line both lie on it, and the average equals the rate at every x: ${show(average, 3)}.`
      : `At x = ${show(x)} the two lines are one line: the line from the origin touches the curve. The average and the rate are both ${show(average, 3)}. Left of here the average falls, right of here it rises, so this is the lowest average there is.`;
  } else if (gap < 0) {
    verdict = "falling";
    caption = `${lead} The rate is below the average, so the average is falling: what one more step of x adds is less than the average so far.${a === 0 ? " With a = 0 that never changes. The average keeps falling towards b and has no lowest value." : ""}`;
  } else {
    verdict = "rising";
    caption = `${lead} The rate is above the average, so the average is rising: what one more step of x adds is more than the average so far.${c === 0 ? " With c = 0 that is so at every x. There is no fixed part to spread out, and the average has no level place." : ""}`;
  }
  return {
    prims,
    caption,
    panels: [{ label: "average f ÷ x", value: show(average, 3), state: "new" }, { label: "rate f′", value: show(rate, 3), state: "done" }, { label: "the average is", value: verdict, state: verdict === "falling" ? "compare" : "active" }],
  };
}

// A chain of n equal links: the rates that a value meets on its way, and their product.
function layers(p) {
  const n = Math.round(num(p.n, 3, 1, 8));
  const w = num(p.w, 2, 0.5, 3);
  const x = num(p.x, 0.5, -8, 8);
  const run = (t) => {
    const rates = [];
    let product = 1;
    for (let i = 0; i < n; i++) {
      const r = w / Math.pow(1 + t * t, 1.5);
      rates.push(r);
      product *= r;
      t = (w * t) / Math.sqrt(1 + t * t);
    }
    return { value: t, product, rates };
  };
  // A product can be 6,561 or 0.00002: show as many decimals as its size needs.
  const size = (v) => {
    const m = Math.abs(v);
    if (m >= 1000) return Math.round(v).toLocaleString("en-US");
    if (m >= 100) return show(v, 0);
    if (m >= 1) return show(v, 2);
    if (m >= 0.01) return show(v, 3);
    if (m >= 0.000001) return show(v, 6);
    return "less than 0.000001";
  };
  const here = run(x);
  const list = here.rates.map((r) => show(r, r < 0.095 ? 3 : 2)).join(" · ");
  const prims = [
    note("eq", 0, `link: ${show(w)}·x ÷ √(1 + x²)`, "path"),
    note("count", 1, n === 1 ? "used once" : `used ${n} times`, "path"),
    note("prod", 2, `slope here: ${size(here.product)}`, "done"),
  ];
  prims.push(...curve("chain", (t) => run(t).value, "path"));
  // The tangent at x, cut at the edges of the view. It can be almost vertical.
  const tangent = (t) => here.value + here.product * (t - x);
  let [x1, x2] = VIEW.x;
  if (Math.abs(here.product) > 1e-9) {
    const low = x + (VIEW.y[0] - here.value) / here.product;
    const high = x + (VIEW.y[1] - here.value) / here.product;
    x1 = Math.max(x1, Math.min(low, high));
    x2 = Math.min(x2, Math.max(low, high));
  }
  prims.push(segment("tangent", x1, tangent(x1), x2, tangent(x2), "done", { width: 1.8, dashed: true }));
  prims.push(...mark("pt", x, here.value, `(${show(x)}, ${show(here.value)})`, "active", x < 0 ? { dx: -10, dy: 18, anchor: "end" } : { dx: 10, dy: 18, anchor: "start" }));
  const big = Math.abs(here.product);
  const verdict = big > 10 ? "jumpy" : big < 0.1 ? "numb" : "moderate";
  const lead = n === 1
    ? `One link. At x = ${show(x)} its rate is ${show(here.rates[0], 3)}, and that is the slope of the dashed tangent.`
    : `From x = ${show(x)} the value passes through ${n} links and meets the rates ${list}. Their product, ${size(here.product)}, is the slope of the whole chain at that x: the dashed tangent.`;
  let rest;
  if (n === 1) {
    rest = `The link is steepest at 0, where its rate is w = ${show(w)}, and it flattens further out. Add links to see what happens when it is used again and again.`;
  } else if (x === 0) {
    rest = `At x = 0 the value stays at 0, where a link is steepest, and every rate is w = ${show(w)}.${w > 1 ? ` Each further link multiplies the slope by ${show(w)} again. This is the wall.` : w === 1 ? " With w = 1 the slope stays 1, however long the chain is." : ` Each further link multiplies the slope by ${show(w)} again, and it dies away.`}`;
  } else if (w <= 1) {
    rest = "With w at most 1 no link has a rate above 1 at any place, so no product of rates can be above 1. The longer the chain, the flatter it is, and every start is drawn towards 0.";
  } else {
    const plateau = Math.sqrt(w * w - 1);
    const tail = verdict === "jumpy"
      ? "This start is close enough to 0 to have met mostly steep links: here the chain is jumpy."
      : verdict === "numb"
        ? "Most of the links on this way are flat, and here the chain is numb: a small change of the start hardly reaches the end."
        : "On this way the steep links and the flat ones roughly cancel.";
    rest = `With w above 1 a link is steep near 0, where its rate is ${show(w)}, and flat further out. The value is pushed out towards ${x < 0 ? "−" : ""}${show(plateau)}, where a link returns what it receives, and there the rate of a link is only ${show(1 / (w * w), 3)}. ${tail}`;
  }
  return {
    prims,
    caption: `${lead} ${rest}`,
    panels: [{ label: "links", value: String(n) }, { label: "product of the rates", value: size(here.product), state: "active" }, { label: "the chain here is", value: verdict, state: verdict === "moderate" ? "done" : "warn" }],
  };
}

// An exponential, its tangent, and the mirror image of both: the logarithm and its tangent.
function expo(p) {
  const k = num(p.k, 1, -1.5, 1.5);
  const a = num(p.a, 1, -6, 6);
  const flat = Math.abs(k) < 0.05;
  const y = Math.exp(k * a);
  const m = k * y;
  // The notes stand on the side where no curve runs through them.
  const side = k < 0 && !flat
    ? (id, row, text, state) => ({ k: "text", id, x: BOX.x + BOX.w - 8, y: BOX.y + 12 + row * 20, text, size: 14, variant: "mono", state, anchor: "end" })
    : note;
  // Labels keep clear of the numbers under the x axis.
  const clear = (height, dy) => {
    const at = height - dy / 25;
    return at > -1 && at < 0.15 ? (dy > 0 ? -12 : 18) : dy;
  };
  const prims = [segment("diag", -7, -7, 7, 7, "muted", { width: 1, dashed: true, opacity: 0.6 })];
  if (flat) {
    prims.push(note("eq", 0, "solid: e^(kx), k = 0", "path"), note("eq1", 1, "level at height 1", "path"));
    prims.push(...curve("base", () => 1, "path"));
    prims.push(segment("mirror", 1, VIEW.y[0], 1, VIEW.y[1], "done", { width: 1.8, dashed: true }));
    prims.push(...mark("pt", a, 1, `(${show(a)}, 1)`, "active", { dy: -14 }));
    return {
      prims,
      caption: "With k = 0 the solid curve is e to the power 0, the level line at height 1. Its slope is 0 times its height, which is 0 at every place, and a level tangent never meets the axis: 1 ÷ k has no value. The mirror image is the upright dashed line at x = 1. It gives no single output for the input 1 and none for any other input, so it is not the graph of a function, and there is no logarithm to this exponential. Every other k gives one.",
      panels: [{ label: "height", value: "1", state: "active" }, { label: "slope of the solid curve", value: "0", state: "new" }, { label: "slope of the mirror curve", value: "none", state: "warn" }],
    };
  }
  const foot = a - 1 / k;
  // The tangent from a little before its foot to a little past the point, kept inside a square
  // of the view so that the mirror image of the stretch can be drawn as well.
  const edge = VIEW.y[1];
  const line = (x) => y + m * (x - a);
  const crossing = (v) => a + (v - y) / m;
  const t1 = Math.max(Math.min(foot, a) - 0.8, -edge, Math.min(crossing(-edge), crossing(edge)));
  const t2 = Math.min(Math.max(foot, a) + 0.8, edge, Math.max(crossing(-edge), crossing(edge)));
  prims.push(side("eq", 0, `solid: e^(kx), k = ${show(k)}`, "path"), side("eq1", 1, "dashed: ln(x) ÷ k", "done"));
  prims.push(...curve("base", (x) => Math.exp(k * x), "path"));
  prims.push(...curve("mirror", (x) => Math.log(x) / k, "done", { width: 2, dashed: true, from: 0.0005, to: VIEW.x[1] }));
  const seen = inView(a, y) && inView(y, a);
  if (seen) {
    if (t1 < t2) {
      prims.push(segment("tangent", t1, line(t1), t2, line(t2), "new", { width: 1.5, dashed: true }));
      prims.push(segment("tangent2", line(t1), t1, line(t2), t2, "new", { width: 1.5, dashed: true }));
    }
    prims.push(segment("drop", a, 0, a, y, "muted", { width: 1, dashed: true }));
    if (inView(foot, 0)) {
      prims.push(segment("under", foot, 0, a, 0, "warn", { width: 4 }));
      prims.push({ k: "dot", id: "foot-d", x: sx(foot), y: sy(0), r: 4, state: "warn" });
    }
    prims.push(...mark("q", y, a, `slope ${show(1 / m)}`, "done", { dx: 10, dy: clear(a, k < 0 ? -12 : 18) }));
    prims.push(...mark("pt", a, y, `slope ${show(m)}`, "active", k > 0 ? { dx: -10, dy: -10, anchor: "end" } : y > 1.1 ? { dx: -10, dy: 18, anchor: "end" } : { dx: 10, dy: -12, anchor: "start" }));
  }
  const away = show(Math.abs(1 / k));
  const where = k > 0 ? "left" : "right";
  let caption;
  if (!seen) {
    caption = `At x = ${show(a)} the solid curve has the height ${show(y)}, and either that point or its mirror image lies outside the picture. Move the place ${k > 0 ? "to the left" : "to the right"}, or bring k nearer to 0. The rule does not change out there: the slope is k times the height, here ${show(m)}.`;
  } else {
    const meets = inView(foot, 0)
      ? `Its tangent meets the axis at ${show(foot)}, a distance of 1 ÷ ${show(Math.abs(k))} = ${away} to the ${where} of the place. Move the place: that distance, the thick stretch on the axis, does not change.`
      : `Its tangent meets the axis ${away} to the ${where} of the place, outside the picture, and that distance is the same at every place.`;
    const decay = k < 0 ? " For a decay this distance is the time constant: a tangent drawn anywhere aims at the axis one time constant later." : "";
    caption = `At x = ${show(a)} the solid curve has the height ${show(y)} and the slope k times that, ${show(m)}. ${meets}${decay} The mirror image of the point is (${show(y)}, ${show(a)}), on the dashed logarithm. Run and rise change places in the mirror, so the slope there is one over the slope here, about ${show(1 / m)}. In words: one over k times the input of the logarithm.`;
  }
  return {
    prims,
    caption,
    panels: [{ label: "height", value: show(y), state: "active" }, { label: "slope of the solid curve", value: show(m), state: "active" }, { label: "slope of the mirror curve", value: show(1 / m), state: "done" }],
  };
}

// A sine wave, its slope and the slope of its slope: each is the curve before it, a quarter period ahead and ω times as tall.
function wave(p) {
  const A = num(p.amp, 2, 0.5, 2.5);
  const w = num(p.w, 1.2, 0.3, 1.4);
  const a = num(p.a, 1, -9, 9);
  const y = A * Math.sin(w * a);
  const m = A * w * Math.cos(w * a);
  const c = -w * w * y;
  const prims = [
    note("eq", 0, `thick: ${show(A)} sin(${show(w)}x)`, "path"),
    note("eq1", 1, "dashed: its slope", "done"),
    note("eq2", 2, "thin: slope of the slope", "warn"),
    segment("drop", a, VIEW.y[0], a, VIEW.y[1], "muted", { width: 1, dashed: true, opacity: 0.7 }),
  ];
  prims.push(...curve("bend", (x) => -A * w * w * Math.sin(w * x), "warn", { width: 1.5 }));
  prims.push(...curve("slope", (x) => A * w * Math.cos(w * x), "done", { width: 2, dashed: true }));
  prims.push(...curve("base", (x) => A * Math.sin(w * x), "path"));
  const run = 1.5 / Math.sqrt(1 + m * m);
  prims.push(segment("tangent", a - run, y - m * run, a + run, y + m * run, "new", { width: 1.8 }));
  prims.push({ k: "dot", id: "bend-d", x: sx(a), y: sy(c), r: 4.5, state: "warn" });
  prims.push({ k: "dot", id: "slope-d", x: sx(a), y: sy(m), r: 4.5, state: "done" });
  prims.push({ k: "dot", id: "base-d", x: sx(a), y: sy(y), r: 5, state: "path" });
  const quarter = show(Math.PI / (2 * w));
  const tall = Math.abs(w - 1) < 0.025 ? "exactly as tall" : `ω = ${show(w)} times as tall`;
  const sizes = w < 0.975
    ? "This is a slow wave, with ω below 1: each derivative is lower than the curve before it."
    : w > 1.025
      ? "This is a fast wave, with ω above 1: each derivative is taller than the curve before it."
      : "With ω = 1 the three curves are equally tall, and to differentiate is only to move the wave.";
  let here = "";
  if (Math.abs(Math.cos(w * a)) < 0.06) here = " The place is close to a top or a bottom of the wave: the tangent is nearly level, the dashed curve crosses the axis, and the thin curve is as far from the axis as it gets, on the other side.";
  else if (Math.abs(Math.sin(w * a)) < 0.06) here = " The place is close to a crossing of the wave: there the tangent is steepest, the dashed curve is at a top or a bottom, and the thin curve crosses the axis together with the wave.";
  return {
    prims,
    caption: `At x = ${show(a)} the wave is ${show(y)} high and its tangent has the slope ${show(m)}, which is the height of the dashed curve at that place. The dashed curve is the wave once more, ${tall} and a quarter of a period, ${quarter}, further to the left. The thin curve is the slope of the dashed one. At every place it is −ω² = ${show(-w * w)} times the height of the wave, here about ${show(c)}. To two decimals the three tops are A = ${show(A)}, Aω = ${show(A * w)} and Aω² = ${show(A * w * w)}. ${sizes}${here}`,
    panels: [
      { label: "height of the wave", value: show(y), state: "active" },
      { label: "its slope", value: show(m), state: "done" },
      { label: "slope of the slope", value: show(c), state: "warn" },
    ],
  };
}

// A piece of ground with two hollows, and its shoreline at a chosen water level: the slope of the shore from two rates.
const shoreY = (c, x) => {
  const inner = -(x * x + 9) + Math.sqrt(36 * x * x + c);
  return inner >= 0 ? Math.sqrt(inner) : inner > -1e-9 ? 0 : null;
};

function shoreLoops(c) {
  const root = Math.sqrt(c);
  const lo = Math.sqrt(Math.max(0, 9 - root));
  const hi = Math.sqrt(9 + root);
  const top = [];
  for (let i = 0; i <= 120; i++) {
    const x = lo + ((hi - lo) * (1 - Math.cos((Math.PI * i) / 120))) / 2;
    top.push([x, shoreY(c, x) ?? 0]);
  }
  const back = [...top].reverse();
  if (lo === 0) return [[...top, ...back.map(([x, y]) => [x, -y]), ...top.map(([x, y]) => [-x, -y]), ...back.map(([x, y]) => [-x, y])]];
  const right = [...top, ...back.map(([x, y]) => [x, -y])];
  return [right, right.map(([x, y]) => [-x, y])];
}

function shore(p) {
  const c = num(p.c, 160, 10, 200);
  const a = num(p.a, 1, -5, 5);
  const y = shoreY(c, a);
  const ring = [];
  for (let d = 0; d < 360; d += 5) ring.push([sx(3 * Math.cos((d * Math.PI) / 180)), sy(3 * Math.sin((d * Math.PI) / 180))]);
  const prims = [
    note("eq", 0, `water level c = ${show(c)}`, "path"),
    { k: "path", id: "ring", points: ring, state: "muted", width: 1.2, dashed: true, closed: true },
    { k: "dot", id: "hollow-r", x: sx(3), y: sy(0), r: 3, state: "muted" },
    { k: "dot", id: "hollow-l", x: sx(-3), y: sy(0), r: 3, state: "muted" },
  ];
  shoreLoops(c).forEach((loop, i) => prims.push({ k: "path", id: `shore-${i}`, points: loop.map(([x, v]) => [sx(x), sy(v)]), state: "path", width: 2.5, closed: true }));
  const lakes = c < 81
    ? "At this level the water stands in two lakes, one in each hollow."
    : c === 81
      ? "At the level 81 the two lakes touch at the pass, and the shoreline crosses itself there."
      : "At this level the water has risen over the pass, and there is one lake.";
  if (y === null) {
    prims.push(segment("drop", a, VIEW.y[0], a, VIEW.y[1], "muted", { width: 1, dashed: true, opacity: 0.7 }));
    prims.push(note("pt", 1, "no shore above this x", "warn"));
    return {
      prims,
      caption: `${lakes} Above x = ${show(a)} there is no shore at this level: the dashed upright line misses the curve. Move the place, or change the level.`,
      panels: [
        { label: "A, the rate towards the east", value: "none" },
        { label: "B, the rate towards the north", value: "none" },
        { label: "slope −A/B", value: "none", state: "warn" },
      ],
    };
  }
  const A = 4 * a * (a * a + y * y - 9);
  const B = 4 * y * (a * a + y * y + 9);
  const pass = B < 1e-6 && Math.abs(A) < 1e-6;
  const upright = B < 1e-6 && !pass;
  const m = pass || upright ? NaN : -A / B;
  prims.push(note("pt", 1, `place (${show(a)}, ${show(y)})`, "warn"));
  if (pass) {
    prims.push(segment("tangent", -1.6, -1.6, 1.6, 1.6, "warn", { width: 2 }));
    prims.push(segment("tangent2", -1.6, 1.6, 1.6, -1.6, "warn", { width: 2 }));
  } else if (upright) {
    prims.push(segment("tangent", a, -2.2, a, 2.2, "warn", { width: 2 }));
  } else {
    const run = 2.2 / Math.sqrt(1 + m * m);
    prims.push(segment("tangent", a - run, y - m * run, a + run, y + m * run, "warn", { width: 2 }));
  }
  prims.push({ k: "dot", id: "place", x: sx(a), y: sy(y), r: 5, state: "warn" });
  let here;
  if (pass) {
    here = "The place is the pass itself. Both rates are 0: the ground is level towards the east and towards the north, and the demand to stay level picks out no direction. The shoreline has two tangents here, with the slopes 1 and −1, and the formula has nothing to divide.";
  } else if (upright) {
    here = `The place is an end of the lake. B is 0 and A is ${show(A)}: the ground does not rise towards the north here, so the shore runs north and south. The tangent stands upright, and there is no slope.`;
  } else {
    const rates = `At (${show(a)}, ${show(y)}) the height of the ground changes at the rate A = ${show(A)} towards the east${A < -0.005 ? ", which is a fall," : ""} and at the rate B = ${show(B)} towards the north. A step along the shore must not change the height, so the two parts A dx and B dy cancel, and the slope of the shore is −A/B, about ${show(m, 3)}.`;
    let extra = "";
    if (c === 81 && Math.abs(a) < 0.5) extra = ` Close to the pass both rates are small, and their ratio stays near ${a < 0 ? "−1" : "1"}.`;
    else if (Math.abs(m) > 4) extra = " B is small compared with A here: the place is close to an end of the lake, and the shore is steep.";
    else if (Math.abs(m) < 0.04) extra = ` A is ${Math.abs(A) < 0.005 ? "0" : "nearly 0"} here, so the shore runs level. Such places lie on the dashed circle or on the y-axis.`;
    here = rates + extra;
  }
  return {
    prims,
    caption: `${lakes} ${here}`,
    panels: [
      { label: "A, the rate towards the east", value: show(A), state: "active" },
      { label: "B, the rate towards the north", value: show(B), state: "done" },
      { label: "slope −A/B", value: pass ? "two tangents" : upright ? "upright" : show(m, 3), state: "warn" },
    ],
  };
}

// A doubt of the input, carried through a curve and through its tangent line.
const DOUBT_CURVES = [
  { name: "y = 5 − 0.15(x − 4)²", f: (x) => 5 - 0.15 * (x - 4) ** 2, d: (x) => -0.3 * (x - 4), from: -1 },
  { name: "y = 1.8√x", f: (x) => 1.8 * Math.sqrt(x), d: (x) => 0.9 / Math.sqrt(x), from: 0 },
  { name: "y = 6/x", f: (x) => 6 / x, d: (x) => -6 / (x * x), from: 0.02 },
];

function doubt(p) {
  const which = Math.round(num(p.curve, 3, 1, 3));
  const a = num(p.a, 3, 1, 8);
  const u = num(p.u, 1, 0.1, 2);
  const { name, f, d, from } = DOUBT_CURVES[which - 1];
  const y = f(a);
  const m = d(a);
  const td = Math.abs(m) * u;
  const x1 = a - u;
  const x2 = a + u;
  const wall = which === 3 && x1 < 1e-9;
  const cut = which === 2 && x1 < -1e-9;
  const left = which === 2 ? Math.max(x1, 0) : x1;
  const top = which === 1 && x1 < 4 - 1e-9 && x2 > 4 + 1e-9;
  let lo = Infinity;
  let hi = -Infinity;
  if (wall) {
    lo = f(x2);
    hi = Infinity;
  } else {
    for (let i = 0; i <= 400; i++) {
      const v = f(left + ((x2 - left) * i) / 400);
      lo = Math.min(lo, v);
      hi = Math.max(hi, v);
    }
    if (top) hi = 5;
  }
  const down = y - lo;
  const up = hi - y;
  const clamp = (v) => Math.max(VIEW.y[0], Math.min(VIEW.y[1], v));
  const thin = { width: 1, dashed: true, opacity: 0.7 };
  const prims = [
    note("k1", 0, "thick bar: curve", "path"),
    note("k2", 1, "thin bar: tangent", "new"),
    { k: "text", id: "eq", x: BOX.x + BOX.w - 8, y: BOX.y + 12, text: name, size: 14, variant: "mono", state: "path", anchor: "end" },
  ];
  // The doubt on the x-axis, and the lines that carry it to the curve and across.
  for (const [id, x] of [["g1", left], ["g0", a], ["g2", x2]]) {
    if (wall && id === "g1") continue;
    const v = f(x);
    prims.push(segment(`${id}v`, x, 0, x, clamp(v), "muted", thin));
    if (v <= VIEW.y[1] && v >= VIEW.y[0]) prims.push(segment(`${id}h`, x, v, -1.3, v, "muted", thin));
  }
  prims.push(segment("in", Math.max(left, 0), 0, x2, 0, "compare", { width: 6 }));
  prims.push(...curve("tan", (x) => y + m * (x - a), "new", { width: 1.8, from: Math.max(x1 - 0.6, from), to: Math.min(x2 + 0.6, VIEW.x[1]) }));
  prims.push(...curve("base", f, "path", { from, to: VIEW.x[1] }));
  prims.push(segment("lin", -1.9, clamp(y - td), -1.9, clamp(y + td), "new", { width: 3 }));
  prims.push(segment("true", -1.3, clamp(lo), -1.3, clamp(hi), "path", { width: 6 }));
  prims.push(segment("mid", -2.2, y, -1, y, "warn", { width: 2 }));
  prims.push({ k: "dot", id: "place", x: sx(a), y: sy(y), r: 5, state: "warn" });
  const line = `At x = ${show(a)} the curve is ${show(y)} high, and its tangent has the slope ${show(m, 3)}. By the tangent, a doubt of ±${show(u)} in x becomes ±${show(td)} in the result, which then runs from ${show(y - td)} to ${show(y + td)}.`;
  let truth;
  if (wall) {
    truth = `The curve tells another story. The doubt reaches x = 0, where the curve has no value, and close to that place the results grow beyond every bound. The true answer has a lowest value, ${show(lo)}, and no highest. The tangent knows nothing of this.`;
  } else {
    truth = `Carried through the curve itself, the result runs from ${show(lo)} to ${show(hi)}: ${show(down)} below the middle and ${show(up)} above it.`;
    const big = Math.max(up, down);
    const small = Math.min(up, down);
    if (cut) truth += " Part of the doubt lies below 0, where the root has no value, so the results start at 0.";
    if (top && td < 0.005) truth += ` The tangent is level here and predicts no doubt at all. The curve says that the result can fall by ${show(down)} and cannot rise.`;
    else if (top) truth += " The top of the hill lies inside the doubt. The highest result is the top itself, 5, and it does not belong to an end of the doubt.";
    else if (Math.abs(lo - (y - td)) < 0.01 && Math.abs(hi - (y + td)) < 0.01) truth += " The two answers agree to within a hundredth: here the tangent can be trusted with the doubt.";
    else if (big > 2 * small + 1e-9) truth += " One end lies more than twice as far from the middle as the other. No single number after a ± describes that: give the two ends.";
    else truth += " The tangent has the size about right. The two sides are not equal, because the curve bends inside the doubt.";
  }
  return {
    prims,
    caption: `${line} ${truth}`,
    panels: [
      { label: "by the tangent", value: `${show(y)} ± ${show(td)}`, state: "done" },
      { label: "by the curve, lowest", value: show(lo), state: "active" },
      { label: "by the curve, highest", value: Number.isFinite(hi) ? show(hi) : "no bound", state: "warn" },
    ],
  };
}

// Value, slope and second derivative at one place, with the tangent and the
// parabola that shares all three.
const MOVES_WAVE = Math.PI / 5;
const MOVES = [
  { name: "y = 0.02x³ − 0.96x", f: (x) => 0.02 * x ** 3 - 0.96 * x, d: (x) => 0.06 * x * x - 0.96, dd: (x) => 0.12 * x },
  {
    name: "an S-curve",
    f: (x) => 10 / (1 + Math.exp(-0.8 * x)) - 5,
    d: (x) => { const s = 1 / (1 + Math.exp(-0.8 * x)); return 8 * s * (1 - s); },
    dd: (x) => { const s = 1 / (1 + Math.exp(-0.8 * x)); return 6.4 * s * (1 - s) * (1 - 2 * s); },
  },
  { name: "a wave with period 10", f: (x) => 4 * Math.sin(MOVES_WAVE * x), d: (x) => 4 * MOVES_WAVE * Math.cos(MOVES_WAVE * x), dd: (x) => -4 * MOVES_WAVE ** 2 * Math.sin(MOVES_WAVE * x) },
  { name: "y = x⁴/400 − 4", f: (x) => x ** 4 / 400 - 4, d: (x) => x ** 3 / 100, dd: (x) => (3 * x * x) / 100 },
  { name: "y = 2.5 · cube root of x", f: (x) => 2.5 * Math.cbrt(x), d: (x) => (2.5 / 3) * Math.abs(x) ** (-2 / 3), dd: (x) => -(5 / 9) * Math.sign(x) * Math.abs(x) ** (-5 / 3) },
];

function moves(p) {
  const which = Math.round(num(p.curve, 1, 1, 5));
  const a = num(p.a, -6, -8, 8);
  const { name, f, d, dd } = MOVES[which - 1];
  const upright = which === 5 && Math.abs(a) < 0.05;
  const y = f(a);
  const m = upright ? NaN : d(a);
  const c = upright ? NaN : dd(a);
  const flat = Math.abs(m) < 0.0005;
  const straight = Math.abs(c) < 0.0005;
  const tangent = (x) => y + m * (x - a);
  const parabola = (x) => tangent(x) + (c / 2) * (x - a) ** 2;
  const from = Math.max(VIEW.x[0], a - 5);
  const to = Math.min(VIEW.x[1], a + 5);
  const prims = [
    { k: "text", id: "eq", x: BOX.x + BOX.w - 8, y: BOX.y + BOX.h - 14, text: name, size: 14, variant: "mono", state: "path", anchor: "end" },
    note("k1", 0, "solid: tangent", "new"),
    note("k2", 1, "dashed: parabola", "warn"),
  ];
  if (upright) prims.push(segment("tan", 0, VIEW.y[0], 0, VIEW.y[1], "new", { width: 1.8 }));
  else {
    prims.push(...curve("par", parabola, "warn", { width: 1.8, dashed: true, from, to }));
    prims.push(...curve("tan", tangent, "new", { width: 1.8, from, to }));
  }
  prims.push(...curve("base", f, "path"));
  prims.push({ k: "dot", id: "place", x: sx(a), y: sy(y), r: 5.5, state: "active" });
  let text;
  if (upright) {
    text = "At x = 0 the tangent of this curve is upright. There is no slope, and no second derivative either. All the same the bend changes here, from convex on the left to concave on the right. It is a point of inflection.";
  } else {
    text = `At x = ${show(a)} the curve is ${show(y)} high, its slope is ${show(m, 3)} and its second derivative is ${show(c, 3)}. `;
    if (flat && straight) text += "Both are 0, and still this is no point of inflection. The second derivative is positive on both sides, so the bend does not change. It is a valley with a very flat bottom.";
    else if (flat) text += c > 0 ? "The slope is 0 and it is rising: the bottom of a valley." : "The slope is 0 and it is falling: the top of a hill.";
    else if (straight) text += `The bend changes from one side to the other here, so this is a point of inflection. Nowhere nearby does the curve ${m > 0 ? "rise" : "fall"} more steeply.`;
    else {
      const verb = m > 0 ? "rises" : "falls";
      text += `Going to the right the curve ${verb}, ${m * c > 0 ? "faster and faster" : "more and more slowly"}. `;
      text += c > 0 ? "The slope itself increases, so the curve is convex here and lies above its tangent." : "The slope itself decreases, so the curve is concave here and lies below its tangent.";
    }
    const side = a + 1 <= VIEW.x[1] ? 1 : -1;
    text += ` One unit further on, the tangent is off by ${show(Math.abs(f(a + side) - tangent(a + side)), 3)} and the parabola by ${show(Math.abs(f(a + side) - parabola(a + side)), 3)}.`;
  }
  return {
    prims,
    caption: text,
    panels: [
      { label: "value", value: show(y), state: "active" },
      { label: "slope", value: upright ? "none" : show(m, 3), state: "done" },
      { label: "second derivative", value: upright ? "none" : show(c, 3), state: "warn" },
    ],
  };
}

// The candidates on a range with two edges that can be moved: level places,
// a corner and the edges, with the largest and the smallest value named.
const BEST_LEVELS = [-6.0142, -0.2901, 6.3043];
const BEST = [
  { name: "y = x³/50 − 1.5x", f: (x) => x ** 3 / 50 - 1.5 * x, d: (x) => (3 * x * x) / 50 - 1.5, level: [-5, 5], corner: [] },
  { name: "two hills", f: (x) => -(x ** 4) / 400 + 0.19 * x * x + 0.11 * x + 0.5, d: (x) => -(x ** 3) / 100 + 0.38 * x + 0.11, level: BEST_LEVELS, corner: [] },
  { name: "y = 4 − 0.75·|x − 2|", f: (x) => 4 - 0.75 * Math.abs(x - 2), d: (x) => (x < 2 ? 0.75 : -0.75), level: [], corner: [2] },
  { name: "y = x³/200", f: (x) => x ** 3 / 200, d: (x) => (3 * x * x) / 200, level: [0], corner: [] },
  { name: "a wave with period 10", f: (x) => 4 * Math.sin(MOVES_WAVE * x), d: (x) => 4 * MOVES_WAVE * Math.cos(MOVES_WAVE * x), level: [-7.5, -2.5, 2.5, 7.5], corner: [] },
];

const listed = (items) => (items.length < 2 ? items.join("") : `${items.slice(0, -1).join(", ")} and ${items[items.length - 1]}`);

function best(p) {
  const which = Math.round(num(p.curve, 1, 1, 5));
  const a = num(p.a, -8, -10, 0);
  const b = num(p.b, 6, 1, 10);
  const { name, f, d, level, corner } = BEST[which - 1];
  const near = (u, v) => Math.abs(u - v) < 0.03;
  const kind = (x) => (level.some((v) => near(v, x)) ? "level" : corner.some((v) => near(v, x)) ? "corner" : "edge");
  const inside = [...level.map((x) => ({ x, why: "level place" })), ...corner.map((x) => ({ x, why: "corner" }))].filter(({ x }) => x > a + 0.03 && x < b - 0.03);
  const all = [{ x: a, why: "left edge" }, ...inside, { x: b, why: "right edge" }].map((c) => ({ ...c, y: f(c.x) }));
  const hi = Math.max(...all.map((c) => c.y));
  const lo = Math.min(...all.map((c) => c.y));
  const tops = all.filter((c) => hi - c.y < 0.005);
  const lows = all.filter((c) => c.y - lo < 0.005);
  const prims = [
    { k: "text", id: "eq", x: BOX.x + BOX.w - 8, y: BOX.y + 12, text: name, size: 14, variant: "mono", state: "path", anchor: "end" },
    segment("ea", a, VIEW.y[0], a, VIEW.y[1], "active", { width: 1.6, dashed: true }),
    segment("eb", b, VIEW.y[0], b, VIEW.y[1], "active", { width: 1.6, dashed: true }),
    ...curve("outside", f, "muted", { width: 1.6 }),
    ...curve("base", f, "path", { width: 3.2, from: a, to: b }),
  ];
  for (const [i, c] of all.entries()) {
    const top = tops.includes(c);
    const low = lows.includes(c);
    prims.push({ k: "dot", id: `c${i}`, x: sx(c.x), y: sy(c.y), r: top || low ? 7 : 5, state: top ? "done" : low ? "warn" : "active" });
    if (top || low) {
      const right = c.x > 6.5;
      prims.push({ k: "text", id: `n${i}`, x: sx(c.x) + (right ? -8 : 8), y: sy(c.y) + (top ? -15 : 19), text: top ? "largest" : "smallest", size: 13, variant: "mono", state: top ? "done" : "warn", anchor: right ? "end" : "start" });
    }
  }
  const at = (c) => `${show(c.y)} at ${show(c.x)} (${c.why})`;
  let text = `The range runs from ${show(a)} to ${show(b)}, and the candidates are ${listed(all.map(at))}. `;
  text += `The largest value is ${show(hi)}, at ${listed(tops.map((c) => show(c.x)))}, and the smallest is ${show(lo)}, at ${listed(lows.map((c) => show(c.x)))}. `;
  const only = tops.length === 1 ? tops[0] : null;
  if (!only && tops.every((c) => c.why === "level place")) text += "Several hilltops share the largest value. A maximum may have more than one place.";
  else if (!only) text += "Two places or more share the largest value, and one of them is an edge. Move that edge by a little and see which of them keeps it.";
  else if (only.why === "level place") text += "The best place is level. Moving an edge a little changes nothing: neither limit has a price.";
  else if (only.why === "corner") text += "The best place is a corner, where the slope jumps from 0.75 to −0.75. No solution of f′ = 0 would have found it.";
  else {
    const m = d(only.x) * (only.why === "right edge" ? 1 : -1);
    const free = only.why === "right edge" ? b < 10 : a > -10;
    if (kind(only.x) === "level") text += "The best place is an edge that happens to lie on a level place, so the limit has no price just now.";
    else text += `The best place is the ${only.why}. The slope there is ${show(d(only.x))} and not 0. ${free ? `Moving this edge outwards by a tenth would raise the largest value by about ${show(Math.abs(m) / 10, 3)}.` : "The picture ends here, and a larger range would do better still."}`;
  }
  return {
    prims,
    caption: text,
    panels: [
      { label: "candidates", value: String(all.length), state: "active" },
      { label: "largest value", value: `${show(hi)} at ${listed(tops.map((c) => show(c.x)))}`, state: "done" },
      { label: "smallest value", value: `${show(lo)} at ${listed(lows.map((c) => show(c.x)))}`, state: "warn" },
    ],
  };
}

// A cost that grows with x and a cost that shrinks with x, and their sum.
function tug(p) {
  const a = num(p.a, 0.3, 0.05, 1);
  const b = num(p.b, 10, 2, 20);
  const m = Math.round(num(p.m, 1, 1, 2));
  const x = num(p.x, 3, 0.5, 10);
  const up = (t) => a * t ** m;
  const down = (t) => b / t;
  const f = (t) => up(t) + down(t);
  const best = (b / (m * a)) ** (1 / (m + 1));
  const from = 0.05;
  const seen = (y) => y <= VIEW.y[1];
  const prims = [
    ...curve("up", up, "done", { width: 2.2, from: 0, to: 10 }),
    ...curve("down", down, "compare", { width: 2.2, from, to: 10 }),
    ...curve("sum", f, "path", { width: 3.4, from, to: 10 }),
    { k: "text", id: "eq", x: BOX.x + 8, y: BOX.y + 14, text: `${show(a)}·${m === 1 ? "x" : "x²"} + ${show(b)}/x`, size: 14, variant: "mono", state: "path", anchor: "start" },
  ];
  if (best <= 10 && seen(f(best))) {
    prims.push(segment("sb", best, 0, best, f(best), "warn", { width: 1.6, dashed: true }));
    prims.push({ k: "dot", id: "best", x: sx(best), y: sy(f(best)), r: 6, state: "warn" });
    prims.push({ k: "text", id: "bn", x: sx(best), y: sy(0) + 36, text: `best ${show(best)}`, size: 13, variant: "mono", state: "warn", anchor: "middle" });
  }
  if (seen(f(x))) {
    prims.push(segment("sx", x, 0, x, f(x), "active", { width: 1.6, dashed: true }));
    prims.push({ k: "dot", id: "here", x: sx(x), y: sy(f(x)), r: 6, state: "active" });
  }
  if (seen(up(x))) prims.push({ k: "dot", id: "pu", x: sx(x), y: sy(up(x)), r: 4.5, state: "done" });
  if (seen(down(x))) prims.push({ k: "dot", id: "pd", x: sx(x), y: sy(down(x)), r: 4.5, state: "compare" });
  const [A, B] = [up(x), down(x)];
  const gain = m * A;
  const more = (100 * (f(x) - f(best))) / f(best);
  let text = `At x = ${show(x)} the growing part costs ${show(A)} and the shrinking part ${show(B)}, together ${show(A + B)}. `;
  text += `If x grows by 1 per cent, the first part grows by ${m} per cent and the second falls by 1 per cent: ${show(gain / 100, 4)} more against ${show(B / 100, 4)} less. `;
  if (more < 0.02) text += "The two changes almost cancel, so no other place is noticeably better. ";
  else text += gain < B ? "The saving is larger, so the sum is still falling. " : "The extra cost is larger, so the sum is rising again. ";
  text += `The best place is ${show(best)}, with ${show(up(best))} and ${show(down(best))}. `;
  if (more >= 0.02) text += `Here you pay ${show(more, 1)} per cent more than there.`;
  else text += m === 1 ? "The two parts are equal." : "The second part is twice the first.";
  return {
    prims,
    caption: text,
    panels: [
      { label: "growing part", value: show(A), state: "done" },
      { label: "shrinking part", value: show(B), state: "compare" },
      { label: "more than the best", value: `${show(more, 1)} %`, state: "warn" },
    ],
  };
}

/* A sketch, one question at a time: six pictures, one for each question. */
const SKETCHES = {
  sum: {
    label: "x²/4 + 4/x", f: (x) => (x * x) / 4 + 4 / x, gaps: [0], zeros: [-2.52],
    live: "There is a gap at 0. The two halves are not copies of each other.",
    zero: "It is 0 at −2.52, where x³ = −16. It is positive before that, negative up to the gap, and positive after the gap.",
    guides: [[(x) => (x * x) / 4, -10, 10], [(x) => 4 / x, -10, 10]],
    edge: "Near 0 the part 4/x rules, and far out the part x²/4. On the right the curve comes down from one and joins the other, so a valley must be there. On the left nothing is forced to turn.",
    level: [[2, "valley (2, 3)"]], rise: "The slope x/2 − 4/x² is 0 only at 2. The curve falls before 2 and rises after it. On the left it falls all the way.",
    bends: [-2.52], bend: "The second derivative 1/2 + 8/x³ is 0 at −2.52, exactly where the curve crosses the axis. It is a bowl far to the left, a dome from −2.52 to the gap, and a bowl on the right.",
    done: "One valley, as was forced. The bend changes once on the left, on the way from the parabola to the dive. Everything agrees.",
  },
  hump: {
    label: "4x³ · e^(−x)", f: (x) => 4 * x ** 3 * Math.exp(-x), gaps: [], zeros: [0],
    live: "It lives everywhere. It has no symmetry.",
    zero: "It is 0 only at 0. It is negative before 0 and positive after it.",
    guides: [[(x) => 4 * x ** 3, -2, 1.3]],
    edge: "Near 0 it runs along 4x³. Far to the right the exponential wins, and it goes to 0 from above. Far to the left it goes down without end. It leaves 0 and comes back to 0 on the right, so a hill must be there.",
    level: [[0, "level"], [3, "hill (3, 5.38)"]], rise: "The slope is 4x²(3 − x)e^(−x). It is 0 at 0 and at 3, but it changes its sign only at 3. At 0 the curve pauses and goes on rising.",
    bends: [0, 1.268, 4.732], bend: "The second derivative has the factor x(x² − 6x + 6), which is 0 at 0, 1.27 and 4.73. The bend changes at all three.",
    done: "One hill, as was forced, and a change of bend behind it on the way to the level. Everything agrees.",
  },
  swing: {
    label: "10x/(1 + x²)", f: (x) => (10 * x) / (1 + x * x), gaps: [], zeros: [0],
    live: "It lives everywhere, and it is odd: half a turn about the origin changes nothing. The right half is enough.",
    zero: "It is 0 only at 0, positive on the right and negative on the left.",
    guides: [[(x) => 10 * x, -0.7, 0.7], [(x) => 10 / x, -10, 10]],
    edge: "Near 0 it runs along the steep line 10x. Far out it runs along 10/x, so it goes to 0. A hill on the right and a valley on the left must be there.",
    level: [[-1, "valley (−1, −5)"], [1, "hill (1, 5)"]], rise: "The slope has the sign of 1 − x². The curve rises from −1 to 1 and falls outside.",
    bends: [-1.732, 0, 1.732], bend: "The second derivative has the sign of x(x² − 3). The bend changes at 0 and at √3 = 1.73 on both sides.",
    done: "Hill, valley and three changes of bend, and the half turn is right. Everything agrees.",
  },
  branches: {
    label: "x²/(2x − 4)", f: (x) => (x * x) / (2 * x - 4), gaps: [2], zeros: [0],
    live: "There is a gap at 2. No symmetry about the y-axis or the origin.",
    zero: "It is 0 only at 0, and it does not change its sign there. It is negative before the gap and positive after it.",
    guides: [[(x) => x / 2 + 1, -10, 10], [(x) => 2 / (x - 2), -10, 10]],
    edge: "Near the gap it runs along 2/(x − 2). Division gives x/2 + 1 + 2/(x − 2), so far out it runs along the line x/2 + 1. A hill on the left branch and a valley on the right one must be there.",
    level: [[0, "hill (0, 0)"], [4, "valley (4, 4)"]], rise: "The slope 1/2 − 2/(x − 2)² is 0 where x − 2 is 2 or −2, at 0 and at 4.",
    bends: [], bend: "The second derivative 4/(x − 2)³ is never 0. The left branch is a dome and the right one a bowl. The change happens in the gap, so there is no point of inflection.",
    done: "The hill is lower than the valley, and that is no contradiction: they lie on different branches. Everything agrees.",
  },
  level: {
    label: "5x²/(x² + 3)", f: (x) => (5 * x * x) / (x * x + 3), gaps: [], zeros: [0],
    live: "It lives everywhere, and it is even: the left half is the mirror image of the right one. So it is level at 0.",
    zero: "It is 0 only at 0 and positive everywhere else. So 0 is its lowest value.",
    guides: [[() => 5, -10, 10], [(x) => (5 * x * x) / 3, -2.05, 2.05]],
    edge: "Near 0 it runs along the parabola 5x²/3. Far out it goes to 5, from below. It starts as a bowl and has to settle at a level from below, so the bend must change on each side.",
    level: [[0, "valley (0, 0)"]], rise: "The slope has the sign of x. The curve falls up to 0 and rises after it. There is no other level place.",
    bends: [-1, 1], bend: "The second derivative has the sign of 1 − x². It is a bowl between −1 and 1 and a dome outside.",
    done: "One valley and two changes of bend, as was forced. Everything agrees.",
  },
  cubic: {
    label: "x³/4 − 3x", f: (x) => x ** 3 / 4 - 3 * x, gaps: [], zeros: [-3.464, 0, 3.464],
    live: "It lives everywhere, and it is odd: half a turn about the origin changes nothing.",
    zero: "It is 0 at 0 and at √12 = 3.46 on both sides, and it changes its sign at each of them.",
    guides: [[(x) => x ** 3 / 4, -10, 10], [(x) => -3 * x, -2.4, 2.4]],
    edge: "Near 0 it runs along the line −3x, and far out along x³/4. Between two zeros it has to turn, so a hill on the left and a valley on the right must be there.",
    level: [[-2, "hill (−2, 4)"], [2, "valley (2, −4)"]], rise: "The slope 3x²/4 − 3 is 0 at −2 and at 2. It is negative between them.",
    bends: [0], bend: "The second derivative 3x/2 is 0 at 0: a dome on the left and a bowl on the right.",
    done: "Hill, change of bend, valley, in this order, as was forced. Everything agrees.",
  },
};

function sketch(p) {
  const s = SKETCHES[p.which] || SKETCHES.sum;
  const [L, R] = VIEW.x;
  const eps = 1e-3;
  // The marks cut the view into pieces. On each piece one test value gives the sign.
  const cut = (marks) => {
    const all = [L, ...marks.filter((m) => m > L && m < R), R].sort((a, b) => a - b);
    return all.slice(1).map((b, i) => [all[i], b]);
  };
  const strip = (id, marks, sign, up, down) => cut(marks).map(([a, b], i) => ({
    k: "path", id: `${id}${i}`, points: [[sx(a) + 2, sy(VIEW.y[0]) + 14], [sx(b) - 2, sy(VIEW.y[0]) + 14]], state: sign((a + b) / 2) > 0 ? up : down, width: 7,
  }));
  const slope = (x) => s.f(x + eps) - s.f(x - eps);
  const turn = (x) => s.f(x + eps) - 2 * s.f(x) + s.f(x - eps);
  const at = (x) => (Math.abs(s.f(x)) < 1e-2 ? 0 : s.f(x));
  const gaps = s.gaps.map((g, i) => segment(`gap${i}`, g, VIEW.y[0], g, VIEW.y[1], "warn", { width: 1.8, dashed: true }));
  const zeros = s.zeros.map((z, i) => ({ k: "dot", id: `z${i}`, x: sx(z), y: sy(0), r: 5, state: "active" }));
  const guides = s.guides.flatMap(([g, a, b], i) => curve(`gd${i}`, g, "warn", { width: 1.8, dashed: true, from: a, to: b }));
  const levels = s.level.flatMap(([x, name], i) => [
    segment(`lv${i}`, x - 0.8, at(x), x + 0.8, at(x), "active", { width: 3 }),
    ...mark(`lm${i}`, x, at(x), name, "active", { dx: 8, dy: slope(x - 0.1) > 0 ? -14 : 16 }),
  ]);
  const bends = s.bends.map((x, i) => ({ k: "dot", id: `b${i}`, x: sx(x), y: sy(at(x)), r: 5.5, state: "warn" }));
  const arcs = cut([...s.gaps, ...s.bends]).flatMap(([a, b], i) => curve(`arc${i}`, s.f, turn((a + b) / 2) > 0 ? "done" : "compare", { width: 3.4, from: a + eps, to: b - eps }));
  const head = (row, text) => [note("fn", 0, s.label, "path"), note("qn", 1, `${row}. ${text}`, "active")];
  const signs = strip("sg", [...s.gaps, ...s.zeros], s.f, "done", "compare");
  const rises = strip("rs", [...s.gaps, ...s.level.map((l) => l[0])], slope, "done", "compare");
  const curves = strip("cv", [...s.gaps, ...s.bends], turn, "done", "compare");
  const say = (question, answer) => `${question} ${answer}`;
  const key = (up, down) => [{ label: up, value: "━━", state: "done" }, { label: down, value: "━━", state: "compare" }];
  const faint = guides.map((g) => ({ ...g, opacity: 0.45 }));
  return {
    steps: [
      { prims: [...head(1, "where does it live?"), ...gaps], caption: say("Where does it live, and is one half a copy of the other?", s.live), panels: [] },
      { prims: [...head(2, "zeros and signs"), ...gaps, ...zeros, ...signs], caption: say("Where is it 0, and what sign has it in between?", `${s.zero} The bar below the picture shows the sign.`), panels: key("above the axis", "below the axis") },
      { prims: [...head(3, "what rules at the edges?"), ...gaps, ...guides, ...zeros, ...signs], caption: say("What happens at every edge?", s.edge), panels: key("above the axis", "below the axis") },
      { prims: [...head(4, "rise and fall"), ...gaps, ...guides, ...zeros, ...levels, ...rises], caption: say("Where does it rise and where does it fall?", `${s.rise} The bar now shows rising and falling.`), panels: key("rises", "falls") },
      { prims: [...head(5, "the bend"), ...gaps, ...faint, ...levels, ...bends, ...curves], caption: say("Which way does it bend?", `${s.bend} The bar now shows bowl and dome.`), panels: key("bends like a bowl", "bends like a dome") },
      { prims: [...head(6, "join up"), ...gaps, ...faint, ...arcs, ...levels, ...bends], caption: say("Do the answers agree?", s.done), panels: key("bends like a bowl", "bends like a dome") },
    ],
  };
}
/* end of sketch */

/* The mean value theorem, in the order of its proof. */
const RULERS = {
  cubic: { label: "x³/30 − x", f: (x) => x ** 3 / 30 - x, d: (x) => (x * x) / 10 - 1 },
  bowl: { label: "x²/8 − 3", f: (x) => (x * x) / 8 - 3, d: (x) => x / 4 },
  wave: { label: "4·sin x", f: (x) => 4 * Math.sin(x), d: (x) => 4 * Math.cos(x) },
  corner: { label: "|x| − 3", f: (x) => Math.abs(x) - 3, d: (x) => Math.sign(x), odd: 0, why: "a corner" },
  root: { label: "3 · cube root of x", f: (x) => 3 * Math.cbrt(x), d: (x) => (x ? 1 / Math.cbrt(x) ** 2 : NaN), odd: 0, why: "an upright place" },
};

function ruler(p) {
  const s = RULERS[p.which] || RULERS.cubic;
  const p1 = num(p.a, -5, -9, 9);
  const p2 = num(p.b, 7, -9, 9);
  const a = Math.min(p1, p2);
  const b = Math.max(p1, p2) - a < 0.5 ? a + 0.5 : Math.max(p1, p2);
  const m = (s.f(b) - s.f(a)) / (b - a);
  const line = (x) => s.f(a) + m * (x - a);
  const high = (x) => s.f(x) - line(x);
  const odd = s.odd !== undefined && a < s.odd && s.odd < b;
  const straight = s.why === "a corner" && !odd;
  // Every place inside with the average slope: a change of sign of f' - m, away from the odd place.
  const n = 3000;
  const at = (i) => a + ((b - a) * (i + 0.5)) / (n + 1);
  const places = [];
  for (let i = 0; i < n && !straight; i += 1) {
    let u = at(i);
    let v = at(i + 1);
    if (odd && u <= s.odd && s.odd <= v) continue;
    const g = (x) => s.d(x) - m;
    if (g(u) * g(v) > 0) continue;
    for (let k = 0; k < 40; k += 1) {
      const mid = (u + v) / 2;
      if (g(u) * g(mid) <= 0) v = mid;
      else u = mid;
    }
    places.push((u + v) / 2);
  }
  let far = (a + b) / 2;
  for (let i = 0; i <= n; i += 1) if (Math.abs(high(at(i))) > Math.abs(high(far))) far = at(i);
  if (odd && Math.abs(high(s.odd)) >= Math.abs(high(far)) - 1e-3) far = s.odd;
  const atOdd = odd && far === s.odd;
  const fn = curve("fn", s.f, "path", { width: 3 });
  const ends = [...mark("a", a, s.f(a), "a", "ink", { dx: -14, dy: 18 }), ...mark("b", b, s.f(b), "b", "ink", { dx: 10, dy: 18 })];
  const chord = curve("chord", line, "active", { width: 2.6, from: a, to: b });
  const bars = [];
  for (let i = 1; i < 16; i += 1) {
    const x = a + ((b - a) * i) / 16;
    bars.push(...curve(`bar${i}`, (z) => line(x) + ((z - x) / 1e-3) * high(x), "muted", { width: 1.6, from: x, to: x + 1e-3 }));
  }
  const tall = curve("tall", (z) => line(far) + ((z - far) / 1e-3) * high(far), "warn", { width: 4, from: far, to: far + 1e-3 });
  const touch = (id, c, state) => curve(id, (x) => s.f(c) + m * (x - c), state, { width: 2, dashed: true, from: Math.max(VIEW.x[0], c - 3), to: Math.min(VIEW.x[1], c + 3) });
  const dot = (id, c, state) => (inView(c, s.f(c)) ? [{ k: "dot", id, x: sx(c), y: sy(s.f(c)), r: 6, state }] : []);
  const head = (row, text) => [note("fn-t", 0, s.label, "path"), note("qn", 1, `${row}. ${text}`, "active")];
  const slope = { label: "average slope", value: show(m, 3), state: "active" };
  const list = straight ? "all of them" : places.length ? listed(places.map((c) => show(c))) : "none";
  const count = { label: "places with this slope", value: list, state: places.length || straight ? "done" : "warn" };
  let end;
  if (straight) end = "From a to b the curve is itself a straight line, so every place has the average slope.";
  else if (!places.length) end = `The average slope is ${show(m, 3)}, and no place between a and b has it. There is ${s.why} at 0, so the theorem promised nothing.`;
  else end = `${places.length === 1 ? "One place has" : `${places.length} places have`} the average slope ${show(m, 3)}: ${list}. The middle is ${show((a + b) / 2)}.${odd ? ` There is ${s.why} at 0, so the theorem promised nothing, and the result is there all the same.` : ""}`;
  return {
    steps: [
      { prims: [...head(1, "the line through the ends"), ...fn, ...chord, ...ends], caption: `From a = ${show(a)} to b = ${show(b)} the function changes by ${show(s.f(b) - s.f(a))}. Over the length ${show(b - a)} that is an average slope of ${show(m, 3)}.`, panels: [slope] },
      { prims: [...head(2, "the height above the line"), ...bars, ...fn, ...chord, ...ends], caption: straight ? "The curve lies on the line, so the height is 0 everywhere." : "Take the line away and look at the height of the curve above it, or its depth below it. At both ends it is 0.", panels: [slope] },
      { prims: [...head(3, "the largest height"), ...bars, ...fn, ...chord, ...tall, ...(atOdd || straight ? [] : touch("touch", far, "warn")), ...dot("top", far, "warn"), ...ends], caption: straight ? "There is no largest height, because all of them are 0." : atOdd ? `The largest height is at ${show(far)}, exactly at the corner. The curve has no slope there, and the argument stops.` : `The largest height is at ${show(far)}. There the height is level, so the curve has the slope of the line.`, panels: [slope] },
      { prims: [...head(4, "every such place"), ...fn, ...chord, ...places.flatMap((c, i) => [...touch(`t${i}`, c, "done"), ...dot(`c${i}`, c, "done")]), ...ends], caption: end, panels: [slope, count] },
    ],
  };
}
/* end of ruler */

/* Two functions that are 0 at the same place, under a magnifying glass. */
const LENSES = {
  two: { label: "sin 2x over eˣ − 1", f: (x) => Math.sin(2 * x), g: (x) => Math.expm1(x), fn: "sin 2x", gn: "eˣ − 1", m: [1, 1], c: [2, 1], end: "2" },
  gate: { label: "x over eˣ − 1", f: (x) => x, g: (x) => Math.expm1(x), fn: "x", gn: "eˣ − 1", m: [1, 1], c: [1, 1], end: "1" },
  cosine: { label: "1 − cos x over x²", f: (x) => 2 * Math.sin(x / 2) ** 2, g: (x) => x * x, fn: "1 − cos x", gn: "x²", m: [2, 2], c: [1 / 2, 1], end: "1/2" },
  flat: { label: "x² over sin x", f: (x) => x * x, g: Math.sin, fn: "x²", gn: "sin x", m: [2, 1], c: [1, 1], end: "0" },
  steep: { label: "eˣ − 1 over x²", f: (x) => Math.expm1(x), g: (x) => x * x, fn: "eˣ − 1", gn: "x²", m: [1, 2], c: [1, 1], end: "none" },
  third: { label: "x − sin x over x³", f: (x) => (Math.abs(x) < 0.02 ? x ** 3 / 6 - x ** 5 / 120 : x - Math.sin(x)), g: (x) => x ** 3, fn: "x − sin x", gn: "x³", m: [3, 3], c: [1 / 6, 1], end: "1/6" },
};

function lens(p) {
  const s = LENSES[p.which] || LENSES.two;
  const wide = 10 ** num(p.zoom, 0, 0, 3);
  const row = Math.round(num(p.power, 1, 1, 3));
  const tall = wide ** row;
  const seen = (h) => (x) => h(x / wide) * tall;
  const top = seen(s.f);
  const bottom = seen(s.g);
  const at = 1.5;
  const here = at / wide;
  const ratio = s.f(here) / s.g(here);
  const dot = (id, y, state) => (inView(at, y) ? [{ k: "dot", id, x: sx(at), y: sy(y), r: 6, state }] : []);
  const times = (v) => Math.round(v).toLocaleString("en-US");
  const look = (m) => (wide < 5 ? "" : m > row ? "flat" : m < row ? "gone" : "seen");
  const looks = [look(s.m[0]), look(s.m[1])];
  const said = (name, l, m, c) => (l === "flat" ? `${name} lies almost flat on the axis: this stretch is too small to show it.` : l === "gone" ? `${name} has left the picture, almost upright.` : `${name} looks like ${m === 1 ? (c === 1 ? "the straight line y = x" : `a straight line of slope ${show(c)}`) : `${c === 1 ? "" : `${c === 1 / 2 ? "½" : "⅙"} · `}${m === 2 ? "x²" : "x³"}`} and does not change any more.`);
  let caption;
  if (wide < 5) caption = `Both curves are 0 at 0. At x = ${show(here, 3)}, marked by dots, their quotient is ${show(ratio, 4)}. Turn the magnification up.`;
  else if (wide < 50 && (looks[0] !== "seen" || looks[1] !== "seen")) caption = `The picture still changes. ${[[s.fn, looks[0]], [s.gn, looks[1]]].filter(([, l]) => l !== "seen").map(([name, l]) => `${name} is getting ${l === "flat" ? "flatter" : "steeper"}`).join(", and ")}. Turn the magnification up further.`;
  else {
    caption = `${said(s.fn, looks[0], s.m[0], s.c[0])} ${said(s.gn, looks[1], s.m[1], s.c[1])}`;
    if (looks[0] === "seen" && looks[1] === "seen") caption += ` The heights compare like these two, so the quotient goes to ${s.end}.`;
    else if (looks[0] === "flat" && looks[1] === "flat") caption += " Stretch the height more.";
    else caption += s.m[0] > s.m[1] ? " The top is the flatter of the two at every setting, so the quotient goes to 0." : s.m[0] < s.m[1] ? " The bottom is the flatter of the two at every setting, so the quotient passes every bound." : " Stretch the height less.";
  }
  return {
    prims: [
      note("fn-t", 0, `top: ${s.fn}`, "path"),
      note("gn-t", 1, `bottom: ${s.gn}`, "compare"),
      ...curve("bottom", bottom, "compare", { width: 3 }),
      ...curve("top", top, "path", { width: 3 }),
      ...dot("g", bottom(at), "compare"),
      ...dot("f", top(at), "path"),
    ],
    caption,
    panels: [
      { label: "width enlarged", value: `${times(wide)} times`, state: "active" },
      { label: "height enlarged", value: `${times(tall)} times`, state: "active" },
      { label: `quotient at x = ${show(here, 5)}`, value: show(ratio, 4), state: "done" },
    ],
  };
}
/* end of lens */

/* Newton's method, one round for each step: the tangent at the guess and the place where it meets the axis. */
const TANGENTS = {
  bowl: { label: "x²/8 − 2", tip: "", f: (x) => (x * x) / 8 - 2, d: (x) => x / 4, zeros: [-4, 4] },
  wave: { label: "4·sin x", tip: "try 1.5", f: (x) => 4 * Math.sin(x), d: (x) => 4 * Math.cos(x), zeros: [-3, -2, -1, 0, 1, 2, 3].map((k) => k * Math.PI) },
  circle: { label: "x³/8 − x + 2", tip: "try 0", f: (x) => x ** 3 / 8 - x + 2, d: (x) => (3 * x * x) / 8 - 1, zeros: [-3.5385847] },
  run: { label: "6x·e^(−x)", tip: "try 2", f: (x) => 6 * x * Math.exp(-x), d: (x) => 6 * (1 - x) * Math.exp(-x), zeros: [0] },
  root: { label: "3 · cube root of x", tip: "try 1", f: (x) => 3 * Math.cbrt(x), d: (x) => 1 / Math.cbrt(x) ** 2, zeros: [0] },
  double: { label: "(x − 2)²/4", tip: "try 7", f: (x) => (x - 2) ** 2 / 4, d: (x) => (x - 2) / 2, zeros: [2] },
  none: { label: "x²/4 + 1", tip: "try 1", f: (x) => (x * x) / 4 + 1, d: (x) => x / 2, zeros: [] },
};

function newton(p) {
  const s = TANGENTS[p.which] || TANGENTS.bowl;
  const start = num(p.start, 8, -9, 9);
  const still = 5e-7;
  // The guesses, until they stand still, the tangent is level or 60 rounds are over.
  const xs = [start];
  let stop = "";
  while (xs.length <= 60 && !stop) {
    const x = xs[xs.length - 1];
    const y = s.f(x);
    if (Math.abs(y) < 1e-14) stop = "zero";
    else if (Math.abs(s.d(x)) < 1e-12) stop = "level";
    else {
      xs.push(x - y / s.d(x));
      if (Math.abs(y / s.d(x)) < still) stop = "still";
      else if (Math.abs(xs[xs.length - 1]) > 1e6) stop = "gone";
    }
  }
  const last = xs[xs.length - 1];
  const rounds = xs.length - 1;
  const settled = stop === "still" || stop === "zero";
  const near = s.zeros.length ? s.zeros.reduce((u, v) => (Math.abs(v - start) < Math.abs(u - start) - 1e-9 ? v : u)) : NaN;
  const back = xs.length > 40 && Math.abs(xs[40] - xs[38]) < 1e-6 && Math.abs(xs[40] - xs[39]) > 0.01;
  const verdict = () => {
    if (settled) {
      const slow = rounds > 12 ? ` That took ${rounds} rounds. The curve only touches the axis there, and each round just halves the distance.` : "";
      const other = Math.abs(last - near) > 0.01 ? ` The zero nearest to the start is ${show(near, 3)}, but the tangents have led to another one.` : "";
      return `The guess stands still at ${show(last, 6)}.${slow}${other}`;
    }
    if (back) return `The guesses go round between ${show(xs[40], 3)} and ${show(xs[39], 3)} for ever.`;
    if (stop === "gone") return "Each guess is further away than the one before. The rounds never come back.";
    if (!s.zeros.length) return "The guesses jump about without end, because there is no zero to find.";
    return `After 60 rounds the guess is ${show(last, 1)} and still moving away. The curve sinks towards the axis there, and the tangents run after a zero that it does not have.`;
  };
  const fn = curve("fn", s.f, "path", { width: 3 });
  const head = (k, text) => [note("fn-t", 0, s.label, "path"), note("qn", 1, `round ${k}. ${text}`, "active")];
  const old = (k) => xs.slice(0, k).flatMap((x, i) => (inView(x, 0) ? [{ k: "dot", id: `old${i}`, x: sx(x), y: sy(0), r: 4, state: "muted" }] : []));
  const upright = (id, x, state) => (Math.abs(x) <= VIEW.x[1] ? [segment(id, x, 0, x, Math.max(VIEW.y[0], Math.min(VIEW.y[1], s.f(x))), state, { width: 2.4, dashed: true })] : []);
  const steps = [];
  for (let k = 0; k < xs.length && k < 7; k += 1) {
    const x = xs[k];
    const y = s.f(x);
    const m = s.d(x);
    const base = [...fn, ...old(k), ...upright("tall", x, "warn"), ...(inView(x, y) ? [{ k: "dot", id: "on", x: sx(x), y: sy(y), r: 6, state: "path" }] : []), ...mark("now", x, 0, show(x, 3), "warn", xs[k + 1] > x ? { dx: -7, dy: y > 0 ? 28 : -12, anchor: "end" } : { dx: 7, dy: y > 0 ? 28 : -12 })];
    const read = [{ label: "guess", value: show(x, 6), state: "warn" }, { label: "height", value: show(y, 4), state: "path" }, { label: "slope", value: show(m, 4), state: "compare" }];
    if (k === xs.length - 1) {
      // No next guess: a level tangent, or a start that is a zero already.
      const flat = stop === "level";
      steps.push({
        prims: [...head(k + 1, flat ? "a level tangent" : "nothing left to do"), ...(flat ? curve("tan", () => y, "compare", { width: 2.4 }) : []), ...base],
        caption: flat ? `At ${show(x, 3)} the tangent is level. It never meets the axis, so there is no next guess.` : `At ${show(x, 6)} the height is 0. ${k ? verdict() : "The start is a zero already."}`,
        panels: read,
      });
      break;
    }
    const next = xs[k + 1];
    const reach = curve("tan", (v) => y + m * (v - x), "compare", { width: 2.4, from: Math.max(VIEW.x[0], Math.min(x, next) - 0.6), to: Math.min(VIEW.x[1], Math.max(x, next) + 0.6) });
    const land = mark("next", next, 0, show(next, 3), "done", next < x ? { dx: -7, dy: y > 0 ? 28 : -12, anchor: "end" } : { dx: 7, dy: y > 0 ? 28 : -12 });
    const step = Math.abs(y / m) < still ? "Height divided by slope is less than a millionth, so the guess hardly moves." : `Height divided by slope is ${show(y / m, 6)}. Take it away from ${show(x, 6)}: the tangent meets the axis at ${show(next, 6)}.`;
    const out = Math.abs(next) > VIEW.x[1];
    const end = k === xs.length - 2 || k === 6 || out;
    let text = out && inView(x, 0) ? `${step} That is outside the picture.` : step;
    if (end) text = `${text} ${out && settled && rounds > k + 1 ? "The rounds go on out there. " : ""}${k === 6 && settled && rounds > 7 ? "It is not over yet. " : ""}${verdict()}`;
    steps.push({ prims: [...head(k + 1, "the tangent lands"), ...reach, ...base, ...land], caption: text, panels: [...read, { label: "next guess", value: show(next, 6), state: "done" }] });
    if (out) break;
  }
  return { steps };
}
/* end of newton */

/* A change as a pile of columns: a rate, a way of reading it and a number of pieces. */
const RATES = {
  rise: { label: "a ferry that picks up speed: 6.5·(1 − e^(−x/2.5))", short: "6.5·(1 − e^(−x/2.5))", f: (x) => 6.5 * (1 - Math.exp(-x / 2.5)), total: 6.5 * (8 - 2.5 * (1 - Math.exp(-3.2))) },
  puff: { label: "a puff of air: 6.5·x·e^(1−x)", short: "6.5·x·e^(1−x)", f: (x) => 6.5 * x * Math.exp(1 - x), total: 6.5 * Math.E * (1 - 9 * Math.exp(-8)) },
  turn: { label: "forward, then back: 5·cos(πx/6)", short: "5·cos(πx/6)", f: (x) => 5 * Math.cos((Math.PI * x) / 6), total: (30 / Math.PI) * Math.sin((4 * Math.PI) / 3) },
};
const READINGS = { left: "at the start of each piece", right: "at the end of each piece", mean: "the mean of start and end", middle: "in the middle of each piece" };

function pile(p) {
  const s = RATES[p.which] || RATES.rise;
  const rule = READINGS[p.rule] ? p.rule : "left";
  const n = Math.round(num(p.n, 4, 1, 60));
  const w = 8 / n;
  const prims = [];
  let sum = 0;
  for (let k = 0; k < n; k++) {
    const a = k * w;
    const b = a + w;
    const [u, v] = { left: [s.f(a), s.f(a)], right: [s.f(b), s.f(b)], mean: [s.f(a), s.f(b)], middle: [s.f(a + w / 2), s.f(a + w / 2)] }[rule];
    sum += ((u + v) / 2) * w;
    // A slanting roof that crosses the axis makes two triangles, one on each side.
    if (u * v < 0) {
      const z = a + (w * u) / (u - v);
      prims.push({ k: "path", id: `c${k}`, closed: true, fill: true, state: u > 0 ? "done" : "warn", width: 1, points: [[sx(a), sy(0)], [sx(a), sy(u)], [sx(z), sy(0)]] });
      prims.push({ k: "path", id: `d${k}`, closed: true, fill: true, state: v > 0 ? "done" : "warn", width: 1, points: [[sx(z), sy(0)], [sx(b), sy(v)], [sx(b), sy(0)]] });
    } else if (u || v) {
      prims.push({ k: "path", id: `c${k}`, closed: true, fill: true, state: u + v > 0 ? "done" : "warn", width: 1, points: [[sx(a), sy(0)], [sx(a), sy(u)], [sx(b), sy(v)], [sx(b), sy(0)]] });
    }
  }
  prims.push(...curve("base", s.f, "path", { from: 0, to: 8, width: 3 }));
  prims.push(note("eq", 0, s.short, "path"), note("eq1", 1, "from 0 to 8", "path"), note("eq2", 2, n === 1 ? "one piece" : `${n} pieces`, "muted"), note("eq3", 3, `read ${{ left: "at the start", right: "at the end", mean: "at both ends", middle: "in the middle" }[rule]}`, "muted"));
  const miss = sum - s.total;
  const size = show(Math.abs(miss), 4);
  const side = size === "0" ? "That is the true change, to four digits." : `That is ${size} ${miss > 0 ? "too much" : "too little"}.`;
  const below = p.which === "turn" ? " Columns below the axis count as negative." : "";
  return {
    prims,
    caption: `${n === 1 ? "One column" : `${n} columns`} of the width ${show(w, 3)} ${n === 1 ? "adds" : "add"} up to ${show(sum, 3)}. The true change is ${show(s.total, 3)}. ${side}${below}`,
    panels: [{ label: "sum of the columns", value: show(sum, 4), state: "done" }, { label: "true change", value: show(s.total, 4), state: "path" }, { label: "miss", value: show(miss, 4), state: "warn" }],
  };
}
/* end of pile */

/* An integral from random cuts and random readings: the choice does not matter once every piece is short. */
const CUTTABLE = {
  hollow: { label: "x²/12, from 0 to 9", f: (x) => (x * x) / 12, b: 9, total: 20.25, swing: (u, v) => (v * v - u * u) / 12 },
  root: { label: "2·√x, from 0 to 9", f: (x) => 2 * Math.sqrt(x), b: 9, total: 36, swing: (u, v) => 2 * (Math.sqrt(v) - Math.sqrt(u)) },
  jump: { label: "a step at 4: −3, then 5, from 0 to 9", f: (x) => (x < 4 ? -3 : 5), b: 9, total: 13, swing: (u, v) => (u < 4 && v >= 4 ? 8 : 0), breaks: 4 },
};

function cuts(p) {
  const s = CUTTABLE[p.which] || CUTTABLE.hollow;
  const n = Math.round(num(p.n, 6, 1, 80));
  // A small generator of random numbers, so that the same deal always looks the same.
  let seed = (Math.round(num(p.deal, 1, 1, 50)) * 7919 + n * 104729) % 2147483647;
  const chance = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
  for (let k = 0; k < 5; k++) chance();
  const xs = [0, ...Array.from({ length: n - 1 }, () => s.b * chance()).sort((u, v) => u - v), s.b];
  let sum = 0;
  let doubt = 0;
  let widest = 0;
  const prims = [];
  const dots = [];
  for (let k = 0; k < n; k++) {
    const w = xs[k + 1] - xs[k];
    const at = xs[k] + w * chance();
    const y = s.f(at);
    sum += y * w;
    doubt += s.swing(xs[k], xs[k + 1]) * w;
    widest = Math.max(widest, w);
    prims.push({ k: "path", id: `c${k}`, closed: true, fill: true, state: y < 0 ? "warn" : "done", width: 1, points: [[sx(xs[k]), sy(0)], [sx(xs[k]), sy(y)], [sx(xs[k + 1]), sy(y)], [sx(xs[k + 1]), sy(0)]] });
    if (n <= 30) dots.push({ k: "dot", id: `r${k}`, x: sx(at), y: sy(y), r: 4, state: "active" });
  }
  if (s.breaks) prims.push(...curve("base", s.f, "path", { from: 0, to: s.breaks - 1e-6, width: 3 }), ...curve("base2", s.f, "path", { from: s.breaks, to: s.b, width: 3 }));
  else prims.push(...curve("base", s.f, "path", { from: 0, to: s.b, width: 3 }));
  prims.push(...dots, note("eq", 0, s.label.split(", from")[0], "path"), note("eq1", 1, `${n === 1 ? "one piece" : `${n} pieces`}, deal ${Math.round(num(p.deal, 1, 1, 50))}`, "muted"));
  return {
    prims,
    caption: `${n === 1 ? "One piece" : `${n} pieces`}, cut at random, with a random reading in each. The sum is ${show(sum, 3)}, and the integral is ${show(s.total, 3)}. The widest piece is ${show(widest, 2)}. The lower and the upper sum for these cuts are ${show(doubt, 2)} apart, so no choice of readings could be further off than that.`,
    panels: [{ label: "this sum", value: show(sum, 3), state: "done" }, { label: "integral", value: show(s.total, 3), state: "path" }, { label: "off by", value: show(sum - s.total, 3), state: "warn" }, { label: "upper minus lower", value: show(doubt, 3) }],
  };
}
/* end of cuts */

/* The area that has been swept so far, as a second curve whose slope is the height of the first. */
const SWEEPS = {
  road: { label: "1.2 − 0.075x²", f: (x) => 1.2 - 0.075 * x * x, area: (x) => 1.2 * x - 0.025 * x ** 3 },
  wave: { label: "2·cos(0.6x)", f: (x) => 2 * Math.cos(0.6 * x), area: (x) => (2 / 0.6) * Math.sin(0.6 * x) },
  step: { label: "0.7, then −1: a jump at 3", f: (x) => (x < 3 ? 0.7 : -1), area: (x) => (x < 3 ? 0.7 * x : 2.1 - (x - 3)), breaks: 3 },
  bell: {
    label: "1.8·e^(−x²/4), no formula",
    f: (x) => 1.8 * Math.exp((-x * x) / 4),
    // No formula exists, so the area is a sum of 200 columns with the height in the middle.
    area: (x) => { let s = 0; for (let k = 0; k < 200; k++) s += 1.8 * Math.exp(-((((k + 0.5) * x) / 200) ** 2) / 4); return (s * x) / 200; },
  },
};

function sweep(p) {
  const s = SWEEPS[p.which] || SWEEPS.road;
  const a = num(p.a, 0, -8, 8);
  const x = num(p.x, 3, -8, 8);
  const area = (v) => s.area(v) - s.area(a);
  const prims = [];
  // Fill between the start and the end, one piece for each sign.
  const n = 240;
  let run = [];
  let sign = 0;
  let count = 0;
  const flush = () => {
    if (run.length > 1) prims.push({ k: "path", id: `s${count++}`, closed: true, fill: true, state: sign * (x - a) > 0 ? "done" : "warn", width: 1, points: [[sx(run[0][0]), sy(0)], ...run.map(([u, v]) => [sx(u), sy(v)]), [sx(run[run.length - 1][0]), sy(0)]] });
    run = [];
  };
  for (let k = 0; k <= n; k++) {
    const u = a + ((x - a) * k) / n;
    const v = s.f(u);
    if (Math.sign(v) !== sign) { flush(); sign = Math.sign(v); }
    run.push([u, v]);
  }
  flush();
  if (s.breaks) prims.push(...curve("f1", s.f, "path", { from: -9, to: s.breaks - 1e-6, width: 3 }), ...curve("f2", s.f, "path", { from: s.breaks, to: 9, width: 3 }));
  else prims.push(...curve("f1", s.f, "path", { from: -9, to: 9, width: 3 }));
  prims.push(...curve("whole", area, "active", { from: -9, to: 9, width: 1.5, dashed: true }), ...curve("sofar", area, "active", { from: Math.min(a, x), to: Math.max(a, x), width: 3 }));
  const h = s.f(x);
  const y = area(x);
  const corner = s.breaks === x;
  const reach = 1.6 / Math.hypot(1, h);
  if (inView(x, y)) {
    prims.push(segment("link", x, 0, x, y, "muted", { dashed: true, width: 1.5 }));
    if (!corner) prims.push(segment("slope", x - reach, y - reach * h, x + reach, y + reach * h, "compare", { width: 3 }));
    prims.push({ k: "dot", id: "now", x: sx(x), y: sy(y), r: 6, state: "active" });
  }
  prims.push({ k: "dot", id: "top", x: sx(x), y: sy(h), r: 5, state: "path" });
  prims.push(note("n0", 0, s.breaks ? "f = 0.7, then −1" : `f = ${s.label.split(",")[0]}`, "path"), note("n1", 1, `start ${show(a)}, end ${show(x)}`, "muted"));
  const words = corner
    ? "Here f jumps, and the area has a corner: a slope of 0.7 on the left and of −1 on the right, but none at the place itself."
    : `There f has the height ${show(h, 3)}, and that is the slope of the second curve at this place.`;
  return {
    prims,
    caption: `Swept from ${show(a)} to ${show(x)}, the area is ${show(y, 3)}. ${words}${a === 0 ? "" : " Another start only shifts the second curve up or down."}`,
    panels: [{ label: "height f(x)", value: show(h, 3), state: "path" }, { label: "area so far", value: show(y, 3), state: "active" }, { label: "its slope", value: corner ? "none" : show(h, 3), state: "compare" }],
  };
}
/* end of sweep */

/* A field of slopes, and the one antiderivative that passes a chosen point. */
const FLOWS = {
  wave: { label: "f = cos x", f: Math.cos, area: Math.sin, formula: "sin x + C" },
  line: { label: "f = x/2 − 1", f: (x) => x / 2 - 1, area: (x) => (x * x) / 4 - x, formula: "x²/4 − x + C" },
  over: { label: "f = 1/x, two stretches", f: (x) => (x === 0 ? NaN : 1 / x), area: (x) => (x === 0 ? NaN : Math.log(Math.abs(x))), formula: "ln|x| + C", split: true },
  grow: { label: "f = 0.5·e^(0.3x)", f: (x) => 0.5 * Math.exp(0.3 * x), area: (x) => (0.5 / 0.3) * Math.exp(0.3 * x), formula: "1.667·e^(0.3x) + C" },
};

function flow(p) {
  const s = FLOWS[p.which] || FLOWS.wave;
  const x0 = num(p.x, 2, -9, 9);
  const y0 = num(p.y, 1, -6, 6);
  const prims = [];
  for (let i = -9; i <= 9; i++) {
    const h = s.f(i);
    if (!Number.isFinite(h)) continue;
    // The view has 25 pixels for a unit both ways, so a slope is drawn at its true angle.
    const dx = 0.3 / Math.hypot(1, h);
    for (let j = -6; j <= 6; j++) prims.push(segment(`k${i}_${j}`, i - dx, j - h * dx, i + dx, j + h * dx, "muted", { width: 1.5 }));
  }
  const hole = s.split && x0 === 0;
  if (hole) {
    prims.push(note("eq", 0, s.label.split(",")[0], "path"));
    return { prims, caption: "At x = 0 there is no slope 1/x, so no antiderivative passes this line. Move the point to one side.", panels: [{ label: "C", value: "none", state: "warn" }] };
  }
  const c = y0 - s.area(x0);
  const range = s.split ? (x0 > 0 ? { from: 0.001, to: 10 } : { from: -10, to: -0.001 }) : {};
  prims.push(...curve("one", (x) => s.area(x) + c, "active", { ...range, width: 3 }));
  prims.push({ k: "dot", id: "known", x: sx(x0), y: sy(y0), r: 6, state: "compare" });
  prims.push(note("eq", 0, s.label.split(",")[0], "path"), note("eq1", 1, `C = ${show(c, 3)}`, "active"));
  return {
    prims,
    caption: `The curve through (${show(x0)}, ${show(y0)}) is ${s.formula} with C = ${show(c, 3)}. ${s.split ? "It fills only one side of 0. The other side is free to have a constant of its own." : "Move the point up or down, and the whole curve moves with it. Its shape stays."}`,
    panels: [{ label: "slope at the point", value: show(s.f(x0), 3), state: "path" }, { label: "C", value: show(c, 3), state: "active" }],
  };
}
/* end of flow */

/* One integral on two rulers: strips above the axis over x, the same strips below it over u. */
const SWAPS = {
  half: { label: "u = x²/2", g: (x) => (x * x) / 2, slope: (x) => x, f: (u) => 4 * Math.exp(-u / 3), top: "4x·e^(−x²/6)", low: "4·e^(−u/3)", least: -4, end: 4, turn: 0, at: (a, b) => (a + b) / 2, whole: (a, b) => 12 * (Math.exp(-a / 3) - Math.exp(-b / 3)) },
  twice: { label: "u = 2x", g: (x) => 2 * x, slope: () => 2, f: (u) => 1.8 + Math.cos(u), top: "3.6 + 2·cos 2x", low: "1.8 + cos u", least: -4, end: 4, at: (a, b) => (a + b) / 2, whole: (a, b) => 1.8 * (b - a) + Math.sin(b) - Math.sin(a) },
  log: { label: "u = 2·ln x", g: (x) => 2 * Math.log(x), slope: (x) => 2 / x, f: (u) => 1.2 * u, top: "4.8·(ln x)/x", low: "1.2·u", least: 1, end: 9, at: (a, b) => (b - a) / Math.log(b / a), whole: (a, b) => 0.6 * (b * b - a * a) },
};

function swap(p) {
  const s = SWAPS[p.which] || SWAPS.half;
  const a = Math.max(s.least, num(p.a, 0, -4, 3));
  const n = Math.round(num(p.n, 8, 1, 30));
  const pick = Math.min(n, Math.round(num(p.k, 3, 1, 30)));
  const h = (s.end - a) / n;
  const prims = [];
  const front = [];
  let above = 0;
  let below = 0;
  let mine = null;
  for (let k = 0; k < n; k++) {
    const x0 = a + k * h;
    const x1 = x0 + h;
    // The place where the slope of the ruler is exactly the ratio of the two widths.
    const c = s.at(x0, x1);
    const high = s.f(s.g(c)) * s.slope(c);
    const deep = s.f(s.g(c));
    const u0 = s.g(x0);
    const u1 = s.g(x1);
    above += high * h;
    below += deep * (u1 - u0);
    const on = k + 1 === pick;
    const tone = on ? "active" : high < 0 ? "warn" : "done";
    const box = (id, l, r, y) => ({ k: "path", id, closed: true, fill: true, state: tone, width: on ? 2 : 1, points: [[sx(l), sy(0)], [sx(l), sy(y)], [sx(r), sy(y)], [sx(r), sy(0)]] });
    const out = on ? front : prims;
    out.push(box(`t${k}`, x0, x1, high), box(`b${k}`, u0, u1, -deep));
    if (on) mine = { high, deep, w: u1 - u0, area: high * h };
  }
  const uLow = Math.min(s.g(a), s.turn === undefined || a > 0 ? s.g(a) : 0);
  const uHigh = Math.max(s.g(a), s.g(s.end));
  prims.push(...front);
  prims.push(...curve("top", (x) => s.f(s.g(x)) * s.slope(x), "path", { from: a, to: s.end, width: 3 }), ...curve("low", (u) => -s.f(u), "compare", { from: uLow, to: uHigh, width: 3 }));
  prims.push(note("eq", 0, s.label, "ink"), { k: "text", id: "lt", x: BOX.x + 8, y: sy(4.2), text: "above: x", size: 14, variant: "mono", state: "path", anchor: "start" }, { k: "text", id: "lb", x: BOX.x + 8, y: sy(-6), text: "below: u", size: 14, variant: "mono", state: "compare", anchor: "start" });
  const turned = s.turn !== undefined && a < s.turn;
  const strip = `Strip ${pick} of ${n}: above it is ${show(h, 3)} wide and ${show(mine.high, 3)} high, below ${show(mine.w, 3)} wide and ${show(mine.deep, 3)} high. Both products are ${show(mine.area, 3)}.`;
  return {
    prims,
    caption: `${strip} All strips together give ${show(above, 3)} above and ${show(below, 3)} below. The integral is ${show(s.whole(s.g(a), s.g(s.end)), 3)}.${turned ? " Left of 0 the ruler u runs backwards, so its widths are negative there. What it takes away on the way back it adds again on the way out." : ""}${s.least === 1 && num(p.a, 0, -4, 3) < 1 ? " This ruler starts at x = 1." : ""}`,
    panels: [{ label: "strip above", value: `${show(h, 3)} × ${show(mine.high, 3)}`, state: "path" }, { label: "strip below", value: `${show(mine.w, 3)} × ${show(mine.deep, 3)}`, state: "compare" }, { label: "all strips", value: show(above, 3), state: "done" }],
  };
}
/* end of swap */

/* The same region by columns and by rows: integration by parts as two ways of counting. */
const PILES = {
  leave: { label: "6·e^(−x/3), falling", f: (x) => 6 * Math.exp(-x / 3), back: (y) => -3 * Math.log(y / 6), area: (x) => -18 * Math.exp(-x / 3), least: 0 },
  root: { label: "2·√x, rising", f: (x) => 2 * Math.sqrt(x), back: (y) => (y * y) / 4, area: (x) => (4 / 3) * x ** 1.5, least: 0 },
  log: { label: "2.5·ln x, rising", f: (x) => 2.5 * Math.log(x), back: (y) => Math.exp(y / 2.5), area: (x) => 2.5 * (x * Math.log(x) - x), least: 1 },
};

function rowsAndColumns(p) {
  const s = PILES[p.which] || PILES.leave;
  const a = Math.max(s.least, num(p.a, 0, 0, 8));
  const b = Math.max(a + 0.5, num(p.b, 6, 0.5, 9));
  const n = Math.round(num(p.n, 8, 2, 24));
  const prims = [];
  const fall = s.f(b) < s.f(a);
  const lo = Math.min(s.f(a), s.f(b));
  const hi = Math.max(s.f(a), s.f(b));
  const shape = (id, points, state, width = 1) => ({ k: "path", id, closed: true, fill: true, state, width, points: points.map(([x, y]) => [sx(x), sy(y)]) });
  const edge = (from, to, steps, at) => Array.from({ length: steps + 1 }, (_, k) => at(from + ((to - from) * k) / steps));
  // Rising: the columns lie under the curve and the rows to the left of it. Falling: the rows are a part of the columns.
  if (!fall) for (let k = 0; k < n; k++) {
    const l = a + ((b - a) * k) / n;
    const r = a + ((b - a) * (k + 1)) / n;
    prims.push(shape(`c${k}`, [[l, 0], ...edge(l, r, 8, (x) => [x, s.f(x)]), [r, 0]], "done"));
  }
  if (fall) prims.push(shape("block", [[0, 0], [0, lo], [b, lo], [b, 0]], "active", 2));
  for (let k = 0; k < n; k++) {
    const l = lo + ((hi - lo) * k) / n;
    const h = lo + ((hi - lo) * (k + 1)) / n;
    prims.push(shape(`r${k}`, [[0, l], ...edge(l, h, 8, (y) => [s.back(y), y]), [0, h]], "compare"));
  }
  if (a > 0) prims.push(segment("ia", a, 0, a, s.f(a), "warn", { width: 2 }), segment("ja", 0, s.f(a), a, s.f(a), "warn", { width: 2 }));
  prims.push(segment("ib", b, 0, b, s.f(b), "active", { width: 2.5 }), segment("jb", 0, s.f(b), b, s.f(b), "active", { width: 2.5 }));
  prims.push(...curve("f", s.f, "path", { from: s.least, to: 9.8, width: 3 }));
  prims.push({ k: "dot", id: "pa", x: sx(a), y: sy(s.f(a)), r: 5, state: "warn" }, { k: "dot", id: "pb", x: sx(b), y: sy(s.f(b)), r: 5, state: "active" });
  const columns = s.area(b) - s.area(a);
  const change = b * s.f(b) - a * s.f(a);
  const rows = Math.abs(change - columns);
  prims.push(note("n0", 0, `y = ${s.label.split(",")[0]}`, "path"), note("n1", 1, `from ${show(a)} to ${show(b)}`, "muted"));
  const small = a > 0 ? ` minus ${show(a)} · ${show(s.f(a))}` : "";
  return {
    prims,
    caption: `The rectangle at the end${a > 0 ? ", without the one at the start," : ""} is ${show(b)} · ${show(s.f(b))}${small} = ${show(change, 2)}. The rows have the area ${show(rows, 2)}. ${fall ? `The curve falls, so the area under it is rectangle plus rows: ${show(columns, 2)}.${a > 0 ? "" : " The rows are those who have left, and the block is those who are still there."}` : `The curve rises, so the area under it is rectangle minus rows: ${show(columns, 2)}.`}`,
    panels: [{ label: "bracket", value: show(change, 2), state: "active" }, { label: "by rows", value: show(rows, 2), state: "compare" }, { label: "area under the curve", value: show(columns, 2), state: "done" }],
  };
}
/* end of rows */

/* A root as the side of a right triangle, and the area under it in strips of equal angle. */
const ROOTS = {
  minus: { label: "√(25 − x²), 5 is the longest side", a: 5, name: "√(25 − x²)", root: (x) => Math.sqrt(Math.max(0, 25 - x * x)), angle: (x) => Math.asin(Math.min(1, x / 5)), at: (t) => 5 * Math.sin(t), rule: "x = 5·sin θ, root = 5·cos θ" },
  plus: { label: "√(9 + x²), the root is the longest side", a: 3, name: "√(9 + x²)", root: (x) => Math.sqrt(9 + x * x), angle: (x) => Math.atan(x / 3), at: (t) => 3 * Math.tan(t), rule: "x = 3·tan θ, root = 3/cos θ" },
  over: { label: "√(x² − 9), x is the longest side", a: 3, name: "√(x² − 9)", root: (x) => Math.sqrt(Math.max(0, x * x - 9)), angle: (x) => Math.acos(Math.min(1, 3 / x)), at: (t) => 3 / Math.cos(t), rule: "x = 3/cos θ, root = 3·tan θ" },
};

function rootTriangle(p) {
  const kind = ROOTS[p.root] ? p.root : "minus";
  const s = ROOTS[kind];
  const [lo, hi] = kind === "minus" ? [0, 5] : kind === "plus" ? [0, 6] : [3, 7];
  const x = Math.min(hi, Math.max(lo + 0.1, num(p.x, 4, 0, 7)));
  const n = Math.round(num(p.n, 8, 2, 20));
  const angle = s.angle(x);
  const root = s.root(x);
  const prims = [];
  // The triangle, with the angle at its lower left corner.
  const sides = kind === "minus" ? [root, x, 5] : kind === "plus" ? [3, x, root] : [3, root, x];
  const [low, side] = sides.map((v) => 0.84 * v);
  const [px, py] = [-9.2, -6.2];
  const names = { minus: ["root", "x", "5"], plus: ["3", "x", "root"], over: ["3", "root", "x"] }[kind];
  const tone = (name) => (name === "root" ? "warn" : name === "x" ? "active" : "path");
  prims.push({ k: "path", id: "tri", closed: true, fill: true, state: "muted", width: 1, points: [[px, py], [px + low, py], [px + low, py + side]].map(([a, b]) => [sx(a), sy(b)]) });
  prims.push(segment("low", px, py, px + low, py, tone(names[0]), { width: 4 }), segment("side", px + low, py, px + low, py + side, tone(names[1]), { width: 4 }), segment("long", px, py, px + low, py + side, tone(names[2]), { width: 4 }));
  const word = (id, a, b, name, value, anchor, dx, dy) => ({ k: "text", id, x: sx(a) + dx, y: sy(b) + dy, text: name === String(value) ? name : `${name} ${show(value)}`, size: 13, variant: "mono", state: tone(name), anchor });
  prims.push(word("w0", px + low / 2, py, names[0], sides[0], "middle", 0, 17), word("w1", px + low, py + side / 2, names[1], sides[1], "start", 7, 0), word("w2", px + low / 2, py + side / 2, names[2], sides[2], "end", -10, -12));
  // The strips: equal steps of the angle, not of x.
  for (let k = 0; k < n; k++) {
    const l = s.at((angle * k) / n);
    const r = k === n - 1 ? x : s.at((angle * (k + 1)) / n);
    const top = Array.from({ length: 9 }, (_, j) => l + ((r - l) * j) / 8).map((v) => [sx(v), sy(s.root(v))]);
    prims.push({ k: "path", id: `s${k}`, closed: true, fill: true, state: k % 2 ? "done" : "compare", width: 1, points: [[sx(l), sy(0)], ...top, [sx(r), sy(0)]] });
  }
  prims.push(...curve("f", s.root, "path", { from: lo, to: kind === "minus" ? 5 : 9, width: 2.5 }));
  prims.push(segment("h", x, 0, x, root, "warn", { width: 4 }), segment("xx", 0, 0, x, 0, "active", { width: 4 }));
  prims.push(note("n0", 0, s.rule, "muted"), note("n1", 1, `θ = ${show((angle * 180) / Math.PI, 1)}°`, "muted"));
  const area = kind === "minus" ? 12.5 * angle + (x * root) / 2 : kind === "plus" ? (x * root + 9 * Math.log((x + root) / 3)) / 2 : (x * root - 9 * Math.log((x + root) / 3)) / 2;
  const first = s.at(angle / n) - s.at(0);
  const last = x - s.at((angle * (n - 1)) / n);
  return {
    prims,
    caption: `At x = ${show(x)} the root is ${show(root, 3)}. On the left it is a side of the triangle with the angle ${show((angle * 180) / Math.PI, 1)}°. Each strip on the right belongs to the same step of the angle. The first is ${show(first, 3)} wide and the last ${show(last, 3)}. Together they have the area ${show(area, 3)}.`,
    panels: [{ label: "root", value: show(root, 3), state: "warn" }, { label: "angle", value: `${show((angle * 180) / Math.PI, 1)}°`, state: "path" }, { label: "area up to x", value: show(area, 3), state: "done" }],
  };
}
/* end of triangle */

/* A friend walks along a closed border, and somebody who stands still turns to look. */
const WATCHER = {
  zone: { label: "a zone with a gap", corners: [[-3, -2], [4, -2], [4, 3], [2, 3], [2, -1], [-1, -1], [-1, 3], [-3, 3]] },
  star: { label: "a star", corners: [0, 1, 2, 3, 4].map((k) => [-3.6 * Math.sin((4 * Math.PI * k) / 5), 3.6 * Math.cos((4 * Math.PI * k) / 5) - 0.3]) },
  eight: { label: "a figure eight", corners: Array.from({ length: 48 }, (_, k) => [4 * Math.sin((Math.PI * k) / 24), 2.6 * Math.sin((Math.PI * k) / 12)]) },
  hole: { label: "a zone with a hole", corners: [[4, 0], [4, 3], [-4, 3], [-4, -3], [4, -3], [4, 0], [1.5, 0], [1.5, -1.5], [-1.5, -1.5], [-1.5, 1.5], [1.5, 1.5], [1.5, 0]] },
};
function watcher(p) {
  const { corners } = WATCHER[p.which] || WATCHER.zone;
  const me = [num(p.x, 0, -4.5, 4.5), num(p.y, 0, -3.5, 3.5)];
  const share = num(p.walk, 40, 0, 100) / 100;
  const put = ([x, y]) => [290 + 46 * x, 190 - 46 * y];
  const prims = [];
  const path = (id, points, tone, width, extra) => prims.push({ k: "path", id, points, state: tone, width, ...extra });
  const ring = [...corners, corners[0]];
  const long = ring.slice(1).map((b, i) => Math.hypot(b[0] - ring[i][0], b[1] - ring[i][1]));
  const total = long.reduce((s, v) => s + v, 0);
  /* the way in 600 small steps */
  const at = (part) => {
    let rest = part * total;
    let i = 0;
    while (i < long.length - 1 && rest > long[i]) rest -= long[i++];
    const t = Math.min(1, rest / long[i]);
    return [0, 1].map((j) => ring[i][j] + t * (ring[i + 1][j] - ring[i][j]));
  };
  const turnOf = (a, b) => {
    const [u, v, s, t] = [a[0] - me[0], a[1] - me[1], b[0] - me[0], b[1] - me[1]];
    return Math.atan2(u * t - v * s, u * s + v * t);
  };
  const near = Math.min(...ring.slice(1).map((b, i) => {
    const a = ring[i];
    const t = Math.max(0, Math.min(1, ((me[0] - a[0]) * (b[0] - a[0]) + (me[1] - a[1]) * (b[1] - a[1])) / long[i] ** 2));
    return Math.hypot(me[0] - a[0] - t * (b[0] - a[0]), me[1] - a[1] - t * (b[1] - a[1]));
  }));
  path("area", ring.map(put), "path", 2.2, { closed: true, fill: true });
  const n = 600;
  const last = Math.round(share * n);
  const way = Array.from({ length: n + 1 }, (_, k) => at(k / n));
  const friend = way[last];
  path("walked", [...way.slice(0, last), friend].map(put), "active", 4.5);
  prims.push({ k: "dot", id: "start", x: put(ring[0])[0], y: put(ring[0])[1], r: 5, state: "ink" });
  if (near < 0.04) {
    prims.push({ k: "text", id: "no", x: 290, y: 372, text: "You stand on the border. Take a step to the side.", size: 15, anchor: "middle", state: "warn" });
    prims.push({ k: "dot", id: "me", x: put(me)[0], y: put(me)[1], r: 7, state: "warn" });
    return { prims, caption: "On the border itself there is no answer: the friend would walk through you.", panels: [{ label: "turned so far", value: "no answer" }] };
  }
  const [cx, cy] = put(me);
  let angle = Math.atan2(ring[0][1] - me[1], ring[0][0] - me[0]);
  let turned = 0;
  let all = 0;
  const own = [[cx + 14 * Math.cos(angle), cy - 14 * Math.sin(angle)]];
  for (let k = 0; k < n; k += 1) {
    const step = turnOf(way[k], way[k + 1]);
    all += step;
    if (k < last) {
      turned += step;
      const r = 14 + (26 * (k + 1)) / n;
      own.push([cx + r * Math.cos(angle + turned), cy - r * Math.sin(angle + turned)]);
    }
  }
  path("sight", [[cx, cy], put(friend)], "ink", 1.6, { dashed: true });
  path("turning", own, "compare", 3);
  prims.push({ k: "dot", id: "me", x: cx, y: cy, r: 7, state: "ink" });
  prims.push({ k: "dot", id: "friend", x: put(friend)[0], y: put(friend)[1], r: 8, state: "active" });
  const rounds = Math.round(all / (2 * Math.PI)) + 0;
  const degrees = Math.round((turned * 180) / Math.PI) + 0;
  return {
    prims,
    caption: "The curve round your place moves outwards as time passes. Where it folds back, you turn back.",
    panels: [
      { label: "turned so far", value: `${degrees < 0 ? "−" : ""}${Math.abs(degrees)}°` },
      { label: "winding number, whole walk", value: `${rounds < 0 ? "−" : ""}${Math.abs(rounds)}` },
      { label: "this place lies", value: rounds === 0 ? "outside" : Math.abs(rounds) === 1 ? "inside" : `inside, ${Math.abs(rounds)} times` },
    ],
  };
}
/* end of watcher */

/* A straight road is turned about 0. Left the landscape of |f|, right the chain of arrows along the road. */
const ROADS = {
  spiral: { label: "e to the power iz²", power: 2, best: 45, half: 0.8862269, valleys: [[0, 90], [180, 270]] },
  cubic: { label: "e to the power iz³", power: 3, best: 30, half: 0.8929795, valleys: [[0, 60], [120, 180], [240, 300]] },
  wave: { label: "e to the power iz", power: 1, best: 90, half: 1, valleys: [[0, 180]] },
};
function roads(p) {
  const one = ROADS[p.which] || ROADS.spiral;
  const n = one.power;
  const angle = num(p.angle, 0, -30, 120);
  const reach = num(p.reach, 6, 1, 8);
  const rad = Math.PI / 180;
  const prims = [];
  const path = (id, points, tone, width, extra) => prims.push({ k: "path", id, points, state: tone, width, ...extra });
  /* left: the valleys, and the road */
  const [mx, my, big] = [150, 190, 128];
  one.valleys.forEach(([a, b], i) => {
    const arc = Array.from({ length: 31 }, (_, k) => {
      const t = (a + ((b - a) * k) / 30) * rad;
      return [mx + big * Math.cos(t), my - big * Math.sin(t)];
    });
    path(`valley${i}`, [[mx, my], ...arc], "path", 0.8, { closed: true, fill: true });
    const mid = ((a + b) / 2) * rad;
    const far = n === 1 ? 70 : 92;
    prims.push({ k: "text", id: `name${i}`, x: mx + far * Math.cos(mid + 0.24), y: my - far * Math.sin(mid + 0.24), text: "valley", size: 14, anchor: "middle", state: "ink" });
  });
  path("east", [[mx - big - 8, my], [mx + big + 8, my]], "muted", 1);
  path("north", [[mx, my + big + 8], [mx, my - big - 8]], "muted", 1);
  const [cs, sn] = [Math.cos(angle * rad), Math.sin(angle * rad)];
  path("road", [[mx, my], [mx + (big * reach * cs) / 8, my - (big * reach * sn) / 8]], "active", 4.5);
  prims.push({ k: "dot", id: "zero", x: mx, y: my, r: 5, state: "ink" });
  /* right: value times step, added up */
  const step = 0.02;
  const count = Math.round(reach / step);
  const spots = [[0, 0]];
  let [x, y] = [0, 0];
  for (let k = 0; k < count; k += 1) {
    const r = (k + 0.5) * step;
    const size = Math.exp(-(r ** n) * Math.sin(n * angle * rad));
    const turn = r ** n * Math.cos(n * angle * rad) + angle * rad;
    x += size * Math.cos(turn) * step;
    y += size * Math.sin(turn) * step;
    if (Math.hypot(x, y) > 40) break;
    spots.push([x, y]);
  }
  const scale = n === 1 ? 82 : 130;
  const [ox, oy] = [n === 1 ? 420 : n === 2 ? 350 : 440, 300];
  const put = ([u, v]) => [ox + scale * u, oy - scale * v];
  const inside = ([u, v]) => u > 306 && u < 572 && v > 14 && v < 372;
  let last = spots.findIndex((s) => !inside(put(s)));
  if (last < 0) last = spots.length;
  path("chain", spots.slice(0, last).map(put), "active", 2.6);
  const goal = put([one.half * Math.cos(one.best * rad), one.half * Math.sin(one.best * rad)]);
  path("goal", Array.from({ length: 25 }, (_, k) => [goal[0] + 9 * Math.cos((Math.PI * k) / 12), goal[1] + 9 * Math.sin((Math.PI * k) / 12)]), "done", 3, { closed: true });
  prims.push({ k: "dot", id: "from", x: ox, y: oy, r: 5, state: "ink" });
  const end = put(spots[last - 1]);
  prims.push({ k: "dot", id: "end", x: end[0], y: end[1], r: 5, state: last < spots.length ? "warn" : "active" });
  const grow = Math.sin(n * angle * rad);
  const edge = Math.abs(grow) < 1e-9;
  const home = one.valleys[0];
  const own = angle >= home[0] && angle <= home[1];
  const place = edge ? "on an edge" : grow < 0 ? "on a hill" : angle > home[0] && angle < home[1] ? "in the valley" : "in another valley";
  const away = Math.hypot(end[0] - goal[0], end[1] - goal[1]) / scale;
  return {
    prims,
    caption: grow < 0 && !edge ? "Here the function grows. The arrows become longer and longer, and there is no end." : !own ? "The chain comes to rest, but at another place. Between the two valleys lies a hill." : "Turn the road towards the middle of the valley, and the chain unwinds. Its end does not move.",
    panels: [
      { label: "the road runs", value: place },
      { label: "size of the function at its end", value: Math.exp(-(reach ** n) * grow) > 1e4 ? "enormous" : show(Math.exp(-(reach ** n) * grow), 3) },
      { label: "still missing", value: last < spots.length ? "no end" : show(away, 3) },
    ],
  };
}
/* end of roads */

/* Readings on a rim, their weights for a place inside, and three answers. */
const RIM = [26, 25, 22, 20, 18, 17, 17, 18, 18, 19, 22, 24];
const RIM_WAVES = Array.from({ length: 7 }, (_, m) => {
  const part = (fn) => (RIM.reduce((s, v, k) => s + v * fn((Math.PI * m * k) / 6), 0) / 12) * (m === 0 || m === 6 ? 1 : 2);
  return [part(Math.cos), part(Math.sin)];
});
function rim(p) {
  const n = Number(p.count) || 12;
  const far = num(p.far, 50, 0, 97) / 100;
  const turn = (num(p.turn, 0, 0, 360) * Math.PI) / 180;
  const same = p.which === "same";
  const heat = (r, t) => (same ? 20 : RIM_WAVES.reduce((s, [a, b], m) => s + r ** m * (a * Math.cos(m * t) + b * Math.sin(m * t)), 0));
  const [cx, cy, R] = [190, 192, 92];
  const me = [far * Math.cos(turn), far * Math.sin(turn)];
  const prims = [];
  const path = (id, points, tone, width, extra) => prims.push({ k: "path", id, points, state: tone, width, ...extra });
  path("disc", Array.from({ length: 60 }, (_, k) => [cx + R * Math.cos((Math.PI * k) / 30), cy + R * Math.sin((Math.PI * k) / 30)]), "active", 2, { closed: true, fill: true });
  let [sum, all] = [0, 0];
  for (let k = 0; k < n; k += 1) {
    const t = (2 * Math.PI * k) / n;
    const [u, v] = [Math.cos(t), Math.sin(t)];
    const weight = (1 - far * far) / ((u - me[0]) ** 2 + (v - me[1]) ** 2);
    sum += weight * heat(1, t);
    all += weight;
    const long = Math.min(88, 26 * weight);
    path(`bar${k}`, [[cx + (R + 4) * u, cy - (R + 4) * v], [cx + (R + 4 + long) * u, cy - (R + 4 + long) * v]], weight > 3.35 ? "warn" : "path", n > 24 ? 4 : 8);
  }
  prims.push({ k: "dot", id: "middle", x: cx, y: cy, r: 3, state: "ink" });
  prims.push({ k: "dot", id: "me", x: cx + R * me[0], y: cy - R * me[1], r: 7, state: "ink" });
  const plain = sum / n;
  const divided = sum / all;
  const real = heat(far, turn);
  /* the scale on the right */
  const X = 430;
  const Y = (v) => 350 - ((Math.max(10, Math.min(40, v)) - 10) * 310) / 30;
  path("scale", [[X, Y(10)], [X, Y(40)]], "muted", 2);
  for (const v of [10, 20, 30, 40]) {
    path(`tick${v}`, [[X - 5, Y(v)], [X + 5, Y(v)]], "muted", 2);
    prims.push({ k: "text", id: `deg${v}`, x: X - 12, y: Y(v) + 5, text: `${v}°`, size: 14, anchor: "end", state: "ink" });
  }
  const [low, high] = same ? [20, 20] : [17, 26];
  path("range", [[X, Y(low)], [X, Y(high)]], "path", 9);
  const wild = plain > high + 0.05 || plain < low - 0.05;
  prims.push({ k: "dot", id: "plain", x: X + 30, y: Y(plain), r: 8, state: wild ? "warn" : "compare" });
  prims.push({ k: "text", id: "plainword", x: X + 44, y: Y(plain) + 5 - (Math.abs(Y(plain) - Y(divided)) < 18 ? 10 : 0), text: plain > 40 ? "plain, far above" : "plain", size: 14, anchor: "start", state: wild ? "warn" : "compare" });
  prims.push({ k: "dot", id: "divided", x: X + 30, y: Y(divided), r: 5, state: "done" });
  prims.push({ k: "text", id: "dividedword", x: X + 44, y: Y(divided) + 5 + (Math.abs(Y(plain) - Y(divided)) < 18 ? 10 : 0), text: "divided", size: 14, anchor: "start", state: "done" });
  return {
    prims,
    caption: wild ? "The plain mean has left the range of the readings, the thick part of the scale. That cannot be right." : "The thick part of the scale is the range of the readings. The answer must lie in it.",
    panels: [
      { label: "plain weighted mean", value: show(plain, 1) },
      { label: "divided by the mean weight", value: show(divided, 1) },
      { label: "with the whole rim", value: show(real, 1) },
      { label: "mean weight", value: show(all / n, 2) },
    ],
  };
}
/* end of rim */

/* A list read off a ring: where in the plane does it give back the function? */
function nails(p) {
  const mul = ([a, b], [c, d]) => [a * c - b * d, a * d + b * c];
  const inv = ([a, b]) => { const q = a * a + b * b || 1e-30; return [a / q, -b / q]; };
  const add = ([a, b], [c, d]) => [a + c, b + d];
  const scale = ([a, b], s) => [a * s, b * s];
  const exp = ([a, b]) => { const s = Math.exp(Math.min(a, 300)); return [s * Math.cos(b), s * Math.sin(b)]; };
  const cosine = ([a, b]) => [Math.cos(a) * Math.cosh(b), -Math.sin(a) * Math.sinh(b)];
  const sine = ([a, b]) => [Math.sin(a) * Math.cosh(b), Math.cos(a) * Math.sinh(b)];
  const cases = {
    hill: { at: [[0, 1], [0, -1]], f: (z) => inv(add([1, 0], mul(z, z))) },
    planet: { at: [[0, 0.66274], [0, -0.66274]], turn: true, f: (z) => {
      /* walk from 0 to z and keep y = z cos y true on the way */
      let y = [0, 0];
      for (let k = 1; k <= 14; k += 1) {
        const e = scale(z, k / 14);
        for (let j = 0; j < 3; j += 1) {
          const miss = add(y, scale(mul(e, cosine(y)), -1));
          y = add(y, scale(mul(miss, inv(add([1, 0], mul(e, sine(y))))), -1));
        }
      }
      return y;
    } },
    race: { at: [[Math.LN2, 0]], f: (z) => inv(add([2, 0], scale(exp(z), -1))) },
    houses: { at: [[0.5, 0], [2, 0]], f: (z) => inv(add([2.5, 0], scale(add(z, inv(z)), -1))) },
    pole: { at: [[0, 0]], f: (z) => mul(exp(z), inv(mul(z, z))) },
    storm: { at: [[0, 0]], f: (z) => exp(inv(z)) },
  };
  const it = cases[p.which] || cases.hill;
  const b = [num(p.middle, 0, -1.5, 1.5), 0];
  const r = num(p.radius, 0.5, 0.1, 3);
  const many = Math.round(num(p.terms, 4, 1, 30));
  const [cx, cy, s] = [290, 192, 78];
  const prims = [];
  const path = (id, points, tone, width, extra) => prims.push({ k: "path", id, points, state: tone, width, ...extra });
  const circle = (id, size, tone, width, extra) => path(id, Array.from({ length: 90 }, (_, k) => [cx + s * b[0] + s * size * Math.cos((Math.PI * k) / 45), cy + s * size * Math.sin((Math.PI * k) / 45)]), tone, width, { closed: true, ...extra });
  const far = it.at.map(([x, y]) => Math.hypot(x - b[0], y));
  const inside = far.filter((d) => d < r);
  const outside = far.filter((d) => d >= r);
  const over = far.some((d) => Math.abs(d - r) < 0.03);
  const lost = it.turn && inside.length > 0;
  /* the numbers of the list, each times r to its power */
  const list = [];
  if (!over && !lost) {
    const places = 512;
    const spots = Array.from({ length: places }, (_, k) => [Math.cos((2 * Math.PI * k) / places), Math.sin((2 * Math.PI * k) / places)]);
    const values = spots.map((w) => it.f(add(b, scale(w, r))));
    for (let n = -many; n <= many; n += 1) {
      let [u, v] = [0, 0];
      for (let k = 0; k < places; k += 1) {
        const w = spots[(((-n * k) % places) + places) % places];
        const q = mul(values[k], w);
        u += q[0];
        v += q[1];
      }
      list.push([u / places, v / places]);
    }
    const size = Math.max(...list.map(([u, v]) => Math.hypot(u, v)));
    for (const c of list) if (Math.hypot(c[0], c[1]) < 1e-13 * size) { c[0] = 0; c[1] = 0; }
    const sum = (z) => {
      const w = scale(add(z, scale(b, -1)), 1 / r);
      const back = inv(w);
      let up = [0, 0];
      let down = [0, 0];
      for (let n = many; n >= 0; n -= 1) up = add(mul(up, w), list[many + n]);
      for (let n = many; n >= 1; n -= 1) down = mul(add(down, list[many - n]), back);
      return add(up, down);
    };
    const cell = 12;
    for (let j = 0; j < 32; j += 1) {
      let start = -1;
      for (let i = 0; i <= 47; i += 1) {
        const z = [(8 + cell * (i + 0.5) - cx) / s, (cy - (4 + cell * (j + 0.5))) / s];
        const true_ = it.f(z);
        const got = sum(z);
        const good = i < 47 && Math.hypot(got[0] - true_[0], got[1] - true_[1]) < 0.01 * Math.hypot(true_[0], true_[1]) + 1e-9;
        if (good && start < 0) start = i;
        if (!good && start >= 0) {
          const [x0, x1, y0, y1] = [8 + cell * start, 8 + cell * i, 4 + cell * j, 4 + cell * (j + 1)];
          path(`good${j}x${start}`, [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], "done", 0.01, { closed: true, fill: true });
          start = -1;
        }
      }
    }
  }
  path("line", [[8, cy], [572, cy]], "muted", 1.5);
  path("up", [[cx, 4], [cx, 388]], "muted", 1.5);
  if (it.turn) {
    path("cut1", [[cx, cy - s * 0.66274], [cx, 4]], "warn", 4);
    path("cut2", [[cx, cy + s * 0.66274], [cx, 388]], "warn", 4);
  }
  if (outside.length) circle("outer", Math.min(...outside), "ink", 1.5);
  if (inside.length) circle("inner", Math.max(...inside), "ink", 1.5);
  circle("ring", r, "path", 4);
  prims.push({ k: "dot", id: "middle", x: cx + s * b[0], y: cy, r: 5, state: "path" });
  it.at.forEach(([x, y], k) => prims.push({ k: "dot", id: `nail${k}`, x: cx + s * x, y: cy - s * y, r: 8, state: "warn" }));
  prims.push({ k: "text", id: "one", x: cx + s, y: cy + 20, text: "1", size: 14, anchor: "middle", state: "ink" });
  path("tick", [[cx + s, cy - 5], [cx + s, cy + 5]], "ink", 2);
  const low = inside.length ? Math.max(...inside) : 0;
  const high = outside.length ? show(Math.min(...outside), 2) : "";
  let caption = `No nail inside the ring: only powers from 0 on. The list can work up to the distance ${high || "of your choice"} from the middle.`;
  if (inside.length) caption = high ? `Nails inside and outside the ring: powers in both directions. The list can work between the distances ${show(low, 2)} and ${high}.` : `All nails are inside the ring. The list can work beyond the distance ${show(low, 2)} from the middle.`;
  if (over) caption = "The ring runs over a nail. Choose another radius.";
  else if (lost) caption = "This ring goes round a nail of another kind. After one round the function has another value, so there is no list.";
  const value = (n) => {
    if (!list.length || Math.abs(n) > many) return "–";
    const c = list[many + n][0] / r ** n;
    return show(Math.abs(c) < 5e-4 ? 0 : c, 3);
  };
  return {
    prims,
    caption,
    panels: [-2, -1, 0, 1, 2].map((n) => ({ label: `number at power ${n < 0 ? "−" : ""}${Math.abs(n)}`, value: value(n) })),
  };
}
/* end of nails */

/* A ring counts zeros minus poles by the turns of the arrow of a function. */
function census(p) {
  const mul = ([a, b], [c, d]) => [a * c - b * d, a * d + b * c];
  const inv = ([a, b]) => { const q = a * a + b * b || 1e-300; return [a / q, -b / q]; };
  const add = ([a, b], [c, d]) => [a + c, b + d];
  const scale = ([a, b], s) => [a * s, b * s];
  const sine = ([a, b]) => [Math.sin(a) * Math.cosh(b), Math.cos(a) * Math.sinh(b)];
  const cosine = ([a, b]) => [Math.cos(a) * Math.cosh(b), -Math.sin(a) * Math.sinh(b)];
  const cot = (z) => mul(cosine(z), inv(sine(z)));
  const back = (z) => scale(inv(z), 192 / Math.PI);
  const [s1, s2, s3] = [Math.PI / 2, (61 * Math.PI) / 120, (121 * Math.PI) / 120];
  const [low, high] = [1.937869, 1.989237];
  const list = (n) => Array.from({ length: 2 * n + 1 }, (_, k) => [k - n, 0, 1]);
  /* zeros and poles as [real part, imaginary part, order] */
  const cases = {
    bridge: { at: 2, half: 0.5, zeros: [[low, 0, 1], [high, 0, 1]], poles: [], f: (z) => add(sine(scale(z, s3)), mul(back(z), mul(sine(scale(z, s1)), sine(scale(z, s2))))) },
    tidy: { at: 1.97, half: 0.08, zeros: [[low, 0, 1], [high, 0, 1]], poles: [[120 / 61, 0, 1], [2, 0, 1]], f: (z) => add(add(cot(scale(z, s1)), cot(scale(z, s2))), back(z)) },
    whole: { at: 0, half: 8, zeros: list(16), poles: [], f: (z) => sine(scale(z, Math.PI)) },
    poly: { at: 0, half: 2.4, zeros: [[0.511400, 0, 1], [1.604439, 0, 1], [-1.057919, 1.592819, 1], [-1.057919, -1.592819, 1]], poles: [], f: (z) => add(add(mul(mul(z, z), mul(z, z)), scale(z, -6)), [3, 0]) },
    boat: { at: 0, half: 9, zeros: [[-0.318132, 1.337236, 1], [-0.318132, -1.337236, 1], [-2.062278, 7.588631, 1], [-2.062278, -7.588631, 1], [-2.653192, 13.949208, 1], [-2.653192, -13.949208, 1]], poles: [], f: (z) => add(z, scale([Math.cos(z[1]), -Math.sin(z[1])], Math.exp(-z[0]))) },
    mixed: { at: 0, half: 6.5, zeros: [[0, 0, 2], [3, 0, 1]], poles: [[1, 0, 3], [-5, 0, 1]], f: (z) => { const w = add(z, [-1, 0]); return mul(mul(mul(z, z), add(z, [-3, 0])), inv(mul(mul(w, mul(w, w)), add(z, [5, 0])))); } },
  };
  const it = cases[p.which] || cases.bridge;
  const m = it.at + (it.half * num(p.middle, 0, -80, 80)) / 100;
  const r = (it.half * num(p.radius, 80, 5, 95)) / 100;
  const n = Math.round(num(p.places, 12, 3, 60));
  const [cx, cy, qx, size] = [146, 192, 436, 134];
  const s = size / it.half;
  const spots = Array.from({ length: n }, (_, k) => scale([Math.cos((2 * Math.PI * k) / n), Math.sin((2 * Math.PI * k) / n)], r));
  const values = spots.map((u) => it.f(add([m, 0], u)));
  const steps = values.map((v, k) => { const q = mul(values[(k + 1) % n], inv(v)); return Math.atan2(q[1], q[0]); });
  const turns = Math.round(steps.reduce((a, b) => a + b, 0) / (2 * Math.PI));
  const largest = (Math.max(...steps.map(Math.abs)) * 180) / Math.PI;
  const h = 1e-5 * it.half;
  const mean = spots.reduce((sum, u) => {
    const z = add([m, 0], u);
    const slope = scale(add(it.f(add(z, [h, 0])), scale(it.f(add(z, [-h, 0])), -1)), 1 / (2 * h));
    return sum + mul(u, mul(slope, inv(it.f(z))))[0];
  }, 0) / n;
  const inside = (list_) => list_.filter(([x, y]) => Math.hypot(x - m, y) < r).reduce((sum, c) => sum + c[2], 0);
  const over = [...it.zeros, ...it.poles].some(([x, y]) => Math.abs(Math.hypot(x - m, y) - r) < 0.015 * it.half);
  const [good, bad] = [inside(it.zeros), inside(it.poles)];
  const prims = [];
  const path = (id, points, tone, width, extra) => prims.push({ k: "path", id, points, state: tone, width, ...extra });
  const put = ([x, y]) => [cx + s * (x - it.at), cy - s * y];
  const round = (id, x, y, size_, tone, width) => path(id, Array.from({ length: 72 }, (_, k) => [x + size_ * Math.cos((Math.PI * k) / 36), y + size_ * Math.sin((Math.PI * k) / 36)]), tone, width, { closed: true });
  path("line", [[6, cy], [286, cy]], "muted", 1.5);
  path("right", [[qx - 138, cy], [qx + 138, cy]], "muted", 1.5);
  path("up", [[qx, cy - 138], [qx, cy + 138]], "muted", 1.5);
  const seen = ([x, y]) => Math.abs(x - it.at) <= 1.04 * it.half && Math.abs(y) <= 1.35 * it.half;
  it.zeros.filter(seen).forEach((z, k) => round(`zero${k}`, ...put(z), 5 + 2 * (z[2] - 1), "done", 3));
  it.poles.filter(seen).forEach((z, k) => {
    const [x, y] = put(z);
    const d = 4 + 1.5 * z[2];
    path(`pole${k}a`, [[x - d, y - d], [x + d, y + d]], "warn", 3);
    path(`pole${k}b`, [[x - d, y + d], [x + d, y - d]], "warn", 3);
  });
  round("ring", ...put([m, 0]), s * r, "path", 3);
  const tips = values.map((v, k) => { const q = Math.hypot(v[0], v[1]) || 1; const d = size * (0.4 + (0.6 * k) / n); return [qx + (d * v[0]) / q, cy - (d * v[1]) / q]; });
  const first = values[0];
  const q0 = Math.hypot(first[0], first[1]) || 1;
  path("walk", [...tips, [qx + (size * first[0]) / q0, cy - (size * first[1]) / q0]], "active", 2.5);
  spots.forEach((u, k) => {
    const [x, y] = put(add([m, 0], u));
    prims.push({ k: "dot", id: `place${k}`, x, y, r: k ? 4 : 6.5, state: "path" });
    prims.push({ k: "dot", id: `tip${k}`, x: tips[k][0], y: tips[k][1], r: k ? 4 : 6.5, state: "path" });
  });
  prims.push({ k: "dot", id: "nought", x: qx, y: cy, r: 5, state: "warn" });
  prims.push({ k: "text", id: "a", x: cx, y: 26, text: `ring round ${show(m, 2)}, radius ${show(r, 2)}`, size: 15, anchor: "middle", state: "ink" });
  prims.push({ k: "text", id: "b", x: qx, y: 26, text: "arrow of f, place by place", size: 15, anchor: "middle", state: "ink" });
  const some = (k, word) => `${k} ${word}${k === 1 ? "" : "s"}`;
  let caption = `Right: ${some(good, "zero")} minus ${some(bad, "pole")}, and no step is larger than a quarter turn.`;
  if (over) caption = "The ring runs over a zero or a pole, or very close to one. Choose another radius.";
  else if (turns !== good - bad) caption = "The count is wrong, and it is a whole number all the same. Look at the largest step, and take more places.";
  else if (largest > 90) caption = "Right, but only by luck: a step is larger than a quarter turn. Take more places.";
  return {
    prims,
    caption,
    panels: [
      { label: "turns of the arrow", value: String(turns).replace("-", "−") },
      { label: "largest step", value: `${show(largest, 0)}°` },
      { label: "zeros inside", value: String(good) },
      { label: "poles inside", value: String(bad) },
      { label: "mean, may be a fraction", value: show(Math.abs(mean) < 5e-4 ? 0 : mean, 3) },
    ],
  };
}
/* end of census */

/* A road from -R to R and its lid: what each is worth, and what the tags inside say. */
function lid(p) {
  const mul = ([a, b], [c, d]) => [a * c - b * d, a * d + b * c];
  const inv = ([a, b]) => { const q = a * a + b * b || 1e-300; return [a / q, -b / q]; };
  const add = ([a, b], [c, d]) => [a + c, b + d];
  const wave = ([a, b], k) => [Math.exp(-k * b) * Math.cos(k * a), Math.exp(-k * b) * Math.sin(k * a)];
  const k = num(p.wave, 1, -2, 2);
  const R = num(p.radius, 4, 0.5, 8);
  const up = p.side === "below" ? -1 : 1;
  const c = Math.SQRT1_2;
  const even = (z) => inv(add(mul(z, z), [1, 0]));
  const half = (z) => { const [a, b] = add(wave(z, k), wave(z, -k)); return [a / 2, b / 2]; };
  const e = Math.exp(-k * up);
  /* tag: the sum of the tags on the side of the lid */
  const cases = {
    quartic: { nails: [[c, c], [-c, c], [-c, -c], [c, -c]], tag: [0, -up * Math.SQRT2 / 4], f: (z) => inv(add(mul(mul(z, z), mul(z, z)), [1, 0])) },
    cosine: { nails: [[0, 1], [0, -1]], tag: [0, -up * Math.cosh(k) / 2], f: (z) => mul(half(z), even(z)) },
    arrow: { nails: [[0, 1], [0, -1]], tag: [0, (-up * e) / 2], f: (z) => mul(wave(z, k), even(z)) },
    light: { nails: [], tag: [0, 0], f: (z) => { if (Math.hypot(...z) < 1e-9) return [1, 0]; const [a, b] = z; const s = mul([Math.sin(a) * Math.cosh(b), Math.cos(a) * Math.sinh(b)], inv(z)); return mul(s, s); } },
    slow: { nails: [[0, 1], [0, -1]], tag: [0.5, 0], f: (z) => mul(z, even(z)) },
  };
  const it = cases[p.which] || cases.quartic;
  const steps = 4000;
  const along = (way) => {
    let total = [0, 0];
    let last = way(0);
    for (let j = 1; j <= steps; j++) {
      const next = way(j / steps);
      total = add(total, mul(it.f([(last[0] + next[0]) / 2, (last[1] + next[1]) / 2]), [next[0] - last[0], next[1] - last[1]]));
      last = next;
    }
    return total;
  };
  const arc = (t) => [R * Math.cos(Math.PI * t), up * R * Math.sin(Math.PI * t)];
  const road = along((t) => [-R + 2 * R * t, 0]);
  const over = along(arc);
  const inside = R > 1 && it.nails.length > 0;
  const told = inside ? [-2 * Math.PI * up * it.tag[1], 2 * Math.PI * up * it.tag[0]] : [0, 0];
  const say = ([a, b]) => {
    const [x, y] = [Math.abs(a) < 5e-4 ? 0 : a, Math.abs(b) < 5e-4 ? 0 : b];
    const one = (v) => show(v, 3);
    if (!y) return one(x);
    if (!x) return `${one(y)}i`;
    return `${one(x)} ${y < 0 ? "−" : "+"} ${one(Math.abs(y))}i`;
  };
  const [cx, cy, s] = [290, up > 0 ? 318 : 76, 31];
  const put = ([x, y]) => [cx + s * x, cy - s * y];
  const prims = [];
  const path = (id, points, tone, width) => prims.push({ k: "path", id, points, state: tone, width });
  path("line", [[14, cy], [566, cy]], "muted", 1.5);
  path("up", [[cx, up > 0 ? 40 : 20], [cx, up > 0 ? 380 : 356]], "muted", 1.5);
  const pieces = 36;
  for (let j = 0; j < pieces; j++) {
    const size = Math.hypot(...it.f(arc((j + 0.5) / pieces))) * R;
    path(`lid${j}`, Array.from({ length: 5 }, (_, i) => put(arc((j + i / 4) / pieces))), size > 0.5 ? "warn" : "active", 2.5 + Math.min(11, 5 * size));
  }
  path("road", [put([-R, 0]), put([R, 0])], "path", 4);
  it.nails.forEach((z, j) => {
    const [x, y] = put(z);
    prims.push({ k: "dot", id: `nail${j}`, x, y, r: 6, state: R > 1 && z[1] * up > 0 ? "warn" : "muted" });
  });
  const [tx, ty] = put(arc(0.5));
  prims.push({ k: "text", id: "a", x: tx + 12, y: ty - 16 * up + (up > 0 ? 0 : 12), text: "lid", size: 15, anchor: "start", state: "ink" });
  prims.push({ k: "text", id: "b", x: Math.max(put([R, 0])[0], cx + 72), y: cy + (up > 0 ? 24 : -12), text: `R = ${show(R, 1)}`, size: 15, anchor: "middle", state: "ink" });
  const cost = Math.hypot(...over);
  let caption = "The lid is not free. Road plus lid is what the tags say, but that alone tells you nothing about the road.";
  if (R === 1 && it.nails.length) caption = "The lid runs over a nail. Choose another radius.";
  else if (cost < 0.05) caption = "The lid is nearly free. So the road is worth what the tags say.";
  else if (cost < 0.4) caption = "The lid costs a little. Make R larger and see whether it goes to 0.";
  const bad = R === 1 && it.nails.length > 0;
  return {
    prims,
    caption,
    panels: [
      { label: "road, from −R to R", value: say(road) },
      { label: "lid, back to −R", value: bad ? "no value" : say(over) },
      { label: up > 0 ? "2πi · tags inside" : "−2πi · tags inside", value: bad ? "no value" : say(told) },
    ],
  };
}
/* end of lid */

/* A fixed wheel that skids: how many places of the tyre touch the road, next to Euclid's squares. */
function skid(p) {
  const front = Math.round(num(p.front, 48, 36, 54));
  const rear = Math.round(num(p.rear, 18, 12, 20));
  const halts = Math.round(num(p.halts, 12, 1, 60));
  const both = p.foot === "either";
  const marks = both ? 2 * rear : rear;
  const hits = Array.from({ length: marks }, () => 0);
  for (let k = 0; k < halts; k++) hits[(front * k) % marks]++;
  const prims = [];
  const path = (id, points, tone, width, extra) => prims.push({ k: "path", id, points, state: tone, width, ...extra });
  const say = (id, x, y, text, size, state, anchor = "middle") => prims.push({ k: "text", id, x, y, text, size, anchor, state });
  const [cx, cy, r] = [148, 208, 118];
  const put = (k, d) => [cx + d * Math.sin((2 * Math.PI * k) / marks), cy - d * Math.cos((2 * Math.PI * k) / marks)];
  path("tyre", Array.from({ length: 72 }, (_, k) => [cx + r * Math.cos((Math.PI * k) / 36), cy + r * Math.sin((Math.PI * k) / 36)]), "ink", 3, { closed: true });
  hits.forEach((_, k) => path(`mark${k}`, [put(k, r - 6), put(k, r + 6)], "muted", 1.5));
  const most = Math.max(...hits);
  hits.forEach((n, k) => { if (n) { const [x, y] = put(k, r); prims.push({ k: "dot", id: `spot${k}`, x, y, r: 4 + (6 * n) / most, state: "warn" }); } });
  const last = (front * (halts - 1)) % marks;
  path("hand", [[cx, cy], put(last, r - 16)], "path", 3);
  prims.push({ k: "dot", id: "hub", x: cx, y: cy, r: 5, state: "path" });
  /* Euclid's squares for the two numbers */
  const [x0, y0, s] = [318, 92, 240 / 54];
  let [x, y, w, h, n, d] = [0, 0, front, marks, 0, 0];
  const tones = ["path", "done", "active", "compare", "new", "warn"];
  let turn = 0;
  while (w > 0 && h > 0) {
    const a = Math.min(w, h);
    const box = [[x, y], [x + a, y], [x + a, y + a], [x, y + a]].map(([u, v]) => [x0 + s * u, y0 + s * v]);
    path(`sq${n}`, box, tones[turn % 6], 2, { closed: true, fill: true });
    if (a * s > 22) say(`sn${n}`, x0 + s * (x + a / 2), y0 + s * (y + a / 2) + 5, String(a), 15, tones[turn % 6]);
    d = a;
    n++;
    if (w >= h) { x += a; w -= a; if (w < h) turn++; } else { y += a; h -= a; if (h < w) turn++; }
  }
  const spots = marks / d;
  const seen = hits.filter((v) => v > 0).length;
  say("a", cx, 40, `${seen} of ${marks} marks have touched the road`, 15, "ink");
  say("b", x0 + (s * front) / 2, 66, both ? `${front} by ${marks} half teeth, cut into squares` : `${front} by ${marks} teeth, cut into squares`, 15, "ink");
  say("c", x0 + (s * front) / 2, y0 + s * marks + 28, `smallest square: side ${d}`, 15, "ink");
  let caption = `After many skids: ${marks} divided by ${d} makes ${spots} spot${spots === 1 ? "" : "s"}.`;
  if (seen < spots) caption += " Skid more often, and the missing ones appear.";
  return {
    prims,
    caption,
    panels: [
      { label: "wheel turns per crank turn", value: show(front / rear, 3) },
      { label: "largest common divisor", value: String(d) },
      { label: "spots in the end", value: String(spots) },
      { label: "share of the worst spot", value: `${show((100 * most) / halts, 0)}%` },
    ],
  };
}
/* end of skid */

/* A dial with n places and one rule, "add a" or "multiply by a", followed until a place comes back. */
function dial(p) {
  const times = p.rule !== "add";
  const size = Math.round(num(p.size, 13, 2, 36));
  const step = Math.round(num(p.step, 5, 0, 36));
  const start = Math.round(num(p.start, 1, 0, 35)) % size;
  const prims = [];
  const say = (id, x, y, text, fs, state, anchor = "middle") => prims.push({ k: "text", id, x, y, text, size: fs, anchor, state });
  const [cx, cy, r] = [290, 196, 150];
  const put = (k, d = r) => [cx + d * Math.sin((2 * Math.PI * k) / size), cy - d * Math.cos((2 * Math.PI * k) / size)];
  const next = (z) => (times ? step * z : step + z) % size;
  const seen = new Map();
  const walk = [];
  let z = start;
  while (!seen.has(z)) {
    seen.set(z, walk.length);
    walk.push(z);
    z = next(z);
  }
  const tail = seen.get(z);
  const ring = walk.length - tail;
  prims.push({ k: "path", id: "rim", points: Array.from({ length: 72 }, (_, k) => [cx + r * Math.cos((Math.PI * k) / 36), cy + r * Math.sin((Math.PI * k) / 36)]), state: "muted", width: 1, closed: true });
  walk.forEach((a, i) => {
    const b = next(a);
    if (a === b) return;
    const [x0, y0] = put(a);
    const [x1, y1] = put(b);
    const d = Math.hypot(x1 - x0, y1 - y0);
    const [u, v] = [(x1 - x0) / d, (y1 - y0) / d];
    const gap = Math.min(size > 24 ? 9 : 13, 0.35 * d);
    const tip = [x1 - gap * u, y1 - gap * v];
    const tone = i < tail ? "warn" : "path";
    prims.push({ k: "path", id: `hop${i}`, points: [[x0 + gap * u, y0 + gap * v], tip], state: tone, width: 2 });
    prims.push({ k: "path", id: `tip${i}`, points: [tip, [tip[0] - 9 * u + 4 * v, tip[1] - 9 * v - 4 * u], [tip[0] - 9 * u - 4 * v, tip[1] - 9 * v + 4 * u]], state: tone, width: 1.5, closed: true, fill: true });
  });
  for (let k = 0; k < size; k++) {
    const [x, y] = put(k, r + 21);
    const [a, b] = put(k);
    const on = seen.has(k);
    prims.push({ k: "dot", id: `spot${k}`, x: a, y: b, r: k === start ? 7 : on ? 5 : 3, state: k === start ? "active" : on ? (seen.get(k) < tail ? "warn" : "path") : "muted" });
    say(`name${k}`, x, y + 5, String(k), size > 24 ? 12 : 15, on ? "ink" : "muted");
  }
  const list = walk.slice(0, 14).join(", ") + (walk.length > 14 ? ", …" : "");
  let caption = `${times ? `Multiply by ${step}` : `Add ${step}`} on the dial of ${size}, from ${start}: ${list}, then ${next(walk[walk.length - 1])} again.`;
  if (tail) caption += ` The first ${tail === 1 ? "place is a tail and never comes" : `${tail} places are a tail and never come`} back.`;
  let g = size;
  for (let h = step % size; h; ) [g, h] = [h, g % h];
  return {
    prims,
    caption,
    panels: [
      { label: "length of the ring", value: String(ring) },
      { label: "length of the tail", value: String(tail) },
      { label: "places never visited", value: String(size - walk.length) },
      { label: "common divisor of step and dial", value: String(g) },
    ],
  };
}
/* end of dial */

/* Three rules for an area over equal strips, and what twice as many strips are worth. */
const ROOFS = {
  smooth: { fn: (u) => 1.2 + Math.sin(1.5 * u), a: 0, b: 3, top: 2.2, area: 3.6 + (1 - Math.cos(4.5)) / 1.5 },
  edge: { fn: (u) => Math.sqrt(Math.max(0, u)), a: 0, b: 1, top: 1, area: 2 / 3 },
  corner: { fn: (u) => Math.abs(u - 0.3), a: 0, b: 1, top: 0.7, area: 0.29 },
  turn: { fn: (u) => 1 / (5 + 3 * Math.cos(u)), a: 0, b: 2 * Math.PI, top: 0.5, area: Math.PI / 2 },
};
function roofSum(c, rule, n) {
  const h = (c.b - c.a) / n;
  const at = (k) => c.fn(c.a + k * h);
  let s = 0;
  if (rule === "middle") {
    for (let k = 0; k < n; k++) s += at(k + 0.5);
    return s * h;
  }
  for (let k = 0; k <= n; k++) {
    const end = k === 0 || k === n;
    s += (rule === "slanted" ? (end ? 0.5 : 1) : (end ? 1 : k % 2 ? 4 : 2) / 3) * at(k);
  }
  return s * h;
}
function roofs(p) {
  const c = ROOFS[p.curve] || ROOFS.smooth;
  const rule = p.rule === "slanted" || p.rule === "middle" ? p.rule : "parabola";
  const n = Math.max(4, Math.min(32, 4 * Math.round(num(p.n, 4, 4, 32) / 4)));
  const h = (c.b - c.a) / n;
  const X = (u) => -9 + (18 * (u - c.a)) / (c.b - c.a);
  const Y = (v) => -5.5 + (10.5 * v) / c.top;
  const at = (k) => c.fn(c.a + k * h);
  const roof = [];
  for (let k = 0; k < n; k++) {
    if (rule === "middle") roof.push([k, at(k + 0.5)], [k + 1, at(k + 0.5)]);
    else if (rule === "slanted") roof.push([k, at(k)], [k + 1, at(k + 1)]);
    else if (k % 2 === 0) {
      const [l, m, r] = [at(k), at(k + 1), at(k + 2)];
      for (let j = 0; j <= 16; j++) {
        const s = j / 8 - 1;
        roof.push([k + j / 8, m + ((r - l) / 2) * s + ((l + r) / 2 - m) * s * s]);
      }
    }
  }
  const line = roof.map(([k, v]) => [sx(X(c.a + k * h)), sy(Y(v))]);
  const prims = [
    { k: "path", id: "area", closed: true, fill: true, state: "active", width: 1, points: [[sx(-9), sy(-5.5)], ...line, [sx(9), sy(-5.5)]] },
    segment("base", -9, -5.5, 9, -5.5, "muted", { width: 1.5 }),
  ];
  for (let k = 0; k <= n; k++) {
    if (rule === "middle") {
      if (k < n) prims.push(segment(`r${k}`, X(c.a + (k + 0.5) * h), -5.5, X(c.a + (k + 0.5) * h), Y(at(k + 0.5)), "muted", { width: 1.2 }));
    } else prims.push(segment(`r${k}`, X(c.a + k * h), -5.5, X(c.a + k * h), Y(at(k)), "muted", { width: rule === "parabola" && k % 2 === 0 ? 2 : 1.2 }));
  }
  prims.push(...curve("f", (x) => Y(c.fn(c.a + ((x + 9) * (c.b - c.a)) / 18)), "path", { from: -9, to: 9, width: 3 }));
  prims.push({ k: "path", id: "roof", state: "warn", width: 2, points: line });
  const sum = roofSum(c, rule, n);
  const miss = sum - c.area;
  const before = roofSum(c, rule, n / 2) - c.area;
  // Below this size the rounding of the computer is all that is left.
  const exact = Math.abs(miss) < 1e-13;
  const size = (v) => {
    if (Math.abs(v) >= 0.001) return show(v, 4);
    const e = Math.floor(Math.log10(Math.abs(v)));
    return `${show(v / 10 ** e, 1)} · 10${String(e).replace("-", "⁻").replace(/\d/g, (d) => "⁰¹²³⁴⁵⁶⁷⁸⁹"[d])}`;
  };
  const ratio = exact ? "" : show(before / miss, Math.abs(before / miss) < 100 ? 1 : 0);
  const names = { slanted: "straight roofs", middle: "level roofs at the middle", parabola: "parabolas" };
  return {
    prims,
    caption: `${n} strips with ${names[rule]} give ${show(sum, 6)}. The true area is ${show(c.area, 6)}. ${exact ? "The miss is below what the computer can show." : `The miss is ${size(miss)}. With ${n / 2} strips it was ${size(before)}, which is ${ratio} times as much.`}`,
    panels: [{ label: "sum", value: show(sum, 6), state: "active" }, { label: "miss", value: exact ? "none" : size(miss), state: "warn" }, { label: "gain from doubling", value: exact ? "none left" : ratio, state: "path" }],
  };
}
/* end of roofs */

/* A power cut into pieces that double (towards infinity) or halve (towards 0). */
function blocks(p) {
  const near = p.side === "near";
  const power = Math.round(num(p.p, 1, 0.3, 2.5) * 10) / 10;
  const n = Math.max(1, Math.min(12, Math.round(num(p.n, 4, 1, 12))));
  const fn = (u) => u ** -power;
  const factor = near ? 2 ** (power - 1) : 2 ** (1 - power);
  const first = Math.abs(power - 1) < 1e-9 ? Math.log(2) : near ? (1 - 2 ** (power - 1)) / (1 - power) : (2 ** (1 - power) - 1) / (1 - power);
  // Upper half: the curve itself. The four pieces next to 1 are drawn.
  const shown = Math.min(n, 4);
  const X = near ? (u) => -9 + 18 * u : (u) => -9 + (18 * (u - 1)) / 15;
  const top = near ? 4 : 1;
  const Y = (v) => 0.8 + 5.4 * (Math.min(v, top) / top);
  const prims = [];
  for (let k = 0; k < shown; k++) {
    const a = near ? 2 ** -(k + 1) : 2 ** k;
    const b = 2 * a;
    const line = Array.from({ length: 25 }, (_, j) => a + ((b - a) * j) / 24).map((u) => [sx(X(u)), sy(Y(fn(u)))]);
    prims.push({ k: "path", id: `a${k}`, closed: true, fill: true, state: k % 2 ? "compare" : "active", width: 1, points: [[sx(X(a)), sy(0.8)], ...line, [sx(X(b)), sy(0.8)]] });
  }
  prims.push(segment("base", -9, 0.8, 9, 0.8, "muted", { width: 1.5 }));
  prims.push(...curve("f", (x) => {
    const u = near ? (x + 9) / 18 : 1 + ((x + 9) * 15) / 18;
    return u > 0 && fn(u) <= top * 1.001 ? Y(fn(u)) : NaN;
  }, "path", { from: -9, to: 9, width: 3 }));
  // Lower half: one bar for the area of each piece, the first one always equally high.
  const largest = Math.max(1, factor ** (n - 1));
  for (let k = 0; k < n; k++) {
    const x = -9 + 1.5 * k;
    const h = (5 * factor ** k) / largest;
    prims.push({ k: "path", id: `b${k}`, closed: true, fill: true, state: k % 2 ? "compare" : "active", width: 1, points: [[sx(x + 0.15), sy(-6.3)], [sx(x + 0.15), sy(-6.3 + h)], [sx(x + 1.35), sy(-6.3 + h)], [sx(x + 1.35), sy(-6.3)]] });
  }
  prims.push(segment("ground", -9, -6.3, 9, -6.3, "muted", { width: 1.5 }));
  let sum = 0;
  for (let k = 0; k < n; k++) sum += first * factor ** k;
  const ends = factor < 1 - 1e-9;
  const total = ends ? first / (1 - factor) : NaN;
  const pieces = n === 1 ? "1 piece" : `${n} pieces`;
  const place = near ? `from ${n < 10 ? `1/${2 ** n}` : `1/${(2 ** n).toLocaleString("en-US")}`} to 1` : `from 1 to ${(2 ** n).toLocaleString("en-US")}`;
  const verdict = ends
    ? `The factor is below 1, so all pieces together have the area ${show(total, 3)}.`
    : Math.abs(factor - 1) < 1e-9
      ? "All pieces are equal, and there is no end of them. No value."
      : "The pieces even grow. No value.";
  return {
    prims,
    caption: `1/x to the power ${show(power, 1)}, ${place}: ${pieces} with the area ${show(sum, 3)}. Each piece has ${show(factor, 3)} times the area of the one before. ${verdict}`,
    panels: [{ label: "area so far", value: show(sum, 3), state: "active" }, { label: "factor", value: show(factor, 3), state: "compare" }, { label: "whole area", value: ends ? show(total, 3) : "none", state: "path" }],
  };
}
/* end of blocks */

/* Steps and chords for one curve: the area and the two lengths. */
function stairs(p) {
  const a = Math.round(num(p.a, 1, 0.1, 1.5) * 10) / 10;
  const n = Math.max(1, Math.min(64, Math.round(num(p.n, 4, 1, 64))));
  const f = (u) => (a * u * u) / 4;
  const h = 4 / n;
  // The same scale in both directions, so that lengths look as long as they are.
  const X = (u) => -8.8 + 1.9 * u;
  const Y = (v) => -6 + 1.9 * v;
  const at = (u, v) => [sx(X(u)), sy(Y(v))];
  const steps = [at(0, 0)];
  const chords = [at(0, 0)];
  let area = 0;
  let chord = 0;
  for (let k = 0; k < n; k++) {
    const u = k * h;
    steps.push(at(u + h, f(u)), at(u + h, f(u + h)));
    chords.push(at(u + h, f(u + h)));
    area += f(u) * h;
    chord += Math.hypot(h, f(u + h) - f(u));
  }
  const slope = 2 * a;
  const trueLength = (slope * Math.hypot(1, slope) + Math.asinh(slope)) / a;
  const trueArea = (16 * a) / 3;
  const stair = 4 + 4 * a;
  const prims = [
    { k: "path", id: "under", closed: true, fill: true, state: "active", width: 1, points: [...steps, at(4, 0)] },
    segment("floor", X(0), -6, X(4), -6, "muted", { width: 1.5 }),
    ...curve("f", (x) => {
      const u = (x + 8.8) / 1.9;
      return u >= 0 && u <= 4 ? Y(f(u)) : NaN;
    }, "path", { from: -8.8, to: X(4) - 1e-6, width: 3 }),
    { k: "path", id: "steps", state: "warn", width: 2.5, points: steps },
    { k: "path", id: "chords", state: "compare", width: 2, points: chords },
  ];
  // Bars on the right: each quantity as a share of the true one.
  const bars = [
    ["area", area / trueArea, "active"],
    ["steps", stair / trueLength, "warn"],
    ["chords", chord / trueLength, "compare"],
  ];
  const top = (share) => -4.6 + 5.6 * share;
  bars.forEach(([word, share, state], k) => {
    const x = 1.3 + 2.8 * k;
    prims.push({ k: "path", id: `bar${k}`, closed: true, fill: true, state, width: 1, points: [[sx(x), sy(-4.6)], [sx(x), sy(top(share))], [sx(x + 1.8), sy(top(share))], [sx(x + 1.8), sy(-4.6)]] });
    prims.push({ k: "text", id: `w${k}`, x: sx(x + 0.9), y: sy(-5.5), text: word, size: 14, variant: "mono", state, anchor: "middle" });
  });
  prims.push(segment("truth", 0.8, top(1), 9.4, top(1), "path", { width: 2 }));
  prims.push({ k: "text", id: "wt", x: sx(9.4), y: sy(top(1) + 0.5), text: "truth", size: 14, variant: "mono", state: "path", anchor: "end" });
  prims.push(segment("ground", 0.8, -4.6, 9.4, -4.6, "muted", { width: 1.5 }));
  const pieces = n === 1 ? "1 piece" : `${n} pieces`;
  return {
    prims,
    caption: `${pieces}. Area under the steps ${show(area, 3)}, true ${show(trueArea, 3)}. Length of the steps ${show(stair, 3)}, of the chords ${show(chord, 3)}, true ${show(trueLength, 3)}.`,
    panels: [{ label: "area / truth", value: show(area / trueArea, 3), state: "active" }, { label: "steps / truth", value: show(stair / trueLength, 3), state: "warn" }, { label: "chords / truth", value: show(chord / trueLength, 4), state: "compare" }],
  };
}
/* end of stairs */

/* The mean level of a shape, and the place where it balances. */
function balance(p) {
  const SHAPES = {
    root: (u) => Math.sqrt(u),
    pulse: (u) => (u < 0.4 ? 5 * u : 2 * Math.exp(-(u - 0.4) / 0.9)),
    ramp: (u) => u / 2,
    hump: (u) => (u * (4 - u)) / 2,
    stair: (u) => (u < 1 ? 2 : 0.5),
  };
  const f = SHAPES[p.shape] || SHAPES.root;
  const level = Math.round(num(p.level, 1, 0, 2) * 100) / 100;
  const prop = Math.round(num(p.prop, 2, 0, 4) * 20) / 20;
  const N = 400;
  const du = 4 / N;
  let area = 0;
  let moment = 0;
  let above = 0;
  let below = 0;
  for (let k = 0; k < N; k++) {
    const u = (k + 0.5) * du;
    const v = f(u);
    area += v * du;
    moment += (u - prop) * v * du;
    if (v > level) above += (v - level) * du;
    else below += (level - v) * du;
  }
  const prims = [];
  // Upper half: the curve and the level.
  const X = (u) => -8 + 4 * u;
  const Y = (v) => 1 + 2.6 * v;
  const us = Array.from({ length: N + 1 }, (_, k) => k * du);
  const line = (g) => us.map((u) => [sx(X(u)), sy(Y(g(u)))]);
  const flat = [[sx(X(4)), sy(Y(level))], [sx(X(0)), sy(Y(level))]];
  prims.push({ k: "path", id: "above", closed: true, fill: true, state: "active", width: 0.5, points: [...line((u) => Math.max(level, f(u))), ...flat] });
  prims.push({ k: "path", id: "below", closed: true, fill: true, state: "compare", width: 0.5, points: [...line((u) => Math.min(level, f(u))), ...flat] });
  prims.push({ k: "path", id: "f", state: "path", width: 3, points: line(f) });
  prims.push(segment("level", X(0), Y(level), X(4), Y(level), "warn", { width: 2.5 }));
  prims.push(segment("base", X(0), Y(0), X(4), Y(0), "muted", { width: 1.5 }));
  // Lower half: the same shape as a plate on a support. It tips to the heavier side.
  const place = moment / area;
  const still = Math.abs(place) < 0.03;
  const angle = still ? 0 : -Math.max(-0.17, Math.min(0.17, place * 0.35));
  const cx = -6 + 3 * prop;
  const cy = -5.2;
  const turn = (u, v) => {
    const x = 3 * (u - prop);
    const y = 1.35 * v;
    return [sx(cx + x * Math.cos(angle) - y * Math.sin(angle)), sy(cy + x * Math.sin(angle) + y * Math.cos(angle))];
  };
  prims.push({ k: "path", id: "plate", closed: true, fill: true, state: still ? "done" : "path", width: 2, points: [turn(0, 0), ...us.map((u) => turn(u, f(u))), turn(4, 0)] });
  prims.push({ k: "path", id: "prop", closed: true, fill: true, state: "warn", width: 2, points: [[sx(cx), sy(cy)], [sx(cx - 0.55), sy(cy - 1.3)], [sx(cx + 0.55), sy(cy - 1.3)]] });
  const even = Math.abs(above - below) < 0.021;
  const one = even ? `The two areas are equal: the mean value is about ${show(level, 2)}.` : above > below ? "There is more above the level than below it. Go up." : "There is more below the level than above it. Go down.";
  const two = still ? `The plate rests: it balances near x = ${show(prop, 2)}.` : `The plate tips to the ${place > 0 ? "right" : "left"}.`;
  return {
    prims,
    caption: `${one} ${two}`,
    panels: [{ label: "area above the level", value: show(above, 2), state: "active" }, { label: "area below the level", value: show(below, 2), state: "compare" }, { label: "sum of the pulls", value: show(moment, 2), state: "warn" }],
  };
}
/* end of balance */

/* A sum as a row of bars, its integral as the area under a curve. */
function fence(p) {
  const KINDS = {
    inv: { name: "1/x", f: (x) => 1 / x, F: (x) => (x > 0 ? Math.log(x) : -Infinity), top: 1, falls: true },
    root: { name: "1/√x", f: (x) => 1 / Math.sqrt(x), F: (x) => 2 * Math.sqrt(x), top: 1, falls: true },
    square: { name: "1/x²", f: (x) => 1 / (x * x), F: (x) => (x > 0 ? -1 / x : -Infinity), top: 1, falls: true },
    rise: { name: "√x", f: (x) => Math.sqrt(x), F: (x) => (2 * Math.pow(x, 1.5)) / 3, top: 3.4, falls: false },
    grow: { name: "1.5^x", f: (x) => Math.pow(1.5, x), F: (x) => Math.pow(1.5, x) / Math.log(1.5), top: 0, falls: false },
  };
  const kind = KINDS[p.kind] || KINDS.inv;
  const n = Math.round(num(p.n, 6, 1, 10));
  const place = ["right", "middle", "left"].includes(p.place) ? p.place : "right";
  const shift = place === "right" ? 0 : place === "middle" ? -0.5 : -1;
  const push = p.gaps === "push" && place === "right" && kind.falls;
  const from = 1 + shift;
  const to = n + 1 + shift;
  const top = kind.top || Math.pow(1.5, n + 1);
  const X = (u) => -8.8 + 1.62 * u;
  const Y = (v) => -5.2 + (9.6 * v) / top;
  const cap = (u) => (u <= 0 && kind.falls ? 1.18 * top : Math.min(1.18 * top, kind.f(u)));
  const M = 24;
  const prims = [];
  const under = [[sx(X(from)), sy(Y(0))]];
  for (let j = 0; j <= M * n; j++) {
    const u = from + j / M;
    under.push([sx(X(u)), sy(Y(cap(u)))]);
  }
  under.push([sx(X(to)), sy(Y(0))]);
  prims.push({ k: "path", id: "area", closed: true, fill: true, state: "compare", width: 0.5, points: under });
  let sum = 0;
  for (let k = 1; k <= n; k++) {
    const h = kind.f(k);
    sum += h;
    const a = X(k + shift);
    const b = X(k + 1 + shift);
    prims.push({ k: "path", id: `bar${k}`, closed: true, fill: false, state: "active", width: 2, points: [[sx(a), sy(Y(0))], [sx(a), sy(Y(h))], [sx(b), sy(Y(h))], [sx(b), sy(Y(0))]] });
    if (place === "right" && kind.falls) {
      const base = push ? 0 : k;
      const piece = [[sx(X(base)), sy(Y(h))], [sx(X(base + 1)), sy(Y(h))]];
      for (let j = M; j >= 0; j--) piece.push([sx(X(base + j / M)), sy(Y(kind.f(k + j / M)))]);
      prims.push({ k: "path", id: `gap${k}`, closed: true, fill: true, state: "warn", width: 0.8, points: piece });
    }
    prims.push({ k: "text", id: `n${k}`, x: sx(X(k)), y: sy(-6.3), text: String(k), size: 13, variant: "mono", state: "muted", anchor: "middle" });
  }
  const line = [];
  for (let u = Math.max(from, 0.02); u <= Math.min(to + 0.6, 11) + 1e-9; u += 0.05) if (kind.f(u) <= 1.18 * top) line.push([sx(X(u)), sy(Y(kind.f(u)))]);
  prims.push({ k: "path", id: "curve", state: "path", width: 3, points: line });
  prims.push(segment("base", X(0), Y(0), X(11), Y(0), "muted", { width: 1.5 }));
  const area = kind.F(to) - kind.F(from);
  const endless = !Number.isFinite(area);
  const diff = sum - area;
  const where = `The bars stand ${place === "middle" ? "around" : place === "right" ? "to the right of" : "to the left of"} their numbers.`;
  let verdict;
  if (endless) verdict = "Next to 0 this curve has no finite area. Take the first bar out and add it by hand.";
  else if (place === "middle") verdict = `Sum and area differ by ${show(Math.abs(diff), 3)}, that is ${show((100 * Math.abs(diff)) / sum, 1)} per cent of the sum.`;
  else verdict = `The sum is ${diff > 0 ? "larger" : "smaller"} than the area.`;
  if (push) verdict += " All the gaps fit into one column.";
  else if (p.gaps === "push") verdict += " (Gaps can be pushed together only for a falling curve with the bars to the right.)";
  return {
    prims,
    caption: `${where} ${verdict}`,
    panels: [{ label: "sum of the bars", value: show(sum, 3), state: "active" }, { label: `area from ${show(from, 1)} to ${show(to, 1)}`, value: endless ? "no end" : show(area, 3), state: "compare" }, { label: "sum minus area", value: endless ? "none" : show(diff, 3), state: "warn" }],
  };
}
/* end of fence */

/* Above the curve inside an integral, below the function that the integral makes. */
function made(p) {
  const simpson = (f, a, b, m) => {
    const h = (b - a) / m;
    let s = f(a) + f(b);
    for (let k = 1; k < m; k++) s += (k % 2 ? 4 : 2) * f(a + k * h);
    return (s * h) / 3;
  };
  const gammaOf = (x) => simpson((u) => (u === 0 ? (x === 0.5 ? 2 : 0) : 2 * Math.pow(u, 2 * x - 1) * Math.exp(-u * u)), 0, 7, 400);
  const KINDS = {
    log: { f: () => (t) => 1 / t, start: 1, lo: 0.2, hi: 6, view: [0, 6], top: 3, F: (x) => Math.log(x), low: -1.8, high: 2, at: "1" },
    bell: { f: () => (t) => Math.exp(-t * t), start: 0, lo: -3, hi: 3, view: [-3, 3], top: 1.1, F: (x) => (x < 0 ? -1 : 1) * simpson((t) => Math.exp(-t * t), 0, Math.abs(x), 60), low: -1, high: 1, at: "0" },
    wave: { f: () => (t) => (Math.abs(t) < 1e-9 ? 1 : Math.sin(t) / t), start: 0, lo: 0, hi: 14, view: [0, 14], top: 1.1, F: (x) => simpson((t) => (Math.abs(t) < 1e-9 ? 1 : Math.sin(t) / t), 0, x, 120), low: 0, high: 2, at: "0" },
    gamma: { f: (x) => (t) => (t <= 0 ? (x > 1 ? 0 : x === 1 ? 1 : 9) : Math.pow(t, x - 1) * Math.exp(-t)), start: 0, lo: 0.5, hi: 4, view: [0, 10], top: 1.4, F: gammaOf, low: 0, high: 6, at: "0" },
  };
  const id = KINDS[p.made] ? p.made : "bell";
  const kind = KINDS[id];
  const share = num(p.at, 60, 0, 100) / 100;
  const x = Math.round((kind.lo + (kind.hi - kind.lo) * share) * 100) / 100;
  const f = kind.f(x);
  const [a, b] = kind.view;
  const X = (u) => -8.5 + (17 * (u - a)) / (b - a);
  const base = id === "wave" ? 2.2 : 1.2;
  const Y = (v) => base + (4.6 * Math.min(v, kind.top * 1.12)) / kind.top;
  const prims = [];
  const shade = (from, to, state, name) => {
    const pts = [[sx(X(from)), sy(Y(0))]];
    for (let k = 0; k <= 160; k++) {
      const u = from + ((to - from) * k) / 160;
      pts.push([sx(X(u)), sy(Y(f(u)))]);
    }
    pts.push([sx(X(to)), sy(Y(0))]);
    prims.push({ k: "path", id: name, closed: true, fill: true, state, width: 0.5, points: pts });
  };
  if (id === "gamma") shade(0, b, "active", "area");
  else if (x >= kind.start) shade(kind.start, x, "active", "area");
  else shade(x, kind.start, "compare", "area");
  const top = [];
  for (let k = 0; k <= 400; k++) {
    const u = a + ((b - a) * k) / 400;
    const v = f(u);
    if (Number.isFinite(v) && v <= kind.top * 1.12) top.push([sx(X(u)), sy(Y(v))]);
  }
  prims.push({ k: "path", id: "inside", state: "path", width: 3, points: top });
  prims.push(segment("axis1", -8.5, base, 8.5, base, "muted", { width: 1.5 }));
  // Below: the function itself, with its own scale.
  const [c, d] = id === "gamma" ? [0, 5] : [a, b];
  const X2 = (u) => -8.5 + (17 * (u - c)) / (d - c);
  const Y2 = (v) => -6 + (5.2 * (v - kind.low)) / (kind.high - kind.low);
  const low = [];
  for (let k = 0; k <= 120; k++) {
    const u = kind.lo + ((kind.hi - kind.lo) * k) / 120;
    low.push([sx(X2(u)), sy(Y2(kind.F(u)))]);
  }
  prims.push({ k: "path", id: "made", state: "active", width: 3, points: low });
  prims.push(segment("axis2", -8.5, Y2(0), 8.5, Y2(0), "muted", { width: 1.5 }));
  if (id === "gamma") [1, 2, 3, 4].forEach((n) => prims.push({ k: "text", id: `f${n}`, x: sx(X2(n)), y: sy(Y2(0) - 0.75), text: String(n), size: 13, variant: "mono", state: "muted", anchor: "middle" }));
  const value = kind.F(x);
  prims.push(segment("mark", X2(x), Y2(0), X2(x), Y2(value), "warn", { width: 3 }));
  if (id !== "gamma") prims.push(segment("end", X(x), base, X(x), Y(f(x)), "warn", { width: 3 }));
  const slope = id === "gamma" ? (kind.F(x + 0.001) - kind.F(x - 0.001)) / 0.002 : f(x);
  const texts = {
    log: x >= 1 ? "The area from 1 to x is the logarithm of x." : "To the left of 1 the area counts as negative, and so does the logarithm.",
    bell: Math.abs(x) > 1.8 ? "Out here almost no area is added. The function below hardly rises any more." : "Where the hill is high, the function below is steep.",
    wave: f(x) > 0.02 ? "The curve inside is above 0, so the function below rises." : f(x) < -0.02 ? "The curve inside is below 0, so the function below falls." : "The curve inside is 0: a peak or a hollow below.",
    gamma: "The whole curve changes with x, and the shaded area is always all of it.",
  };
  return {
    prims,
    caption: texts[id],
    panels: [{ label: "x", value: show(x, 2), state: "warn" }, { label: id === "gamma" ? "whole area" : `area from ${kind.at} to x`, value: show(value, 3), state: "active" }, { label: "slope of the function below", value: show(slope, 3), state: "path" }],
  };
}
/* end of made */

/* A field of slopes, and the one curve that starts at the left edge at a chosen height. */
function field(p) {
  const RULES = {
    grow: { f: (y) => 0.2 * y, rest: [0], name: "0" },
    level: { f: (y) => -0.35 * (y - 2), rest: [2], name: "2" },
    ceiling: { f: (y) => 0.12 * y * (5 - y), rest: [0, 5], name: "0 and 5" },
    three: { f: (y) => 0.035 * (y + 5) * (y - 1) * (5 - y), rest: [-5, 1, 5], name: "−5, 1 and 5" },
    square: { f: (y) => 0.06 * y * y, rest: [0], name: "0" },
    inverse: { f: (y) => (Math.abs(y) < 0.02 ? Infinity : 1 / y), rest: [], name: "none" },
    barrel: { f: (y) => (y > 0 ? -0.5 * Math.sqrt(y) : 0), rest: [0], name: "0 and below" },
  };
  const id = RULES[p.rule] ? p.rule : "level";
  const { f, rest, name } = RULES[id];
  const start = num(p.start, 5, -6, 6);
  const prims = [];
  for (let i = 0; i <= 14; i++) {
    for (let j = 0; j <= 12; j++) {
      const x = -9.1 + 1.3 * i;
      const y = -6 + j;
      const m = f(y);
      const c = Number.isFinite(m) ? 1 / Math.sqrt(1 + m * m) : 0;
      const s = Number.isFinite(m) ? m * c : 1;
      prims.push(segment(`s${i}-${j}`, x - 0.36 * c, y - 0.36 * s, x + 0.36 * c, y + 0.36 * s, "muted", { width: 2.4 }));
    }
  }
  rest.forEach((y, k) => prims.push(segment(`r${k}`, -9.6, y, 9.6, y, "compare", { width: 2.5 })));
  const pts = [[sx(-9.1), sy(start)]];
  const h = 0.01;
  let y = start;
  let x = -9.1;
  let left = false;
  if (Number.isFinite(f(y))) {
    for (let k = 1; k <= 1820; k++) {
      const k1 = f(y);
      const k2 = f(y + (h / 2) * k1);
      const k3 = f(y + (h / 2) * k2);
      const k4 = f(y + h * k3);
      y += (h / 6) * (k1 + 2 * k2 + 2 * k3 + k4);
      x += h;
      if (id === "barrel" && start > 0 && y < 0.0004) y = 0;
      if (!Number.isFinite(y) || Math.abs(y) > 6.9) {
        left = true;
        break;
      }
      if (k % 10 === 0) pts.push([sx(x), sy(y)]);
    }
  }
  prims.push({ k: "path", id: "curve", state: "active", width: 4, points: pts });
  prims.push(segment("start", -9.5, start, -9.1, start, "warn", { width: 6 }));
  const m0 = f(start);
  const still = Math.abs(m0) < 1e-9;
  const near = rest.reduce((b, r) => (Math.abs(r - y) < Math.abs(b - y) ? r : b), rest.length ? rest[0] : 0);
  let caption = "The curve follows the short lines.";
  if (!Number.isFinite(m0)) caption = "At height 0 this rule names no slope at all. No curve starts here.";
  else if (still) caption = "The rate is 0 here, so the height never changes. This line is a solution too.";
  else if (id === "inverse") caption = "Far from 0 the lines are flat, close to 0 they are steep. The curve never stops and becomes slower and slower.";
  else if (left && id === "square") caption = "The higher it is, the faster it rises, and faster than any exponential. This curve reaches infinity at a finite place.";
  else if (left) caption = "The curve runs away from the resting height and leaves the picture.";
  else if (id === "barrel") caption = "The curve comes down to 0 and is there after a finite time. Then it stays.";
  else if (id === "square") caption = "Below 0 the curve rises towards 0, more and more slowly.";
  else if (rest.length && Math.abs(near - y) < 0.6) caption = "The curve comes closer and closer to a resting height and never crosses it.";
  return {
    prims,
    caption,
    panels: [{ label: "start", value: show(start, 1), state: "warn" }, { label: "slope at the start", value: Number.isFinite(m0) ? show(m0, 2) : "none", state: "active" }, { label: "resting heights", value: name, state: "compare" }],
  };
}
/* end of field */

/* A deck of cards after some perfect shuffles: place across, card upwards. */
function riffle(p) {
  const size = 2 * Math.round(num(p.size, 52, 4, 64) / 2);
  const times = Math.round(num(p.times, 1, 0, 64));
  const outer = p.kind !== "in";
  const card = Math.min(size, Math.round(num(p.card, 2, 1, 64)));
  const shuffled = (deck) => {
    const half = size / 2;
    const [a, b] = outer ? [deck.slice(0, half), deck.slice(half)] : [deck.slice(half), deck.slice(0, half)];
    return a.flatMap((c, i) => [c, b[i]]);
  };
  let deck = Array.from({ length: size }, (_, k) => k + 1);
  for (let i = 0; i < times; i++) deck = shuffled(deck);
  const dial = outer ? size - 1 : size + 1;
  let round = 1;
  for (let z = 2 % dial; z !== 1; z = (2 * z) % dial) round++;
  const prims = [];
  const say = (id, x, y, text, fs, state, anchor = "middle") => prims.push({ k: "text", id, x, y, text, size: fs, anchor, state });
  const [x0, y0, w] = [150, 30, 320];
  const at = (k) => (w * (k - 0.5)) / size;
  const home = times % round === 0;
  prims.push({ k: "path", id: "box", points: [[x0, y0], [x0 + w, y0], [x0 + w, y0 + w], [x0, y0 + w]], state: home ? "done" : "muted", width: home ? 3 : 1.5, closed: true });
  const place = deck.indexOf(card) + 1;
  prims.push({ k: "path", id: "guide", points: [[x0, y0 + w - at(card)], [x0 + at(place), y0 + w - at(card)], [x0 + at(place), y0 + w]], state: "active", width: 1.5 });
  deck.forEach((c, i) => prims.push({ k: "dot", id: `card${c}`, x: x0 + at(i + 1), y: y0 + w - at(c), r: c === card ? 7 : size > 36 ? 3.2 : 4.5, state: c === card ? "active" : home ? "done" : "path" }));
  say("top", x0, y0 + w + 22, "top", 15, "muted", "start");
  say("bottom", x0 + w, y0 + w + 22, "bottom", 15, "muted", "end");
  say("across", x0 + w / 2, y0 + w + 42, "place in the deck", 15, "ink");
  say("card", x0 - 12, y0 + w - at(card) + 5, `card ${card}`, 15, "active", "end");
  const caption = home
    ? `${times === 0 ? "Before the first shuffle" : `After ${times} shuffle${times === 1 ? "" : "s"}`} every card is in its place.`
    : `After ${times} shuffle${times === 1 ? "" : "s"} card ${card} lies at place ${place} from the top.`;
  return {
    prims,
    caption,
    panels: [
      { label: "size of the dial", value: String(dial) },
      { label: "in order again after", value: `${round} shuffle${round === 1 ? "" : "s"}` },
      { label: "card on top", value: String(deck[0]) },
      { label: "the marked card lies at", value: `place ${place}` },
    ],
  };
}
/* end of riffle */

/* Two people agree on a number in public: exponent across, place on the dial upwards. */
function whisper(p) {
  const dial = [101, 83, 59, 29].includes(Number(p.dial)) ? Number(p.dial) : 101;
  const base = Math.round(num(p.base, 2, 2, 20));
  const a = Math.min(dial - 1, Math.round(num(p.a, 17, 1, 100)));
  const b = Math.min(dial - 1, Math.round(num(p.b, 44, 1, 100)));
  const road = [1];
  for (let k = 1; k < dial - 1; k++) road.push((road[k - 1] * base) % dial);
  let ring = 1;
  for (let z = base; z !== 1; z = (z * base) % dial) ring++;
  const place = (k) => road[k % (dial - 1)];
  const [A, B, both] = [place(a), place(b), (a * b) % (dial - 1)];
  const secret = road[both];
  const prims = [];
  const say = (id, x, y, text, fs, state, anchor = "middle") => prims.push({ k: "text", id, x, y, text, size: fs, anchor, state });
  const [x0, y0, w, h] = [96, 34, 440, 300];
  const at = (k) => x0 + (w * (k + 0.5)) / (dial - 1);
  const up = (z) => y0 + h - (h * z) / dial;
  prims.push({ k: "path", id: "box", points: [[x0, y0], [x0 + w, y0], [x0 + w, y0 + h], [x0, y0 + h]], state: "muted", width: 1.5, closed: true });
  road.forEach((z, k) => prims.push({ k: "dot", id: `pow${k}`, x: at(k), y: up(z), r: 3, state: "path" }));
  const mark = (id, k, z, state) => {
    prims.push({ k: "path", id: `${id}-guide`, points: [[x0, up(z)], [at(k), up(z)], [at(k), y0 + h]], state, width: 1.4 });
    prims.push({ k: "dot", id: `${id}-dot`, x: at(k), y: up(z), r: 7, state });
  };
  mark("first", a % (dial - 1), A, "active");
  mark("second", b % (dial - 1), B, "compare");
  mark("shared", both, secret, "done");
  const labels = [["first", A, "active"], ["second", B, "compare"], ["shared", secret, "done"]].sort((p1, p2) => p2[1] - p1[1]);
  let last = -100;
  for (const [id, z, state] of labels) {
    const y = Math.max(up(z) + 5, last + 17);
    say(`${id}-name`, x0 - 10, y, String(z), 15, state, "end");
    last = y;
  }
  say("zero", x0, y0 + h + 20, "0", 14, "muted", "start");
  say("last", x0 + w, y0 + h + 20, String(dial - 2), 14, "muted", "end");
  say("across", x0 + w / 2, y0 + h + 38, `exponent of ${base}`, 15, "ink");
  return {
    prims,
    caption: `Said aloud: ${A} and ${B}. Both calculate ${secret}, and nobody says it.`,
    panels: [
      { label: "first one says", value: String(A) },
      { label: "second one says", value: String(B) },
      { label: "both have", value: String(secret) },
      { label: `different powers of ${base}`, value: String(ring) },
    ],
  };
}
/* end of whisper */

/* The rows of a tree of jobs as bars: how many jobs, how much smaller, how much work on the spot. */
function sharing(p) {
  const jobs = Math.round(num(p.jobs, 2, 1, 9));
  const cut = [2, 3, 4].includes(Number(p.cut)) ? Number(p.cut) : 2;
  const c = [0, 0.5, 1, 2].includes(Number(p.spot)) ? Number(p.spot) : 1;
  const deep = Math.round(num(p.deep, 6, 3, 9));
  const factor = jobs / cut ** c;
  const same = Math.abs(factor - 1) < 1e-9;
  const sizes = Array.from({ length: deep + 1 }, (_, j) => factor ** j);
  const most = Math.max(...sizes);
  const whole = sizes.reduce((sum, v) => sum + v, 0);
  const big = factor > 1 && !same ? deep : 0;
  const prims = [];
  const say = (id, x, y, text, fs, state, anchor = "middle") => prims.push({ k: "text", id, x, y, text, size: fs, anchor, state });
  const [mid, wide, y0] = [270, 400, 44];
  const step = Math.min(44, 340 / (deep + 1));
  const thick = step * 0.66;
  say("rows", 34, 24, "row", 14, "muted");
  say("work", mid, 24, "work in the row", 14, "muted");
  say("share", 530, 24, "share", 14, "muted");
  sizes.forEach((v, j) => {
    const w = Math.max(1.5, (wide * v) / most);
    const y = y0 + j * step;
    const state = same ? "done" : j === big ? "active" : "path";
    prims.push({ k: "path", id: `row${j}`, points: [[mid - w / 2, y], [mid + w / 2, y], [mid + w / 2, y + thick], [mid - w / 2, y + thick]], state, width: 1.5, closed: true, fill: true });
    say(`name${j}`, 34, y + thick / 2, String(j), 14, "ink");
    const part = (100 * v) / whole;
    say(`part${j}`, 530, y + thick / 2, part < 0.1 ? "< 0.1 %" : `${show(part, 1)} %`, 14, state);
  });
  const high = (e) => (Math.abs(e - Math.round(e)) < 1e-9 ? "⁰¹²³⁴⁵⁶⁷⁸⁹"[Math.round(e)] : `^${show(e, 3)}`);
  const power = (e) => (Math.abs(e) < 1e-9 ? "1" : Math.abs(e - 1) < 1e-9 ? "n" : Math.abs(e - 0.5) < 1e-9 ? "√n" : `n${high(e)}`);
  const own = power(c);
  const grows = same ? (c === 0 ? "log n" : `${own} · log n`) : factor < 1 ? own : power(Math.log(jobs) / Math.log(cut));
  const verdict = same ? "all rows alike" : factor < 1 ? "the top" : "the bottom";
  return {
    prims,
    caption: `T(n) = ${jobs === 1 ? "" : jobs}T(n/${cut}) + ${own}, for n = ${cut}${high(deep)} = ${(cut ** deep).toLocaleString("en-US")}. It grows like ${grows}.`,
    panels: [
      { label: "from row to row", value: `× ${show(factor, 2)}` },
      { label: "jobs in the last row", value: (jobs ** deep).toLocaleString("en-US") },
      { label: "what counts", value: verdict },
      { label: "all rows : top row", value: whole < 1000 ? show(whole, 2) : Math.round(whole).toLocaleString("en-US") },
    ],
  };
}
/* end of sharing */

/* Two loops, one inside the other: a dot for each step, compared with a growth. */
function ticks(p) {
  const kind = ["all", "upto", "strides", "doubling", "halves"].includes(p.kind) ? p.kind : "upto";
  const growth = ["n", "nlog", "n2"].includes(p.growth) ? p.growth : "n2";
  const n = Math.round(num(p.n, 12, 4, 40));
  const inner = (i) => {
    const out = [];
    if (kind === "all") for (let j = 1; j <= n; j++) out.push(j);
    if (kind === "upto") for (let j = 1; j <= i; j++) out.push(j);
    if (kind === "strides") for (let j = i; j <= n; j += i) out.push(j);
    if (kind === "doubling") for (let j = 1; j <= i; j *= 2) out.push(j);
    if (kind === "halves" && Number.isInteger(Math.log2(i))) for (let j = 1; j <= i; j++) out.push(j);
    return out;
  };
  const size = 348;
  const [x0, y0] = [150, 34];
  const cell = size / n;
  const prims = [];
  const say = (id, x, y, text, fs, state, anchor = "middle") => prims.push({ k: "text", id, x, y, text, size: fs, anchor, state });
  prims.push({ k: "path", id: "field", points: [[x0, y0], [x0 + size, y0], [x0 + size, y0 + size], [x0, y0 + size]], state: "muted", width: 1.4, closed: true });
  let steps = 0;
  let most = 0;
  for (let i = 1; i <= n; i++) {
    const row = inner(i);
    steps += row.length;
    most = Math.max(most, row.length);
    for (const j of row) prims.push({ k: "dot", id: `s${i}-${j}`, x: x0 + cell * (j - 0.5), y: y0 + cell * (i - 0.5), r: Math.min(6, Math.max(2.2, cell * 0.3)), state: "path" });
  }
  say("inner", x0 + size / 2, 18, "inner loop: j from 1 to n", 14, "ink");
  say("outer", x0 - 12, y0 + 14, "i = 1", 14, "ink", "end");
  say("last", x0 - 12, y0 + size - 8, `i = ${n}`, 14, "ink", "end");
  say("each", x0 - 12, y0 + size / 2, "one row,", 14, "muted", "end");
  say("round", x0 - 12, y0 + size / 2 + 18, "one round", 14, "muted", "end");
  const measure = { n, nlog: n * Math.log2(n), n2: n * n }[growth];
  const name = { n: "n", nlog: "n log₂ n", n2: "n²" }[growth];
  return {
    prims,
    caption: `${steps.toLocaleString("en-US")} steps for n = ${n}. Divided by ${name} that is ${show(steps / measure, 3)}.`,
    panels: [
      { label: "steps", value: steps.toLocaleString("en-US") },
      { label: "longest round × rounds", value: (most * n).toLocaleString("en-US") },
      { label: name, value: show(measure, 0) },
      { label: `steps : ${name}`, value: show(steps / measure, 3) },
    ],
  };
}
/* end of ticks */

/* A walk over the lines of a small map, one line at a time: careless, or with rings hooked in. */
const PLOUGH_VILLAGE = { A: [120, 70], B: [290, 48], C: [470, 78], D: [110, 200], E: [292, 182], F: [476, 214], G: [190, 330], H: [380, 336] };
const PLOUGH_MAPS = {
  village: { at: PLOUGH_VILLAGE, lines: "AB BC AD BE CF DE EF DG EH FH GH", name: "the village" },
  doubled: { at: PLOUGH_VILLAGE, lines: "AB BC AD BE CF DE EF DG EH FH GH DE BE FH", name: "the village with three streets doubled" },
  house: { at: { A: [180, 340], B: [400, 340], C: [400, 160], D: [180, 160], E: [290, 52] }, lines: "AB BC CD DA AC BD DE EC", name: "the house" },
  five: { at: { A: [290, 50], B: [444, 162], C: [385, 342], D: [195, 342], E: [136, 162] }, lines: "AB BC CD DE EA AC BD CE DA EB", name: "five points, all joined" },
  apart: { at: { A: [120, 110], B: [230, 110], C: [175, 290], D: [350, 110], E: [460, 110], F: [405, 290] }, lines: "AB BC CA DE EF FD", name: "two rings apart" },
};
function plough(p) {
  const map = PLOUGH_MAPS[Object.hasOwn(PLOUGH_MAPS, p.map) ? p.map : "village"];
  const hook = p.way === "hook";
  const names = Object.keys(map.at);
  const lines = map.lines.split(" ");
  const start = names[Math.min(names.length, Math.round(num(p.start, 1, 1, 8))) - 1];
  const degree = Object.fromEntries(names.map((v) => [v, lines.filter((s) => s.includes(v)).length]));
  const odd = names.filter((v) => degree[v] % 2);
  const other = (i, v) => (lines[i][0] === v ? lines[i][1] : lines[i][0]);
  // the careless walk: always the first line that is still free
  const careless = () => {
    const free = new Set(lines.keys());
    const out = [];
    let here = start;
    for (;;) {
      const i = [...free].find((k) => lines[k].includes(here));
      if (i === undefined) return out;
      free.delete(i);
      out.push([i, here, other(i, here)]);
      here = other(i, here);
    }
  };
  // rings hooked in: whoever is stuck goes back along the walk and drives another ring from there
  const hooked = () => {
    const free = new Set(lines.keys());
    const trail = [[-1, "", start]];
    const done = [];
    while (trail.length) {
      const here = trail[trail.length - 1][2];
      const i = [...free].find((k) => lines[k].includes(here));
      if (i === undefined) done.push(trail.pop());
      else {
        free.delete(i);
        trail.push([i, here, other(i, here)]);
      }
    }
    return done.reverse().slice(1);
  };
  const possible = odd.length === 0 || (odd.length === 2 && odd.includes(start));
  const walk = hook && possible ? hooked() : careless();
  const step = Math.min(walk.length, Math.round(num(p.step, 0, 0, 14)));
  const here = step ? walk[step - 1][2] : start;
  const when = new Map(walk.slice(0, step).map(([i], k) => [i, k + 1]));
  const left = lines.length - step;
  const freeHere = lines.filter((s, i) => !when.has(i) && s.includes(here)).length;
  const prims = [];
  const say = (id, x, y, text, fs, state, anchor = "middle") => prims.push({ k: "text", id, x, y, text, size: fs, anchor, state });
  const middle = names.reduce(([x, y], v) => [x + map.at[v][0] / names.length, y + map.at[v][1] / names.length], [0, 0]);
  const drawn = lines.map((s, i) => {
    const twins = lines.map((t, k) => (t === s ? k : -1)).filter((k) => k >= 0);
    const shift = twins.length > 1 ? (twins.indexOf(i) ? 7 : -7) : 0;
    const [[x0, y0], [x1, y1]] = [map.at[s[0]], map.at[s[1]]];
    const d = Math.hypot(x1 - x0, y1 - y0);
    const [u, v] = [(x1 - x0) / d, (y1 - y0) / d];
    const on = when.has(i);
    const last = when.get(i) === step && on;
    prims.push({ k: "path", id: `line${i}`, points: [[x0 - shift * v, y0 + shift * u], [x1 - shift * v, y1 + shift * u]], state: last ? "active" : on ? "path" : "muted", width: last ? 6 : on ? 4 : 1.8 });
    const side = shift ? Math.sign(shift) * 18 : 13;
    return { i, x: x0 + 0.4 * (x1 - x0) - side * v, y: y0 + 0.4 * (y1 - y0) + side * u, on, last };
  });
  for (const { i, x, y, on, last } of drawn) if (on) say(`turn${i}`, x, y, String(when.get(i)), 14, last ? "active" : "path");
  for (const v of names) {
    const [x, y] = map.at[v];
    const d = Math.hypot(x - middle[0], y - middle[1]);
    const [u, w] = d > 30 ? [(x - middle[0]) / d, (y - middle[1]) / d] : [0.9, -0.75];
    if (degree[v] % 2) prims.push({ k: "path", id: `odd${v}`, points: Array.from({ length: 32 }, (_, k) => [x + 14 * Math.cos((Math.PI * k) / 16), y + 14 * Math.sin((Math.PI * k) / 16)]), state: "warn", width: 2, closed: true });
    prims.push({ k: "dot", id: `spot${v}`, x, y, r: v === here ? 10 : 6, state: v === here ? "active" : v === start ? "done" : "ink" });
    say(`name${v}`, x + 27 * u, y + 27 * w, v, 16, "ink");
  }
  let caption = `${map.name[0].toUpperCase()}${map.name.slice(1)}, from ${start}: `;
  caption += step ? `${[start, ...walk.slice(0, step).map((w) => w[2])].join(" ")}. ` : "not yet moved. ";
  if (left === 0) caption += here === start ? "Every line once, and home again." : "Every line once, but not home.";
  else if (freeHere === 0) caption += `Stuck at ${here}, and ${left} ${left === 1 ? "line is" : "lines are"} left.`;
  else caption += `At ${here} ${freeHere} ${freeHere === 1 ? "line is" : "lines are"} still free.`;
  if (hook && !possible) caption += ` Hooking rings in does not help: ${odd.length === 2 ? `the walk must begin at ${odd.join(" or ")}` : `${odd.length} points are odd`}.`;
  return {
    prims,
    caption,
    panels: [
      { label: "lines used", value: `${step} of ${lines.length}` },
      { label: "odd points", value: odd.length ? odd.join(", ") : "none" },
      { label: "the walk is at", value: here },
      { label: "free lines there", value: String(freeHere) },
    ],
  };
}
/* end of plough */
/* end of plough */

function baskets(p) {
  const n = Math.round(num(p.things, 10, 3, 13));
  const top = [30, 99, 500].includes(Number(p.top)) ? Number(p.top) : 99;
  const draw = Math.round(num(p.draw, 1, 1, 40));
  const least = 10;
  let seed = draw * 7919 + n * 104729 + top;
  const next = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
  for (let i = 0; i < 5; i++) next();
  let tags = [];
  if (draw === 1 && n === 10 && top === 99) tags = [99, 98, 96, 93, 87, 79, 66, 53, 37, 12];
  for (let tries = 0; tags.length < n && tries < 5000; tries++) {
    const price = least + Math.floor(next() * (top - least + 1));
    if (!tags.includes(price)) tags.push(price);
  }
  tags.sort((a, b) => b - a);
  const total = tags.reduce((a, b) => a + b, 0);
  const box = new Array(total + 1).fill(0);
  const first = new Array(total + 1).fill(0);
  let pair = null;
  for (let mask = 1; mask < 1 << n; mask++) {
    let cost = 0;
    for (let i = 0; i < n; i++) if (mask & (1 << i)) cost += tags[i];
    if (box[cost] && (!pair || cost < pair.cost)) pair = { cost, a: first[cost], b: mask };
    if (!box[cost]) first[cost] = mask;
    box[cost]++;
  }
  const many = 2 ** n - 1;
  const amounts = n * top - (n * (n - 1)) / 2 - least + 1;
  const sure = many > amounts;
  const fullest = Math.max(...box);
  const list = (mask) => tags.filter((_, i) => mask & (1 << i)).join(" + ");
  let sum = "";
  if (pair) {
    const both = pair.a & pair.b;
    const cost = tags.reduce((s, t, i) => s + (pair.a & ~both & (1 << i) ? t : 0), 0);
    sum = [list(pair.a & ~both), list(pair.b & ~both)].sort((a, b) => a.length - b.length).join(" = ");
    pair.cost = cost;
  }
  const [x0, x1, base] = [36, 552, 340];
  const X = (c) => x0 + ((x1 - x0) * c) / total;
  const unit = Math.min(70, 236 / fullest);
  const prims = [];
  const say = (id, x, y, text, size, state, anchor = "middle") => prims.push({ k: "text", id, x, y, text, size, anchor, state });
  const columns = new Map();
  for (let c = 1; c <= total; c++) {
    if (!box[c]) continue;
    const x = Math.round(X(c));
    if (!columns.has(x) || columns.get(x) < box[c]) columns.set(x, box[c]);
  }
  const wide = Math.max(1.2, Math.min(5, ((x1 - x0) / total) * 0.7));
  for (const [x, h] of columns) prims.push({ k: "path", id: `bar${x}`, points: [[x, base], [x, base - unit * h]], state: h > 1 ? "path" : "ink", width: h > 1 ? wide : 1.2 });
  if (pair) prims.push({ k: "path", id: "pair", points: [[X(pair.cost), base], [X(pair.cost), base - unit * box[pair.cost]]], state: "active", width: wide + 2.5 });
  prims.push({ k: "path", id: "floor", points: [[x0 - 8, base], [x1 + 8, base]], state: "ink", width: 1.6 });
  for (const h of fullest > 3 ? [1, Math.ceil(fullest / 2), fullest] : [1, 2, 3].filter((v) => v <= fullest)) {
    prims.push({ k: "path", id: `level${h}`, points: [[x0 - 8, base - unit * h], [x0 - 2, base - unit * h]], state: "ink", width: 1.4 });
    say(`count${h}`, x0 - 18, base - unit * h, String(h), 13, "ink");
  }
  say("low", x0, base + 20, "0", 13, "ink");
  say("high", x1, base + 20, `${total} euros`, 13, "ink", "end");
  say("axis", (x0 + x1) / 2, base + 42, "what the basket costs", 14, "ink");
  say("tags", 290, 28, tags.join("  "), n > 11 ? 14 : 16, "ink");
  say("found", 290, 56, pair ? sum : "all baskets cost different amounts", sum.length > 52 ? 13 : 15, pair ? "active" : "done");
  return {
    prims,
    caption: sure ? `${many} baskets, but only ${amounts} possible amounts. Two baskets must cost the same, whatever the prices are.` : `${many} baskets and ${amounts} possible amounts. The count decides nothing here. ${pair ? "With these prices two are equal all the same." : "With these prices all are different."}`,
    panels: [
      { label: "baskets", value: String(many) },
      { label: "possible amounts", value: String(amounts) },
      { label: "fullest box", value: String(fullest) },
      { label: "decided by counting?", value: sure ? "yes, always a pair" : "no" },
    ],
  };
}
/* end of baskets */
/* end of baskets */

/* The map of a paper: what stands on what, and what loses its support when one box is taken away. */
function support(p) {
  const maps = {
    pool: {
      claim: 1,
      boxes: [
        [1, 230, 40, 170, "corollary", "25 m by 12.5 m", [2, 3, 4]],
        [2, 210, 140, 170, "theorem", "if ..., then safe", [5, 6, 7, 8]],
        [3, 386, 140, 110, "v = 1.6 m/s", "cited", []],
        [4, 512, 140, 110, "T = 20 s", "cited", []],
        [5, 76, 240, 128, "swims straight", "assumed", []],
        [6, 216, 240, 128, "starts at once", "assumed", []],
        [7, 344, 240, 104, "lemma 1", "said: clear", []],
        [8, 462, 240, 104, "lemma 2", "proved", [9]],
        [9, 462, 340, 124, "Pythagoras", "cited", []],
        [10, 486, 40, 150, "remark", "only said", []],
      ],
    },
    kanpur: {
      claim: 1,
      boxes: [
        [1, 210, 34, 190, "the title", "PRIMES is in P", [2, 3]],
        [2, 120, 116, 150, "theorem 4.1", "never lies", [4, 5]],
        [3, 310, 116, 150, "theorem 5.1", "polynomial", [6]],
        [4, 62, 198, 104, "lemma 2.1", "proved", []],
        [5, 184, 198, 104, "lemma 4.9", "proved", [7, 8]],
        [6, 330, 198, 104, "lemma 4.3", "proved", [9]],
        [7, 90, 280, 104, "lemma 4.7", "proved", [10, 11]],
        [8, 214, 280, 104, "lemma 4.8", "proved", [11]],
        [9, 336, 280, 104, "lemma 3.1", "cited", []],
        [10, 72, 362, 122, "finite fields", "cited", []],
        [11, 214, 362, 142, "lemmas 4.5, 4.6", "proved", []],
        [12, 492, 116, 150, "theorem 5.3", "a better exponent", [13]],
        [13, 492, 238, 130, "lemma 5.2", "cited, deep", []],
      ],
    },
  };
  const which = p.map === "kanpur" ? "kanpur" : "pool";
  const { claim, boxes } = maps[which];
  const out = Math.round(num(p.out, 0, 0, 13));
  const taken = boxes.some((b) => b[0] === out) ? out : 0;
  const fallen = new Set(taken ? [taken] : []);
  for (let round = 0; round < boxes.length; round++) for (const b of boxes) if (b[6].some((k) => fallen.has(k))) fallen.add(b[0]);
  const at = new Map(boxes.map((b) => [b[0], b]));
  const tall = 44;
  const prims = [];
  const say = (id, x, y, text, size, state) => prims.push({ k: "text", id, x, y, text, size, anchor: "middle", state });
  for (const [n, x, y, w, , , below] of boxes) {
    for (const k of below) {
      const [, x0, y0] = at.get(k);
      const aim = x + Math.max(-w * 0.38, Math.min(w * 0.38, (x0 - x) * 0.45));
      const [ax, ay, bx, by] = [x0 + (x - x0) * 0.06, y0 - tall / 2, aim, y + tall / 2 + 2];
      const gone = fallen.has(k);
      const len = Math.hypot(bx - ax, by - ay);
      const [ux, uy] = [(bx - ax) / len, (by - ay) / len];
      const state = gone ? "muted" : "ink";
      prims.push({ k: "path", id: `arrow${k}-${n}`, points: [[ax, ay], [bx, by]], state, width: gone ? 1.2 : 1.8, dash: gone });
      prims.push({ k: "path", id: `tip${k}-${n}`, points: [[bx - 9 * ux + 4 * uy, by - 9 * uy - 4 * ux], [bx, by], [bx - 9 * ux - 4 * uy, by - 9 * uy + 4 * ux]], state, width: 1.8 });
    }
  }
  for (const [n, x, y, w, name, kind, below] of boxes) {
    const state = n === taken ? "active" : fallen.has(n) ? "muted" : below.length ? "path" : "done";
    const [a, b, c, d] = [x - w / 2, x + w / 2, y - tall / 2, y + tall / 2];
    prims.push({ k: "path", id: `box${n}`, points: [[a, c], [b, c], [b, d], [a, d]], closed: true, fill: !fallen.has(n), state, width: n === taken ? 3 : 1.8 });
    say(`name${n}`, x, y - 8, `${n}  ${name}`, 14, fallen.has(n) ? "muted" : "ink");
    say(`kind${n}`, x, y + 10, n === taken ? "taken away" : fallen.has(n) ? "no support" : kind, 13, n === taken ? "active" : fallen.has(n) ? "muted" : "ink");
  }
  const under = new Set([claim]);
  for (let round = 0; round < boxes.length; round++) for (const b of boxes) if (under.has(b[0])) b[6].forEach((k) => under.add(k));
  const ground = boxes.filter((b) => under.has(b[0]) && !b[6].length).length;
  const lost = fallen.size - (taken ? 1 : 0);
  const stands = !fallen.has(claim);
  const name = taken ? at.get(taken)[4] : "";
  return {
    prims,
    caption: !taken
      ? `Every arrow goes from what is used to what uses it. The claim on top stands on ${ground} boxes with no arrow coming in: they are its ground.`
      : `Without "${name}" ${lost === 0 ? "nothing else falls" : lost === 1 ? "one more box loses its support" : `${lost} more boxes lose their support`}. ${stands ? "The claim on top still stands." : "The claim on top has lost its support. That does not make it false."}`,
    panels: [
      { label: "boxes that still stand", value: `${boxes.length - fallen.size} of ${boxes.length}` },
      { label: "stones in the ground", value: String(ground) },
      { label: "claim supported?", value: stands ? "yes" : "no" },
    ],
  };
}
/* end of support */

/* A juggler's row of three digits: each throw as an arc to the beat at which the same ball is thrown again. */
function juggle(p) {
  const digits = ["a", "b", "c"].map((name, i) => Math.round(num(p[name], [5, 3, 1][i], 0, 9)));
  const [n, rounds, last] = [3, 3, 14];
  const [left, step, base] = [38, 36, 268];
  const at = (beat) => left + beat * step;
  const ends = digits.map((d, i) => i + d);
  const places = ends.map((e) => e % n);
  const works = new Set(places).size === n;
  const total = digits.reduce((s, d) => s + d, 0);
  const throws = Array.from({ length: n * rounds }, (_, beat) => ({ beat, d: digits[beat % n] }));
  const come = new Map();
  for (const { beat, d } of throws) come.set(beat + d, (come.get(beat + d) || 0) + 1);
  const clash = new Set([...come].filter(([, many]) => many > 1).map(([beat]) => beat));
  const owner = new Map();
  let balls = 0;
  for (const t of throws) {
    if (!t.d) continue;
    t.ball = owner.has(t.beat) ? owner.get(t.beat) : ++balls;
    owner.set(t.beat + t.d, t.ball);
  }
  const marks = ["path", "active", "done", "compare", "new"];
  const prims = [];
  const say = (id, x, y, text, size, state) => prims.push({ k: "text", id, x, y, text, size, anchor: "middle", state });
  prims.push({ k: "path", id: "line", points: [[at(0) - 14, base], [at(last) + 14, base]], state: "muted", width: 1.4 });
  for (const { beat, d, ball } of throws) {
    if (!d) continue;
    const r = (d * step) / 2;
    const points = [];
    for (let k = 0; k <= 48; k++) {
      const x = at(beat) + r - r * Math.cos((Math.PI * k) / 48);
      if (x <= 566) points.push([x, base - 1.46 * r * Math.sin((Math.PI * k) / 48)]);
    }
    const bad = !works && clash.has(beat + d);
    prims.push({ k: "path", id: `arc${beat}`, points, state: works ? marks[(ball - 1) % 5] : bad ? "warn" : "muted", width: bad || works ? 2.4 : 1.6 });
    if (works && d > 1 && at(beat) + r < 560) say(`ball${beat}`, at(beat) + r, base - 1.46 * r - 9, String(ball), 13, "ink");
  }
  for (let beat = 0; beat <= last; beat++) {
    const bad = clash.has(beat);
    if (bad) {
      for (const turn of [1, -1]) prims.push({ k: "path", id: `cross${beat}${turn}`, points: [[at(beat) - 8, base - 8 * turn], [at(beat) + 8, base + 8 * turn]], state: "warn", width: 3.4 });
    } else prims.push({ k: "dot", id: `beat${beat}`, x: at(beat), y: base, r: 3.5, state: "ink" });
    say(`n${beat}`, at(beat), base + 24, String(beat), 13, "muted");
    if (beat < n * rounds) say(`d${beat}`, at(beat), base + 48, String(digits[beat % n]), 17, "ink");
  }
  say("beats", at(12.5), base + 48, "throws, then on and on", 13, "muted");
  const three = digits.join("");
  let caption = `The throws ${digits.join(", ")} end at the beats ${ends.join(", ")}. On division by 3 the remainders are ${places.join(", ")}: `;
  caption += works ? "all different, so no two balls ever arrive together." : "not all different, so two throws end at the same beat.";
  return {
    prims,
    caption,
    panels: [
      { label: "the row", value: three },
      { label: "average of the digits", value: show(total / n, 2) },
      { label: "result", value: works ? `${total / n} ball${total === n ? "" : "s"}` : "impossible" },
    ],
  };
}
/* end of juggle */

/* A crossed bicycle wheel: one side seen from the front, the crossings of one spoke, and the triangle of its true length. */
function spokes(p) {
  const k = Math.round(num(p.k, 3, 0, 4));
  const r = num(p.r, 29, 15, 60);
  const w = num(p.w, 35, 0, 60);
  const [R, holes, place] = [301, 16, 22.5];
  const [cx, cy, scale] = [196, 204, 0.6];
  const at = (radius, turn) => {
    const a = (turn * Math.PI) / 180;
    return [cx + scale * radius * Math.sin(a), cy - scale * radius * Math.cos(a)];
  };
  const turned = k * place;
  const d = Math.sqrt(R * R + r * r - 2 * R * r * Math.cos((turned * Math.PI) / 180));
  const long = Math.sqrt(d * d + w * w);
  const ring = (radius) => Array.from({ length: 97 }, (_, i) => at(radius, i * 3.75));
  const meet = ([a, b], [c, e]) => {
    const [ux, uy, vx, vy] = [b[0] - a[0], b[1] - a[1], e[0] - c[0], e[1] - c[1]];
    const det = ux * vy - uy * vx;
    if (Math.abs(det) < 1e-9) return null;
    const s = ((c[0] - a[0]) * vy - (c[1] - a[1]) * vx) / det;
    const t = ((c[0] - a[0]) * uy - (c[1] - a[1]) * ux) / det;
    return s > 0 && s < 1 && t > 0 && t < 1 ? [a[0] + s * ux, a[1] + s * uy] : null;
  };
  const prims = [];
  const say = (id, x, y, text, size, state) => prims.push({ k: "text", id, x, y, text, size, anchor: "middle", state });
  prims.push({ k: "path", id: "rim", points: ring(R), state: "ink", width: 2.6 });
  prims.push({ k: "path", id: "hub", points: ring(r), state: "ink", width: 1.8 });
  const mine = [at(r, 0), at(R, turned)];
  const dots = [];
  for (let j = 1; j < holes; j += 2) {
    const other = [at(r, j * place), at(R, (j - k) * place)];
    const point = meet(mine, other);
    if (point) dots.push(point);
    prims.push({ k: "path", id: `back${j}`, points: other, state: point ? "active" : "muted", width: point ? 2 : 1.3 });
  }
  prims.push({ k: "path", id: "mine", points: mine, state: "path", width: 4 });
  dots.forEach(([x, y], i) => prims.push({ k: "dot", id: `cross${i}`, x, y, r: 5.5, state: "warn" }));
  prims.push({ k: "dot", id: "middle", x: cx, y: cy, r: 2.5, state: "ink" });
  const [x0, y1, tall] = [462, 352, 0.82];
  const [top, side] = [y1 - d * tall, x0 + w * tall];
  prims.push({ k: "path", id: "plane", points: [[x0, top - 16], [x0, y1 + 14]], state: "muted", width: 1.2 });
  prims.push({ k: "path", id: "flat", points: [[x0, top], [x0, y1]], state: "path", width: 2.4 });
  prims.push({ k: "path", id: "across", points: [[x0, y1], [side, y1]], state: "compare", width: 2.6 });
  prims.push({ k: "path", id: "true", points: [[side, y1], [x0, top]], state: "done", width: 3.6 });
  say("dname", x0 - 14, (top + y1) / 2, "d", 17, "path");
  if (w > 8) say("wname", (x0 + side) / 2, y1 + 22, "w", 16, "compare");
  say("lname", (x0 + side) / 2 + 17, (top + y1) / 2, "L", 17, "done");
  say("front", cx, 402 - 4, "from the front", 13, "muted");
  let caption = `Turned by ${k} place${k === 1 ? "" : "s"} of 22.5 degrees, that is ${show(turned, 1)} degrees. The strong spoke crosses ${dots.length} other${dots.length === 1 ? "" : "s"} of its side. `;
  if (!w) caption += "With w = 0 the hub is flat, and the spoke is as long as it looks.";
  else if (!k) caption += "No turn: from the front it has the length R − r.";
  else if (Math.cos((turned * Math.PI) / 180) < r / R) caption += "It no longer starts outwards from its hole.";
  else caption += `The step to the side makes it ${show(long - d, 1)} millimetres longer.`;
  return {
    prims,
    caption,
    panels: [
      { label: "crossings", value: String(dots.length) },
      { label: "seen from the front, d", value: `${show(d, 1)} mm` },
      { label: "true length, L", value: `${show(long, 1)} mm` },
    ],
  };
}
/* end of spokes */

/* The series of q^n / n^p, added up in blocks of 1, 2, 4, 8, ... terms. */
function doubling(p) {
  const power = Math.round(num(p.power, 1, 0, 2.5) * 10) / 10;
  const q = Math.round(num(p.q, 1, 0.95, 1.01) * 100) / 100;
  const n = Math.round(num(p.n, 8, 2, 12));
  const blocks = [];
  for (let k = 0; k < n; k++) {
    let s = 0;
    for (let m = 2 ** k; m < 2 ** (k + 1); m++) s += Math.pow(q, m) * Math.pow(m, -power);
    blocks.push(s);
  }
  const top = Math.max(...blocks);
  const X = (k) => -8 + 1.4 * k;
  const Y = (v) => -5.2 + (10.4 * v) / top;
  const word = (v) => (v >= 1e6 ? "over a million" : v >= 100 ? String(Math.round(v)) : v >= 0.01 ? show(v, 2) : "≈0");
  const prims = [segment("floor", -8.8, -5.2, 9, -5.2, "muted", { width: 1.5 })];
  blocks.forEach((v, k) => {
    const x = X(k);
    const y = Y(v);
    const last = k === n - 1;
    prims.push({ k: "path", id: `b${k}`, state: last ? "active" : "compare", fill: true, width: 1.5, closed: true, points: [[sx(x - 0.55), sy(-5.2)], [sx(x - 0.55), sy(y)], [sx(x + 0.55), sy(y)], [sx(x + 0.55), sy(-5.2)]] });
    prims.push({ k: "text", id: `n${k}`, x: sx(x), y: sy(-5.75), text: String(k), size: 13, variant: "mono", state: "muted" });
    if (v < 1e5) prims.push({ k: "text", id: `v${k}`, x: sx(x), y: sy(y + 0.45), text: word(v), size: 12, variant: "mono", state: last ? "active" : "compare" });
  });
  prims.push({ k: "text", id: "foot", x: sx(0), y: sy(-6.5), text: "number of the block", size: 13, state: "muted" });
  const factor = blocks[n - 1] / blocks[n - 2];
  const long = 2 ** (1 - power);
  let line;
  if (q > 1) line = "Every step multiplies by a little more than 1. In the end that beats every power of n: the terms grow, and there is no sum.";
  else if (q < 1) line = factor > 1 ? "The blocks still grow. But every step multiplies by a little less than 1. Add more blocks." : "In the end the factor below 1 wins against every power of n. There is a sum.";
  else if (power > 1) line = `Each block is about ${show(long, 2)} times the one before. That is a geometric series, and there is a sum.`;
  else if (power === 1) line = "Every block brings about the same, 0.69. This is the border, and there is no sum.";
  else line = `Each block is about ${show(long, 2)} times the one before. The blocks grow, and there is no sum.`;
  return {
    prims,
    caption: line,
    panels: [{ label: "last block divided by the one before", value: factor < 0.001 ? "≈0" : factor > 100 ? "over 100" : show(factor, 3), state: "active" }, { label: `sum of all ${2 ** n - 1} terms`, value: word(blocks.reduce((a, b) => a + b, 0)), state: "compare" }, { label: "has a sum?", value: q < 1 || (q === 1 && power > 1) ? "yes" : "no", state: "warn" }],
  };
}
/* end of doubling */

/* A function, the first terms of its power series, and the stretch in which the series converges. */
const alternate = (k) => (k % 2 ? -1 : 1);
const POWERS = {
  geo: { label: "1/(1 − x)", f: (x) => (x === 1 ? NaN : 1 / (1 - x)), c: () => 1, r: 1, lo: -3, hi: 6, why: "The function runs away at 1." },
  hill: { label: "1/(1 + x²)", f: (x) => 1 / (1 + x * x), c: (k) => (k % 2 ? 0 : alternate(k / 2)), r: 1, lo: -1, hi: 2, why: "On the line you see no reason. The bad places are i and −i." },
  half: { label: "1/(2 − x)", f: (x) => (x === 2 ? NaN : 1 / (2 - x)), c: (k) => 0.5 ** (k + 1), r: 2, lo: -1.5, hi: 3, why: "The function runs away at 2." },
  log: { label: "ln(1 + x)", f: (x) => (x > -1 ? Math.log(1 + x) : NaN), c: (k) => (k ? -alternate(k) / k : 0), r: 1, lo: -3, hi: 3, why: "The function falls away at −1, and that stops the series on both sides." },
  root: { label: "√(1 + x)", f: (x) => (x >= -1 ? Math.sqrt(1 + x) : NaN), c: (k) => { let v = 1; for (let j = 0; j < k; j++) v *= (0.5 - j) / (j + 1); return v; }, r: 1, lo: -1, hi: 3, why: "The root begins at −1 with a vertical tangent, and that stops the series on both sides." },
  exp: { label: "e to the power x", f: (x) => Math.exp(x), c: (k) => { let v = 1; for (let j = 1; j <= k; j++) v /= j; return v; }, r: Infinity, lo: -2, hi: 10, why: "" },
};
function reach(p) {
  const one = POWERS[p.which] || POWERS.geo;
  const n = Math.round(num(p.n, 4, 1, 40));
  const x = Math.round(num(p.x, 0.5, -2.8, 2.8) * 20) / 20;
  const list = Array.from({ length: n }, (_, k) => one.c(k));
  const sum = (v) => list.reduceRight((s, c) => s * v + c, 0);
  const wide = 3;
  const tall = 12 / (one.hi - one.lo);
  const Y = (v) => -6 + (v - one.lo) * tall;
  const prims = [];
  const r = Math.min(one.r, 3);
  prims.push({ k: "path", id: "stretch", state: "active", fill: true, width: 0.5, closed: true, points: [[sx(-r * wide), sy(-6)], [sx(-r * wide), sy(6)], [sx(r * wide), sy(6)], [sx(r * wide), sy(-6)]] });
  prims.push(segment("xline", -9.4, Y(0), 9.4, Y(0), "muted", { width: 1.5 }), segment("yline", 0, -6, 0, 6.4, "muted", { width: 1.5 }));
  for (let k = -3; k <= 3; k++) {
    if (k) prims.push(segment(`t${k}`, k * wide, Y(0) - 0.12, k * wide, Y(0) + 0.12, "muted"), { k: "text", id: `x${k}`, x: sx(k * wide), y: sy(Y(0)) + 15, text: show(k), size: 12, variant: "mono", state: "muted" });
  }
  const step = one.hi - one.lo > 6 ? 2 : 1;
  for (let v = Math.ceil(one.lo / step) * step; v <= one.hi; v += step) {
    if (v) prims.push(segment(`u${v}`, -0.12, Y(v), 0.12, Y(v), "muted"), { k: "text", id: `y${v}`, x: sx(0) - 9, y: sy(Y(v)), text: show(v), size: 12, variant: "mono", state: "muted", anchor: "end" });
  }
  const inside = (g) => (u) => { const y = Y(g(u / wide)); return Number.isFinite(y) ? Math.max(-7.5, Math.min(7.5, y)) : NaN; };
  prims.push(...curve("f", inside(one.f), "compare", { width: 4, from: -9, to: 9 }), ...curve("s", inside(sum), "new", { width: 2.5, from: -9, to: 9 }));
  const truth = one.f(x);
  const here = sum(x);
  prims.push(segment("probe", x * wide, -6, x * wide, 6, "warn", { dashed: true, width: 1.5 }));
  if (Number.isFinite(truth) && Math.abs(Y(truth)) < 7) prims.push({ k: "dot", id: "true", x: sx(x * wide), y: sy(Y(truth)), r: 6, state: "compare" });
  if (Math.abs(Y(here)) < 7) prims.push({ k: "dot", id: "sum", x: sx(x * wide), y: sy(Y(here)), r: 5, state: "new" });
  const word = (v) => (!Number.isFinite(v) ? "no value" : Math.abs(v) >= 1e6 ? "over a million" : Math.abs(v) >= 1000 ? String(Math.round(v)) : show(v, 4));
  let line;
  const gap = Math.abs(here - truth);
  if (one.r === Infinity) line = gap < 0.0005 ? "This series converges for every x. At your x the terms are already enough." : "This series converges for every x. Far out it only needs more terms.";
  else if (Math.abs(x) > one.r) line = `Your x is outside the stretch. More terms make it worse. ${one.why}`;
  else if (Math.abs(x) === one.r) line = `Your x is one of the two ends. Here each series must be tested by itself. ${one.why}`;
  else if (gap < 0.0005) line = "Inside the stretch, and the terms are already enough here.";
  else line = Math.abs(x) > 0.8 * one.r ? "Inside, but close to an end. It converges here, only slowly." : "Inside the stretch. More terms bring the sum closer.";
  return {
    prims,
    caption: line,
    panels: [{ label: `sum of ${n} terms at x = ${show(x)}`, value: word(here), state: "new" }, { label: "the function there", value: word(truth), state: "compare" }, { label: "radius of convergence", value: one.r === Infinity ? "no border" : show(one.r), state: "active" }],
  };
}
/* end of reach */

/* A curve and its Taylor polynomial at a place that can be moved, and the stretch in which the two stay close. */
const falling = (first, next) => (a, n) => { const c = [first(a)]; for (let k = 1; k <= n; k++) c.push(next(c, k, a)); return c; };
const factorial = (k) => { let v = 1; for (let j = 2; j <= k; j++) v *= j; return v; };
const TOUCHED = {
  sin: { label: "sin x", f: Math.sin, c: (a, n) => Array.from({ length: n + 1 }, (_, k) => [Math.sin(a), Math.cos(a), -Math.sin(a), -Math.cos(a)][k % 4] / factorial(k)), lo: -2, hi: 2, far: Infinity },
  exp: { label: "e to the power x", f: Math.exp, c: (a, n) => Array.from({ length: n + 1 }, (_, k) => Math.exp(a) / factorial(k)), lo: -2, hi: 10, far: Infinity },
  hill: { label: "1/(1 + x²)", f: (x) => 1 / (1 + x * x), c: falling((a) => 1 / (1 + a * a), (c, k, a) => -(2 * a * c[k - 1] + (k > 1 ? c[k - 2] : 0)) / (1 + a * a)), lo: -0.6, hi: 1.6, far: (a) => Math.hypot(a, 1) },
  log: { label: "ln(4 + x)", f: (x) => Math.log(4 + x), c: falling((a) => Math.log(4 + a), (c, k, a) => (k % 2 ? 1 : -1) / (k * (4 + a) ** k)), lo: -1, hi: 3, far: (a) => 4 + a },
  root: { label: "√(4 + x)", f: (x) => Math.sqrt(4 + x), c: falling((a) => Math.sqrt(4 + a), (c, k, a) => (c[k - 1] * (1.5 - k)) / (k * (4 + a))), lo: -0.5, hi: 3.5, far: (a) => 4 + a },
  cubic: { label: "x³/4 − x", f: (x) => x ** 3 / 4 - x, c: (a, n) => [a ** 3 / 4 - a, 0.75 * a * a - 1, 0.75 * a, 0.25, 0, 0, 0, 0, 0].slice(0, n + 1), lo: -4, hi: 4, far: Infinity, whole: 3 },
};
function hug(p) {
  const one = TOUCHED[p.which] || TOUCHED.sin;
  const n = Math.round(num(p.n, 2, 0, 8));
  const a = Math.round(num(p.a, 0.5, -2.5, 2.5) * 20) / 20;
  const list = one.c(a, n);
  const poly = (x) => list.reduceRight((s, c) => s * (x - a) + c, 0);
  const close = (x) => Math.abs(poly(x) - one.f(x)) <= 0.1;
  const walk = (d) => { let x = a; while (Math.abs(x + d) <= 3.0001 && close(x + d)) x += d; return x; };
  const left = walk(-0.01);
  const right = walk(0.01);
  const wide = 3;
  const tall = 12 / (one.hi - one.lo);
  const Y = (v) => -6 + (v - one.lo) * tall;
  const prims = [];
  prims.push({ k: "path", id: "stretch", state: "active", fill: true, width: 0.5, closed: true, points: [[sx(left * wide), sy(-6)], [sx(left * wide), sy(6)], [sx(right * wide), sy(6)], [sx(right * wide), sy(-6)]] });
  prims.push(segment("xline", -9.4, Y(0), 9.4, Y(0), "muted", { width: 1.5 }), segment("yline", 0, -6, 0, 6.4, "muted", { width: 1.5 }));
  for (let k = -3; k <= 3; k++) {
    if (k) prims.push(segment(`t${k}`, k * wide, Y(0) - 0.12, k * wide, Y(0) + 0.12, "muted"), { k: "text", id: `x${k}`, x: sx(k * wide), y: sy(Y(0)) + 15, text: show(k), size: 12, variant: "mono", state: "muted" });
  }
  const step = one.hi - one.lo > 6 ? 2 : 1;
  for (let v = Math.ceil(one.lo / step) * step; v <= one.hi; v += step) {
    if (v) prims.push(segment(`u${v}`, -0.12, Y(v), 0.12, Y(v), "muted"), { k: "text", id: `y${v}`, x: sx(0) - 9, y: sy(Y(v)), text: show(v), size: 12, variant: "mono", state: "muted", anchor: "end" });
  }
  const inside = (g) => (u) => { const y = Y(g(u / wide)); return Number.isFinite(y) ? Math.max(-7.5, Math.min(7.5, y)) : NaN; };
  prims.push(...curve("f", inside(one.f), "compare", { width: 4, from: -9, to: 9 }), ...curve("p", inside(poly), "new", { width: 2.5, from: -9, to: 9 }));
  prims.push({ k: "dot", id: "place", x: sx(a * wide), y: sy(Y(one.f(a))), r: 6, state: "ink" });
  const last = list[n];
  const border = typeof one.far === "function" ? one.far(a) : Infinity;
  let line;
  if (one.whole && n >= one.whole) line = "From order 3 on the polynomial is the function itself.";
  else if (n && Math.abs(last) < 1e-12) line = `The term of order ${n} is 0 at this place. It adds nothing.`;
  else if (left <= -2.99 && right >= 2.99) line = "The two stay together over the whole picture.";
  else if (n < 2) line = n ? "Order 1: the tangent. It knows the height and the slope." : "Order 0: it knows the height and nothing else.";
  else if (border < 2.5 && n >= 5) line = `Beyond a distance of ${show(border)} no order will ever help. ${p.which === "hill" ? "The bad places are i and −i." : "The curve begins at −4."}`;
  else line = n === 2 ? "Order 2: it bends as the curve bends." : "A higher order hugs the curve longer, and then it leaves it faster.";
  return {
    prims,
    caption: line,
    panels: [{ label: "closer than 0.1 from", value: `${show(left)} to ${show(right)}`, state: "active" }, { label: `number before the power ${n}`, value: Math.abs(last) < 1e-12 ? "0" : Math.abs(last) < 0.0001 ? "under 0.0001" : show(last, 4), state: "new" }],
  };
}
/* end of hug */

/* Heap: the round hill exp(-(x² + y²)) is added up in slices or in rings. */
function heap(p) {
  const round = p.cut === "rings";
  const share = num(p.place, 40, 0, 100) / 100;
  const hill = (x, y) => Math.exp(-x * x - y * y);
  const unit = 2.6;
  const at = (x, y, z) => [sx(x * unit + (round ? 0 : y * 0.85)), sy(-1.6 + y * 0.95 + z * 7.2)];
  const prims = [];
  const wave = (y, reach = 2.7) => Array.from({ length: 73 }, (_, i) => -reach + (2 * reach * i) / 72).map((x) => at(x, y, hill(x, y)));
  const ring = (r, z, from = 0, to = 2 * Math.PI) => Array.from({ length: 61 }, (_, i) => from + ((to - from) * i) / 60).map((t) => at(r * Math.cos(t), r * Math.sin(t), z));
  const root = Math.sqrt(Math.PI);
  let size;
  let sofar;
  let caption;
  if (round) {
    const r = 2.7 * share;
    const n = 9;
    for (let i = n; i > 0; i--) {
      const q = (2.7 * i) / n;
      prims.push({ k: "path", id: `r${i}`, points: ring(q, hill(q, 0)), closed: true, state: q <= r ? "done" : "path", width: 1.4 });
    }
    const top = hill(r, 0);
    prims.push({ k: "path", id: "wall", points: [...ring(r, 0, Math.PI, 2 * Math.PI), ...ring(r, top, Math.PI, 2 * Math.PI).reverse()], closed: true, fill: true, state: "active", width: 2 });
    prims.push({ k: "path", id: "rim", points: ring(r, top), closed: true, state: "active", width: 3 });
    size = 2 * Math.PI * r * top;
    sofar = Math.PI * (1 - Math.exp(-r * r));
    caption = `The ring at r = ${show(r, 2)} is ${show(2 * Math.PI * r, 2)} long and ${show(top, 3)} high. Everything inside it is ${show((100 * sofar) / Math.PI, 1)} per cent of the hill.`;
  } else {
    const y = -2.7 + 5.4 * share;
    const n = 9;
    const list = [];
    for (let i = n; i >= -n; i--) list.push({ q: (2.7 * i) / n, hot: false });
    list.push({ q: y, hot: true });
    list.sort((a, b) => b.q - a.q);
    list.forEach((one, i) => {
      const pts = wave(one.q);
      if (one.hot) prims.push({ k: "path", id: "slice", points: pts, closed: true, fill: true, state: "active", width: 3 });
      else prims.push({ k: "path", id: `s${i}`, points: pts, state: one.q <= y ? "done" : "path", width: 1.4 });
    });
    size = root * Math.exp(-y * y);
    let sum = 0;
    const m = 600;
    for (let i = 0; i < m; i++) sum += Math.exp(-((-6 + ((y + 6) * (i + 0.5)) / m) ** 2));
    sofar = (root * sum * (y + 6)) / m;
    caption = `The slice at y = ${show(y, 2)} has the shape of the middle one, ${show(Math.exp(-y * y), 3)} times as high. In front of it lie ${show((100 * sofar) / Math.PI, 1)} per cent of the hill.`;
  }
  prims.push({ k: "text", id: "t", x: sx(0), y: sy(-6.1), text: round ? "rings, from the middle outwards" : "slices, from the front to the back", size: 15, state: "path" });
  return {
    prims,
    caption,
    panels: [
      { label: round ? "ring: 2πr times height" : "area of this slice", value: show(size, 3) },
      { label: "volume so far", value: show(sofar, 4) },
      { label: "root of the volume so far", value: show(Math.sqrt(sofar), 4) },
    ],
  };
}
/* end of heap */

/* Dice: all 36 throws of two dice, two events, and what "or", "and", "not" pick out of them. */
const THROWS = {
  seven: ["the sum is 7", (i, j) => i + j === 7],
  high: ["the sum is 11 or more", (i, j) => i + j >= 11],
  six: ["at least one six", (i, j) => i === 6 || j === 6],
  same: ["both show the same", (i, j) => i === j],
  even: ["the blue die is even", (i) => i % 2 === 0],
  more: ["blue shows more than red", (i, j) => i > j],
  low: ["both show 1, 2 or 3", (i, j) => i < 4 && j < 4],
};
const PICKS = {
  or: ["A or B", (a, b) => a || b],
  and: ["A and B", (a, b) => a && b],
  not: ["not A", (a) => !a],
  only: ["A, but not B", (a, b) => a && !b],
};

function dice(p) {
  const [nameA, inA] = THROWS[p.a] ?? THROWS.seven;
  const [nameB, inB] = THROWS[p.b] ?? THROWS.six;
  const [word, pick] = PICKS[p.pick] ?? PICKS.or;
  const prims = [];
  const size = 46;
  const x0 = 152;
  const y0 = 32;
  const count = { a: 0, b: 0, both: 0, pick: 0 };
  for (let i = 1; i <= 6; i++) {
    for (let j = 1; j <= 6; j++) {
      const a = inA(i, j);
      const b = inB(i, j);
      const hot = pick(a, b);
      count.a += a;
      count.b += b;
      count.both += a && b;
      count.pick += hot;
      const x = x0 + (i - 1) * size;
      const y = y0 + (6 - j) * size;
      const at = (d) => [[x + d, y + d], [x + size - d, y + d], [x + size - d, y + size - d], [x + d, y + size - d]];
      prims.push({ k: "path", id: `c${i}${j}`, points: at(2), closed: true, fill: hot, state: hot ? "active" : "path", width: hot ? 2.5 : 1, opacity: hot ? 1 : 0.35 });
      if (a) prims.push({ k: "dot", id: `a${i}${j}`, x: x + 11, y: y + 11, r: 4, state: "done" });
      if (b) prims.push({ k: "dot", id: `b${i}${j}`, x: x + size - 11, y: y + 11, r: 4, state: "compare" });
      prims.push({ k: "text", id: `t${i}${j}`, x: x + size / 2, y: y + size / 2 + 6, text: `${i}, ${j}`, size: 13, state: hot ? "active" : "path" });
    }
  }
  for (let k = 1; k <= 6; k++) {
    prims.push({ k: "text", id: `x${k}`, x: x0 + (k - 0.5) * size, y: y0 + 6 * size + 14, text: String(k), size: 13, state: "path" });
    prims.push({ k: "text", id: `y${k}`, x: x0 - 12, y: y0 + (6.5 - k) * size, text: String(k), size: 13, state: "path" });
  }
  prims.push({ k: "text", id: "xn", x: x0 + 3 * size, y: y0 + 6 * size + 34, text: "blue die", size: 14, state: "path" });
  prims.push({ k: "text", id: "yn", x: x0 - 26, y: y0 + 3 * size, text: "red die", size: 14, state: "path", anchor: "end" });
  prims.push({ k: "dot", id: "ka", x: x0 + 6 * size + 22, y: y0 + 20, r: 5, state: "done" });
  prims.push({ k: "text", id: "kat", x: x0 + 6 * size + 34, y: y0 + 20, text: "in A", size: 14, state: "done", anchor: "start" });
  prims.push({ k: "dot", id: "kb", x: x0 + 6 * size + 22, y: y0 + 46, r: 5, state: "compare" });
  prims.push({ k: "text", id: "kbt", x: x0 + 6 * size + 34, y: y0 + 46, text: "in B", size: 14, state: "compare", anchor: "start" });
  const story = {
    or: `${count.a} + ${count.b} − ${count.both} = ${count.pick}. ${count.both === 0 ? "They have no throw in common, so nothing is counted twice." : count.both === 1 ? "One common throw would be counted twice." : `${count.both} common throws would be counted twice.`}`,
    and: `${count.both === 1 ? "1 throw lies" : `${count.both} throws lie`} in both.${count.both === 0 ? " The two events exclude each other." : count.both === count.a ? " Whenever A happens, B happens too." : count.both * 36 === count.a * count.b ? " That is just the product of the two chances." : " That is not the product of the two chances."}`,
    not: `36 − ${count.a} = ${count.pick} throws are left.`,
    only: `${count.a} − ${count.both} = ${count.pick}.`,
  };
  return {
    prims,
    caption: `A: ${nameA}, ${count.a} of 36. B: ${nameB}, ${count.b} of 36. ${word[0].toUpperCase()}${word.slice(1)}: ${story[p.pick] ?? story.or}`,
    panels: [
      { label: `P(${word})`, value: `${count.pick}/36 = ${show(count.pick / 36, 3)}` },
      { label: "P(A) + P(B)", value: show((count.a + count.b) / 36, 3) },
      { label: "P(A) times P(B)", value: show((count.a * count.b) / 1296, 3) },
    ],
  };
}
/* end of dice */

/* News: what a positive and a negative test do to the odds, on a ruler where equal steps are equal factors. */
const oddsWords = (odds) => {
  const round = (v) => (v < 10 ? show(v, 1) : v < 1000 ? show(v, 0) : (Math.round(v / 10) * 10).toLocaleString("en-US"));
  return odds >= 1 ? `${round(odds)} : 1` : `1 : ${round(1 / odds)}`;
};
const oddsShare = (odds) => {
  const v = (100 * odds) / (1 + odds);
  return `${v >= 99.9 || v < 0.1 ? show(v, 3) : show(v, 1)} %`;
};

function news(p) {
  const base = num(p.base, 1, 0.1, 50) / 100;
  const hit = num(p.hit, 90, 50, 99) / 100;
  const wrong = num(p.wrong, 1, 0.1, 20) / 100;
  const before = base / (1 - base);
  const up = hit / wrong;
  const down = (1 - hit) / (1 - wrong);
  const X = (odds) => 58 + (Math.min(4, Math.max(-5.2, Math.log10(odds))) + 5.2) * 50.5;
  const y = 176;
  const prims = [{ k: "path", id: "ruler", points: [[58, y], [523, y]], state: "path", width: 2 }];
  const names = { "-4": ["1 : 10,000", "0.01 %"], "-2": ["1 : 100", "1 %"], 0: ["1 : 1", "50 %"], 2: ["100 : 1", "99 %"], 4: ["10,000 : 1", "99.99 %"] };
  for (let k = -5; k <= 4; k++) {
    const x = X(10 ** k);
    prims.push({ k: "path", id: `t${k}`, points: [[x, y - (k % 2 ? 4 : 8)], [x, y + (k % 2 ? 4 : 8)]], state: "path", width: 1.5 });
    if (names[k]) {
      prims.push({ k: "text", id: `n${k}`, x: x - (k === 4 ? 14 : 0), y: y + 24, text: names[k][0], size: 13, state: "path" });
      prims.push({ k: "text", id: `m${k}`, x: x - (k === 4 ? 14 : 0), y: y + 42, text: names[k][1], size: 13, state: "muted" });
    }
  }
  const arrow = (id, from, to, h, state, words) => {
    const a = X(from);
    const b = X(to);
    const s = Math.sign(b - a) || 1;
    prims.push({ k: "path", id: `${id}l`, points: [[a, h], [b - 7 * s, h]], state, width: 4 });
    prims.push({ k: "path", id: `${id}h`, points: [[b, h], [b - 12 * s, h - 8], [b - 12 * s, h + 8]], closed: true, fill: true, state, width: 2 });
    prims.push({ k: "path", id: `${id}d`, points: [[b, h], [b, y]], state, width: 1.5, dashed: true });
    prims.push({ k: "text", id: `${id}t`, x: a + 9 * s, y: h - 18, text: words, size: 14, state, anchor: s > 0 ? "start" : "end" });
  };
  arrow("u", before, before * up, 118, "active", `positive: times ${show(up, up < 10 ? 1 : 0)}`);
  arrow("w", before, before * down, 62, "done", `negative: times ${show(down, 3)}`);
  prims.push({ k: "path", id: "bd", points: [[X(before), 62], [X(before), y]], state: "path", width: 1.5, dashed: true });
  prims.push({ k: "dot", id: "b", x: X(before), y, r: 7, state: "path" });
  const share = (before * up) / (1 + before * up);
  const left = 58;
  const wide = 465;
  const box = (id, x0, x1, state) => prims.push({ k: "path", id, points: [[x0, 290], [x1, 290], [x1, 322], [x0, 322]], closed: true, fill: true, state, width: 2 });
  box("g", left, left + share * wide, "warn");
  box("c", left + share * wide, left + wide, "compare");
  prims.push({ k: "text", id: "s", x: left, y: 272, text: "all who test positive", size: 14, state: "path", anchor: "start" });
  prims.push({ k: "text", id: "sg", x: left, y: 342, text: `guilty ${show(100 * share, 1)} %`, size: 14, state: "warn", anchor: "start" });
  prims.push({ k: "text", id: "sc", x: left + wide, y: 342, text: `clean ${show(100 - 100 * share, 1)} %`, size: 14, state: "compare", anchor: "end" });
  const people = 100000;
  const good = people * base * hit;
  const bad = people * (1 - base) * wrong;
  const n = (v) => Math.round(v).toLocaleString("en-US");
  return {
    prims,
    caption: `Of 100,000 people ${n(people * base)} are guilty and ${n(good)} of them are found. ${n(bad)} clean ones are accused as well. So ${n(good)} of ${n(good + bad)} accused are guilty.`,
    panels: [
      { label: "before", value: `${oddsWords(before)}, ${oddsShare(before)}` },
      { label: "after a positive test", value: `${oddsWords(before * up)}, ${oddsShare(before * up)}` },
      { label: "after a negative test", value: `${oddsWords(before * down)}, ${oddsShare(before * down)}` },
    ],
  };
}
/* end of news */

/* Counts: how many of n say yes, and the Poisson distribution with the same average as dots. */
function counts(p) {
  const n = Math.round(num(p.n, 10, 1, 60));
  const q = num(p.p, 0.8, 0.01, 0.99);
  const from = Math.round(num(p.k, 9, 0, 30));
  const mean = n * q;
  const some = [(1 - q) ** n];
  const rare = [Math.exp(-mean)];
  const top = Math.max(12, Math.ceil(mean + 4.5 * Math.sqrt(mean * (1 - q)) + 2), Math.min(from + 1, 31));
  for (let k = 0; k < top; k++) {
    some.push(k < n ? (some[k] * (n - k) * q) / ((k + 1) * (1 - q)) : 0);
    rare.push((rare[k] * mean) / (k + 1));
  }
  const step = 500 / (top + 1);
  const X = (k) => 40 + (k + 0.5) * step;
  const high = 270 / Math.max(...some, ...rare);
  const y = 330;
  const prims = [];
  some.forEach((w, k) => {
    const h = w * high;
    const d = step * 0.4;
    if (h > 0.4) prims.push({ k: "path", id: `b${k}`, points: [[X(k) - d, y], [X(k) - d, y - h], [X(k) + d, y - h], [X(k) + d, y]], closed: true, fill: k >= from, state: k >= from ? "active" : "path", width: 2 });
  });
  prims.push({ k: "path", id: "base", points: [[40, y], [540, y]], state: "path", width: 2 });
  rare.forEach((w, k) => prims.push({ k: "dot", id: `r${k}`, x: X(k), y: y - w * high, r: 4, state: "compare" }));
  const every = top > 40 ? 10 : top > 20 ? 5 : top > 14 ? 2 : 1;
  for (let k = 0; k <= top; k += every) prims.push({ k: "text", id: `x${k}`, x: X(k), y: y + 16, text: String(k), size: 13, state: "path" });
  prims.push({ k: "path", id: "cut", points: [[X(from) - step / 2, 44], [X(from) - step / 2, y]], state: "active", width: 2, dashed: true });
  const right = X(from) < 380;
  prims.push({ k: "text", id: "cutt", x: X(from) - step / 2 + (right ? 8 : -8), y: 50, text: `${from} or more`, size: 14, state: "active", anchor: right ? "start" : "end" });
  prims.push({ k: "text", id: "xn", x: 290, y: y + 38, text: "how many say yes", size: 14, state: "path" });
  prims.push({ k: "dot", id: "kd", x: 48, y: 22, r: 5, state: "compare" });
  prims.push({ k: "text", id: "kt", x: 60, y: 22, text: "Poisson with the same average", size: 14, state: "compare", anchor: "start" });
  const below = (list) => list.slice(0, from).reduce((a, b) => a + b, 0);
  const tail = Math.max(0, 1 - below(some));
  const other = Math.max(0, 1 - below(rare));
  const best = some.indexOf(Math.max(...some));
  return {
    prims,
    caption: `${n} ${n === 1 ? "try" : "tries"} with the chance ${show(q, 2)} each. The average is ${show(mean, 2)}. In ${show(100 * tail, 1)} of 100 cases there are ${from} or more. With the Poisson distribution it would be ${show(100 * other, 1)}.`,
    panels: [
      { label: `P(X ≥ ${from})`, value: show(tail, 4) },
      { label: "Poisson", value: show(other, 4) },
      { label: "most likely number", value: `${best}, with ${show(some[best], 3)}` },
    ],
  };
}
/* end of counts */

/* Seats: the average income of a bus with 8 seats for each number of tickets, and the income of the average day as dots. */
function seats(p) {
  const q = num(p.p, 0.8, 0.7, 0.99);
  const taxi = num(p.c, 70, 30, 300);
  const some = [];
  const plan = [];
  for (let n = 8; n <= 18; n++) {
    let weight = (1 - q) ** n;
    let extra = 0;
    for (let k = 0; k <= n; k++) {
      if (k > 8) extra += weight * (k - 8);
      weight = k < n ? (weight * (n - k) * q) / ((k + 1) * (1 - q)) : 0;
    }
    some.push(20 * n - taxi * extra);
    plan.push(20 * n - taxi * Math.max(0, n * q - 8));
  }
  const best = some.indexOf(Math.max(...some));
  const naive = plan.indexOf(Math.max(...plan));
  const X = (i) => 78 + (i + 0.5) * 42;
  const Y = (v) => 330 - v * 1.12;
  const prims = [];
  for (let v = 0; v <= 240; v += 40) {
    prims.push({ k: "path", id: `g${v}`, points: [[74, Y(v)], [540, Y(v)]], state: v ? "muted" : "path", width: v ? 1 : 2, opacity: v ? 0.4 : 1 });
    prims.push({ k: "text", id: `y${v}`, x: 66, y: Y(v), text: String(v), size: 13, state: "path", anchor: "end" });
  }
  some.forEach((v, i) => {
    if (v > 1) prims.push({ k: "path", id: `b${i}`, points: [[X(i) - 15, Y(0)], [X(i) - 15, Y(v)], [X(i) + 15, Y(v)], [X(i) + 15, Y(0)]], closed: true, fill: i === best, state: i === best ? "active" : "path", width: 2 });
    prims.push({ k: "text", id: `x${i}`, x: X(i), y: Y(0) + 17, text: String(i + 8), size: 13, state: i === best ? "active" : "path" });
  });
  plan.forEach((v, i) => {
    if (v > 0 && v < 270) prims.push({ k: "dot", id: `d${i}`, x: X(i), y: Y(v), r: 4.5, state: "compare" });
  });
  prims.push({ k: "text", id: "xn", x: 309, y: 369, text: "tickets sold for 8 seats", size: 14, state: "path" });
  prims.push({ k: "dot", id: "kd", x: 84, y: 22, r: 4.5, state: "compare" });
  prims.push({ k: "text", id: "kt", x: 96, y: 22, text: "income of the average day", size: 14, state: "compare", anchor: "start" });
  return {
    prims,
    caption: `Each guest comes with the chance ${show(q, 2)}, a taxi costs ${show(taxi, 0)}. The bars show the average income. It is largest with ${best + 8} tickets: ${show(some[best], 1)}. If you calculate with the average day, you choose ${naive + 8} tickets and expect ${show(plan[naive], 1)}. In truth they bring ${show(some[naive], 1)} on the average.`,
    panels: [
      { label: "best number", value: String(best + 8) },
      { label: "average income", value: show(some[best], 1) },
      { label: "average day says", value: String(naive + 8) },
    ],
  };
}
/* end of seats */

/* Common: how the scatter of a mean falls with the number of readings, if each pair has the correlation r. */
function common(p) {
  const n = Math.round(num(p.n, 25, 1, 200));
  const r = num(p.r, 0, 0, 1);
  const sd = (m, q) => Math.sqrt((1 - q) / m + q);
  const X = (m) => 78 + ((m - 1) / 199) * 452;
  const Y = (v) => 322 - v * 274;
  const prims = [];
  for (let v = 0; v <= 10; v += 2) {
    prims.push({ k: "path", id: `g${v}`, points: [[74, Y(v / 10)], [536, Y(v / 10)]], state: v ? "muted" : "path", width: v ? 1 : 2, opacity: v ? 0.4 : 1 });
    prims.push({ k: "text", id: `y${v}`, x: 66, y: Y(v / 10), text: v ? `${(v / 10).toFixed(1)} σ` : "0", size: 13, state: "path", anchor: "end" });
  }
  for (const m of [1, 50, 100, 150, 200]) prims.push({ k: "text", id: `x${m}`, x: X(m), y: Y(0) + 17, text: String(m), size: 13, state: "path" });
  const curve = (q) => {
    const points = [];
    for (let m = 1; m <= 200; m = m < 20 ? m + 0.25 : m + 2) points.push([X(m), Y(sd(m, q))]);
    points.push([X(200), Y(sd(200, q))]);
    return points;
  };
  prims.push({ k: "path", id: "free", points: curve(0), state: "compare", width: 2.4, dashed: true });
  prims.push({ k: "path", id: "real", points: curve(r), state: "path", width: 3 });
  if (r > 0) prims.push({ k: "path", id: "floor", points: [[X(1), Y(Math.sqrt(r))], [X(200), Y(Math.sqrt(r))]], state: "warn", width: 2, dashed: true });
  if (r > 0) prims.push({ k: "text", id: "ft", x: 532, y: r > 0.9 ? Y(Math.sqrt(r)) + 16 : Y(Math.sqrt(r)) + 14, text: "never below this", size: 13, state: "warn", anchor: "end" });
  prims.push({ k: "path", id: "at", points: [[X(n), Y(0)], [X(n), Y(sd(n, r))]], state: "active", width: 2, dashed: true });
  prims.push({ k: "dot", id: "dot", x: X(n), y: Y(sd(n, r)), r: 7, state: "active" });
  prims.push({ k: "text", id: "xn", x: 304, y: 362, text: "number of readings", size: 14, state: "path" });
  prims.push({ k: "path", id: "kd", points: [[320, 20], [346, 20]], state: "compare", width: 2.4, dashed: true });
  prims.push({ k: "text", id: "kt", x: 354, y: 20, text: "independent readings", size: 14, state: "compare", anchor: "start" });
  const worth = 1 / (sd(n, r) * sd(n, r));
  return {
    prims,
    caption: `The mean of ${n} ${n === 1 ? "reading" : "readings"} scatters by ${show(sd(n, r), 3)} σ, if σ is the scatter of a single one. ${r > 0 ? `Independent readings would give ${show(sd(n, 0), 3)} σ. With the correlation ${show(r, 2)} it can never fall below ${show(Math.sqrt(r), 3)} σ.` : "There is no common cause, so it falls like one over the root of the number."}`,
    panels: [
      { label: "scatter of the mean", value: `${show(sd(n, r), 3)} σ` },
      { label: "worth as many independent ones", value: show(worth, 1) },
      { label: "limit", value: `${show(Math.sqrt(r), 3)} σ` },
    ],
  };
}
/* end of common */

/* Shade: a density above and its cumulative curve below, with the stretch from a to b. */
function shade(p) {
  const kind = ["even", "wait", "bell"].includes(p.kind) ? p.kind : "wait";
  let a = num(p.a, 0, 0, 100);
  let b = num(p.b, 20, 0, 100);
  if (a > b) [a, b] = [b, a];
  const erf = (z) => {
    let sum = z;
    let term = z;
    for (let k = 1; k < 90; k++) {
      term *= (-z * z) / k;
      sum += term / (2 * k + 1);
    }
    return (2 / Math.sqrt(Math.PI)) * sum;
  };
  const curves = {
    even: { f: (x) => (x <= 60 ? 1 / 60 : 0), F: (x) => Math.min(1, x / 60), name: "evenly spread from 0 to 60 minutes" },
    wait: { f: (x) => Math.exp(-x / 30) / 30, F: (x) => 1 - Math.exp(-x / 30), name: "exponential with the average 30 minutes" },
    bell: { f: (x) => Math.exp(-((x - 50) ** 2) / 200) / (10 * Math.sqrt(2 * Math.PI)), F: (x) => 0.5 * (1 + erf(Math.max(-4, Math.min(4, (x - 50) / (10 * Math.SQRT2))))), name: "a bell around 50 minutes with σ = 10" },
  };
  const { f, F, name } = curves[kind];
  const X = (x) => 66 + x * 4.66;
  const top = (v) => 168 - v * 3700;
  const low = (v) => 352 - v * 138;
  const prims = [];
  const run = (from, to, fn, Y) => {
    const points = [];
    for (let i = 0; i <= 120; i++) points.push([X(from + ((to - from) * i) / 120), Y(fn(from + ((to - from) * i) / 120))]);
    return points;
  };
  if (b > a) prims.push({ k: "path", id: "area", points: [[X(a), top(0)], ...run(a, b, f, top), [X(b), top(0)]], closed: true, fill: true, state: "active", width: 1.5 });
  const line = kind === "even" ? [[X(0), top(1 / 60)], [X(60), top(1 / 60)], [X(60), top(0)], [X(100), top(0)]] : run(0, 100, f, top);
  prims.push({ k: "path", id: "f", points: line, state: "path", width: 3 });
  prims.push({ k: "path", id: "F", points: run(0, 100, F, low), state: "path", width: 3 });
  for (const Y of [top, low]) prims.push({ k: "path", id: `ax${Y(0)}`, points: [[X(0), Y(0)], [X(100) + 6, Y(0)]], state: "path", width: 1.6 });
  for (let v = 0; v <= 100; v += 20) {
    prims.push({ k: "text", id: `x${v}`, x: X(v), y: 372, text: String(v), size: 13, state: "path" });
    prims.push({ k: "text", id: `t${v}`, x: X(v), y: 184, text: String(v), size: 13, state: "path" });
  }
  for (const [id, v] of [["a", a], ["b", b]]) {
    prims.push({ k: "path", id: `u${id}`, points: [[X(v), low(0)], [X(v), low(F(v))], [X(0), low(F(v))]], state: "muted", width: 1.6, dashed: true });
    prims.push({ k: "dot", id: `d${id}`, x: X(v), y: low(F(v)), r: 5, state: "active" });
  }
  prims.push({ k: "path", id: "gain", points: [[X(0) - 6, low(F(a))], [X(0) - 6, low(F(b))]], state: "active", width: 5 });
  prims.push({ k: "text", id: "one", x: X(0) - 16, y: low(1), text: "1", size: 13, state: "path", anchor: "end" });
  prims.push({ k: "text", id: "zero", x: X(0) - 16, y: low(0), text: "0", size: 13, state: "path", anchor: "end" });
  prims.push({ k: "text", id: "nf", x: 534, y: 28, text: "chance per minute", size: 14, state: "path", anchor: "end" });
  prims.push({ k: "text", id: "nF", x: 534, y: 334, text: "share up to here", size: 14, state: "path", anchor: "end" });
  const area = F(b) - F(a);
  const beyond = 1 - F(a);
  return {
    prims,
    caption: `The curve is ${name}. Between ${show(a, 0)} and ${show(b, 0)} minutes lies the area ${show(area, 3)}. To the right of ${show(a, 0)} lies ${show(beyond, 3)}. ${beyond > 1e-4 ? `Of the cases that get as far as ${show(a, 0)}, the part ${show(area / beyond, 3)} ends before ${show(b, 0)}.` : `Nothing gets as far as ${show(a, 0)}.`}`,
    panels: [
      { label: "F(b) − F(a)", value: `${show(F(b), 3)} − ${show(F(a), 3)} = ${show(area, 3)}` },
      { label: "right of a", value: show(beyond, 3) },
      { label: "area divided by that", value: beyond > 1e-4 ? show(area / beyond, 3) : "none" },
    ],
  };
}
/* end of shade */

/* Trips: each point is a pair of lifetimes, and the rule decides which region is lost. */
function trips(p) {
  const rule = ["both", "spare", "need"].includes(p.rule) ? p.rule : "both";
  const days = num(p.days, 15, 1, 40);
  const mean = num(p.mean, 10, 5, 30);
  const X = (t) => 62 + 8.6 * t;
  const Y = (t) => 362 - 8.6 * t;
  const holds = { both: (x, y) => Math.max(x, y) > days, spare: (x, y) => x + y > days, need: (x, y) => Math.min(x, y) > days }[rule];
  const fence = {
    both: [[0, 0], [days, 0], [days, days], [0, days]],
    spare: [[0, 0], [days, 0], [0, days]],
    need: [[0, 0], [40, 0], [40, days], [days, days], [days, 40], [0, 40]],
  }[rule];
  const prims = [{ k: "path", id: "region", points: fence.map(([x, y]) => [X(x), Y(y)]), closed: true, fill: true, state: "warn", width: 2 }];
  const total = 400;
  let kept = 0;
  for (let i = 0; i < total; i++) {
    const x = -mean * Math.log(1 - (i + 0.5) / total);
    const y = -mean * Math.log(1 - ((i * 0.6180339887 + 0.31) % 1));
    const ok = holds(x, y);
    if (ok) kept++;
    if (x < 40 && y < 40) prims.push({ k: "dot", id: `p${i}`, x: X(x), y: Y(y), r: 2.6, state: ok ? "path" : "warn" });
  }
  prims.push({ k: "path", id: "axes", points: [[X(0), Y(40) - 6], [X(0), Y(0)], [X(40) + 8, Y(0)]], state: "path", width: 1.8 });
  for (const t of [0, 10, 20, 30, 40]) {
    prims.push({ k: "text", id: `x${t}`, x: X(t), y: 380, text: String(t), size: 13, state: "path" });
    if (t) prims.push({ k: "text", id: `y${t}`, x: X(0) - 10, y: Y(t), text: String(t), size: 13, state: "path", anchor: "end" });
  }
  prims.push({ k: "text", id: "nx", x: X(20), y: 399, text: "days of the first radio", size: 13, state: "path" });
  const note = [["400 trips", "muted"], [`${kept} hold`, "path"], [`${total - kept} lost`, "warn"]];
  note.forEach(([text, state], i) => prims.push({ k: "text", id: `n${i}`, x: 432, y: 40 + 26 * i, text, size: 16, state, anchor: "start" }));
  const t = days / mean;
  const e = Math.exp(-t);
  const chance = { both: 1 - (1 - e) ** 2, spare: e * (1 + t), need: e * e }[rule];
  const words = { both: "Both radios are on, and one is enough", spare: "The second radio waits in the bag", need: "Both radios are needed all the time" }[rule];
  return {
    prims,
    caption: `${words}. A radio lasts ${show(mean, 0)} days on the average, the trip takes ${show(days, 0)}. The chance that the link holds is ${show(chance, 3)}. Of the 400 trips drawn here it holds in ${kept}, so in ${show(kept / total, 3)}. (Trips with a lifetime above 40 days lie outside the picture.)`,
    panels: [
      { label: "chance to hold", value: show(chance, 3) },
      { label: "one radio alone", value: show(e, 3) },
      { label: "in the cloud", value: `${kept} of ${total}` },
    ],
  };
}
/* end of trips */

/* Leaning: a normal hill over the plane with correlation rho, its ellipses, and the slice at x. */
function leaning(p) {
  const rho = num(p.rho, 0.6, -0.95, 0.95);
  const wide = num(p.wide, 1, 0.5, 1.3);
  const at = num(p.at, 1.5, -2.3, 2.3);
  const X = (x) => 200 + 55 * x;
  const Y = (y) => 190 - 55 * y;
  const rest = Math.sqrt(1 - rho * rho);
  const prims = [];
  for (const r of [2, 1]) {
    const points = [];
    for (let i = 0; i < 90; i++) {
      const t = (i / 90) * 2 * Math.PI;
      points.push([X(r * Math.cos(t)), Y(wide * r * (rho * Math.cos(t) + rest * Math.sin(t)))]);
    }
    prims.push({ k: "path", id: `e${r}`, points, closed: true, fill: true, state: "path", width: 1.8 });
  }
  for (let i = 0; i < 220; i++) {
    const r = Math.sqrt(-2 * Math.log(1 - (i + 0.5) / 220));
    const t = 2 * Math.PI * ((i * 0.6180339887) % 1);
    const x = r * Math.cos(t);
    const y = wide * (rho * x + rest * r * Math.sin(t));
    if (Math.abs(x) < 3.1 && Math.abs(y) < 3.1) prims.push({ k: "dot", id: `p${i}`, x: X(x), y: Y(y), r: 2.2, state: "muted" });
  }
  prims.push({ k: "path", id: "ax", points: [[X(-3.2), Y(0)], [X(3.2), Y(0)]], state: "path", width: 1.4 });
  prims.push({ k: "path", id: "ay", points: [[X(0), Y(-3.2)], [X(0), Y(3.2)]], state: "path", width: 1.4 });
  const slope = rho * wide;
  const far = Math.min(3.1, 3.1 / Math.max(Math.abs(slope), 0.01));
  prims.push({ k: "path", id: "mean", points: [[X(-far), Y(-far * slope)], [X(far), Y(far * slope)]], state: "done", width: 2.6, dashed: true });
  prims.push({ k: "path", id: "cut", points: [[X(at), Y(-3.2)], [X(at), Y(3.2)]], state: "active", width: 2.2 });
  const mean = slope * at;
  const sigma = wide * rest;
  const curve = (m, s, x0) => {
    const points = [];
    for (let i = 0; i <= 100; i++) {
      const y = -3.2 + (6.4 * i) / 100;
      points.push([x0 + Math.min(62 / s, 166) * Math.exp(-((y - m) ** 2) / (2 * s * s)), Y(y)]);
    }
    return points;
  };
  prims.push({ k: "path", id: "all", points: curve(0, wide, 400), state: "path", width: 2.4, dashed: true });
  prims.push({ k: "path", id: "slice", points: curve(mean, sigma, 400), state: "active", width: 3 });
  prims.push({ k: "path", id: "wall", points: [[400, Y(-3.2)], [400, Y(3.2)]], state: "path", width: 1.4 });
  prims.push({ k: "dot", id: "m", x: X(at), y: Y(mean), r: 6, state: "active" });
  prims.push({ k: "text", id: "nx", x: X(3.1), y: Y(0) + 16, text: "x", size: 15, state: "path" });
  prims.push({ k: "text", id: "ny", x: X(0) + 12, y: Y(3.1), text: "y", size: 15, state: "path" });
  prims.push({ k: "text", id: "ns", x: 404, y: 388, text: "slice, and all of Y", size: 13, state: "path", anchor: "start" });
  return {
    prims,
    caption: `The correlation is ${show(rho, 2)}. X has σ = 1, Y has σ = ${show(wide, 2)}. If you learn that X = ${show(at, 2)}, the best guess for Y is ${show(mean, 2)}, and what remains open has σ = ${show(sigma, 2)}. The dashed line on the map joins the middles of all slices.`,
    panels: [
      { label: "middle of the slice", value: `${show(rho, 2)} · ${show(wide, 2)} · ${show(at, 2)} = ${show(mean, 2)}` },
      { label: "σ of the slice", value: show(sigma, 2) },
      { label: "covariance", value: show(slope, 2) },
    ],
  };
}
/* end of leaning */

/* Promise: the chance that the share of heads exceeds p by a gap, exact and by three bounds, on a scale of tens. */
function promise(p) {
  const n = Math.round(num(p.n, 100, 10, 500));
  const chance = num(p.chance, 0.5, 0.05, 0.5);
  const gap = num(p.gap, 0.1, 0.01, 0.45);
  const LOW = -8;
  const X = (g) => 62 + (460 * g) / 0.45;
  const Y = (value) => 20 + (320 * Math.max(LOW, Math.log10(Math.max(value, 1e-30)))) / LOW;
  const weights = [];
  let log = n * Math.log(1 - chance);
  for (let k = 0; k <= n; k++) {
    weights.push(Math.exp(log));
    if (k < n) log += Math.log(((n - k) / (k + 1)) * (chance / (1 - chance)));
  }
  const tail = new Array(n + 2).fill(0);
  for (let k = n; k >= 0; k--) tail[k] = tail[k + 1] + weights[k];
  const truth = (g) => tail[Math.min(n + 1, Math.ceil(n * (chance + g) - 1e-9))];
  const markov = (g) => chance / (chance + g);
  const chebyshev = (g) => Math.min(1, (chance * (1 - chance)) / (n * g * g));
  const hoeffding = (g) => Math.exp(-2 * n * g * g);
  const prims = [];
  for (let k = 0; k >= LOW; k--) {
    prims.push({ k: "path", id: `h${k}`, points: [[62, Y(10 ** k)], [522, Y(10 ** k)]], state: k === 0 || k === LOW ? "path" : "muted", width: k === 0 || k === LOW ? 1.4 : 0.8 });
    if (k % 2 === 0) prims.push({ k: "text", id: `t${k}`, x: 54, y: Y(10 ** k) + 4, text: k === 0 ? "1" : `1/10${["⁰", "¹", "²", "³", "⁴", "⁵", "⁶", "⁷", "⁸"][-k]}`, size: 13, state: "path", anchor: "end" });
  }
  const curve = (fn, id, state, width, dashed) => {
    const points = [];
    for (let i = 1; i <= 230; i++) {
      const g = (0.45 * i) / 230;
      const value = fn(g);
      points.push([X(g), Y(value)]);
      if (Math.log10(Math.max(value, 1e-30)) <= LOW) break;
    }
    prims.push({ k: "path", id, points, state, width, dashed });
  };
  curve(markov, "markov", "warn", 2.4, true);
  curve(chebyshev, "chebyshev", "done", 2.6);
  curve(hoeffding, "hoeffding", "active", 3);
  curve(truth, "truth", "path", 2.6);
  prims.push({ k: "path", id: "cut", points: [[X(gap), 20], [X(gap), 340]], state: "compare", width: 1.8, dashed: true });
  for (const [id, fn, state] of [["dm", markov, "warn"], ["dc", chebyshev, "done"], ["dh", hoeffding, "active"], ["dt", truth, "path"]]) {
    if (fn(gap) > 1e-8) prims.push({ k: "dot", id, x: X(gap), y: Y(fn(gap)), r: 5.5, state });
  }
  for (const g of [0.1, 0.2, 0.3, 0.4]) prims.push({ k: "text", id: `g${g}`, x: X(g), y: 359, text: String(g), size: 13, state: "path" });
  prims.push({ k: "text", id: "gl", x: 292, y: 382, text: "gap: how much the share is too large", size: 13, state: "path" });
  const short = (value) => (value >= 0.001 ? show(value, 3) : value < 1e-12 ? "less than 1 in 10¹²" : `about 1 in ${Math.round(Number((1 / value).toPrecision(2))).toLocaleString("en-US")}`);
  return {
    prims,
    caption: `${n} flips, each heads with the chance ${show(chance, 2)}. How likely is a share of ${show(chance + gap, 2)} or more? Markov (dashed) and Chebyshev bend away. Hoeffding falls ever faster, as the truth does, the lowest curve.`,
    panels: [
      { label: "Markov", value: short(markov(gap)) },
      { label: "Chebyshev", value: short(chebyshev(gap)) },
      { label: "Hoeffding", value: short(hoeffding(gap)) },
      { label: "truth", value: short(truth(gap)) },
    ],
  };
}
/* end of promise */

/* Adding: the distribution of the sum of n copies of a source, stretched so that sigma has one length, with the bell over it. */
function adding(p) {
  const n = Math.round(num(p.n, 5, 1, 40));
  const wild = new Array(81).fill(0);
  let all = 0;
  for (let k = 1; k <= 80; k++) all += 1 / (k * k);
  for (let k = 1; k <= 80; k++) wild[k] = 1 / (k * k) / all;
  const sources = {
    coin: [0.5, 0.5],
    die: [0, 1 / 6, 1 / 6, 1 / 6, 1 / 6, 1 / 6, 1 / 6],
    humps: [0.15, 0.2, 0.15, 0, 0, 0.15, 0.2, 0.15],
    lopsided: [0.5, 0.4, 0, 0, 0, 0, 0.1],
    rare: [0.9, 0.1],
    wild,
  };
  const source = sources[p.source] || sources.die;
  let total = [1];
  for (let step = 0; step < n; step++) {
    const next = new Array(total.length + source.length - 1).fill(0);
    for (let j = 0; j < source.length; j++) {
      if (source[j] === 0) continue;
      for (let i = 0; i < total.length; i++) next[i + j] += total[i] * source[j];
    }
    total = next;
  }
  const mean = source.reduce((s, q, k) => s + k * q, 0);
  const variance = source.reduce((s, q, k) => s + (k - mean) ** 2 * q, 0);
  const middle = n * mean;
  const sigma = Math.sqrt(n * variance);
  const X = (z) => 290 + 62 * z;
  const Y = (h) => 340 - 330 * Math.min(h, 0.95);
  const prims = [];
  let high = 0;
  const first = Math.max(0, Math.ceil(middle - 4 * sigma));
  const last = Math.min(total.length - 1, Math.floor(middle + 4 * sigma));
  const stairs = [[X((first - 0.5 - middle) / sigma), Y(0)]];
  for (let k = first; k <= last; k++) {
    const h = total[k] * sigma;
    stairs.push([X((k - 0.5 - middle) / sigma), Y(h)], [X((k + 0.5 - middle) / sigma), Y(h)]);
  }
  stairs.push([X((last + 0.5 - middle) / sigma), Y(0)]);
  for (let k = 0; k < total.length; k++) if (k > middle + 2 * sigma) high += total[k];
  prims.push({ k: "path", id: "sum", points: stairs, closed: true, fill: true, state: "active", width: 1.6 });
  const bell = [];
  for (let i = 0; i <= 120; i++) {
    const z = -4 + (8 * i) / 120;
    bell.push([X(z), Y(Math.exp((-z * z) / 2) / Math.sqrt(2 * Math.PI))]);
  }
  prims.push({ k: "path", id: "bell", points: bell, state: "path", width: 3 });
  prims.push({ k: "path", id: "ground", points: [[42, 340], [538, 340]], state: "path", width: 1.4 });
  prims.push({ k: "path", id: "two", points: [[X(2), 340], [X(2), 250]], state: "compare", width: 2, dashed: true });
  for (let z = -3; z <= 3; z++) prims.push({ k: "text", id: `z${z}`, x: X(z), y: 360, text: String(z).replace("-", "−"), size: 13, state: "path" });
  prims.push({ k: "text", id: "zl", x: 290, y: 384, text: "distance from the average, in σ of the sum", size: 13, state: "path" });
  const names = { coin: "a coin (0 or 1)", die: "a die", humps: "two humps", lopsided: "0, 1 or 6", rare: "a rare 1", wild: "a wild number" };
  return {
    prims,
    caption: `The sum of ${n} ${n === 1 ? "copy" : "copies"} of ${names[p.source] || names.die}. Average ${show(middle, 2)}, σ ${show(sigma, 2)}. The curve is the bell with the same average and σ. The dashed line stands 2σ above the average.`,
    panels: [
      { label: "chance above 2σ", value: show(high, 3) },
      { label: "with the bell", value: "0.023" },
      { label: "σ of the average", value: show(sigma / n, 2) },
    ],
  };
}
/* end of adding */

/* Worlds: above, what the world p would give in n tries, with the bar that was really seen; below, how well each world explains it. */
function worlds(p) {
  const n = Math.round(num(p.n, 20, 5, 100));
  const seen = num(p.seen, 35, 0, 100) / 100;
  const world = num(p.world, 20, 1, 99) / 100;
  const k = Math.round(n * seen);
  const logs = [0];
  for (let i = 1; i <= n; i++) logs.push(logs[i - 1] + Math.log(i));
  const chance = (q, j) => {
    if (q <= 0) return j === 0 ? 1 : 0;
    if (q >= 1) return j === n ? 1 : 0;
    return Math.exp(logs[n] - logs[j] - logs[n - j] + j * Math.log(q) + (n - j) * Math.log(1 - q));
  };
  const X = (v) => 62 + 456 * v;
  const top = 168;
  const low = 340;
  const prims = [];
  let most = 0;
  for (let j = 0; j <= n; j++) most = Math.max(most, chance(world, j));
  const best = k / n;
  const peak = chance(best, k);
  const high = Math.max(most, peak);
  const wide = Math.min(9, 200 / n);
  for (let j = 0; j <= n; j++) {
    const h = (132 * chance(world, j)) / high;
    if (h < 0.4 && j !== k) continue;
    const x = X(j / n);
    prims.push({ k: "path", id: `b${j}`, points: [[x - wide, top], [x - wide, top - h], [x + wide, top - h], [x + wide, top]], closed: true, fill: true, state: j === k ? "active" : "muted", width: j === k ? 2.4 : 1.2 });
  }
  prims.push({ k: "path", id: "g1", points: [[42, top], [538, top]], state: "path", width: 1.4 });
  const hill = [];
  for (let i = 0; i <= 200; i++) hill.push([X(i / 200), low - (118 * chance(i / 200, k)) / high]);
  prims.push({ k: "path", id: "hill", points: hill, state: "path", width: 3 });
  prims.push({ k: "path", id: "g2", points: [[42, low], [538, low]], state: "path", width: 1.4 });
  const here = low - (118 * chance(world, k)) / high;
  prims.push({ k: "path", id: "stem", points: [[X(world), low], [X(world), here]], state: "active", width: 2.4 });
  prims.push({ k: "dot", id: "now", x: X(world), y: here, r: 7, state: "active" });
  for (let i = 0; i <= 5; i++) {
    prims.push({ k: "text", id: `t${i}`, x: X(i / 5), y: 360, text: i === 0 ? "0" : show(i / 5, 1), size: 13, state: "path" });
  }
  prims.push({ k: "text", id: "l1", x: 290, y: 26, text: `share of hits that the world ${show(world, 2)} gives`, size: 13, state: "path" });
  prims.push({ k: "text", id: "l2", x: 290, y: 384, text: "world p: how well does it explain the data?", size: 13, state: "path" });
  const now = chance(world, k);
  const ratio = now / peak;
  const small = (v) => (v < 0.0005 ? "less than 0.0005" : show(v, 3));
  return {
    prims,
    caption: `Seen: ${k} of ${n}. In the world p = ${show(world, 2)} this has the chance ${small(now)}. The best world is ${show(best, 3)}, where it has the chance ${show(peak, 3)}.`,
    panels: [
      { label: "chance of the data", value: small(now) },
      { label: "compared with the best", value: small(ratio) },
      { label: "width of the hill", value: k === 0 || k === n ? "no parabola at the edge" : show(Math.sqrt((best * (1 - best)) / n), 3) },
    ],
  };
}
/* end of worlds */

/* Nets: forty groups of n values each; every group makes an interval, and one sees which of them catch the truth. */
function nets(p) {
  const n = Math.round(num(p.n, 3, 2, 30));
  const turn = Math.round(num(p.turn, 1, 1, 50));
  const right = p.factor === "right";
  const waits = p.source === "waits";
  const T = [12.706, 4.303, 3.182, 2.776, 2.571, 2.447, 2.365, 2.306, 2.262, 2.228, 2.201, 2.179, 2.16, 2.145, 2.131, 2.12, 2.11, 2.101, 2.093, 2.086, 2.08, 2.074, 2.069, 2.064, 2.06, 2.056, 2.052, 2.048, 2.045];
  const factor = right ? T[n - 2] : 1.96;
  let seed = (turn * 7919 + n * 104729 + (waits ? 31 : 0)) >>> 0;
  const draw = () => {
    seed = (seed + 0x6d2b79f5) >>> 0;
    let t = seed;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const value = () => {
    if (waits) return -Math.log(1 - draw()) - 1;
    return Math.sqrt(-2 * Math.log(1 - draw())) * Math.cos(2 * Math.PI * draw());
  };
  const group = () => {
    const v = [];
    for (let i = 0; i < n; i++) v.push(value());
    const mean = v.reduce((a, b) => a + b, 0) / n;
    const s = Math.sqrt(v.reduce((a, b) => a + (b - mean) ** 2, 0) / (n - 1));
    return { mean, half: (factor * s) / Math.sqrt(n) };
  };
  const reach = Math.min(4.2, Math.max(0.9, 5.6 / Math.sqrt(n)));
  const X = (z) => 290 + (240 * Math.max(-reach, Math.min(reach, z))) / reach;
  const prims = [];
  let caught = 0;
  let width = 0;
  for (let i = 0; i < 40; i++) {
    const g = group();
    const hit = Math.abs(g.mean) <= g.half;
    if (hit) caught++;
    width += 2 * g.half;
    const y = 18 + 8.2 * i;
    prims.push({ k: "path", id: `n${i}`, points: [[X(g.mean - g.half), y], [X(g.mean + g.half), y]], state: hit ? "path" : "warn", width: hit ? 2 : 3.4 });
    prims.push({ k: "dot", id: `d${i}`, x: X(g.mean), y, r: 2.6, state: hit ? "path" : "warn" });
  }
  let many = 0;
  for (let i = 0; i < 4000; i++) {
    const g = group();
    if (Math.abs(g.mean) <= g.half) many++;
  }
  prims.push({ k: "path", id: "truth", points: [[290, 8], [290, 350]], state: "active", width: 2.4, dashed: true });
  prims.push({ k: "text", id: "tl", x: 290, y: 374, text: "the truth", size: 14, state: "active" });
  return {
    prims,
    caption: `Forty groups of ${n} ${waits ? "waiting times" : "values from a bell"}, factor ${show(factor, 2)}. In this throw ${caught} of 40 nets have caught the truth. The marked ones have missed it.`,
    panels: [
      { label: "caught, this throw", value: `${caught} of 40` },
      { label: "caught, 4,000 more", value: `${show((100 * many) / 4000, 0)} %` },
      { label: "mean width, in σ", value: show(width / 40, 2) },
    ],
  };
}
/* end of nets */

/* Overlook: two hills, the boring world at 0 and a real effect; a fence decides, and below one counts a thousand ideas. */
function overlook(p) {
  const effect = num(p.effect, 20, 5, 100) / 100;
  const n = Math.round(num(p.n, 25, 4, 200));
  const level = { five: [1.96, "0.05"], half: [2.807, "0.005"], tiny: [3.891, "0.0001"] }[p.level] || [1.96, "0.05"];
  const good = num(p.good, 10, 1, 90) / 100;
  const fence = level[0];
  const top = effect * Math.sqrt(n);
  const hi = Math.max(6, top + 3.6);
  const lo = -4;
  const X = (z) => 40 + (500 * (z - lo)) / (hi - lo);
  const Y = (v) => 330 - 270 * v;
  const bell = (z, m) => Math.exp(-((z - m) * (z - m)) / 2);
  const line = (m, a, b) => {
    const pts = [];
    for (let i = 0; i <= 90; i++) { const z = a + ((b - a) * i) / 90; pts.push([X(z), Y(bell(z, m))]); }
    return pts;
  };
  const area = (m, a, b) => [[X(a), Y(0)], ...line(m, a, b), [X(b), Y(0)]];
  const comb = (a, b) => {
    const pts = [];
    for (let i = 0; i <= 44; i++) { const z = a + ((b - a) * i) / 44, foot = [X(z), Y(0)], head = [X(z), Y(bell(z, 0))]; pts.push(...(i % 2 ? [head, foot] : [foot, head])); }
    return pts;
  };
  const upper = (z) => {
    const h = 9 / 400;
    let sum = 0;
    for (let i = 0; i <= 400; i++) sum += (i % 400 === 0 ? 1 : i % 2 ? 4 : 2) * Math.exp(-((Math.abs(z) + i * h) ** 2) / 2);
    const tail = (sum * h) / 3 / Math.sqrt(2 * Math.PI);
    return z >= 0 ? tail : 1 - tail;
  };
  const alarm = 2 * upper(fence);
  const power = upper(fence - top) + upper(fence + top);
  const hits = 1000 * good * power;
  const duds = 1000 * (1 - good) * alarm;
  const wrong = duds / (hits + duds);
  const prims = [
    { k: "path", id: "miss", points: area(top, Math.max(lo, -fence), fence), closed: true, fill: true, state: "compare", width: 1 },
    { k: "path", id: "alarmR", points: comb(fence, fence + 1.9), state: "warn", width: 2 },
    { k: "path", id: "low", points: line(0, lo, Math.min(hi, 4.4)), state: "path", width: 3 },
    { k: "path", id: "high", points: line(top, Math.max(lo, top - 4.4), Math.min(hi, top + 4.4)), state: "done", width: 3 },
    { k: "path", id: "ground", points: [[X(lo), Y(0)], [X(hi), Y(0)]], state: "muted", width: 1.5 },
    { k: "path", id: "fence", points: [[X(fence), 34], [X(fence), 336]], state: "active", width: 2.6 },
    { k: "text", id: "ft", x: X(fence), y: 26, text: "fence", size: 14, state: "active" },
    { k: "text", id: "lt", x: X(-1.3), y: 52, text: "boring", size: 14, state: "path", anchor: "end" },
    { k: "text", id: "at", x: 290, y: 388, text: "measured effect, in standard errors", size: 13, state: "muted" },
  ];
  if (lo < -fence) prims.push({ k: "path", id: "alarmL", points: comb(Math.max(lo, -fence - 1.9), -fence), state: "warn", width: 2 });
  if (top > 1.2) prims.push({ k: "text", id: "ht", x: Math.min(X(top + 1.3), 440), y: 52, text: "real effect", size: 14, state: "done", anchor: "start" });
  for (let z = -4; z <= hi; z += hi > 9 ? 4 : 2) prims.push({ k: "text", id: `t${z}`, x: X(z), y: 354, text: String(z).replace("-", "−"), size: 13, state: "muted" });
  const missed = power > 0.995 ? "hardly ever overlooked" : power < 0.005 ? "nearly always overlooked" : `overlooked in ${show(100 * (1 - power), 0)} of 100 cases`;
  return {
    prims,
    caption: `An effect of ${show(effect, 2)}σ and ${n} values: the real effect is ${missed}. Of 1,000 ideas ${show(1000 * good, 0)} are good. The test finds ${hits < 0.95 ? "hardly any" : show(hits, 0)} of them, and gives ${duds < 0.95 ? "hardly any" : show(duds, 0)} false alarms.`,
    panels: [
      { label: "good ones found", value: power > 0.995 ? "nearly all" : `${show(100 * power, 0)} %` },
      { label: "values for 80 %", value: String(Math.ceil(((fence + 0.8416) / effect) ** 2)) },
      { label: "false findings", value: wrong < 0.005 ? "below 1 %" : `${show(100 * wrong, 0)} %` },
    ],
  };
}
/* end of overlook */

/* Hourglass: the same true line, forty other draws of the points, and the bundle of fitted lines that they give. */
function hourglass(p) {
  const n = Math.round(num(p.n, 8, 3, 40));
  const wide = num(p.wide, 1.5, 0.5, 5);
  const noise = num(p.noise, 1, 0.1, 2);
  const turn = Math.round(num(p.turn, 1, 1, 50));
  const TRUE_A = 2;
  const TRUE_B = 0.6;
  let seed = (turn * 7919 + n * 104729) >>> 0;
  const draw = () => {
    seed = (seed + 0x6d2b79f5) >>> 0;
    let t = seed;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const bell = () => Math.sqrt(-2 * Math.log(1 - draw())) * Math.cos(2 * Math.PI * draw());
  const xs = [];
  for (let i = 0; i < n; i++) xs.push(5 - wide + (2 * wide * i) / (n - 1));
  const sxx = xs.reduce((a, x) => a + (x - 5) ** 2, 0);
  const sample = () => {
    const ys = xs.map((x) => TRUE_A + TRUE_B * x + noise * bell());
    const my = ys.reduce((a, b) => a + b, 0) / n;
    const b = xs.reduce((a, x, i) => a + (x - 5) * (ys[i] - my), 0) / sxx;
    const total = ys.reduce((a, y) => a + (y - my) ** 2, 0);
    return { ys, my, b, r2: (b * b * sxx) / total };
  };
  const X = (x) => 40 + 50 * x;
  const Y = (y) => 366 - 35 * y;
  const clip = (my, b) => {
    const at = (x) => my + b * (x - 5);
    const ends = [0, 10];
    if (Math.abs(b) > 1e-9) for (const v of [0, 10]) ends.push(5 + (v - my) / b);
    const inside = ends.filter((x) => x >= -1e-9 && x <= 10 + 1e-9 && at(x) >= -1e-6 && at(x) <= 10 + 1e-6).sort((a, c) => a - c);
    if (inside.length < 2) return null;
    const [u, v] = [inside[0], inside[inside.length - 1]];
    return [[X(u), Y(at(u))], [X(v), Y(at(v))]];
  };
  const mine = sample();
  const prims = [];
  for (let k = 0; k < 40; k++) {
    const s = sample();
    const points = clip(s.my, s.b);
    if (points) prims.push({ k: "path", id: `o${k}`, points, state: "path", width: 1, opacity: 0.45 });
  }
  prims.push({ k: "path", id: "truth", points: clip(TRUE_A + 5 * TRUE_B, TRUE_B), state: "active", width: 2.6, dashed: true });
  const own = clip(mine.my, mine.b);
  if (own) prims.push({ k: "path", id: "own", points: own, state: "path", width: 3.4 });
  mine.ys.forEach((y, i) => {
    if (y >= 0 && y <= 10) prims.push({ k: "dot", id: `p${i}`, x: X(xs[i]), y: Y(y), r: 5, state: "done" });
  });
  prims.push({ k: "path", id: "ax", points: [[40, 366], [540, 366]], state: "muted", width: 1.4 });
  for (let v = 0; v <= 10; v += 2) prims.push({ k: "text", id: `t${v}`, x: X(v), y: 384, text: String(v), size: 13, state: "muted" });
  const se = noise / Math.sqrt(sxx);
  return {
    prims,
    caption: `${n} points between x = ${show(5 - wide, 1)} and ${show(5 + wide, 1)}. The thick line belongs to these points, the forty thin ones to other draws, the dashed one is the truth, with the slope 0.6. All lines are close together in the middle, at x = 5.`,
    panels: [
      { label: "slope here", value: show(mine.b, 2) },
      { label: "SE = σ/√Sxx", value: show(se, 2) },
      { label: "R² here", value: show(mine.r2, 2) },
    ],
  };
}
/* end of hourglass */

/* Belief: a beta prior, some happy and unhappy guests, and the posterior; what was believed is worth a number of guests. */
function belief(p) {
  const h = Math.round(num(p.h, 5, 0, 200));
  const u = Math.round(num(p.u, 0, 0, 60));
  const a = Math.round(num(p.a, 1, 1, 40));
  const b = Math.round(num(p.b, 1, 1, 40));
  const LG = (z) => {
    const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.001208650973866179, -0.000005395239384953];
    let y = z;
    const t = z + 5.5 - (z + 0.5) * Math.log(z + 5.5);
    let s = 1.000000000190015;
    for (const k of c) s += k / ++y;
    return -t + Math.log((2.5066282746310005 * s) / z);
  };
  const dens = (x, m, k) => {
    if (x <= 0) return m === 1 ? k : 0;
    if (x >= 1) return k === 1 ? m : 0;
    return Math.exp(LG(m + k) - LG(m) - LG(k) + (m - 1) * Math.log(x) + (k - 1) * Math.log(1 - x));
  };
  const N = 400;
  const curve = (m, k) => {
    const v = [];
    for (let i = 0; i <= N; i++) v.push(dens(i / N, m, k));
    return v;
  };
  const before = curve(a, b);
  const news = curve(h + 1, u + 1);
  const after = curve(a + h, b + u);
  const top = Math.max(...before, ...news, ...after, 1.6);
  const X = (i) => 40 + (500 * i) / N;
  const Y = (v) => 366 - (330 * v) / top;
  const line = (v) => v.map((q, i) => [X(i), Y(q)]);
  const m = a + h;
  const k = b + u;
  const mean = m / (m + k);
  let area = 0;
  let low = null;
  let high = null;
  const total = after.reduce((s, v, i) => s + (i ? (v + after[i - 1]) / 2 : 0), 0);
  for (let i = 1; i <= N; i++) {
    const old = area;
    area += (after[i] + after[i - 1]) / 2 / total;
    const at = (q) => (i - 1 + (q - old) / (area - old)) / N;
    if (low === null && area >= 0.025) low = at(0.025);
    if (high === null && area >= 0.975) high = at(0.975);
  }
  const prims = [];
  prims.push({ k: "path", id: "fill", points: [[X(0), Y(0)], ...line(after), [X(N), Y(0)]], closed: true, fill: true, state: "path", width: 0 });
  prims.push({ k: "path", id: "before", points: line(before), state: "active", width: 2.6, dashed: true });
  if (h + u > 0) prims.push({ k: "path", id: "news", points: line(news), state: "done", width: 2.2 });
  prims.push({ k: "path", id: "after", points: line(after), state: "path", width: 3.4 });
  prims.push({ k: "path", id: "ax", points: [[40, 366], [540, 366]], state: "muted", width: 1.4 });
  for (let v = 0; v <= 10; v += 2) prims.push({ k: "text", id: `t${v}`, x: 40 + 50 * v, y: 384, text: show(v / 10, 1), size: 13, state: "muted" });
  prims.push({ k: "path", id: "mean", points: [[40 + 500 * mean, 366], [40 + 500 * mean, 352]], state: "path", width: 4 });
  prims.push({ k: "text", id: "l1", x: 52, y: 32, text: "before", size: 14, state: "active", anchor: "start" });
  if (h + u > 0) prims.push({ k: "text", id: "l2", x: 52, y: 52, text: "news alone", size: 14, state: "done", anchor: "start" });
  prims.push({ k: "text", id: "l3", x: 52, y: h + u > 0 ? 72 : 52, text: "after", size: 14, state: "path", anchor: "start" });
  const share = h + u > 0 ? `${h} of ${h + u} happy` : "no guests yet";
  return {
    prims,
    caption: `The belief is worth ${a + b} guests, the news brings ${h + u} (${share}). So the belief has ${show((100 * (a + b)) / (a + b + h + u), 0)} per cent of the weight. After the news it is Beta(${m}, ${k}).`,
    panels: [
      { label: "mean before", value: show(a / (a + b), 2) },
      { label: "mean after", value: show(mean, 2) },
      { label: "middle 95 % after", value: `${show(low, 2)} to ${show(high, 2)}` },
    ],
  };
}
/* end of belief */

/* Surprise: a world p and a book q for three kinds of weather; columns as wide as the chance and as high as the surprise. */
function surprise(p) {
  const pair = (u, v) => {
    const a = Math.round(num(u, 20, 1, 98));
    const b = Math.min(Math.round(num(v, 50, 1, 98)), 99 - a);
    return [a / 100, b / 100, (100 - a - b) / 100];
  };
  const world = pair(p.ps, p.pc);
  const book = pair(p.qs, p.qc);
  const names = ["sun", "cloud", "snow"];
  const states = ["path", "active", "compare"];
  const bits = (x) => Math.log2(1 / x);
  const top = 7;
  const X = (t) => 40 + 500 * t;
  const Y = (v) => 366 - (336 * v) / top;
  const prims = [];
  let left = 0;
  let own = 0;
  let cross = 0;
  world.forEach((w, i) => {
    const h = bits(book[i]);
    const k = bits(w);
    own += w * k;
    cross += w * h;
    const a = X(left);
    const b = X(left + w);
    prims.push({ k: "path", id: `c${i}`, points: [[a, Y(0)], [a, Y(h)], [b, Y(h)], [b, Y(0)]], closed: true, fill: true, state: states[i], width: 1 });
    prims.push({ k: "path", id: `b${i}`, points: [[a, Y(h)], [b, Y(h)]], state: states[i], width: 5 });
    prims.push({ k: "path", id: `o${i}`, points: [[a, Y(k)], [b, Y(k)]], state: "warn", width: 2.8, dashed: true });
    if (w >= 0.08) prims.push({ k: "text", id: `n${i}`, x: (a + b) / 2, y: 385, text: names[i], size: 14, state: states[i] });
    left += w;
  });
  prims.push({ k: "path", id: "ax", points: [[40, 24], [40, 366], [540, 366]], state: "muted", width: 1.4 });
  for (let v = 0; v <= 6; v += 2) prims.push({ k: "text", id: `t${v}`, x: 24, y: Y(v) + 4, text: String(v), size: 13, state: "muted" });
  prims.push({ k: "text", id: "u", x: 48, y: 32, text: "bits of surprise", size: 13, state: "muted", anchor: "start" });
  const d = Math.max(0, cross - own);
  const list = (q) => q.map((x) => show(x, 2)).join(", ");
  const say = d < 0.0005 ? "The book is right, and nothing is lost." : `The wrong book costs ${show(d, 3)} bits more each day.`;
  return {
    prims,
    caption: `World: ${list(world)}. Book: ${list(book)}. ${say} The dashed lines show the surprise with the right book.`,
    panels: [
      { label: "entropy", value: show(own, 3) },
      { label: "cross-entropy", value: show(cross, 3) },
      { label: "divergence", value: show(d, 3) },
    ],
  };
}
/* end of surprise */

/* Neighbours: two paths of one rule that start a little apart, and what becomes of the gap. */
function neighbours(p) {
  const RULES = {
    forget: { f: (t, y) => t - y, T: 6, lo: -2, hi: 6 },
    flee: { f: (t, y) => y - t, T: 6, lo: -4, hi: 12 },
    bay: { f: (t, y) => (y * (Math.PI / 3) * Math.sin((Math.PI * t) / 6)) / (8 + 2 * Math.cos((Math.PI * t) / 6)), T: 12, lo: 0, hi: 12 },
    herd: { f: (t, y) => y * (3 - y), T: 6, lo: 0, hi: 4 },
  };
  const one = RULES[p.rule] ? RULES[p.rule] : RULES.forget;
  const { f, T, lo, hi } = one;
  const start = lo + ((hi - lo) * num(p.start, 75, 0, 100)) / 100;
  const gap = num(p.gap, 0.5, 0.01, 1);
  const end = (T * num(p.time, 100, 0, 100)) / 100;
  const X = (t) => 40 + (500 * t) / T;
  const Y = (y) => 366 - (350 * (y - lo)) / (hi - lo);
  const prims = [];
  for (let i = 0; i < 16; i++) {
    for (let j = 0; j < 12; j++) {
      const t = (T * (i + 0.5)) / 16;
      const y = lo + ((hi - lo) * (j + 0.5)) / 12;
      const dx = 500 / T;
      const dy = (-350 / (hi - lo)) * f(t, y);
      const s = 10 / Math.hypot(dx, dy);
      prims.push({ k: "path", id: `s${i}-${j}`, points: [[X(t) - s * dx, Y(y) - s * dy], [X(t) + s * dx, Y(y) + s * dy]], state: "muted", width: 1.8 });
    }
  }
  const walk = (y0, id, state) => {
    const h = T / 1200;
    const pts = [[X(0), Y(y0)]];
    let y = y0;
    let here = y0;
    let inside = true;
    for (let k = 0; k < 1200; k++) {
      const t = k * h;
      if (t >= end - 1e-9) break;
      const a = f(t, y);
      const b = f(t + h / 2, y + (h / 2) * a);
      const c = f(t + h / 2, y + (h / 2) * b);
      const d = f(t + h, y + h * c);
      y += (h / 6) * (a + 2 * b + 2 * c + d);
      here = y;
      if (y < lo || y > hi) inside = false;
      if (inside && k % 6 === 5) pts.push([X(t + h), Y(y)]);
    }
    if (pts.length > 1) prims.push({ k: "path", id, points: pts, state, width: 4 });
    prims.push({ k: "dot", id: `${id}a`, x: pts[0][0], y: pts[0][1], r: 6, state });
    const last = pts[pts.length - 1];
    prims.push({ k: "dot", id: `${id}b`, x: last[0], y: last[1], r: 6, state });
    return here;
  };
  const first = walk(start, "one", "path");
  const second = walk(Math.min(hi, start + gap), "two", "active");
  const d0 = Math.min(hi, start + gap) - start;
  const d1 = Math.abs(second - first);
  prims.push({ k: "path", id: "ax", points: [[40, 16], [40, 366], [540, 366]], state: "muted", width: 1.4 });
  for (let k = 0; k <= 4; k++) {
    prims.push({ k: "text", id: `u${k}`, x: 40 + 125 * k, y: 386, text: show((T * k) / 4, 1), size: 13, state: "muted" });
    prims.push({ k: "text", id: `v${k}`, x: 32, y: Y(lo + ((hi - lo) * k) / 4) + 4, text: show(lo + ((hi - lo) * k) / 4, 1), size: 13, state: "muted", anchor: "end" });
  }
  const say = d0 < 1e-9 ? "Both start at the upper edge." : d1 > 1.02 * d0 ? "The neighbours have parted." : d1 < 0.98 * d0 ? "The neighbours have come together." : "The gap is what it was.";
  return {
    prims,
    caption: `Starts at ${show(start, 2)} and ${show(start + d0, 2)}. After ${show(end, 1)} units of time the gap is ${d1 >= 0.01 || d1 === 0 ? show(d1, 2) : "less than 0.01"}. ${say}`,
    panels: [
      { label: "gap at the start", value: show(d0, 2) },
      { label: "gap now", value: d1 > 9999 ? "huge" : show(d1, 4) },
      { label: "factor", value: d0 < 1e-9 ? "none" : show(d1 / d0, 3) },
    ],
  };
}
/* end of neighbours */

/* Latecomer: a quantity runs after the outside with the time constant tau; below, the weights of the past days. */
function latecomer(p) {
  const tau = num(p.tau, 10, 0.5, 40);
  const day = num(p.day, 30, 1, 60);
  const wave = (P) => (t) => 12 + 6 * Math.sin((2 * Math.PI * t) / P);
  const RULES = {
    spell: { f: (t) => (t < 10 ? 6 : t < 25 ? 16 : t < 40 ? 7 : 14), start: 6 },
    ramp: { f: (t) => 3 + 0.25 * t, start: 3 },
    fast: { f: wave(4), start: 12 },
    slow: { f: wave(50), start: 12 },
  };
  const { f, start } = RULES[p.weather] ? RULES[p.weather] : RULES.spell;
  const X = (t) => 40 + (500 * t) / 60;
  const Y = (v) => 262 - (246 * v) / 20;
  const N = 2400;
  const h = 60 / N;
  const step = Math.exp(-h / tau);
  const outside = [];
  const inside = [[X(0), Y(start)]];
  let y = start;
  let now = start;
  for (let k = 0; k < N; k++) {
    const mid = f((k + 0.5) * h);
    y = mid + (y - mid) * step;
    if (k % 6 === 5) inside.push([X((k + 1) * h), Y(y)]);
    if (Math.abs((k + 1) * h - day) < h / 2 + 1e-9) now = y;
  }
  for (let k = 0; k <= 1200; k++) outside.push([X(k / 20), Y(f(k / 20 + 1e-6))]);
  const B = 366;
  const w = (t) => B - 78 * Math.exp((t - day) / tau);
  const past = [[X(0), B]];
  for (let k = 0; k <= 120; k++) past.push([X((day * k) / 120), w((day * k) / 120)]);
  past.push([X(day), B]);
  const prims = [
    { k: "path", id: "weights", points: past, closed: true, fill: true, state: "path", width: 1.5 },
    { k: "path", id: "outside", points: outside, state: "compare", width: 2.6 },
    { k: "path", id: "inside", points: inside, state: "path", width: 4 },
    { k: "path", id: "now", points: [[X(day), 16], [X(day), B]], state: "active", width: 1.8, dashed: true },
    { k: "dot", id: "dot", x: X(day), y: Y(now), r: 6.5, state: "active" },
    { k: "path", id: "ax", points: [[40, 16], [40, 262], [540, 262]], state: "muted", width: 1.4 },
    { k: "path", id: "ax2", points: [[40, B], [540, B]], state: "muted", width: 1.4 },
    { k: "text", id: "tw", x: 48, y: 290, text: "weight of the past days", size: 13, state: "muted", anchor: "start" },
  ];
  for (let v = 0; v <= 20; v += 5) prims.push({ k: "text", id: `v${v}`, x: 32, y: Y(v) + 4, text: String(v), size: 13, state: "muted", anchor: "end" });
  for (let t = 0; t <= 60; t += 10) prims.push({ k: "text", id: `t${t}`, x: X(t), y: 385, text: String(t), size: 13, state: "muted" });
  const out = f(day - 1e-6);
  const gap = now - out;
  const say = Math.abs(gap) < 0.05 ? "Inside and outside agree." : gap < 0 ? "Inside it is colder, so it warms up." : "Inside it is warmer, so it cools down.";
  return {
    prims,
    caption: `Day ${show(day, 0)}, time constant ${show(tau, 1)} days. Outside ${show(out, 1)}, inside ${show(now, 1)}. ${say} The last ${tau === 1 ? "day carries" : `${show(tau, 1)} days carry`} ${day >= tau ? "63" : show(100 * (1 - Math.exp(-day / tau)), 0)} per cent of the weight.`,
    panels: [
      { label: "outside", value: show(out, 1) },
      { label: "inside", value: show(now, 1) },
      { label: "inside minus outside", value: show(gap, 1) },
    ],
  };
}
/* end of latecomer */

/* Closer: the two roots of r² + c r + k in the plane, and beside them the motion that starts at 1. */
function closer(p) {
  const c = num(p.c, 1.2, -1, 6);
  const k = num(p.k, 1, -1, 6);
  const v = num(p.v, 0, -4, 4);
  const under = (c * c) / 4 - k;
  const tie = Math.abs(under) < 1e-9;
  const m = -c / 2;
  const w = Math.sqrt(Math.abs(under));
  let move;
  if (tie) move = (t) => (1 + (v - m) * t) * Math.exp(m * t);
  else if (under > 0) {
    const share = (v - (m - w)) / (2 * w);
    move = (t) => share * Math.exp((m + w) * t) + (1 - share) * Math.exp((m - w) * t);
  } else move = (t) => Math.exp(m * t) * (Math.cos(w * t) + ((v - m) / w) * Math.sin(w * t));
  const PX = (x) => 172 + 27 * Math.max(-5.6, Math.min(1.9, x));
  const PY = (y) => 191 - 27 * y;
  const X = (t) => 272 + (268 * t) / 12;
  const Y = (y) => 191 - 88 * y;
  const prims = [
    { k: "path", id: "re", points: [[20, 191], [226, 191]], state: "muted", width: 1.4 },
    { k: "path", id: "im", points: [[172, 110], [172, 272]], state: "muted", width: 1.4 },
    { k: "text", id: "tr", x: 123, y: 96, text: "the two roots", size: 13, state: "muted" },
    { k: "path", id: "tx", points: [[272, 191], [540, 191]], state: "muted", width: 1.4 },
    { k: "path", id: "ty", points: [[272, 22], [272, 360]], state: "muted", width: 1.4 },
    { k: "text", id: "tm", x: 406, y: 384, text: "time, 0 to 12", size: 13, state: "muted" },
  ];
  for (const n of [-4, -2]) prims.push({ k: "text", id: `re${n}`, x: PX(n), y: 209, text: String(n).replace("-", "−"), size: 12, state: "muted" });
  for (const n of [-2, 2]) prims.push({ k: "text", id: `im${n}`, x: 180, y: PY(n) + 4, text: n > 0 ? "2i" : "−2i", size: 12, state: "muted", anchor: "start" });
  for (const n of [-1, 1]) prims.push({ k: "text", id: `ty${n}`, x: 264, y: Y(n) + 4, text: n > 0 ? "1" : "−1", size: 12, state: "muted", anchor: "end" });
  const roots = under > 0 && !tie ? [[m + w, 0], [m - w, 0]] : tie ? [[m, 0]] : [[m, w], [m, -w]];
  roots.forEach(([x, y], i) => prims.push({ k: "dot", id: `r${i}`, x: PX(x), y: PY(y), r: 7, state: x > 1e-9 ? "compare" : "active" }));
  const points = [];
  for (let j = 0; j <= 600; j++) {
    const y = move(j / 50);
    if (Math.abs(y) > 1.9) break;
    points.push([X(j / 50), Y(y)]);
  }
  prims.push({ k: "path", id: "move", points, state: "path", width: 4 });
  prims.push({ k: "dot", id: "start", x: X(0), y: Y(1), r: 6, state: "path" });
  const steady = c > 0 && k > 0;
  let calm = "never";
  if (steady) {
    let last = 0;
    for (let j = 0; j <= 20000; j++) if (Math.abs(move(j / 100)) > 0.02) last = j / 100;
    calm = last < 199 ? show(last, 1) : "after more than 200";
  }
  let kind;
  if (steady) kind = tie ? "The two roots have met. This is the critical friction." : under > 0 ? "Two real roots: no swinging. The one nearer to 0 decides how long it takes." : "Two complex roots: it swings, and the real part says how fast that dies out.";
  else if (k === 0 && c >= 0) kind = v === 0 ? "Nothing pulls, so it stays where it is." : c > 0 ? "Nothing pulls it back. It comes to rest somewhere else." : "Nothing pulls and nothing brakes. It goes on for ever.";
  else if (c === 0 && k > 0) kind = "It swings for ever.";
  else if (k <= 0) kind = "It runs away, unless the start is exactly right.";
  else kind = under < 0 ? "It swings and grows." : "It runs away.";
  const say = under > 0 && !tie ? `${show(m + w, 2)} and ${show(m - w, 2)}` : tie ? `${show(m, 2)}, twice` : `${show(m + 0, 2)} ± ${show(w, 2)}i`;
  return {
    prims,
    caption: `Friction ${show(c, 2)}, pull ${show(k, 2)}, start at 1 with the speed ${show(v, 1)}. ${kind}`,
    panels: [
      { label: "roots", value: say },
      { label: "critical friction", value: k > 0 ? show(2 * Math.sqrt(k), 2) : "none" },
      { label: "below 2 per cent from", value: calm },
    ],
  };
}
/* end of closer */

/* In step: a swing with its own pace 1 and quality Q, pushed from rest with the pace r. */
function instep(p) {
  const r = num(p.r, 0.9, 0.1, 2.5);
  const q = num(p.q, 10, 0.5, 30);
  const gain = (x) => 1 / Math.hypot(1 - x * x, x / q);
  const g = gain(r);
  const late = Math.atan2(r / q, 1 - r * r);
  const a = -1 / (2 * q);
  const under = 1 - a * a;
  const w = Math.sqrt(Math.abs(under));
  const y0 = -g * Math.cos(late);
  const v0 = -g * r * Math.sin(late);
  let own;
  if (Math.abs(under) < 1e-9) own = (t) => (y0 + (v0 - a * y0) * t) * Math.exp(a * t);
  else if (under > 0) own = (t) => Math.exp(a * t) * (y0 * Math.cos(w * t) + ((v0 - a * y0) / w) * Math.sin(w * t));
  else own = (t) => Math.exp(a * t) * (y0 * Math.cosh(w * t) + ((v0 - a * y0) / w) * Math.sinh(w * t));
  const move = (t) => g * Math.cos(r * t - late) + own(t);
  const X = (x) => 66 + (250 * x) / 2.5;
  let top = 1.2;
  for (let j = 1; j <= 500; j++) top = Math.max(top, gain(j / 200));
  const Y = (v) => 172 - (138 * v) / top;
  const prims = [
    { k: "path", id: "gx", points: [[66, 172], [322, 172]], state: "muted", width: 1.4 },
    { k: "path", id: "gy", points: [[66, 26], [66, 172]], state: "muted", width: 1.4 },
    { k: "path", id: "one", points: [[66, Y(1)], [316, Y(1)]], state: "muted", width: 1, dashed: true },
    { k: "text", id: "gn", x: 74, y: 28, text: "gain", size: 13, state: "muted", anchor: "start" },
    { k: "text", id: "gt", x: 60, y: Y(top) + 12, text: show(top, 1), size: 12, state: "muted", anchor: "end" },
    { k: "text", id: "g1", x: 60, y: Y(1) + 4, text: "1", size: 12, state: "muted", anchor: "end" },
  ];
  for (const n of [1, 2]) prims.push({ k: "text", id: `gx${n}`, x: X(n), y: 189, text: String(n), size: 12, state: "muted" });
  prims.push({ k: "text", id: "gp", x: 322, y: 189, text: "pace", size: 12, state: "muted", anchor: "end" });
  const curve = [];
  for (let j = 0; j <= 500; j++) curve.push([X(j / 200), Y(j ? gain(j / 200) : 1)]);
  prims.push({ k: "path", id: "gain", points: curve, state: "done", width: 3 });
  prims.push({ k: "dot", id: "here", x: X(r), y: Y(g), r: 7, state: "active" });
  const cx = 446;
  const cy = 98;
  const ring = [];
  for (let j = 0; j <= 72; j++) ring.push([cx + 62 * Math.cos((j * Math.PI) / 36), cy + 62 * Math.sin((j * Math.PI) / 36)]);
  prims.push({ k: "path", id: "ring", points: ring, closed: true, state: "muted", width: 1.2 });
  prims.push({ k: "path", id: "push", points: [[cx, cy], [cx + 62, cy]], state: "compare", width: 4 });
  prims.push({ k: "dot", id: "pushtip", x: cx + 62, y: cy, r: 5, state: "compare" });
  prims.push({ k: "path", id: "answer", points: [[cx, cy], [cx + 62 * Math.cos(late), cy + 62 * Math.sin(late)]], state: "path", width: 4 });
  prims.push({ k: "dot", id: "tip", x: cx + 62 * Math.cos(late), y: cy + 62 * Math.sin(late), r: 6, state: "path" });
  prims.push({ k: "text", id: "tp", x: cx + 70, y: cy - 8, text: "push", size: 13, state: "compare", anchor: "start" });
  prims.push({ k: "text", id: "ta", x: cx + 80 * Math.cos(late) - (late > 1.2 ? 6 : 0), y: cy + 80 * Math.sin(late) + (late < 0.35 ? 18 : 5), text: "answer", size: 13, state: "path", anchor: late > 2.2 ? "end" : late > 1.2 ? "middle" : "start" });
  const end = 40 * Math.PI;
  let high = 1;
  const values = [];
  for (let j = 0; j <= 1600; j++) {
    const v = move((end * j) / 1600);
    values.push(v);
    high = Math.max(high, Math.abs(v));
  }
  const T = (j) => 46 + (494 * j) / 1600;
  const V = (v) => 298 - (72 * v) / high;
  prims.push({ k: "path", id: "tx", points: [[46, 298], [540, 298]], state: "muted", width: 1.4 });
  prims.push({ k: "path", id: "fp", points: values.map((_, j) => [T(j), V(Math.cos((r * end * j) / 1600))]), state: "compare", width: 1.2, opacity: 0.6 });
  prims.push({ k: "path", id: "move", points: values.map((v, j) => [T(j), V(v)]), state: "path", width: 2.8 });
  prims.push({ k: "text", id: "hi", x: 40, y: V(high) + 5, text: show(high, 1), size: 12, state: "muted", anchor: "end" });
  prims.push({ k: "text", id: "ti", x: 293, y: 392, text: "time: twenty of its own swings", size: 13, state: "muted" });
  const degrees = (late * 180) / Math.PI;
  let say;
  if (q < 0.7072) say = "So much friction that there is no resonance.";
  else if (Math.abs(r - 1) < 0.005) say = "In step. Only the friction holds the push.";
  else if (g > 2) say = "Nearly in step: a small push makes a large swing.";
  else if (degrees < 45) say = "Slow: the answer goes with the push. The spring rules.";
  else if (degrees > 135) say = "Quick: the answer goes against the push. The mass rules.";
  else say = "In between: the answer comes about a quarter turn late.";
  return {
    prims,
    caption: `Pace ${show(r, 2)} of its own, quality ${show(q, 1)}. ${say}`,
    panels: [
      { label: "gain", value: show(g, 2) },
      { label: "late by", value: `${show(degrees, 0)} degrees` },
      { label: "largest swing so far", value: show(high === 1 ? Math.max(...values.map(Math.abs)) : high, 2) },
    ],
  };
}
/* end of instep */

/* A brook under a storm: the rain, the answer of the brook run backwards from t, and the flow. */
function storm(p) {
  const tau = num(p.tau, 1, 0.5, 2.5);
  const t = num(p.day, 2, 0.1, 10);
  const hour = 1 / 24;
  const rains = {
    storm: [[0, 3, 20]],
    hour: [[0, hour, 60 / hour]],
    bursts: [[0, 0.5, 60], [2, 2.5, 60]],
  };
  const rain = rains[p.rain] || rains.storm;
  const kick = (u) => (u > 0 ? (u / (tau * tau)) * Math.exp(-u / tau) : 0);
  const upTo = (u) => (u > 0 ? 1 - (1 + u / tau) * Math.exp(-u / tau) : 0);
  const flow = (x) => rain.reduce((sum, [a, b, r]) => sum + (10000 / 86400) * r * (upTo(x - a) - upTo(x - b)), 0);
  const X = (d) => 48 + 49 * d;
  const R = (v) => 166 - 1.9 * Math.min(v, 68);
  const H = (v) => 166 - (118 * v * tau) / 0.38;
  const F = (v) => 366 - 27 * v;
  const prims = [];
  for (const [i, [a, b, r]] of rain.entries()) {
    const left = X(a);
    const right = Math.max(X(b), left + 4);
    prims.push({ k: "path", id: `rain${i}`, points: [[left, 166], [left, R(r)], [right, R(r)], [right, 166]], closed: true, fill: true, state: "compare", width: 1.6 });
  }
  for (const [i, [a, b]] of rain.entries()) {
    const to = Math.min(b, t);
    if (to <= a) continue;
    const area = [[X(a), 166]];
    for (let j = 0; j <= 80; j++) {
      const u = a + ((to - a) * j) / 80;
      area.push([X(u), H(kick(t - u))]);
    }
    area.push([X(to), 166]);
    prims.push({ k: "path", id: `share${i}`, points: area, closed: true, fill: true, state: "active", width: 1 });
  }
  const mirror = [];
  for (let j = 0; j <= 240; j++) {
    const u = (t * j) / 240;
    mirror.push([X(u), H(kick(t - u))]);
  }
  prims.push({ k: "path", id: "mirror", points: mirror, state: "active", width: 3 });
  prims.push({ k: "path", id: "gx", points: [[48, 166], [540, 166]], state: "muted", width: 1.4 });
  prims.push({ k: "path", id: "now", points: [[X(t), 30], [X(t), F(flow(t))]], state: "muted", width: 1.4, dashed: true });
  prims.push({ k: "text", id: "tr", x: 540, y: 28, text: "the rain", size: 14, state: "compare", anchor: "end" });
  prims.push({ k: "text", id: "tm", x: 540, y: 47, text: "the answer, run backwards", size: 14, state: "active", anchor: "end" });
  prims.push({ k: "path", id: "fx", points: [[48, 366], [540, 366]], state: "muted", width: 1.4 });
  prims.push({ k: "path", id: "fy", points: [[48, 222], [48, 366]], state: "muted", width: 1.4 });
  prims.push({ k: "path", id: "bed", points: [[48, F(2)], [540, F(2)]], state: "warn", width: 1.8, dashed: true });
  prims.push({ k: "text", id: "tb", x: 540, y: F(2) - 7, text: "the bed is full", size: 13, state: "warn", anchor: "end" });
  for (const v of [0, 2, 4]) prims.push({ k: "text", id: `f${v}`, x: 41, y: F(v) + 5, text: String(v), size: 12, state: "muted", anchor: "end" });
  for (let d = 0; d <= 10; d += 2) {
    prims.push({ k: "text", id: `d${d}`, x: X(d), y: 183, text: String(d), size: 12, state: "muted" });
    prims.push({ k: "text", id: `e${d}`, x: X(d), y: 383, text: String(d), size: 12, state: "muted" });
  }
  prims.push({ k: "text", id: "un", x: 56, y: 226, text: "flow, m³/s", size: 13, state: "muted", anchor: "start" });
  prims.push({ k: "text", id: "da", x: 293, y: 402, text: "days", size: 13, state: "muted" });
  const whole = [];
  const past = [];
  let top = 0;
  let when = 0;
  for (let j = 0; j <= 1000; j++) {
    const x = j / 100;
    const v = flow(x);
    if (v > top) {
      top = v;
      when = x;
    }
    if (j % 4 === 0) whole.push([X(x), F(v)]);
    if (j % 2 === 0 && x <= t) past.push([X(x), F(v)]);
  }
  past.push([X(t), F(flow(t))]);
  prims.push({ k: "path", id: "whole", points: whole, state: "muted", width: 1.6 });
  prims.push({ k: "path", id: "past", points: past, state: "path", width: 3.2 });
  prims.push({ k: "dot", id: "here", x: X(t), y: F(flow(t)), r: 6.5, state: "path" });
  const last = rain[rain.length - 1][1];
  let say;
  if (top > 2) say = "At its highest the water leaves the bed.";
  else if (t > last && t < when) say = "The rain has stopped, and the brook still rises.";
  else say = "The water stays in the bed.";
  return {
    prims,
    caption: `Day ${show(t, 1)}, clock of the brook ${show(tau, 1)} ${tau === 1 ? "day" : "days"}. ${say}`,
    panels: [
      { label: "flow now", value: `${show(flow(t), 2)} m³/s` },
      { label: "highest", value: `${show(top, 2)} m³/s` },
      { label: "on day", value: show(when, 1) },
    ],
  };
}
/* end of storm */

/* A sleeping drug in two stores: the state on the map at the left, blood and muscles over time at the right. */
function sleeper(p) {
  const mode = ["one", "five", "drip"].includes(p.plan) ? p.plan : "one";
  const t = num(p.minute, 0, 0, 150);
  const after = (x, y, s) => {
    const c1 = (4 * x - y) / 24;
    const c2 = (4 * x + 5 * y) / 24;
    const q = Math.exp(-0.25 * s);
    const r = Math.exp(-0.01 * s);
    return [5 * c1 * q + c2 * r, -4 * c1 * q + 4 * c2 * r];
  };
  const doses = [[0, 100, 0]];
  if (mode === "five") {
    for (let k = 1; k < 5; k++) {
      const [from, x, y] = doses[k - 1];
      let lo = 0;
      let hi = 120;
      for (let i = 0; i < 50; i++) {
        const mid = (lo + hi) / 2;
        if (after(x, y, mid)[0] > 30) lo = mid;
        else hi = mid;
      }
      const [, rest] = after(x, y, lo);
      doses.push([from + lo, 130, rest]);
    }
  }
  const state = (s) => {
    if (mode === "drip") return [40, 128 * (1 - Math.exp(-0.05 * s))];
    let k = 0;
    while (k < doses.length - 1 && doses[k + 1][0] <= s) k += 1;
    return after(doses[k][1], doses[k][2], s - doses[k][0]);
  };
  const MX = (x) => 46 + 1.55 * x;
  const MY = (y) => 340 - 1.62 * y;
  const TX = (s) => 312 + 1.6 * s;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const word = (id, x, y, text, tone, size, anchor) => prims.push({ k: "text", id, x, y, text, state: tone, size, anchor });
  line("mx", [[46, 340], [262, 340]], "muted", 1.4);
  line("my", [[46, 340], [46, 50]], "muted", 1.4);
  line("slow", [[46, 340], [MX(44), MY(176)]], "active", 2.4);
  line("awake", [[MX(30), 340], [MX(30), 50]], "warn", 1.6, true);
  line("tx", [[312, 340], [552, 340]], "muted", 1.4);
  line("ty", [[312, 340], [312, 50]], "muted", 1.4);
  line("limit", [[312, MY(30)], [552, MY(30)]], "warn", 1.6, true);
  for (const v of [0, 30, 100]) {
    word(`a${v}`, MX(v), 358, String(v), "muted", 12);
    word(`b${v}`, 39, MY(v) + 4, String(v), "muted", 12, "end");
    word(`c${v}`, 305, MY(v) + 4, String(v), "muted", 12, "end");
  }
  for (const v of [0, 50, 100, 150]) word(`s${v}`, TX(v), 358, String(v), "muted", 12);
  word("lx", 154, 380, "in the blood", "muted", 13);
  word("ly", 12, 38, "in the muscles", "muted", 13, "start");
  word("lt", 432, 380, "minutes", "muted", 13);
  word("ls", MX(46), MY(176) + 1, "slow line", "active", 13, "start");
  const track = [];
  const blood = [];
  const muscle = [];
  for (const [k, [from]] of doses.entries()) {
    const to = Math.min(t, k + 1 < doses.length ? doses[k + 1][0] - 1e-9 : t);
    if (to < from) continue;
    const steps = Math.max(1, Math.ceil((to - from) * 4));
    for (let i = 0; i <= steps; i++) {
      const s = from + ((to - from) * i) / steps;
      const [x, y] = state(s);
      track.push([MX(x), MY(y)]);
      blood.push([TX(s), MY(x)]);
      muscle.push([TX(s), MY(y)]);
    }
  }
  if (t > 0) {
    line("track", track, "path", 3);
    line("muscle", muscle, "compare", 2.2);
    line("blood", blood, "path", 3.2);
  }
  const [x, y] = state(t);
  prims.push({ k: "dot", id: "now", x: MX(x), y: MY(y), r: 6, state: "path" });
  prims.push({ k: "dot", id: "nowb", x: TX(t), y: MY(x), r: 4.5, state: "path" });
  prims.push({ k: "dot", id: "nowm", x: TX(t), y: MY(y), r: 4, state: "compare" });
  const asleep = x > 30.0001;
  const given = mode === "drip" ? 40 + 2 * t + 128 * (1 - Math.exp(-0.05 * t)) : 100 * doses.filter((d) => d[0] <= t).length;
  const panels = [
    { label: "in the blood", value: show(x, 1) },
    { label: "in the muscles", value: show(y, 1) },
    { label: "given so far", value: show(given, 0) },
    { label: "the patient", value: asleep ? "asleep" : "awake" },
  ];
  let caption;
  if (mode === "drip") {
    caption = `The pump gives ${show(2 + 6.4 * Math.exp(-0.05 * t), 1)} per minute. Of this, 2 replace what the liver breaks down, and the rest goes into the muscles.`;
  } else {
    const k = doses.filter((d) => d[0] <= t).length;
    const since = t - doses[k - 1][0];
    const slow = ((4 * doses[k - 1][1] + 5 * doses[k - 1][2]) / 24) * Math.exp(-0.01 * since);
    const ago = show(since, 0);
    caption = `Dose ${k}, ${ago} ${ago === "1" ? "minute" : "minutes"} ago. The slow part of the blood is ${show(slow, 1)}, the quick part ${show(x - slow, 1)}.`;
  }
  return { prims, caption, panels };
}
/* end of sleeper */

/* Trace and determinant on a chart, and the map of a matrix that has them. */
function atlas(p) {
  const T = Math.round(10 * num(p.trace, -1, -4, 4)) / 10;
  const D = Math.round(10 * num(p.det, 2, -2, 4)) / 10;
  const CX = (t) => 146 + 28.5 * t;
  const CY = (d) => 252 - 46 * d;
  const MX = (x) => 435 + 62 * x;
  const MY = (y) => 206 - 62 * y;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const word = (id, x, y, text, tone, size, anchor) => prims.push({ k: "text", id, x, y, text, state: tone, size, anchor });
  prims.push({ k: "path", id: "safe", points: [[CX(-4), CY(0)], [CX(0), CY(0)], [CX(0), CY(4)], [CX(-4), CY(4)]], closed: true, fill: true, state: "done", width: 0.5 });
  line("tx", [[CX(-4), CY(0)], [CX(4), CY(0)]], "muted", 1.6);
  line("dy", [[CX(0), CY(-2)], [CX(0), CY(4)]], "muted", 1.6);
  const bow = [];
  for (let i = 0; i <= 80; i++) bow.push([CX(-4 + i / 10), CY((-4 + i / 10) ** 2 / 4)]);
  line("bow", bow, "compare", 2.2);
  word("l1", CX(-1.42), CY(2.9), "stable spiral", "muted", 12);
  word("l2", CX(1.5), CY(2.9), "unstable spiral", "muted", 12);
  word("l3", CX(-2.7), CY(0.3), "stable node", "muted", 12);
  word("l4", CX(2.65), CY(0.3), "unstable node", "muted", 12);
  word("l5", CX(-2), CY(-1.2), "saddle", "muted", 12);
  word("l6", CX(2), CY(-1.2), "saddle", "muted", 12);
  word("lt", CX(4), CY(0) + 17, "trace", "muted", 12, "end");
  word("ld", CX(0), CY(4) - 10, "determinant", "muted", 12);
  prims.push({ k: "path", id: "frame", points: [[MX(-2), MY(-2)], [MX(2), MY(-2)], [MX(2), MY(2)], [MX(-2), MY(2)]], closed: true, state: "muted", width: 1.2 });
  word("lm", MX(0), MY(2) - 10, "the map", "muted", 12);
  const m = T / 2;
  const gap = Math.round(100 * (T * T - 4 * D)) / 100;
  const w = Math.sqrt(Math.abs(gap)) / 2;
  const at = (x, y, s) => {
    const c = gap > 0 ? Math.cosh(w * s) : gap < 0 ? Math.cos(w * s) : 1;
    const q = gap > 0 ? Math.sinh(w * s) / w : gap < 0 ? Math.sin(w * s) / w : s;
    const e = Math.exp(m * s);
    return [e * (x * c + (y - m * x) * q), e * (y * c + (-D * x + T * y - m * y) * q)];
  };
  const lines = [];
  if (gap >= 0) {
    for (const z of gap > 0 ? [m - w, m + w] : [m]) lines.push([z, 2 / Math.max(1, Math.abs(z))]);
  }
  for (const [i, [z, r]] of lines.entries()) line(`own${i}`, [[MX(-r), MY(-z * r)], [MX(r), MY(z * r)]], "active", 2.4);
  const inside = ([x, y]) => Math.abs(x) <= 2 && Math.abs(y) <= 2;
  for (let k = 0; k < 12; k++) {
    const far = [0.65, 1.15, 1.7][k % 3];
    const turn = ((30 * k + 12) * Math.PI) / 180;
    const x = far * Math.cos(turn);
    const y = far * Math.sin(turn);
    const track = [];
    for (const way of [-1, 1]) {
      const part = [];
      for (let i = way > 0 ? 1 : 0; i <= 260; i++) {
        const spot = at(x, y, way * i * 0.03);
        if (!inside(spot)) break;
        part.push([MX(spot[0]), MY(spot[1])]);
      }
      if (way < 0) part.reverse();
      track.push(...part);
    }
    if (track.length > 1) line(`p${k}`, track, "path", 1.7);
    const dx = y;
    const dy = -D * x + T * y;
    const long = Math.hypot(dx, dy);
    if (long < 0.05) continue;
    const ux = dx / long;
    const uy = -dy / long;
    const px = MX(x);
    const py = MY(y);
    prims.push({ k: "path", id: `h${k}`, points: [[px + 6 * ux, py + 6 * uy], [px - 4 * ux - 4 * uy, py - 4 * uy + 4 * ux], [px - 4 * ux + 4 * uy, py - 4 * uy - 4 * ux]], closed: true, fill: true, state: "path", width: 2 });
  }
  prims.push({ k: "dot", id: "rest", x: MX(0), y: MY(0), r: 4.5, state: "warn" });
  prims.push({ k: "dot", id: "here", x: CX(T), y: CY(D), r: 6.5, state: "warn" });
  let kind;
  let caption;
  const good = T < 0;
  if (D < 0) {
    kind = "saddle";
    caption = "One eigenvalue on each side of zero. In along one line, out along the other. No trace can repair this.";
  } else if (D === 0) {
    kind = "on the edge";
    caption = "An eigenvalue is zero. A whole line of points is at rest. The lens cannot decide here.";
  } else if (T === 0) {
    kind = "centre";
    caption = "Round and round. In a law that is not linear, the part that the lens leaves out decides.";
  } else if (gap < 0) {
    kind = good ? "stable spiral" : "unstable spiral";
    caption = good ? "It turns, and each turn is smaller than the one before." : "It turns, and each turn is larger than the one before.";
  } else {
    kind = good ? "stable node" : "unstable node";
    caption = good ? "Everything comes in without turning, at the end along the line of the slower motion." : "Everything goes out without turning, at the end along the line of the quicker motion.";
    if (gap === 0) caption = good ? "The two lines have become one. A little more determinant, and it turns." : "The two lines have become one. A little more determinant, and it turns outwards.";
  }
  const eigen = gap >= 0 ? (gap === 0 ? show(m, 2) + " twice" : `${show(m - w, 2)}, ${show(m + w, 2)}`) : `${T === 0 ? "" : show(m, 2) + " "}± ${show(w, 2)} i`;
  const part = (v, name) => (Math.abs(v) === 1 ? "" : show(Math.abs(v), 1)) + name;
  let sum = D === 0 ? "" : (D > 0 ? "−" : "") + part(D, "x");
  if (T !== 0) sum += sum === "" ? (T < 0 ? "−" : "") + part(T, "y") : (T < 0 ? " − " : " + ") + part(T, "y");
  if (sum === "") sum = "0";
  const panels = [
    { label: "the law", value: `x′ = y, y′ = ${sum}` },
    { label: "eigenvalues", value: eigen },
    { label: "the kind", value: kind },
  ];
  return { prims, caption, panels };
}
/* end of atlas */

/* An epidemic: shares over time at the left, the path on the map of s and i at the right. */
function outbreak(p) {
  const R = Math.round(10 * num(p.ratio, 2.5, 0.5, 6)) / 10;
  const safe = Math.round(num(p.safe, 0, 0, 90));
  const s0 = 1 - safe / 100;
  const TX = (t) => 40 + 1.25 * t;
  const TY = (v) => 340 - 280 * v;
  const MX = (s) => 320 + 230 * s;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const word = (id, x, y, text, tone, size, anchor) => prims.push({ k: "text", id, x, y, text, state: tone, size, anchor });
  const seed = 0.001;
  let s = s0 - seed * s0;
  let i = seed;
  const all = [];
  let top = [0, i];
  const h = 0.05;
  const rule = (u, v) => [-R * u * v, R * u * v - v];
  for (let n = 0; n <= 800; n++) {
    if (n % 4 === 0) all.push([n * h, s, i]);
    if (i > top[1]) top = [n * h, i];
    const a = rule(s, i);
    const b = rule(s + (h * a[0]) / 2, i + (h * a[1]) / 2);
    s += h * b[0];
    i += h * b[1];
  }
  let last = 0;
  for (let k = 0; k < 4000; k++) last = s0 * Math.exp(-R * (s0 - last));
  if (R * s0 <= 1) last = s0;
  const wave = all.filter((q) => q[0] <= 16);
  line("tx", [[TX(0), TY(0)], [TX(160), TY(0)]], "muted", 1.4);
  line("ty", [[TX(0), TY(0)], [TX(0), TY(1)]], "muted", 1.4);
  line("mx", [[MX(0), TY(0)], [MX(1), TY(0)]], "muted", 1.4);
  line("my", [[MX(0), TY(0)], [MX(0), TY(1)]], "muted", 1.4);
  line("full", [[MX(1), TY(0)], [MX(0), TY(1)]], "muted", 1, true);
  for (const v of [0, 50, 100]) {
    word(`a${v}`, 34, TY(v / 100) + 4, String(v), "muted", 12, "end");
    word(`b${v}`, MX(v / 100), 358, String(v), "muted", 12);
  }
  for (const v of [0, 50, 100, 150]) word(`t${v}`, TX(v), 358, String(v), "muted", 12);
  word("lt", TX(80), 380, "days", "muted", 13);
  word("ls", MX(0.5), 380, "can still catch it, %", "muted", 13);
  word("li", MX(0) + 6, TY(1) + 2, "ill, %", "muted", 13, "start");
  if (R > 1) {
    line("edge", [[MX(1 / R), TY(0)], [MX(1 / R), TY(1 - 1 / R)]], "warn", 1.8, true);
    line("level", [[TX(0), TY(1 / R)], [TX(160), TY(1 / R)]], "warn", 1.4, true);
  }
  line("s", wave.map((q) => [TX(10 * q[0]), TY(q[1])]), "path", 2.8);
  line("r", wave.map((q) => [TX(10 * q[0]), TY(1 - q[1] - q[2])]), "done", 2.2);
  line("i", wave.map((q) => [TX(10 * q[0]), TY(q[2])]), "compare", 3);
  line("way", all.map((q) => [MX(q[1]), TY(q[2])]), "compare", 3);
  prims.push({ k: "dot", id: "from", x: MX(s0), y: TY(seed), r: 5, state: "path" });
  prims.push({ k: "dot", id: "to", x: MX(all[all.length - 1][1]), y: TY(all[all.length - 1][2]), r: 5, state: "done" });
  const now = R * s0;
  const hit = 100 * (s0 - last);
  const panels = [
    { label: "one ill person infects, at the start", value: show(now, 2) },
    { label: "at the peak", value: now > 1.001 ? `${show(100 * (s0 - (1 + Math.log(now)) / R), 1)} % ill` : "no peak" },
    { label: "infected in the end", value: now > 1.001 ? `${show(hit, 1)} %` : "a few cases" },
    { label: "safe share needed", value: R > 1 ? `${show(100 * (1 - 1 / R), 0)} %` : "none" },
  ];
  let caption;
  if (now <= 1.001) caption = "Each ill person infects at most one other. The spark goes out.";
  else {
    const extra = 100 * (1 / R - last);
    caption = `The number of ill people turns when only ${show(100 / R, 0)} % can still catch it (dashed). After that another ${show(extra, 1)} % are infected on the way down.`;
  }
  return { prims, caption, panels };
}
/* end of outbreak */

/* A walk along a law: three laws, four methods, any number of steps. */
function walker(p) {
  const law = ["comet", "follower", "planet"].includes(p.law) ? p.law : "comet";
  const how = ["euler", "midpoint", "rk", "repair"].includes(p.how) ? p.how : "euler";
  const n = Math.round(num(p.steps, 10, 4, 100));
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const word = (id, x, y, text, tone, size, anchor) => prims.push({ k: "text", id, x, y, text, state: tone, size, anchor });
  const level = (t) => 3 + 2 * Math.sin(t);
  const rules = {
    comet: (t, s) => [-8.9 / Math.sqrt(Math.max(s[0], 1e-9))],
    follower: (t, s) => [-20 * (s[0] - level(t))],
    planet: (t, s) => {
      const c = Math.hypot(s[0], s[1]) ** 3;
      return [s[2], s[3], -s[0] / c, -s[1] / c];
    },
  };
  const rule = rules[law];
  const start = { comet: [9], follower: [5], planet: [1, 0, 0, 1] }[law];
  const end = { comet: 2, follower: 6, planet: 2 * Math.PI }[law];
  const add = (s, h, k) => s.map((v, j) => v + h * k[j]);
  const one = (name, t, s, h) => {
    const a = rule(t, s);
    if (name === "euler") return add(s, h, a);
    const b = rule(t + h / 2, add(s, h / 2, a));
    if (name === "midpoint") return add(s, h, b);
    const c = rule(t + h / 2, add(s, h / 2, b));
    const d = rule(t + h, add(s, h, c));
    return s.map((v, j) => v + (h / 6) * (a[j] + 2 * b[j] + 2 * c[j] + d[j]));
  };
  const mended = (t, s, h) => {
    if (law === "follower") return [(s[0] + 20 * h * level(t + h)) / (1 + 20 * h)];
    if (law === "comet") return [Math.max(s[0] ** 1.5 - 13.35 * h, 0) ** (2 / 3)];
    const a = rule(t, s);
    const u = s[2] + h * a[2];
    const v = s[3] + h * a[3];
    return [s[0] + h * u, s[1] + h * v, u, v];
  };
  const h = end / n;
  const bad = (s) => !s.every(Number.isFinite) || Math.hypot(s[0], s[1] || 0) > 1e6;
  let s = start.slice();
  const walk = [[0, s]];
  let gone = "";
  for (let k = 0; k < n; k++) {
    const t = k * h;
    s = how === "repair" ? mended(t, s, h) : one(how, t, s, h);
    if (bad(s)) {
      gone = "out of sight";
      break;
    }
    walk.push([t + h, s]);
    if (law === "comet" && s[0] <= 0) {
      gone = "through the Sun";
      break;
    }
  }
  const truth = [];
  let q = start.slice();
  const fine = 1200;
  for (let k = 0; k <= fine; k++) {
    const t = (end * k) / fine;
    if (k % 6 === 0) truth.push([t, law === "comet" ? [(27 - 13.35 * t) ** (2 / 3)] : law === "planet" ? [Math.cos(t), Math.sin(t)] : q]);
    if (law === "follower") q = one("rk", t, q, end / fine);
  }
  const last = truth[truth.length - 1][1];
  const box = { comet: [-4, 9.6], follower: [-2, 8] }[law];
  const X = law === "planet" ? (v) => 290 + 62 * v[1][0] : (v) => 50 + (490 * v[0]) / end;
  const Y = law === "planet" ? (v) => 190 - 62 * v[1][1] : (v) => 355 - (330 * (v[1][0] - box[0])) / (box[1] - box[0]);
  const inside = (v) => X(v) > 8 && X(v) < 572 && Y(v) > 8 && Y(v) < 372;
  if (law === "planet") {
    prims.push({ k: "dot", id: "sun", x: 290, y: 190, r: 8, state: "active" });
  } else {
    const zero = Y([0, [0]]);
    line("ax", [[50, zero], [548, zero]], "muted", 1.4);
    line("ay", [[50, 20], [50, 355]], "muted", 1.4);
    for (const v of law === "comet" ? [0, 3, 6, 9] : [0, 3, 6]) word(`y${v}`, 42, Y([0, [v]]) + 4, String(v), "muted", 12, "end");
    for (const v of law === "comet" ? [1, 2] : [2, 4, 6]) word(`x${v}`, X([v, [0]]), zero + 18, String(v), "muted", 12);
    word("name", 58, 26, law === "comet" ? "distance from the Sun" : "the follower", "muted", 13, "start");
  }
  line("truth", truth.map((v) => [X(v), Y(v)]), "path", 3);
  const shown = [];
  for (const v of walk) {
    if (!inside(v)) break;
    shown.push(v);
  }
  if (shown.length > 1) line("walk", shown.map((v) => [X(v), Y(v)]), "compare", 1.8);
  shown.forEach((v, k) => prims.push({ k: "dot", id: `d${k}`, x: X(v), y: Y(v), r: 3.6, state: "compare" }));
  const tip = walk[walk.length - 1][1];
  const miss = law === "planet" ? Math.hypot(tip[0] - 1, tip[1]) : Math.abs(tip[0] - last[0]);
  const lost = gone !== "" || miss > 1000;
  const asks = n * { euler: 1, midpoint: 2, rk: 4, repair: 1 }[how];
  const digits = miss >= 1 ? 2 : miss >= 0.01 ? 3 : miss >= 0.0001 ? 5 : 7;
  const panels = [
    { label: "questions", value: String(asks) },
    { label: "miss at the end", value: gone || (miss > 1000 ? "more than 1,000" : show(miss, digits)) },
  ];
  if (law === "follower") panels.push({ label: "one step in quick clocks", value: show((20 * end) / n, 2) });
  if (law === "planet") panels.push({ label: "distance after one round", value: show(Math.hypot(tip[0], tip[1]), 3) });
  if (law === "comet") panels.push({ label: "one step", value: `${show(365.25 * h, 1)} days` });
  const repairs = {
    comet: "Euler with the unknown r to the power 3/2. Its rate never changes, so nothing is missed.",
    follower: "The rate is asked at the end of the step. The walk is calm for every step.",
    planet: "The velocity is changed first, then the place moves with the new one.",
  };
  const plain = {
    comet: "The comet gets faster all the time. Whoever asks too early is too slow.",
    follower: "The quick clock is 0.05. What counts is the step in units of it.",
    planet: "One round. The truth is the circle.",
  };
  const caption = lost ? (law === "comet" ? "The step was too long near the Sun." : "The walk has exploded.") : how === "repair" ? repairs[law] : plain[law];
  return { prims, caption, panels };
}
/* end of walker */

/* A curve under the heat equation or the wave equation, as a sum of pure shapes. */
function bender(p) {
  const law = p.law === "wave" ? "wave" : "heat";
  const from = ["cold", "spot", "pluck", "two"].includes(p.from) ? p.from : "spot";
  const time = num(p.time, 0.05, 0, 1.5);
  const count = Math.round(num(p.shapes, 40, 1, 60));
  const forms = {
    cold: () => 1,
    spot: (x) => Math.exp(-((x - 0.3) ** 2) / (2 * 0.05 ** 2)),
    pluck: (x) => (x < 0.2 ? x / 0.2 : (1 - x) / 0.8),
    two: (x) => 0.7 * Math.sin(Math.PI * x) + 0.4 * Math.sin(4 * Math.PI * x),
  };
  const f = forms[from];
  const cuts = 1200;
  const share = [];
  for (let n = 1; n <= count; n++) {
    let sum = 0;
    for (let k = 0; k < cuts; k++) {
      const x = (k + 0.5) / cuts;
      sum += f(x) * Math.sin(n * Math.PI * x);
    }
    share.push((2 * sum) / cuts);
  }
  const left = (n, t) => (law === "heat" ? Math.exp(-n * n * t) : Math.cos(2 * Math.PI * n * t));
  const height = (x, t) => share.reduce((s, b, k) => s + b * left(k + 1, t) * Math.sin((k + 1) * Math.PI * x), 0);
  const X = (x) => 40 + 500 * x;
  const Y = (u) => 215 - 140 * u;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const curve = (id, fn, tone, width, dashed) => {
    const points = [];
    for (let k = 0; k <= 250; k++) points.push([X(k / 250), Y(fn(k / 250))]);
    line(id, points, tone, width, dashed);
  };
  line("rest", [[X(0), Y(0)], [X(1), Y(0)]], "muted", 1.4);
  curve("start", (x) => (x === 0 || x === 1 ? 0 : f(x)), "muted", 1.8, true);
  curve("first", (x) => share[0] * left(1, time) * Math.sin(Math.PI * x), "compare", 1.8);
  curve("now", (x) => height(x, time), "active", 3.4);
  const soon = law === "heat" ? 0.03 : 0.015;
  for (let k = 1; k < 12; k++) {
    const x = k / 12;
    const a = Y(height(x, time));
    const go = 3 * (Y(height(x, time + soon)) - a);
    if (Math.abs(go) < 9) continue;
    const b = a + Math.max(-80, Math.min(80, go));
    const way = Math.sign(b - a);
    line(`a${k}`, [[X(x), a], [X(x), b]], "path", 2.2);
    line(`h${k}`, [[X(x) - 5, b - 7 * way], [X(x), b], [X(x) + 5, b - 7 * way]], "path", 2.2);
  }
  for (const x of [0, 1]) prims.push({ k: "dot", id: `e${x}`, x: X(x), y: Y(0), r: 5, state: "done" });
  prims.push({ k: "text", id: "w", x: X(1), y: 398, text: law === "heat" ? "time in clocks of the broadest shape" : "time in rounds, once there and back", state: "muted", size: 12.5, anchor: "end" });
  const said = {
    heat: "Every place runs after the mean of its neighbours. Sharp bends go first, and in the end only the broadest shape is left.",
    wave: "The same bend is now a pull. Nothing is lost: after one round the start is back.",
  };
  return {
    prims,
    caption: said[law],
    panels: [
      { label: "height in the middle", value: show(height(0.5, time), 3) },
      { label: "factor of shape 1", value: show(left(1, time), 3) },
      { label: "factor of shape 3", value: show(left(3, time), 3) },
      { label: "shapes in the sum", value: String(count) },
    ],
  };
}
/* end of bender */

/* A story as one stream in and one stream out: their crossing, and the way there. */
function bookkeeper(p) {
  const enter = ["none", "steady", "each", "room"].includes(p.enter) ? p.enter : "steady";
  const leave = ["none", "steady", "each", "surface", "ceiling"].includes(p.leave) ? p.leave : "each";
  const size = num(p.size, 5, 0, 10);
  const start = num(p.start, 20, 0, 100);
  const comes = {
    none: () => 0,
    steady: () => size,
    each: (x) => (size * x) / 50,
    room: (x) => (size * x * (100 - x)) / 2500,
  }[enter];
  const goes = {
    none: () => 0,
    steady: (x) => (x > 0 ? 5 : 0),
    each: (x) => x / 10,
    surface: (x) => 5 * Math.cbrt((Math.max(x, 0) / 50) ** 2),
    ceiling: (x) => Math.min(7, x / 5),
  }[leave];
  const drift = (x) => comes(x) - goes(x);
  const X = (x) => 34 + 2.2 * x;
  const Y = (v) => 340 - 24 * v;
  const T = (t) => 316 + 5 * t;
  const Z = (x) => 340 - 2.4 * x;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, anchor) => prims.push({ k: "text", id, x, y, text: said, state: "muted", size: 12.5, anchor: anchor || "middle" });
  line("a", [[X(0), Y(12.4)], [X(0), Y(0)], [X(100), Y(0)]], "muted", 1.4);
  line("b", [[T(0), Z(124)], [T(0), Z(0)], [T(48), Z(0)]], "muted", 1.4);
  const stream = (id, fn, tone, dashed) => {
    const points = [];
    for (let k = 0; k <= 200; k++) {
      const v = fn(k / 2);
      if (v > 12.2) break;
      points.push([X(k / 2), Y(v)]);
    }
    if (points.length > 1) line(id, points, tone, 3, dashed);
  };
  stream("in", comes, "done", false);
  stream("out", goes, "warn", true);
  const rests = [];
  for (let k = 0; k < 997; k++) {
    let a = (k * 120) / 997;
    let b = ((k + 1) * 120) / 997;
    if (drift(a) * drift(b) > -1e-20) continue;
    const steady = drift(a) > 0;
    for (let i = 0; i < 40; i++) {
      const m = (a + b) / 2;
      if (drift(m) * drift(a) > 0) a = m;
      else b = m;
    }
    if (a <= 0.2 || a > 100) continue;
    rests.push(`${show(a, 1)} ${steady ? "(steady)" : "(watershed)"}`);
    prims.push({ k: "dot", id: `r${k}`, x: X(a), y: Y(comes(a)), r: 6, state: steady ? "active" : "new" });
    line(`l${k}`, [[T(0), Z(a)], [T(48), Z(a)]], "muted", 1.2, true);
  }
  let still = 0;
  for (let k = 1; k <= 100; k++) {
    if (Math.abs(drift(k)) > 1e-9) continue;
    still++;
    if (drift(k - 0.5) * drift(k + 0.5) > 1e-9) rests.push(`${k} (from one side only)`);
  }
  if (still > 5) rests.splice(0, rests.length, "a whole stretch");
  for (let k = 1; k < 10; k++) {
    const x = 10 * k;
    const push = drift(x);
    if (Math.abs(push) < 0.05) continue;
    const way = Math.sign(push);
    const long = Math.min(17, 5 + 4 * Math.abs(push));
    line(`g${k}`, [[X(x) - (way * long) / 2, 356], [X(x) + (way * long) / 2, 356]], "path", 2);
    line(`h${k}`, [[X(x) + (way * long) / 2 - 5 * way, 352], [X(x) + (way * long) / 2, 356], [X(x) + (way * long) / 2 - 5 * way, 360]], "path", 2);
  }
  const way = [[T(0), Z(start)]];
  let x = start;
  let end = null;
  const h = 0.05;
  for (let i = 1; i <= 960; i++) {
    const k1 = drift(x);
    const k2 = drift(Math.max(x + h * k1, 0));
    x += (h * (k1 + k2)) / 2;
    if (x <= 0.0005) {
      if (end === null && leave !== "each" && leave !== "ceiling" && start > 0) end = i * h;
      x = 0;
    }
    if (x > 122) break;
    way.push([T(i * h), Z(x)]);
  }
  line("way", way, "active", 3.4);
  prims.push({ k: "dot", id: "s", x: X(start), y: Y(0), r: 5.5, state: "active" });
  prims.push({ k: "dot", id: "t", x: T(0), y: Z(start), r: 5.5, state: "active" });
  text("u", X(50), 392, "amount x");
  text("v", T(24), 392, "time");
  text("w", X(0) + 6, 38, "streams", "start");
  text("z", T(0) + 6, 38, "amount", "start");
  for (const v of [0, 50, 100]) text(`x${v}`, X(v), 374, String(v));
  for (const v of [50, 100]) text(`y${v}`, T(0) - 6, Z(v) + 4, String(v), "end");
  for (const v of [0, 20, 40]) text(`t${v}`, T(v), 358, String(v));
  const last = x > 122 ? "grows without end" : end !== null && x === 0 ? `0, reached at ${show(end, 1)}` : show(x, 1);
  const near = drift(start);
  return {
    prims,
    caption: Math.abs(near) < 1e-9 ? "At this start both streams are equal, so nothing moves." : near > 0 ? "At the start more comes in than goes out, so the amount grows." : "At the start more goes out than comes in, so the amount falls.",
    panels: [
      { label: "in, at the start", value: show(comes(start), 2) },
      { label: "out, at the start", value: show(goes(start), 2) },
      { label: "states of rest above 0", value: rests.join(", ") || "none" },
      { label: "after 48 units of time", value: last },
    ],
  };
}
/* end of bookkeeper */

/* A swimmer in a channel whose water runs out to sea: two arrows added at every place. */
function bather(p) {
  const heading = num(p.heading, 0, -40, 90);
  const own = num(p.own, 0.8, 0.2, 1.6);
  const top = num(p.top, 1.2, 0, 2.5);
  const X = (x) => 205 + 8.6 * x;
  const Y = (y) => 366 - 3.9 * y;
  const stream = (x) => (Math.abs(x) < 10 ? top * (1 - (x * x) / 100) : 0);
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, anchor) => prims.push({ k: "text", id, x, y, text: said, state: "muted", size: 13, anchor: anchor || "middle" });
  const arrow = (id, x, y, dx, dy, tone, width) => {
    const long = Math.hypot(dx, dy);
    if (long < 2) return;
    const head = Math.min(7, 0.6 * long);
    const a = Math.atan2(dy, dx);
    line(id, [[x, y], [x + dx, y + dy]], tone, width);
    line(`${id}h`, [-1, 0, 1].map((s) => (s ? [x + dx - head * Math.cos(a + s * 0.45), y + dy - head * Math.sin(a + s * 0.45)] : [x + dx, y + dy])), tone, width);
  };
  line("beach", [[14, Y(0)], [396, Y(0)]], "warn", 6);
  text("b", 205, Y(0) + 24, "beach");
  for (const x of [-10, 10]) line(`e${x}`, [[X(x), Y(0)], [X(x), 14]], "muted", 1.3, true);
  for (const x of [-8, -4, 0, 4, 8]) for (const y of [8, 26, 44, 62, 80]) arrow(`f${x}_${y}`, X(x), Y(y), 0, -20 * stream(x), "path", 2);
  const a = (heading * Math.PI) / 180;
  const along = own * Math.cos(a);
  const back = own * Math.sin(a);
  const h = 0.05;
  let x = 0;
  let y = 30;
  let t = 0;
  let far = 30;
  let free = null;
  let home = null;
  const way = [[X(0), Y(30)]];
  const spots = [];
  while (t < 300 && home === null) {
    if (free === null && x >= 10 - 1e-9) free = t;
    if (free === null) {
      y += h * (stream(x + (h * along) / 2) - back);
      x += h * along;
    } else {
      y -= h * own;
    }
    t += h;
    far = Math.max(far, y);
    if (y <= 0) {
      y = 0;
      home = t;
    }
    if (y > 90) break;
    way.push([X(x), Y(y)]);
    if (Math.abs(t / 10 - Math.round(t / 10)) < h / 25) spots.push([X(x), Y(y)]);
  }
  line("way", way, "active", 3.4);
  spots.slice(0, 40).forEach((s, i) => prims.push({ k: "dot", id: `s${i}`, x: s[0], y: s[1], r: 3.6, state: "active" }));
  prims.push({ k: "dot", id: "start", x: X(0), y: Y(30), r: 6.5, state: "active" });
  const cx = 486;
  const cy = 200;
  const k = 46;
  arrow("own", cx, cy, k * along, k * back, "done", 3);
  arrow("sea", cx + k * along, cy + k * back, 0, -k * top, "path", 3);
  arrow("sum", cx, cy, k * along, k * (back - top), "active", 3.4);
  prims.push({ k: "dot", id: "c", x: cx, y: cy, r: 4.5, state: "muted" });
  text("t1", 486, 330, "in the middle:");
  text("t2", 486, 348, "own arrow + sea");
  const sum = back - top;
  return {
    prims,
    caption: free === null ? (home === null ? (sum < -1e-9 ? "The swimmer is carried out to sea." : "The swimmer stays where they are.") : "The swimmer gets home against the current.") : "The swimmer leaves the channel at its edge and swims home in still water.",
    panels: [
      { label: "out of the channel after", value: free === null ? "never" : `${show(free, 1)} s` },
      { label: "furthest from the beach", value: y > 90 ? "more than 90 m" : `${show(far, 1)} m` },
      { label: "on the beach after", value: home === null ? "never" : `${show(home, 0)} s` },
    ],
  };
}
/* end of bather */

/* A path from A to B that can be bent, and the sum of field times small step along it. */
function towpath(p) {
  const kind = Math.round(num(p.field, 1, 1, 3));
  const bend = num(p.bend, -0.8, -1.6, 1.6);
  const t = num(p.t, 1, 0, 1);
  const hole = 0.45;
  const X = (x) => 190 + 66 * x;
  const Y = (y) => 168 - 66 * y;
  const rules = {
    1: (x, y) => [1 + 0.45 * y, 0],
    2: (x, y) => [0.9 * Math.cos(1.3 * x), 0.9 * y],
    3: (x, y) => {
      const v = y - hole;
      const rr = x * x + v * v;
      return [-v / rr, x / rr];
    },
  };
  const rule = rules[kind];
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, anchor, tone) => prims.push({ k: "text", id, x, y, text: said, state: tone || "muted", size: 13, anchor: anchor || "middle" });
  const arrow = (id, x, y, dx, dy, tone, width) => {
    const long = Math.hypot(dx, dy);
    if (long < 2) return;
    const head = Math.min(6, 0.6 * long);
    const a = Math.atan2(dy, dx);
    line(id, [[x, y], [x + dx, y + dy]], tone, width);
    line(`${id}h`, [-1, 0, 1].map((s) => (s ? [x + dx - head * Math.cos(a + s * 0.45), y + dy - head * Math.sin(a + s * 0.45)] : [x + dx, y + dy])), tone, width);
  };
  for (let i = -2; i <= 2; i += 1) {
    for (let j = -2; j <= 2; j += 1) {
      const x = 1.1 * i;
      const y = 0.95 * j;
      const [u, v] = rule(x, y);
      const s = Math.min(1, 1.5 / Math.max(1e-9, Math.hypot(u, v)));
      arrow(`f${i}_${j}`, X(x), Y(y), 21 * s * u, -21 * s * v, "path", 2);
    }
  }
  if (kind === 3) prims.push({ k: "dot", id: "hole", x: X(0), y: Y(hole), r: 8, state: "warn" });
  const at = (s) => [-2 + 4 * s, 4 * bend * s * (1 - s)];
  const n = 1000;
  const sums = [0];
  for (let k = 1; k <= n; k += 1) {
    const [a, b] = at((k - 1) / n);
    const [c, d] = at(k / n);
    const [u, v] = rule((a + c) / 2, (b + d) / 2);
    sums.push(sums[k - 1] + u * (c - a) + v * (d - b));
  }
  const now = Math.round(t * n);
  const way = (from, to) => {
    const out = [];
    for (let k = from; k <= to; k += 10) {
      const [x, y] = at(k / n);
      out.push([X(x), Y(y)]);
    }
    return out;
  };
  line("rest", way(0, n), "muted", 2, true);
  if (now >= 10) line("way", way(0, now - (now % 10)), "active", 3.6);
  const [px, py] = at(now / n);
  prims.push({ k: "dot", id: "you", x: X(px), y: Y(py), r: 7, state: "active" });
  prims.push({ k: "dot", id: "A", x: X(-2), y: Y(0), r: 5.5, state: "muted" });
  prims.push({ k: "dot", id: "B", x: X(2), y: Y(0), r: 5.5, state: "muted" });
  text("ta", X(-2) - 14, Y(0) + 5, "A", "end");
  text("tb", X(2) + 14, Y(0) + 5, "B", "start");
  // the sum so far, drawn over the time
  const gx = (s) => 392 + 168 * s;
  const low = Math.min(...sums, 0);
  const high = Math.max(...sums, 0);
  const top = Math.max(4.4, high);
  const bottom = Math.min(kind === 3 ? -4.4 : -1.2, low);
  const gy = (v) => 62 + (210 * (top - v)) / (top - bottom);
  line("zero", [[gx(0), gy(0)], [gx(1), gy(0)]], "muted", 1.4);
  line("axis", [[gx(0), 56], [gx(0), 278]], "muted", 1.4);
  const graph = (from, to) => {
    const out = [];
    for (let k = from; k <= to; k += 10) out.push([gx(k / n), gy(sums[k])]);
    return out;
  };
  line("all", graph(0, n), "muted", 1.8, true);
  if (now >= 10) line("sum", graph(0, now - (now % 10)), "active", 3.4);
  prims.push({ k: "dot", id: "g", x: gx(now / n), y: gy(sums[now]), r: 6, state: "active" });
  text("tg", 476, 40, "the sum so far");
  text("t0", gx(0) - 8, gy(0) + 5, "0", "end");
  text("t1", gx(1), gy(0) + 18, "B", "middle");
  const end = sums[n];
  const long = way(0, n).reduce((s, q, i, all) => (i ? s + Math.hypot(q[0] - all[i - 1][0], q[1] - all[i - 1][1]) : 0), 0) / 66;
  const said = {
    1: "The lake: the total depends on the way.",
    2: "There is a height behind this field: at B the sum is always the same.",
    3: bend > hole ? "The path passes above the hole." : "The path passes below the hole.",
  }[kind];
  return {
    prims,
    caption: said,
    panels: [
      { label: "sum so far", value: show(sums[now], 2) },
      { label: "total from A to B", value: show(end, 2) },
      { label: "length of the path", value: show(long, 2) },
    ],
  };
}
/* end of towpath */

/* A patch of floats, a cork with a cross and a thin stick, carried by a field with a given growth, turning and stretching. */
function flotilla(p) {
  const grow = num(p.grow, -0.3, -1, 1);
  const turn = num(p.turn, 1, -2, 2);
  const stretch = num(p.stretch, 0, 0, 1);
  const t = num(p.t, 0.6, 0, 1);
  const J = [[grow / 2, stretch - turn / 2], [stretch + turn / 2, grow / 2]];
  const after = (s) => {
    // the exponential of J times s: J is grow/2 plus a matrix whose square is a number
    const q = stretch * stretch - (turn * turn) / 4;
    const w = Math.sqrt(Math.abs(q));
    const c = q >= 0 ? Math.cosh(w * s) : Math.cos(w * s);
    const d = w < 1e-6 ? s : (q >= 0 ? Math.sinh(w * s) : Math.sin(w * s)) / w;
    const e = Math.exp((grow * s) / 2);
    return [[e * c, e * d * J[0][1]], [e * d * J[1][0], e * c]];
  };
  const M = after(t);
  const go = (m, x, y) => [m[0][0] * x + m[0][1] * y, m[1][0] * x + m[1][1] * y];
  const X = (x) => 204 + 62 * x;
  const Y = (y) => 200 - 62 * y;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, anchor, tone) => prims.push({ k: "text", id, x, y, text: said, state: tone || "muted", size: 13, anchor: anchor || "middle" });
  const arrow = (id, x, y, dx, dy, tone, width) => {
    const long = Math.hypot(dx, dy);
    if (long < 2) return;
    const head = Math.min(6, 0.6 * long);
    const a = Math.atan2(dy, dx);
    line(id, [[x, y], [x + dx, y + dy]], tone, width);
    line(`${id}h`, [-1, 0, 1].map((s) => (s ? [x + dx - head * Math.cos(a + s * 0.45), y + dy - head * Math.sin(a + s * 0.45)] : [x + dx, y + dy])), tone, width);
  };
  for (let i = -3; i <= 3; i += 1) {
    for (let j = -3; j <= 3; j += 1) {
      const [u, v] = go(J, 0.95 * i, 0.95 * j);
      arrow(`f${i}_${j}`, X(0.95 * i), Y(0.95 * j), 8.5 * u, -8.5 * v, "path", 1.8);
    }
  }
  const half = 0.6;
  const corners = [[1, 1], [-1, 1], [-1, -1], [1, -1], [1, 1]].map(([a, b]) => [half * a, half * b]);
  line("old", corners.map(([a, b]) => [X(a), Y(b)]), "muted", 1.8, true);
  line("new", corners.map(([a, b]) => go(M, a, b)).map(([a, b]) => [X(a), Y(b)]), "active", 3.4);
  for (let i = -2; i <= 2; i += 1) {
    for (let j = -2; j <= 2; j += 1) {
      const [a, b] = go(M, (half * i) / 2, (half * j) / 2);
      prims.push({ k: "dot", id: `d${i}_${j}`, x: X(a), y: Y(b), r: 3.6, state: "active" });
    }
  }
  // on the right: the cork with its cross, and the stick
  const cork = (turn / 2) * t;
  const [sx, sy] = go(M, 1, 0);
  const stick = Math.atan2(sy, sx);
  const rod = (id, cy, a, r, tone, width, dashed) => line(id, [[490 - r * Math.cos(a), cy + r * Math.sin(a)], [490 + r * Math.cos(a), cy - r * Math.sin(a)]], tone, width, dashed);
  rod("c0", 104, 0, 52, "muted", 1.6, true);
  rod("c1", 104, cork + Math.PI / 2, 46, "done", 3);
  rod("c2", 104, cork, 46, "done", 3.6);
  prims.push({ k: "dot", id: "c3", x: 490, y: 104, r: 9, state: "done" });
  prims.push({ k: "dot", id: "c4", x: 490 + 46 * Math.cos(cork), y: 104 - 46 * Math.sin(cork), r: 5, state: "active" });
  text("tc", 490, 176, "cork with a cross");
  rod("s0", 274, 0, 60, "muted", 1.6, true);
  rod("s1", 274, stick, 56, "compare", 4.4);
  prims.push({ k: "dot", id: "s2", x: 490 + 56 * Math.cos(stick), y: 274 - 56 * Math.sin(stick), r: 5, state: "compare" });
  text("ts", 490, 346, "thin stick");
  text("tp", 204, 397, "the patch, now and at the start");
  const area = M[0][0] * M[1][1] - M[0][1] * M[1][0];
  const degrees = (a) => `${show((a * 180) / Math.PI, 0)}°`;
  const parts = [];
  if (grow > 0) parts.push("the patch grows");
  if (grow < 0) parts.push("the patch shrinks");
  if (turn > 0) parts.push("the cork turns against the clock");
  if (turn < 0) parts.push("the cork turns with the clock");
  if (stretch > 0) parts.push("everything gets longer along one diagonal");
  const said = parts.length ? parts.join(", ") : "nothing moves";
  return {
    prims,
    caption: `${said[0].toUpperCase()}${said.slice(1)}.`,
    panels: [
      { label: "area of the patch", value: show(area, 2) },
      { label: "turn of the cork", value: degrees(cork) },
      { label: "turn of the stick", value: degrees(stick) },
    ],
  };
}
/* end of flotilla */

/* A net between two fixed ends in an even stream, a growing stream or the field of a spring: what goes through the opening and through the net. */
function netting(p) {
  const which = Math.round(num(p.field, 1, 1, 3));
  const bulge = num(p.bulge, 1.2, -2, 2.4);
  const tilt = (num(p.tilt, 0, -60, 60) * Math.PI) / 180;
  const spring = [1.55, 0];
  const field = (x, y) => {
    if (which === 1) return [1, 0];
    if (which === 2) return [1 + 0.4 * x, 0];
    const u = x - spring[0];
    const v = y - spring[1];
    const q = u * u + v * v;
    return [u / q, v / q];
  };
  const turn = (x, y) => [x * Math.cos(tilt) - y * Math.sin(tilt), x * Math.sin(tilt) + y * Math.cos(tilt)];
  const net = (b, n) => {
    const pts = [];
    for (let k = 0; k <= n; k += 1) {
      const t = Math.PI * (k / n - 0.5);
      pts.push(turn(b * Math.cos(t), Math.sin(t)));
    }
    return pts;
  };
  const flow = (pts) => {
    let sum = 0;
    for (let k = 1; k < pts.length; k += 1) {
      const [a, b] = pts[k - 1];
      const [c, d] = pts[k];
      if (which === 3) {
        // for the spring the flow through a piece is the angle that it fills
        const [ux, uy, vx, vy] = [a - spring[0], b - spring[1], c - spring[0], d - spring[1]];
        sum += Math.atan2(ux * vy - uy * vx, ux * vx + uy * vy);
      } else {
        const [f, g] = field((a + c) / 2, (b + d) / 2);
        sum += f * (d - b) - g * (c - a);
      }
    }
    return sum;
  };
  const X = (x) => 190 + 74 * x;
  const Y = (y) => 194 - 74 * y;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, anchor, tone) => prims.push({ k: "text", id, x, y, text: said, state: tone || "muted", size: 13, anchor: anchor || "middle" });
  const arrow = (id, x, y, dx, dy, tone, width) => {
    const long = Math.hypot(dx, dy);
    if (long < 2.5) return;
    const head = Math.min(7, 0.6 * long);
    const a = Math.atan2(dy, dx);
    line(id, [[x, y], [x + dx, y + dy]], tone, width);
    line(`${id}h`, [-1, 0, 1].map((s) => (s ? [x + dx - head * Math.cos(a + s * 0.45), y + dy - head * Math.sin(a + s * 0.45)] : [x + dx, y + dy])), tone, width);
  };
  for (let i = 0; i < 10; i += 1) {
    for (let j = 0; j < 7; j += 1) {
      const x = -2.3 + 0.78 * i;
      const y = -2.34 + 0.78 * j;
      const [f, g] = field(x, y);
      const size = Math.hypot(f, g);
      const fit = Math.min(1, 1.5 / size) * 24;
      if (which !== 3 || Math.hypot(x - spring[0], y - spring[1]) > 0.35) arrow(`f${i}_${j}`, X(x), Y(y), f * fit, -g * fit, "path", 1.6);
    }
  }
  const mouth = net(0, 60);
  const cloth = net(bulge, 120);
  line("mouth", [mouth[0], mouth[60]].map(([a, b]) => [X(a), Y(b)]), "muted", 3, true);
  line("cloth", cloth.map(([a, b]) => [X(a), Y(b)]), "active", 4);
  const n = 12;
  const some = net(bulge, n);
  for (let k = 0; k < n; k += 1) {
    const t = Math.PI * ((k + 0.5) / n - 0.5);
    const [x, y] = turn(bulge * Math.cos(t), Math.sin(t));
    const dx = some[k + 1][0] - some[k][0];
    const dy = some[k + 1][1] - some[k][1];
    const long = Math.hypot(dx, dy) || 1;
    const [f, g] = field(x, y);
    const through = Math.max(-1.7, Math.min(1.7, (f * dy - g * dx) / long)) * 34;
    arrow(`n${k}`, X(x), Y(y), (through * dy) / long, (through * dx) / long, through > 0 ? "done" : "warn", 2.8);
  }
  if (which === 3) prims.push({ k: "dot", id: "s", x: X(spring[0]), y: Y(spring[1]), r: 7, state: "compare" });
  for (const k of [0, 60]) prims.push({ k: "dot", id: `e${k}`, x: X(mouth[k][0]), y: Y(mouth[k][1]), r: 6, state: "muted" });
  text("t1", 290, 396, "dashed: the straight opening. Thick: the net between the same two ends");
  const first = flow(mouth);
  const second = flow(cloth);
  const made = second - first;
  const same = Math.abs(made) < 0.005;
  const said = [
    "An even stream. Nothing is made anywhere, and the net gets what the opening gets.",
    "The stream grows on its way to the right, so the space between makes something of its own.",
    same ? "The spring is not between the opening and the net. Both get the same." : "The spring is between the opening and the net. The difference is the whole view, 2π.",
  ][which - 1];
  const clean = (v) => show(Math.abs(v) < 0.005 ? 0 : v, 2);
  return {
    prims,
    caption: said,
    panels: [
      { label: "through the opening", value: clean(first) },
      { label: "through the net", value: clean(second) },
      { label: "difference", value: clean(made) },
    ],
  };
}
/* end of netting */

/* A field on a rectangle that is cut into patches: what each small walk brings, their sum, and the walk along the rim. */
function quilt(p) {
  const which = Math.round(num(p.field, 1, 1, 3));
  const n = Math.round(num(p.patches, 3, 1, 8));
  const cx = num(p.centre, 1.55, -0.85, 4.75);
  const cy = 1.37;
  const field = (x, y) => (which === 1 ? [-y / 2, x / 2] : [0.9 * Math.sin(1.6 * y), 0.9 * Math.sin(1.35 * x)]);
  const gain = (x, y) => (which === 1 ? 1 : which === 2 ? 1.215 * Math.cos(1.35 * x) - 1.44 * Math.cos(1.6 * y) : 0);
  const along = (a, b) => {
    if (which === 3) {
      // for the whirl the sum along a straight piece is the angle under which one sees it from the centre
      const [ux, uy, vx, vy] = [a[0] - cx, a[1] - cy, b[0] - cx, b[1] - cy];
      return Math.atan2(ux * vy - uy * vx, ux * vx + uy * vy);
    }
    let sum = 0;
    for (let k = 0; k < 24; k += 1) {
      const t = (k + 0.5) / 24;
      const [f, g] = field(a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]));
      sum += (f * (b[0] - a[0]) + g * (b[1] - a[1])) / 24;
    }
    return sum;
  };
  const round = (x, y, w, h) => along([x, y], [x + w, y]) + along([x + w, y], [x + w, y + h]) + along([x + w, y + h], [x, y + h]) + along([x, y + h], [x, y]);
  const X = (x) => 86 + 102 * x;
  const Y = (y) => 344 - 102 * y;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, size, tone) => prims.push({ k: "text", id, x, y, text: said, state: tone || "muted", size: size || 13, anchor: "middle" });
  const arrow = (id, x, y, dx, dy, tone, width) => {
    const a = Math.atan2(dy, dx);
    const head = Math.min(9, 0.55 * Math.hypot(dx, dy));
    line(id, [[x, y], [x + dx, y + dy]], tone, width);
    line(`${id}h`, [-1, 0, 1].map((s) => (s ? [x + dx - head * Math.cos(a + s * 0.45), y + dy - head * Math.sin(a + s * 0.45)] : [x + dx, y + dy])), tone, width);
  };
  const clean = (v, digits) => show(Math.abs(v) < 0.5 * 10 ** -digits ? 0 : v, digits);
  const w = 4 / n;
  const h = 3 / n;
  let sum = 0;
  let guess = 0;
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < n; j += 1) {
      const value = round(i * w, j * h, w, h);
      sum += value;
      guess += gain((i + 0.5) * w, (j + 0.5) * h) * w * h;
      const tone = Math.abs(value) < 0.005 ? "muted" : value > 0 ? "done" : "warn";
      const m = 5;
      line(`c${i}_${j}`, [[X(i * w) + m, Y(j * h) - m], [X((i + 1) * w) - m, Y(j * h) - m], [X((i + 1) * w) - m, Y((j + 1) * h) + m], [X(i * w) + m, Y((j + 1) * h) + m], [X(i * w) + m, Y(j * h) - m]], tone, tone === "muted" ? 1.2 : 2.2);
      text(`t${i}_${j}`, X((i + 0.5) * w), Y((j + 0.5) * h), clean(value, 2), n > 6 ? 11 : 14, tone);
    }
  }
  line("rim", [[X(0), Y(0)], [X(4), Y(0)], [X(4), Y(3)], [X(0), Y(3)], [X(0), Y(0)]], "active", 4);
  arrow("a1", X(1.7), Y(0), 60, 0, "active", 4);
  arrow("a2", X(4), Y(1.2), 0, -60, "active", 4);
  arrow("a3", X(2.3), Y(3), -60, 0, "active", 4);
  arrow("a4", X(0), Y(1.8), 0, 60, "active", 4);
  if (which === 3) prims.push({ k: "dot", id: "centre", x: X(cx), y: Y(cy), r: 7, state: "compare" });
  text("say", 290, 384, which === 3 ? "the dot is the centre of the whirl" : "in each patch: what the small walk round it brings", 13);
  const rim = round(0, 0, 4, 3);
  const within = cx > 0 && cx < 4;
  const said = [
    "The field that counts area. Each patch brings its area, and the rim brings all of it: 4 times 3.",
    "Some patches bring a gain and others a loss. What is left of them all is the walk along the rim.",
    within ? "Only the patch with the centre brings anything. At the centre itself the bracket does not exist." : "The centre is outside. Now every patch brings 0, and so does the rim.",
  ][which - 1];
  return {
    prims,
    caption: said,
    panels: [
      { label: "sum of all patches", value: clean(sum, 2) },
      { label: "walk along the rim", value: clean(rim, 2) },
      { label: "bracket × area, added up", value: clean(guess, 2) },
    ],
  };
}
/* end of quilt */

/* A road of cells and its ledger: each cell gets what crosses its left border and loses what crosses its right one. */
function ledger(p) {
  const rule = Math.round(num(p.rule, 3, 1, 3));
  const minutes = num(p.time, 0, 0, 30);
  const n = 20 * Math.round(num(p.cells, 40, 20, 80) / 20);
  const fine = rule === 3 ? 4 : 1; // the road is worked out on finer cells and shown on the chosen ones
  const dx = 10 / n / fine;
  const calm = rule === 3 ? 15 : 0;
  const [from, to] = [[1, 3], [4, 6], [7, 9]][rule - 1];
  let u = Array.from({ length: n * fine }, (_, k) => ((k + 0.5) * dx > from && (k + 0.5) * dx < to ? 100 : calm));
  if (rule === 3) u = u.map((v) => (v === 100 ? 140 : v));
  // cars per minute, or units per minute, across a border between two cells
  const flow = [
    (a) => 0.2 * a,
    (a, b) => (0.05 * (a - b)) / dx,
    (a, b) => Math.min(1.5 * a, 30, 0.25 * (140 - b)),
  ][rule - 1];
  const first = u.reduce((s, v) => s + v, 0) * dx;
  const step = [dx * 5, (0.45 * dx * dx) / 0.05, (0.9 * dx) / 1.5][rule - 1];
  let [came, went] = [0, 0];
  const across = () => {
    const a = [rule === 2 ? u[0] : calm, ...u];
    const b = [...u, rule === 3 ? 0 : u[u.length - 1]];
    return a.map((v, k) => flow(v, b[k]));
  };
  for (let t = 0; t < minutes - 1e-9; ) {
    const dt = Math.min(step, minutes - t);
    const q = across();
    came += q[0] * dt;
    went += q[q.length - 1] * dt;
    u = u.map((v, k) => v + ((q[k] - q[k + 1]) * dt) / dx);
    t += dt;
  }
  const q = across();
  const X = (x) => 40 + 50 * x;
  const top = rule === 3 ? 145 : 108;
  const Y = (v) => 330 - (205 * v) / top;
  const wide = 10 / n;
  const shown = Array.from({ length: n }, (_, k) => u.slice(k * fine, (k + 1) * fine).reduce((s, v) => s + v, 0) / fine);
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, size, tone, anchor) => prims.push({ k: "text", id, x, y, text: said, state: tone || "muted", size: size || 13, anchor: anchor || "middle" });
  line("base", [[X(0), Y(0)], [X(10), Y(0)]], "muted", 1.6);
  shown.forEach((v, k) => line(`u${k}`, [[X((k + 0.12) * wide), Y(0)], [X((k + 0.12) * wide), Y(v)], [X((k + 0.88) * wide), Y(v)], [X((k + 0.88) * wide), Y(0)]], "path", 2));
  line("start", [[X(0), Y(calm)], [X(from), Y(calm)], [X(from), Y(rule === 3 ? 140 : 100)], [X(to), Y(rule === 3 ? 140 : 100)], [X(to), Y(calm)], [X(10), Y(calm)]], "muted", 1.4, true);
  const most = [20, 4, 30][rule - 1];
  for (let j = 0; j <= 10; j += 1) {
    const f = q[Math.round((j / 10) * n) * fine];
    const size = 42 * Math.max(-1, Math.min(1, f / most));
    if (Math.abs(size) < 1.5) continue;
    const s = Math.sign(size);
    const head = Math.min(8, 0.6 * Math.abs(size));
    const x = X(j) - size / 2;
    line(`q${j}`, [[x, 88], [x + size, 88]], "active", 3);
    line(`h${j}`, [[x + size - s * head, 88 - head * 0.55], [x + size, 88], [x + size - s * head, 88 + head * 0.55]], "active", 3);
  }
  text("flow", 40, 58, "flow across the borders", 13.5, "active", "start");
  text("stock", 40, 116, "stock in the cells", 13.5, "path", "start");
  for (const k of [0, 2, 4, 6, 8, 10]) text(`k${k}`, X(k), 348, String(k), 13);
  text("km", 290, 374, "kilometre; dashed: the start", 13);
  const total = u.reduce((s, v) => s + v, 0) * dx;
  const what = rule === 3 ? "cars" : "units";
  const said = [
    "Carried along: q = vu with 12 kilometres an hour. The block runs to the right. At most minutes its edges fall between two cells, and then they look a little soft.",
    "Downhill: the flow is strongest where the stock falls most steeply. The block sinks and spreads to both sides, and both ends are closed.",
    "The road: where it is loose all drive 90, and in the jam nobody moves. The jam walks to the left, although no arrow points to the left.",
  ][rule - 1];
  return {
    prims,
    caption: said,
    panels: [
      { label: `${what} on the road`, value: show(total, 1) },
      { label: "at the start", value: show(first, 1) },
      { label: "came in at the left", value: show(came, 1) },
      { label: "went out at the right", value: show(went, 1) },
    ],
  };
}
/* end of ledger */

/* A line in empty space, cut into cells: E on the marks, B half a cell beside them, each changed by the differences of the other. */
function leapfrog(p) {
  const start = Math.round(num(p.start, 1, 1, 2));
  const steps = Math.round(num(p.steps, 0, 0, 180));
  const r = num(p.pace, 1, 0.5, 1.1);
  const n = 100;
  const middle = start === 1 ? 22 : 50;
  const hill = (x) => (Math.abs(x - middle) < 8 ? Math.cos((Math.PI * (x - middle)) / 16) ** 2 : 0);
  const E = Array.from({ length: n + 1 }, (_, i) => hill(i));
  // B is always half a step behind E at the start, so that both take turns
  const B = Array.from({ length: n }, (_, i) => (start === 1 ? hill(i + 0.5 + r / 2) : (r / 2) * (E[i + 1] - E[i])));
  const seen = [B.slice()];
  for (let k = 0; k <= steps; k += 1) {
    for (let i = 0; i < n; i += 1) B[i] -= r * (E[i + 1] - E[i]);
    if (k === steps) break;
    seen[0] = B.slice();
    const [a, b] = [E[0], E[1]];
    for (let i = 1; i < n; i += 1) E[i] -= r * (B[i] - B[i - 1]);
    E[0] = b + ((r - 1) / (r + 1)) * (E[1] - a); // the left end is open
    E[n] = 0; // the right end is metal
  }
  const now = B.map((v, i) => (v + seen[0][i]) / 2); // B at the same moment as E
  const big = (list) => list.reduce((s, v) => Math.max(s, Math.abs(v)), 0);
  const burst = big(E) > 2.2;
  const X = (x) => 36 + 5 * x;
  const cut = (v) => Math.max(-1.25, Math.min(1.25, v));
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, size, tone, anchor) => prims.push({ k: "text", id, x, y, text: said, state: tone || "muted", size: size || 13, anchor: anchor || "middle" });
  const row = (name, list, shift, mid, tone) => {
    line(`${name}0`, [[X(0), mid], [X(n), mid]], "muted", 1.4);
    list.forEach((v, i) => {
      if (i % 2 === 0 && Math.abs(v) > 0.03) line(`${name}a${i}`, [[X(i + shift), mid], [X(i + shift), mid - 66 * cut(v)]], tone, 1.2);
    });
    line(name, list.map((v, i) => [X(i + shift), mid - 66 * cut(v)]), tone, 3);
  };
  row("E", E, 0, 128, "path");
  row("B", now, 0.5, 300, "active");
  text("tE", X(1), 48, "E", 18, "path", "start");
  text("tB", X(1), 220, "c times B", 15, "active", "start");
  line("metal", [[X(n) + 4, 44], [X(n) + 4, 384]], "compare", 7);
  text("tm", X(n) - 6, 48, "metal", 13.5, "compare", "end");
  for (const k of [0, 20, 40, 60, 80]) text(`k${k}`, X(k), 392, String(k), 12.5);
  text("cells", X(90), 392, "cells", 12.5);
  const hit = steps * r > (start === 1 ? 86 : 58);
  let said;
  if (burst) said = "Light gets more than one cell further in each step, and the net cannot follow it. The numbers grow without limit.";
  else if (hit) said = "The metal has thrown the hill back: E upside down, B as before.";
  else if (start === 1) said = "E and B fit together. The hill runs to the right and keeps its form.";
  else if (steps * r < 9) said = "At the start there is an E without any B. The differences of E begin to make one.";
  else said = "The hill has fallen apart into two halves. In the one that runs to the left, B points the other way.";
  return {
    prims,
    caption: said,
    panels: [
      { label: "light has gone, cells", value: show(steps * r, 1) },
      { label: "largest E", value: big(E) > 1e5 ? "huge" : show(big(E), 2) },
      { label: "largest c times B", value: big(now) > 1e5 ? "huge" : show(big(now), 2) },
    ],
  };
}
/* end of leapfrog */

/* A shape that repeats, and the sum of its first waves. */
function choir(p) {
  const shape = Math.round(num(p.shape, 1, 1, 3));
  const waves = Math.round(num(p.waves, 1, 1, 40));
  const pi = Math.PI;
  const number = (k) => (shape === 2 ? k : 2 * k - 1);
  const size = (k) => {
    const n = number(k);
    if (shape === 1) return 4 / (pi * n);
    if (shape === 2) return 2 / (pi * n);
    return ((k % 2 ? 1 : -1) * 8) / (pi * n) ** 2;
  };
  const sum = (x, upto) => {
    let s = 0;
    for (let k = 1; k <= upto; k += 1) s += size(k) * Math.sin(number(k) * x);
    return s;
  };
  const X = (x) => 40 + (500 * x) / (2 * pi);
  const Y = (y) => 205 - 138 * y;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, size0, tone, anchor) => prims.push({ k: "text", id, x, y, text: said, state: tone || "muted", size: size0 || 13, anchor: anchor || "middle" });
  line("zero", [[X(0), Y(0)], [X(2 * pi), Y(0)]], "muted", 1.4);
  const corners = shape === 1 ? [[0, 0], [0, 1], [pi, 1], [pi, -1], [2 * pi, -1], [2 * pi, 0]] : shape === 2 ? [[0, 0], [0, 1], [2 * pi, -1], [2 * pi, 0]] : [[0, 0], [pi / 2, 1], [(3 * pi) / 2, -1], [2 * pi, 0]];
  line("goal", corners.map(([x, y]) => [X(x), Y(y)]), "compare", 2, true);
  const steps = 900;
  const last = [];
  const all = [];
  let top = 0;
  for (let i = 0; i <= steps; i += 1) {
    const x = (2 * pi * i) / steps;
    const y = sum(x, waves);
    all.push([X(x), Y(y)]);
    last.push([X(x), Y(size(waves) * Math.sin(number(waves) * x))]);
  }
  for (let i = 0; i <= 6000; i += 1) top = Math.max(top, sum((pi * i) / 6000, waves));
  line("last", last, "path", 1.6);
  line("sum", all, "active", 3);
  for (const [k, x] of [["0°", 0], ["90°", pi / 2], ["180°", pi], ["270°", (3 * pi) / 2], ["360°", 2 * pi]]) text(k, X(x), 390, k, 13);
  text("one", 32, Y(1) + 4, "1", 13, "muted", "end");
  text("minus", 32, Y(-1) + 4, "−1", 13, "muted", "end");
  let heat = 0;
  for (let k = 1; k <= waves; k += 1) heat += size(k) ** 2 / 2;
  const whole = shape === 1 ? 1 : 1 / 3;
  let said;
  if (shape === 3) said = waves < 3 ? "A corner is nearly a wave already. Two waves are enough for the eye." : "Nothing changes any more that the eye can see. There is no jump and no horn.";
  else if (waves === 1) said = "One wave: too high in the middle and too low beside the jump.";
  else if (waves < 8) said = "The wave that came last pushes down where the sum was too high, and lifts where it was too low.";
  else said = "The horn beside the jump gets narrower with every wave. It does not get lower.";
  return {
    prims,
    caption: said,
    panels: [
      { label: "last wave, swings in a period", value: String(number(waves)) },
      { label: "highest point", value: show(top, 3) },
      { label: "heat inside, per cent", value: show((100 * heat) / whole, 2) },
    ],
  };
}
/* end of choir */

/* A curve, a test wave, and the mean of their product. */
function tuner(p) {
  const shape = Math.round(num(p.shape, 1, 1, 3));
  const swings = Math.round(num(p.swings, 1, 1, 7));
  const start = (num(p.start, 0, 0, 355) * Math.PI) / 180;
  const pi = Math.PI;
  const f = (x) => {
    if (shape === 1) return 5 + 24 * Math.cos(x) - 18 * Math.sin(x) + 2 * Math.cos(2 * x) + Math.sin(2 * x) + 32 * Math.cos(3 * x) + 24 * Math.sin(3 * x);
    if (shape === 2) return x < pi ? 50 : -50;
    return x < pi / 3 || x > (5 * pi) / 3 ? 50 : 0;
  };
  const test = (x) => Math.cos(swings * x - start);
  const X = (x) => 52 + (500 * x) / (2 * pi);
  const Y = (y) => 104 - 1.15 * y;
  const Z = (y) => 304 - 1.05 * y;
  const prims = [];
  const line = (id, points, tone, width, dashed) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dashed) });
  const text = (id, x, y, said, size0, tone, anchor) => prims.push({ k: "text", id, x, y, text: said, state: tone || "muted", size: size0 || 13, anchor: anchor || "middle" });
  const steps = 720;
  let mean = 0;
  let across = 0;
  const curve = [];
  const wave = [];
  const product = [];
  for (let i = 0; i < steps; i += 1) {
    const x = (2 * pi * (i + 0.5)) / steps;
    const y = f(x) * test(x);
    mean += y / steps;
    across += (f(x) * Math.sin(swings * x - start)) / steps;
    curve.push([X(x), Y(f(x))]);
    wave.push([X(x), Y(40 * test(x))]);
    product.push([X(x), Z(y)]);
  }
  let run = [];
  let count = 0;
  const close = () => {
    if (run.length > 1) {
      const up = run[Math.floor(run.length / 2)][1] < Z(0);
      prims.push({ k: "path", id: `r${count}`, closed: true, fill: true, state: up ? "done" : "warn", width: 1, points: [[run[0][0], Z(0)], ...run, [run[run.length - 1][0], Z(0)]] });
      count += 1;
    }
    run = [];
  };
  for (const q of product) {
    if (run.length && run[run.length - 1][1] < Z(0) !== q[1] < Z(0)) close();
    run.push(q);
  }
  close();
  line("zero", [[X(0), Y(0)], [X(2 * pi), Y(0)]], "muted", 1.3);
  line("wave", wave, "compare", 1.8, true);
  line("curve", curve, "path", 3);
  line("base", [[X(0), Z(0)], [X(2 * pi), Z(0)]], "muted", 1.3);
  line("mean", [[X(0), Z(mean)], [X(2 * pi), Z(mean)]], "active", 3);
  text("up", 44, 24, "curve and test wave", 13, "muted", "start");
  text("low", 44, 222, "their product, and its mean", 13, "muted", "start");
  for (const [k, x] of [["0°", 0], ["90°", pi / 2], ["180°", pi], ["270°", (3 * pi) / 2], ["360°", 2 * pi]]) text(k, X(x), 392, k, 13);
  const twice = 2 * mean;
  const size = 2 * Math.hypot(mean, across);
  let said;
  if (size < 0.5) said = "Above and below the line there is the same amount, wherever the test wave starts. This wave is not in the curve.";
  else if (Math.abs(twice) > 0.985 * size) said = twice > 0 ? "In step. The curve is high where the test wave is high, and the number is as large as it can get." : "Exactly against each other. The number is as large as it can get, but with a minus sign.";
  else if (Math.abs(twice) < 0.12 * size) said = "The wave is in the curve, but this test wave starts a quarter of a swing beside it, and finds nothing. That is why one needs both, sine and cosine.";
  else said = "Partly in step. Move the start until the number is largest.";
  return {
    prims,
    caption: said,
    panels: [
      { label: "twice the mean", value: show(twice, 1) },
      { label: "swings in a turn", value: String(swings) },
      { label: "size of this wave in the curve", value: show(size, 1) },
    ],
  };
}
/* end of tuner */

/* A chain of turning arrows, and the closed curve that its tip draws. */
function arrowchain(p) {
  const shape = Math.round(num(p.shape, 2, 1, 4));
  const many = Math.round(num(p.many, 2, 1, 20));
  const moment = num(p.moment, 0, 0, 100) / 100;
  const pi = Math.PI;
  const chains = { 2: "0246", 3: "0005676644422123", 4: "11172206667666444444222" };
  const list = [];
  let outline = [];
  if (shape === 1) {
    list.push({ n: 1, x: 1.7, y: 0.6 }, { n: -1, x: 0.5, y: 0.7 });
    for (let k = 0; k < 120; k += 1) {
      const t = (2 * pi * k) / 120;
      outline.push([2.2 * Math.cos(t) + 0.1 * Math.sin(t), 1.3 * Math.cos(t) + 1.2 * Math.sin(t)]);
    }
  } else {
    const steps = chains[shape].split("").map((d) => ({ long: d % 2 ? Math.SQRT2 : 1, a: (pi * d) / 4 }));
    const total = steps.reduce((s, d) => s + d.long, 0);
    const ends = [];
    let t = 0;
    let x = 0;
    let y = 0;
    let mx = 0;
    let my = 0;
    for (const d of steps) {
      const u = x + d.long * Math.cos(d.a);
      const v = y + d.long * Math.sin(d.a);
      ends.push({ t, x, y });
      mx += (d.long * (x + u)) / 2 / total;
      my += (d.long * (y + v)) / 2 / total;
      t += d.long;
      x = u;
      y = v;
    }
    outline = ends.map((e) => [e.x - mx, e.y - my]);
    for (let n = -40; n <= 40; n += 1) {
      if (n !== 0) {
        const w = (2 * pi * n) / total;
        let re = 0;
        let im = 0;
        steps.forEach((d, k) => {
          const before = steps[(k + steps.length - 1) % steps.length];
          const jx = Math.cos(d.a) - Math.cos(before.a);
          const jy = Math.sin(d.a) - Math.sin(before.a);
          const c = Math.cos(w * ends[k].t);
          const s = Math.sin(w * ends[k].t);
          re -= (jx * c + jy * s) / (w * w * total);
          im -= (jy * c - jx * s) / (w * w * total);
        });
        list.push({ n, x: re, y: im });
      }
    }
  }
  const all = list.filter((a) => Math.hypot(a.x, a.y) > 1e-6).sort((a, b) => Math.hypot(b.x, b.y) - Math.hypot(a.x, a.y));
  const used = all.slice(0, many);
  const reach = Math.max(...outline.map((q) => Math.max(Math.abs(q[0]) / 1.3, Math.abs(q[1]))));
  const scale = 165 / reach;
  const X = (x) => 290 + scale * x;
  const Y = (y) => 200 - scale * y;
  const prims = [];
  const line = (id, points, tone, width, closed) => prims.push({ k: "path", id, points, state: tone, width, closed: Boolean(closed) });
  const at = (a, t) => {
    const c = Math.cos(a.n * t);
    const s = Math.sin(a.n * t);
    return [a.x * c - a.y * s, a.x * s + a.y * c];
  };
  line("shape", outline.map((q) => [X(q[0]), Y(q[1])]), "muted", 2, true);
  const steps = 480;
  const drawn = [];
  for (let k = 0; k <= steps; k += 1) {
    const t = (2 * pi * k) / steps;
    let x = 0;
    let y = 0;
    for (const a of used) {
      const q = at(a, t);
      x += q[0];
      y += q[1];
    }
    drawn.push([X(x), Y(y)]);
  }
  line("curve", drawn, "path", 2.6);
  let x = 0;
  let y = 0;
  const t = 2 * pi * moment;
  used.forEach((a, k) => {
    const q = at(a, t);
    const r = Math.hypot(a.x, a.y);
    const tone = a.n > 0 ? "active" : "compare";
    if (k < 6 && r * scale > 5) {
      const ring = [];
      for (let j = 0; j < 40; j += 1) ring.push([X(x + r * Math.cos((2 * pi * j) / 40)), Y(y + r * Math.sin((2 * pi * j) / 40))]);
      line(`ring${k}`, ring, "muted", 0.8, true);
    }
    line(`arrow${k}`, [[X(x), Y(y)], [X(x + q[0]), Y(y + q[1])]], tone, Math.max(1.6, 3.6 - 0.35 * k));
    x += q[0];
    y += q[1];
  });
  prims.push({ k: "dot", id: "middle", x: X(0), y: Y(0), state: "muted", r: 4 });
  prims.push({ k: "dot", id: "tip", x: X(x), y: Y(y), state: "path", r: 6 });
  const names = used.slice(0, 6).map((a) => String(a.n).replace("-", "−")).join(", ");
  const heat = (part) => part.reduce((s, a) => s + a.x * a.x + a.y * a.y, 0);
  const share = (100 * heat(used)) / heat(all);
  let said;
  if (used.length === 1) said = "One arrow alone draws a circle.";
  else if (used.length === 2 && used[0].n === -used[1].n) said = "Two arrows that turn against each other with the same speed draw an ellipse.";
  else if (used.length < many) said = "This curve has no more arrows than these.";
  else said = "Each further arrow is shorter, and most of them turn faster. The corners come last.";
  return {
    prims,
    caption: said,
    panels: [
      { label: "turns in a round, longest arrow first", value: names + (used.length > 6 ? ", …" : "") },
      { label: "length of the first two", value: used.slice(0, 2).map((a) => show(Math.hypot(a.x, a.y), 2)).join(" and ") },
      { label: "share of the squares, per cent", value: show(share, 1) },
    ],
  };
}
/* end of arrowchain */

/* A push, and the chain of its small arrows, turned back with the frequency f. */
function winder(p) {
  const kind = Math.round(num(p.kind, 1, 1, 3));
  const long = num(p.long, 1, 0.25, 3);
  const f = num(p.f, 0.3, 0, 4);
  const pi = Math.PI;
  const push = (t) => (kind === 1 ? 1 : kind === 2 ? Math.cos(4 * pi * t) : Math.exp(-2 * t));
  const prims = [];
  const line = (id, points, tone, width, closed) => prims.push({ k: "path", id, points, state: tone, width, closed: Boolean(closed) });
  const word = (id, x, y, s, anchor) => prims.push({ k: "text", id, x, y, text: s, size: 14, anchor: anchor || "middle" });
  const chain = (q, count) => {
    const h = long / count;
    const out = [[0, 0]];
    let x = 0;
    let y = 0;
    for (let k = 0; k < count; k += 1) {
      const t = (k + 0.5) * h;
      x += push(t) * h * Math.cos(2 * pi * q * t);
      y -= push(t) * h * Math.sin(2 * pi * q * t);
      out.push([x, y]);
    }
    return out;
  };
  /* the push over the time */
  const X = (t) => 24 + 72 * t;
  const Y = (v) => 118 - 74 * v;
  line("time", [[X(0), Y(0)], [X(3.1), Y(0)]], "muted", 1.4);
  const curve = [[X(0), Y(0)]];
  for (let k = 0; k <= 200; k += 1) curve.push([X((long * k) / 200), Y(push((long * k) / 200))]);
  curve.push([X(long), Y(0)], [X(3.1), Y(0)]);
  line("push", curve, "path", 2.8);
  word("w1", 24, 24, "the push", "start");
  for (const t of [0, 1, 2, 3]) word(`t${t}`, X(t), 214, String(t));
  word("w2", X(1.5), 232, "seconds");
  /* the chain */
  let area = 0;
  for (let k = 0; k < 400; k += 1) area += (Math.abs(push(((k + 0.5) * long) / 400)) * long) / 400;
  const scale = 150 / area;
  const U = (x) => 342 + scale * x;
  const V = (y) => 116 - scale * y;
  const fine = chain(f, 480);
  const end = fine[480];
  line("chain", fine.map((q) => [U(q[0]), V(q[1])]), "path", 2.2);
  for (let k = 0; k <= 480; k += 20) prims.push({ k: "dot", id: `j${k}`, x: U(fine[k][0]), y: V(fine[k][1]), state: "path", r: 2.6 });
  line("sum", [[U(0), V(0)], [U(end[0]), V(end[1])]], "active", 4);
  prims.push({ k: "dot", id: "begin", x: U(0), y: V(0), state: "muted", r: 5 });
  prims.push({ k: "dot", id: "end", x: U(end[0]), y: V(end[1]), state: "active", r: 6 });
  word("w3", 556, 24, "its small arrows, tip to tail", "end");
  /* the size over the frequency */
  const sizes = [];
  for (let k = 0; k <= 160; k += 1) {
    const q = chain(k / 40, 200)[200];
    sizes.push(Math.hypot(q[0], q[1]));
  }
  const top = Math.max(...sizes);
  const F = (q) => 40 + 125 * q;
  const S = (v) => 372 - (100 * v) / top;
  line("under", [[F(0), S(0)], ...sizes.map((v, k) => [F(k / 40), S(v)]), [F(4), S(0)]], "path", 2.4);
  const size = Math.hypot(end[0], end[1]);
  line("stem", [[F(f), S(0)], [F(f), S(size)]], "active", 4);
  prims.push({ k: "dot", id: "here", x: F(f), y: S(size), state: "active", r: 6 });
  for (const q of [0, 1, 2, 3, 4]) word(`f${q}`, F(q), 390, String(q));
  word("w4", F(4), 264, "size of the transform, for each frequency", "end");
  const turns = f * long;
  let said;
  if (kind === 1) {
    if (f === 0) said = "The paper stands still. All arrows point the same way, and the sum is the area of the push.";
    else if (Math.abs(turns - Math.round(turns)) < 0.004) said = "Whole turns fit into the push. The chain closes, and nothing is left.";
    else if (turns < 0.3) said = "The push is short for this frequency. The chain is nearly straight.";
    else said = "The chain bends, and its end comes back towards its beginning.";
  } else if (kind === 2) {
    said = Math.abs(f - 2) * long < 0.45 ? "The paper turns nearly as fast as the push swings. The chain runs away." : "The chain winds round in loops and does not get far.";
  } else said = "The later arrows get shorter. The chain curls up, and it never quite closes.";
  return {
    prims,
    caption: said,
    panels: [
      { label: "turns during the push", value: show(turns, 2) },
      { label: "size of the transform", value: show(size, 3) },
      { label: "share of the length of the chain", value: show(size / area, 2) },
    ],
  };
}
/* end of winder */

/* A shape and the size of its transform: played faster, or multiplied by a turning arrow. */
function twins(p) {
  const kind = Math.round(num(p.kind, 1, 1, 4));
  const a = num(p.a, 1, 0.5, 2);
  const f0 = num(p.f0, 0, 0, 6);
  const pi = Math.PI;
  /* envelope, glide (hertz a second, before the change of speed), size of the transform, both widths */
  const shapes = [
    { env: (t) => Math.exp(-pi * t * t), glide: 0, hat: (f) => Math.exp(-pi * f * f), st: 0.2821, sf: 0.2821 },
    { env: (t) => Math.max(0, 1 - Math.abs(t)), glide: 0, hat: (f) => (f === 0 ? 1 : (Math.sin(pi * f) / (pi * f)) ** 2), st: 0.3162, sf: 0.2757 },
    { env: (t) => Math.exp(-3 * Math.abs(t)), glide: 0, hat: (f) => 6 / (9 + 4 * pi * pi * f * f), st: 0.2357, sf: 0.4775 },
    { env: (t) => Math.exp(-pi * t * t), glide: 5, hat: (f) => Math.exp((-pi * f * f) / 26) / Math.sqrt(Math.sqrt(26)), st: 0.2821, sf: 1.4384 },
  ];
  const s = shapes[kind - 1];
  const prims = [];
  const line = (id, points, tone, width, closed) => prims.push({ k: "path", id, points, state: tone, width, closed: Boolean(closed) });
  const word = (id, x, y, text, anchor, tone) => prims.push({ k: "text", id, x, y, text, size: 14, anchor: anchor || "middle", state: tone });
  /* time */
  const X = (t) => 290 + 116 * t;
  const Y = (v) => 98 - 70 * v;
  const real = (t) => s.env(a * t) * Math.cos(2 * pi * f0 * t - pi * s.glide * a * a * t * t);
  const row = (fn, lo, hi, n, map) => Array.from({ length: n + 1 }, (_, k) => map(lo + ((hi - lo) * k) / n, fn(lo + ((hi - lo) * k) / n)));
  line("time", [[X(-2.3), Y(0)], [X(2.3), Y(0)]], "muted", 1.4);
  if (f0 > 0 || s.glide > 0) {
    line("above", row((t) => s.env(a * t), -2.3, 2.3, 200, (t, v) => [X(t), Y(v)]), "muted", 1.4);
    line("below", row((t) => -s.env(a * t), -2.3, 2.3, 200, (t, v) => [X(t), Y(v)]), "muted", 1.4);
  } else {
    line("above", [[X(-2.3), Y(0)], [X(-2.29), Y(0)]], "muted", 1);
    line("below", [[X(-2.3), Y(0)], [X(-2.29), Y(0)]], "muted", 1);
  }
  line("shape", row(real, -2.3, 2.3, 900, (t, v) => [X(t), Y(v)]), "path", 2.4);
  const st = s.st / a;
  line("st", [[X(-st), 176], [X(st), 176]], "path", 6);
  word("w1", 24, 24, "the shape", "start");
  for (const t of [-2, -1, 0, 1, 2]) word(`t${t}`, X(t), 194, String(t).replace("-", "−"));
  word("w2", X(2.3), 176, "time", "end");
  /* frequency */
  const F = (f) => 290 + 27 * f;
  const S = (v) => 342 - 52 * v;
  const hat = (f) => s.hat((f - f0) / a) / a;
  const curve = row(hat, -10, 10, 800, (f, v) => [F(f), S(v)]);
  line("under", [[F(-10), S(0)], ...curve, [F(10), S(0)]], "active", 2.6);
  line("axis", [[F(-10), S(0)], [F(10), S(0)]], "muted", 1.4);
  const sf = s.sf * a;
  line("sf", [[F(f0 - sf), 358], [F(f0 + sf), 358]], "active", 6);
  word("w3", 24, 234, "size of its transform", "start");
  for (const f of [-10, -5, 0, 5, 10]) word(`f${f}`, F(f), 380, String(f).replace("-", "−"));
  word("w4", F(9.9), 358, "frequency", "end");
  const said = kind === 4
    ? "The pitch glides while the bell rings. It is as short as the first bell, and five times as wide in frequency."
    : kind === 1
      ? "The bell. No other shape has a smaller product, whatever you do with the other two sliders."
      : "Faster is wider, and the arrow moves the hump. The product belongs to the shape alone.";
  return {
    prims,
    caption: said,
    panels: [
      { label: "width in time", value: show(st, 3) },
      { label: "width in frequency", value: show(sf, 3) },
      { label: "product, times 4π", value: show(4 * pi * st * sf, 2) },
    ],
  };
}
/* end of twins */

/* A song, the answer of a hall turned round and pushed along, and the area of the product. */
function echo(p) {
  const song = Math.round(num(p.song, 1, 1, 3));
  const hall = Math.round(num(p.hall, 1, 1, 3));
  const t = num(p.t, 0.5, -0.5, 5);
  const songs = [
    { g: (u) => (u >= 0 && u < 1 ? 1 : 0), long: 1, corners: [0, 1] },
    { g: (u) => ((u >= 0 && u < 0.15) || (u >= 1.2 && u < 1.35) ? 1 : 0), long: 1.35, corners: [0, 0.15, 1.2, 1.35] },
    { g: (u) => (u >= 0 && u < 2 ? 1 - Math.abs(u - 1) : 0), long: 2, corners: [0, 2] },
  ];
  const halls = [
    { h: (a) => (a >= 0 && a < 1 ? 1 : 0), long: 1, corners: [0, 1] },
    { h: (a) => (a >= 0 ? Math.exp(-1.5 * a) : 0), long: 5.5, corners: [0] },
    { h: (a) => (a >= 0 && a < 0.15 ? 1 : a >= 1 && a < 1.15 ? 0.5 : 0), long: 1.15, corners: [0, 0.15, 1, 1.15] },
  ];
  const s = songs[song - 1];
  const r = halls[hall - 1];
  const prims = [];
  const line = (id, points, tone, width, closed) => prims.push({ k: "path", id, points, state: tone, width, closed: Boolean(closed), fill: Boolean(closed) });
  const word = (id, x, y, text, anchor, tone) => prims.push({ k: "text", id, x, y, text, size: 14, anchor: anchor || "middle", state: tone });
  const X = (u) => 96 + 84 * u;
  const Y = (v) => 150 - 104 * v;
  const lo = -1;
  const hi = 5.4;
  /* a curve with upright walls at its jumps */
  const walls = (fn, corners) => {
    const cuts = [lo, ...corners.filter((c) => c > lo && c < hi).sort((a, b) => a - b), hi];
    const points = [];
    for (let i = 0; i + 1 < cuts.length; i += 1) {
      for (let k = 0; k <= 60; k += 1) {
        const u = cuts[i] + ((cuts[i + 1] - cuts[i]) * k) / 60;
        const inside = Math.min(cuts[i + 1] - 1e-6, Math.max(cuts[i] + 1e-6, u));
        points.push([X(u), Y(fn(inside))]);
      }
    }
    return points;
  };
  const turned = (u) => r.h(t - u);
  const both = [...s.corners, ...r.corners.map((c) => t - c)];
  line("product", [[X(lo), Y(0)], ...walls((u) => s.g(u) * turned(u), both), [X(hi), Y(0)]], "done", 1.2, true);
  line("base", [[X(lo), Y(0)], [X(hi), Y(0)]], "muted", 1.4);
  line("song", walls(s.g, s.corners), "path", 3);
  line("hall", walls(turned, r.corners.map((c) => t - c)), "active", 2.6);
  line("now", [[X(t), Y(0)], [X(t), Y(0) + 12]], "active", 3);
  word("w1", 24, 20, "the song", "start", "path");
  word("w2", 110, 20, "the hall, turned round", "start", "active");
  word("w3", X(hi), 20, "their product", "end", "done");
  /* the convolution */
  const step = 0.01;
  const heard = (m) => {
    let total = 0;
    for (let k = 0; k < s.long / step; k += 1) total += s.g((k + 0.5) * step) * r.h(m - (k + 0.5) * step);
    return total * step;
  };
  const values = Array.from({ length: 161 }, (_, k) => { const m = lo + ((hi - lo) * k) / 160; return [m, heard(m)]; });
  const top = Math.max(...values.map((v) => v[1]));
  const Z = (v) => 352 - (112 * v) / top;
  line("floor", [[X(lo), Z(0)], [X(hi), Z(0)]], "muted", 1.4);
  line("heard", values.map(([m, v]) => [X(m), Z(v)]), "ink", 2.8);
  const now = heard(t);
  line("drop", [[X(t), Z(0)], [X(t), Z(now)]], "done", 2.4);
  prims.push({ k: "dot", id: "dot", x: X(t), y: Z(now), r: 6, state: "done" });
  word("w4", 24, 216, "what is heard", "start");
  for (const m of [0, 1, 2, 3, 4, 5]) {
    word(`a${m}`, X(m), 178, String(m));
    word(`b${m}`, X(m), 372, String(m));
  }
  word("w5", X(hi), 392, "time", "end");
  const end = s.long + (hall === 2 ? 0 : r.long);
  const said = t < 0
    ? "The song has not begun. The two do not touch, and nothing is heard."
    : hall !== 2 && t > end
      ? "The song is over, and so is its echo. The two do not touch any more."
      : t > s.long
        ? "The song is over, but the hall still answers: its tail lies over the song."
        : "Every part of the song that has already sounded is weighed with its age. The tinted area is what you hear now.";
  return {
    prims,
    caption: said,
    panels: [
      { label: "moment t", value: show(t, 2) },
      { label: "tinted area = heard now", value: show(now, 3) },
      { label: "loudest", value: show(top, 3) },
    ],
  };
}
/* end of echo */

/* A true wave, the looks at it, the slowest wave through the dots, and the folded strip of frequencies. */
function peek(p) {
  const f = num(p.f, 9, 0, 30);
  const rate = Math.round(num(p.rate, 10, 4, 30));
  const start = num(p.start, 0, 0, 1);
  const rest = ((f % rate) + rate) % rate;
  const seen = rest > rate / 2 ? rest - rate : rest;
  const edge = Math.abs(Math.abs(seen) - rate / 2) < 1e-6;
  const prims = [];
  const line = (id, points, tone, width, dash) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dash) });
  const word = (id, x, y, text, anchor, tone) => prims.push({ k: "text", id, x, y, text, size: 14, anchor: anchor || "middle", state: tone });
  const X = (t) => 34 + 520 * t;
  const Y = (v) => 112 - 66 * v;
  const wave = (freq, t) => Math.cos(2 * Math.PI * (freq * t - start / 2));
  word("w1", 34, 22, "the true wave", "start", "path");
  word("w2", 300, 22, "what the dots show", "middle", "active");
  word("w3", 554, 22, "one second", "end");
  line("base", [[X(0), Y(0)], [X(1), Y(0)]], "muted", 1.2);
  const curve = (freq, n) => Array.from({ length: n + 1 }, (_, k) => [X(k / n), Y(wave(freq, k / n))]);
  line("true", curve(f, 900), "path", 1.6);
  /* on the edge the dots show a wave whose height depends on the start */
  const onEdge = Array.from({ length: 401 }, (_, k) => [X(k / 400), Y(Math.cos(Math.PI * start) * Math.cos((Math.PI * rate * k) / 400))]);
  line("seen", edge ? onEdge : curve(seen, 400), "active", 3.4);
  for (let n = 0; n <= rate; n += 1) prims.push({ k: "dot", id: `d${n}`, x: X(n / rate), y: Y(wave(f, n / rate)), r: 5, state: "ink" });
  /* the folded strip */
  const U = (v) => 60 + 16.4 * v;
  const V = (v) => 352 - (110 * v) / 15;
  line("ax", [[U(0), V(0)], [U(30), V(0)]], "muted", 1.4);
  line("ay", [[U(0), V(0)], [U(0), V(15)]], "muted", 1.4);
  const corners = [[U(0), V(0)]];
  for (let k = 1; k * (rate / 2) < 30; k += 1) corners.push([U(k * (rate / 2)), V(k % 2 ? rate / 2 : 0)]);
  const last = 30 % rate;
  corners.push([U(30), V(Math.min(last, rate - last))]);
  line("zig", corners, "compare", 2.6);
  line("up", [[U(f), V(0)], [U(f), V(Math.abs(seen))]], "path", 2, true);
  line("over", [[U(f), V(Math.abs(seen))], [U(0), V(Math.abs(seen))]], "active", 2, true);
  prims.push({ k: "dot", id: "now", x: U(f), y: V(Math.abs(seen)), r: 6, state: "done" });
  for (const v of [0, 10, 20, 30]) word(`x${v}`, U(v), 372, String(v));
  for (const v of [5, 10, 15]) word(`y${v}`, U(0) - 8, V(v), String(v), "end");
  word("w4", U(0) + 6, 226, "seen", "start", "active");
  word("w5", U(30), 394, "true swings in a second", "end", "path");
  const away = Math.round((f - seen) / rate);
  const said = edge
    ? "On the edge: half a turn from look to look. What the dots show depends on the start."
    : away === 0
      ? "Fewer than half a turn between two looks. The dots show the truth."
      : Math.abs(seen) < 1e-6
        ? "Whole turns between two looks. The wave stands still, and the dots show a constant."
        : `Between two looks ${away === 1 ? "one whole turn is" : `${away} whole turns are`} hidden. The dots show a wave that does not exist.`;
  return {
    prims,
    caption: said,
    panels: [
      { label: "turns between two looks", value: show(f / rate, 2) },
      { label: "seen as an arrow", value: edge ? "on the edge" : show(seen, 1) },
      { label: "seen as a swing", value: edge ? "on the edge" : show(Math.abs(seen), 1) },
    ],
  };
}
/* end of peek */

/* A list of 32 looks with the beginning of the next round, and its drawers, with a window and with zeros. */
function drawers(p) {
  const turns = num(p.turns, 3.5, 0, 12);
  const soft = num(p.soft, 0, 0, 1) >= 0.5;
  const longer = 2 ** Math.round(num(p.zeros, 0, 0, 3));
  const N = 32;
  const prims = [];
  const line = (id, points, tone, width, dash) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dash) });
  const word = (id, x, y, text, anchor, tone) => prims.push({ k: "text", id, x, y, text, size: 14, anchor: anchor || "middle", state: tone });
  const gate = (t) => (soft ? (1 - Math.cos((2 * Math.PI * t) / N)) / 2 : 1);
  const list = (t) => gate(t) * Math.cos((2 * Math.PI * turns * t) / N);
  /* the list */
  const X = (t) => 30 + 12.4 * t;
  const Y = (v) => 100 - 58 * v;
  word("w1", 30, 22, "the list, 32 looks", "start", "path");
  word("w2", X(32) + 6, 22, "next round", "start", "muted");
  line("base", [[X(0), Y(0)], [X(43), Y(0)]], "muted", 1.2);
  line("end", [[X(32), 34], [X(32), 166]], "ink", 1.3, true);
  if (soft) line("gate", Array.from({ length: 65 }, (_, k) => [X(k / 2), Y(gate(k / 2))]), "compare", 1.8);
  line("wave", Array.from({ length: 321 }, (_, k) => [X(k / 10), Y(list(k / 10))]), "path", 1.6);
  line("again", Array.from({ length: 111 }, (_, k) => [X(32 + k / 10), Y(list(k / 10))]), "muted", 1.6);
  for (let n = 0; n < 43; n += 1) prims.push({ k: "dot", id: `d${n}`, x: X(n), y: Y(list(n % N)), r: 3.6, state: n < N ? "path" : "muted" });
  /* the drawers */
  const size = (k) => {
    let re = 0;
    let im = 0;
    for (let n = 0; n < N; n += 1) {
      re += list(n) * Math.cos((2 * Math.PI * k * n) / N);
      im -= list(n) * Math.sin((2 * Math.PI * k * n) / N);
    }
    return (Math.hypot(re, im) * (soft ? 4 : 2) * (k === 0 || k === 16 ? 0.5 : 1)) / N;
  };
  const U = (k) => 46 + 31.6 * k;
  const V = (v) => 352 - 128 * v;
  word("w3", 30, 206, longer > 1 ? `the drawers, with ${N * (longer - 1)} zeros appended` : "the drawers", "start", "active");
  line("one", [[U(0) - 12, V(1)], [U(16) + 6, V(1)]], "muted", 1.1, true);
  line("floor", [[U(0) - 12, V(0)], [U(16) + 6, V(0)]], "ink", 1.4);
  line("smooth", Array.from({ length: 319 }, (_, k) => [U(0.02 + k / 20), V(size(0.02 + k / 20))]), "muted", 1.8);
  let most = 0;
  for (let j = 0; j <= 16 * longer; j += 1) {
    const k = j / longer;
    const v = size(k);
    if (v > size(most) + 1e-9) most = k;
    line(`b${j}`, [[U(k), V(0)], [U(k), V(v)]], j % longer ? "active" : "done", longer > 2 ? 2.4 : 4);
    prims.push({ k: "dot", id: `s${j}`, x: U(k), y: V(v), r: longer > 2 ? 3 : 4.5, state: j % longer ? "active" : "done" });
  }
  for (const k of [0, 4, 8, 12, 16]) word(`x${k}`, U(k), 372, String(k));
  word("w4", U(16) + 6, 394, "turns in the whole list", "end");
  const fits = Math.abs(turns - Math.round(turns)) < 1e-6;
  const far = Math.max(...[4, 5, 6].map((d) => (Math.round(turns) + d <= 16 ? size(Math.round(turns) + d) : 0)));
  const said = soft
    ? "The ends are gentle and meet at zero. The far drawers are nearly empty, and the main line is broader."
    : fits
      ? "The wave closes up at the end of the list. Without zeros only one drawer is full."
      : "At the end of the list there is a jump. The tone leaks into all drawers.";
  return {
    prims,
    caption: said,
    panels: [
      { label: "true turns", value: show(turns, 1) },
      { label: "fullest drawer", value: show(most, longer > 1 ? 3 : 0) },
      { label: "largest leak 4 to 6 turns further up", value: show(far, 3) },
    ],
  };
}
/* end of drawers */

/* The layers of the exponential function as a walk in the plane, with the rest of the way as a leash. */
function strides(p) {
  const turn = Math.round(num(p.turn, 90, 0, 180) / 5) * 5;
  const r = Math.round(num(p.r, 2, 0, 6) * 4) / 4;
  const n = Math.round(num(p.n, 5, 1, 20));
  const a = (turn * Math.PI) / 180;
  const z = [turn === 90 ? 0 : r * Math.cos(a), turn === 0 || turn === 180 ? 0 : r * Math.sin(a)];
  const places = [[0, 0]];
  const sizes = [];
  let stroke = [1, 0];
  let size = 1;
  for (let k = 0; k < 40; k++) {
    const [u, v] = places[k];
    places.push([u + stroke[0], v + stroke[1]]);
    sizes.push(size);
    stroke = [(stroke[0] * z[0] - stroke[1] * z[1]) / (k + 1), (stroke[0] * z[1] + stroke[1] * z[0]) / (k + 1)];
    size = (size * r) / (k + 1);
  }
  const end = places[40];
  const span = (i) => [Math.min(...places.map((q) => q[i]), -0.2), Math.max(...places.map((q) => q[i]), 0.2)];
  const [x0, x1] = span(0);
  const [y0, y1] = span(1);
  const scale = Math.min(17 / (x1 - x0), 10.6 / (y1 - y0), 6);
  const X = (u) => (u - (x0 + x1) / 2) * scale;
  const Y = (v) => (v - (y0 + y1) / 2) * scale;
  const prims = [];
  const ring = (id, cx, cy, radius, state, extra) => {
    let run = [];
    let part = 0;
    const flush = () => {
      if (run.length > 1) prims.push({ k: "path", id: `${id}${part++}`, state, width: 1.5, points: run, ...extra });
      run = [];
    };
    for (let i = 0; i <= 180; i++) {
      const u = X(cx + radius * Math.cos((i * Math.PI) / 90));
      const v = Y(cy + radius * Math.sin((i * Math.PI) / 90));
      if (Math.abs(u) <= 9.9 && Math.abs(v) <= 6.7) run.push([sx(u), sy(v)]);
      else flush();
    }
    flush();
  };
  prims.push(segment("ew", -9.8, Y(0), 9.8, Y(0), "muted", { width: 1, opacity: 0.5 }), segment("ns", X(0), -6.7, X(0), 6.7, "muted", { width: 1, opacity: 0.5 }));
  if (turn === 90) ring("one", 0, 0, 1, "muted", { dashed: true });
  const here = places[n];
  const walked = sizes.slice(0, n).reduce((s, v) => s + v, 0);
  const left = Math.max(Math.exp(r) - walked, 0);
  if (left * scale > 0.12) ring("leash", here[0], here[1], left, "warn");
  for (let k = 0; k < n; k++) {
    const [u, v] = places[k];
    const [s, w] = places[k + 1];
    const long = Math.hypot(s - u, w - v) * scale > 0.7;
    const state = k === n - 1 ? "active" : "path";
    if (long) prims.push({ k: "edge", id: `e${k}`, x1: sx(X(u)), y1: sy(Y(v)), x2: sx(X(s)), y2: sy(Y(w)), arrow: true, state });
    else prims.push(segment(`p${k}`, X(u), Y(v), X(s), Y(w), state, { width: 2.5 }));
  }
  prims.push({ k: "dot", id: "start", x: sx(X(0)), y: sy(Y(0)), r: 4.5, state: "ink" }, { k: "dot", id: "end", x: sx(X(end[0])), y: sy(Y(end[1])), r: 6, state: "new" });
  const plain = (v, d) => (Math.abs(v) < 0.5 * 10 ** -d ? "0" : show(v, d));
  const place = ([u, v], d) => (plain(v, d) === "0" ? plain(u, d) : `${plain(u, d)} ${v < 0 ? "−" : "+"} ${plain(Math.abs(v), d)}i`);
  const far = Math.exp(z[0]);
  const digits = far >= 20 ? 1 : 3;
  let line;
  if (r === 0) line = "z is 0. One stroke, and you are there.";
  else if (n < r) line = "The strokes are still growing. Do not stop here.";
  else if (turn === 0) line = "All strokes point to the east. The whole way counts.";
  else if (turn === 180) line = "To and fro on one line. Each stroke takes back most of the one before.";
  else if (turn === 90) line = "Right angles only. The end lies on the dashed circle, at the distance 1 from the start.";
  else if (turn < 90) line = "Less than a right angle. The strokes help each other, and the end is farther away than 1.";
  else line = "More than a right angle. The strokes take each other back, and the end is nearer than 1.";
  return {
    prims,
    caption: line,
    panels: [
      { label: "way walked", value: show(walked, 3), state: "path" },
      { label: "way left", value: left < 0.0005 ? "below 0.001" : show(left, 3), state: "warn" },
      { label: "you are at", value: place(here, digits), state: "active" },
      { label: "the end", value: `${place(end, digits)}, distance ${show(far, 3)}`, state: "new" },
    ],
  };
}
/* end of strides */

/* A Taylor polynomial and the band that the worst value of the next derivative allows around it. */
function walls(p) {
  const one = TOUCHED[p.which] || TOUCHED.exp;
  const n = Math.round(num(p.n, 1, 0, 6));
  const a = Math.round(num(p.a, 0, -2.5, 2.5) * 20) / 20;
  const x = Math.round(num(p.x, 1.5, -3, 3) * 20) / 20;
  const list = one.c(a, n);
  const poly = (u) => list.reduceRight((s, c) => s * (u - a) + c, 0);
  const fine = 0.025;
  const bound = new Map([[0, { size: 0, worst: a }]]);
  for (const d of [-1, 1]) {
    let top = Math.abs(one.c(a, n + 1)[n + 1]);
    let worst = a;
    for (let i = 1; Math.abs(a + d * i * fine) <= 3.0001; i++) {
      const here = Math.abs(one.c(a + d * i * fine, n + 1)[n + 1]);
      if (here > top + 1e-12) { top = here; worst = a + d * i * fine; }
      bound.set(d * i, { size: top * (i * fine) ** (n + 1), worst });
    }
  }
  const at = (u) => bound.get(Math.round((u - a) / fine));
  const wide = 3;
  const tall = 12 / (one.hi - one.lo);
  const Y = (v) => -6 + (v - one.lo) * tall;
  const cut = (v) => Math.max(-6.4, Math.min(6.4, Y(v)));
  const prims = [];
  const steps = [...bound.keys()].sort((u, v) => u - v);
  const edge = (sign) => steps.map((i) => { const u = a + i * fine; return [sx(u * wide), sy(cut(poly(u) + sign * bound.get(i).size))]; });
  prims.push({ k: "path", id: "band", state: "active", fill: true, width: 1, closed: true, points: [...edge(1), ...edge(-1).reverse()] });
  prims.push(segment("xline", -9.4, Y(0), 9.4, Y(0), "muted", { width: 1.5 }), segment("yline", 0, -6, 0, 6.4, "muted", { width: 1.5 }));
  for (let k = -3; k <= 3; k++) {
    if (k) prims.push(segment(`t${k}`, k * wide, Y(0) - 0.12, k * wide, Y(0) + 0.12, "muted"), { k: "text", id: `x${k}`, x: sx(k * wide), y: sy(Y(0)) + 15, text: show(k), size: 12, variant: "mono", state: "muted" });
  }
  const step = one.hi - one.lo > 6 ? 2 : 1;
  for (let v = Math.ceil(one.lo / step) * step; v <= one.hi; v += step) {
    if (v) prims.push(segment(`u${v}`, -0.12, Y(v), 0.12, Y(v), "muted"), { k: "text", id: `y${v}`, x: sx(0) - 9, y: sy(Y(v)), text: show(v), size: 12, variant: "mono", state: "muted", anchor: "end" });
  }
  const inside = (g) => (u) => { const y = Y(g(u / wide)); return Number.isFinite(y) ? Math.max(-7.5, Math.min(7.5, y)) : NaN; };
  prims.push(...curve("p", inside(poly), "new", { width: 2.5, from: -9, to: 9 }), ...curve("f", inside(one.f), "compare", { width: 3.5, from: -9, to: 9 }));
  const { size, worst } = at(x);
  const miss = one.f(x) - poly(x);
  prims.push(segment("wall", x * wide, cut(poly(x) - size), x * wide, cut(poly(x) + size), "warn", { width: 3 }));
  prims.push({ k: "dot", id: "place", x: sx(a * wide), y: sy(Y(one.f(a))), r: 6, state: "ink" });
  if (Math.abs(Y(one.f(x))) <= 6.4) prims.push({ k: "dot", id: "truth", x: sx(x * wide), y: sy(Y(one.f(x))), r: 5, state: "warn" });
  const small = (v) => (Math.abs(v) < 1e-9 ? "0" : Math.abs(v) < 0.0001 ? "below 0.0001" : show(v, Math.abs(v) < 0.01 ? 4 : 3));
  let line;
  if (x === a) line = "You stand at the place of contact. Nothing is missing here.";
  else if (size < 1e-9) line = "The next derivative is 0 everywhere. The polynomial is the function itself.";
  else if (2 * size > one.hi - one.lo) line = "At your x the band is wider than the whole picture. The guarantee is true, and it tells you nothing.";
  else if (size < 0.001) line = "The guarantee is below a thousandth. You can stop here.";
  else if (Math.abs(miss) > size / 1.5) line = "The guarantee is close to the miss itself.";
  else line = `The guarantee is ${show(size / Math.max(Math.abs(miss), 1e-9), 1)} times the true miss. Safe, but generous.`;
  return {
    prims,
    caption: line,
    panels: [
      { label: "miss at most", value: small(size), state: "active" },
      { label: "true miss", value: small(miss), state: "warn" },
      { label: `derivative ${n + 1} is worst at`, value: x === a ? "the start" : size < 1e-9 ? "no place, it is 0" : show(worst), state: "ink" },
    ],
  };
}
/* end of walls */

/* A series that is good for large x: what is missing after each number of terms, first less, then more. */
function turning(p) {
  const x = Math.round(num(p.x, 5, 1, 20) * 2) / 2;
  const m = Math.round(num(p.m, 3, 1, 30));
  const slices = 6000;
  const h = 60 / slices;
  let truth = 0;
  for (let i = 0; i <= slices; i++) truth += (i === 0 || i === slices ? 1 : i % 2 ? 4 : 2) * Math.exp(-i * h) / (1 + (i * h) / x);
  truth *= h / 3;
  const next = [];
  const miss = [];
  const sums = [];
  let term = 1;
  let sum = 0;
  for (let k = 1; k <= 30; k++) {
    sum += term;
    term *= -k / x;
    sums[k] = sum;
    next[k] = Math.abs(term);
    miss[k] = Math.abs(truth - sum);
  }
  const best = Math.floor(x);
  const X = (k) => -9.3 + 0.6 * k;
  const Y = (v) => 3.2 + 0.98 * Math.log10(v);
  const prims = [];
  const tens = { 2: "100", 0: "1", "-2": "0.01", "-4": "0.0001", "-6": "10⁻⁶", "-8": "10⁻⁸" };
  for (const e of [2, 0, -2, -4, -6, -8]) {
    prims.push(segment(`g${e}`, X(0), Y(10 ** e), X(30) + 0.3, Y(10 ** e), "muted", { width: 1 }));
    prims.push({ k: "text", id: `n${e}`, x: sx(X(0)) - 6, y: sy(Y(10 ** e)), text: tens[e], size: 12, variant: "mono", state: "muted", anchor: "end" });
  }
  for (const k of [1, 5, 10, 15, 20, 25, 30]) prims.push({ k: "text", id: `k${k}`, x: sx(X(k)), y: sy(-5.4) + 14, text: String(k), size: 12, variant: "mono", state: "muted" });
  prims.push({ k: "text", id: "below", x: sx(X(15.5)), y: sy(-5.4) + 36, text: "number of terms", size: 13, state: "ink" });
  prims.push(segment("now", X(m), -5.3, X(m), 6.3, "new", { width: 2 }));
  const seen = (list) => {
    const points = [];
    for (let k = 1; k <= 30; k++) {
      const y = Y(list[k]);
      if (y <= 6.4 && y >= -5.4) points.push([k, y]);
    }
    return points;
  };
  prims.push({ k: "path", id: "terms", state: "active", width: 2, points: seen(next).map(([k, y]) => [sx(X(k)), sy(y)]) });
  for (const [k, y] of seen(next)) prims.push({ k: "dot", id: `a${k}`, x: sx(X(k)), y: sy(y), r: k === m ? 6 : 3.5, state: "active" });
  for (const [k, y] of seen(miss)) prims.push({ k: "dot", id: `r${k}`, x: sx(X(k)), y: sy(y), r: k === m ? 6 : 3.5, state: "warn" });
  const small = (v) => (v >= 1000 ? "above 1000" : v >= 0.001 ? show(v, 4) : v >= 1e-8 ? v.toFixed(8) : "below 0.00000001");
  let line;
  if (m < best) line = `The terms are still falling. Take one more.`;
  else if (m > best) line = `Too far. The terms grow again from term ${best + 2} on, and every new one makes it worse.`;
  else if (x < 3) line = "This is the best place to stop, but x is too small. The sum is hardly worth anything.";
  else line = "Stop here. The next term is the smallest of all.";
  return {
    prims,
    caption: line,
    panels: [
      { label: `sum of ${m} ${m === 1 ? "term" : "terms"}`, value: Math.abs(sums[m]) >= 1000 ? "above 1000" : show(sums[m], 6), state: "ink" },
      { label: "true value", value: show(truth, 6), state: "ink" },
      { label: "next term, the guarantee", value: small(next[m]), state: "active" },
      { label: "true miss", value: small(miss[m]), state: "warn" },
    ],
  };
}
/* end of turning */

/* Two arrows and their amounts: a walk along the first and then along the second, in the net that they span. */
function mixing(p) {
  const a = Math.round(num(p.a, 1, -4, 4) * 4) / 4;
  const b = Math.round(num(p.b, 1, -4, 4) * 4) / 4;
  const turn = Math.round(num(p.turn, 105, -90, 195) / 15) * 15;
  const rad = Math.PI / 180;
  const u = [3 * Math.cos(15 * rad), 3 * Math.sin(15 * rad)];
  const v = [2.5 * Math.cos(turn * rad), 2.5 * Math.sin(turn * rad)];
  const w = [1.5 * u[0] + 2 * 2.5 * Math.cos(105 * rad), 1.5 * u[1] + 2 * 2.5 * Math.sin(105 * rad)];
  const flat = turn === 15 || turn === 195;
  const prims = [];
  // One street of the net: the part of the line through (x, y) along d that lies in the view.
  const street = (id, x, y, d, state, width, opacity) => {
    let lo = -40;
    let hi = 40;
    for (const [q, dq, range] of [[x, d[0], VIEW.x], [y, d[1], VIEW.y]]) {
      if (Math.abs(dq) < 1e-9) {
        if (q < range[0] || q > range[1]) return;
      } else {
        const s = [(range[0] - q) / dq, (range[1] - q) / dq].sort((m, n) => m - n);
        lo = Math.max(lo, s[0]);
        hi = Math.min(hi, s[1]);
      }
    }
    if (hi > lo) prims.push(segment(id, x + lo * d[0], y + lo * d[1], x + hi * d[0], y + hi * d[1], state, { width, opacity }));
  };
  if (flat) street("line", 0, 0, u, "done", 5, 0.45);
  else {
    for (let k = -9; k <= 9; k++) {
      street(`u${k}`, k * v[0], k * v[1], u, "muted", 1, 0.4);
      street(`v${k}`, k * u[0], k * u[1], v, "muted", 1, 0.4);
    }
  }
  const arrow = (id, from, to, state, extra = {}) => prims.push({ k: "edge", id, x1: sx(from[0]), y1: sy(from[1]), x2: sx(to[0]), y2: sy(to[1]), arrow: true, state, ...extra });
  const mid = [a * u[0], a * u[1]];
  const end = [mid[0] + b * v[0], mid[1] + b * v[1]];
  const inside = (q) => Math.abs(q[0]) <= 10.4 && Math.abs(q[1]) <= 7.2;
  // Long walks may leave the view. Draw only the part that can be seen.
  const walk = (id, from, to, state) => {
    const pts = [];
    for (let k = 0; k <= 200; k++) {
      const q = [from[0] + ((to[0] - from[0]) * k) / 200, from[1] + ((to[1] - from[1]) * k) / 200];
      if (inside(q)) pts.push([sx(q[0]), sy(q[1])]);
    }
    if (pts.length > 1) prims.push({ k: "path", id, points: pts, state, width: 2.5, dashed: true });
  };
  walk("first", [0, 0], mid, "path");
  walk("second", mid, end, "new");
  arrow("u", [0, 0], u, "path");
  arrow("v", [0, 0], v, "new");
  prims.push({ k: "text", id: "un", x: sx(u[0]) + 4, y: sy(u[1]) + 18, text: "u", size: 15, state: "path" });
  prims.push({ k: "text", id: "vn", x: sx(v[0] * 1.16) - 4, y: sy(v[1] * 1.16), text: "v", size: 15, state: "new" });
  prims.push({ k: "dot", id: "zero", x: sx(0), y: sy(0), r: 4, state: "ink" });
  prims.push({ k: "dot", id: "mark", x: sx(w[0]), y: sy(w[1]), r: 9, state: "warn" });
  if (inside(end)) prims.push({ k: "dot", id: "end", x: sx(end[0]), y: sy(end[1]), r: 5, state: "active" });
  const miss = Math.hypot(end[0] - w[0], end[1] - w[1]);
  let line;
  if (flat) line = "Both arrows lie on one line. However far you walk, you never leave it, and the mark is not on it.";
  else if (miss < 0.05) line = `You are on the mark. Its address in this net is ${show(a)} and ${show(b)}, and it has no other.`;
  else if (miss < 1) line = `Close. The mark is ${show(miss)} away.`;
  else line = "Every point of the plane has an address in this net. Walk along u first, then along v.";
  if (!inside(end) && !flat) line = "You have walked out of the picture. Take smaller amounts.";
  return {
    prims,
    caption: line,
    panels: [
      { label: "you are at", value: `(${show(end[0])}, ${show(end[1])})`, state: "active" },
      { label: "the mark is at", value: `(${show(w[0])}, ${show(w[1])})`, state: "warn" },
      { label: "still missing", value: show(miss), state: "ink" },
      { label: "what u and v reach", value: flat ? "one line" : "the whole plane", state: "done" },
    ],
  };
}
/* end of mixing */

/* Walking along the line of b, and the rest that is missing to the tip of a. */
function foot(p) {
  const t = Math.round(num(p.t, 0.5, -2, 4) * 20) / 20;
  const turn = Math.round(num(p.turn, 15, -90, 180) / 15) * 15;
  const size = Math.round(num(p.size, 3, 1.5, 6) * 2) / 2;
  const rad = Math.PI / 180;
  const a = [5, 5];
  const d = [Math.cos(turn * rad), Math.sin(turn * rad)];
  const b = [size * d[0], size * d[1]];
  const ab = a[0] * b[0] + a[1] * b[1];
  const bb = size * size;
  const best = ab / bb;
  const at = [t * b[0], t * b[1]];
  const rest = [a[0] - at[0], a[1] - at[1]];
  const miss = Math.hypot(rest[0], rest[1]);
  const least = Math.hypot(a[0] - best * b[0], a[1] - best * b[1]);
  const tilt = rest[0] * b[0] + rest[1] * b[1];
  const inside = (q) => Math.abs(q[0]) <= 10.4 && Math.abs(q[1]) <= 7.2;
  const near = Math.abs(t - best) <= 0.0251;
  const prims = [];
  const reach = Math.min(Math.abs(d[0]) < 1e-9 ? 99 : 10.4 / Math.abs(d[0]), Math.abs(d[1]) < 1e-9 ? 99 : 7.2 / Math.abs(d[1]));
  prims.push(segment("line", -reach * d[0], -reach * d[1], reach * d[0], reach * d[1], "muted", { width: 1.5, opacity: 0.7 }));
  const arrow = (id, to, state, width) => prims.push({ k: "edge", id, x1: sx(0), y1: sy(0), x2: sx(to[0]), y2: sy(to[1]), arrow: true, state, width });
  if (inside(at)) {
    prims.push(segment("walk", 0, 0, at[0], at[1], "active", { width: 6, opacity: 0.55 }));
    prims.push({ k: "path", id: "rest", points: [[sx(at[0]), sy(at[1])], [sx(a[0]), sy(a[1])]], state: near ? "done" : "warn", width: 2.5, dashed: true });
  }
  arrow("a", a, "path");
  arrow("b", b, "new");
  if (near && miss > 0.8 && inside(at)) {
    const e = [rest[0] / miss, rest[1] / miss];
    const s = 0.42;
    const back = best > 0 ? -s : s;
    const c = [[at[0] + back * d[0], at[1] + back * d[1]], [at[0] + back * d[0] + s * e[0], at[1] + back * d[1] + s * e[1]], [at[0] + s * e[0], at[1] + s * e[1]]];
    prims.push({ k: "path", id: "corner", points: c.map((q) => [sx(q[0]), sy(q[1])]), state: "ink", width: 1.5 });
  }
  prims.push({ k: "text", id: "an", x: sx(a[0]) + 12, y: sy(a[1]) - 10, text: "a", size: 15, state: "path" });
  prims.push({ k: "text", id: "bn", x: sx(b[0] + 0.55 * d[1]), y: sy(b[1] - 0.55 * d[0]), text: "b", size: 15, state: "new" });
  prims.push({ k: "dot", id: "zero", x: sx(0), y: sy(0), r: 4, state: "ink" });
  if (inside(at)) prims.push({ k: "dot", id: "at", x: sx(at[0]), y: sy(at[1]), r: 6, state: "active" });
  let line;
  if (!inside(at)) line = "You have walked out of the picture. The rest gets longer and longer.";
  else if (near && Math.abs(best) < 0.03) line = "The arrow a stands at right angles to the line. The nearest point is 0, and the shadow has no length.";
  else if (near && least < 0.05) line = "The arrow a lies on the line of b. There is no rest.";
  else if (near) line = "This is the foot. The rest stands at right angles to the line, and no other point of the line is nearer.";
  else if (tilt > 0) line = "The rest still leans forward along b. Its dot product with b is positive, so go farther along b.";
  else line = "You have gone too far. The rest leans back, and its dot product with b is negative.";
  return {
    prims,
    caption: line,
    panels: [
      { label: "length of the rest", value: show(miss), state: near ? "done" : "warn" },
      { label: "rest · b", value: show(tilt), state: "ink" },
      { label: "(a · b) / (b · b)", value: `${show(ab)} / ${show(bb)} = ${show(best)}`, state: "active" },
      { label: "shortest possible rest", value: show(least), state: "done" },
    ],
  };
}
/* end of foot */

/* A triangular sail between three hooks, seen from a direction that you choose, with its normal. */
function sail(p) {
  const hb = Math.round(num(p.hb, 4, 2.5, 5.5) * 4) / 4;
  const hc = Math.round(num(p.hc, 2.25, 1.5, 5) * 4) / 4;
  const turn = Math.round(num(p.turn, 20, -80, 80) / 5) * 5;
  const A = [0, 0, 4.5];
  const B = [4, 0, hb];
  const C = [2, 4, hc];
  const u = [4, 0, hb - 4.5];
  const v = [2, 4, hc - 4.5];
  const n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
  const size = Math.hypot(...n);
  const lamp = [3, 1, 3.5];
  const gap = (n[0] * lamp[0] + n[1] * lamp[1] + n[2] * (lamp[2] - 4.5)) / size;
  const slope = (Math.acos(Math.min(1, n[2] / size)) * 180) / Math.PI;
  const r = (turn * Math.PI) / 180;
  const at = (q) => {
    const x = q[0] - 2;
    const y = q[1] - 1.5;
    return [2.15 * (x * Math.cos(r) - y * Math.sin(r)), 2.05 * (q[2] - 2.85) - 0.75 * (x * Math.sin(r) + y * Math.cos(r))];
  };
  const xy = (q) => at(q).map((z, k) => (k ? sy(z) : sx(z)));
  const low = (q) => [q[0], q[1], 0];
  const prims = [];
  const flat = (id, pts, state, width) => prims.push({ k: "path", id, closed: true, fill: true, state, width, points: pts.map(xy) });
  const line = (id, a, b, state, extra = {}) => prims.push({ k: "path", id, points: [xy(a), xy(b)], state, width: 1.5, ...extra });
  flat("shadow", [A, B, C].map(low), "path", 1);
  for (const [id, q] of [["pa", A], ["pb", B], ["pc", C]]) line(id, low(q), q, "muted", { width: 3 });
  line("pole", low(lamp), lamp, "ink", { width: 2.5 });
  const cloth = () => flat("cloth", [A, B, C], slope < 15 ? "warn" : "active", 2);
  const bulb = () => prims.push({ k: "dot", id: "lamp", x: xy(lamp)[0], y: xy(lamp)[1], r: 6, state: gap < 0 ? "done" : "warn" });
  if (gap < 0) {
    bulb();
    cloth();
  } else {
    cloth();
    bulb();
  }
  const mid = [0, 1, 2].map((k) => (A[k] + B[k] + C[k]) / 3);
  const tip = mid.map((q, k) => q + (1.5 * n[k]) / size);
  prims.push({ k: "edge", id: "n", x1: xy(mid)[0], y1: xy(mid)[1], x2: xy(tip)[0], y2: xy(tip)[1], arrow: true, state: "new", width: 3 });
  for (const [name, q] of [["A", A], ["B", B], ["C", C]]) prims.push({ k: "text", id: `t${name}`, x: xy(q)[0], y: xy(q)[1] - 13, text: name, size: 15, state: "ink" });
  let line2;
  if (gap >= 0) line2 = "The lamp sticks through the cloth. Hang the sail higher.";
  else if (slope < 15) line2 = "Too flat. Rain collects on it, and the cloth sags.";
  else if (gap > -0.5) line2 = "The rain runs off, but the lamp is less than half a metre from the cloth.";
  else line2 = "The rain runs off, and the lamp has half a metre of room or more. This is a good sail.";
  return {
    prims,
    caption: line2,
    panels: [
      { label: "u × v", value: `(${show(n[0])}, ${show(n[1])}, ${show(n[2])})`, state: "new" },
      { label: "area, half its length", value: `${show(size / 2)} m²`, state: "active" },
      { label: "slope", value: `${show(slope, 1)}°`, state: slope < 15 ? "warn" : "done" },
      { label: "lamp to cloth", value: gap < 0 ? `${show(-gap)} m below` : `${show(gap)} m above`, state: gap < -0.5 ? "done" : "warn" },
    ],
  };
}
/* end of sail */

/* The letter F and the square net after a two by two matrix, whose columns you choose. */
function letter(p) {
  const q = (v, d) => Math.round(num(v, d, -2, 2) * 10) / 10;
  const a = [q(p.a1, 1), q(p.a2, 0)];
  const b = [q(p.b1, 0.2), q(p.b2, 1)];
  const go = (x, y) => [x * a[0] + y * b[0], x * a[1] + y * b[1]];
  const F = [[0, 0], [1, 0], [1, 2], [2, 2], [2, 3], [1, 3], [1, 4], [3, 4], [3, 5], [0, 5]];
  const area = a[0] * b[1] - a[1] * b[0];
  const la = Math.hypot(a[0], a[1]);
  const lb = Math.hypot(b[0], b[1]);
  const prims = [];
  const near = (u, v) => Math.abs(u - v) < 0.03;
  const lim = [10.4, 7.2];
  /* One line of the net, cut off at the edge of the picture. */
  const wire = (id, from, dir) => {
    let lo = -40;
    let hi = 40;
    for (let k = 0; k < 2; k++) {
      if (Math.abs(dir[k]) < 1e-9) {
        if (Math.abs(from[k]) > lim[k]) return;
      } else {
        const s = (-lim[k] - from[k]) / dir[k];
        const t = (lim[k] - from[k]) / dir[k];
        lo = Math.max(lo, Math.min(s, t));
        hi = Math.min(hi, Math.max(s, t));
      }
    }
    if (hi > lo) prims.push(segment(id, from[0] + lo * dir[0], from[1] + lo * dir[1], from[0] + hi * dir[0], from[1] + hi * dir[1], "path", { width: 1, opacity: 0.35 }));
  };
  const flat = Math.abs(area) < 0.005;
  if (la > 0.05 && lb > 0.05 && !flat) {
    for (let k = -8; k <= 8; k++) {
      wire(`u${k}`, go(0, k), a);
      wire(`v${k}`, go(k, 0), b);
    }
  }
  const shape = (id, pts, state, width, opacity) => prims.push({ k: "path", id, closed: true, fill: true, state, width, opacity, points: pts.map(([x, y]) => [sx(x), sy(y)]) });
  shape("old", F, "muted", 1, 0.8);
  shape("new", F.map(([x, y]) => go(x, y)), flat ? "warn" : "path", flat ? 5 : 2, 1);
  const arrow = (id, to, state, name) => {
    if (Math.hypot(to[0], to[1]) < 0.05) return;
    prims.push({ k: "edge", id, x1: sx(0), y1: sy(0), x2: sx(to[0]), y2: sy(to[1]), arrow: true, state, width: 2 });
    const len = Math.hypot(to[0], to[1]) || 1;
    prims.push({ k: "text", id: `${id}n`, x: sx(to[0] + (0.6 * to[0]) / len), y: sy(to[1] + (0.6 * to[1]) / len), text: name, size: 14, state });
  };
  arrow("a", a, "active", "1");
  arrow("b", b, "done", "2");
  prims.push({ k: "dot", id: "zero", x: sx(0), y: sy(0), r: 4, state: "ink" });
  const square = Math.abs(a[0] * b[0] + a[1] * b[1]) < 0.02 && la > 0.05 && lb > 0.05;
  let line;
  if (near(a[0], 1) && near(a[1], 0) && near(b[0], 0) && near(b[1], 1)) line = "The machine that does nothing.";
  else if (la < 0.05 && lb < 0.05) line = "Everything lands on 0.";
  else if (flat) line = "Both arrows lie on one line. The letter is flattened onto it, and nothing brings it back.";
  else if (square && near(la, 1) && near(lb, 1)) line = area > 0 ? "A pure turn. Lengths and angles stay as they were." : "A mirror. Lengths and angles stay, but the letter is the wrong way round.";
  else if (square && near(la, lb)) line = area > 0 ? "A turn and a stretch, the same in all directions." : "A mirror and a stretch, the same in all directions.";
  else if (near(a[0], -1) && near(a[1], 0) && near(b[0], -0.2) && near(b[1], 1)) line = "This is the baker's letter, as the machine must cut it.";
  else if (area < 0) line = "The way from arrow 1 to arrow 2 goes with the clock, so the letter is the wrong way round.";
  else if (square) line = "The arrows stay at right angles but are not equally long. The letter is stretched more in one direction.";
  else line = "The net is slanted. Right angles are lost, but parallel lines stay parallel.";
  return {
    prims,
    caption: line,
    panels: [
      { label: "typed", value: `${show(a[0])}  ${show(a[1])}  ${show(b[0])}  ${show(b[1])}`, state: "ink" },
      { label: "column 1", value: `(${show(a[0])}, ${show(a[1])})`, state: "active" },
      { label: "column 2", value: `(${show(b[0])}, ${show(b[1])})`, state: "done" },
      { label: "corner (3, 5) lands at", value: `(${show(3 * a[0] + 5 * b[0])}, ${show(3 * a[1] + 5 * b[1])})`, state: "path" },
    ],
  };
}
/* end of letter */

/* A stretch and a turn, done in both orders, with the state in between shown pale. */
function order(p) {
  const deg = Math.round(num(p.turn, 90, -180, 180) / 15) * 15;
  const k = Math.round(num(p.wide, 2, 0.5, 2) * 4) / 4;
  const c = Math.cos((deg * Math.PI) / 180);
  const s = Math.sin((deg * Math.PI) / 180);
  const F = [[0, 0], [1, 0], [1, 2], [2, 2], [2, 3], [1, 3], [1, 4], [3, 4], [3, 5], [0, 5]];
  const turn = ([x, y]) => [c * x - s * y, s * x + c * y];
  const wide = ([x, y]) => [k * x, y];
  const prims = [];
  const size = 0.5;
  const put = (id, mid, pts, state, width, opacity, fill) => prims.push({ k: "path", id, closed: true, fill, state, width, opacity, points: pts.map(([x, y]) => [sx(mid + size * x), sy(size * y - 0.3)]) });
  const side = (id, mid, first, second, state, name) => {
    prims.push(segment(`${id}h`, mid - 4.9, -0.3, mid + 4.9, -0.3, "muted", { width: 1, opacity: 0.6 }));
    prims.push(segment(`${id}v`, mid, -6.2, mid, 5.4, "muted", { width: 1, opacity: 0.6 }));
    put(`${id}1`, mid, F.map(first), "muted", 1.5, 0.8, false);
    put(`${id}2`, mid, F.map((q) => second(first(q))), state, 2.2, 1, true);
    prims.push({ k: "dot", id: `${id}0`, x: sx(mid), y: sy(-0.3), r: 4, state: "ink" });
    prims.push({ k: "text", id: `${id}t`, x: sx(mid), y: sy(6.3), text: name, size: 14, state });
  };
  side("l", -5.1, wide, turn, "path", "QS: first wide, then turn");
  side("r", 5.1, turn, wide, "active", "SQ: first turn, then wide");
  const flat = Math.abs(k - 1) < 1e-9;
  const line = deg % 180 === 0;
  let text;
  if (flat && deg === 0) text = "Neither machine does anything.";
  else if (flat) text = "The stretch is 1, so S is the identity. The order does not matter.";
  else if (deg === 0) text = "The turn is 0, so Q is the identity. The order does not matter.";
  else if (line) text = "Half a turn is a stretch by −1 in every direction. It can be swapped with any machine, so the order does not matter.";
  else if (Math.abs(deg) === 90) text = "A quarter turn: on the left the letter has changed its width, on the right its height.";
  else text = "On the left right angles stay right, because the turn comes last. On the right the letter is slanted.";
  const t = (v) => show(Math.round(v * 100) / 100 + 0);
  return {
    prims,
    caption: text,
    panels: [
      { label: "QS, row 1", value: `${t(k * c)}   ${t(-s)}`, state: "path" },
      { label: "QS, row 2", value: `${t(k * s)}   ${t(c)}`, state: "path" },
      { label: "SQ, row 1", value: `${t(k * c)}   ${t(-k * s)}`, state: "active" },
      { label: "SQ, row 2", value: `${t(s)}   ${t(c)}`, state: "active" },
    ],
  };
}
/* end of order */

/* Two lines in the plane; m times the first is taken away from the second, which turns about the crossing. */
function hinge(p) {
  const q = (v, d, lo, hi) => Math.round(num(v, d, lo, hi) * 4) / 4;
  const m = q(p.m, 0, -2, 4);
  const a = Math.round(num(p.a, 2, -2, 3) * 2) / 2;
  const r = Math.round(num(p.r, 2, -5, 8));
  /* row 1: x + 2y = 6, row 2: a x - y = r */
  const u = 1.55;
  const X = (x) => sx(u * (x - 3));
  const Y = (y) => sy(u * (y - 1.6));
  const box = [-3.5, 9.5, -2.7, 5.9];
  const prims = [];
  const line = (id, A, B, C, state, width, opacity, name) => {
    const pts = [];
    const add = (x, y) => {
      if (x >= box[0] - 1e-9 && x <= box[1] + 1e-9 && y >= box[2] - 1e-9 && y <= box[3] + 1e-9 && !pts.some(([s, t]) => Math.hypot(s - x, t - y) < 1e-6)) pts.push([x, y]);
    };
    if (Math.abs(B) > 1e-9) for (const x of [box[0], box[1]]) add(x, (C - A * x) / B);
    if (Math.abs(A) > 1e-9) for (const y of [box[2], box[3]]) add((C - B * y) / A, y);
    if (pts.length < 2) return;
    const [s, t] = pts;
    prims.push({ k: "edge", id, x1: X(s[0]), y1: Y(s[1]), x2: X(t[0]), y2: Y(t[1]), state, width, opacity });
    if (name) {
      const e = s[0] > t[0] || (s[0] === t[0] && s[1] > t[1]) ? s : t;
      const o = e === s ? t : s;
      const f = 0.07;
      prims.push({ k: "text", id: `${id}t`, x: X(e[0] + f * (o[0] - e[0])), y: Y(e[1] + f * (o[1] - e[1])) - 22, text: name, size: 14, state });
    }
  };
  for (let k = -3; k <= 9; k++) prims.push({ k: "edge", id: `gx${k}`, x1: X(k), y1: Y(box[2]), x2: X(k), y2: Y(box[3]), state: "muted", width: k === 0 ? 1.8 : 0.6, opacity: k === 0 ? 0.9 : 0.35 });
  for (let k = -2; k <= 5; k++) prims.push({ k: "edge", id: `gy${k}`, x1: X(box[0]), y1: Y(k), x2: X(box[1]), y2: Y(k), state: "muted", width: k === 0 ? 1.8 : 0.6, opacity: k === 0 ? 0.9 : 0.35 });
  const A = a - m;
  const B = -1 - 2 * m;
  const C = r - 6 * m;
  const zero = (v) => Math.abs(v) < 1e-9;
  const gone = zero(A) && zero(B);
  line("old", a, -1, r, "muted", 2, 0.9, "");
  line("one", 1, 2, 6, "path", 3, 1, "row 1");
  if (!gone) line("new", A, B, C, "active", 3, 1, "row 2");
  const D = -1 - 2 * a;
  const s = (v) => show(Math.round(v * 100) / 100 + 0);
  let cross = "none";
  if (!zero(D)) {
    const x = (-6 - 2 * r) / D;
    const y = (r - 6 * a) / D;
    cross = `(${s(x)}, ${s(y)})`;
    if (x > box[0] && x < box[1] && y > box[2] && y < box[3]) prims.push({ k: "dot", id: "c", x: X(x), y: Y(y), r: 6, state: "warn" });
  } else if (r === -3) cross = "the whole line";
  const row = (P, Q, R) => {
    const left = [];
    if (!zero(P)) left.push(P === 1 ? "x" : P === -1 ? "−x" : `${s(P)}x`);
    if (!zero(Q)) {
      const t = Math.abs(Q) === 1 ? "y" : `${s(Math.abs(Q))}y`;
      left.push(left.length ? `${Q < 0 ? "−" : "+"} ${t}` : `${Q < 0 ? "−" : ""}${t}`);
    }
    return `${left.join(" ") || "0"} = ${s(R)}`;
  };
  let text;
  if (gone) text = zero(C) ? "0 = 0. The two rows were the same line, and row 2 has brought nothing new. One unknown stays free." : `0 = ${s(C)}. The lines are parallel and never meet. No solution.`;
  else if (zero(D)) text = r === -3 ? "The two rows are the same line. Set m to −0.5 to see how the staircase notices." : "The two lines are parallel, and the new one is parallel to both. Set m to −0.5 to see how the staircase notices.";
  else if (zero(A)) text = `Now x has gone. The line lies flat, and it says y = ${s(C / B)}. That is the staircase.`;
  else if (zero(B)) text = `Now y has gone. The line stands upright, and it says x = ${s(C / A)}.`;
  else if (zero(m)) text = "Nothing has been taken away yet. Move m, and row 2 turns about the crossing point.";
  else text = "The new line is different, but it passes through the same point. No solution is lost, and none is added.";
  return {
    prims,
    caption: text,
    panels: [
      { label: "row 1", value: row(1, 2, 6), state: "path" },
      { label: "row 2 before", value: row(a, -1, r), state: "muted" },
      { label: "row 2 now", value: row(A, B, C), state: "active" },
      { label: "crossing", value: cross, state: "warn" },
    ],
  };
}
/* end of hinge */

/* Two microphones: a small disc round the readings, and the ellipse of what may have been sung and played. */
function undo(p) {
  const f = (v, d) => Math.round(num(v, d, 0, 1) * 20) / 20;
  const a = f(p.p, 0.5);
  const b = f(p.q, 0.4);
  const r = Math.round(num(p.r, 0.3, 0.1, 0.6) * 20) / 20;
  const D = 1 - a * b;
  const lost = D < 1e-9;
  const V = 3;
  const G = 2;
  /* left: tracks, 0 to 6; right: voice and guitar, −1 to 6 */
  const L = [-9.4, -5.2, 1.4, 0, 6.1];
  const R = [2.3, -3.9, 1.27, -1, 6];
  const at = (P) => (x, y) => [sx(P[0] + P[2] * x), sy(P[1] + P[2] * y)];
  const prims = [];
  const clip = (P, x, y, u, v) => {
    let lo = -99;
    let hi = 99;
    for (const [s, d] of [[x, u], [y, v]]) {
      if (Math.abs(d) < 1e-9) {
        if (s < P[3] - 1e-9 || s > P[4] + 1e-9) return null;
      } else {
        const t = [(P[3] - s) / d, (P[4] - s) / d].sort((m, n) => m - n);
        lo = Math.max(lo, t[0]);
        hi = Math.min(hi, t[1]);
      }
    }
    return hi - lo > 1e-6 ? [x + lo * u, y + lo * v, x + hi * u, y + hi * v] : null;
  };
  const seg = (id, P, q, state, o) => {
    if (!q) return;
    const [x1, y1] = at(P)(q[0], q[1]);
    const [x2, y2] = at(P)(q[2], q[3]);
    prims.push({ k: "edge", id, x1, y1, x2, y2, state, ...o });
  };
  const inside = (P, pts) => {
    let out = pts;
    for (const [i, s, e] of [[0, 1, P[3]], [0, -1, P[4]], [1, 1, P[3]], [1, -1, P[4]]]) {
      const d = (q) => s * (q[i] - e);
      const next = [];
      out.forEach((q, k) => {
        const o = out[(k + 1) % out.length];
        if (d(q) >= 0) next.push(q);
        if (d(q) >= 0 !== d(o) >= 0) {
          const t = d(q) / (d(q) - d(o));
          next.push([q[0] + t * (o[0] - q[0]), q[1] + t * (o[1] - q[1])]);
        }
      });
      out = next;
    }
    return out;
  };
  const fill = (id, P, pts, state) => {
    const q = inside(P, pts);
    if (q.length < 3) return;
    prims.push({ k: "path", id, points: q.map(([x, y]) => at(P)(x, y)), closed: true, fill: true, state, width: 2 });
  };
  const word = (id, x, y, text, state, size = 14) => prims.push({ k: "text", id, x: sx(x), y: sy(y), text, size, state });
  const thin = { width: 0.7, opacity: 0.45 };
  for (let k = 0; k <= 12; k++) {
    seg(`n${k}`, L, clip(L, k - 6 * a, k * b - 6, a, 1), "muted", thin);
    seg(`m${k}`, L, clip(L, k * a - 6, k - 6 * b, 1, b), "muted", thin);
  }
  for (let k = -1; k <= 6; k++) {
    seg(`v${k}`, R, [k, -1, k, 6], "muted", k ? thin : { width: 1.8, opacity: 0.9 });
    seg(`g${k}`, R, [-1, k, 6, k], "muted", k ? thin : { width: 1.8, opacity: 0.9 });
  }
  seg("lx", L, [0, 0, 6.1, 0], "muted", { width: 1.8, opacity: 0.9 });
  seg("ly", L, [0, 0, 0, 6.1], "muted", { width: 1.8, opacity: 0.9 });
  const ring = [...Array(72).keys()].map((k) => [r * Math.cos((k * Math.PI) / 36), r * Math.sin((k * Math.PI) / 36)]);
  const m = [V + a * G, b * V + G];
  fill("disc", L, ring.map(([x, y]) => [m[0] + x, m[1] + y]), "warn");
  if (lost) {
    const w = r / 2 / Math.SQRT2;
    fill("may", R, [[-20 - w, 25 - w], [-20 + w, 25 + w], [25 + w, -20 + w], [25 - w, -20 - w]], "warn");
  } else fill("may", R, ring.map(([x, y]) => [V + (x - a * y) / D, G + (y - b * x) / D]), "warn");
  seg("cv", L, [0, 0, 1, b], "path", { width: 2.2, arrow: true });
  seg("cg", L, [0, 0, a, 1], "done", { width: 2.2, arrow: true });
  seg("ev", R, [0, 0, 1, 0], "path", { width: 2.2, arrow: true });
  seg("eg", R, [0, 0, 0, 1], "done", { width: 2.2, arrow: true });
  const [hx, hy] = at(R)(V, G);
  prims.push({ k: "dot", id: "true", x: hx, y: hy, r: 4, state: "active" });
  const [tx, ty] = at(L)(m[0], m[1]);
  prims.push({ k: "dot", id: "seen", x: tx, y: ty, r: 4, state: "active" });
  word("tl", -5.1, 5.3, "what the microphones show", "ink");
  word("tr", 5.5, 5.3, "what may have been", "ink");
  word("xl", -5.1, -6.1, "track 1", "muted", 13);
  word("yl", -9.4, 4.0, "track 2", "muted", 13);
  word("xr", 5.5, -6.1, "voice", "path", 13);
  word("yr", 2.3, 4.4, "guitar", "done", 13);
  const s = (v) => show(Math.round(v * 100) / 100 + 0);
  const s3 = (v) => show(Math.round(v * 1000) / 1000 + 0, 3);
  const ev = Math.hypot(1, a) / D;
  const eg = Math.hypot(1, b) / D;
  let text;
  if (lost) text = "Both microphones hear the same. Every point of the strip could have given these readings, and the strip goes on for ever. There is no inverse.";
  else {
    const grow = Math.max(ev, eg);
    if (a === 0 && b === 0) text = "Each microphone hears only its own side. Nothing has to be undone, and the disc stays a disc.";
    else if (grow < 2) text = "The disc comes back a little larger and drawn out. This is easy to undo.";
    else if (grow < 5) text = "The two arrows come closer to each other, and the disc is drawn out. The sum of voice and guitar is still known well, the difference is not.";
    else text = `The inverse exists, and it makes the error up to ${s(grow)} times as large. Even no voice at all would fit the readings.`;
    if (grow >= 5 && ev * r < 3) text = `The inverse exists, and it makes the error up to ${s(grow)} times as large. The sum of voice and guitar is still known well, the difference is not.`;
  }
  return {
    prims,
    caption: text,
    panels: [
      { label: "ad − bc", value: s3(D), state: "active" },
      { label: "inverse, row 1", value: lost ? "none" : `${s3(1 / D)}, ${s3(-a / D)}`, state: "path" },
      { label: "inverse, row 2", value: lost ? "none" : `${s3(-b / D)}, ${s3(1 / D)}`, state: "done" },
      { label: "voice 3, off by up to", value: lost ? "anything" : s(r * ev), state: "path" },
      { label: "guitar 2, off by up to", value: lost ? "anything" : s(r * eg), state: "done" },
    ],
  };
}
/* end of undo */

/* A tile between two arrows; each edge can slide along the other, and one edge can be stretched. */
function slide(p) {
  const t = Math.round(num(p.t, 0, -1, 0.5) * 20) / 20;
  const s = Math.round(num(p.s, 0, -0.6, 0.6) * 20) / 20;
  const c = Math.round(num(p.c, 1, 0.5, 1.5) * 10) / 10;
  const g = 1.15;
  const at = ([x, y]) => [sx(-6.1 + g * x), sy(-4.1 + g * y)];
  const u0 = [4, 1];
  const v0 = [2, 3];
  const v = [c * (v0[0] + t * u0[0]), c * (v0[1] + t * u0[1])];
  const u = [u0[0] + s * v[0], u0[1] + s * v[1]];
  const prims = [];
  const seg = (id, a, b, state, o) => {
    const [x1, y1] = at(a);
    const [x2, y2] = at(b);
    prims.push({ k: "edge", id, x1, y1, x2, y2, state, ...o });
  };
  for (let k = -3; k <= 13; k++) seg(`gx${k}`, [k, -2], [k, 9], "muted", k ? { width: 0.6, opacity: 0.35 } : { width: 1.8, opacity: 0.9 });
  for (let k = -2; k <= 9; k++) seg(`gy${k}`, [-3, k], [13, k], "muted", k ? { width: 0.6, opacity: 0.35 } : { width: 1.8, opacity: 0.9 });
  const tile = (id, a, b, fill, state, width, opacity) => prims.push({ k: "path", id, closed: true, fill, state, width, opacity, points: [[0, 0], a, [a[0] + b[0], a[1] + b[1]], b].map(at) });
  tile("old", u0, v0, false, "muted", 1.8, 0.9);
  tile("now", u, v, true, "active", 1.8, 0.95);
  seg("u", [0, 0], u, "path", { width: 2.4, arrow: true });
  seg("v", [0, 0], v, "done", { width: 2.4, arrow: true });
  const mid = at([(u[0] + v[0]) / 2, (u[1] + v[1]) / 2]);
  const area = 10 * c;
  const w = (x) => show(Math.round(x * 1000) / 1000 + 0, 3);
  prims.push({ k: "text", id: "a", x: mid[0], y: mid[1], text: w(area), size: 17, state: "ink" });
  const flat = Math.abs(u[1]) < 1e-9;
  const upright = Math.abs(v[0]) < 1e-9;
  let text;
  if (t === 0 && s === 0 && c === 1) text = "The tile between the arrows (4, 1) and (2, 3). Slide the second edge until it stands upright: that happens at −0.5.";
  else if (flat && upright) text = `Both edges stand straight. Width times height is ${w(u[0])} · ${w(v[1])} = ${w(area)}. No formula is needed.`;
  else if (upright) text = `The second edge stands upright. Its length times the way to the right is ${w(v[1])} · ${w(u[0])} = ${w(area)}. Now slide the first edge until it lies flat.`;
  else if (c !== 1) text = `One edge is ${w(c)} times as long, so the area is ${w(c)} times as large. Sliding does not change that.`;
  else text = "The tile has another shape and the same area. Each edge was only pushed along the other one.";
  return {
    prims,
    caption: text,
    panels: [
      { label: "first edge", value: `(${w(u[0])}, ${w(u[1])})`, state: "path" },
      { label: "second edge", value: `(${w(v[0])}, ${w(v[1])})`, state: "done" },
      { label: "ad", value: w(u[0] * v[1]) },
      { label: "bc", value: w(v[0] * u[1]) },
      { label: "ad − bc", value: w(area), state: "active" },
    ],
  };
}
/* end of slide */

/* A cooker over a crooked floor: three handles for four feet, and one screw. */
function wobble(p) {
  const x = Math.round(num(p.x, 5, 0, 5) * 2) / 2;
  const y = Math.round(num(p.y, 1, -1, 6) * 2) / 2;
  const z = Math.round(num(p.z, 3, -1, 6) * 2) / 2;
  const s = Math.round(num(p.s, 0, 0, 4) * 2) / 2;
  const floor = [0, 2, 9, 4];
  const spot = [[0, 0], [1, 0], [1, 1], [0, 1]];
  const at = (k, h) => [sx(-7.6 + 10 * spot[k][0] + 4.6 * spot[k][1]), sy(-5.2 + 4.4 * spot[k][1] + 0.38 * h)];
  const high = [x, x + y, x + y + z, x + z];
  const foot = high.map((h, k) => h - (k === 1 ? s : 0));
  const gap = foot.map((h, k) => h - floor[k]);
  const prims = [];
  const seg = (id, a, b, state, o) => prims.push({ k: "edge", id, x1: a[0], y1: a[1], x2: b[0], y2: b[1], state, ...o });
  for (let k = 0; k < 4; k++) seg(`g${k}`, at(k, 0), at((k + 1) % 4, 0), "muted", { width: 1.2, opacity: 0.6 });
  const leg = 3;
  const top = high.map((h, k) => at(k, h + leg));
  prims.push({ k: "path", id: "top", closed: true, fill: true, state: "active", width: 2, opacity: 0.9, points: top });
  const up = (id, k, h0, h1, state, width) => seg(id, at(k, h0), at(k, h1), state, { width });
  for (let k = 0; k < 4; k++) {
    up(`p${k}`, k, 0, floor[k], "compare", 5);
    const [cx, cy] = at(k, floor[k]);
    seg(`c${k}`, [cx - 13, cy], [cx + 13, cy], "compare", { width: 2.4 });
    up(`l${k}`, k, high[k] + leg, foot[k], gap[k] < 0 ? "warn" : gap[k] === 0 ? "done" : "ink", 3.4);
    const [tx, ty] = top[k];
    prims.push({ k: "text", id: `n${k}`, x: tx + (k === 0 || k === 3 ? -16 : 16), y: ty - 6, text: String(k + 1), size: 15, state: "ink" });
  }
  const w = (v) => show(Math.round(v * 10) / 10 + 0, 1);
  const sum = gap[0] - gap[1] + gap[2] - gap[3];
  const on = gap.filter((g) => g === 0).length;
  const under = gap.map((g, k) => (g < 0 ? k + 1 : 0)).filter(Boolean);
  let text;
  if (on === 4) text = "All four feet stand on the floor. The screw has made the one condition true, and then three handles are enough.";
  else if (under.length) text = `${under.length > 1 ? "Feet" : "Foot"} ${under.join(" and ")} would have to sink into the floor. That is not possible.`;
  else if (on === 3) text = `Three feet stand. The fourth hangs ${w(Math.max(...gap))} mm above the floor. The handles cannot help any more. ${sum < 0 ? "Screw out" : "Turn back"} foot 2.`;
  else if (s === 0) text = "Bring the four gaps to 0 with the three handles. Watch the last number while you try: no handle can change it.";
  else text = "The screw has changed the last number. If it is 0, the handles can bring all four feet to the floor.";
  return {
    prims,
    caption: text,
    panels: [
      ...gap.map((g, k) => ({ label: `gap ${k + 1}`, value: w(g), state: g < 0 ? "warn" : g === 0 ? "done" : undefined })),
      { label: "gap 1 − 2 + 3 − 4", value: w(sum), state: sum === 0 ? "done" : "active" },
    ],
  };
}
/* end of wobble */

/* The means that whole numbers from n people can have: the hundred endings, and the printed mean under a magnifying glass. */
function grain(p) {
  const n = Math.round(num(p.n, 7, 1, 120));
  const mean = Math.round(num(p.mean, 2.35, 2, 3) * 100);
  const possible = (m) => Math.ceil(((m - 0.5) * n) / 100 - 1e-9) <= Math.floor(((m + 0.5) * n) / 100 + 1e-9);
  const prims = [];
  const say = (id, x, y, text, size, state) => prims.push({ k: "text", id, x, y, text, size, anchor: "middle", state });
  const two = (v) => String(v).padStart(2, "0");
  const [left, up, cell] = [34, 60, 25];
  let many = 0;
  for (let ending = 0; ending < 100; ending += 1) {
    const can = possible(200 + ending);
    many += can ? 1 : 0;
    const [x, y] = [left + (ending % 10) * cell, up + Math.floor(ending / 10) * cell];
    const box = (gap) => [[x + gap, y + gap], [x + cell - gap, y + gap], [x + cell - gap, y + cell - gap], [x + gap, y + cell - gap]];
    prims.push({ k: "path", id: `end${ending}`, points: box(2), closed: true, fill: can, state: can ? "done" : "muted", width: can ? 1.6 : 0.8 });
    if (ending === mean % 100) prims.push({ k: "path", id: "mine", points: box(-1), closed: true, state: can ? "path" : "warn", width: 4 });
  }
  say("lhead", left + 5 * cell, 26, `${many} of the 100 endings can occur`, 14, "ink");
  for (let i = 0; i < 10; i += 1) {
    say(`col${i}`, left + (i + 0.5) * cell, up - 11, `${i}`, 11, "muted");
    say(`row${i}`, left - 12, up + (i + 0.5) * cell, `.${i}`, 11, "muted");
  }
  say("lfoot", left + 5 * cell, up + 10 * cell + 20, "row: first decimal, column: second", 12, "muted");
  const [mid, wide, y0] = [438, 1050, 190];
  const at = (v) => mid + (v - mean / 100) * wide;
  const can = possible(mean);
  const band = [at(mean / 100 - 0.005), at(mean / 100 + 0.005)];
  prims.push({ k: "path", id: "room", points: [[band[0], y0 - 62], [band[1], y0 - 62], [band[1], y0 + 40], [band[0], y0 + 40]], closed: true, fill: true, state: can ? "done" : "warn", width: 1.6 });
  prims.push({ k: "path", id: "axis", points: [[310, y0], [566, y0]], state: "ink", width: 2 });
  const [first, last] = [Math.ceil((mean / 100 - 0.12) * n - 1e-9), Math.floor((mean / 100 + 0.12) * n + 1e-9)];
  const near = Math.round((mean * n) / 100);
  for (let k = first; k <= last; k += 1) {
    const x = at(k / n);
    prims.push({ k: "path", id: `tick${k}`, points: [[x, y0 - 14], [x, y0 + 14]], state: k === near ? "path" : "ink", width: k === near ? 4 : 1.8 });
  }
  const nx = Math.min(536, Math.max(340, at(near / n)));
  if (near >= first && near <= last) {
    say("frac", nx, y0 + 62, `${near}/${n} = ${(near / n).toFixed(4)}`, 14, "path");
  } else {
    say("frac", mid, y0 + 62, "no mark within 0.12", 14, "muted");
  }
  say("rhead", mid, 26, "the printed mean, enlarged", 14, "ink");
  say("rmean", mid, y0 - 80, (mean / 100).toFixed(2), 20, can ? "done" : "warn");
  say("verdict", mid, y0 + 104, can ? "possible" : "impossible", 20, can ? "done" : "warn");
  const product = (mean * n) / 100;
  let caption = `${n} ${n === 1 ? "person" : "people"}, mean ${(mean / 100).toFixed(2)}: ${n} · ${(mean / 100).toFixed(2)} = ${product.toFixed(2)}, and that is ${Math.abs(product - near).toFixed(2)} away from ${near}. Allowed is ${(n / 200).toFixed(3)}. `;
  if (many === 100) caption += "Every ending can occur, so the test cannot fail.";
  else if (can) caption += `An invented mean would pass, too, in ${many} of 100 cases.`;
  else caption += "Something in this report is not as it says.";
  return {
    prims,
    caption,
    panels: [
      { label: "mean times people", value: product.toFixed(2) },
      { label: "distance to a whole number", value: `${Math.abs(product - near).toFixed(2)} (allowed ${(n / 200).toFixed(3)})` },
      { label: "endings that can occur", value: `${many} of 100` },
    ],
  };
}
/* end of grain */

/* One way of a trembling ball in two minutes, looked at every 30 seconds or more and more often. */
const wanderWay = [];
function wander(p) {
  const halvings = Math.round(num(p.halvings, 0, 0, 10));
  const radius = num(p.radius, 0.5, 0.2, 1);
  const all = 4096;
  if (wanderWay.length === 0) {
    let seed = 7;
    const dice = () => {
      seed = (seed + 0x6d2b79f5) | 0;
      let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
    let [x, y] = [0, 0];
    wanderWay.push([0, 0]);
    for (let i = 0; i < all; i += 1) {
      const r = Math.sqrt((-2 * Math.log(1 - dice())) / all);
      const a = 2 * Math.PI * dice();
      x += r * Math.cos(a);
      y += r * Math.sin(a);
      wanderWay.push([x, y]);
    }
  }
  const time = 120;
  const spread = 0.2146 / radius;
  const size = Math.sqrt(2 * spread * time);
  const jump = all >> (2 + halvings);
  const every = (time * jump) / all;
  const seen = wanderWay.filter((_, i) => i % jump === 0).map(([x, y]) => [x * size, y * size]);
  let [way, square] = [0, 0];
  for (let i = 1; i < seen.length; i += 1) {
    const step = Math.hypot(seen[i][0] - seen[i - 1][0], seen[i][1] - seen[i - 1][1]);
    way += step;
    square += (step * step) / (seen.length - 1);
  }
  const xs = wanderWay.map((q) => q[0] * size);
  const ys = wanderWay.map((q) => q[1] * size);
  const middle = (v) => (v.reduce((a, b) => Math.max(a, b)) + v.reduce((a, b) => Math.min(a, b))) / 2;
  const [mx, my, scale] = [middle(xs), middle(ys), 10];
  const at = ([x, y]) => [290 + (x - mx) * scale, 190 + (y - my) * scale];
  const points = seen.map(at);
  const prims = [{ k: "path", id: "way", points, state: "path", width: seen.length > 600 ? 0.9 : 1.6 }];
  if (seen.length < 130) points.forEach(([x, y], i) => prims.push({ k: "dot", id: `p${i}`, x, y, r: 2.6, state: "path" }));
  const [first, last] = [points[0], points[points.length - 1]];
  prims.push({ k: "dot", id: "start", x: first[0], y: first[1], r: 5, state: "active" });
  prims.push({ k: "dot", id: "ball", x: last[0], y: last[1], r: Math.max(2.5, radius * scale), state: "done" });
  prims.push({ k: "text", id: "tstart", x: first[0], y: first[1] + 17, text: "start", size: 13, anchor: "middle", state: "ink" });
  prims.push({ k: "text", id: "tend", x: last[0], y: last[1] - 15, text: "end", size: 13, anchor: "middle", state: "ink" });
  prims.push({ k: "path", id: "bar", points: [[24, 388], [24 + 10 * scale, 388]], state: "ink", width: 2.6 });
  prims.push({ k: "text", id: "tbar", x: 24 + 10 * scale + 8, y: 388, text: "0.01 mm", size: 13, anchor: "start", state: "ink" });
  const looks = seen.length - 1;
  const often = every >= 1 ? `every ${show(every, every >= 10 ? 0 : 1)} seconds` : every > 0.75 ? "once a second" : `${show(1 / every, 0)} times a second`;
  let caption = `Somebody looks ${often} and sees ${looks} straight pieces. `;
  if (halvings === 0) caption += "Did the ball really go this way?";
  else if (halvings < 6) caption += "Each piece from before has become two, and they point wherever they like.";
  else caption += "Look twice as often, and the way becomes about 1.4 times as long. That does not end.";
  return {
    prims,
    caption,
    panels: [
      { label: "seen way", value: `${show(way, 0)} µm` },
      { label: "seen speed", value: `${show(way / time, 2)} µm per second` },
      { label: "mean square / (4 · time between looks)", value: `${show(square / (4 * every), 2)} µm² per second` },
    ],
  };
}
/* end of wander */

/* Sutton 1988, Figure 4: the printed points, and the curve for a chosen number of games per evening. */
const eveningPrint = [
  "236 203 175 150 132 119 114 120 143 188 259 367 524",
  "236 195 166 139 121 109 105 109 120 139 163 201 246",
  "236 187 157 146 146 161 183 211 240 273 313 367 430",
  "236 203 221 261 315 379 455 553 686",
];
// Mean error in thousandths for 3 to 12 games, for the dial 0, 0.3, 0.8, 1, and alpha 0, 0.05, ..., 0.6 (40,000 evenings).
const eveningRuns = [
  ["236 216 197 181 167 155 146 140 140 145 157 177 204", "236 212 191 173 157 144 135 129 126 129 136 147 163", "236 205 184 172 167 171 181 198 219 246 276 310 348", "236 219 236 271 316 369 431 502 587 689 813 963 999"],
  ["236 209 186 166 149 136 129 128 137 158 193 246 319", "236 205 178 156 139 126 119 117 121 132 151 176 208", "236 196 171 158 157 165 181 203 231 263 300 344 397", "236 213 232 270 319 377 444 525 626 753 917 999 999"],
  ["236 203 175 152 134 122 118 125 148 193 266 378 544", "236 198 166 142 124 113 110 114 128 149 179 221 277", "236 188 159 147 149 162 183 210 241 278 324 382 457", "236 208 227 269 321 381 452 538 649 797 999 999 999"],
  ["236 197 165 140 121 111 112 129 171 251 391 627 999", "236 191 155 129 112 104 106 117 138 169 214 280 378", "236 180 149 139 145 162 186 214 248 289 341 411 509", "236 202 222 266 320 382 454 543 661 826 999 999 999"],
  ["236 191 156 128 110 103 110 138 201 326 565 999 999", "236 184 145 118 103 99 106 123 149 189 250 349 509", "236 172 141 133 144 164 189 219 253 297 355 438 563", "236 196 218 264 319 381 452 541 660 831 999 999 999"],
  ["236 186 147 118 102 98 111 152 247 456 910 999 999", "236 178 136 109 96 96 108 129 160 211 297 448 718", "236 165 133 129 142 164 191 221 257 302 367 465 624", "236 191 215 262 319 381 453 541 660 833 999 999 999"],
  ["236 180 138 110 95 95 114 164 282 559 999 999 999", "236 172 128 101 91 96 111 134 170 232 347 570 999", "236 158 126 125 142 165 192 222 259 307 376 485 665", "236 186 211 260 318 381 454 545 670 858 999 999 999"],
  ["236 175 131 102 90 94 120 183 339 748 999 999 999", "236 166 120 95 88 97 114 141 182 257 405 716 999", "236 152 121 124 143 168 195 226 264 315 394 527 770", "236 182 210 261 319 382 455 545 668 854 999 999 999"],
  ["236 170 123 95 86 94 124 198 394 955 999 999 999", "236 160 113 89 86 97 117 145 192 280 470 893 999", "236 146 116 122 142 168 195 226 264 316 398 542 817", "236 177 206 259 317 379 452 544 671 865 999 999 999"],
  ["236 165 117 90 84 96 129 211 443 999 999 999 999", "236 155 106 85 85 99 119 148 197 295 520 999 999", "236 140 112 121 143 169 196 226 263 314 394 537 826", "236 174 205 260 319 382 455 546 672 864 999 999 999"],
];
function evening(p) {
  const games = Math.round(num(p.games, 10, 3, 12));
  const which = Math.round(num(p.which, 1, 1, 4)) - 1;
  const dial = [0, 0.3, 0.8, 1][which];
  const read = (row) => row.split(" ").map((v) => Number(v) / 1000);
  const [print, run] = [read(eveningPrint[which]), read(eveningRuns[games - 3][which])];
  const [left, right, low, high, top] = [58, 560, 366, 22, 0.7];
  const px = (i) => left + ((right - left) * i) / 12;
  const py = (v) => low - ((low - high) * v) / top;
  const prims = [];
  const line = (id, points, state, width) => prims.push({ k: "path", id, points, state, width });
  const text = (id, x, y, words, anchor = "middle") => prims.push({ k: "text", id, x, y, text: words, size: 13, anchor, state: "ink" });
  line("ax", [[left, high], [left, low], [right, low]], "ink", 1.6);
  for (let i = 0; i <= 12; i += 2) {
    line(`x${i}`, [[px(i), low], [px(i), low + 5]], "ink", 1.4);
    text(`tx${i}`, px(i), low + 17, (i / 20).toFixed(1));
  }
  for (let j = 1; j <= 7; j += 1) {
    line(`y${j}`, [[left - 5, py(j / 10)], [left, py(j / 10)]], "ink", 1.4);
    text(`ty${j}`, left - 10, py(j / 10) + 1, (j / 10).toFixed(1), "end");
  }
  text("na", 309, low + 32, "α");
  text("ne", left + 8, high - 6, "mean error", "start");
  const curve = [];
  for (let i = 0; i < run.length; i += 1) {
    if (run[i] <= top) curve.push([px(i), py(run[i])]);
    else {
      const part = (top - run[i - 1]) / (run[i] - run[i - 1]);
      curve.push([px(i - 1 + part), py(top)]);
      break;
    }
  }
  line("curve", curve, "path", 2.6);
  print.forEach((v, i) => prims.push({ k: "dot", id: `d${i}`, x: px(i), y: py(v), r: 5, state: "active" }));
  const gap = print.slice(1).reduce((s, v, i) => s + Math.abs(run[i + 1] - v) / v, 0) / (print.length - 1);
  const side = run[2] - print[2];
  let caption = `${games} games per evening, λ = ${dial}. `;
  if (dial === 1 && gap < 0.05) caption += "Here many numbers of games fit. Bosse's curve alone cannot decide the question.";
  else if (gap < 0.07) caption += "The curve goes through the points, except where a few wild games decide. Is it so for every λ?";
  else if (side < -0.01) caption += "At the left the curve is too low: these books have learned more than those in the print.";
  else if (side > 0.004) caption += "At the left the curve is too high: these books have learned less than those in the print.";
  else caption += "At the left it fits, at the right it does not.";
  return {
    prims,
    caption,
    panels: [
      { label: "games per evening", value: String(games) },
      { label: "λ", value: String(dial) },
      { label: "mean distance from the points", value: `${show(100 * gap, 0)} %` },
    ],
  };
}
/* end of evening */

/* Hopfield 1982: a hundred lanterns, a few stored pictures, and the wind. */
function lanternCoin(seed) {
  let a = seed;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function lanternOrder(coin, many) {
  const order = Array.from({ length: many }, (_, i) => i);
  for (let i = many - 1; i > 0; i -= 1) {
    const j = Math.floor(coin() * (i + 1));
    [order[i], order[j]] = [order[j], order[i]];
  }
  return order;
}
function lanterns(p) {
  const many = Math.round(num(p.many, 5, 1, 20));
  const wind = Math.round(num(p.wind, 25, 0, 50));
  const rounds = Math.round(num(p.rounds, 0, 0, 12));
  const people = 100;
  const coin = lanternCoin(2);
  // The first picture is an H, all others are thrown with a coin.
  const letter = (i) => [1, 2, 7, 8].includes(i % 10) || (i % 10 > 2 && i % 10 < 7 && [4, 5].includes(Math.floor(i / 10)));
  const rows = [Array.from({ length: people }, (_, i) => (letter(i) ? 1 : -1))];
  for (let s = 1; s < 20; s += 1) rows.push(Array.from({ length: people }, () => (coin() < 0.5 ? 1 : -1)));
  const stored = rows.slice(0, many);
  const want = rows[0].map((v) => (v + 1) / 2);
  const lights = [...want];
  lanternOrder(coin, people).slice(0, wind).forEach((i) => { lights[i] = 1 - lights[i]; });
  const overlap = stored.map((row) => row.reduce((sum, v, j) => sum + v * lights[j], 0));
  const wrong = () => lights.reduce((sum, v, i) => sum + (v === want[i] ? 0 : 1), 0);
  const history = [wrong()];
  let quiet = false;
  for (let r = 0; r < rounds; r += 1) {
    let changes = 0;
    lanternOrder(coin, people).forEach((i) => {
      const h = stored.reduce((sum, row, s) => sum + row[i] * overlap[s], 0) - many * lights[i];
      const next = h > 0 ? 1 : h < 0 ? 0 : lights[i];
      if (next !== lights[i]) {
        stored.forEach((row, s) => { overlap[s] += (next - lights[i]) * row[i]; });
        lights[i] = next;
        changes += 1;
      }
    });
    history.push(wrong());
    quiet = changes === 0;
  }
  const prims = [];
  const text = (id, x, y, words, anchor = "middle") => prims.push({ k: "text", id, x, y, text: words, size: 13, anchor, state: "ink" });
  const ring = (id, x, y, r, state, width) => {
    const points = Array.from({ length: 25 }, (_, k) => [x + r * Math.cos((k * Math.PI) / 12), y + r * Math.sin((k * Math.PI) / 12)]);
    prims.push({ k: "path", id, points, state, width });
  };
  for (let i = 0; i < people; i += 1) {
    const [x, y] = [34 + 32 * (i % 10), 40 + 32 * Math.floor(i / 10)];
    if (lights[i]) prims.push({ k: "dot", id: `l${i}`, x, y, r: 8, state: "path" });
    else ring(`o${i}`, x, y, 8, "muted", 1.2);
    if (lights[i] !== want[i]) ring(`w${i}`, x, y, 13, "warn", 2.4);
  }
  const [left, right, low, high] = [404, 562, 328, 60];
  const px = (r) => left + ((right - left) * r) / 12;
  const py = (v) => low - ((low - high) * v) / 60;
  prims.push({ k: "path", id: "ax", points: [[left, high - 8], [left, low], [right, low]], state: "ink", width: 1.6 });
  [0, 20, 40, 60].forEach((v) => {
    prims.push({ k: "path", id: `y${v}`, points: [[left - 5, py(v)], [left, py(v)]], state: "ink", width: 1.4 });
    text(`ty${v}`, left - 10, py(v) + 1, String(v), "end");
  });
  [0, 4, 8, 12].forEach((v) => {
    prims.push({ k: "path", id: `x${v}`, points: [[px(v), low], [px(v), low + 5]], state: "ink", width: 1.4 });
    text(`tx${v}`, px(v), low + 17, String(v));
  });
  text("nx", (left + right) / 2, low + 38, "rounds");
  text("ny", (left + right) / 2, high - 24, "wrong lanterns");
  if (history.length > 1) prims.push({ k: "path", id: "way", points: history.map((v, r) => [px(r), py(v)]), state: "active", width: 2.6 });
  history.forEach((v, r) => prims.push({ k: "dot", id: `h${r}`, x: px(r), y: py(v), r: 4, state: "active" }));
  const now = history[history.length - 1];
  let caption = `${many} ${many === 1 ? "picture" : "pictures"} on the cards. `;
  if (rounds === 0) caption += wind === 0 ? "The H stands on the hill without an error. Now let everybody look around." : `The wind has changed ${wind} lanterns. Now let everybody look around.`;
  else if (quiet && now === 0) caption += "All is quiet, and the H stands there without an error.";
  else if (quiet && now <= 10) caption += "All is quiet. The H can be read, but it is not quite right.";
  else if (quiet && now >= 90) caption += "All is quiet, and light and dark are exchanged: the negative of the H.";
  else if (quiet) caption += "All is quiet, but this is not the H. The hill rests in another state.";
  else if (now === 0) caption += "The H is back. In this round somebody has still changed something.";
  else caption += "Somebody has still changed something in this round, so it is not over yet.";
  return {
    prims,
    caption,
    panels: [
      { label: "people per picture", value: show(people / many, 1) },
      { label: "wrong at the start", value: String(history[0]) },
      { label: "wrong now", value: String(now) },
    ],
  };
}
/* end of lanterns */

/* Dasgupta and Gupta 2003: distances before and after a random map. */
function squeezeCoin(seed) {
  let a = seed;
  return () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
function squeezeBell(coin) {
  return Math.sqrt(-2 * Math.log(1 - coin())) * Math.cos(2 * Math.PI * coin());
}
function squeeze(p) {
  const k = Math.round(num(p.k, 10, 1, 300));
  const n = Math.round(num(p.n, 20, 2, 40));
  const toss = Math.round(num(p.toss, 1, 1, 12));
  const dims = 40;
  const eps = 0.5;
  // Forty lists in five groups. However long they are, forty lists fit into forty directions.
  const plan = squeezeCoin(4);
  const middles = Array.from({ length: 5 }, () => Array.from({ length: dims }, () => 0.17 * squeezeBell(plan)));
  const lists = Array.from({ length: 40 }, (_, i) => {
    const wide = 0.02 + 0.13 * plan();
    return middles[i % 5].map((m) => m + wide * squeezeBell(plan));
  }).slice(0, n);
  const coin = squeezeCoin(100 + toss);
  const short = lists.map(() => []);
  for (let r = 0; r < k; r += 1) {
    const row = Array.from({ length: dims }, () => squeezeBell(coin));
    lists.forEach((x, i) => short[i].push(row.reduce((sum, a, j) => sum + a * x[j], 0) / Math.sqrt(k)));
  }
  const gap = (a, b) => Math.sqrt(a.reduce((sum, v, j) => sum + (v - b[j]) ** 2, 0));
  const pairs = [];
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < i; j += 1) {
      const before = gap(lists[i], lists[j]);
      pairs.push({ id: `${i}-${j}`, before, after: gap(short[i], short[j]) });
    }
  }
  const top = 2.6;
  const [left, right, low, high] = [54, 548, 358, 18];
  const px = (v) => left + ((right - left) * v) / top;
  const py = (v) => low - ((low - high) * v) / top;
  const prims = [];
  const text = (id, x, y, words, anchor = "middle") => prims.push({ k: "text", id, x, y, text: words, size: 13, anchor, state: "ink" });
  prims.push({ k: "path", id: "ax", points: [[left, high], [left, low], [right, low]], state: "ink", width: 1.6 });
  [0, 1, 2].forEach((v) => {
    prims.push({ k: "path", id: `x${v}`, points: [[px(v), low], [px(v), low + 5]], state: "ink", width: 1.4 });
    text(`tx${v}`, px(v), low + 17, String(v));
    prims.push({ k: "path", id: `y${v}`, points: [[left - 5, py(v)], [left, py(v)]], state: "ink", width: 1.4 });
    text(`ty${v}`, left - 12, py(v) + 1, String(v), "end");
  });
  text("nx", (left + right) / 2, low + 36, "true distance");
  text("ny", left + 8, high + 4, "distance after the map", "start");
  const ray = (id, slope, state, width) => {
    const end = slope > 1 ? [px(top / slope), py(top)] : [px(top), py(top * slope)];
    prims.push({ k: "path", id, points: [[px(0), py(0)], end], state, width });
  };
  let worst = 0;
  let outside = 0;
  pairs.forEach((pair) => {
    const ratio = (pair.after / pair.before) ** 2;
    const bad = ratio < 1 - eps || ratio > 1 + eps;
    outside += bad ? 1 : 0;
    if (Math.abs(ratio - 1) > Math.abs(worst)) worst = ratio - 1;
    prims.push({ k: "dot", id: pair.id, x: px(pair.before), y: py(Math.min(pair.after, top)), r: bad ? 4 : 3, state: bad ? "warn" : "path" });
  });
  ray("low", Math.sqrt(1 - eps), "ink", 1.8);
  ray("mid", 1, "active", 1.8);
  ray("high", Math.sqrt(1 + eps), "ink", 1.8);
  const asked = Math.ceil((4 * Math.log(n)) / (eps ** 2 / 2 - eps ** 3 / 3));
  let caption = `${n} lists, ${k} ${k === 1 ? "number" : "numbers"} for each. `;
  if (outside === 0) caption += k >= asked ? "Every pair stays in the wedge, as the theorem promises for some throw." : "Every pair stays in the wedge, although k is smaller than the theorem asks.";
  else if (k >= asked) caption += "This throw has failed. The theorem allows that. Throw again.";
  else caption += `${outside} of ${pairs.length} pairs ${outside === 1 ? "lies" : "lie"} outside the wedge.`;
  return {
    prims,
    caption,
    panels: [
      { label: "pairs outside", value: `${outside} of ${pairs.length}` },
      { label: "worst error of a square", value: `${worst < 0 ? "−" : "+"}${Math.round(100 * Math.abs(worst))} %` },
      { label: "usual error, √(2/k)", value: `${Math.round(100 * Math.sqrt(2 / k))} %` },
      { label: "k asked by the theorem", value: String(asked) },
    ],
  };
}
/* end of squeeze */

/* Bell 1964: three directions, two theories, one inequality. */
function tripod(p) {
  const ab = Math.round(num(p.ab, 60, 0, 180));
  const bc = Math.round(num(p.bc, 60, 0, 180));
  const v = num(p.v, 1, 0.5, 1);
  const ac = ab + bc > 180 ? 360 - ab - bc : ab + bc;
  const wave = (t) => -v * Math.cos((t * Math.PI) / 180);
  const line = (t) => -1 + t / 90;
  const [left, right, low, high] = [54, 548, 212, 18];
  const px = (t) => left + ((right - left) * t) / 180;
  const py = (y) => low - ((low - high) * (y + 1.05)) / 2.1;
  const prims = [];
  const text = (id, x, y, words, anchor = "middle", state = "ink") => prims.push({ k: "text", id, x, y, text: words, size: 13, anchor, state });
  prims.push({ k: "path", id: "ax", points: [[left, high], [left, low], [right, low]], state: "ink", width: 1.6 });
  prims.push({ k: "path", id: "zero", points: [[left, py(0)], [right, py(0)]], state: "muted", width: 1.2 });
  [0, 45, 90, 135, 180].forEach((t) => {
    prims.push({ k: "path", id: `x${t}`, points: [[px(t), low], [px(t), low + 5]], state: "ink", width: 1.4 });
    text(`tx${t}`, px(t), low + 17, `${t}°`);
  });
  [-1, 0, 1].forEach((y) => text(`ty${y}`, left - 10, py(y) + 1, String(y).replace("-", "−"), "end"));
  text("ny", left + 10, high + 4, "mean of the product", "start");
  prims.push({ k: "path", id: "line", points: [[px(0), py(-1)], [px(180), py(1)]], state: "active", width: 2.4 });
  prims.push({ k: "path", id: "wave", points: Array.from({ length: 61 }, (_, i) => [px(3 * i), py(wave(3 * i))]), state: "path", width: 2.6 });
  [["ab", ab], ["bc", bc], ["ac", ac]].forEach(([id, t], i) => {
    prims.push({ k: "path", id: `drop-${id}`, points: [[px(t), py(Math.max(wave(t), line(t)))], [px(t), low]], state: "muted", width: 1.2 });
    prims.push({ k: "dot", id: `l-${id}`, x: px(t), y: py(line(t)), r: 4.5, state: "active" });
    prims.push({ k: "dot", id: `w-${id}`, x: px(t), y: py(wave(t)), r: 4.5, state: "path" });
    text(`n-${id}`, px(t), low + 34 + 15 * i, `${id[0]}, ${id[1]}`);
  });
  // The two sides of the inequality: |P(a,b) - P(a,c)| against 2 + P(b,b) + P(b,c).
  const rows = [["particles", wave, "path", 302], ["arrow as a card", line, "active", 356]].map(([name, f, state, y]) => {
    const size = Math.abs(f(ab) - f(ac));
    const most = 2 + f(0) + f(bc);
    const bx = (value) => 170 + (360 * value) / 2;
    const broken = size > most + 1e-9;
    text(`r-${name}`, 158, y + 13, name, "end");
    prims.push({ k: "path", id: `b-${name}`, points: [[170, y], [bx(size), y], [bx(size), y + 24], [170, y + 24]], state: broken ? "warn" : state, width: 1.6, closed: true, fill: true });
    prims.push({ k: "path", id: `m-${name}`, points: [[bx(Math.min(most, 2)), y - 7], [bx(Math.min(most, 2)), y + 31]], state: "ink", width: 3 });
    return { size, most, broken };
  });
  const [wavy, straight] = rows;
  let caption = `a and b: ${ab}°, b and c: ${bc}°, a and c: ${ac}°. `;
  if (wavy.broken) caption += `The particles pass their mark by ${show(wavy.size - wavy.most, 3)}. No list of answers can do that.`;
  else if (v < 0.8) caption += "With so poor a source the particles never pass their mark, whatever the directions.";
  else caption += "The particles do not pass their mark. These directions show nothing.";
  return {
    prims,
    caption,
    panels: [
      { label: "particles: difference", value: show(wavy.size, 3) },
      { label: "particles: at most, for lists", value: show(wavy.most, 3) },
      { label: "arrow: difference", value: show(straight.size, 3) },
      { label: "arrow: at most, for lists", value: show(straight.most, 3) },
    ],
  };
}
/* end of tripod */

/* A ring of short steps, what a map makes of them, and the change divided by the step for every direction. */
const COMPASS = {
  square: { label: "z²", f: (x, y) => [x * x - y * y, 2 * x * y] },
  inverse: { label: "1/z", f: (x, y) => [x / (x * x + y * y), -y / (x * x + y * y)], hole: true },
  grow: { label: "e to the z", f: (x, y) => [Math.exp(x) * Math.cos(y), Math.exp(x) * Math.sin(y)] },
  mirror: { label: "the mirror", f: (x, y) => [x, -y] },
  size: { label: "|z|²", f: (x, y) => [x * x + y * y, 0] },
  parts: { label: "x² + iy²", f: (x, y) => [x * x, y * y] },
};
function compass(p) {
  const one = COMPASS[p.which] || COMPASS.square;
  const x0 = num(p.x, 1, -2, 2);
  const y0 = num(p.y, 0.5, -2, 2);
  const turn = (num(p.turn, 30, 0, 360) * Math.PI) / 180;
  const long = 2 ** -num(p.short, 1, 0, 8);
  const prims = [];
  const word = (id, x, y, text, anchor, tone, size) => prims.push({ k: "text", id, x, y, text, size: size || 14, anchor: anchor || "middle", state: tone });
  const path = (id, points, tone, width, dash) => prims.push({ k: "path", id, points, state: tone, width, dashed: Boolean(dash) });
  const arrow = (id, x, y, dx, dy, tone, width, head) => {
    path(id, [[x, y], [x + dx, y - dy]], tone, width);
    const a = Math.atan2(-dy, dx);
    if (Math.hypot(dx, dy) > 4) path(`${id}h`, [-1, 0, 1].map((s) => (s ? [x + dx - head * Math.cos(a + 0.42 * s), y - dy - head * Math.sin(a + 0.42 * s)] : [x + dx, y - dy])), tone, width);
  };
  word("t1", 118, 20, "the steps", "middle", "ink");
  word("t2", 420, 20, "what becomes of them", "middle", "ink");
  if (one.hole && Math.hypot(x0, y0) <= long * 1.05) {
    word("no", 290, 190, "The ring reaches the place 0, where the function has no value.", "middle", "warn");
    return { prims, caption: "Move away from 0, or make the step shorter.", panels: [{ label: "place z", value: `${show(x0, 2)} ${y0 < 0 ? "−" : "+"} ${show(Math.abs(y0), 2)}i` }] };
  }
  const base = one.f(x0, y0);
  const change = (a) => {
    const w = one.f(x0 + long * Math.cos(a), y0 + long * Math.sin(a));
    return [(w[0] - base[0]) / long, (w[1] - base[1]) / long];
  };
  const answer = (a) => {
    const [u, v] = change(a);
    return [u * Math.cos(a) + v * Math.sin(a), v * Math.cos(a) - u * Math.sin(a)];
  };
  const all = Array.from({ length: 121 }, (_, k) => (Math.PI * 2 * k) / 120);
  const most = Math.max(1e-6, ...all.map((a) => Math.hypot(...change(a))));
  const wide = 74 / Math.max(most, 0.5);
  path("ring", all.map((a) => [118 + 56 * Math.cos(a), 108 - 56 * Math.sin(a)]), "muted", 1.2);
  path("image", all.map((a) => [420 + wide * change(a)[0], 108 - wide * change(a)[1]]), "muted", 1.2);
  for (let k = 0; k < 12; k += 1) {
    const a = (Math.PI * k) / 6;
    arrow(`h${k}`, 118, 108, 56 * Math.cos(a), 56 * Math.sin(a), "path", 1.3, 6);
    arrow(`w${k}`, 420, 108, wide * change(a)[0], wide * change(a)[1], "path", 1.3, 6);
  }
  arrow("hh", 118, 108, 56 * Math.cos(turn), 56 * Math.sin(turn), "active", 4, 11);
  arrow("ww", 420, 108, wide * change(turn)[0], wide * change(turn)[1], "active", 4, 11);
  /* the plane of the answers */
  const far = Math.max(2, 1.12 * Math.max(...all.map((a) => Math.hypot(...answer(a)))));
  const s = 82 / far;
  const cx = 290;
  const cy = 304;
  word("t3", 24, 222, "change divided by step", "start", "ink");
  path("ax", [[cx - 200, cy], [cx + 200, cy]], "muted", 1.2);
  path("ay", [[cx, cy - 88], [cx, cy + 88]], "muted", 1.2);
  const unit = far > 12 ? 10 : far > 5 ? 5 : 1;
  path("u1", [[cx + s * unit, cy - 4], [cx + s * unit, cy + 4]], "muted", 1.4);
  path("u2", [[cx - 4, cy - s * unit], [cx + 4, cy - s * unit]], "muted", 1.4);
  word("n1", cx + s * unit, cy + 17, String(unit), "middle", "muted", 13);
  word("n2", cx - 9, cy - s * unit, unit === 1 ? "i" : `${unit}i`, "end", "muted", 13);
  path("answers", all.map((a) => [cx + s * answer(a)[0], cy - s * answer(a)[1]]), "done", 3);
  const [re, im] = answer(turn);
  prims.push({ k: "dot", id: "now", x: cx + s * re, y: cy - s * im, r: 7, state: "active" });
  const spread = Math.max(...all.map((a) => Math.hypot(answer(a)[0] - re, answer(a)[1] - im)));
  return {
    prims,
    caption: spread < 0.06
      ? "All directions give the same answer, as far as one can see. This is the slope."
      : "The answer depends on the direction. Make the step shorter and see whether the curve shrinks to a point.",
    panels: [
      { label: "place z", value: `${show(x0, 2)} ${y0 < 0 ? "−" : "+"} ${show(Math.abs(y0), 2)}i` },
      { label: "length of the step", value: show(long, 3) },
      { label: "answer in this direction", value: `${show(re, 3)} ${im < 0 ? "−" : "+"} ${show(Math.abs(im), 3)}i` },
      { label: "largest difference to it", value: show(spread, 3) },
    ],
  };
}
/* end of compass */

/* A pipe that has sunk in its tube, and the same picture after the map that moves the pipe into the middle. */
function sleeve(p) {
  const r = num(p.r, 2, 0.5, 4);
  const d = Math.min(num(p.d, 2, 0, 4.4), 5 - r - 0.1);
  const s = 26;
  const prims = [];
  const word = (id, x, y, text, tone) => prims.push({ k: "text", id, x, y, text, size: 15, anchor: "middle", state: tone || "ink" });
  const path = (id, points, tone, width, closed) => prims.push({ k: "path", id, points, state: tone, width, closed: Boolean(closed), fill: closed === "fill" });
  const small = d < 0.01;
  const sum = small ? 0 : (25 + d * d - r * r) / d;
  const a = small ? 0 : (sum - Math.sqrt(sum * sum - 100)) / 2;
  const b = small ? Infinity : 25 / a;
  const k = small ? 5 / r : (a * r) / (5 * (a - d));
  /* w runs from 1/k on the pipe to 1 on the tube; this is the way back */
  const back = (size, turn) => {
    const u = size * Math.cos(turn);
    const v = size * Math.sin(turn);
    if (small) return [5 * u, 5 * v];
    /* the map (z - a)/(z - b) has the size a/5 on the tube, and points to the left on the right side */
    const [x, y] = [(-u * a) / 5, (-v * a) / 5];
    const n = (1 - x) ** 2 + y * y;
    const [e, f] = [a - b * x, -b * y];
    return [(e * (1 - x) - f * y) / n, (f * (1 - x) + e * y) / n];
  };
  const left = ([x, y]) => [140 + s * x, 176 - s * y];
  const right = ([x, y]) => [436 + s * x, 176 - s * y];
  const round = (put, x, size) => Array.from({ length: 73 }, (_, j) => put([x + size * Math.cos((Math.PI * j) / 36), size * Math.sin((Math.PI * j) / 36)]));
  word("t1", 140, 20, "the pipe in its tube");
  word("t2", 436, 20, "after the map");
  path("tube", round(left, 0, 5), "path", 2.6, "fill");
  path("rim", round(right, 0, 5), "path", 2.6, "fill");
  for (let j = 0; j < 24; j += 1) {
    const turn = (Math.PI * (2 * j + 1)) / 24;
    const steps = Array.from({ length: 49 }, (_, i) => k ** (i / 48 - 1));
    const tone = j === 8 ? "active" : "warn";
    path(`h${j}`, steps.map((v) => left(back(v, turn))), tone, j === 8 ? 4 : 1.4);
    path(`r${j}`, steps.map((v) => right([5 * v * Math.cos(turn), 5 * v * Math.sin(turn)])), tone, j === 8 ? 4 : 1.4);
  }
  for (const part of [0.25, 0.5, 0.75]) {
    const size = k ** -part;
    const [one, two] = [back(size, 0)[0], back(size, Math.PI)[0]];
    path(`l${part}`, round(left, (one + two) / 2, Math.abs(one - two) / 2), part === 0.5 ? "done" : "ink", part === 0.5 ? 3.4 : 1.5);
    path(`m${part}`, round(right, 0, 5 * size), part === 0.5 ? "done" : "ink", part === 0.5 ? 3.4 : 1.5);
  }
  path("pipe", round(left, d, r), "compare", 2.4, "fill");
  path("core", round(right, 0, 5 / k), "compare", 2.4, "fill");
  const flow = small ? 1 : ((5 + a) * (b + 5)) / ((5 - a) * (b - 5));
  word("n1", 140, 340, `wool: ${show(5 - r - d, 1)} and ${show(5 - r + d, 1)}`);
  word("n2", 436, 340, `ratio ${show(k, 2)}`);
  return {
    prims,
    caption: "The thick closed line has the temperature half-way between pipe and tube. The thick short line is one way of the heat. Both belong together on the two sheets.",
    panels: [
      { label: "ratio 5 : r in the middle", value: show(5 / r, 2) },
      { label: "ratio k after the map", value: show(k, 2) },
      { label: "loss, compared with the middle", value: `${show(Math.log(5 / r) / Math.log(k), 2)} times` },
      { label: "flow at the thin side : thick side", value: `${show(flow, 1)} : 1` },
    ],
  };
}
/* end of sleeve */

/* Two towns: the share in the upper town, day by day, from two opposite starts. */
function settle(p) {
  const a = num(p.a, 0.3, 0, 1);
  const b = num(p.b, 0.1, 0, 1);
  const k = Math.round(num(p.k, 3, 0, 14));
  const l = 1 - a - b;
  const days = 14;
  const at = (day, share) => [sx(-9.2 + (18.4 * day) / days), sy(-5.6 + 11.2 * share)];
  const prims = [];
  const seg = (id, q, r, state, o) => prims.push({ k: "edge", id, x1: q[0], y1: q[1], x2: r[0], y2: r[1], state, ...o });
  const tag = (id, [x, y], text, state, dy = 5) => prims.push({ k: "text", id, x, y: y + dy, text, size: 14, state });
  seg("floor", at(0, 0), at(days, 0), "muted", { width: 1.4 });
  seg("top", at(0, 1), at(days, 1), "muted", { width: 1, opacity: 0.6 });
  seg("wall", at(0, 0), at(0, 1), "muted", { width: 1.4 });
  tag("t0", [at(0, 0)[0] - 18, at(0, 0)[1]], "0", "muted");
  tag("t1", [at(0, 1)[0] - 18, at(0, 1)[1]], "1", "muted");
  tag("td", [at(days, 0)[0] - 14, at(days, 0)[1]], "days", "muted", 24);
  const still = a + b < 1e-9;
  const home = still ? null : b / (a + b);
  if (!still) seg("home", at(0, home), at(days, home), "done", { width: 2 });
  seg("now", at(k, 0), at(k, 1), "muted", { width: 1.2, opacity: 0.8 });
  const share = (start, day) => (still ? start : home + (start - home) * (day === 0 ? 1 : l ** day));
  const rows = [["u", 1, "active"], ["d", 0, "warn"]];
  for (const [id, start, state] of rows) {
    for (let day = 0; day < days; day++) seg(`${id}s${day}`, at(day, share(start, day)), at(day + 1, share(start, day + 1)), state, { width: 2 });
    for (let day = 0; day <= days; day++) {
      const [x, y] = at(day, share(start, day));
      prims.push({ k: "dot", id: `${id}p${day}`, x, y, r: day === k ? 6 : 3.4, state });
    }
  }
  const w = (q, n) => show(Math.round(q * 10 ** n) / 10 ** n + 0, n);
  const size = Math.abs(l);
  let text;
  if (still) text = "Nobody ever changes the town. Every distribution is steady, and the start is never forgotten.";
  else if (size > 1 - 1e-9) text = "Everybody changes the town every day. The second eigenvalue is −1, and nothing ever settles.";
  else if (size < 1e-9) text = "The second eigenvalue is 0. After a single day the start is forgotten completely.";
  else {
    const need = Math.ceil(Math.log(0.01) / Math.log(size) - 1e-9);
    text = `${l < 0 ? "The second eigenvalue is negative, so the shares jump over the goal and back. " : ""}Each day ${w(size, 2)} of the distance is left. After ${need} ${need === 1 ? "day" : "days"} it is at most one hundredth.`;
  }
  return {
    prims,
    caption: text,
    panels: [
      { label: "second eigenvalue", value: w(l, 2), state: "done" },
      { label: "steady share up", value: still ? "any" : w(home, 3) },
      { label: `day ${k}, all start up`, value: w(share(1, k), 3), state: "active" },
      { label: `day ${k}, all start down`, value: w(share(0, k), 3), state: "warn" },
    ],
  };
}
/* end of settle */

/* Five points and a line: the squares of the errors, and the two sums that are 0 at the best line. */
function fitline(p) {
  const c = num(p.c, 0.5, 0, 5);
  const m = num(p.m, 0.4, -1, 2);
  const last = num(p.last, 4, 0, 6);
  const xs = [0, 1, 2, 3, 4];
  const ys = [1, 3, 2, 5, last];
  const unit = 2.05;
  const X = (x) => -5.4 + unit * x;
  const Y = (y) => -6.2 + unit * y;
  const prims = [];
  const edge = (id, x1, y1, x2, y2, state, o) => prims.push({ k: "edge", id, x1: sx(X(x1)), y1: sy(Y(y1)), x2: sx(X(x2)), y2: sy(Y(y2)), state, ...o });
  edge("floor", -0.5, 0, 6.2, 0, "muted", { width: 1.4 });
  edge("wall", 0, -0.2, 0, 6.4, "muted", { width: 1.4 });
  const e = xs.map((x, i) => ys[i] - c - m * x);
  xs.forEach((x, i) => {
    if (Math.abs(e[i]) < 1e-9) return;
    const y = c + m * x;
    const side = Math.abs(e[i]);
    const corner = [[x, y], [x + side, y], [x + side, ys[i]], [x, ys[i]]].map(([u, v]) => [sx(X(u)), sy(Y(v))]);
    prims.push({ k: "path", id: `q${i}`, closed: true, fill: true, points: corner, state: "warn", width: 1.4 });
  });
  edge("line", -0.5, c - 0.5 * m, 5.4, c + 5.4 * m, "active", { width: 2.8 });
  xs.forEach((x, i) => prims.push({ k: "dot", id: `p${i}`, x: sx(X(x)), y: sy(Y(ys[i])), r: 5.5, state: i === 4 ? "compare" : "ink" }));
  const total = e.reduce((s, v) => s + v * v, 0);
  const sum = e.reduce((s, v) => s + v, 0);
  const lean = e.reduce((s, v, i) => s + v * xs[i], 0);
  const mean = ys.reduce((s, v) => s + v, 0) / 5;
  const slope = ys.reduce((s, v, i) => s + v * (xs[i] - 2), 0) / 10;
  const start = mean - 2 * slope;
  const best = ys.reduce((s, v, i) => s + (v - start - slope * xs[i]) ** 2, 0);
  const w = (q, n) => show(Math.round(q * 10 ** n) / 10 ** n + 0, n);
  let text;
  if (Math.abs(sum) < 0.051 && Math.abs(lean) < 0.051) text = "Both sums are 0. No other line has a smaller total area of the squares.";
  else if (Math.abs(sum) >= 0.051) text = `The errors add up to ${w(sum, 1)}, so the line lies too ${sum > 0 ? "low" : "high"} on the whole. ${lean * sum > 0 ? "" : "And it has the wrong slope. "}Move it until the sum is 0.`;
  else text = `The height is right in the middle, but the errors lean to one side. A ${lean > 0 ? "larger" : "smaller"} slope is better. Turn the line about the middle of the points.`;
  return {
    prims,
    caption: text,
    panels: [
      { label: "area of all squares", value: w(total, 2), state: "warn" },
      { label: "smallest possible", value: w(best, 2), state: "done" },
      { label: "sum of errors", value: w(sum, 1) },
      { label: "sum of error times x", value: w(lean, 1) },
    ],
  };
}
/* end of fitline */

/* Lines of equal height of a x^2 + 2 b x y + c y^2, with the two own directions. */
function landscape(p) {
  const a = num(p.a, 3.5, -4, 5);
  const b = num(p.b, -1, -4, 4);
  const c = num(p.c, 0.5, -4, 5);
  const unit = 2.4;
  const reach = 6.6;
  const prims = [];
  const edge = (id, x1, y1, x2, y2, state, o) => prims.push({ k: "edge", id, x1: sx(x1), y1: sy(y1), x2: sx(x2), y2: sy(y2), state, ...o });
  edge("ax", -9.6, 0, 9.6, 0, "muted", { width: 1.2, arrow: true });
  edge("ay", 0, -6.8, 0, 6.8, "muted", { width: 1.2, arrow: true });
  prims.push({ k: "text", id: "tx", x: sx(9.5), y: sy(-0.6), text: "x", size: 14, state: "muted" });
  prims.push({ k: "text", id: "ty", x: sx(0.55), y: sy(6.4), text: "y", size: 14, state: "muted" });
  const q = (t) => a * Math.cos(t) ** 2 + 2 * b * Math.cos(t) * Math.sin(t) + c * Math.sin(t) ** 2;
  const inside = (r, t) => Math.abs(r * Math.cos(t)) <= 9.6 && Math.abs(r * Math.sin(t)) <= reach;
  let count = 0;
  for (const level of [1, 4, 9, -1, -4, -9]) {
    let run = [];
    const flush = () => {
      if (run.length > 1) {
        const dash = level < 0;
        if (!dash) prims.push({ k: "path", id: `l${count++}`, points: run, state: "done", width: 2 });
        else for (let i = 0; i + 3 < run.length; i += 6) prims.push({ k: "path", id: `l${count++}`, points: run.slice(i, i + 4), state: "warn", width: 2 });
      }
      run = [];
    };
    for (let i = 0; i <= 360; i++) {
      const t = (i * Math.PI) / 180;
      const v = q(t);
      const r = v * level > 1e-9 ? unit * Math.sqrt(level / v) : Infinity;
      if (r < 40 && inside(r, t)) run.push([sx(r * Math.cos(t)), sy(r * Math.sin(t))]);
      else flush();
    }
    flush();
  }
  const mid = (a + c) / 2;
  const half = (a - c) / 2;
  const R = Math.hypot(half, b);
  const t = R < 1e-9 ? 0 : Math.atan2(b, half) / 2;
  const w = (v, n) => show(Math.round(v * 10 ** n) / 10 ** n + 0, n);
  const values = [mid + R, mid - R];
  values.forEach((v, i) => {
    const d = t + (i * Math.PI) / 2;
    const [x, y] = [4.4 * Math.cos(d), 4.4 * Math.sin(d)];
    const s = y < -1e-9 || (Math.abs(y) < 1e-9 && x < 0) ? -1 : 1;
    edge(`e${i}`, 0, 0, s * x, s * y, i === 0 ? "active" : "compare", { width: 3, arrow: true });
    const [lx, ly] = [s * x * 1.16, s * y * 1.16];
    prims.push({ k: "text", id: `n${i}`, x: sx(lx), y: sy(ly) + 5, text: w(v, 2), size: 15, state: i === 0 ? "active" : "compare" });
  });
  const near = 1e-6;
  const low = values[1];
  const high = values[0];
  let text;
  if (Math.abs(high) < near && Math.abs(low) < near) text = "Everything is 0. The land is flat.";
  else if (low > near) text = `A bowl. Every direction goes up, at least ${w(low, 2)} for a step of length 1.`;
  else if (high < -near) text = "A hill. Every direction goes down.";
  else if (Math.abs(low) < near) text = "A gutter. Along one arrow nothing changes, in the other direction it goes up.";
  else if (Math.abs(high) < near) text = "A ridge. Along one arrow nothing changes, in the other direction it goes down.";
  else if (a > 0 && c > 0) text = "A saddle, although both tests along the axes go up. The way down lies between them.";
  else text = "A saddle. It goes up along one arrow and down along the other.";
  return {
    prims,
    caption: text,
    panels: [
      { label: "largest and smallest value", value: `${w(high, 2)} and ${w(low, 2)}` },
      { label: "tests along the axes", value: `${w(a, 1)} and ${w(c, 1)}` },
      { label: "ac − b²", value: w(a * c - b * b, 2), state: a * c - b * b > near ? "done" : "warn" },
    ],
  };
}
/* end of landscape */

/* A cross of two sticks and its picture under the rows (1, k), (0, p): turn it until the right angle survives. */
function survivor(p) {
  const t = (num(p.t, 0, 0, 90) * Math.PI) / 180;
  const k = num(p.k, 1, -1.5, 1.5);
  const q = num(p.p, 1, 0.3, 1.5);
  const prims = [];
  const w = (v, n) => show(Math.round(v * 10 ** n) / 10 ** n + 0, n);
  const draw = (tag, cx, unit, go) => {
    const at = ([x, y]) => [sx(cx + unit * x), sy(0.6 + unit * y)];
    const line = (id, a, b, state, o) => {
      const [m, n] = [at(a), at(b)];
      prims.push({ k: "edge", id: tag + id, x1: m[0], y1: m[1], x2: n[0], y2: n[1], state, ...o });
    };
    const ring = [];
    for (let i = 0; i < 90; i++) {
      const s = (i * Math.PI) / 45;
      ring.push(at(go(Math.cos(s), Math.sin(s))));
    }
    prims.push({ k: "path", id: `${tag}ring`, points: ring, closed: true, fill: true, state: "path", width: 2 });
    const a = go(Math.cos(t), Math.sin(t));
    const b = go(-Math.sin(t), Math.cos(t));
    line("a", [-a[0], -a[1]], a, "active", { width: 3 });
    line("b", [-b[0], -b[1]], b, "compare", { width: 3 });
    prims.push({ k: "dot", id: `${tag}da`, x: at(a)[0], y: at(a)[1], r: 5, state: "active" });
    prims.push({ k: "dot", id: `${tag}db`, x: at(b)[0], y: at(b)[1], r: 5, state: "compare" });
    return [a, b];
  };
  draw("l", -6.8, 2.6, (x, y) => [x, y]);
  const [a, b] = draw("r", 3.4, 2.6, (x, y) => [x + k * y, q * y]);
  prims.push({ k: "text", id: "tl", x: sx(-6.8), y: sy(-6.4), text: "before", size: 14, state: "muted" });
  prims.push({ k: "text", id: "tr", x: sx(3.4), y: sy(-6.4), text: "after", size: 14, state: "muted" });
  const la = Math.hypot(...a);
  const lb = Math.hypot(...b);
  const cos = (a[0] * b[0] + a[1] * b[1]) / (la * lb);
  const angle = (Math.acos(Math.max(-1, Math.min(1, cos))) * 180) / Math.PI;
  const total = 1 + k * k + q * q;
  const root = Math.sqrt(Math.max(0, total * total - 4 * q * q));
  const s1 = Math.sqrt((total + root) / 2);
  const s2 = q / s1;
  const here = Math.abs(angle - 90) < 1.5;
  let text;
  if (root < 1e-9) text = "This table stretches all directions alike. Every right angle survives.";
  else if (here) text = "This right angle survives. The two sticks are the special pair, and their lengths are the singular values.";
  else text = `The sticks were at a right angle. Now they enclose ${w(angle, 0)}°. Turn the cross until it is 90°.`;
  return {
    prims,
    caption: text,
    panels: [
      { label: "angle afterwards", value: `${w(angle, 0)}°`, state: here ? "done" : "active" },
      { label: "half-lengths of the sticks", value: `${w(la, 2)} and ${w(lb, 2)}` },
      { label: "singular values", value: `${w(s1, 2)} and ${w(s2, 2)}` },
    ],
  };
}
/* end of survivor */

/* Two tables and a rule in letters: which row or column of A meets which row or column of B. */
function routes(p) {
  const A = [[1, 2, 0], [3, 1, 2], [0, 1, 4]];
  const B = [[2, 0, 1], [1, 3, 0], [4, 1, 2]];
  const i = Math.round(num(p.i, 1, 1, 3)) - 1;
  const j = Math.round(num(p.j, 2, 1, 3)) - 1;
  const rule = ROUTES[p.which] ? p.which : "plain";
  const one = ROUTES[rule];
  const pairs = one.pairs(i, j);
  const prims = [];
  const size = 2.2;
  const cell = (tag, x0, rows, marked, state) => {
    for (let r = 0; r < 3; r++) {
      for (let c = 0; c < 3; c++) {
        const [l, t] = [x0 + c * size, 4.6 - r * size];
        const k = marked.findIndex(([a, b]) => a === r && b === c);
        const box = [[l, t], [l + size, t], [l + size, t - size], [l, t - size]].map(([x, y]) => [sx(x), sy(y)]);
        prims.push({ k: "path", id: `${tag}${r}${c}`, points: box, closed: true, fill: k >= 0, state: k >= 0 ? state : "muted", width: k >= 0 ? 2.4 : 1 });
        prims.push({ k: "text", id: `${tag}t${r}${c}`, x: sx(l + size / 2), y: sy(t - size / 2), text: String(rows[r][c]), size: k >= 0 ? 19 : 15, state: k >= 0 ? "ink" : "muted" });
      }
    }
  };
  cell("a", -9.2, A, pairs.map((q) => q[0]), "active");
  cell("b", 2.6, B, pairs.map((q) => q[1]), "compare");
  prims.push({ k: "text", id: "na", x: sx(-5.9), y: sy(5.9), text: "A", size: 17, state: "active" });
  prims.push({ k: "text", id: "nb", x: sx(5.9), y: sy(5.9), text: "B", size: 17, state: "compare" });
  const terms = pairs.map(([a, b]) => [A[a[0]][a[1]], B[b[0]][b[1]]]);
  const sum = terms.reduce((s, [u, v]) => s + u * v, 0);
  const work = terms.map(([u, v]) => `${u} · ${v}`).join(" + ");
  prims.push({ k: "text", id: "work", x: sx(0), y: sy(-4.4), text: `${work} = ${sum}`, size: 18, state: "ink" });
  return {
    prims,
    caption: one.say(i + 1, j + 1),
    panels: [
      { label: "in letters", value: one.letters },
      { label: "with matrices", value: `entry (${i + 1}, ${j + 1}) of ${one.sign}`, state: "active" },
      { label: "value", value: String(sum), state: "done" },
    ],
  };
}

const ROUTES = {
  plain: {
    label: "k stands inside in both",
    letters: "sum over k: a(i,k) · b(k,j)",
    sign: "AB",
    pairs: (i, j) => [0, 1, 2].map((k) => [[i, k], [k, j]]),
    say: (i, j) => `The two k are neighbours. Row ${i} of A meets column ${j} of B: the ordinary product.`,
  },
  left: {
    label: "k in front in both",
    letters: "sum over k: a(k,i) · b(k,j)",
    sign: "AᵀB",
    pairs: (i, j) => [0, 1, 2].map((k) => [[k, i], [k, j]]),
    say: (i, j) => `Column ${i} of A meets column ${j} of B. To make the k neighbours, A must be turned round.`,
  },
  right: {
    label: "k behind in both",
    letters: "sum over k: a(i,k) · b(j,k)",
    sign: "ABᵀ",
    pairs: (i, j) => [0, 1, 2].map((k) => [[i, k], [j, k]]),
    say: (i, j) => `Row ${i} of A meets row ${j} of B. To make the k neighbours, B must be turned round.`,
  },
  place: {
    label: "no k at all",
    letters: "no sum: a(i,j) · b(i,j)",
    sign: "A ∘ B",
    pairs: (i, j) => [[[i, j], [i, j]]],
    say: (i, j) => `No letter is summed. Place (${i}, ${j}) meets the same place in the other table, and nothing else.`,
  },
};
/* end of routes */

/* A map with contour lines, a straight cut through it, and the profile along the cut. */
function knife(p) {
  const land = LANDS[p.land] ? p.land : "hills";
  const { f, levels, lift } = LANDS[land];
  const angle = (num(p.angle, 20, 0, 180) * Math.PI) / 180;
  const shift = num(p.shift, 0, -2, 2);
  const prims = [];
  const mx = (x) => sx(-5.1 + 1.52 * x);
  const my = (y) => sy(0.4 + 1.52 * y);
  const half = 3;
  const wall = [[-half, -half], [half, -half], [half, half], [-half, half], [-half, -half]];
  prims.push({ k: "path", id: "frame", points: wall.map(([x, y]) => [mx(x), my(y)]), state: "muted", width: 1 });
  let count = 0;
  for (const level of levels) {
    for (const line of levelLines(f, level, half, 54)) prims.push({ k: "path", id: `c${count++}`, points: line.map(([x, y]) => [mx(x), my(y)]), state: level < 0 ? "compare" : "path", width: 1.4 });
  }
  const d = [Math.cos(angle), Math.sin(angle)];
  const at = (t) => [-shift * d[1] + t * d[0], shift * d[0] + t * d[1]];
  const inside = (t) => at(t).every((v) => Math.abs(v) <= half + 1e-9);
  const ts = [];
  for (let i = -430; i <= 430; i++) if (inside(i / 100)) ts.push(i / 100);
  const [from, to] = [at(ts[0]), at(ts[ts.length - 1])];
  prims.push({ k: "edge", id: "cut", x1: mx(from[0]), y1: my(from[1]), x2: mx(to[0]), y2: my(to[1]), state: "active", width: 3, arrow: true });
  prims.push({ k: "text", id: "t1", x: mx(0), y: sy(5.6), text: "the map", size: 14, state: "muted" });
  prims.push({ k: "text", id: "t2", x: sx(5.2), y: sy(5.6), text: "the profile along the cut", size: 14, state: "muted" });
  const px = (t) => sx(5.2 + t);
  const py = (v) => sy(-2.6 + lift * v);
  prims.push({ k: "edge", id: "base", x1: px(-4.4), y1: py(0), x2: px(4.6), y2: py(0), state: "muted", width: 1.2, arrow: true });
  const g = ts.map((t) => f(...at(t)));
  prims.push({ k: "path", id: "profile", points: ts.map((t, i) => [px(t), py(g[i])]), state: "active", width: 3 });
  let tops = 0;
  let lows = 0;
  for (let i = 2; i < g.length - 2; i++) {
    if (g[i] > g[i - 1] && g[i] >= g[i + 1] && g[i] - Math.min(g[0], g[g.length - 1]) > 0.02) tops++;
    if (g[i] < g[i - 1] && g[i] <= g[i + 1]) lows++;
  }
  const most = Math.max(...g);
  const least = Math.min(...g);
  const word = (n, one, many) => (n === 0 ? `no ${one}` : n === 1 ? `one ${one}` : `${n} ${many}`);
  const flat = most - least < 0.02;
  return {
    prims,
    caption: flat ? "Along this cut the height does not change at all." : `On the way along this cut you meet ${word(tops, "top", "tops")} and ${word(lows, "low point", "low points")}. The land itself: ${LANDS[land].truth}.`,
    panels: [
      { label: "highest and lowest on the cut", value: `${show(most, 2)} and ${show(least, 2)}` },
      { label: "in the middle of the cut", value: show(f(...at(0)), 2) },
    ],
  };
}

const LANDS = {
  hills: { label: "two hills", f: (x, y) => 3.6 * Math.exp(-((x - 1.3) ** 2 + y * y) / 0.9) + 3 * Math.exp(-((x + 1.3) ** 2 + y * y) / 0.9), levels: [0.4, 0.8, 1.2, 1.8, 2.4, 3, 3.4], lift: 1.6, truth: "two hills" },
  pass: { label: "a pass", f: (x, y) => 2 + (x * x - y * y) / 4, levels: [0.25, 0.75, 1.25, 1.75, 2.25, 2.75, 3.25, 3.75], lift: 1.5, truth: "a pass, up on two sides and down on the other two" },
  bowl: { label: "a bowl", f: (x, y) => (x * x + 2 * y * y) / 6, levels: [0.25, 0.75, 1.25, 1.75, 2.25, 2.75, 3.25, 3.75], lift: 1.5, truth: "a bowl" },
  gutter: { label: "a gutter", f: (x, y) => ((x + y) * (x + y)) / 8, levels: [0.25, 0.75, 1.25, 1.75, 2.25, 2.75, 3.25, 3.75], lift: 1.5, truth: "a gutter with a level bottom" },
};

/** Lines of equal height of f on the square from -half to half: marching squares, chained. */
function levelLines(f, level, half, cells) {
  const at = (i) => -half + (2 * half * i) / cells;
  const v = [];
  for (let i = 0; i <= cells; i++) {
    v.push([]);
    for (let j = 0; j <= cells; j++) v[i].push(f(at(i), at(j)));
  }
  const spot = new Map();
  const links = new Map();
  const cross = ([i, j], [p, q]) => {
    const [a, b] = i < p || j < q ? [[i, j], [p, q]] : [[p, q], [i, j]];
    const key = `${a}|${b}`;
    if (!spot.has(key)) {
      const s = (level - v[a[0]][a[1]]) / (v[b[0]][b[1]] - v[a[0]][a[1]]);
      spot.set(key, [at(a[0]) + s * (at(b[0]) - at(a[0])), at(a[1]) + s * (at(b[1]) - at(a[1]))]);
      links.set(key, []);
    }
    return key;
  };
  for (let i = 0; i < cells; i++) {
    for (let j = 0; j < cells; j++) {
      const ring = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]];
      let hits = [];
      ring.forEach((c, k) => {
        const e = ring[(k + 1) % 4];
        if (v[c[0]][c[1]] >= level !== v[e[0]][e[1]] >= level) hits.push(cross(c, e));
      });
      if (hits.length === 4) {
        const middle = ring.reduce((s, c) => s + v[c[0]][c[1]], 0) / 4 >= level;
        if (middle !== v[i][j] >= level) hits = [hits[1], hits[2], hits[3], hits[0]];
      }
      for (let k = 0; k + 1 < hits.length; k += 2) {
        links.get(hits[k]).push(hits[k + 1]);
        links.get(hits[k + 1]).push(hits[k]);
      }
    }
  }
  const used = new Set();
  const lines = [];
  for (const start of [...links.keys()].sort((a, b) => links.get(a).length - links.get(b).length)) {
    if (used.has(start)) continue;
    const line = [start];
    used.add(start);
    for (let next = start; next; ) {
      next = links.get(line[line.length - 1]).find((k) => !used.has(k));
      if (next) {
        line.push(next);
        used.add(next);
      }
    }
    if (line.length > 2 && links.get(line[line.length - 1]).includes(start)) line.push(start);
    if (line.length > 2) lines.push(line.map((k) => spot.get(k)));
  }
  return lines;
}
/* end of knife */

/* Two curves in one letter for two values of the other, and the map with the corners of the rectangle. */
function helper(p) {
  const one = PAIRS[p.pair] ? PAIRS[p.pair] : PAIRS.greenhouse;
  const { f, wide, high, top, step, levels } = one;
  const x0 = wide[0] + ((wide[1] - wide[0]) * num(p.first, 10, 5, 80)) / 100;
  const y0 = high[0] + ((high[1] - high[0]) * num(p.other, 30, 5, 70)) / 100;
  const y1 = y0 + step;
  const h = 1e-3;
  const slope = (y) => (f(x0 + h, y) - f(x0 - h, y)) / (2 * h);
  const mixed = (f(x0 + h, y0 + h) - f(x0 - h, y0 + h) - f(x0 + h, y0 - h) + f(x0 - h, y0 - h)) / (4 * h * h);
  const prims = [];
  const u = (x) => (x - wide[0]) / (wide[1] - wide[0]);
  const v = (y) => (y - high[0]) / (high[1] - high[0]);
  const lx = (x) => sx(-9.2 + 8 * u(x));
  const ly = (z) => sy(-4.6 + (9.2 * z) / top);
  const mx = (x) => sx(1 + 8.4 * u(x));
  const my = (y) => sy(-4.6 + 9.2 * v(y));
  prims.push({ k: "edge", id: "ax", x1: sx(-9.2), y1: sy(-4.6), x2: sx(-0.8), y2: sy(-4.6), state: "muted", width: 1.4, arrow: true });
  prims.push({ k: "edge", id: "ay", x1: sx(-9.2), y1: sy(-4.6), x2: sx(-9.2), y2: sy(5), state: "muted", width: 1.4, arrow: true });
  prims.push({ k: "text", id: "n1", x: sx(-5), y: sy(-5.5), text: one.x, size: 13, state: "muted" });
  prims.push({ k: "text", id: "n2", x: sx(-5.2), y: sy(5.6), text: one.z, size: 13, state: "muted" });
  for (const [id, y, state] of [["low", y0, "path"], ["up", y1, "done"]]) {
    const points = [];
    for (let i = 0; i <= 60; i++) {
      const x = wide[0] + ((wide[1] - wide[0]) * i) / 60;
      points.push([lx(x), ly(f(x, y))]);
    }
    prims.push({ k: "path", id, points, state, width: 2.6 });
    const d = (wide[1] - wide[0]) * 0.1;
    const a = Math.max(wide[0], x0 - d);
    const line = (x) => f(x0, y) + slope(y) * (x - x0);
    prims.push({ k: "edge", id: `t${id}`, x1: lx(a), y1: ly(line(a)), x2: lx(x0 + d), y2: ly(line(x0 + d)), state: "active", width: 4 });
    prims.push({ k: "dot", id: `d${id}`, x: lx(x0), y: ly(f(x0, y)), r: 5, state });
    prims.push({ k: "text", id: `l${id}`, x: sx(-2.3), y: ly(f(wide[0] + 0.86 * (wide[1] - wide[0]), y)) + (f(wide[1], y) > f(wide[1], y === y0 ? y1 : y0) ? -20 : 24), text: `${one.short} = ${show(y, 1)}`, size: 13, state });
  }
  prims.push({ k: "path", id: "frame", points: [[mx(wide[0]), my(high[0])], [mx(wide[1]), my(high[0])], [mx(wide[1]), my(high[1])], [mx(wide[0]), my(high[1])], [mx(wide[0]), my(high[0])]], state: "muted", width: 1 });
  const g = (a, b) => f(wide[0] + ((a + 1) / 2) * (wide[1] - wide[0]), high[0] + ((b + 1) / 2) * (high[1] - high[0]));
  let count = 0;
  for (const level of levels) {
    for (const line of levelLines(g, level, 1, 48)) prims.push({ k: "path", id: `c${count++}`, points: line.map(([a, b]) => [sx(1 + 4.2 * (a + 1)), sy(-4.6 + 4.6 * (b + 1))]), state: "muted", width: 1.4 });
  }
  prims.push({ k: "edge", id: "r1", x1: mx(wide[0]), y1: my(y0), x2: mx(wide[1]), y2: my(y0), state: "path", width: 2.2 });
  prims.push({ k: "edge", id: "r2", x1: mx(wide[0]), y1: my(y1), x2: mx(wide[1]), y2: my(y1), state: "done", width: 2.2 });
  prims.push({ k: "dot", id: "p1", x: mx(x0), y: my(y0), r: 5, state: "path" });
  prims.push({ k: "dot", id: "p2", x: mx(x0), y: my(y1), r: 5, state: "done" });
  prims.push({ k: "text", id: "n3", x: sx(5.2), y: sy(-5.5), text: one.x, size: 13, state: "muted" });
  prims.push({ k: "text", id: "n4", x: sx(5.2), y: sy(5.6), text: `the map (upwards: ${one.y})`, size: 13, state: "muted" });
  const word = Math.abs(mixed) < 5e-4 * one.unit ? "The two slopes are equal. The one letter does not care about the other." : mixed > 0 ? "The slope is larger on the upper line of the map. The two help each other." : "The slope is smaller on the upper line of the map. The two stand in for each other.";
  return {
    prims,
    caption: word,
    panels: [
      { label: `slope at ${one.short} = ${show(y0, 1)}`, value: show(slope(y0), 2) },
      { label: `slope at ${one.short} = ${show(y1, 1)}`, value: show(slope(y1), 2) },
      { label: "mixed derivative", value: Math.abs(mixed) < 5e-4 * one.unit ? "0" : show(mixed, 3) },
    ],
  };
}

const PAIRS = {
  greenhouse: { label: "greenhouse", f: (x, y) => (((60 * x) / (x + 4)) * y) / (y + 4), wide: [0, 14], high: [0, 14], top: 40, step: 4, unit: 1, levels: [3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36], x: "light L", y: "carbon dioxide C", z: "growth", short: "C" },
  house: { label: "heated house", f: (x, y) => (480 * (x - 5)) / (y + 2), wide: [5, 25], high: [2, 18], top: 2400, step: 4, unit: 100, levels: [100, 200, 300, 400, 600, 800, 1000, 1300, 1600, 2000], x: "inside temperature T", y: "insulation d", z: "loss in watts", short: "d" },
  stalls: { label: "two separate stalls", f: (x, y) => 40 * Math.sqrt(x) + 30 * Math.sqrt(y), wide: [0, 9], high: [0, 9], top: 230, step: 2.5, unit: 10, levels: [25, 50, 75, 100, 125, 150, 175, 200], x: "hours at the first stall", y: "hours at the second", z: "takings", short: "y" },
};
/* end of helper */

/* A map, a point with its gradient, a direction to walk in, and the slope for every direction. */
function fallline(p) {
  const land = LANDS[p.land] ? p.land : "hills";
  const { f, levels, truth } = LANDS[land];
  const x = num(p.x, 0.6, -2.5, 2.5);
  const y = num(p.y, 0.8, -2.5, 2.5);
  const angle = num(p.angle, 90, 0, 360);
  const h = 1e-4;
  const g = [(f(x + h, y) - f(x - h, y)) / (2 * h), (f(x, y + h) - f(x, y - h)) / (2 * h)];
  const size = Math.hypot(g[0], g[1]);
  const flat = size < 0.005;
  const u = [Math.cos((angle * Math.PI) / 180), Math.sin((angle * Math.PI) / 180)];
  const here = g[0] * u[0] + g[1] * u[1];
  const prims = [];
  const half = 3;
  const mx = (a) => sx(-5.1 + 1.52 * a);
  const my = (b) => sy(0.4 + 1.52 * b);
  prims.push({ k: "path", id: "frame", points: [[-half, -half], [half, -half], [half, half], [-half, half], [-half, -half]].map(([a, b]) => [mx(a), my(b)]), state: "muted", width: 1 });
  let count = 0;
  for (const level of levels) {
    for (const line of levelLines(f, level, half, 54)) prims.push({ k: "path", id: `c${count++}`, points: line.map(([a, b]) => [mx(a), my(b)]), state: "path", width: 1.3 });
  }
  const inside = (v) => Math.max(-half, Math.min(half, v));
  if (!flat) {
    const reach = 0.35 + 0.28 * Math.min(size, 5);
    prims.push({ k: "edge", id: "grad", x1: mx(x), y1: my(y), x2: mx(inside(x + (reach * g[0]) / size)), y2: my(inside(y + (reach * g[1]) / size)), state: "active", width: 4, arrow: true });
  }
  prims.push({ k: "edge", id: "walk", x1: mx(x), y1: my(y), x2: mx(inside(x + 0.9 * u[0])), y2: my(inside(y + 0.9 * u[1])), state: "done", width: 3, arrow: true });
  prims.push({ k: "dot", id: "me", x: mx(x), y: my(y), r: 5, state: "done" });
  prims.push({ k: "text", id: "t1", x: mx(0), y: sy(5.6), text: "the map", size: 14, state: "muted" });
  prims.push({ k: "text", id: "t2", x: sx(5.3), y: sy(5.6), text: "slope against direction", size: 14, state: "muted" });
  const px = (deg) => sx(1 + (8.4 * deg) / 360);
  const top = Math.max(1, Math.ceil(size));
  const py = (v) => sy(0.4 + (4 * v) / top);
  prims.push({ k: "edge", id: "base", x1: px(0), y1: py(0), x2: px(366), y2: py(0), state: "muted", width: 1.3, arrow: true });
  prims.push({ k: "edge", id: "up", x1: px(0), y1: py(-top), x2: px(0), y2: py(top), state: "muted", width: 1.3, arrow: true });
  for (const deg of [90, 180, 270, 360]) prims.push({ k: "text", id: `d${deg}`, x: px(deg), y: py(0) + 17, text: `${deg}°`, size: 12, state: "muted" });
  const wave = [];
  for (let d = 0; d <= 360; d += 5) wave.push([px(d), py(g[0] * Math.cos((d * Math.PI) / 180) + g[1] * Math.sin((d * Math.PI) / 180))]);
  prims.push({ k: "path", id: "wave", points: wave, state: "path", width: 2.6 });
  if (!flat) {
    const best = ((Math.atan2(g[1], g[0]) * 180) / Math.PI + 360) % 360;
    prims.push({ k: "dot", id: "best", x: px(best), y: py(size), r: 6, state: "active" });
  }
  prims.push({ k: "dot", id: "now", x: px(angle), y: py(here), r: 6, state: "done" });
  let between = flat ? 0 : (Math.acos(Math.max(-1, Math.min(1, here / size))) * 180) / Math.PI;
  if (Math.abs(between) < 0.5) between = 0;
  return {
    prims,
    caption: flat ? `No gradient here: every direction is level. The land: ${truth}.` : Math.abs(here) < 0.03 * size ? "You walk along the contour line, at a right angle to the gradient." : here > 0 ? "You walk uphill. No direction is steeper than the gradient." : "You walk downhill, more than 90 degrees away from the gradient.",
    panels: [
      { label: "gradient", value: `(${show(g[0], 2)}, ${show(g[1], 2)})` },
      { label: "its length, the steepest slope", value: show(size, 2) },
      { label: "slope in your direction", value: flat ? "0" : `${show(here, 2)} = ${show(size, 2)} · cos ${show(between, 0)}°` },
    ],
  };
}
/* end of fallline */

/* A ship on a sea whose temperature depends on time and place: the chart, and what ship and buoy read. */
function ferry(p) {
  const v = num(p.v, 20, -30, 30);
  const a = num(p.a, 0.4, -1, 1);
  const b = num(p.b, -0.05, -0.1, 0.1);
  const road = b * v;
  const total = a + road;
  const prims = [];
  const far = 60;
  const tx = (t) => sx(-8.6 + 3.7 * t);
  const xy = (x) => sy(-0.4 + (4.8 * x) / far);
  prims.push({ k: "path", id: "frame", points: [[0, -far], [2, -far], [2, far], [0, far], [0, -far]].map(([t, x]) => [tx(t), xy(x)]), state: "muted", width: 1 });
  const step = Math.abs(b) > 0.055 ? 1 : 0.5;
  let count = 0;
  for (let k = -20; k <= 20; k++) {
    const d = k * step;
    const ends = [];
    const add = (t, x) => { if (t > -1e-9 && t < 2 + 1e-9 && Math.abs(x) < far + 1e-9 && !ends.some((e) => Math.hypot(e[0] - t, (e[1] - x) / far) < 1e-6)) ends.push([t, x]); };
    if (Math.abs(b) > 1e-9) { add(0, d / b); add(2, (d - 2 * a) / b); }
    if (Math.abs(a) > 1e-9) { add((d + b * far) / a, -far); add((d - b * far) / a, far); }
    if (ends.length >= 2) prims.push({ k: "path", id: `c${count++}`, points: ends.slice(0, 2).map(([t, x]) => [tx(t), xy(x)]), state: "path", width: 1.3 });
  }
  prims.push({ k: "edge", id: "buoy", x1: tx(0), y1: xy(0), x2: tx(2), y2: xy(0), state: "done", width: 3.4, arrow: true });
  prims.push({ k: "edge", id: "ship", x1: tx(0), y1: xy(0), x2: tx(2), y2: xy(2 * v), state: "active", width: 3.8, arrow: true });
  prims.push({ k: "text", id: "t1", x: tx(1), y: sy(5.6), text: "north upwards, time to the right", size: 14, state: "muted" });
  prims.push({ k: "text", id: "t2", x: sx(5.2), y: sy(5.6), text: "what they read", size: 14, state: "muted" });
  prims.push({ k: "text", id: "h1", x: tx(2), y: sy(-6.1), text: "2 hours", size: 12, state: "muted" });
  const top = Math.max(1, Math.ceil(2 * Math.max(Math.abs(a), Math.abs(total)) - 1e-9));
  const px = (t) => sx(2 + 2.9 * t);
  const py = (d) => sy(-0.4 + (4.4 * d) / top);
  prims.push({ k: "edge", id: "base", x1: px(0), y1: py(0), x2: px(2.15), y2: py(0), state: "muted", width: 1.3, arrow: true });
  prims.push({ k: "edge", id: "up", x1: px(0), y1: py(-top), x2: px(0), y2: py(top * 1.05), state: "muted", width: 1.3, arrow: true });
  for (const [id, d] of [["m0", -top], ["m1", 0], ["m2", top]]) prims.push({ k: "text", id, x: px(0) - 24, y: py(d), text: `${12 + d} °C`, size: 12, state: "muted" });
  prims.push({ k: "path", id: "rb", points: [[px(0), py(0)], [px(2), py(2 * a)]], state: "done", width: 3 });
  prims.push({ k: "path", id: "rs", points: [[px(0), py(0)], [px(2), py(2 * total)]], state: "active", width: 3.4 });
  const close = Math.abs(2 * (a - total)) / top < 0.12;
  prims.push({ k: "text", id: "nb", x: px(1.72), y: py(1.72 * a) + (a >= total ? -15 : 17), text: "buoy", size: 14, state: "done" });
  prims.push({ k: "text", id: "ns", x: px(1.72), y: py(1.72 * total) + (a >= total ? 17 : -15), text: "ship", size: 14, state: "active" });
  const flat = Math.abs(total) < 0.005;
  const way = (r) => (r > 0 ? "rises" : "falls");
  let caption = "";
  if (flat && Math.abs(a) < 0.005 && Math.abs(b) < 1e-9) caption = "The water is the same everywhere and always.";
  else if (flat && Math.abs(v) < 0.5) caption = "The ship stands still, and the water at this place does not change.";
  else if (flat) caption = "The ship travels along a line of equal temperature. Its screen stands still.";
  else if (Math.abs(a) < 0.005) caption = `At a fixed place nothing changes. The number on the ship ${way(total)} only because it moves.`;
  else if (a * total < 0) caption = `At a fixed place the temperature ${way(a)}. On the ship it ${way(total)}.`;
  else if (close) caption = `Ship and buoy read ${Math.abs(road) < 0.005 ? "" : "almost "}the same: the temperature ${way(a)}.`;
  else caption = `At a fixed place the temperature ${way(a)}. On the ship it ${way(total)} too, but ${Math.abs(total) > Math.abs(a) ? "faster" : "more slowly"}.`;
  return {
    prims,
    caption,
    panels: [
      { label: "time passes, ∂T/∂t", value: `${show(a, 1)} per hour` },
      { label: "the place changes", value: `${show(b, 2)} · ${show(v, 0)} = ${show(road, 2)}` },
      { label: "on the ship, dT/dt", value: `${show(total, 2)} per hour` },
    ],
  };
}
/* end of ferry */

/* A pen on two strings: the wall in true scale, and how far the drawn line leaves the level one. */
function strings(p) {
  const wide = 125;
  const left = num(p.left, 50, 5, 60);
  const right = num(p.right, 90, 65, 120);
  const deep = num(p.deep, 120, 10, 150);
  const parts = Math.round(num(p.parts, 1, 1, 10));
  const lengths = (x) => [Math.hypot(x, deep), Math.hypot(wide - x, deep)];
  const pen = (a, b) => { const x = (a * a - b * b + wide * wide) / (2 * wide); return [x, Math.sqrt(Math.max(a * a - x * x, 0))]; };
  const drawn = [];
  let worst = 0;
  for (let i = 0; i < parts; i++) {
    const [a0, b0] = lengths(left + ((right - left) * i) / parts);
    const [a1, b1] = lengths(left + ((right - left) * (i + 1)) / parts);
    const steps = Math.max(8, Math.round(64 / parts));
    for (let j = i ? 1 : 0; j <= steps; j++) {
      const t = j / steps;
      const q = pen(a0 + t * (a1 - a0), b0 + t * (b1 - b0));
      drawn.push(q);
      worst = Math.max(worst, Math.abs(q[1] - deep));
    }
  }
  const prims = [];
  const k = 0.072;
  const wx = (x) => sx(-9.3 + k * x);
  const wy = (y) => sy(5.2 - k * y);
  prims.push({ k: "path", id: "wall", points: [[-4, -6], [129, -6], [129, 154], [-4, 154], [-4, -6]].map(([x, y]) => [wx(x), wy(y)]), state: "muted", width: 1 });
  const middle = (left + right) / 2;
  prims.push({ k: "edge", id: "sa", x1: wx(0), y1: wy(0), x2: wx(middle), y2: wy(deep), state: "path", width: 1.8 });
  prims.push({ k: "edge", id: "sb", x1: wx(wide), y1: wy(0), x2: wx(middle), y2: wy(deep), state: "path", width: 1.8 });
  prims.push({ k: "dot", id: "ma", x: wx(0), y: wy(0), r: 6, state: "path" });
  prims.push({ k: "dot", id: "mb", x: wx(wide), y: wy(0), r: 6, state: "path" });
  prims.push({ k: "edge", id: "want", x1: wx(left), y1: wy(deep), x2: wx(right), y2: wy(deep), state: "done", width: 2.6 });
  prims.push({ k: "path", id: "got", points: drawn.map(([x, y]) => [wx(x), wy(y)]), state: "active", width: 2.6 });
  prims.push({ k: "text", id: "t1", x: wx(62.5), y: sy(6.2), text: "the wall", size: 14, state: "muted" });
  prims.push({ k: "text", id: "t2", x: sx(5.6), y: sy(6.2), text: "too low by, in mm", size: 14, state: "muted" });
  const scale = [0.2, 0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500].find((v) => v >= worst * 10) || 1000;
  const cx = (x) => sx(2.2 + (7.2 * (x - left)) / (right - left));
  const cy = (v) => sy(4.2 - (8.6 * v) / scale);
  prims.push({ k: "edge", id: "base", x1: cx(left), y1: cy(0), x2: cx(right), y2: cy(0), state: "done", width: 2.6 });
  prims.push({ k: "edge", id: "down", x1: cx(left), y1: cy(0), x2: cx(left), y2: cy(scale * 1.03), state: "muted", width: 1.3, arrow: true });
  for (const [id, v] of [["m0", 0], ["m1", scale / 2], ["m2", scale]]) prims.push({ k: "text", id, x: cx(left) - 20, y: cy(v), text: show(v, 2), size: 12, state: "muted" });
  prims.push({ k: "path", id: "belly", points: drawn.map(([x, y]) => [cx(Math.max(left, Math.min(right, x))), cy((y - deep) * 10)]), state: "active", width: 3 });
  const [a, b] = lengths(middle);
  const det = (wide * deep) / (a * b);
  const size = worst * 10;
  return {
    prims,
    caption: size < 0.3 ? "Thinner than a pencil line. Nobody will see this belly." : parts === 1 ? "One piece: both ends are right, and in between the pen hangs too low." : `${parts} pieces: the pen is right at ${parts + 1} points, and hangs too low in between.`,
    panels: [
      { label: "largest error", value: `${show(size, size < 1 ? 3 : 1)} mm` },
      { label: "strings in the middle", value: `${show(a, 1)} and ${show(b, 1)} cm` },
      { label: "determinant of J there", value: show(det, 2) },
    ],
  };
}
/* end of strings */

/* Two taps and two wishes: a small square of tap positions and what becomes of it. */
function taps(p) {
  const old = p.heater === "old";
  const hot = num(p.hot, 5.6, 5, 12);
  const cold = num(p.cold, 4.4, 1, 8);
  const heat = (h, c) => (old ? 10 + 300 / (h + c) : (60 * h + 10 * c) / (h + c));
  const lx = (h) => sx(-9 + (7.6 * (h - 4)) / 9);
  const ly = (c) => sy(-5 + (9.6 * c) / 9);
  const rx = (t) => sx(1.6 + (7.6 * (t - 10)) / 65);
  const ry = (f) => sy(-5 + (9.6 * (f - 4)) / 18);
  const prims = [];
  const both = (id, h0, c0, h1, c1, state, width) => {
    prims.push({ k: "edge", id: `${id}l`, x1: lx(h0), y1: ly(c0), x2: lx(h1), y2: ly(c1), state, width });
    const pts = [];
    for (let i = 0; i <= 24; i++) { const h = h0 + ((h1 - h0) * i) / 24, c = c0 + ((c1 - c0) * i) / 24; pts.push([rx(heat(h, c)), ry(h + c)]); }
    prims.push({ k: "path", id: `${id}r`, points: pts, state, width });
  };
  for (let i = 0; i <= 4; i++) { both(`gh${i}`, 5 + 2 * i, 0, 5 + 2 * i, 9, "muted", 1); both(`gc${i}`, 5, 2.25 * i, 13, 2.25 * i, "muted", 1); }
  const flow = hot + cold;
  const t = heat(hot, cold);
  /* the lines of equal flow and of equal temperature through the point */
  const line = (id, dh, dc, state, dash) => {
    let lo = -20, hi = 20;
    for (const [v, d, a, b] of [[hot, dh, 5, 13], [cold, dc, 0, 9]]) if (Math.abs(d) > 1e-9) { const u = (a - v) / d, w = (b - v) / d; lo = Math.max(lo, Math.min(u, w)); hi = Math.min(hi, Math.max(u, w)); }
    prims.push({ k: "edge", id, x1: lx(hot + lo * dh), y1: ly(cold + lo * dc), x2: lx(hot + hi * dh), y2: ly(cold + hi * dc), state, width: dash ? 2.2 : 3.4, dashed: dash });
  };
  if (old) line("same", 1, -1, "path", false); else line("same", hot / flow, cold / flow, "path", false);
  line("flow", 1, -1, "done", true);
  const s = 0.6;
  const corners = [[-s, -s], [s, -s], [s, s], [-s, s]];
  corners.forEach(([a, b], i) => { const [c, d] = corners[(i + 1) % 4]; both(`q${i}`, hot + a, cold + b, hot + c, cold + d, "active", 3); });
  prims.push({ k: "dot", id: "pl", x: lx(hot), y: ly(cold), r: 5, state: "active" });
  prims.push({ k: "dot", id: "pr", x: rx(t), y: ry(flow), r: 5, state: "active" });
  const word = (id, x, y, text, state = "muted") => prims.push({ k: "text", id, x: sx(x), y: sy(y), text, size: 13.5, state });
  word("t1", -5.2, 6, "the taps");
  word("t2", 5.6, 6, "the wishes");
  word("a1", -5.2, -6.1, "hot, 5 to 13");
  word("a2", 5.6, -6.1, "temperature, 10° to 75°");
  word("b1", -8.4, 5.1, "cold");
  word("b2", 1.9, 5.1, "flow");
  const det = old ? 0 : 50 / flow;
  return {
    prims,
    caption: old
      ? "The two lines are one line. The square has collapsed: every wish off this curve stays a wish."
      : "The two lines cross. The square keeps an area, so every wish near this one has its own position of the taps.",
    panels: [
      { label: "temperature", value: `${show(t, 1)}°` },
      { label: "total flow", value: `${show(flow, 1)} litres a minute` },
      { label: "determinant of J", value: show(det, 2) },
    ],
  };
}
/* end of taps */

/* Fog: a flat place, one straight walk across it, and what the walk shows. */
const FOG = {
  pass: { label: "the spot in the fog", f: (x, y) => 4 * x * y * (x * x + y * y - 4), H: [0, -16, 0], half: 0.8 },
  village: { label: "a village", f: (x, y) => 4 * (1 + x) * (1 + y) * ((1 + x) ** 2 + (1 + y) ** 2 - 4) + 8, H: [24, 8, 24], half: 0.8 },
  summit: { label: "a summit", f: (x, y) => 4 * (1 + x) * (y - 1) * ((1 + x) ** 2 + (y - 1) ** 2 - 4) - 8, H: [-24, 8, -24], half: 0.8 },
  two: { label: "x² + 3xy + y²", f: (x, y) => x * x + 3 * x * y + y * y, H: [2, 3, 2], half: 1 },
  gutter: { label: "(x − y)²", f: (x, y) => (x - y) ** 2, H: [2, -2, 2], half: 1 },
  plaster: { label: "the plaster surface", f: (x, y) => (y - x * x) * (y - 3 * x * x), H: [0, 0, 2], half: 1 },
};
function fog(p) {
  const { f, H, half: wide } = FOG[p.place] ? FOG[p.place] : FOG.pass;
  const angle = num(p.angle, 0, 0, 175);
  const half = wide * num(p.reach, 1, 0.1, 1);
  const u = [Math.cos((angle * Math.PI) / 180), Math.sin((angle * Math.PI) / 180)];
  const prims = [];
  const mx = (a) => sx(-5.1 + (4.4 * a) / half);
  const my = (b) => sy(0.1 + (4.4 * b) / half);
  let far = 0;
  for (let i = -12; i <= 12; i++) for (let j = -12; j <= 12; j++) far = Math.max(far, Math.abs(f((half * i) / 12, (half * j) / 12)));
  let count = 0;
  for (const share of [-0.65, -0.35, -0.15, -0.04, 0.04, 0.15, 0.35, 0.65]) {
    for (const line of levelLines((a, b) => f(a * half, b * half), share * far, 1, 48)) prims.push({ k: "path", id: `c${count++}`, points: line.map(([a, b]) => [mx(a * half), my(b * half)]), state: share < 0 ? "compare" : "path", width: 1.4 });
  }
  prims.push({ k: "path", id: "frame", points: [[-half, -half], [half, -half], [half, half], [-half, half], [-half, -half]].map(([a, b]) => [mx(a), my(b)]), state: "muted", width: 1 });
  prims.push({ k: "edge", id: "walk", x1: mx(-half * u[0]), y1: my(-half * u[1]), x2: mx(half * u[0]), y2: my(half * u[1]), state: "active", width: 3.4, arrow: true });
  prims.push({ k: "dot", id: "me", x: mx(0), y: my(0), r: 6, state: "active" });
  const walk = [];
  for (let i = -40; i <= 40; i++) walk.push(f((half * i * u[0]) / 40, (half * i * u[1]) / 40));
  const size = Math.max(...walk.map(Math.abs));
  const level = size < 1e-9 * Math.max(1, far) || size < 1e-12;
  const px = (i) => sx(5.2 + (4 * i) / 40);
  const py = (v) => sy(0.1 + (level ? 0 : (3.9 * v) / size));
  prims.push({ k: "edge", id: "base", x1: px(-40), y1: py(0), x2: px(42), y2: py(0), state: "muted", width: 1.3, dashed: true });
  prims.push({ k: "path", id: "seen", points: walk.map((v, k) => [px(k - 40), py(v)]), state: "active", width: 3 });
  prims.push({ k: "dot", id: "mid", x: px(0), y: py(0), r: 6, state: "active" });
  prims.push({ k: "text", id: "t1", x: mx(0), y: sy(5.7), text: "the map", size: 14, state: "muted" });
  prims.push({ k: "text", id: "t2", x: px(0), y: sy(5.7), text: "the height on this walk", size: 14, state: "muted" });
  const bend = H[0] * u[0] ** 2 + 2 * H[1] * u[0] * u[1] + H[2] * u[1] ** 2;
  const D = H[0] * H[2] - H[1] ** 2;
  const eps = 1e-9 * size;
  const early = [walk[39], walk[41]].map((v) => (v > eps ? 1 : v < -eps ? -1 : 0));
  const late = Math.min(...walk);
  let caption = "On this walk it goes up on one side and down on the other.";
  if (level) caption = "Level all the way. This walk tells you nothing about the others.";
  else if (early[0] > 0 && early[1] > 0) caption = late < -eps ? "Uphill at first, on both sides. Further out it falls below the middle." : "Uphill on both sides. On this walk the middle is the lowest point.";
  else if (early[0] < 0 && early[1] < 0) caption = "Downhill on both sides. On this walk the middle is the highest point.";
  return {
    prims,
    caption,
    panels: [
      { label: "bend in this direction", value: Math.abs(bend) < 1e-9 ? "0" : show(bend, 2) },
      { label: "determinant D of the Hessian", value: show(D, 0) },
      { label: "the test says", value: D < 0 ? "a pass" : D === 0 ? "nothing" : H[0] > 0 ? "a hollow" : "a summit" },
    ],
  };
}
/* end of fog */

/* Budget: a limit, a place on it, and what the next unit brings by each letter. */
const LIMITS = {
  exams: { label: "two exams, most points", f: (x, y) => 12 * Math.sqrt(Math.max(x, 0)) + 16 * Math.sqrt(Math.max(y, 0)), g: (x, y) => x + y, low: 10, high: 35, box: 40, at: (c, t) => [c * t, c * (1 - t)], best: 1 },
  plants: { label: "two power plants, least cost", f: (x, y) => 20 * x + 0.05 * x * x + 10 * y + 0.1 * y * y, g: (x, y) => x + y, low: 200, high: 700, box: 750, at: (c, t) => [c * t, c * (1 - t)], best: -1 },
  bakery: { label: "bakery, least cost for the cakes", f: (x, y) => 20 * x + 5 * y, g: (x, y) => 12 * Math.sqrt(Math.max(x * y, 0)), low: 24, high: 104, box: 25, at: (c, t) => { const root = c / 12, k = 0.5 * Math.exp(4 * (t - 0.58)); return [root * k, root / k]; }, best: -1 },
};
function budget(p) {
  const one = LIMITS[p.case] ? LIMITS[p.case] : LIMITS.exams;
  const c = one.low + ((one.high - one.low) * num(p.limit, 60, 0, 100)) / 100;
  const t = num(p.place, 50, 2, 98) / 100;
  const { f, g, box, at, best: sign } = one;
  const [x, y] = at(c, t);
  const h = box * 1e-5;
  const slope = (fn, a, b) => [(fn(a + h, b) - fn(a - h, b)) / (2 * h), (fn(a, b + h) - fn(a, b - h)) / (2 * h)];
  const df = slope(f, x, y), dg = slope(g, x, y);
  const mx = (a) => sx(-9.2 + (8.4 * a) / box);
  const my = (b) => sy(-4.7 + (8.4 * b) / box);
  const inside = ([a, b]) => a >= 0 && b >= 0 && a <= box && b <= box;
  const prims = [];
  prims.push({ k: "path", id: "frame", points: [[0, 0], [box, 0], [box, box], [0, box], [0, 0]].map(([a, b]) => [mx(a), my(b)]), state: "muted", width: 1 });
  const wide = (fn) => (a, b) => fn((box * (a + 1)) / 2, (box * (b + 1)) / 2);
  let count = 0;
  for (const line of levelLines(wide(f), f(x, y), 1, 60)) prims.push({ k: "path", id: `c${count++}`, points: line.map(([a, b]) => [mx((box * (a + 1)) / 2), my((box * (b + 1)) / 2)]), state: "path", width: 2.4 });
  const road = [];
  let top = [0, -sign * Infinity];
  for (let i = 0; i <= 480; i++) {
    const s = 0.0005 + (0.999 * i) / 480;
    const spot = at(c, s);
    const v = f(...spot);
    if (sign * v > sign * top[1]) top = [s, v];
    road.push([s, spot, v]);
  }
  prims.push({ k: "path", id: "limit", points: road.filter((r) => inside(r[1])).map((r) => [mx(r[1][0]), my(r[1][1])]), state: "compare", width: 3.6 });
  const arrow = (id, d, size, state) => { const n = Math.hypot(d[0], d[1]); const from = [mx(x), my(y)]; prims.push({ k: "edge", id, x1: from[0], y1: from[1], x2: from[0] + (sx(size) - sx(0)) * (d[0] / n), y2: from[1] + (sy(size) - sy(0)) * (d[1] / n), state, width: 3.4, arrow: true }); };
  arrow("gf", df, 2.6, "active");
  arrow("gg", dg, 1.6, "compare");
  if (inside([x, y])) prims.push({ k: "dot", id: "me", x: mx(x), y: my(y), r: 6, state: "active" });
  const seen = road.filter((r) => r[0] >= 0.02 && r[0] <= 0.98);
  const vs = seen.map((r) => r[2]);
  const lo = Math.min(...vs), hi = Math.max(...vs);
  const px = (s) => sx(1.4 + 7.6 * s);
  const py = (v) => sy(-4 + (7.4 * (v - lo)) / (hi - lo));
  prims.push({ k: "edge", id: "base", x1: px(0), y1: sy(-4.7), x2: px(1.03), y2: sy(-4.7), state: "muted", width: 1.3 });
  prims.push({ k: "path", id: "seen", points: seen.map((r) => [px(r[0]), py(r[2])]), state: "path", width: 3 });
  prims.push({ k: "edge", id: "top", x1: px(top[0]), y1: sy(-4.7), x2: px(top[0]), y2: py(top[1]), state: "done", width: 1.8, dashed: true });
  prims.push({ k: "dot", id: "now", x: px(t), y: py(f(x, y)), r: 6, state: "active" });
  prims.push({ k: "text", id: "t1", x: mx(box / 2), y: sy(5.2), text: "the limit and one level line", size: 14, state: "muted" });
  prims.push({ k: "text", id: "t2", x: px(0.5), y: sy(5.2), text: sign > 0 ? "value along the limit" : "cost along the limit", size: 14, state: "muted" });
  prims.push({ k: "text", id: "t3", x: mx(box / 2), y: sy(-5.6), text: `x = ${show(x, 1)}, y = ${show(y, 1)}, limit ${show(c, 0)}`, size: 14, state: "muted" });
  const by = [df[0] / dg[0], df[1] / dg[1]];
  const near = Math.abs(by[0] - by[1]) < 0.02 * (Math.abs(by[0]) + Math.abs(by[1]));
  const spot = at(c, top[0]);
  const at1 = slope(f, ...spot), at2 = slope(g, ...spot);
  let caption = "The two rates are equal, and the level line only touches the limit. This is the best place.";
  if (!near) caption = sign * (by[0] - by[1]) > 0 ? "The level line cuts the limit. More of x would be better." : "The level line cuts the limit. More of y would be better.";
  return {
    prims,
    caption,
    panels: [
      { label: "one more unit of the limit, by x", value: show(by[0], 2) },
      { label: "one more unit of the limit, by y", value: show(by[1], 2) },
      { label: "best value for this limit", value: show(top[1], 1) },
      { label: "λ at the best place", value: show((at1[0] * at2[0] + at1[1] * at2[1]) / (at2[0] ** 2 + at2[1] ** 2), 2) },
    ],
  };
}
/* end of budget */

/* Valley: gradient descent on four landscapes, with the step in per cent of the limit 2 / largest bend. */
const VALLEYS = {
  screws: { label: "telescope, bends 1 and 9", f: (x, y) => 0.5 * (x * x + 9 * y * y), d: (x, y) => [x, 9 * y], start: [9, 1], box: [-4, 10.4, -7.2, 7.2], bends: [1, 9] },
  round: { label: "best units, bends 1 and 1", f: (x, y) => 0.5 * (x * x + y * y), d: (x, y) => [x, y], start: [9, 3], box: [-4, 10.4, -7.2, 7.2], bends: [1, 1] },
  slanted: { label: "slanted, bends 1 and 9", f: (x, y) => 0.5 * (5 * x * x + 8 * x * y + 5 * y * y), d: (x, y) => [5 * x + 4 * y, 4 * x + 5 * y], start: [7, -5], box: [-3, 8.5, -7, 4.5], bends: [1, 9] },
  gorge: { label: "gorge, bends 1 and 100", f: (x, y) => 0.5 * (x * x + 100 * y * y), d: (x, y) => [x, 100 * y], start: [9, 1], box: [-4, 10.4, -7.2, 7.2], bends: [1, 100] },
  product: { label: "½(xy − 1)²", f: (x, y) => 0.5 * (x * y - 1) ** 2, d: (x, y) => [(x * y - 1) * y, (x * y - 1) * x], start: [3, 0.3], box: [1.2, 3.4, -0.5, 1.7], bends: [0, 9.13] },
};
function valley(p) {
  const one = VALLEYS[p.place] ? VALLEYS[p.place] : VALLEYS.screws;
  const share = num(p.share, 90, 5, 130) / 100;
  const n = Math.round(num(p.steps, 12, 0, 80));
  const { f, d, start, box: [x0, x1, y0, y1], bends } = one;
  const k = (2 * share) / bends[1];
  const mx = (a) => sx(-9.2 + (8.6 * (a - x0)) / (x1 - x0));
  const my = (b) => sy(-4.6 + (8.6 * (b - y0)) / (y1 - y0));
  const inside = ([a, b]) => a >= x0 && b >= y0 && a <= x1 && b <= y1;
  const prims = [];
  prims.push({ k: "path", id: "frame", points: [[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]].map(([a, b]) => [mx(a), my(b)]), state: "muted", width: 1 });
  const wide = (u, v) => f(x0 + ((x1 - x0) * (u + 1)) / 2, y0 + ((y1 - y0) * (v + 1)) / 2);
  const first = f(...start);
  let count = 0;
  for (const part of [0.05, 0.25, 0.6, 1, 1.8]) {
    const level = p.place === "product" ? part * 0.5 : part * first;
    for (const line of levelLines(wide, level, 1, 72)) prims.push({ k: "path", id: `c${count++}`, points: line.map(([u, v]) => [mx(x0 + ((x1 - x0) * (u + 1)) / 2), my(y0 + ((y1 - y0) * (v + 1)) / 2)]), state: "path", width: 1.3 });
  }
  const way = [start];
  for (let i = 0; i < n; i++) { const [a, b] = way[i]; const g = d(a, b); const next = [a - k * g[0], b - k * g[1]]; if (!(Math.abs(next[0]) + Math.abs(next[1]) < 1e6)) break; way.push(next); }
  for (let i = 0; i + 1 < way.length; i++) if (inside(way[i]) && inside(way[i + 1])) prims.push({ k: "edge", id: `s${i}`, x1: mx(way[i][0]), y1: my(way[i][1]), x2: mx(way[i + 1][0]), y2: my(way[i + 1][1]), state: "active", width: 2 });
  way.forEach((q, i) => { if (inside(q)) prims.push({ k: "dot", id: `d${i}`, x: mx(q[0]), y: my(q[1]), r: i === 0 ? 5.5 : 3, state: i === 0 ? "compare" : "active" }); });
  const vs = way.map((q) => f(...q));
  const lg = (v) => Math.max(-4, Math.min(1, Math.log10(Math.max(v, 1e-300) / first)));
  const px = (i) => sx(2 + (7 * i) / Math.max(n, 1));
  const py = (v) => sy(-4.6 + (8.6 * (lg(v) + 4)) / 5);
  prims.push({ k: "edge", id: "base", x1: px(0), y1: sy(-4.6), x2: sx(9.3), y2: sy(-4.6), state: "muted", width: 1.3 });
  prims.push({ k: "edge", id: "one", x1: px(0), y1: py(first), x2: sx(9.3), y2: py(first), state: "muted", width: 1.3, dashed: true });
  if (vs.length > 1) prims.push({ k: "path", id: "seen", points: vs.map((v, i) => [px(i), py(v)]), state: "active", width: 3 });
  prims.push({ k: "dot", id: "now", x: px(vs.length - 1), y: py(vs[vs.length - 1]), r: 5.5, state: "active" });
  prims.push({ k: "text", id: "t1", x: sx(-4.9), y: sy(5), text: "the way of the search", size: 14, state: "muted" });
  prims.push({ k: "text", id: "t2", x: sx(5.6), y: sy(5), text: "value, logarithmic", size: 14, state: "muted" });
  prims.push({ k: "text", id: "t3", x: sx(5.6), y: sy(-5.5), text: `after ${way.length - 1} steps`, size: 14, state: "muted" });
  const last = vs[vs.length - 1];
  const end = way[way.length - 1];
  const steep = 1 - k * bends[1], flat = 1 - k * bends[0];
  let caption = "";
  if (p.place === "product") {
    const bend = end[0] ** 2 + end[1] ** 2;
    caption = last < 1e-6 * first ? `At rest where x² + y² is ${show(bend, 2)}. The limit 2/k is ${show(2 / k, 2)}.` : last > 100 * first ? "It has run away." : `Now x² + y² is ${show(bend, 2)}, and the limit 2/k is ${show(2 / k, 2)}.`;
  } else if (share > 1.0001) caption = "The step is above the limit. The part along the steep direction grows in each step.";
  else if (share > 0.9999) caption = "Exactly at the limit. The steep part swings for ever with the same size.";
  else if (last < 1e-6 * first) caption = "Arrived, to a thousandth of the distance.";
  else caption = Math.abs(steep) > Math.abs(flat) ? "Below the limit. Now the steep direction is the slow one." : "Below the limit. The flat direction is the slow one.";
  return {
    prims,
    caption,
    panels: [
      { label: "step k", value: show(k, 4) },
      { label: "factor along the steep direction", value: show(steep, 3) },
      { label: "factor along the flat direction", value: show(flat, 3) },
      { label: "value now, first value = 1", value: last / first < 1e-6 ? "below 0.000001" : last / first > 1000 ? "above 1,000" : show(last / first, 6) },
    ],
  };
}
/* end of valley */

/* Pulls: each case sends its gap back to the letters that took part in it. */
const PULLS = {
  cases: { label: "two suitcases, three weighings", X: [[1, 0], [0, 1], [1, 1]], y: [15, 13, 31], letters: ["first suitcase", "second suitcase"] },
  bells: { label: "two bells, three pitches", X: [[1, 0], [1, 1], [0, 1]], y: [12, 20, 4], letters: ["first bell", "second bell"] },
  line: { label: "a line through four points", X: [[1, 0], [1, 1], [1, 2], [1, 3]], y: [4, 9, 11, 18], letters: ["start", "slope"] },
};
function pulls(p) {
  const one = PULLS[p.task] ? PULLS[p.task] : PULLS.cases;
  const w = [num(p.first, 12, 0, 20), num(p.second, 10, 0, 20)];
  const { X, y, letters } = one;
  const gaps = X.map((row, i) => row[0] * w[0] + row[1] * w[1] - y[i]);
  const pull = [0, 1].map((j) => X.reduce((s, row, i) => s + row[j] * gaps[i], 0));
  const prims = [];
  const n = X.length;
  const top = Math.max(...X.flat()) * Math.max(8, ...gaps.map(Math.abs));
  const spot = [[-6.4, 2.4], [-6.4, -2.4]];
  const place = X.map((_, i) => [1.6, 4 - (8 * i) / (n - 1)]);
  X.forEach((row, i) => row.forEach((x, j) => {
    if (x === 0) return;
    const load = x * gaps[i];
    const flat = Math.abs(load) < 1e-9;
    prims.push({ k: "edge", id: `l${i}${j}`, x1: sx(place[i][0] - 0.5), y1: sy(place[i][1]), x2: sx(spot[j][0] + 0.9), y2: sy(spot[j][1] + (0.25 * (place[i][1] - spot[j][1])) / 4), state: flat ? "muted" : load > 0 ? "compare" : "active", width: flat ? 1.2 : 1.4 + (6 * Math.abs(load)) / top, arrow: true });
  }));
  X.forEach((row, i) => {
    prims.push({ k: "dot", id: `c${i}`, x: sx(place[i][0]), y: sy(place[i][1]), r: 9, state: "path" });
    prims.push({ k: "text", id: `s${i}`, x: sx(6), y: sy(place[i][1] - 0.2), text: `${show(gaps[i] + y[i], 1)} for ${y[i]}: gap ${show(gaps[i], 1)}`, size: 14, state: "path" });
  });
  spot.forEach(([a, b], j) => {
    prims.push({ k: "dot", id: `w${j}`, x: sx(a), y: sy(b), r: 13, state: "done" });
    prims.push({ k: "text", id: `n${j}`, x: sx(a), y: sy(b + (j ? -2.9 : 2.3)), text: `${letters[j]} ${show(w[j], 1)}`, size: 14, state: "done" });
    const len = Math.sign(-pull[j]) * Math.min(1.9, 0.12 * Math.abs(pull[j]) + 0.35);
    if (Math.abs(pull[j]) > 1e-9) prims.push({ k: "edge", id: `p${j}`, x1: sx(a - 1.5), y1: sy(b - len / 2), x2: sx(a - 1.5), y2: sy(b + len / 2), state: pull[j] > 0 ? "compare" : "active", width: 4, arrow: true });
  });
  prims.push({ k: "text", id: "t1", x: sx(3.4), y: sy(5.6), text: "forecast for reading", size: 14, state: "muted" });
  const error = gaps.reduce((s, g) => s + g * g, 0);
  const rest = Math.max(...pull.map(Math.abs));
  let caption = "";
  if (rest < 0.12) caption = rest < 1e-9 ? "The pulls cancel. This is the best place, although the gaps are not 0." : "The pulls almost cancel. The best place is right beside this one, although the gaps are not 0.";
  else if (Math.abs(pull[0]) >= Math.abs(pull[1])) caption = `The strongest pull: ${letters[0]} should go ${pull[0] > 0 ? "down" : "up"}.`;
  else caption = `The strongest pull: ${letters[1]} should go ${pull[1] > 0 ? "down" : "up"}.`;
  return {
    prims,
    caption,
    panels: [
      { label: `gradient, ${letters[0]}`, value: show(2 * pull[0], 1) },
      { label: `gradient, ${letters[1]}`, value: show(2 * pull[1], 1) },
      { label: "sum of the squared gaps", value: show(error, 2) },
    ],
  };
}
/* end of pulls */

/* Slices: a region is swept by strips in one of two orders, and the inner integral is shown for each strip. */
const SLICES = {
  canopy: {
    label: "triangle under the snow", x: [0, 6], y: [0, 4], f: (x, y) => 60 + 5 * x * y, digits: 0,
    up: (x) => [0, (2 * x) / 3, "0", "2x/3"], side: (y) => [1.5 * y, 6, "3y/2", "6"],
  },
  roof: {
    label: "roof under the snow", x: [0, 6], y: [0, 4], f: (x, y) => 60 + 5 * x * y, digits: 0,
    up: () => [0, 4, "0", "4"], side: () => [0, 6, "0", "6"],
  },
  field: {
    label: "field by the river, 6y", x: [0, 4], y: [0, 2], f: (x, y) => 6 * y, digits: 2,
    up: (x) => [0, Math.sqrt(x), "0", "√x"], side: (y) => [y * y, 4, "y²", "4"],
  },
  lens: {
    label: "lens, area only", x: [1, 4], y: [0, 4], f: () => 1, digits: 2,
    up: (x) => [(x - 2) ** 2, x, "(x − 2)²", "x"], side: (y) => (y < 1 ? [2 - Math.sqrt(y), 2 + Math.sqrt(y), "2 − √y", "2 + √y"] : [y, 2 + Math.sqrt(y), "y", "2 + √y"]),
  },
};
function slices(p) {
  const one = SLICES[p.region] ? SLICES[p.region] : SLICES.canopy;
  const level = p.order === "side";
  const [a, b] = level ? one.y : one.x;
  const place = a + ((b - a) * num(p.place, 40, 0, 100)) / 100;
  const ends = level ? one.side : one.up;
  const value = level ? (u, v) => one.f(v, u) : one.f;
  const inner = (u) => {
    const [lo, hi] = ends(u);
    return ((hi - lo) / 6) * (value(u, lo) + 4 * value(u, (lo + hi) / 2) + value(u, hi));
  };
  const total = (end) => {
    let sum = 0;
    const n = 600;
    for (let i = 0; i < n; i++) sum += inner(a + ((end - a) * (i + 0.5)) / n);
    return (sum * (end - a)) / n;
  };
  const size = Math.min(11.6 / (one.x[1] - one.x[0]), 8.2 / (one.y[1] - one.y[0]));
  const at = (x, y) => [sx((x - (one.x[0] + one.x[1]) / 2) * size), sy((y - (one.y[0] + one.y[1]) / 2) * size + 0.6)];
  const spot = (u, v) => (level ? at(v, u) : at(u, v));
  const band = (from, to) => {
    const n = 60;
    const us = Array.from({ length: n + 1 }, (_, i) => from + ((to - from) * i) / n);
    return [...us.map((u) => spot(u, ends(u)[0])), ...us.reverse().map((u) => spot(u, ends(u)[1]))];
  };
  const colour = level ? "done" : "active";
  const [lo, hi, from, to] = ends(place);
  const prims = [];
  if (place > a) prims.push({ k: "path", id: "seen", points: band(a, place), closed: true, fill: true, state: colour, width: 1 });
  prims.push({ k: "path", id: "edge", points: band(a, b), closed: true, state: "path", width: 2.6 });
  const [p0, p1] = [spot(place, lo), spot(place, hi)];
  if (Math.hypot(p1[0] - p0[0], p1[1] - p0[1]) > 8) prims.push({ k: "edge", id: "strip", x1: p0[0], y1: p0[1], x2: p1[0], y2: p1[1], state: colour, width: 4, arrow: true });
  const [inn, out] = level ? ["x", "y"] : ["y", "x"];
  prims.push({ k: "text", id: "t1", x: sx(0), y: sy(-5.2), text: `the strip at ${out} = ${show(place, 2)}`, size: 15, state: colour });
  prims.push({ k: "text", id: "t2", x: sx(0), y: sy(-6.3), text: `${inn} from ${from} to ${to}`, size: 15, state: "path" });
  const sofar = total(place);
  const caption = `The strip enters at ${inn} = ${show(lo, 2)} and leaves at ${inn} = ${show(hi, 2)}. The strips go from ${out} = ${a} to ${out} = ${b}.`;
  return {
    prims,
    caption,
    panels: [
      { label: "inner integral at this strip", value: show(inner(place), one.digits + 1) },
      { label: "sum of the strips so far", value: show(sofar, one.digits) },
      { label: "all strips together", value: show(total(b), one.digits) },
    ],
  };
}
/* end of slices */

/* Cells: a small box in the plane of the new letters and its image, with the two areas and the determinant. */
const CELLS = {
  polar: {
    label: "polar: x = r cos θ, y = r sin θ", names: ["r", "θ"], u: [0, 3], v: [0, 6.283],
    go: (u, v) => [u * Math.cos(v), u * Math.sin(v)], det: (u) => u, wide: 3.2, tick: [0.5, Math.PI / 8],
  },
  slanted: {
    label: "slanted: x = 0.8u + 0.3v, y = 0.2u + 0.9v", names: ["u", "v"], u: [-3, 3], v: [-3, 3],
    go: (u, v) => [0.8 * u + 0.3 * v, 0.2 * u + 0.9 * v], det: () => 0.66, wide: 3.5, tick: [0.5, 0.5],
  },
  mirror: {
    label: "square on its tip: x = (u + v)/2, y = (u − v)/2", names: ["u", "v"], u: [-3, 3], v: [-3, 3],
    go: (u, v) => [(u + v) / 2, (u - v) / 2], det: () => -0.5, wide: 3.2, tick: [0.5, 0.5],
  },
  parabolas: {
    label: "parabolas: x = u² − v², y = 2uv", names: ["u", "v"], u: [-1.5, 1.5], v: [0, 1.5],
    go: (u, v) => [u * u - v * v, 2 * u * v], det: (u, v) => 4 * (u * u + v * v), wide: 4.7, tick: [0.25, 0.25],
  },
};
function cells(p) {
  const one = CELLS[p.net] ? CELLS[p.net] : CELLS.polar;
  const part = (ends, share) => ends[0] + ((ends[1] - ends[0]) * share) / 100;
  const u = part(one.u, num(p.first, 30, 0, 100));
  const v = part(one.v, num(p.second, 15, 0, 100));
  const size = num(p.size, 0.5, 0.05, 1);
  const [du, dv] = [Math.min(size, one.u[1] - one.u[0]), Math.min(size, one.v[1] - one.v[0])];
  const u0 = Math.min(u, one.u[1] - du);
  const v0 = Math.min(v, one.v[1] - dv);
  const flat = Math.min(8.4 / (one.u[1] - one.u[0]), 10.6 / (one.v[1] - one.v[0]));
  const left = (a, b) => [sx(-5.1 + (a - (one.u[0] + one.u[1]) / 2) * flat), sy(0.7 + (b - (one.v[0] + one.v[1]) / 2) * flat)];
  const bent = 4.5 / one.wide;
  const high = one.wide > 4 ? -0.5 : 0.7;
  const right = (a, b) => {
    const [x, y] = one.go(a, b);
    return [sx(5.1 + x * bent), sy(high + y * bent)];
  };
  const prims = [];
  const grid = (ends, step) => {
    const list = [];
    for (let k = 0; ends[0] + k * step <= ends[1] + 1e-9; k++) list.push(ends[0] + k * step);
    return list;
  };
  const n = 48;
  const run = (ends) => Array.from({ length: n + 1 }, (_, i) => ends[0] + ((ends[1] - ends[0]) * i) / n);
  grid(one.u, one.tick[0]).forEach((a, i) => {
    prims.push({ k: "path", id: `lu${i}`, points: [left(a, one.v[0]), left(a, one.v[1])], state: "muted", width: 1.2 });
    prims.push({ k: "path", id: `ru${i}`, points: run(one.v).map((b) => right(a, b)), state: "muted", width: 1.2 });
  });
  grid(one.v, one.tick[1]).forEach((b, i) => {
    prims.push({ k: "path", id: `lv${i}`, points: [left(one.u[0], b), left(one.u[1], b)], state: "muted", width: 1.2 });
    prims.push({ k: "path", id: `rv${i}`, points: run(one.u).map((a) => right(a, b)), state: "muted", width: 1.2 });
  });
  const m = 40;
  const edge = [];
  for (let i = 0; i < m; i++) edge.push([u0 + (du * i) / m, v0]);
  for (let i = 0; i < m; i++) edge.push([u0 + du, v0 + (dv * i) / m]);
  for (let i = 0; i < m; i++) edge.push([u0 + du - (du * i) / m, v0 + dv]);
  for (let i = 0; i < m; i++) edge.push([u0, v0 + dv - (dv * i) / m]);
  prims.push({ k: "path", id: "cell", points: edge.map(([a, b]) => left(a, b)), closed: true, fill: true, state: "active", width: 2.4 });
  prims.push({ k: "path", id: "image", points: edge.map(([a, b]) => right(a, b)), closed: true, fill: true, state: "active", width: 2.4 });
  let area = 0;
  edge.forEach(([a, b], i) => {
    const [x0, y0] = one.go(a, b);
    const [x1, y1] = one.go(...edge[(i + 1) % edge.length]);
    area += (x0 * y1 - x1 * y0) / 2;
  });
  const now = du * dv;
  const [mu, mv] = [u0 + du / 2, v0 + dv / 2];
  const det = one.det(mu, mv);
  prims.push({ k: "text", id: "t1", x: sx(-5.1), y: sy(-5.6), text: `${one.names[0]} to the right, ${one.names[1]} upwards`, size: 14.5, state: "path" });
  prims.push({ k: "text", id: "t2", x: sx(5.1), y: sy(-5.6), text: "x to the right, y upwards", size: 14.5, state: "path" });
  const [a, b] = one.names;
  const turned = det < 0 ? " The determinant is negative: the map turns the cell over. For the area only its size counts." : "";
  const flatNow = Math.abs(det) < 0.02 ? " Here the cell has nearly no area left." : "";
  return {
    prims,
    caption: `The cell begins at ${a} = ${show(u0, 2)} and ${b} = ${show(v0, 2)}. Its image is ${show(Math.abs(area) / now, 2)} times as large.${turned}${flatNow}`,
    panels: [
      { label: "area of the cell", value: show(now, 4) },
      { label: "area of its image", value: show(Math.abs(area), 4) },
      { label: "ratio of the two", value: show(Math.abs(area) / now, 3) },
      { label: "determinant at the first corner", value: show(one.det(u0, v0), 3) },
    ],
  };
}
/* end of cells */

/* A board with its grain: turn the grain, let it shrink, and read the same machine in two nets. */
function board(p) {
  const deg = Math.round(num(p.t, 37, 0, 180));
  const loss = Math.round(num(p.s, 5, 0, 40));
  const a = (deg * Math.PI) / 180;
  const [c, s] = [Math.cos(a), Math.sin(a)];
  const k = 1 - loss / 100;
  const A = [c * c + k * s * s, (1 - k) * c * s, (1 - k) * c * s, s * s + k * c * c];
  const size = 8;
  const at = (x, y) => [sx(-7.6 + size * x), sy(-5 + size * y)];
  const go = (x, y) => at(A[0] * x + A[1] * y, A[2] * x + A[3] * y);
  const prims = [];
  const seg = (id, u, v, state, o) => prims.push({ k: "edge", id, x1: u[0], y1: u[1], x2: v[0], y2: v[1], state, ...o });
  const square = [[0, 0], [1, 0], [1, 1], [0, 1]];
  const goal = square.map(([x, y]) => go(x, y));
  prims.push({ k: "path", id: "dry", closed: true, fill: true, state: "compare", width: 2, opacity: 0.9, points: goal });
  for (let i = -8; i <= 8; i++) {
    // the grain: lines through (0.5, 0.5) + shift across it, cut at the edges of the square
    const [x0, y0] = [0.5 - s * i * 0.09, 0.5 + c * i * 0.09];
    let [lo, hi] = [-9, 9];
    for (const [q, d] of [[x0, c], [y0, s]]) {
      if (Math.abs(d) < 1e-9) {
        if (q < 0 || q > 1) hi = -10;
        continue;
      }
      const ends = [-q / d, (1 - q) / d].sort((m, n) => m - n);
      lo = Math.max(lo, ends[0]);
      hi = Math.min(hi, ends[1]);
    }
    if (hi > lo) seg(`l${i}`, go(x0 + lo * c, y0 + lo * s), go(x0 + hi * c, y0 + hi * s), "compare", { width: 1.2, opacity: 0.8 });
  }
  square.forEach((q, i) => seg(`o${i}`, at(...q), at(...square[(i + 1) % 4]), "muted", { width: 1.6 }));
  seg("e1", goal[0], goal[1], "active", { width: 2.4, arrow: true });
  seg("e2", goal[0], goal[3], "done", { width: 2.4, arrow: true });
  const mid = [5.4, 1.2];
  const to = (x, y) => [sx(mid[0] + 2.8 * x), sy(mid[1] + 2.8 * y)];
  seg("u", to(0, 0), to(c, s), "ink", { width: 2.4, arrow: true });
  seg("v", to(0, 0), to(-s, c), "ink", { width: 2.4, arrow: true });
  const name = (id, x, y, text) => prims.push({ k: "text", id, x: to(x, y)[0], y: to(x, y)[1] + 5, text, size: 15, state: "ink" });
  name("tu", 1.22 * c, 1.22 * s, "u");
  name("tv", -1.22 * s, 1.22 * c, "v");
  prims.push({ k: "text", id: "net", x: sx(mid[0]), y: sy(-3.4), text: "net of the grain", size: 14, state: "muted" });
  const w = (v) => show(Math.round(v * 1000) / 1000 + 0, 3);
  const dot = A[0] * A[1] + A[2] * A[3];
  const corner = (Math.acos(dot / Math.hypot(A[0], A[2]) / Math.hypot(A[1], A[3])) * 180) / Math.PI;
  const straight = deg % 90 === 0;
  let text;
  if (loss === 0) text = "Nothing shrinks. The table is I, and I looks the same in every net.";
  else if (straight) text = "The grain runs along an edge. Now both nets have the same directions, the table has zeros beside the diagonal, and the corners stay right angles.";
  else text = `The board shrinks only across the grain, in the direction v. The corner at the lower left now has ${show(Math.round(corner * 10) / 10, 1)} degrees.`;
  return {
    prims,
    caption: text,
    panels: [
      { label: "row 1", value: `${w(A[0])}, ${w(A[1])}`, state: "active" },
      { label: "row 2", value: `${w(A[2])}, ${w(A[3])}`, state: "active" },
      { label: "in the net of the grain", value: `1, ${w(k)}` },
      { label: "trace", value: w(A[0] + A[3]), state: "done" },
      { label: "determinant", value: w(A[0] * A[3] - A[1] * A[2]), state: "done" },
    ],
  };
}
/* end of board */

/* An arrow and the place where a machine sends it: look for the lines that stay. */
function stayers(p) {
  const machines = [
    ["the shirt", [0.88, 0.16, 0.06, 0.92]],
    ["a symmetric table", [1.2, 0.4, 0.4, 0.6]],
    ["a mirror", [0, 1, 1, 0]],
    ["a slant", [1, 0.6, 0, 1]],
    ["a turn", [0.8, -0.6, 0.6, 0.8]],
    ["a shadow", [0.5, 0.5, 0.5, 0.5]],
  ];
  const m = Math.round(num(p.m, 1, 1, machines.length));
  const [name, [a, b, c, d]] = machines[m - 1];
  // the lines that stay, as angles between 0 and 180 degrees
  const own = [];
  const root = (a + d) ** 2 - 4 * (a * d - b * c);
  if (root > -1e-9)
    for (const sign of root < 1e-9 ? [1] : [1, -1]) {
      const l = (a + d + sign * Math.sqrt(Math.max(root, 0))) / 2;
      const [x, y] = Math.abs(a - l) + Math.abs(b) > 1e-9 ? [b, l - a] : [l - d, c];
      own.push([(Math.atan2(y, x) * 180 / Math.PI + 360) % 180, l]);
    }
  let t = Math.round(num(p.t, 90, 0, 360));
  const hit = own.find(([w]) => Math.min((t - w + 360) % 180, (w - t + 360) % 180) <= 0.6);
  if (hit) t = [hit[0], hit[0] + 180, hit[0] + 360].sort((u, v) => Math.abs(u - t) - Math.abs(v - t))[0];
  const rad = (t * Math.PI) / 180;
  const [x, y] = [Math.cos(rad), Math.sin(rad)];
  const [u, v] = [a * x + b * y, c * x + d * y];
  const unit = 4.6;
  const at = (q, r) => [sx(unit * q), sy(unit * r)];
  const prims = [];
  const seg = (id, q, r, state, o) => prims.push({ k: "edge", id, x1: q[0], y1: q[1], x2: r[0], y2: r[1], state, ...o });
  const ring = (f) => Array.from({ length: 73 }, (_, i) => f(Math.cos((i * Math.PI) / 36), Math.sin((i * Math.PI) / 36)));
  prims.push({ k: "path", id: "before", closed: true, state: "muted", width: 1.4, points: ring((q, r) => at(q, r)) });
  prims.push({ k: "path", id: "after", closed: true, state: "compare", width: 1.8, points: ring((q, r) => at(a * q + b * r, c * q + d * r)) });
  const far = Math.min(9.6 / (unit * Math.max(Math.abs(x), 1e-6)), 6.8 / (unit * Math.max(Math.abs(y), 1e-6)));
  seg("line", at(-far * x, -far * y), at(far * x, far * y), hit ? "done" : "muted", { width: hit ? 2 : 1, opacity: hit ? 1 : 0.7 });
  const size = Math.hypot(u, v);
  seg("v", at(0, 0), at(x, y), "ink", { width: 2.4, arrow: true });
  if (size > 0.02) seg("w", at(0, 0), at(u, v), hit ? "done" : "active", { width: 3.4, arrow: true });
  const tag = (id, q, r, text, state) => prims.push({ k: "text", id, x: at(q, r)[0], y: at(q, r)[1] + 5, text, size: 15, state });
  tag("tv", 1.13 * x, 1.13 * y, "v", "ink");
  if (size > 0.3 && !hit) tag("tw", u * (1 + 0.14 / size), v * (1 + 0.14 / size), "Av", "active");
  let turned = size > 0.02 ? (Math.atan2(v, u) * 180) / Math.PI - t : 0;
  turned = ((((turned + 180) % 360) + 360) % 360) - 180;
  if (turned < -179.9) turned = 180;
  const w = (q, k) => show(Math.round(q * 10 ** k) / 10 ** k + 0, k);
  let text;
  if (hit) {
    const l = hit[1];
    const what = Math.abs(l) < 1e-9 ? "The arrow is lost. The eigenvalue is 0." : l < 0 ? `It flips to the other side. The eigenvalue is ${w(l, 2)}.` : `It stays on its line. The eigenvalue is ${w(l, 2)}.`;
    text = `An eigenvector of ${name}. ${what}`;
  } else if (!own.length) text = `This is ${name}. Every arrow leaves its line, wherever you look. Its eigenvalues are ${w((a + d) / 2, 2)} ± ${w(Math.sqrt(-root) / 2, 2)}i.`;
  else text = `This is ${name}. The arrow leaves its line. Turn it until both lie on one line. There ${own.length === 1 ? "is one such line" : "are two such lines"}.`;
  return {
    prims,
    caption: text,
    panels: [
      { label: "v", value: `(${w(x, 2)}, ${w(y, 2)})` },
      { label: "Av", value: `(${w(u, 2)}, ${w(v, 2)})`, state: "active" },
      { label: "length of Av", value: w(size, 2) },
      { label: "turned by", value: size > 0.02 ? `${w(turned, 1)}°` : "–", state: hit ? "done" : "warn" },
    ],
  };
}
/* end of stayers */

/* The numbers 1, -1/2, 1/3, -1/4, ... added up in rounds of so many positive and so many negative ones. */
function shares(p) {
  const plus = Math.round(num(p.plus, 1, 1, 6));
  const minus = Math.round(num(p.minus, 1, 1, 6));
  const n = Math.round(num(p.n, 40, 1, 90));
  const X = (k) => -9.2 + 0.205 * k;
  const Y = (v) => (v - 0.8) * 5.6;
  const goal = Math.log(2) + 0.5 * Math.log(plus / minus);
  const usual = Math.log(2);
  const prims = [];
  [0, 0.5, 1, 1.5].forEach((v) => {
    prims.push(segment(`g${v}`, X(0), Y(v), 9.4, Y(v), "muted", { width: 0.8, opacity: 0.6 }));
    prims.push({ k: "text", id: `t${v}`, x: sx(X(0)) - 6, y: sy(Y(v)), text: show(v, 1), size: 13, variant: "mono", state: "muted", anchor: "end" });
  });
  if (plus !== minus) prims.push(segment("usual", X(0), Y(usual), 9.4, Y(usual), "compare", { width: 2, dashed: true }));
  prims.push(segment("goal", X(0), Y(goal), 9.4, Y(goal), "warn", { width: 2.5, dashed: true }));
  let s = 0;
  let up = 1;
  let down = 2;
  const pts = [[sx(X(0)), sy(Y(0))]];
  const first = [];
  for (let k = 1; k <= n; k++) {
    if ((k - 1) % (plus + minus) < plus) {
      s += 1 / up;
      if (first.length < 7) first.push(up === 1 ? "1" : `+ 1/${up}`);
      up += 2;
    } else {
      s -= 1 / down;
      if (first.length < 7) first.push(`\u2212 1/${down}`);
      down += 2;
    }
    pts.push([sx(X(k)), sy(Y(s))]);
  }
  prims.push({ k: "path", id: "walk", state: "active", width: 2, points: pts });
  prims.push(ring("here", X(n), Y(s), "active"));
  let word = "One of each in turn: this is the usual order, and the sum is ln 2.";
  if (plus > minus) word = "More income per round than debts: the same numbers now have a larger sum.";
  else if (plus < minus) word = Math.abs(goal) < 1e-9 ? "Four debts for each income: the same numbers now add up to 0." : "More debts per round than income: the same numbers now have a smaller sum.";
  else if (plus > 1) word = "As many of one kind as of the other: larger rounds, wider swings, the same sum ln 2.";
  return {
    prims,
    caption: `${first.join(" ")} ${n > 7 ? "\u2026 " : ""}${word}`,
    panels: [{ label: `after ${n} ${n === 1 ? "term" : "terms"}`, value: show(s, 3), state: "active" }, { label: "sum in this order", value: show(goal, 3), state: "warn" }, { label: "sum in the usual order", value: show(usual, 3), state: "compare" }],
  };
}
/* end of shares */

/* A pole beside the road: what a watcher at (a, b) reports about a walk along the axis. */
function roadside(p) {
  const kind = p.kind === "distance" ? "distance" : "angle";
  const a = num(p.a, 2, -6, 6);
  const b = num(p.b, 3, 0, 5);
  let from = num(p.from, 2, -9, 9);
  let to = num(p.to, 6, -9, 9);
  if (to < from) [from, to] = [to, from];
  const hit = b === 0 && a >= from && a <= to;
  const near = Math.hypot(from - a, b);
  const far = Math.hypot(to - a, b);
  const turned = b === 0 ? 0 : Math.atan((to - a) / b) - Math.atan((from - a) / b);
  const change = hit ? NaN : Math.log(far / near);
  // The graph of the fraction hangs under the road, on a base line of its own.
  const base = kind === "angle" ? -6.2 : -3.6;
  const scale = kind === "angle" ? 5 : 8;
  const height = (x) => {
    const r2 = (x - a) ** 2 + b * b;
    if (r2 === 0) return base;
    return Math.max(-6.6, Math.min(-0.9, base + (scale * (kind === "angle" ? b : x - a)) / r2));
  };
  const prims = [];
  if (!hit && to > from) {
    const n = 80;
    const top = Array.from({ length: n + 1 }, (_, k) => from + ((to - from) * k) / n).map((x) => [sx(x), sy(height(x))]);
    prims.push({ k: "path", id: "area", closed: true, fill: true, state: "compare", width: 1, points: [[sx(from), sy(base)], ...top, [sx(to), sy(base)]] });
  }
  prims.push({ k: "path", id: "seen", closed: true, fill: true, state: "active", width: 1, points: [[sx(a), sy(b)], [sx(from), sy(0)], [sx(to), sy(0)]] });
  prims.push(segment("base", -10, base, 10, base, "muted", { width: 1 }));
  prims.push(...curve("f", height, "compare", { width: 2.5 }));
  prims.push(segment("l0", a, b, from, 0, "path", { width: 3 }), segment("l1", a, b, to, 0, "path", { width: 3 }));
  prims.push(segment("walk", from, 0, to, 0, "warn", { width: 5 }));
  prims.push({ k: "text", id: "w", x: sx(a), y: sy(b) - 14, text: b === 0 ? "on the road" : "watcher", size: 13, variant: "mono", state: "warn", anchor: "middle" });
  prims.push(segment("eye", a - 0.12, b, a + 0.12, b, "warn", { width: 9 }));
  const degrees = (turned * 180) / Math.PI;
  prims.push(note("n0", 0, kind === "angle" ? "under the road, enlarged: b / r²" : "under the road, enlarged: (x − a) / r²", "muted"));
  const words = hit
    ? `The watcher stands on the road at ${show(a)}, inside the walk. The fraction runs away there, and there is no area.`
    : `The distance goes from ${show(near, 2)} to ${show(far, 2)}, a ratio of ${show(far / near, 3)}, and its logarithm is ${show(change, 3)}. The head turns by ${show(degrees, 1)}°, which is ${show(turned, 3)}. The shaded area is ${show(kind === "angle" ? turned : change, 3)}.`;
  return {
    prims,
    caption: words,
    panels: [{ label: "ln of the distance ratio", value: hit ? "none" : show(change, 3), state: "path" }, { label: "angle", value: hit ? "none" : show(turned, 3), state: "active" }, { label: "area", value: hit ? "none" : show(kind === "angle" ? turned : change, 3), state: "compare" }],
  };
}
/* end of roadside */

/* The terms of a series as bars, their running sum, and what a chip with seven digits makes of it. */
const HEAPS = {
  exp: { label: "e to the power x", f: Math.exp, first: () => 1, next: (t, k, x, r) => r(t * x) / k },
  sin: { label: "sin x", f: Math.sin, first: (x) => x, next: (t, k, x, r) => r(-t * r(x * x)) / (2 * k * (2 * k + 1)) },
  cos: { label: "cos x", f: Math.cos, first: () => 1, next: (t, k, x, r) => r(-t * r(x * x)) / ((2 * k - 1) * 2 * k) },
};
function chip(p) {
  const one = HEAPS[p.which] || HEAPS.exp;
  const x = Math.round(num(p.x, -6, -15, 15) * 2) / 2;
  const n = Math.round(num(p.n, 30, 1, 60));
  const chip = Math.fround;
  let term = one.first(x);
  let rough = chip(term);
  let sum = term;
  let dirty = rough;
  const terms = [term];
  const sums = [sum];
  for (let k = 1; k < n; k++) {
    term = one.next(term, k, x, (v) => v);
    rough = chip(one.next(rough, k, x, chip));
    sum += term;
    dirty = chip(dirty + rough);
    terms.push(term);
    sums.push(sum);
  }
  const truth = one.f(x);
  const top = Math.max(...terms.map(Math.abs), ...sums.map(Math.abs), 1e-9);
  const mixed = terms.some((v) => v < 0) && terms.some((v) => v > 0);
  const base = mixed ? 0 : -5.6;
  const tall = (mixed ? 5.6 : 11.2) / top;
  const Y = (v) => base + v * tall;
  const wide = 18 / n;
  const X = (k) => -9 + (k + 0.5) * wide;
  const prims = [segment("ground", -9.4, base, 9.4, base, "muted", { width: 1.5 })];
  terms.forEach((v, k) => {
    const a = X(k) - 0.36 * wide;
    const b = X(k) + 0.36 * wide;
    prims.push({ k: "path", id: `bar${k}`, state: v < 0 ? "warn" : "compare", fill: true, width: 1, closed: true, points: [[sx(a), sy(base)], [sx(a), sy(Y(v))], [sx(b), sy(Y(v))], [sx(b), sy(base)]] });
  });
  prims.push({ k: "path", id: "sums", state: "new", width: 2.5, points: sums.map((v, k) => [sx(X(k)), sy(Y(v))]) });
  if (n <= 24) sums.forEach((v, k) => prims.push({ k: "dot", id: `s${k}`, x: sx(X(k)), y: sy(Y(v)), r: 3.5, state: "new" }));
  const large = Math.max(...terms.map(Math.abs));
  const word = (v) => (v === 0 ? "0" : Math.abs(v) >= 1e5 ? String(Math.round(v)).replace("-", "−") : Math.abs(v) >= 0.001 ? show(v, 5) : v.toFixed(8).replace(/0+$/, "").replace("-", "−"));
  const done = Math.abs(sum - truth) <= 1e-7 * Math.max(large, Math.abs(truth));
  const lost = large / Math.max(Math.abs(truth), 1e-300);
  const wrong = Math.abs(dirty - truth) / Math.abs(truth);
  let line;
  if (!done) line = "Not enough terms yet. The bars are still tall, or the sum has not settled.";
  else if (wrong > 0.5) line = "The terms are down to nothing, and the chip is still completely wrong. All its digits were used up by the tall bars.";
  else if (lost > 100) line = `The tallest bar is about ${lost >= 1000 ? Math.round(lost / 1000) + " thousand" : Math.round(lost)} times the answer. So many digits cancel.`;
  else line = mixed ? "The signs change, but no bar is much taller than the answer. Little is lost." : "All bars point the same way. Nothing cancels.";
  return {
    prims,
    caption: line,
    panels: [{ label: "tallest bar", value: word(large), state: "compare" }, { label: "chip says", value: word(dirty), state: "warn" }, { label: "true value", value: word(truth), state: "new" }],
  };
}
/* end of chip */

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
  transform: {
    title: "Moving a graph: y = a·f(b(x − h)) + k",
    fields: [slider("a", "a: outside, times", -2, 2, 0.5, 1), slider("b", "b: inside, times", -2, 2, 0.5, 1), slider("h", "h: inside, minus", -6, 6, 0.5, 0), slider("k", "k: outside, plus", -4, 4, 0.5, 0)],
    build: transform,
  },
  polynomial: {
    title: "A polynomial from its zeros: y = a(x − r₁)(x − r₂)(x − r₃)",
    fields: [slider("a", "a", -1, 1, 0.05, 0.25), slider("r1", "first zero", -6, 6, 0.5, -3), slider("r2", "second zero", -6, 6, 0.5, 0), slider("r3", "third zero", -6, 6, 0.5, 4)],
    build: polynomial,
  },
  rational: {
    title: "A fraction with x in the bottom: y = a/(x − h) + k",
    fields: [slider("a", "a", -4, 4, 0.5, 2), slider("h", "h", -6, 6, 0.5, 1), slider("k", "k", -4, 4, 0.5, 1)],
    build: rational,
  },
  chord: {
    title: "A chord that shrinks: the slope of f(x) = 0.25x² − 4",
    fields: [slider("p", "the point x", -6, 6, 1, 2), slider("h", "the gap h", -4, 4, 0.25, 4)],
    build: chord,
  },
  step: {
    title: "A jump, or only a steep slope?",
    fields: [slider("w", "width w", 0, 1, 0.01, 0.05), slider("z", "zoom: 10 to the power", 0, 3, 1, 0)],
    build: step,
  },
  bend: {
    title: "A corner, or only a tight bend?",
    fields: [slider("w", "width w", 0, 1, 0.01, 0), slider("z", "zoom: 10 to the power", 0, 3, 1, 0)],
    build: bend,
  },
  trace: {
    title: "A slope for every place: the derivative drawn point by point",
    fields: [slider("x", "the place x", -4.5, 4.5, 0.1, -3)],
    build: trace,
  },
  termwise: {
    title: "A cubic and its derivative, term by term",
    fields: [slider("a", "a, in front of x³", -0.3, 0.3, 0.05, 0.1), slider("b", "b, in front of x²", -1, 1, 0.1, 0), slider("c", "c, in front of x", -3, 3, 0.1, -1.2), slider("d", "d, the constant", -4, 4, 0.5, 1)],
    build: termwise,
  },
  share: {
    title: "An average and a rate: the line from the origin and the tangent line",
    fields: [slider("x", "the place x", 0.5, 9.5, 0.1, 2), slider("c", "c, the fixed part", 0, 2, 0.25, 1), slider("b", "b, in front of x", 0, 0.2, 0.05, 0.1), slider("a", "a, in front of x²", 0, 0.04, 0.01, 0.04)],
    build: share,
  },
  layers: {
    title: "A chain of equal links: the rates on the way, and their product",
    fields: [slider("n", "number of links n", 1, 8, 1, 3), slider("w", "weight w", 0.5, 3, 0.25, 2), slider("x", "the start x", -8, 8, 0.1, 0.5)],
    build: layers,
  },
  expo: {
    title: "An exponential and its mirror image: two tangents, two slopes",
    fields: [slider("k", "the constant k", -1.5, 1.5, 0.1, 1), slider("a", "the place x", -6, 6, 0.1, 1)],
    build: expo,
  },
  wave: {
    title: "A wave, its slope and the slope of its slope",
    fields: [slider("amp", "amplitude A", 0.5, 2.5, 0.25, 2), slider("w", "angular frequency ω", 0.3, 1.4, 0.05, 1.2), slider("a", "the place x", -9, 9, 0.1, 1)],
    build: wave,
  },
  shore: {
    title: "A shoreline: its slope from the rates of the ground towards the east and the north",
    fields: [slider("c", "water level c", 10, 200, 1, 160), slider("a", "the place x", -5, 5, 0.05, 1)],
    build: shore,
  },
  doubt: {
    title: "A doubt carried through a curve and through its tangent",
    fields: [slider("curve", "curve: 1 hill, 2 root, 3 reciprocal", 1, 3, 1, 3), slider("a", "the working point x", 1, 8, 0.1, 3), slider("u", "the doubt of x, to either side", 0.1, 2, 0.1, 1)],
    build: doubt,
  },
  moves: {
    title: "Four ways to move: the value, the slope and the second derivative",
    fields: [slider("curve", "curve, 1 to 5", 1, 5, 1, 1), slider("a", "the place x", -8, 8, 0.1, -6)],
    build: moves,
  },
  best: {
    title: "Candidates for the largest and the smallest value on a range",
    fields: [slider("curve", "curve, 1 to 5", 1, 5, 1, 1), slider("a", "left edge", -10, 0, 0.1, -8), slider("b", "right edge", 1, 10, 0.1, 7)],
    build: best,
  },
  tug: {
    title: "Two costs that pull in opposite directions",
    fields: [slider("x", "your choice, x", 0.5, 10, 0.1, 3), slider("a", "growing cost", 0.05, 1, 0.05, 0.3), slider("b", "shrinking cost", 2, 20, 1, 10), slider("m", "power of the growing part", 1, 2, 1, 1)],
    build: tug,
  },
  sketch: {
    title: "Six questions to a formula",
    fields: [{ name: "which", label: "function", type: "select", value: "sum", options: Object.entries(SKETCHES).map(([value, one]) => ({ value, label: one.label })) }],
    build: sketch,
  },
  ruler: {
    title: "Somewhere the slope is the average",
    fields: [{ name: "which", label: "function", type: "select", value: "cubic", options: Object.entries(RULERS).map(([value, one]) => ({ value, label: one.label })) }, slider("a", "end a", -9, 9, 0.1, -5), slider("b", "end b", -9, 9, 0.1, 7)],
    build: ruler,
  },
  lens: {
    title: "Two zeros under the glass",
    fields: [{ name: "which", label: "quotient", type: "select", value: "two", options: Object.entries(LENSES).map(([value, one]) => ({ value, label: one.label })) }, slider("zoom", "magnification: 10 to the power", 0, 3, 0.25, 0), slider("power", "height: magnification to the power", 1, 3, 1, 1)],
    build: lens,
  },
  newton: {
    title: "Newton's method, round by round",
    fields: [{ name: "which", label: "curve", type: "select", value: "bowl", options: Object.entries(TANGENTS).map(([value, one]) => ({ value, label: one.tip ? `${one.label} (${one.tip})` : one.label })) }, slider("start", "start", -9, 9, 0.25, 8)],
    build: newton,
  },
  pile: {
    title: "A change as a pile of columns",
    fields: [{ name: "which", label: "rate", type: "select", value: "rise", options: Object.entries(RATES).map(([value, one]) => ({ value, label: one.label })) }, { name: "rule", label: "reading", type: "select", value: "left", options: Object.entries(READINGS).map(([value, label]) => ({ value, label })) }, slider("n", "number of pieces n", 1, 60, 1, 4)],
    build: pile,
  },
  cuts: {
    title: "Random cuts, random readings",
    fields: [{ name: "which", label: "function", type: "select", value: "hollow", options: Object.entries(CUTTABLE).map(([value, one]) => ({ value, label: one.label })) }, slider("n", "number of pieces n", 1, 80, 1, 6), slider("deal", "deal", 1, 50, 1, 1)],
    build: cuts,
  },
  sweep: {
    title: "The area so far and its slope",
    fields: [{ name: "which", label: "function f", type: "select", value: "road", options: Object.entries(SWEEPS).map(([value, one]) => ({ value, label: one.label })) }, slider("a", "start a", -8, 8, 0.5, 0), slider("x", "end x", -8, 8, 0.1, 3)],
    build: sweep,
  },
  flow: {
    title: "One known point picks one curve",
    fields: [{ name: "which", label: "slope", type: "select", value: "wave", options: Object.entries(FLOWS).map(([value, one]) => ({ value, label: one.label })) }, slider("x", "known at x", -9, 9, 0.5, 2), slider("y", "known value y", -6, 6, 0.5, 1)],
    build: flow,
  },
  swap: {
    title: "One integral on two rulers",
    fields: [{ name: "which", label: "new ruler", type: "select", value: "half", options: Object.entries(SWAPS).map(([value, one]) => ({ value, label: one.label })) }, slider("a", "start at x", -4, 3, 0.5, 0), slider("n", "strips", 1, 30, 1, 8), slider("k", "look at strip", 1, 30, 1, 3)],
    build: swap,
  },
  rows: {
    title: "Columns, rows and the rectangle at the end",
    fields: [{ name: "which", label: "curve", type: "select", value: "leave", options: Object.entries(PILES).map(([value, one]) => ({ value, label: one.label })) }, slider("a", "from", 0, 8, 0.5, 0), slider("b", "to", 0.5, 9, 0.5, 6), slider("n", "rows", 2, 24, 1, 8)],
    build: rowsAndColumns,
  },
  triangle: {
    title: "The root in the triangle",
    fields: [{ name: "root", label: "root", type: "select", value: "minus", options: Object.entries(ROOTS).map(([value, one]) => ({ value, label: one.label })) }, slider("x", "x", 0, 7, 0.1, 4), slider("n", "strips", 2, 20, 1, 8)],
    build: rootTriangle,
  },
  watcher: {
    own: true,
    title: "Stand still and look",
    fields: [
      { name: "which", label: "border", type: "select", value: "zone", options: Object.entries(WATCHER).map(([value, one]) => ({ value, label: one.label })) },
      slider("walk", "how far the friend has walked, in per cent", 0, 100, 1, 40),
      slider("x", "your place, real part", -4.5, 4.5, 0.25, 0),
      slider("y", "your place, imaginary part", -3.5, 3.5, 0.25, 0),
    ],
    build: watcher,
  },
  roofs: {
    own: true,
    title: "Three rules, four curves",
    fields: [{ name: "curve", label: "curve", type: "select", value: "smooth", options: [{ value: "smooth", label: "smooth hill" }, { value: "edge", label: "upright edge at the left" }, { value: "corner", label: "corner" }, { value: "turn", label: "one full turn" }] }, { name: "rule", label: "rule", type: "select", value: "parabola", options: [{ value: "slanted", label: "trapezoid" }, { value: "middle", label: "midpoint" }, { value: "parabola", label: "Simpson" }] }, slider("n", "strips", 4, 32, 4, 4)],
    build: roofs,
  },
  blocks: {
    own: true,
    title: "Pieces that double, pieces that halve",
    fields: [{ name: "side", label: "bad place", type: "select", value: "far", options: [{ value: "far", label: "far out, towards infinity" }, { value: "near", label: "near 0, where it is infinitely high" }] }, slider("p", "power p", 0.3, 2.5, 0.1, 1), slider("n", "pieces", 1, 12, 1, 6)],
    build: blocks,
  },
  stairs: {
    own: true,
    title: "Steps and chords along a curve",
    fields: [slider("n", "pieces", 1, 64, 1, 4), slider("a", "steepness", 0.1, 1.5, 0.1, 1)],
    build: stairs,
  },
  balance: {
    own: true,
    title: "The mean level and the point of balance",
    fields: [{ name: "shape", label: "shape", type: "select", value: "root", options: [{ value: "root", label: "root of x" }, { value: "pulse", label: "heartbeat" }, { value: "ramp", label: "ramp" }, { value: "hump", label: "hump" }, { value: "stair", label: "two steps" }] }, slider("level", "level", 0, 2, 0.01, 1), slider("prop", "support at x", 0, 4, 0.05, 2)],
    build: balance,
  },
  fence: {
    own: true,
    title: "A sum and its integral",
    fields: [{ name: "kind", label: "function", type: "select", value: "inv", options: [{ value: "inv", label: "1/x" }, { value: "root", label: "1/√x" }, { value: "square", label: "1/x²" }, { value: "rise", label: "√x" }, { value: "grow", label: "1.5 to the x" }] }, { name: "place", label: "the bars stand", type: "select", value: "right", options: [{ value: "right", label: "right of the number" }, { value: "middle", label: "around the number" }, { value: "left", label: "left of the number" }] }, { name: "gaps", label: "gaps", type: "select", value: "stay", options: [{ value: "stay", label: "leave them" }, { value: "push", label: "push together" }] }, slider("n", "number of bars", 1, 10, 1, 6)],
    build: fence,
  },
  made: {
    own: true,
    title: "A function made by an integral",
    fields: [{ name: "made", label: "the curve inside", type: "select", value: "bell", options: [{ value: "log", label: "1/t from 1 to x" }, { value: "bell", label: "bell from 0 to x" }, { value: "wave", label: "(sin t)/t from 0 to x" }, { value: "gamma", label: "gamma function" }] }, slider("at", "move x (per cent of the range)", 0, 100, 1, 60)],
    build: made,
  },
  field: {
    title: "A rule for the slope, and its curves",
    fields: [{ name: "rule", label: "the rule", type: "select", value: "level", options: [{ value: "grow", label: "y\u2032 = 0.2 y" }, { value: "level", label: "y\u2032 = \u22120.35 (y \u2212 2)" }, { value: "ceiling", label: "y\u2032 = 0.12 y (5 \u2212 y)" }, { value: "three", label: "y\u2032 = 0.035 (y + 5)(y \u2212 1)(5 \u2212 y)" }, { value: "square", label: "y\u2032 = 0.06 y\u00b2" }, { value: "inverse", label: "y\u2032 = 1/y" }, { value: "barrel", label: "y\u2032 = \u22120.5 \u221ay" }] }, slider("start", "height at the left edge", -6, 6, 0.1, 5)],
    build: field,
  },
  riffle: {
    own: true,
    title: "Perfect shuffles",
    fields: [
      { name: "kind", label: "the top card", type: "select", value: "out", options: [{ value: "out", label: "stays on top" }, { value: "in", label: "slips under the first one" }] },
      slider("size", "cards in the deck", 4, 64, 2, 52),
      slider("times", "number of shuffles", 0, 64, 1, 1),
      slider("card", "marked card", 1, 64, 1, 2),
    ],
    build: riffle,
  },
  doubling: {
    own: true,
    title: "Blocks that double",
    fields: [slider("power", "power of n below", 0, 2.5, 0.1, 1), slider("q", "factor q in every step", 0.95, 1.01, 0.01, 1), slider("n", "number of blocks", 2, 12, 1, 8)],
    build: doubling,
  },
  reach: {
    own: true,
    title: "How far does a series reach?",
    fields: [{ name: "which", label: "function", type: "select", value: "hill", options: Object.entries(POWERS).map(([value, one]) => ({ value, label: one.label })) }, slider("n", "number of terms", 1, 40, 1, 5), slider("x", "your x", -2.8, 2.8, 0.05, 0.5)],
    build: reach,
  },
  hug: {
    own: true,
    title: "How long does a polynomial hug the curve?",
    fields: [{ name: "which", label: "curve", type: "select", value: "sin", options: Object.entries(TOUCHED).map(([value, one]) => ({ value, label: one.label })) }, slider("n", "order", 0, 8, 1, 2), slider("a", "place of contact", -2.5, 2.5, 0.05, 0.5)],
    build: hug,
  },
  heap: {
    own: true,
    title: "One hill, cut in two ways",
    fields: [
      { name: "cut", label: "cut into", type: "select", value: "slices", options: [{ value: "slices", label: "slices, all parallel" }, { value: "rings", label: "rings around the middle" }] },
      slider("place", "how far, per cent of the way", 0, 100, 1, 40),
    ],
    build: heap,
  },
  strides: {
    own: true,
    title: "Walk to e to the power z",
    fields: [slider("turn", "angle of z in degrees", 0, 180, 5, 90), slider("r", "size of z", 0, 6, 0.25, 2), slider("n", "number of strokes", 1, 20, 1, 5)],
    build: strides,
  },
  walls: {
    own: true,
    title: "The band of the guarantee",
    fields: [{ name: "which", label: "curve", type: "select", value: "exp", options: Object.entries(TOUCHED).map(([value, one]) => ({ value, label: one.label })) }, slider("n", "order", 0, 6, 1, 1), slider("a", "place of contact", -2.5, 2.5, 0.05, 0), slider("x", "your x", -3, 3, 0.05, 1.5)],
    build: walls,
  },
  turning: {
    own: true,
    title: "Stop before the terms grow",
    fields: [slider("x", "x", 1, 20, 0.5, 5), slider("m", "number of terms", 1, 30, 1, 3)],
    build: turning,
  },
  mixing: {
    own: true,
    title: "So many of this, so many of that",
    fields: [slider("a", "amount of u", -4, 4, 0.25, 1), slider("b", "amount of v", -4, 4, 0.25, 1), slider("turn", "direction of v in degrees", -90, 195, 15, 105)],
    build: mixing,
  },
  foot: {
    own: true,
    title: "The nearest point on a line",
    fields: [slider("t", "steps t along b", -2, 4, 0.05, 0.5), slider("turn", "direction of b in degrees", -90, 180, 15, 15), slider("size", "length of b", 1.5, 6, 0.5, 3)],
    build: foot,
  },
  sail: {
    own: true,
    title: "One arrow, three answers",
    fields: [slider("hb", "height of hook B", 2.5, 5.5, 0.25, 4), slider("hc", "height of hook C", 1.5, 5, 0.25, 2.25), slider("turn", "walk around it", -80, 80, 5, 20)],
    build: sail,
  },
  letter: {
    own: true,
    title: "Where do the two arrows land?",
    fields: [slider("a1", "arrow 1, right", -2, 2, 0.1, 1), slider("a2", "arrow 1, up", -2, 2, 0.1, 0), slider("b1", "arrow 2, right", -2, 2, 0.1, 0.2), slider("b2", "arrow 2, up", -2, 2, 0.1, 1)],
    build: letter,
  },
  order: {
    own: true,
    title: "Does the order matter?",
    fields: [slider("turn", "turn, degrees", -180, 180, 15, 90), slider("wide", "stretch to the side", 0.5, 2, 0.25, 2)],
    build: order,
  },
  hinge: {
    own: true,
    title: "Take row 1 away from row 2",
    fields: [slider("m", "m, times row 1", -2, 4, 0.25, 0), slider("a", "x in row 2", -2, 3, 0.5, 2), slider("r", "right side of row 2", -5, 8, 1, 2)],
    build: hinge,
  },
  undo: {
    own: true,
    title: "Two microphones and the way back",
    fields: [slider("p", "guitar in microphone 1", 0, 1, 0.05, 0.5), slider("q", "voice in microphone 2", 0, 1, 0.05, 0.4), slider("r", "error of the readings", 0.1, 0.6, 0.05, 0.3)],
    build: undo,
  },
  slide: {
    own: true,
    title: "Slide the edges of a tile",
    fields: [slider("t", "slide the second edge", -1, 0.5, 0.05, 0), slider("s", "slide the first edge", -0.6, 0.6, 0.05, 0), slider("c", "stretch the second edge", 0.5, 1.5, 0.1, 1)],
    build: slide,
  },
  wobble: {
    own: true,
    title: "Four feet, three handles",
    fields: [slider("x", "lift the cooker", 0, 5, 0.5, 5), slider("y", "right side up", -1, 6, 0.5, 1), slider("z", "back side up", -1, 6, 0.5, 3), slider("s", "screw out foot 2", 0, 4, 0.5, 0)],
    build: wobble,
  },
  grain: {
    own: true,
    title: "Which means can occur?",
    fields: [slider("n", "number of people n", 1, 120, 1, 7), slider("mean", "printed mean", 2, 3, 0.01, 2.35)],
    build: grain,
  },
  compass: {
    own: true,
    title: "One place, all directions",
    fields: [
      { name: "which", label: "function", type: "select", value: "square", options: Object.entries(COMPASS).map(([value, one]) => ({ value, label: one.label })) },
      slider("turn", "direction of the thick step, in degrees", 0, 360, 15, 30),
      slider("short", "halve the step this many times", 0, 8, 1, 1),
      slider("x", "place z, real part", -2, 2, 0.25, 1),
      slider("y", "place z, imaginary part", -2, 2, 0.25, 0.5),
    ],
    build: compass,
  },
  settle: {
    own: true,
    title: "Where does it settle, and how fast?",
    fields: [slider("a", "chance to go down in a day", 0, 1, 0.05, 0.3), slider("b", "chance to come up in a day", 0, 1, 0.05, 0.1), slider("k", "day", 0, 14, 1, 3)],
    build: settle,
  },
  fitline: {
    own: true,
    title: "Find the best line by hand",
    fields: [slider("c", "height at x = 0", 0, 5, 0.1, 0.5), slider("m", "slope", -1, 2, 0.1, 0.4), slider("last", "height of the point on the right", 0, 6, 0.5, 4)],
    build: fitline,
  },
  landscape: {
    own: true,
    title: "Bowl, hill, saddle or gutter?",
    fields: [slider("a", "a, for x²", -4, 5, 0.5, 3.5), slider("b", "b, half of the mixed term", -4, 4, 0.5, -1), slider("c", "c, for y²", -4, 5, 0.5, 0.5)],
    build: landscape,
  },
  survivor: {
    own: true,
    title: "Which right angle survives?",
    fields: [slider("t", "direction of the first stick", 0, 90, 1, 0), slider("k", "k, the slant", -1.5, 1.5, 0.1, 1), slider("p", "p, the height", 0.3, 1.5, 0.1, 1)],
    build: survivor,
  },
  routes: {
    own: true,
    title: "Which numbers meet?",
    fields: [{ name: "which", label: "sum", type: "select", value: "plain", options: Object.entries(ROUTES).map(([value, one]) => ({ value, label: one.label })) }, slider("i", "i", 1, 3, 1, 1), slider("j", "j", 1, 3, 1, 2)],
    build: routes,
  },
  knife: {
    own: true,
    title: "Cut through a landscape",
    fields: [
      { name: "land", label: "landscape", type: "select", value: "hills", options: Object.entries(LANDS).map(([value, one]) => ({ value, label: one.label })) },
      slider("angle", "direction of the cut, in degrees", 0, 180, 5, 20),
      slider("shift", "distance of the cut from the middle", -2, 2, 0.1, 0),
    ],
    build: knife,
  },
  helper: {
    own: true,
    title: "Does one letter care about the other?",
    fields: [
      { name: "pair", label: "situation", type: "select", value: "greenhouse", options: Object.entries(PAIRS).map(([value, one]) => ({ value, label: one.label })) },
      slider("first", "first letter, in per cent of the range", 5, 80, 5, 10),
      slider("other", "other letter, in per cent of the range", 5, 70, 5, 30),
    ],
    build: helper,
  },
  fallline: {
    own: true,
    title: "The gradient, and the slope in your direction",
    fields: [
      { name: "land", label: "landscape", type: "select", value: "hills", options: Object.entries(LANDS).map(([value, one]) => ({ value, label: one.label })) },
      slider("x", "place, x", -2.5, 2.5, 0.1, 0.6),
      slider("y", "place, y", -2.5, 2.5, 0.1, 0.8),
      slider("angle", "direction you walk, in degrees", 0, 360, 5, 90),
    ],
    build: fallline,
  },
  ferry: {
    own: true,
    title: "The thermometer that travels",
    fields: [
      slider("v", "speed of the ship to the north, km per hour", -30, 30, 1, 20),
      slider("a", "the sea warms up, degrees per hour", -1, 1, 0.1, 0.4),
      slider("b", "one km further north, degrees", -0.1, 0.1, 0.01, -0.05),
    ],
    build: ferry,
  },
  strings: {
    own: true,
    title: "A level line on two strings",
    fields: [
      slider("left", "left end of the line, cm", 5, 60, 5, 50),
      slider("right", "right end of the line, cm", 65, 120, 5, 90),
      slider("deep", "depth below the motors, cm", 10, 150, 5, 120),
      slider("parts", "number of pieces", 1, 10, 1, 1),
    ],
    build: strings,
  },
  taps: {
    own: true,
    title: "Two taps, two wishes",
    fields: [
      { name: "heater", label: "heater", type: "select", value: "new", options: [{ value: "new", label: "modern, always 60°" }, { value: "old", label: "old, always 21 kilowatts" }] },
      slider("hot", "hot, litres a minute", 5, 12, 0.2, 5.6),
      slider("cold", "cold, litres a minute", 1, 8, 0.2, 4.4),
    ],
    build: taps,
  },
  fog: {
    own: true,
    title: "One walk through the fog",
    fields: [
      { name: "place", label: "place", type: "select", value: "pass", options: Object.entries(FOG).map(([value, one]) => ({ value, label: one.label })) },
      slider("angle", "direction, degrees from east", 0, 175, 5, 0),
      slider("reach", "how far you look", 0.1, 1, 0.1, 1),
    ],
    build: fog,
  },
  budget: {
    own: true,
    title: "One limit, one place on it",
    fields: [
      { name: "case", label: "problem", type: "select", value: "exams", options: Object.entries(LIMITS).map(([value, one]) => ({ value, label: one.label })) },
      slider("limit", "limit, from tight to wide", 0, 100, 1, 60),
      slider("place", "place on the limit", 2, 98, 1, 50),
    ],
    build: budget,
  },
  valley: {
    own: true,
    title: "One search, step by step",
    fields: [
      { name: "place", label: "landscape", type: "select", value: "screws", options: Object.entries(VALLEYS).map(([value, one]) => ({ value, label: one.label })) },
      slider("share", "step, per cent of the limit 2/λ", 5, 130, 1, 90),
      slider("steps", "number of steps", 0, 80, 1, 12),
    ],
    build: valley,
  },
  pulls: {
    own: true,
    title: "Gaps that pull",
    fields: [
      { name: "task", label: "problem", type: "select", value: "cases", options: Object.entries(PULLS).map(([value, one]) => ({ value, label: one.label })) },
      slider("first", "first letter", 0, 20, 0.1, 15),
      slider("second", "second letter", 0, 20, 0.1, 13),
    ],
    build: pulls,
  },
  slices: {
    own: true,
    title: "Strips in two orders",
    fields: [
      { name: "region", label: "region", type: "select", value: "canopy", options: Object.entries(SLICES).map(([value, one]) => ({ value, label: one.label })) },
      { name: "order", label: "strips", type: "select", value: "up", options: [{ value: "up", label: "north-south, dy inside" }, { value: "side", label: "west-east, dx inside" }] },
      slider("place", "place of the strip, per cent", 0, 100, 1, 40),
    ],
    build: slices,
  },
  cells: {
    own: true,
    title: "A cell and its image",
    fields: [
      { name: "net", label: "new letters", type: "select", value: "polar", options: Object.entries(CELLS).map(([value, one]) => ({ value, label: one.label })) },
      slider("first", "first letter, per cent of the way", 0, 100, 1, 30),
      slider("second", "second letter, per cent of the way", 0, 100, 1, 15),
      slider("size", "side of the cell", 0.05, 1, 0.05, 0.5),
    ],
    build: cells,
  },
  dice: {
    own: true,
    title: "Two events on one list of 36 throws",
    fields: [
      { name: "a", label: "event A", type: "select", value: "seven", options: Object.entries(THROWS).map(([value, [label]]) => ({ value, label })) },
      { name: "b", label: "event B", type: "select", value: "six", options: Object.entries(THROWS).map(([value, [label]]) => ({ value, label })) },
      { name: "pick", label: "mark", type: "select", value: "or", options: Object.entries(PICKS).map(([value, [label]]) => ({ value, label })) },
    ],
    build: dice,
  },
  news: {
    own: true,
    title: "What a test does to the odds",
    fields: [
      slider("base", "take it, per cent", 0.1, 50, 0.1, 1),
      slider("hit", "of these found, per cent", 50, 99, 1, 90),
      slider("wrong", "clean ones accused, per cent", 0.1, 20, 0.1, 1),
    ],
    build: news,
  },
  counts: {
    own: true,
    title: "How many of n?",
    fields: [
      slider("n", "tries n", 1, 60, 1, 10),
      slider("p", "chance p", 0.01, 0.99, 0.01, 0.8),
      slider("k", "at least", 0, 30, 1, 9),
    ],
    build: counts,
  },
  seats: {
    own: true,
    title: "How many tickets for 8 seats?",
    fields: [
      slider("p", "chance p", 0.7, 0.99, 0.01, 0.8),
      slider("c", "taxi costs", 30, 300, 10, 70),
    ],
    build: seats,
  },
  common: {
    own: true,
    title: "What an average can do",
    fields: [
      slider("n", "readings n", 1, 200, 1, 25),
      slider("r", "correlation ρ", 0, 1, 0.01, 0),
    ],
    build: common,
  },
  shade: {
    own: true,
    title: "An area above, two heights below",
    fields: [
      { name: "kind", label: "curve", type: "select", value: "wait", options: [{ value: "wait", label: "exponential" }, { value: "even", label: "uniform" }, { value: "bell", label: "normal" }] },
      slider("a", "from a", 0, 100, 1, 0),
      slider("b", "to b", 0, 100, 1, 20),
    ],
    build: shade,
  },
  trips: {
    own: true,
    title: "Two lifetimes, one map",
    fields: [
      { name: "rule", label: "rule", type: "select", value: "both", options: [{ value: "both", label: "both on" }, { value: "spare", label: "spare in the bag" }, { value: "need", label: "both needed" }] },
      slider("days", "days of the trip", 1, 40, 1, 15),
      slider("mean", "average life", 5, 30, 1, 10),
    ],
    build: trips,
  },
  leaning: {
    own: true,
    title: "A leaning hill and its slices",
    fields: [slider("rho", "correlation ρ", -0.95, 0.95, 0.05, 0.6), slider("wide", "σ of Y", 0.5, 1.3, 0.1, 1), slider("at", "slice at x", -2.3, 2.3, 0.1, 1.5)],
    build: leaning,
  },
  promise: {
    own: true,
    title: "Three promises and the truth",
    fields: [slider("n", "flips n", 10, 500, 10, 100), slider("chance", "chance of heads", 0.05, 0.5, 0.05, 0.5), slider("gap", "gap", 0.01, 0.45, 0.01, 0.1)],
    build: promise,
  },
  adding: {
    own: true,
    title: "Adding copies",
    fields: [
      {
        name: "source",
        label: "source",
        type: "select",
        value: "die",
        options: [
          { value: "coin", label: "a coin" },
          { value: "die", label: "a die" },
          { value: "humps", label: "two humps" },
          { value: "lopsided", label: "0, 1 or 6" },
          { value: "rare", label: "a rare 1" },
          { value: "wild", label: "a wild number" },
        ],
      },
      slider("n", "copies n", 1, 40, 1, 5),
    ],
    build: adding,
  },
  worlds: {
    own: true,
    title: "Ask every world",
    fields: [
      slider("world", "world p, per cent", 1, 99, 1, 20),
      slider("n", "tries n", 5, 100, 5, 20),
      slider("seen", "hits seen, per cent", 0, 100, 5, 35),
    ],
    build: worlds,
  },
  nets: {
    own: true,
    title: "Throwing nets",
    fields: [
      { name: "factor", label: "factor", type: "select", value: "z", options: [{ value: "z", label: "always 1.96" }, { value: "right", label: "the right one" }] },
      { name: "source", label: "values from", type: "select", value: "bell", options: [{ value: "bell", label: "a bell" }, { value: "waits", label: "waiting times" }] },
      slider("n", "values n", 2, 30, 1, 3),
      slider("turn", "throw", 1, 50, 1, 1),
    ],
    build: nets,
  },
  overlook: {
    own: true,
    title: "What the test overlooks",
    fields: [
      slider("effect", "effect, in σ/100", 5, 100, 5, 20),
      slider("n", "values n", 4, 200, 1, 25),
      { name: "level", label: "limit", type: "select", value: "five", options: [{ value: "five", label: "0.05" }, { value: "half", label: "0.005" }, { value: "tiny", label: "0.0001" }] },
      slider("good", "good ideas, of 100", 1, 90, 1, 10),
    ],
    build: overlook,
  },
  hourglass: {
    own: true,
    title: "Forty families, forty lines",
    fields: [
      slider("wide", "x reaches from 5 to each side by", 0.5, 5, 0.5, 1.5),
      slider("n", "points n", 3, 40, 1, 8),
      slider("noise", "noise σ", 0.1, 2, 0.1, 1),
      slider("turn", "draw", 1, 50, 1, 1),
    ],
    build: hourglass,
  },
  belief: {
    own: true,
    title: "What a belief is worth",
    fields: [
      slider("h", "happy guests", 0, 200, 1, 5),
      slider("u", "unhappy guests", 0, 60, 1, 0),
      slider("a", "prior, happy", 1, 40, 1, 1),
      slider("b", "prior, unhappy", 1, 40, 1, 1),
    ],
    build: belief,
  },
  surprise: {
    own: true,
    title: "The world and the book",
    fields: [
      slider("ps", "world, sun %", 1, 98, 1, 20),
      slider("pc", "world, cloud %", 1, 98, 1, 50),
      slider("qs", "book, sun %", 1, 98, 1, 60),
      slider("qc", "book, cloud %", 1, 98, 1, 30),
    ],
    build: surprise,
  },
  neighbours: {
    own: true,
    title: "What becomes of a small error",
    fields: [
      { name: "rule", label: "the rule", type: "select", value: "forget", options: [{ value: "forget", label: "y\u2032 = t \u2212 y" }, { value: "flee", label: "y\u2032 = y \u2212 t" }, { value: "bay", label: "the boat in the bay" }, { value: "herd", label: "y\u2032 = y (3 \u2212 y)" }] },
      slider("start", "height of the start (per cent)", 0, 100, 1, 75),
      slider("gap", "gap at the start", 0.01, 1, 0.01, 0.5),
      slider("time", "time (per cent)", 0, 100, 1, 100),
    ],
    build: neighbours,
  },
  latecomer: {
    own: true,
    title: "Running after the weather",
    fields: [
      { name: "weather", label: "outside", type: "select", value: "spell", options: [{ value: "spell", label: "warm and cold spells" }, { value: "ramp", label: "a quarter of a degree more each day" }, { value: "fast", label: "ups and downs of 4 days" }, { value: "slow", label: "ups and downs of 50 days" }] },
      slider("tau", "time constant (days)", 0.5, 40, 0.5, 10),
      slider("day", "day", 1, 60, 1, 30),
    ],
    build: latecomer,
  },
  closer: {
    own: true,
    title: "Two roots and one motion",
    fields: [
      slider("c", "friction c", -1, 6, 0.1, 1.2),
      slider("k", "pull k", -1, 6, 0.1, 1),
      slider("v", "speed at the start", -4, 4, 0.1, 0),
    ],
    build: closer,
  },
  instep: {
    own: true,
    title: "In step or not",
    fields: [
      slider("r", "pace of the push", 0.1, 2.5, 0.01, 0.9),
      slider("q", "quality Q", 0.5, 30, 0.5, 10),
    ],
    build: instep,
  },
  storm: {
    own: true,
    title: "From one cloudburst to any storm",
    fields: [
      { name: "rain", label: "the rain", type: "select", value: "storm", options: [{ value: "storm", label: "three days, 20 mm a day" }, { value: "hour", label: "60 mm in one hour" }, { value: "bursts", label: "two bursts of 30 mm, two days apart" }] },
      slider("tau", "clock of the brook (days)", 0.5, 2.5, 0.1, 1),
      slider("day", "time t (days)", 0.1, 10, 0.1, 2),
    ],
    build: storm,
  },
  sleeper: {
    own: true,
    title: "Where the drug is",
    fields: [
      { name: "plan", label: "the plan", type: "select", value: "one", options: [{ value: "one", label: "one dose of 100" }, { value: "five", label: "five doses, each on waking" }, { value: "drip", label: "a drip that holds the blood at 40" }] },
      slider("minute", "time (minutes)", 0, 150, 1, 20),
    ],
    build: sleeper,
  },
  atlas: {
    own: true,
    title: "Which map is it?",
    fields: [
      slider("trace", "trace T", -4, 4, 0.1, -1),
      slider("det", "determinant D", -2, 4, 0.1, 2),
    ],
    build: atlas,
  },
  outbreak: {
    own: true,
    title: "A wave and its end",
    fields: [
      slider("ratio", "R\u2080", 0.5, 6, 0.1, 2.5),
      slider("safe", "safe before the start (%)", 0, 90, 5, 0),
    ],
    build: outbreak,
  },
  walker: {
    own: true,
    title: "Walk along a law",
    fields: [
      { name: "law", label: "law", type: "select", value: "comet", options: [{ value: "comet", label: "a comet falls to the Sun" }, { value: "follower", label: "a quick follower" }, { value: "planet", label: "a planet on a circle" }] },
      { name: "how", label: "method", type: "select", value: "euler", options: [{ value: "euler", label: "Euler" }, { value: "midpoint", label: "midpoint" }, { value: "rk", label: "Runge-Kutta" }, { value: "repair", label: "Euler, repaired" }] },
      slider("steps", "steps", 4, 100, 2, 10),
    ],
    build: walker,
  },
  bender: {
    own: true,
    title: "What the bend does",
    fields: [
      { name: "law", label: "law", type: "select", value: "heat", options: [{ value: "heat", label: "heat" }, { value: "wave", label: "wave" }] },
      { name: "from", label: "start", type: "select", value: "spot", options: [{ value: "spot", label: "one warm spot" }, { value: "cold", label: "cold all over" }, { value: "pluck", label: "a plucked string" }, { value: "two", label: "two shapes" }] },
      slider("time", "time", 0, 1.5, 0.01, 0.05),
      slider("shapes", "shapes", 1, 60, 1, 40),
    ],
    build: bender,
  },
  bookkeeper: {
    own: true,
    title: "What comes in and what goes out",
    fields: [
      { name: "enter", label: "in", type: "select", value: "steady", options: [{ value: "steady", label: "a steady stream" }, { value: "each", label: "each one brings more" }, { value: "room", label: "each one, until it is full" }, { value: "none", label: "nothing" }] },
      { name: "leave", label: "out", type: "select", value: "each", options: [{ value: "each", label: "each one, same chance" }, { value: "steady", label: "a steady stream" }, { value: "surface", label: "through the surface" }, { value: "ceiling", label: "not more than 7" }, { value: "none", label: "nothing" }] },
      slider("size", "strength of the inflow", 0, 10, 0.5, 5),
      slider("start", "start", 0, 100, 1, 20),
    ],
    build: bookkeeper,
  },
  bather: {
    own: true,
    title: "Two arrows at every place",
    fields: [
      slider("heading", "heading: 0 along the beach, 90 straight to it", -40, 90, 5, 0),
      slider("own", "own speed in m/s", 0.2, 1.6, 0.1, 0.8),
      slider("top", "current in the middle in m/s", 0, 2.5, 0.1, 1.2),
    ],
    build: bather,
  },
  towpath: {
    own: true,
    title: "Add up a field along a path",
    fields: [
      slider("field", "field: 1 lake, 2 with a height, 3 wheel with a hole", 1, 3, 1, 1),
      slider("bend", "bend of the path", -1.6, 1.6, 0.1, -0.8),
      slider("t", "how far you have walked (parts of 1)", 0, 1, 0.02, 1),
    ],
    build: towpath,
  },
  flotilla: {
    own: true,
    title: "Four floats, a cork and a stick",
    fields: [
      slider("grow", "grow: the divergence", -1, 1, 0.1, -0.3),
      slider("turn", "turn: the curl", -2, 2, 0.1, 1),
      slider("stretch", "stretch", 0, 1, 0.1, 0),
      slider("t", "time", 0, 1, 0.05, 0.6),
    ],
    build: flotilla,
  },
  netting: {
    own: true,
    title: "A net in a stream",
    fields: [
      slider("field", "field: 1 even, 2 growing, 3 a spring", 1, 3, 1, 1),
      slider("bulge", "bulge of the net", -2, 2.4, 0.1, 1.2),
      slider("tilt", "tilt in degrees", -60, 60, 5, 0),
    ],
    build: netting,
  },
  quilt: {
    own: true,
    title: "Many small walks",
    fields: [
      slider("field", "field: 1 area, 2 gains and losses, 3 whirl", 1, 3, 1, 1),
      slider("patches", "patches in each direction", 1, 8, 1, 3),
      slider("centre", "where the whirl has its centre (field 3)", -0.85, 4.75, 0.4, 1.55),
    ],
    build: quilt,
  },
  ledger: {
    own: true,
    title: "One ledger, three rules",
    fields: [
      slider("rule", "rule: 1 carried, 2 downhill, 3 road", 1, 3, 1, 3),
      slider("time", "minutes", 0, 30, 1, 0),
      slider("cells", "cells", 20, 80, 20, 40),
    ],
    build: ledger,
  },
  leapfrog: {
    own: true,
    title: "Two fields that carry each other",
    fields: [
      slider("start", "start: 1 with B, 2 without B", 1, 2, 1, 1),
      slider("steps", "steps", 0, 180, 1, 0),
      slider("pace", "cells per step", 0.5, 1.1, 0.05, 1),
    ],
    build: leapfrog,
  },
  choir: {
    own: true,
    title: "A shape out of waves",
    fields: [
      slider("shape", "shape: 1 square, 2 saw, 3 triangle", 1, 3, 1, 1),
      slider("waves", "number of waves", 1, 40, 1, 1),
    ],
    build: choir,
  },
  tuner: {
    own: true,
    title: "Multiply, and take the mean",
    fields: [
      slider("shape", "curve: 1 shaft, 2 square wave, 3 block", 1, 3, 1, 1),
      slider("swings", "swings of the test wave", 1, 7, 1, 1),
      slider("start", "start of the test wave, degrees", 0, 355, 1, 0),
    ],
    build: tuner,
  },
  arrowchain: {
    own: true,
    title: "Draw with turning arrows",
    fields: [
      slider("shape", "curve: 1 ellipse, 2 square, 3 bottle, 4 house", 1, 4, 1, 2),
      slider("many", "number of arrows, longest first", 1, 20, 1, 2),
      slider("moment", "moment, per cent of a round", 0, 100, 1, 8),
    ],
    build: arrowchain,
  },
  winder: {
    own: true,
    title: "Turn a push back",
    fields: [
      slider("kind", "push: 1 even, 2 swings twice a second, 3 dies away", 1, 3, 1, 1),
      slider("long", "length of the push, in seconds", 0.25, 3, 0.25, 1),
      slider("f", "frequency, turns a second", 0, 4, 0.05, 0.3),
    ],
    build: winder,
  },
  twins: {
    own: true,
    title: "Two widths and their product",
    fields: [
      slider("kind", "shape: 1 bell, 2 tent, 3 decay to both sides, 4 bell that glides", 1, 4, 1, 1),
      slider("a", "how many times as fast", 0.5, 2, 0.25, 1),
      slider("f0", "turns of the arrow a second", 0, 6, 0.5, 0),
    ],
    build: twins,
  },
  echo: {
    own: true,
    title: "A song in a hall, moment for moment",
    fields: [
      slider("song", "song: 1 block, 2 two bangs, 3 swelling tone", 1, 3, 1, 1),
      slider("hall", "hall: 1 block, 2 decay, 3 one echo", 1, 3, 1, 1),
      slider("t", "moment t", -0.5, 5, 0.1, 0.5),
    ],
    build: echo,
  },
  peek: {
    own: true,
    title: "A wave, and somebody who only looks now and then",
    fields: [
      slider("f", "true swings in a second", 0, 30, 0.5, 9),
      slider("rate", "looks in a second", 4, 30, 1, 10),
      slider("start", "start of the wave, in half swings", 0, 1, 0.05, 0),
    ],
    build: peek,
  },
  drawers: {
    own: true,
    title: "A tone that fits into the list, and one that does not",
    fields: [
      slider("turns", "turns in the list", 0, 12, 0.1, 3.5),
      slider("soft", "window (0 = no, 1 = yes)", 0, 1, 1, 0),
      slider("zeros", "zeros appended (each step doubles the length)", 0, 3, 1, 0),
    ],
    build: drawers,
  },
  sleeve: {
    own: true,
    title: "The sunk pipe",
    fields: [
      slider("d", "how far the pipe has sunk", 0, 4.4, 0.1, 2),
      slider("r", "radius of the pipe", 0.5, 4, 0.25, 2),
    ],
    build: sleeve,
  },
  roads: {
    own: true,
    title: "Turn the road",
    fields: [
      { name: "which", label: "function", type: "select", value: "spiral", options: Object.entries(ROADS).map(([value, one]) => ({ value, label: one.label })) },
      slider("angle", "direction of the road, in degrees", -30, 120, 3, 0),
      slider("reach", "length of the road", 1, 8, 0.25, 6),
    ],
    build: roads,
  },
  rim: {
    own: true,
    title: "What the rim knows",
    fields: [
      { name: "which", label: "readings", type: "select", value: "cheese", options: [{ value: "cheese", label: "Merle's wheel" }, { value: "same", label: "20 degrees everywhere" }] },
      { name: "count", label: "thermometers", type: "select", value: "12", options: ["6", "12", "24", "48"].map((value) => ({ value, label: value })) },
      slider("far", "how far from the middle, in per cent", 0, 97, 1, 50),
      slider("turn", "direction, in degrees", 0, 360, 5, 0),
    ],
    build: rim,
  },
  nails: {
    own: true,
    title: "A list from a ring",
    fields: [
      { name: "which", label: "function", type: "select", value: "hill", options: [{ value: "hill", label: "1/(1 + z²)" }, { value: "planet", label: "the lead y of a planet" }, { value: "race", label: "races, 1/(2 − e to the z)" }, { value: "houses", label: "a row of houses" }, { value: "pole", label: "e to the z, divided by z²" }, { value: "storm", label: "e to the 1/z" }] },
      slider("middle", "middle of the ring", -1.5, 1.5, 0.1, 0),
      slider("radius", "radius of the ring", 0.1, 3, 0.05, 0.5),
      slider("terms", "terms on each side", 1, 30, 1, 4),
    ],
    build: nails,
  },
  census: {
    own: true,
    title: "How many are inside?",
    fields: [
      { name: "which", label: "function", type: "select", value: "bridge", options: [{ value: "bridge", label: "Ari's bridge" }, { value: "tidy", label: "Dani's tidy formula" }, { value: "whole", label: "whole numbers, sin πz" }, { value: "poly", label: "z⁴ − 6z + 3" }, { value: "boat", label: "Tam's boat, z + e to the −z" }, { value: "mixed", label: "a fraction with poles" }] },
      slider("middle", "middle of the ring", -80, 80, 5, 0),
      slider("radius", "size of the ring", 5, 95, 5, 80),
      slider("places", "places on the ring", 3, 60, 1, 12),
    ],
    build: census,
  },
  lid: {
    own: true,
    title: "What does the lid cost?",
    fields: [
      { name: "which", label: "function", type: "select", value: "quartic", options: [{ value: "quartic", label: "1/(1 + z⁴)" }, { value: "cosine", label: "cos kz/(1 + z²)" }, { value: "arrow", label: "e to the ikz, over 1 + z²" }, { value: "light", label: "(sin z/z)²" }, { value: "slow", label: "z/(1 + z²)" }] },
      { name: "side", label: "lid", type: "select", value: "above", options: [{ value: "above", label: "above the road" }, { value: "below", label: "below the road" }] },
      slider("radius", "R", 0.5, 8, 0.5, 4),
      slider("wave", "k of the wave", -2, 2, 0.5, 1),
    ],
    build: lid,
  },
  skid: {
    own: true,
    title: "How many spots does the tyre get?",
    fields: [
      { name: "foot", label: "in front when the wheel locks", type: "select", value: "same", options: [{ value: "same", label: "always the same foot" }, { value: "either", label: "sometimes left, sometimes right" }] },
      slider("front", "teeth in front", 36, 54, 1, 48),
      slider("rear", "teeth at the back", 12, 20, 1, 18),
      slider("halts", "number of skids", 1, 60, 1, 12),
    ],
    build: skid,
  },
  dial: {
    own: true,
    title: "Walks on a dial",
    fields: [
      { name: "rule", label: "in each step", type: "select", value: "times", options: [{ value: "times", label: "multiply by the step" }, { value: "add", label: "add the step" }] },
      slider("size", "places on the dial", 2, 36, 1, 13),
      slider("step", "step", 0, 36, 1, 5),
      slider("start", "start", 0, 35, 1, 1),
    ],
    build: dial,
  },
  whisper: {
    own: true,
    title: "A secret in public",
    fields: [
      { name: "dial", label: "dial", type: "select", value: "101", options: [{ value: "101", label: "101 places" }, { value: "83", label: "83 places" }, { value: "59", label: "59 places" }, { value: "29", label: "29 places" }] },
      slider("base", "public number", 2, 20, 1, 2),
      slider("a", "secret of the first", 1, 100, 1, 17),
      slider("b", "secret of the second", 1, 100, 1, 44),
    ],
    build: whisper,
  },
  sharing: {
    own: true,
    title: "Where the work sits",
    fields: [
      slider("jobs", "jobs from one", 1, 9, 1, 2),
      { name: "cut", label: "each one", type: "select", value: "2", options: [{ value: "2", label: "half the size" }, { value: "3", label: "a third of the size" }, { value: "4", label: "a quarter of the size" }] },
      { name: "spot", label: "work on the spot", type: "select", value: "1", options: [{ value: "0", label: "1 (always the same)" }, { value: "0.5", label: "√n" }, { value: "1", label: "n" }, { value: "2", label: "n²" }] },
      slider("deep", "rows below the top", 3, 9, 1, 6),
    ],
    build: sharing,
  },
  ticks: {
    own: true,
    title: "A dot for each step",
    fields: [
      { name: "kind", label: "inner loop", type: "select", value: "upto", options: [{ value: "all", label: "every j" }, { value: "upto", label: "j up to i" }, { value: "strides", label: "strides of i" }, { value: "doubling", label: "j doubles up to i" }, { value: "halves", label: "j up to i, only for i = 1, 2, 4, 8, …" }] },
      { name: "growth", label: "compare with", type: "select", value: "n2", options: [{ value: "n", label: "n" }, { value: "nlog", label: "n log₂ n" }, { value: "n2", label: "n²" }] },
      slider("n", "n", 4, 40, 1, 12),
    ],
    build: ticks,
  },
  plough: {
    own: true,
    title: "Every line once",
    fields: [
      { name: "map", label: "map", type: "select", value: "village", options: [{ value: "village", label: "Ilse's village" }, { value: "doubled", label: "village, three streets doubled" }, { value: "house", label: "house with a roof" }, { value: "five", label: "five points, all joined" }, { value: "apart", label: "two rings apart" }] },
      { name: "way", label: "way of going", type: "select", value: "first", options: [{ value: "first", label: "take the first free line" }, { value: "hook", label: "hook rings in" }] },
      slider("start", "start at point (1 is A)", 1, 8, 1, 1),
      slider("step", "lines driven", 0, 14, 1, 0),
    ],
    build: plough,
  },
  baskets: {
    own: true,
    title: "Baskets in boxes",
    fields: [
      { name: "top", label: "dearest price allowed", type: "select", value: "99", options: [{ value: "30", label: "30 euros" }, { value: "99", label: "99 euros" }, { value: "500", label: "500 euros" }] },
      slider("things", "things on the stall", 3, 13, 1, 10),
      slider("draw", "draw of prices", 1, 40, 1, 1),
    ],
    build: baskets,
  },
  support: {
    own: true,
    title: "The map of a paper",
    fields: [
      { name: "map", label: "paper", type: "select", value: "pool", options: [{ value: "pool", label: "one lifeguard is enough" }, { value: "kanpur", label: "PRIMES is in P" }] },
      slider("out", "take away box number (0: none)", 0, 13, 1, 0),
    ],
    build: support,
  },
  juggle: {
    own: true,
    title: "Three throws, again and again",
    fields: [slider("a", "first throw", 0, 9, 1, 5), slider("b", "second throw", 0, 9, 1, 3), slider("c", "third throw", 0, 9, 1, 1)],
    build: juggle,
  },
  spokes: {
    own: true,
    title: "One side of a crossed wheel",
    fields: [slider("k", "crossings k", 0, 4, 1, 3), slider("r", "hub radius r in mm", 15, 60, 1, 29), slider("w", "flange to the side w in mm", 0, 60, 1, 35)],
    build: spokes,
  },
  wander: {
    own: true,
    title: "How often do you look?",
    fields: [slider("halvings", "halve the time between two looks", 0, 10, 1, 0), slider("radius", "radius of the ball in µm", 0.2, 1, 0.1, 0.5)],
    build: wander,
  },
  evening: {
    own: true,
    title: "How many games were in an evening?",
    fields: [slider("games", "games per evening", 3, 12, 1, 10), slider("which", "which λ: 0, 0.3, 0.8 or 1", 1, 4, 1, 1)],
    build: evening,
  },
  lanterns: {
    own: true,
    title: "A hundred lanterns and the wind",
    fields: [slider("many", "pictures on the cards", 1, 20, 1, 5), slider("wind", "lanterns changed by the wind", 0, 50, 1, 25), slider("rounds", "rounds", 0, 12, 1, 0)],
    build: lanterns,
  },
  squeeze: {
    own: true,
    title: "Every pair, before and after",
    fields: [slider("k", "k, numbers per list", 1, 300, 1, 10), slider("n", "lists", 2, 40, 1, 20), slider("toss", "throw", 1, 12, 1, 1)],
    build: squeeze,
  },
  tripod: {
    own: true,
    title: "Three directions, two theories",
    fields: [slider("ab", "a to b, degrees", 0, 180, 1, 60), slider("bc", "b to c, degrees", 0, 180, 1, 60), slider("v", "v, quality of the source", 0.5, 1, 0.01, 1)],
    build: tripod,
  },
  board: {
    own: true,
    title: "The board and its grain",
    fields: [slider("t", "direction of the grain (degrees)", 0, 180, 1, 37), slider("s", "shrinking across the grain (%)", 0, 40, 1, 5)],
    build: board,
  },
  stayers: {
    own: true,
    title: "Which arrows stay on their line?",
    fields: [slider("t", "direction of the arrow (degrees)", 0, 360, 1, 90), slider("m", "machine (1 to 6)", 1, 6, 1, 1)],
    build: stayers,
  },
  shares: {
    own: true,
    title: "The same numbers in another order",
    fields: [slider("plus", "positive terms per round", 1, 6, 1, 2), slider("minus", "negative terms per round", 1, 6, 1, 1), slider("n", "terms added", 1, 90, 1, 40)],
    build: shares,
  },
  roadside: {
    title: "Somebody beside the road",
    fields: [{ name: "kind", label: "area", type: "select", value: "angle", options: [{ value: "angle", label: "angle: b / r²" }, { value: "distance", label: "distance: (x − a) / r²" }] }, slider("a", "level with a", -6, 6, 0.5, 2), slider("b", "to the side b", 0, 5, 0.25, 3), slider("from", "start", -9, 9, 0.5, 2), slider("to", "end", -9, 9, 0.5, 6)],
    build: roadside,
  },
  chip: {
    own: true,
    title: "What the terms add up to",
    fields: [{ name: "which", label: "function", type: "select", value: "exp", options: Object.entries(HEAPS).map(([value, one]) => ({ value, label: one.label })) }, slider("x", "your x", -15, 15, 0.5, -6), slider("n", "number of terms", 1, 60, 1, 30)],
    build: chip,
  },
  columns: {
    title: "An area between two staircases",
    fields: [slider("n", "number of columns n", 1, 64, 1, 4)],
    build: columns,
  },
};

const pick = (params) => FAMILIES[params.family] || FAMILIES.line;

function frames(family, params) {
  const built = family.build(params);
  // Most families draw one picture. A family with steps draws one picture for each.
  let now = built;
  // A family that brings its own scale (own: true) is drawn without the numbers of the grid.
  const rec = new Recorder(() => [...(family.own ? [] : grid()), ...now.prims]);
  for (const step of built.steps || [built]) {
    now = step;
    rec.snap(step.caption, { panels: step.panels });
  }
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
