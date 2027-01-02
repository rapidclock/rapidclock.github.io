// Concepts as directions. Find and steer: the difference of two class means
// is a direction that reads the concept off any activation and, added to an
// activation, changes the reading. Superposition: more feature directions
// than dimensions, so reading one picks up a little of the others.
import { Recorder, rng, inputError } from "./engine.js";

const ANGLE = (35 * Math.PI) / 180; // the hidden "French" direction
const U = [Math.cos(ANGLE), Math.sin(ANGLE)];
const V = [-U[1], U[0]]; // perpendicular: most variation lies along it
const C = { x: 210, y: 200, s: 46 };
const px = (p) => [C.x + p[0] * C.s, C.y - p[1] * C.s];
const dot = (a, b) => a[0] * b[0] + a[1] * b[1];

function cloud(sep, noise) {
  const r = rng(12);
  const pts = [];
  for (let i = 0; i < 80; i++) {
    const fr = i % 2 === 0;
    const along = (fr ? 1 : -1) * (sep / 2) + r.normal(0, noise);
    const across = r.normal(0, 1.3);
    pts.push({ fr, p: [U[0] * along + V[0] * across, U[1] * along + V[1] * across] });
  }
  return pts;
}

function steerFrames(params) {
  const sep = Number(params.sep) / 10;
  const noise = Number(params.noise) / 10;
  const push = Number(params.steer) || 0;
  const pts = cloud(sep, noise);
  const mean = (fr) => {
    const g = pts.filter((q) => q.fr === fr);
    return [g.reduce((s, q) => s + q.p[0], 0) / g.length, g.reduce((s, q) => s + q.p[1], 0) / g.length];
  };
  const mF = mean(true);
  const mE = mean(false);
  const diff = [mF[0] - mE[0], mF[1] - mE[1]];
  const len = Math.hypot(...diff) || 1;
  const dir = [diff[0] / len, diff[1] / len];
  const thr = (dot(mF, dir) + dot(mE, dir)) / 2;
  const acc = pts.filter((q) => (dot(q.p, dir) > thr) === q.fr).length / pts.length;
  const cos = dot(dir, U);
  // the English activation closest to the English average: a typical one
  const sel = pts.reduce((best, q, i) => (!q.fr && Math.abs(dot(q.p, dir) - dot(mE, dir)) < Math.abs(dot(pts[best].p, dir) - dot(mE, dir)) ? i : best), 1);
  const steered = [pts[sel].p[0] + push * dir[0], pts[sel].p[1] + push * dir[1]];
  const reading = dot(steered, dir) - thr;
  const S = { x: 450, w: 250, y: 300 };
  const strip = (v) => S.x + S.w / 2 + Math.max(-1, Math.min(1, (v - thr) / 4)) * (S.w / 2);

  const draw = ({ stage }) => {
    const out = [];
    pts.forEach((q, i) => {
      const at = i === sel && stage >= 4 ? steered : q.p;
      const [x, y] = px(at);
      const flipped = i === sel && stage >= 4 && reading > 0;
      out.push({ k: "dot", id: `p${i}`, x, y, r: i === sel && stage >= 4 ? 7 : 4, state: i === sel && stage >= 4 ? "active" : q.fr ? "done" : "compare" });
      if (i === sel && stage >= 4) out.push({ k: "text", id: "sel-t", x: x + 10, y: y - 12, text: flipped ? "now reads as French" : "an English activation", size: 11, anchor: "start", state: "active" });
    });
    if (stage >= 1) {
      out.push({ k: "dot", id: "mF", x: px(mF)[0], y: px(mF)[1], r: 9, shape: "cross", state: "done" });
      out.push({ k: "dot", id: "mE", x: px(mE)[0], y: px(mE)[1], r: 9, shape: "cross", state: "compare" });
    }
    if (stage >= 2) {
      const a = px([dir[0] * -3.6, dir[1] * -3.6]);
      const b = px([dir[0] * 3.6, dir[1] * 3.6]);
      out.push({ k: "path", id: "axis", points: [a, b], dashed: true, state: "path" });
      out.push({ k: "edge", id: "diff", x1: px(mE)[0], y1: px(mE)[1], x2: px(mF)[0], y2: px(mF)[1], arrow: true, state: "path" });
      out.push({ k: "text", id: "dir-t", x: b[0] + 4, y: b[1] - 10, text: "French direction", size: 11, state: "path", anchor: "start" });
    }
    if (stage >= 3) {
      out.push({ k: "text", id: "strip-t", x: S.x, y: S.y - 70, text: "each reading: position along the direction", size: 11, anchor: "start", variant: "muted" });
      out.push({ k: "path", id: "strip", points: [[S.x, S.y], [S.x + S.w, S.y]], state: "muted" });
      out.push({ k: "path", id: "thr", points: [[strip(thr), S.y - 50], [strip(thr), S.y + 14]], state: "active", width: 2 });
      out.push({ k: "text", id: "thr-t", x: strip(thr), y: S.y + 28, text: "threshold", size: 11, variant: "muted" });
      out.push({ k: "text", id: "en-t", x: S.x, y: S.y + 28, text: "English", size: 11, anchor: "start", state: "compare" });
      out.push({ k: "text", id: "fr-t", x: S.x + S.w, y: S.y + 28, text: "French", size: 11, anchor: "end", state: "done" });
      pts.forEach((q, i) => {
        const v = i === sel && stage >= 4 ? dot(steered, dir) : dot(q.p, dir);
        out.push({ k: "dot", id: `s${i}`, x: strip(v), y: S.y - 8 - (i % 8) * 5, r: i === sel && stage >= 4 ? 6 : 3, state: i === sel && stage >= 4 ? "active" : q.fr ? "done" : "compare" });
      });
    }
    return out;
  };
  const rec = new Recorder(draw);
  const panels = [
    { label: "probe accuracy", value: `${Math.round(acc * 100)}%` },
    { label: "found vs hidden direction", value: `cosine ${cos.toFixed(2)}` },
    { label: "selected point's reading", value: `${reading >= 0 ? "+" : ""}${reading.toFixed(2)} (${reading > 0 ? "French" : "English"})` },
  ];
  rec.snap("Two numbers from a model's activations for 80 prompts, English (rose) and French (teal). The groups overlap along most directions.", { stage: 0, line: 1, code: "steer", panels });
  rec.snap("Average each group: the two crosses.", { stage: 1, line: 1, code: "steer", panels });
  rec.snap(`Their difference is a direction (the arrow). It matches the direction hidden in the data with cosine ${cos.toFixed(2)}.`, { stage: 2, line: 2, code: "steer", panels });
  rec.snap(`Reading: project every activation onto the direction. With the threshold halfway between the groups, this one direction classifies ${Math.round(acc * 100)}% correctly${acc < 0.75 ? ": the groups are too close to tell apart" : ""}. That is a probe.`, { stage: 3, line: 3, code: "steer", panels });
  rec.snap(push === 0
    ? "Steering: drag the slider to add the direction to one English activation (amber)."
    : `Steering: ${push} × the direction added to one activation. Its reading is now ${reading >= 0 ? "+" : ""}${reading.toFixed(2)}${reading > 0 ? ", across the threshold: it reads as French" : ", still English"}. No other point moved.${reading > 0 ? " In a real model the next layers then behave as if the text were French." : ""}`, { stage: 4, line: 4, code: "steer", panels });
  return rec.frames;
}

// ---- superposition -------------------------------------------------------------
function directions(n) {
  return Array.from({ length: n }, (_, k) => {
    const a = n === 2 ? (k * Math.PI) / 2 : (2 * Math.PI * k) / n + 0.3;
    return [Math.cos(a), Math.sin(a)];
  });
}
function parseActive(text, n) {
  const ids = String(text || "").split(/[\s,]+/).filter(Boolean).map(Number);
  if (ids.some((v) => !Number.isInteger(v) || v < 1 || v > n)) throw inputError(`List feature numbers from 1 to ${n}, such as "1, 3".`);
  return [...new Set(ids)].sort((a, b) => a - b);
}

function superFrames(params) {
  const n = Math.max(2, Math.min(8, Math.round(Number(params.count) || 5)));
  const active = parseActive(params.active, n);
  const D = directions(n);
  const h = D.reduce((acc, d, k) => (active.includes(k + 1) ? [acc[0] + d[0], acc[1] + d[1]] : acc), [0, 0]);
  const read = D.map((d) => Math.max(0, dot(d, h))); // ReLU read-out, as in toy models of superposition
  let worst = 0;
  for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) worst = Math.max(worst, dot(D[a], D[b]));
  const ghost = Math.max(0, ...read.filter((_, k) => !active.includes(k + 1)).map(Math.abs));
  const O = { x: 190, y: 200, r: 120 };
  const out = [];
  out.push({ k: "path", id: "circle", points: Array.from({ length: 61 }, (_, i) => [O.x + O.r * Math.cos((i / 60) * 2 * Math.PI), O.y + O.r * Math.sin((i / 60) * 2 * Math.PI)]), state: "muted" });
  D.forEach((d, k) => {
    const on = active.includes(k + 1);
    const x2 = O.x + d[0] * O.r;
    const y2 = O.y - d[1] * O.r;
    out.push({ k: "edge", id: `f${k}`, x1: O.x, y1: O.y, x2, y2, arrow: true, state: on ? "active" : "muted" });
    out.push({ k: "node", id: `fl${k}`, shape: "circle", x: O.x + d[0] * (O.r + 22), y: O.y - d[1] * (O.r + 22), r: 12, label: String(k + 1), state: on ? "active" : null });
  });
  if (active.length) out.push({ k: "edge", id: "h", x1: O.x, y1: O.y, x2: O.x + h[0] * O.r, y2: O.y - h[1] * O.r, arrow: true, dashed: true, state: "path" });
  out.push({ k: "text", id: "plane-t", x: O.x, y: 378, text: `${n} features squeezed into 2 dimensions (click a number to toggle it)`, size: 11, variant: "muted" });
  // read-outs
  const B = { x: 420, y: 220, w: 280, h: 110 };
  const bw = B.w / n;
  out.push({ k: "text", id: "bars-t", x: B.x, y: 60, text: "read-out of each feature: ReLU(activation · its direction)", size: 11, anchor: "start", variant: "muted" });
  out.push({ k: "path", id: "base", points: [[B.x, B.y], [B.x + B.w, B.y]], state: "muted" });
  read.forEach((v, k) => {
    const on = active.includes(k + 1);
    const hgt = Math.max(1, Math.abs(v) * B.h * 0.5);
    out.push({ k: "box", id: `b${k}`, x: B.x + k * bw + 4, y: v >= 0 ? B.y - hgt : B.y, w: bw - 8, h: hgt, state: on ? "active" : Math.abs(v) > 0.3 ? "warn" : "muted" });
    out.push({ k: "text", id: `bl${k}`, x: B.x + k * bw + bw / 2, y: B.y + 70, text: String(k + 1), size: 12 });
    out.push({ k: "text", id: `bv${k}`, x: B.x + k * bw + bw / 2, y: B.y + 86, text: v.toFixed(2), size: 10, variant: "mono" });
  });
  const rec = new Recorder(() => out);
  let cap;
  if (!active.length) cap = "No feature is active: the activation is zero and every read-out is zero. Click a feature number to switch it on.";
  else if (n === 2) cap = "Two features in two dimensions fit at right angles: each read-out is clean, with no interference.";
  else if (active.length === 1) cap = `Feature ${active[0]} alone. Its own read-out is 1; its nearest neighbours read ${ghost.toFixed(2)}, ghosts caused by sharing the space. (The ReLU drops negative overlaps.) Models tolerate this because few features are active at once.`;
  else {
    const on = read.filter((_, k) => active.includes(k + 1));
    const lo = Math.min(...on);
    const muddled = ghost >= lo * 0.6;
    cap = `${active.length} features at once. The activation is their sum: active features read ${lo.toFixed(2) === Math.max(...on).toFixed(2) ? lo.toFixed(2) : `${lo.toFixed(2)} to ${Math.max(...on).toFixed(2)}`}, and features that are off read up to ${ghost.toFixed(2)}.${muddled ? " You can no longer tell which features are really on." : ""} This is why single neurons look like noise, and why sparse autoencoders are needed to pull features apart.`;
  }
  rec.snap(cap, { line: 3, code: "super", panels: [
    { label: "features in 2 dimensions", value: String(n) },
    { label: "worst overlap between two", value: worst.toFixed(2) },
    { label: "largest ghost read-out", value: active.length ? ghost.toFixed(2) : "0" },
  ] });
  return rec.frames;
}

export default {
  title: "Concepts as directions",
  size: [720, 400],
  layout: "wide",
  clickable: true,
  legend: [["done", "French"], ["compare", "English"], ["path", "direction / activation"], ["active", "selected"]],
  code: {
    steer: ["label activations", "dir = mean(Fr) − mean(En)", "reading = act · dir", "steer: act += k · dir"],
    super: ["features > dimensions", "act = Σ active directions", "read = ReLU(act · direction)"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "steer", options: [{ value: "steer", label: "Find and steer" }, { value: "super", label: "Superposition" }] },
    { name: "sep", label: "Class separation", type: "range", min: 0, max: 40, step: 2, value: 24, live: true, when: { mode: "steer" }, format: (v) => (v / 10).toFixed(1) },
    { name: "noise", label: "Noise", type: "range", min: 2, max: 16, step: 1, value: 6, live: true, when: { mode: "steer" }, format: (v) => (v / 10).toFixed(1) },
    { name: "steer", label: "Steer the amber point", type: "range", min: 0, max: 6, step: 0.5, value: 0, live: true, when: { mode: "steer" } },
    { name: "count", label: "Features", type: "range", min: 2, max: 8, step: 1, value: 5, live: true, when: { mode: "super" } },
    { name: "active", label: "Active features", type: "text", value: "1", size: 10, when: { mode: "super" } },
  ],
  actions: [{ id: "run", label: "Run" }],
  setup(params) {
    return { state: null, frames: params.mode === "super" ? superFrames(params) : steerFrames(params) };
  },
  act(id, state, params, opts) {
    if (id !== "click" || params.mode !== "super") return null;
    const m = /^fl?(\d+)$/.exec(opts.target || "");
    if (!m) return null;
    const k = Number(m[1]) + 1;
    const n = Math.max(2, Math.min(8, Math.round(Number(params.count) || 5)));
    const cur = parseActive(params.active, n);
    const next = cur.includes(k) ? cur.filter((v) => v !== k) : [...cur, k].sort((a, b) => a - b);
    const f = superFrames({ ...params, active: next.join(", ") });
    f.set = { active: next.join(", ") };
    return f;
  },
};
