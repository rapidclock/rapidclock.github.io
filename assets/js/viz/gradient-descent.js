// Gradient descent on three landscapes. The path of steps over a contour
// map, the loss after each step, and three optimisers: plain, momentum and
// Adam. The bowl is the one from the page's program.
import { Recorder, plot } from "./engine.js";
import { contours, fmt, num } from "./ml-common.js";

const LANDS = {
  bowl: {
    name: "Bowl",
    f: (w, b) => (w - 3) ** 2 + 2 * (b + 1) ** 2,
    g: (w, b) => [2 * (w - 3), 4 * (b + 1)],
    x: [-1, 7],
    y: [-4, 2],
    levels: [0.5, 2, 5, 10, 18, 28, 40],
    start: [0, 0],
  },
  ravine: {
    name: "Ravine",
    f: (w, b) => 0.1 * (w - 3) ** 2 + 8 * (b + 1) ** 2,
    g: (w, b) => [0.2 * (w - 3), 16 * (b + 1)],
    x: [-1, 7],
    y: [-4, 2],
    levels: [0.2, 0.8, 2, 4, 8, 16, 28],
    start: [-0.5, 0.4],
  },
  valleys: {
    name: "Two valleys",
    f: (w, b) => 0.25 * ((w - 3) ** 2 - 4) ** 2 + (b + 1) ** 2 + 0.4 * (w - 3),
    g: (w, b) => [((w - 3) ** 2 - 4) * (w - 3) + 0.4, 2 * (b + 1)],
    x: [-1, 7],
    y: [-4, 2],
    levels: [-0.5, 0, 0.5, 1.5, 3, 5, 8],
    start: [3.05, 1],
    floor: -0.82,
  },
};
const PRESETS = { small: 0.01, right: 0.1, large: 0.55 };
const STEPS = 30;

function run(land, lr, opt, start) {
  const pts = [start.slice()];
  let [w, b] = start;
  let v = [0, 0];
  let m = [0, 0];
  let s = [0, 0];
  const grads = [];
  for (let t = 1; t <= STEPS; t++) {
    const g = land.g(w, b);
    grads.push(g);
    let step;
    if (opt === "momentum") {
      v = [0.9 * v[0] + g[0], 0.9 * v[1] + g[1]];
      step = [lr * v[0], lr * v[1]];
    } else if (opt === "adam") {
      m = [0.9 * m[0] + 0.1 * g[0], 0.9 * m[1] + 0.1 * g[1]];
      s = [0.999 * s[0] + 0.001 * g[0] ** 2, 0.999 * s[1] + 0.001 * g[1] ** 2];
      const mh = m.map((x) => x / (1 - 0.9 ** t));
      const sh = s.map((x) => x / (1 - 0.999 ** t));
      step = [lr * mh[0] / (Math.sqrt(sh[0]) + 1e-8), lr * mh[1] / (Math.sqrt(sh[1]) + 1e-8)];
    } else step = [lr * g[0], lr * g[1]];
    w -= step[0];
    b -= step[1];
    pts.push([w, b]);
    if (!Number.isFinite(w + b) || Math.abs(w) + Math.abs(b) > 1e6) break;
  }
  return { pts, grads };
}

export default {
  title: "Gradient descent",
  size: [640, 320],
  layout: "wide",
  legend: [["active", "current point"], ["path", "steps taken"], ["done", "the minimum"]],
  code: ["start somewhere", "repeat:", "  g = gradient(w, b)", "  (w, b) -= lr × g"],
  clickable: true,
  fields: [
    { name: "land", label: "Landscape", type: "select", value: "bowl", options: Object.entries(LANDS).map(([value, l]) => ({ value, label: l.name, sets: { w0: l.start[0], b0: l.start[1] } })) },
    { name: "preset", label: "Learning rate preset", type: "select", value: "right", options: [{ value: "small", label: "Too small", sets: { lr: 0.01 } }, { value: "right", label: "About right", sets: { lr: 0.1 } }, { value: "large", label: "Too large", sets: { lr: 0.55 } }] },
    { name: "lr", label: "learning rate", type: "range", min: 0.005, max: 1.2, step: 0.005, value: 0.1 },
    { name: "opt", label: "Optimiser", type: "select", value: "plain", options: [{ value: "plain", label: "Plain" }, { value: "momentum", label: "Momentum" }, { value: "adam", label: "Adam" }] },
    { name: "w0", label: "start w", type: "range", min: -1, max: 7, step: 0.05, value: 0 },
    { name: "b0", label: "start b", type: "range", min: -4, max: 2, step: 0.05, value: 0 },
  ],
  setup(params, options, click) {
    const land = LANDS[params.land] || LANDS.bowl;
    const lr = num(params.lr, PRESETS[params.preset] ?? 0.1, 0.001, 1.2);
    const start = click || [num(params.w0, land.start[0], land.x[0], land.x[1]), num(params.b0, land.start[1], land.y[0], land.y[1])];
    const { pts, grads } = run(land, lr, params.opt, start);
    const P = plot({ x: 40, y: 22, w: 300, h: 254, xDomain: land.x, yDomain: land.y, xLabel: "w", yLabel: "b", ticks: 4 });
    const losses = pts.map(([w, b]) => land.f(w, b));
    const lmin = land.floor ?? 0;
    const shown = losses.map((l) => Math.log10(Math.max(1e-4, l - lmin + 1e-4)));
    const L = plot({ id: "lc", x: 400, y: 22, w: 210, h: 254, xDomain: [0, STEPS], yDomain: [-4, 6], xLabel: "step", yLabel: lmin ? `log10 (loss + ${-lmin})` : "log10 loss", ticks: 5, xTicks: [0, 10, 20, 30], format: (v) => String(Math.round(v)) });
    const lines = contours(land.f, land.x, land.y, land.levels, 44);
    const inside = ([w, b]) => w >= land.x[0] - 0.5 && w <= land.x[1] + 0.5 && b >= land.y[0] - 0.5 && b <= land.y[1] + 0.5;
    const clampPt = ([w, b]) => [P.sx(Math.max(land.x[0] - 0.4, Math.min(land.x[1] + 0.4, w))), P.sy(Math.max(land.y[0] - 0.4, Math.min(land.y[1] + 0.4, b)))];
    const mins = params.land === "valleys" ? [[0.95, -1], [4.95, -1]] : [[3, -1]];
    const draw = ({ k }) => {
      const scene = [...P.prims, ...L.prims];
      lines.forEach((l, i) => scene.push({ k: "path", id: `c${i}`, points: l.points.map(([u, v]) => [P.sx(u), P.sy(v)]), state: "muted", width: 1.2 }));
      mins.forEach((m, i) => scene.push({ k: "dot", id: `min${i}`, x: P.sx(m[0]), y: P.sy(m[1]), r: 5, shape: "cross", state: "done" }));
      const trail = pts.slice(0, k + 1).map(clampPt);
      // Pad to a fixed length so the path tweens point by point.
      while (trail.length < STEPS + 1) trail.push(trail[trail.length - 1]);
      scene.push({ k: "path", id: "trail", points: trail, state: "path" });
      const here = clampPt(pts[k]);
      scene.push({ k: "dot", id: "here", x: here[0], y: here[1], r: 6, state: inside(pts[k]) ? "active" : "warn" });
      const curve = shown.slice(0, k + 1).map((v, i) => [L.sx(i), L.sy(Math.max(-4, Math.min(6, v)))]);
      while (curve.length < STEPS + 1) curve.push(curve[curve.length - 1]);
      scene.push({ k: "path", id: "loss", points: curve, state: "active" });
      return scene;
    };
    const rec = new Recorder(draw);
    const panels = (k) => [
      { label: "step", value: k },
      { label: "loss", value: fmt(losses[k], 4), state: losses[k] > losses[0] ? "warn" : undefined },
      { label: "learning rate", value: fmt(lr, 3) },
    ];
    rec.snap(`Start at w = ${fmt(start[0], 2)}, b = ${fmt(start[1], 2)}, loss ${fmt(losses[0], 2)}. Each step moves against the gradient by learning rate × slope.`, { k: 0, line: 1, panels: panels(0) });
    for (let k = 1; k < pts.length; k++) {
      const [gw, gb] = grads[k - 1];
      const prev = pts[k - 1];
      const cur = pts[k];
      let why;
      if (!Number.isFinite(losses[k]) || losses[k] > 1e6) why = `The loss has exploded to ${fmt(losses[k], 0)}. Each step lands further up the opposite wall than the last: the learning rate is too large for the steepest direction.`;
      else if (Math.sign(cur[1] + 1) !== Math.sign(prev[1] + 1) && Math.abs(gb) > Math.abs(gw)) why = `The slope along b is steep (${fmt(gb, 1)}), so this step jumps right across the valley to the other side.`;
      else if (losses[k] > losses[k - 1]) why = `The loss went up, from ${fmt(losses[k - 1], 3)} to ${fmt(losses[k], 3)}: the step overshot.`;
      else if (Math.hypot(gw, gb) < 0.05) why = `The slopes are nearly 0 (${fmt(gw, 3)}, ${fmt(gb, 3)}), so the steps are tiny: the point has settled in a valley.`;
      else why = `Slopes (${fmt(gw, 2)}, ${fmt(gb, 2)}) move the point to (${fmt(cur[0], 2)}, ${fmt(cur[1], 2)}). Loss ${fmt(losses[k], 4)}.`;
      rec.snap(`Step ${k}: ${why}`, { k, line: 4, panels: panels(k) });
    }
    return { state: { land: params.land }, frames: rec.frames };
  },
  act(id, state, params, opts) {
    if (id !== "click") return null;
    const land = LANDS[params.land] || LANDS.bowl;
    const w = land.x[0] + ((opts.x - 40) / 300) * (land.x[1] - land.x[0]);
    const b = land.y[1] - ((opts.y - 22) / 254) * (land.y[1] - land.y[0]);
    if (w < land.x[0] || w > land.x[1] || b < land.y[0] || b > land.y[1]) return null;
    return this.setup(params, opts, [Math.round(w * 20) / 20, Math.round(b * 20) / 20]).frames;
  },
};
