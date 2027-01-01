// A robot in a 40 m loop corridor with three doors, tracked by a particle
// filter. Each step plays three frames: move every particle, reweight by the
// door sensor's reading, resample if too few particles carry the weight. The
// curve is the exact belief from a fine grid, for comparison.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { curve, pct, big } from "./mc-common.js";

const LOOP = 40;
const DOORS = [4, 10, 25];
const MOVE = 1;
const NOISE = 0.25;
const CELLS = 400;
const loopGap = (a, b) => { const d = Math.abs(a - b); return Math.min(d, LOOP - d); };
const pDoor = (x) => 0.05 + 0.9 * Math.exp(-0.5 * (Math.min(...DOORS.map((d) => loopGap(x, d))) / 0.7) ** 2);
const lik = (saw, x) => (saw ? pDoor(x) : 1 - pDoor(x));
const wrap = (x) => ((x % LOOP) + LOOP) % LOOP;

function gridStep(belief, saw) {
  const width = LOOP / CELLS;
  const shift = Math.round(MOVE / width);
  const out = new Array(CELLS).fill(0);
  for (let o = -12; o <= 12; o++) {
    const k = Math.exp(-0.5 * ((o * width) / NOISE) ** 2);
    for (let i = 0; i < CELLS; i++) out[(i + shift + o + CELLS) % CELLS] += k * belief[i];
  }
  let total = 0;
  for (let i = 0; i < CELLS; i++) { out[i] *= lik(saw, (i + 0.5) * width); total += out[i]; }
  return out.map((v) => v / total);
}

function draw(state, phase) {
  const P = plot({ id: "b", x: 40, y: 150, w: 560, h: 120, xDomain: [0, LOOP], yDomain: [0, 1], xTicks: [0, 10, 20, 30, 40], yTicks: [], xLabel: "position along the corridor (m)" });
  const scene = [...P.prims];
  // Corridor strip, doors and robot.
  scene.push({ k: "box", id: "wall", x: 40, y: 34, w: 560, h: 16, state: "muted", opacity: 0.5 });
  DOORS.forEach((d, i) => scene.push({ k: "box", id: `door${i}`, x: P.sx(d) - 9, y: 28, w: 18, h: 28, state: "active" }, { k: "text", id: `dl${i}`, x: P.sx(d), y: 20, text: "door", size: 10.5, state: "active" }));
  scene.push({ k: "dot", id: "robot", x: P.sx(state.truth), y: 66, r: 7, state: "warn" }, { k: "text", id: "rl", x: P.sx(state.truth), y: 84, text: state.reading == null ? "robot" : state.reading ? "robot: “door”" : "robot: “wall”", size: 11, state: "warn" });
  // Particles: a band of dots, size by weight.
  const n = state.x.length;
  const stride = Math.max(1, Math.floor(n / 260));
  for (let i = 0; i < n; i += stride) {
    const r = Math.max(1.1, Math.min(7, 2.4 * Math.sqrt(state.w[i] * n)));
    scene.push({ k: "dot", id: `p${i}`, x: P.sx(state.x[i]), y: 104 + state.jit[i] * 30, r, state: phase === "weigh" ? "compare" : "path", opacity: 0.6 });
  }
  scene.push({ k: "text", id: "pl", x: 40, y: 98, text: "particles (size = weight)", size: 10.5, anchor: "start", state: "muted" });
  // Belief: weighted histogram of the particles and the exact curve.
  const bins = 80;
  const hist = new Array(bins).fill(0);
  for (let i = 0; i < n; i++) hist[Math.min(bins - 1, Math.floor((state.x[i] / LOOP) * bins))] += state.w[i];
  const exactTop = Math.max(...state.exact) * (CELLS / bins);
  const top = Math.max(0.05, ...hist, exactTop) * 1.1;
  const bw = 560 / bins;
  hist.forEach((h, i) => { if (h > 0) scene.push({ k: "box", id: `h${i}`, x: 40 + i * bw + 0.5, y: P.sy(h / top), w: bw - 1, h: P.sy(0) - P.sy(h / top), state: "done", opacity: 0.6 }); });
  scene.push(curve("exact", state.exact.map((v, i) => [((i + 0.5) * LOOP) / CELLS, (v * (CELLS / bins)) / top]), P, "path", { width: 1.8 }));
  let near = 0;
  for (let i = 0; i < n; i++) if (loopGap(state.x[i], state.truth) < 2) near += state.w[i];
  const ess = 1 / state.w.reduce((s, v) => s + v * v, 0);
  const panels = [
    { label: "step", value: String(state.t) },
    { label: "last reading", value: state.reading == null ? "none yet" : state.reading ? "door" : "wall", state: "warn" },
    { label: "particles carrying the weight (ESS)", value: `${big(ess)} of ${big(n)}`, state: ess < n / 2 ? "compare" : "done" },
    { label: "belief within 2 m of the robot", value: pct(near, 0), state: "path" },
  ];
  return { scene, panels, ess, near };
}

function systematic(w, r) {
  const n = w.length;
  const u = r.next();
  const idx = new Array(n);
  let acc = w[0];
  let j = 0;
  for (let i = 0; i < n; i++) {
    const point = (u + i) / n;
    while (acc < point && j < n - 1) { j++; acc += w[j]; }
    idx[i] = j;
  }
  return idx;
}

function advance(state, frames) {
  const n = state.x.length;
  state.t++;
  state.truth = wrap(state.truth + MOVE + NOISE * state.r.normal());
  for (let i = 0; i < n; i++) state.x[i] = wrap(state.x[i] + MOVE + NOISE * state.r.normal());
  if (frames) { state.reading = null; const v = draw(state, "move"); frames.push({ scene: v.scene, caption: `Step ${state.t}, predict. The robot drives about 1 m. Every particle is moved 1 m too, plus its own random error, because the filter does not know how far the robot really went. The cloud shifts right and spreads a little.`, line: 1, panels: v.panels }); }
  state.reading = state.r.next() < pDoor(state.truth);
  let total = 0;
  for (let i = 0; i < n; i++) { state.w[i] *= lik(state.reading, state.x[i]); total += state.w[i]; }
  for (let i = 0; i < n; i++) state.w[i] /= total;
  state.exact = gridStep(state.exact, state.reading);
  const v = draw(state, "weigh");
  if (frames) frames.push({ scene: v.scene, caption: `Update. The sensor says “${state.reading ? "door" : "wall"}”. Each particle's weight is multiplied by the probability of that reading at its own position: particles ${state.reading ? "near a door grow and the rest shrink" : "near a door shrink"}. ${fmt(v.ess, 0)} particles now carry the weight.`, line: 2, panels: v.panels });
  if (state.resample && v.ess < n / 2) {
    const idx = systematic(state.w, state.r);
    state.x = idx.map((i) => state.x[i]);
    state.w = new Array(n).fill(1 / n);
    if (frames) { const z = draw(state, "resample"); frames.push({ scene: z.scene, caption: "Resample. Fewer than half the particles mattered, so a new set is drawn from the old in proportion to weight. Heavy particles are copied several times, light ones vanish, and all weights are reset to equal. The copies will separate at the next move.", line: 3, panels: z.panels }); }
  } else if (frames) {
    const z = draw(state, "keep");
    frames.push({ scene: z.scene, caption: state.resample ? "No resampling this step: more than half the particles still carry useful weight, and resampling would only add noise." : "Resampling is switched off, so the weights keep multiplying. Watch the ESS fall step after step.", line: 4, panels: z.panels });
  }
}

export default {
  title: "Where is the robot?",
  size: [620, 318],
  layout: "wide",
  legend: [["warn", "robot (hidden from the filter)"], ["active", "doors"], ["path", "particles, exact belief"], ["done", "belief from the particles"]],
  code: ["move each particle + noise", "weight *= P(reading | particle)", "if ESS < N/2: resample", "else: keep the weights"],
  fields: [
    { name: "n", label: "Particles", type: "select", value: "400", options: [{ value: "20", label: "20" }, { value: "400", label: "400" }, { value: "3000", label: "3,000" }] },
    { name: "resample", label: "Resampling", type: "select", value: "yes", options: [{ value: "yes", label: "When ESS falls below half" }, { value: "no", label: "Never" }] },
    { name: "seed", label: "Seed", type: "number", value: 5 },
  ],
  actions: [{ id: "step", label: "Next step", primary: true }, { id: "ten", label: "Run 10 steps" }],
  runLabel: "Start over",
  setup(params) {
    const n = Number(params.n) || 400;
    const r = rng(Number(params.seed) || 5);
    const state = { r, t: 0, truth: 1, reading: null, resample: params.resample !== "no", x: Array.from({ length: n }, () => r.uniform(0, LOOP)), w: new Array(n).fill(1 / n), jit: Array.from({ length: n }, () => r.next()), exact: new Array(CELLS).fill(1 / CELLS) };
    const v = draw(state, "start");
    return { state, frames: [{ scene: v.scene, caption: "The corridor is a 40 m loop with three identical doors. The robot (red) knows the map but not where it is, so the particles, its guesses, start spread evenly. Its only sensor says “door” or “wall”, and is wrong 5% of the time.", line: 1, panels: v.panels }] };
  },
  act(id, state) {
    if (id === "step") { const frames = []; advance(state, frames); return frames; }
    if (id !== "ten") return null;
    for (let i = 0; i < 10; i++) advance(state, null);
    const v = draw(state, "keep");
    const note = v.near > 0.8 ? "The belief has collapsed onto the robot." : v.near < 0.2 ? "The belief is somewhere else: the filter has lost the robot, or the readings so far fit several places equally well." : "Only part of the belief is within 2 m of the robot. The rest fits the readings too: it lies in other places, or further out in the same cluster.";
    return [{ scene: v.scene, caption: `Ten more steps, to step ${state.t}. ${note} The line is the exact belief and the bars are the particles' estimate of it.`, line: 4, panels: v.panels }];
  },
};
