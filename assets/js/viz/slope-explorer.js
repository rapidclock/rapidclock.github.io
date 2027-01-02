// Derivatives, gradients and the chain rule. Curve mode: a tangent and a
// nudge triangle that shrinks toward it. Two dials: a contour map of the
// bowl from the page's program with the gradient arrow at any point.
// Pipeline: x -> 3x + 1 -> sin -> y, values forward and slopes backward.
import { Recorder, plot } from "./engine.js";
import { contours, fmt, linspace, num } from "./ml-common.js";

const CURVES = {
  square: { f: (x) => x * x, d: (x) => 2 * x, name: "x²", x: [-3, 3], y: [-1, 9] },
  sin: { f: (x) => Math.sin(x), d: (x) => Math.cos(x), name: "sin x", x: [-3.2, 3.2], y: [-1.4, 1.4] },
  exp: { f: Math.exp, d: Math.exp, name: "eˣ", x: [-3, 3], y: [-1, 21] },
  ln: { f: Math.log, d: (x) => 1 / x, name: "ln x", x: [0.1, 3], y: [-3, 2] },
  sigmoid: { f: (x) => 1 / (1 + Math.exp(-2 * x)), d: (x) => (2 * Math.exp(-2 * x)) / (1 + Math.exp(-2 * x)) ** 2, name: "sigmoid(2x)", x: [-3, 3], y: [-0.2, 1.2] },
  relu: { f: (x) => Math.max(0, x), d: (x) => (x > 0 ? 1 : 0), name: "max(0, x)", x: [-3, 3], y: [-1, 4] },
  bumpy: { f: (x) => 0.1 * x ** 3 - 0.6 * x + Math.sin(2 * x) * 0.5, d: (x) => 0.3 * x * x - 0.6 + Math.cos(2 * x), name: "a bumpy curve", x: [-3, 3], y: [-2.5, 2.5] },
};

const bowl = (w, b) => (w - 3) ** 2 + 2 * (b + 1) ** 2;
const bowlGrad = (w, b) => [2 * (w - 3), 4 * (b + 1)];

function curveMode(params) {
  const c = CURVES[params.curve] || CURVES.square;
  const x = num(params.x, 1, c.x[0], c.x[1]);
  const h = num(params.h, 1, 0.01, 2);
  const P = plot({ x: 50, y: 20, w: 400, h: 260, xDomain: c.x, yDomain: c.y, xLabel: "x", yLabel: "f(x)" });
  const fx = c.f(x);
  const slope = c.d(x);
  const est = (c.f(x + h) - fx) / h;
  const clipY = (v) => Math.max(c.y[0], Math.min(c.y[1], v));
  const draw = () => {
    const scene = [...P.prims];
    scene.push({ k: "path", id: "curve", points: linspace(c.x[0], c.x[1], 120).map((t) => [P.sx(t), P.sy(clipY(c.f(t)))]), smooth: true, state: "path" });
    // Tangent through the point. Shorten it at the edge of the plot instead
    // of clipping its ends, which would draw it at the wrong slope.
    const reach = (dir) => {
      const toX = dir > 0 ? c.x[1] - x : x - c.x[0];
      const rise = dir * slope;
      const room = rise > 0 ? c.y[1] - fx : fx - c.y[0];
      return Math.max(0, Math.min(1.2, toX, rise ? room / Math.abs(rise) : Infinity));
    };
    const back = reach(-1);
    const ahead = reach(1);
    scene.push({ k: "path", id: "tangent", points: [[P.sx(x - back), P.sy(fx - back * slope)], [P.sx(x + ahead), P.sy(fx + ahead * slope)]], state: "done", width: 2.5 });
    // The nudge triangle: run h, rise f(x + h) - f(x).
    const x2 = x + h;
    const y2 = c.f(x2);
    // When its far end is off the plot, draw the part that fits, at the true slope.
    const roomY = est > 0 ? c.y[1] - fx : fx - c.y[0];
    const run = Math.min(h, c.x[1] - x, est ? roomY / Math.abs(est) : Infinity);
    const fits = run > h - 1e-9;
    scene.push({ k: "path", id: "secant", points: [[P.sx(x), P.sy(fx)], [P.sx(x + run), P.sy(fx + run * est)]], state: "compare", dashed: true });
    if (fits) {
      scene.push({ k: "path", id: "run", points: [[P.sx(x), P.sy(fx)], [P.sx(x2), P.sy(fx)]], state: "muted", width: 1.5 });
      scene.push({ k: "path", id: "rise", points: [[P.sx(x2), P.sy(fx)], [P.sx(x2), P.sy(y2)]], state: "muted", width: 1.5 });
    }
    scene.push({ k: "dot", id: "pt", x: P.sx(x), y: P.sy(fx), r: 6, state: "active" });
    if (fits) scene.push({ k: "dot", id: "pt2", x: P.sx(x2), y: P.sy(y2), r: 4, state: "compare" });
    scene.push({ k: "text", id: "s0", x: 470, y: 60, text: `height = ${fmt(fx, 3)}`, anchor: "start", size: 15, variant: "mono" });
    scene.push({ k: "text", id: "s1", x: 470, y: 90, text: `slope = ${fmt(slope, 3)}`, anchor: "start", size: 15, variant: "mono", state: "done" });
    scene.push({ k: "text", id: "s2", x: 470, y: 120, text: `nudge = ${fmt(est, 3)}`, anchor: "start", size: 15, variant: "mono", state: "compare" });
    scene.push({ k: "text", id: "s3", x: 470, y: 150, text: `(h = ${fmt(h, 2)})`, anchor: "start", size: 13, variant: "muted" });
    return scene;
  };
  const rec = new Recorder(draw);
  let why;
  if (c === CURVES.relu && Math.abs(x) < 1e-9) why = "x = 0 is the corner. The slope is 0 just left of it and 1 just right of it, so no single number is right here. Software picks one of the two, usually 0, and so does the green line. The nudge goes to the right and measures 1.";
  else if (Math.abs(slope) < 0.05) why = `At x = ${fmt(x, 2)} the curve is flat: the slope is ${fmt(slope, 2)}. A small nudge barely moves the output. This is where a minimum or maximum can sit, or just a plateau.`;
  else why = `At x = ${fmt(x, 2)} the green tangent has slope ${fmt(slope, 2)}: nudge x up by a little and f moves ${slope > 0 ? "up" : "down"} by about ${fmt(Math.abs(slope), 2)} times as much. The dashed line is the nudge estimate, rise over run with a run of ${fmt(h, 2)}; it is off by ${fmt(Math.abs(est - slope), 3)}. Shrink the nudge and it closes in on the tangent.`;
  rec.snap(why, { line: 1, panels: [{ label: "slope", value: fmt(slope, 3), state: "done" }, { label: "nudge estimate", value: fmt(est, 3) }] });
  return rec.frames;
}

function dialsMode(params, click) {
  // 130/3 pixels for one unit on both axes, so that a right angle looks like one.
  const P = plot({ x: 50, y: 20, w: (8 * 130) / 3, h: 260, xDomain: [-1, 7], yDomain: [-4, 2], xLabel: "w", yLabel: "b" });
  const w = click ? click.w : num(params.w, 0, -1, 7);
  const b = click ? click.b : num(params.b, 0, -4, 2);
  const [gw, gb] = bowlGrad(w, b);
  const lines = contours(bowl, [-1, 7], [-4, 2], [0.5, 2, 5, 10, 18, 28, 40], 40);
  const draw = () => {
    const scene = [...P.prims];
    lines.forEach((l, i) => scene.push({ k: "path", id: `c${i}`, points: l.points.map(([u, v]) => [P.sx(u), P.sy(v)]), state: "muted", width: 1.2 }));
    scene.push({ k: "dot", id: "min", x: P.sx(3), y: P.sy(-1), r: 4, shape: "cross", state: "done" });
    const len = Math.hypot(gw, gb) || 1;
    // Arrow length grows with the gradient, capped. The uphill arrow is cut short where it would leave the picture.
    const ux = (gw / len) * Math.min(len, 6) * 0.3;
    const uy = (gb / len) * Math.min(len, 6) * 0.3;
    const t = Math.min(1, ux ? (ux > 0 ? 7.9 - w : w + 1.9) / Math.abs(ux) : 1, uy ? (uy > 0 ? 2.4 - b : b + 4.8) / Math.abs(uy) : 1);
    if (gw || gb) {
      scene.push({ k: "edge", id: "up", x1: P.sx(w), y1: P.sy(b), x2: P.sx(w + t * ux), y2: P.sy(b + t * uy), arrow: true, state: "compare" });
      scene.push({ k: "edge", id: "down", x1: P.sx(w), y1: P.sy(b), x2: P.sx(w - ux), y2: P.sy(b - uy), arrow: true, state: "done" });
    }
    scene.push({ k: "dot", id: "here", x: P.sx(w), y: P.sy(b), r: 6, state: "active" });
    scene.push({ k: "text", id: "g1", x: 450, y: 70, text: `loss = ${fmt(bowl(w, b), 2)}`, anchor: "start", size: 15, variant: "mono" });
    scene.push({ k: "text", id: "g2", x: 450, y: 100, text: `∂loss/∂w = ${fmt(gw, 2)}`, anchor: "start", size: 15, variant: "mono" });
    scene.push({ k: "text", id: "g3", x: 450, y: 130, text: `∂loss/∂b = ${fmt(gb, 2)}`, anchor: "start", size: 15, variant: "mono" });
    scene.push({ k: "text", id: "g4", x: 450, y: 170, text: "rose: uphill", anchor: "start", size: 13, state: "compare" });
    scene.push({ k: "text", id: "g5", x: 450, y: 192, text: "teal: downhill", anchor: "start", size: 13, state: "done" });
    return scene;
  };
  const rec = new Recorder(draw);
  const at = Math.abs(gw) + Math.abs(gb) < 1e-6;
  rec.snap(
    at
      ? "You are at the bottom of the bowl: both slopes are 0, so the gradient is zero and there is nowhere downhill to go."
      : `At w = ${fmt(w, 1)}, b = ${fmt(b, 1)} the gradient is (${fmt(gw, 1)}, ${fmt(gb, 1)}): one slope per dial. It points uphill, across the contour lines at a right angle. Its opposite, in teal, is the direction to move to lower the loss fastest. Click anywhere on the map to move the point.`,
    { line: 2, panels: [{ label: "gradient", value: `(${fmt(gw, 2)}, ${fmt(gb, 2)})` }, { label: "loss", value: fmt(bowl(w, b), 2) }] },
  );
  return { frames: rec.frames, P };
}

function pipelineMode(params) {
  const x = num(params.px, 0.5, -3, 3);
  const u = 3 * x + 1;
  const y = Math.sin(u);
  const du = 3;
  const dy = Math.cos(u);
  const st = { vals: 0, slopes: 0 };
  const boxes = [
    { id: "f", x: 210, label: "× 3 + 1" },
    { id: "g", x: 400, label: "sin" },
  ];
  const draw = () => {
    const scene = [];
    scene.push({ k: "node", id: "x", shape: "circle", x: 60, y: 140, r: 26, label: "x", state: "active" });
    boxes.forEach((b) => scene.push({ k: "node", id: b.id, shape: "rect", x: b.x, y: 140, w: 110, h: 54, label: b.label }));
    scene.push({ k: "node", id: "y", shape: "circle", x: 550, y: 140, r: 26, label: "y", state: st.vals >= 3 ? "done" : undefined });
    const wires = [[86, 155, "x"], [255, 345, "u"], [455, 524, "y"]];
    const vals = [fmt(x, 2), fmt(u, 2), fmt(y, 3)];
    wires.forEach(([a, b, n], i) => {
      scene.push({ k: "edge", id: `w${i}`, x1: a, y1: 140, x2: b, y2: 140, arrow: true, state: st.vals > i ? "active" : undefined });
      if (st.vals > i) scene.push({ k: "text", id: `wv${i}`, x: (a + b) / 2, y: 104, text: `${n} = ${vals[i]}`, size: 13, variant: "mono", state: "active" });
    });
    const slopes = [
      { i: 1, x: 400, text: `local slope cos(u) = ${fmt(dy, 3)}` },
      { i: 2, x: 210, text: "local slope 3" },
    ];
    slopes.forEach((s, k) => {
      if (st.slopes > k) scene.push({ k: "text", id: `ls${k}`, x: s.x, y: 196, text: s.text, size: 13, variant: "mono", state: "compare" });
    });
    if (st.slopes >= 1) scene.push({ k: "text", id: "run1", x: 400, y: 222, text: `dy/du = ${fmt(dy, 3)}`, size: 13, variant: "mono", state: "done" });
    if (st.slopes >= 2) scene.push({ k: "text", id: "run2", x: 210, y: 222, text: `dy/dx = ${fmt(dy, 3)} × 3 = ${fmt(dy * du, 3)}`, size: 13, variant: "mono", state: "done" });
    if (st.slopes >= 2) scene.push({ k: "text", id: "chk", x: 60, y: 262, text: `nudge check: ${fmt((Math.sin(3 * (x + 1e-6) + 1) - Math.sin(3 * (x - 1e-6) + 1)) / 2e-6, 3)}`, size: 13, variant: "mono", anchor: "start", state: "muted" });
    return scene;
  };
  const rec = new Recorder(draw);
  rec.snap(`A pipeline: x goes through "times 3 plus 1", then through sin. We want dy/dx, how much y moves when x is nudged.`, { line: 1 });
  st.vals = 1;
  rec.snap(`Forward: x = ${fmt(x, 2)} enters the first box.`, { line: 1 });
  st.vals = 2;
  rec.snap(`The first box gives u = 3x + 1 = ${fmt(u, 2)}.`, { line: 1 });
  st.vals = 3;
  rec.snap(`The second box gives y = sin(u) = ${fmt(y, 3)}. Now go backward to find the slope.`, { line: 1 });
  st.slopes = 1;
  rec.snap(`Backward, last box first: sin has slope cos(u) = ${fmt(dy, 3)} at u = ${fmt(u, 2)}. So nudging u moves y by ${fmt(dy, 3)} times the nudge.`, { line: 2 });
  st.slopes = 2;
  rec.snap(`The first box has slope 3: nudging x moves u three times as much. Slopes multiply through the pipeline, so dy/dx = ${fmt(dy, 3)} × 3 = ${fmt(dy * du, 3)}. That is the chain rule, and a direct nudge agrees.`, { line: 3, panels: [{ label: "dy/dx", value: fmt(dy * du, 4), state: "done" }] });
  return rec.frames;
}

export default {
  title: "Slopes, gradients and the chain rule",
  size: [620, 320],
  layout: "wide",
  legend: [["active", "the point"], ["done", "tangent, or downhill"], ["compare", "nudge estimate, or uphill"]],
  code: {
    curve: ["slope ≈ (f(x + h) - f(x)) / h", "smaller h: closer"],
    dials: ["gradient = one slope per dial", "move against it"],
    pipeline: ["values flow forward", "slopes flow backward", "multiply them"],
  },
  clickable: true,
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "curve", options: [{ value: "curve", label: "Curve" }, { value: "dials", label: "Two dials" }, { value: "pipeline", label: "Pipeline" }] },
    { name: "curve", label: "f(x)", type: "select", value: "square", when: { mode: "curve" }, options: Object.entries(CURVES).map(([value, c]) => ({ value, label: c.name })) },
    { name: "x", label: "x", type: "range", min: -3, max: 3, step: 0.05, value: 1, live: true, when: { mode: "curve" } },
    { name: "h", label: "nudge size", type: "range", min: 0.01, max: 2, step: 0.01, value: 1, live: true, when: { mode: "curve" } },
    { name: "w", label: "w", type: "range", min: -1, max: 7, step: 0.1, value: 0, live: true, when: { mode: "dials" } },
    { name: "b", label: "b", type: "range", min: -4, max: 2, step: 0.1, value: 0, live: true, when: { mode: "dials" } },
    { name: "px", label: "x", type: "range", min: -3, max: 3, step: 0.1, value: 0.5, when: { mode: "pipeline" } },
  ],
  setup(params) {
    const key = params.mode === "dials" ? "dials" : params.mode === "pipeline" ? "pipeline" : "curve";
    let frames;
    let state = null;
    if (key === "dials") {
      const out = dialsMode(params);
      frames = out.frames;
      state = { P: out.P };
    } else frames = key === "pipeline" ? pipelineMode(params) : curveMode(params);
    frames.forEach((f) => (f.code = key));
    return { state, frames };
  },
  act(id, state, params, opts) {
    if (id !== "click" || params.mode !== "dials") return null;
    // Invert the plot's scales: 130/3 pixels for one unit, w = -1 at x = 50 and b = 2 at y = 20.
    const w = -1 + ((opts.x - 50) * 3) / 130;
    const b = 2 - ((opts.y - 20) * 3) / 130;
    if (w < -1 || w > 7 || b < -4 || b > 2) return null;
    const frames = dialsMode(params, { w: Math.round(w * 10) / 10, b: Math.round(b * 10) / 10 }).frames;
    frames.forEach((f) => (f.code = "dials"));
    return frames;
  },
};
