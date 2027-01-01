// Two quantities together. A cloud of projects, each a pair of task
// durations. The correlation slider changes how the two move together
// without changing either one's own curve; the slice shows a conditional
// distribution; the last frame shows what the link does to a sum.
import { Recorder, plot, rng } from "./engine.js";
import { fmt, mean, num } from "./ml-common.js";
import { pct, sd } from "./mc-common.js";

const SHOWN = 500;
const ALL = 20000;
const LATE = 13.84; // the 90th percentile of one task

function sample(rho) {
  const r = rng(11);
  const xs = [];
  const ys = [];
  for (let i = 0; i < ALL; i++) {
    const z1 = r.normal();
    const z2 = r.normal();
    xs.push(10 + 3 * z1);
    ys.push(10 + 3 * (rho * z1 + Math.sqrt(1 - rho * rho) * z2));
  }
  return { xs, ys };
}

function build(params) {
  const rho = num(params.rho, 0.8, -0.9, 0.9);
  const at = num(params.at, 13, 5, 15);
  const { xs, ys } = sample(rho);
  const half = 0.75;
  const inSlice = (x) => Math.abs(x - at) < half;
  const sliceY = ys.filter((_, i) => inSlice(xs[i]));
  const bothLate = xs.filter((x, i) => x > LATE && ys[i] > LATE).length / ALL;
  const sum = xs.map((x, i) => x + ys[i]);
  const diff = xs.map((x, i) => x - ys[i]);
  const P = plot({ id: "p", x: 50, y: 24, w: 300, h: 300, xDomain: [0, 20], yDomain: [0, 20], xTicks: [0, 5, 10, 15, 20], yTicks: [0, 5, 10, 15, 20], xLabel: "task A, days", yLabel: "task B, days" });
  // Horizontal histograms of B, sharing the scatter's vertical axis.
  const BINS = 20;
  const hist = (vals) => {
    const c = Array(BINS).fill(0);
    vals.forEach((v) => {
      const k = Math.floor(v);
      if (k >= 0 && k < BINS) c[k]++;
    });
    return c.map((k) => k / Math.max(1, vals.length));
  };
  const hAll = hist(ys);
  const hSlice = hist(sliceY);
  const hx = 400;
  const scale = 190 / 0.32;
  const st = { phase: 0 };
  const rec = new Recorder(() => {
    const scene = [...P.prims];
    if (st.phase >= 2) scene.push({ k: "box", id: "band", x: P.sx(at - half), y: 24, w: P.sx(at + half) - P.sx(at - half), h: 300, state: "active", opacity: 0.35 });
    if (st.phase >= 3) {
      scene.push({ k: "edge", id: "late-x", x1: P.sx(LATE), y1: 24, x2: P.sx(LATE), y2: 324, dashed: true, state: "compare" });
      scene.push({ k: "edge", id: "late-y", x1: 50, y1: P.sy(LATE), x2: 350, y2: P.sy(LATE), dashed: true, state: "compare" });
    }
    for (let i = 0; i < SHOWN; i++) {
      const x = xs[i];
      const y = ys[i];
      if (x < 0 || x > 20 || y < 0 || y > 20) continue;
      let state = "path";
      if (st.phase === 2 && inSlice(x)) state = "active";
      if (st.phase >= 3) state = x > LATE && y > LATE ? "compare" : "muted";
      scene.push({ k: "dot", id: `d${i}`, x: P.sx(x), y: P.sy(y), r: 2.6, state, opacity: state === "muted" ? 0.5 : 0.85 });
    }
    scene.push({ k: "text", id: "ht", x: hx, y: 12, text: st.phase === 2 ? "B: all (grey), slice (amber)" : "task B on its own", size: 12, variant: "muted", anchor: "start" });
    scene.push({ k: "edge", id: "hax", x1: hx, y1: 24, x2: hx, y2: 324, state: "muted" });
    if (st.phase >= 1) {
      hAll.forEach((v, k) => {
        if (v > 0) scene.push({ k: "box", id: `ha${k}`, x: hx, y: P.sy(k + 1) + 1, w: Math.min(200, v * scale), h: P.sy(k) - P.sy(k + 1) - 2, state: st.phase === 2 ? "muted" : "path", opacity: st.phase === 2 ? 0.45 : 0.8 });
      });
    }
    if (st.phase === 2) {
      hSlice.forEach((v, k) => {
        if (v > 0) scene.push({ k: "box", id: `hs${k}`, x: hx, y: P.sy(k + 1) + 4, w: Math.min(200, v * scale), h: P.sy(k) - P.sy(k + 1) - 8, state: "active" });
      });
    }
    return scene;
  });
  const link = rho === 0 ? "no link" : `correlation ${fmt(rho, 1)}`;
  rec.snap(`Each dot is one project: how long task A took (across) and how long task B took (up). This cloud is the joint distribution, with ${link}. ${rho > 0.3 ? "The dots lean up to the right: when A runs long, B tends to as well." : rho < -0.3 ? "The dots lean down to the right: when A runs long, B tends to be short." : rho === 0 ? "The dots form a round blob: knowing A tells you nothing about B." : "The dots lean so little that it is hard to see: knowing A tells you only a little about B."}`, { line: 1 });
  st.phase = 1;
  rec.snap(`Ignore task A and pile every dot onto the vertical axis. That is task B's own curve, its marginal distribution: mean ${fmt(mean(ys), 1)} days, spread ${fmt(sd(ys), 1)}. Move the correlation slider and this curve does not change. The two separate curves cannot tell you how the tasks move together.`, { line: 2 });
  st.phase = 2;
  rec.snap(`Now keep only the projects where task A took about ${fmt(at, 1)} days, the amber band. Their B values, in amber on the right, are the conditional distribution of B given A: mean ${fmt(mean(sliceY), 1)} days, spread ${fmt(sd(sliceY), 1)}. ${rho === 0 ? "With no link it is the same as B's own curve wherever you slice." : Math.abs(rho) < 0.35 ? "With a link this weak it is almost B's own curve, and it moves only a little as you move the slice." : "It is narrower than B's own curve and it moves as you move the slice: knowing A tells you something about B."}`, {
    line: 3,
    panels: [{ label: `mean of B given A ≈ ${fmt(at, 1)}`, value: fmt(mean(sliceY), 2), state: "active" }, { label: "spread of B in the slice", value: fmt(sd(sliceY), 2), state: "active" }, { label: "spread of B overall", value: fmt(sd(ys), 2) }],
  });
  st.phase = 3;
  rec.snap(`Each task alone is late (beyond the dashed line) 10% of the time. Both are late together in ${pct(bothLate)} of projects, the rose dots. Independent tasks would give 10% × 10% = 1%. The link also sets the spread of the total: ${fmt(sd(sum), 2)} days for A + B, and ${fmt(sd(diff), 2)} for A − B.`, {
    line: 4,
    panels: [{ label: "both late", value: pct(bothLate), state: "compare" }, { label: "spread of A + B", value: fmt(sd(sum), 2) }, { label: "spread of A − B", value: fmt(sd(diff), 2) }, { label: "if independent", value: "4.24" }],
  });
  return rec.frames;
}

export default {
  title: "Two quantities together",
  size: [620, 372],
  layout: "wide",
  legend: [["path", "a project"], ["active", "the slice: A near a value"], ["compare", "both tasks late"]],
  code: ["joint: the whole cloud", "marginal: ignore one axis", "conditional: slice, then look", "var(A+B) = var A + var B + 2 cov"],
  fields: [
    { name: "rho", label: "correlation", type: "range", min: -0.9, max: 0.9, step: 0.1, value: 0.8, live: true },
    { name: "at", label: "slice: task A took", type: "range", min: 5, max: 15, step: 0.5, value: 13, live: true },
  ],
  runLabel: "Draw",
  setup(params) {
    return { state: null, frames: build(params) };
  },
};
