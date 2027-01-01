// Unsupervised learning, two ways. k-means alternates "assign each point
// to its nearest centre" and "move each centre to the mean of its points".
// PCA turns a line through the cloud's mean until the projections spread
// out the most, then keeps one number per point.
import { Recorder, plot, rng } from "./engine.js";
import { fmt, mean, num } from "./ml-common.js";

const AREA = { x: 30, y: 16, size: 280 };
const COLORS = ["active", "done", "compare", "path", "new", "warn"];
let seedNo = 0;

function dataset(name) {
  const r = rng(4);
  const pts = [];
  if (name === "moons") {
    for (let i = 0; i < 40; i++) {
      const a = Math.PI * (i / 39);
      pts.push([-1.2 + 2.6 * Math.cos(a) + r.normal(0, 0.22), -0.7 + 2.6 * Math.sin(a) + r.normal(0, 0.22)]);
      pts.push([1.2 - 2.6 * Math.cos(a) + r.normal(0, 0.22), 0.7 - 2.6 * Math.sin(a) + r.normal(0, 0.22)]);
    }
  } else if (name === "unequal") {
    for (let i = 0; i < 70; i++) pts.push([-1.3 + r.normal(0, 1.1), r.normal(0, 1.1)]);
    for (let i = 0; i < 12; i++) pts.push([2.4 + r.normal(0, 0.25), 2.2 + r.normal(0, 0.25)]);
    for (let i = 0; i < 12; i++) pts.push([2.6 + r.normal(0, 0.25), -2.1 + r.normal(0, 0.25)]);
  } else {
    for (const [cx, cy] of [[-2, -1.4], [0.2, 2], [2.3, -1.2]]) for (let i = 0; i < 30; i++) pts.push([cx + r.normal(0, 0.6), cy + r.normal(0, 0.6)]);
  }
  return pts.map(([a, b]) => [Math.max(-3.9, Math.min(3.9, a)), Math.max(-3.9, Math.min(3.9, b))]);
}

const d2 = (p, q) => (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2;
const sx = (v) => AREA.x + ((v + 4) / 8) * AREA.size;
const sy = (v) => AREA.y + AREA.size - ((v + 4) / 8) * AREA.size;

function kmeansFrames(params) {
  const pts = dataset(params.data);
  const k = num(params.k, 3, 2, 6);
  const r = rng(79 + seedNo); // the first poor answer on Three blobs comes at the third press
  let centres = r.shuffle(pts).slice(0, k).map((p) => p.slice());
  let assign = pts.map(() => -1);
  const inertia = () => pts.reduce((s, p, i) => s + (assign[i] >= 0 ? d2(p, centres[assign[i]]) : 0), 0);
  const draw = ({ cs, as, lines }) => {
    const out = [];
    out.push({ k: "box", id: "frame", x: AREA.x, y: AREA.y, w: AREA.size, h: AREA.size, state: "ghost" });
    if (lines) pts.forEach((p, i) => out.push({ k: "path", id: `ln${i}`, points: [[sx(p[0]), sy(p[1])], [sx(cs[as[i]][0]), sy(cs[as[i]][1])]], state: COLORS[as[i]], width: 1 }));
    pts.forEach((p, i) => out.push({ k: "dot", id: `p${i}`, x: sx(p[0]), y: sy(p[1]), r: 4, state: as[i] >= 0 ? COLORS[as[i]] : "muted" }));
    cs.forEach((c, j) => out.push({ k: "dot", id: `c${j}`, x: sx(c[0]), y: sy(c[1]), r: 11, shape: "cross", state: COLORS[j] }));
    return out;
  };
  const rec = new Recorder(draw);
  const snap = (cap, line, lines, iter) => rec.snap(cap, { cs: centres.map((c) => c.slice()), as: assign.slice(), lines, code: "kmeans", line, panels: [{ label: "iteration", value: iter }, { label: "total squared distance", value: assign[0] >= 0 ? fmt(inertia(), 1) : "–" }, { label: "clusters", value: k }] });
  snap(`${pts.length} unlabelled points. Start with ${k} centres placed on randomly chosen points.`, 1, false, 0);
  for (let it = 1; it <= 20; it++) {
    const next = pts.map((p) => {
      let best = 0;
      centres.forEach((c, j) => { if (d2(p, c) < d2(p, centres[best])) best = j; });
      return best;
    });
    const changed = next.filter((a, i) => a !== assign[i]).length;
    assign = next;
    if (changed === 0) {
      snap(`Iteration ${it}: no point changed centre, so the centres will not move either. k-means has converged. Total squared distance ${fmt(inertia(), 1)}.`, 3, false, it);
      break;
    }
    snap(`Iteration ${it}, assign: every point joins its nearest centre (${changed} changed).`, 3, true, it);
    centres = centres.map((c, j) => {
      const mine = pts.filter((_, i) => assign[i] === j);
      return mine.length ? [mean(mine.map((p) => p[0])), mean(mine.map((p) => p[1]))] : c;
    });
    snap(`Iteration ${it}, move: every centre moves to the average of its points. Total squared distance ${fmt(inertia(), 1)}.`, 4, false, it);
  }
  const last = rec.frames[rec.frames.length - 1];
  if (params.data === "moons") last.caption += " But look at the result: k-means cuts across both moons, because it can only draw straight borders halfway between centres. It assumes round, similar-sized blobs.";
  else if (params.data === "unequal") last.caption += " The big spread-out cluster has been cut: a border lies halfway between two centres, however far each cluster spreads. k-means prefers clusters of similar size and spread.";
  else if (k === 3 && inertia() > 100) last.caption += " A poor answer: one centre covers two blobs and the other two share one. From here the loop cannot get out, but another start ends at 61.3.";
  else if (k === 3) last.caption += " Press Re-seed centres a few times: some starts end in a worse answer, which is why you run k-means several times and keep the best.";
  return rec.frames;
}

function pcaFrames(params) {
  const stretch = num(params.stretch, 3, 1, 6);
  const r = rng(12);
  const tilt = (30 * Math.PI) / 180;
  const raw = Array.from({ length: 60 }, () => {
    const u = r.normal(0, 0.85 * Math.sqrt(stretch));
    const v = r.normal(0, 0.85 / Math.sqrt(stretch));
    return [u * Math.cos(tilt) - v * Math.sin(tilt) + 0.3, u * Math.sin(tilt) + v * Math.cos(tilt) + 0.2].map((t) => Math.max(-3.9, Math.min(3.9, t)));
  });
  const m = [mean(raw.map((p) => p[0])), mean(raw.map((p) => p[1]))];
  const c = raw.map(([a, b]) => [a - m[0], b - m[1]]);
  const varAt = (th) => mean(c.map(([a, b]) => (a * Math.cos(th) + b * Math.sin(th)) ** 2));
  const total = mean(c.map(([a, b]) => a * a + b * b));
  // The best direction exactly: the top eigenvector of the 2×2 covariance.
  const sxx = mean(c.map((p) => p[0] ** 2));
  const syy = mean(c.map((p) => p[1] ** 2));
  const sxy = mean(c.map((p) => p[0] * p[1]));
  let best = 0.5 * Math.atan2(2 * sxy, sxx - syy);
  if (best < 0) best += Math.PI;
  const V = plot({ id: "va", x: 380, y: 26, w: 230, h: 120, xDomain: [0, 180], yDomain: [0, total], xLabel: "angle of the line (degrees)", yLabel: "variance along the line", xTicks: [0, 45, 90, 135, 180], yTicks: [] });
  const curve = [];
  for (let d = 0; d <= 180; d += 5) curve.push([V.sx(d), V.sy(varAt((d * Math.PI) / 180))]);
  const draw = ({ th, mean: showMean, feet, drops, strip }) => {
    const out = [];
    out.push({ k: "box", id: "frame", x: AREA.x, y: AREA.y, w: AREA.size, h: AREA.size, state: "ghost" });
    out.push(...V.prims);
    out.push({ k: "path", id: "vcurve", points: curve, state: "muted" });
    if (th != null) {
      const deg = (th * 180) / Math.PI;
      out.push({ k: "dot", id: "vmark", x: V.sx(deg), y: V.sy(varAt(th)), r: 6, state: "active" });
      // Run the line to the edges of the box.
      const reach = (o, d) => (Math.abs(d) < 1e-9 ? Infinity : (3.95 - Math.sign(d) * o) / Math.abs(d));
      const L = Math.min(reach(m[0], Math.cos(th)), reach(m[1], Math.sin(th)), reach(-m[0], Math.cos(th)), reach(-m[1], Math.sin(th)));
      out.push({ k: "path", id: "axis", points: [[sx(m[0] - L * Math.cos(th)), sy(m[1] - L * Math.sin(th))], [sx(m[0] + L * Math.cos(th)), sy(m[1] + L * Math.sin(th))]], state: "path", width: 2.5 });
    }
    const proj = th == null ? null : c.map(([a, b]) => a * Math.cos(th) + b * Math.sin(th));
    raw.forEach((p, i) => {
      if (drops && proj) out.push({ k: "path", id: `dr${i}`, points: [[sx(p[0]), sy(p[1])], [sx(m[0] + proj[i] * Math.cos(th)), sy(m[1] + proj[i] * Math.sin(th))]], state: "muted", width: 1 });
      out.push({ k: "dot", id: `p${i}`, x: sx(p[0]), y: sy(p[1]), r: 4, state: "done" });
      if (feet && proj) out.push({ k: "dot", id: `f${i}`, x: sx(m[0] + proj[i] * Math.cos(th)), y: sy(m[1] + proj[i] * Math.sin(th)), r: 2.5, state: "active" });
    });
    if (showMean) out.push({ k: "dot", id: "mean", x: sx(m[0]), y: sy(m[1]), r: 8, shape: "cross", state: "compare" });
    if (strip && proj) {
      const S = { x: 380, y: 250, w: 230 };
      out.push({ k: "text", id: "st-t", x: S.x, y: S.y - 26, text: "each point as one number", anchor: "start", size: 13, state: "muted" });
      out.push({ k: "edge", id: "st-axis", x1: S.x, y1: S.y, x2: S.x + S.w, y2: S.y, state: "muted" });
      proj.forEach((v, i) => out.push({ k: "dot", id: `s${i}`, x: S.x + S.w / 2 + (v / 4) * (S.w / 2), y: S.y - 6, r: 3, state: "active" }));
    }
    return out;
  };
  const rec = new Recorder(draw);
  const panels = (th) => (th == null ? [{ label: "total variance", value: fmt(total, 2) }] : [{ label: "angle", value: `${Math.round((th * 180) / Math.PI)}°` }, { label: "variance along the line", value: fmt(varAt(th), 2) }, { label: "share of the total", value: `${Math.round((100 * varAt(th)) / total)}%` }]);
  rec.snap("Sixty points in two dimensions. PCA asks: if each point could keep only one number, which direction should that number measure?", { code: "pca", line: null, panels: panels(null) });
  rec.snap("First, find the mean (the cross) and measure everything from there.", { mean: true, code: "pca", line: 1, panels: panels(null) });
  for (let d = 0; d < 180; d += 15) {
    const th = (d * Math.PI) / 180;
    rec.snap(`A line at ${d}°. The small amber dots are where each point lands on it. Their spread, the variance, is ${fmt(varAt(th), 2)}.`, { th, mean: true, feet: true, code: "pca", line: 2, panels: panels(th) });
  }
  rec.snap(`The widest spread is at ${Math.round((best * 180) / Math.PI)}°: this is the first principal component. It keeps ${Math.round((100 * varAt(best)) / total)}% of the total variance.`, { th: best, mean: true, feet: true, code: "pca", line: 3, panels: panels(best) });
  rec.snap("Drop each point straight onto the line. The distance it moves is what gets thrown away.", { th: best, mean: true, feet: true, drops: true, code: "pca", line: 4, panels: panels(best) });
  const share = varAt(best) / total;
  rec.snap(share > 0.6
    ? `Each point is now one number, its position along the line (right). Two numbers became one and ${Math.round(share * 100)}% of the spread survived.`
    : `Each point is now one number, but only ${Math.round(share * 100)}% of the spread survived. The cloud is nearly round, so no direction is special and PCA has little to find.`, { th: best, mean: true, feet: true, drops: true, strip: true, code: "pca", line: 4, panels: panels(best) });
  return rec.frames;
}

export default {
  title: "k-means and PCA",
  size: [640, 320],
  layout: "wide",
  legend: [["active", "cluster or projection"], ["done", "point"], ["path", "line"]],
  code: {
    kmeans: ["pick k points as starting centres", "repeat until nothing changes:", "  assign each point to its nearest centre", "  move each centre to the mean of its points"],
    pca: ["subtract the mean", "for each direction: variance of the projections", "keep the direction with the most variance", "project: each point becomes one number"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "kmeans", options: [{ value: "kmeans", label: "k-means" }, { value: "pca", label: "PCA" }] },
    { name: "data", label: "Data", type: "select", value: "blobs", when: { mode: "kmeans" }, options: [{ value: "blobs", label: "Three blobs" }, { value: "unequal", label: "Unequal sizes" }, { value: "moons", label: "Two moons" }] },
    { name: "k", label: "k", type: "range", min: 2, max: 6, step: 1, value: 3, when: { mode: "kmeans" } },
    { name: "stretch", label: "how elongated", type: "range", min: 1, max: 6, step: 0.5, value: 3, when: { mode: "pca" } },
  ],
  actions: [{ id: "reseed", label: "Re-seed centres", when: { mode: "kmeans" } }],
  setup(params) {
    return { state: null, frames: params.mode === "pca" ? pcaFrames(params) : kmeansFrames(params) };
  },
  act(id, state, params) {
    if (id !== "reseed") return null;
    seedNo += 1;
    return this.setup(params).frames;
  },
};
