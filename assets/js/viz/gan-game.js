// The GAN game, trained for real in the browser: a generator turns noise
// into the amber points, a discriminator shades the plane by how "real" it
// thinks each spot is, and the two take turns. Same networks, losses and
// optimiser as the program on the page (gan-core.js); seeded.
import { Recorder, rng } from "./engine.js";
import { forward, describe, newGame, playRound, pushes, verdicts, Z } from "./gan-core.js";

const AREA = { x: 12, y: 12, size: 396 };
const DOM = 3; // the square shows -3..3 on both axes
const GRID = 25;
const EVERY = 25; // training rounds per frame
const N_FAKE = 300;
const N_REAL = 200;
const N_ARROWS = 20;
const BARS = { x: 452, y: 70, w: 250, h: 170 };

const sx = (v) => AREA.x + ((Math.max(-DOM, Math.min(DOM, v)) + DOM) / (2 * DOM)) * AREA.size;
const sy = (v) => AREA.y + ((DOM - Math.max(-DOM, Math.min(DOM, v))) / (2 * DOM)) * AREA.size;
const pct = (v) => `${Math.round(v * 100)}%`;
const two = (v) => v.toFixed(2);

function settings(params) {
  const speed = Math.min(2, Math.max(0.1, Number(params.speed) || 1));
  const gSteps = Math.min(5, Math.max(1, Math.round(Number(params.gsteps) || 1)));
  const kind = ["eight", "two", "ring"].includes(params.data) ? params.data : "eight";
  const loss = params.loss === "log1m" ? "log1m" : "neglog";
  return { speed, gSteps, kind, loss, arrows: params.arrows === "on" };
}

// Fixed noise and fixed real samples, so the same points move from frame to frame.
function fixedInputs(game) {
  const r = rng(99);
  const noise = Float64Array.from({ length: N_FAKE * Z }, () => r.normal(0, 1));
  const real = new Float64Array(N_REAL * 2);
  for (let i = 0; i < N_REAL; i++) [real[2 * i], real[2 * i + 1]] = game.data.sample(r);
  const step = (2 * DOM) / GRID;
  const grid = new Float64Array(GRID * GRID * 2);
  for (let i = 0; i < GRID; i++) {
    for (let j = 0; j < GRID; j++) {
      grid[2 * (i * GRID + j)] = -DOM + (i + 0.5) * step;
      grid[2 * (i * GRID + j) + 1] = -DOM + (j + 0.5) * step;
    }
  }
  return { noise, real, grid };
}

function snapshot(game, inputs) {
  const fake = forward(game.G, inputs.noise, N_FAKE).at(-1);
  const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length;
  const push = pushes(game, fake.slice(0, 2 * N_ARROWS), N_ARROWS);
  return {
    round: game.round,
    fake,
    grid: verdicts(game, inputs.grid, GRID * GRID),
    vReal: mean(verdicts(game, inputs.real, N_REAL)),
    vFake: mean(verdicts(game, fake, N_FAKE)),
    stats: describe(game, fake),
    push,
  };
}

function caption(sn, set, first) {
  const { stats, round, vReal, vFake } = sn;
  const ring = set.kind === "ring";
  const unit = ring ? "arcs of the ring" : "clusters";
  const one = ring ? "arc" : "cluster";
  if (round === 0) {
    return `Round 0. The generator turns random noise into the amber points and has learned nothing yet. The background is the discriminator's verdict at each spot: teal for "real", rose for "generated". Each frame is ${EVERY} rounds of training.`;
  }
  if (stats.favShare >= 0.8 && stats.K > 2 && stats.spread < 0.6) {
    return `Round ${round}: ${pct(stats.favShare)} of the generated points are bunched together near ${one} ${stats.favourite}. This is mode collapse: the generator found one spot the discriminator rates as real and moved everything there. Watch it jump when the discriminator catches up.`;
  }
  if (stats.covered === stats.K && Math.abs(vReal - 0.5) < 0.06 && Math.abs(vFake - 0.5) < 0.06) {
    return `Round ${round}: the discriminator is close to guessing: verdict ${two(vReal)} on real points and ${two(vFake)} on generated ones. All ${stats.K} ${unit} are covered and the background near the data has faded to neutral.`;
  }
  if (set.loss === "log1m" && vFake < 0.2) {
    return `Round ${round}: the discriminator is sure the points are generated (verdict ${two(vFake)}). With the log(1 − D) loss, the generator's learning signal is that small too. Adam divides by its usual size, so the points still move. Points outside the picture are drawn on its edge.`;
  }
  const rest = stats.covered < stats.K
    ? ` Teal background over ${unit} with no amber points is where the discriminator's gradient will pull them next.`
    : "";
  return `Round ${round}: ${stats.covered} of ${stats.K} ${unit} covered, ${pct(stats.onShare)} of the generated points on one. Average verdict: ${two(vReal)} on real points, ${two(vFake)} on generated.${first ? " Each new frame is another 25 rounds." : rest}`;
}

function buildFrames(state, set) {
  const { inputs, snaps } = state;
  const cell = AREA.size / GRID;
  const modes = state.game.data.modes;
  const draw = ({ sn }) => {
    const out = [];
    for (let i = 0; i < GRID; i++) {
      for (let j = 0; j < GRID; j++) {
        const v = sn.grid[i * GRID + j];
        out.push({ k: "cell", id: `g${i}-${j}`, x: AREA.x + i * cell, y: AREA.y + AREA.size - (j + 1) * cell, w: cell, h: cell, value: (2 * v - 1) * 0.7, scale: "div" });
      }
    }
    modes.forEach(([mx, my], k) => {
      const a = Math.atan2(my, mx);
      out.push({ k: "text", id: `m${k}`, x: sx(2.6 * Math.cos(a)), y: sy(2.6 * Math.sin(a)) + 4, text: String(k), size: 12, variant: "muted" });
    });
    for (let i = 0; i < N_REAL; i++) out.push({ k: "dot", id: `r${i}`, x: sx(inputs.real[2 * i]), y: sy(inputs.real[2 * i + 1]), r: 2.6, state: "done" });
    for (let i = 0; i < N_FAKE; i++) out.push({ k: "dot", id: `f${i}`, x: sx(sn.fake[2 * i]), y: sy(sn.fake[2 * i + 1]), r: 2.6, state: "active" });
    if (set.arrows) {
      let top = 1e-12;
      for (let i = 0; i < N_ARROWS; i++) top = Math.max(top, Math.hypot(sn.push[2 * i], sn.push[2 * i + 1]));
      for (let i = 0; i < N_ARROWS; i++) {
        const [dx, dy] = [sn.push[2 * i], sn.push[2 * i + 1]];
        const len = Math.hypot(dx, dy);
        const px = 10 + 34 * (len / top);
        const [x1, y1] = [sx(sn.fake[2 * i]), sy(sn.fake[2 * i + 1])];
        const [ux, uy] = [dx / (len || 1), -dy / (len || 1)]; // screen y points down
        const [x2, y2] = [x1 + px * ux, y1 + px * uy];
        const head = (side) => [x2 - 6 * ux + side * 3.5 * uy, y2 - 6 * uy - side * 3.5 * ux];
        out.push({ k: "path", id: `a${i}`, points: [[x1, y1], [x2, y2]], state: "path", width: 2 });
        out.push({ k: "path", id: `ah${i}`, points: [head(1), [x2, y2], head(-1)], state: "path", width: 2 });
      }
    }
    // Where the generated points are, per cluster (or arc), against the real share.
    const K = modes.length;
    const top = K === 2 ? 1 : 0.35; // taller bars are clipped; their label gives the share
    const gap = K === 2 ? 40 : 8;
    const bw = (BARS.w - gap * (K - 1)) / K;
    out.push({ k: "text", id: "bars-title", x: BARS.x + BARS.w / 2, y: BARS.y - 30, text: `share of generated points on each ${set.kind === "ring" ? "arc" : "cluster"}`, size: 12 });
    sn.stats.onShares.forEach((v, k) => {
      const bh = (Math.min(v, top) / top) * BARS.h;
      const bx = BARS.x + k * (bw + gap);
      const state = sn.stats.favShare >= 0.8 && sn.stats.spread < 0.6 && k === sn.stats.favourite && K > 2 ? "warn" : sn.stats.coveredMask[k] ? "done" : "muted";
      out.push({ k: "box", id: `b${k}`, x: bx, y: BARS.y + BARS.h - bh, w: bw, h: bh, state });
      out.push({ k: "text", id: `bv${k}`, x: bx + bw / 2, y: BARS.y + BARS.h - bh - 8, text: pct(v), size: 10, variant: "mono" });
      out.push({ k: "text", id: `bl${k}`, x: bx + bw / 2, y: BARS.y + BARS.h + 14, text: String(k), size: 11, variant: "muted" });
    });
    const fair = BARS.y + BARS.h - (1 / K / top) * BARS.h;
    out.push({ k: "edge", id: "fair", x1: BARS.x - 4, y1: fair, x2: BARS.x + BARS.w + 4, y2: fair, dashed: true, state: "muted" });
    out.push({ k: "text", id: "fair-l", x: BARS.x + BARS.w / 2, y: BARS.y + BARS.h + 34, text: `dashed line: the real data's share, ${pct(1 / K)}`, size: 11, variant: "muted" });
    out.push({ k: "text", id: "key2", x: BARS.x + BARS.w / 2, y: BARS.y + BARS.h + 80, text: "background: the discriminator's verdict", size: 11 });
    out.push({ k: "text", id: "key3", x: BARS.x + BARS.w / 2, y: BARS.y + BARS.h + 98, text: "teal = \"real\", rose = \"generated\"", size: 11, variant: "muted" });
    if (set.arrows) out.push({ k: "text", id: "key4", x: BARS.x + BARS.w / 2, y: BARS.y + BARS.h + 120, text: "arrows: where the generator's step pushes 20 points", size: 11, variant: "muted" });
    return out;
  };
  const rec = new Recorder(draw);
  snaps.forEach((sn, n) => {
    const s = sn.stats;
    rec.snap(caption(sn, set, n === 1 && sn.round === EVERY), {
      sn,
      line: sn.round === 0 ? 1 : 8,
      panels: [
        { label: "round", value: sn.round },
        { label: set.kind === "ring" ? "arcs covered" : "clusters covered", value: `${s.covered} of ${s.K}` },
        { label: "generated points on the data", value: pct(s.onShare) },
        { label: "verdict on real", value: two(sn.vReal), state: "done" },
        { label: "verdict on generated", value: two(sn.vFake), state: "active" },
      ],
    });
  });
  return rec.frames;
}

// The heavier the round, the fewer rounds per press, so a press stays quick.
const chunkFor = (set) => (set.gSteps >= 3 ? 500 : 1000);

function train(state, set) {
  const { game, inputs } = state;
  state.snaps = [snapshot(game, inputs)];
  const end = game.round + chunkFor(set);
  while (game.round < end) {
    playRound(game);
    if (game.round % EVERY === 0) state.snaps.push(snapshot(game, inputs));
  }
}

export default {
  title: "Two networks playing the GAN game",
  size: [720, 420],
  layout: "wide",
  legend: [["done", "real data"], ["active", "generated"], ["path", "push on a generated point"]],
  code: ["repeat:", "  real = real samples", "  fake = G(noise)", "  step D: real→1, fake→0", "  repeat gen. steps:", "    fake = G(noise)", "    step G: D(fake)→1", "  every 25 rounds: show"],
  fields: [
    { name: "data", label: "Data", type: "select", value: "eight", options: [{ value: "eight", label: "Eight clusters" }, { value: "two", label: "Two clusters" }, { value: "ring", label: "A ring" }] },
    { name: "speed", label: "Discriminator speed", type: "range", min: 0.1, max: 2, step: 0.1, value: 1, format: (v) => `${Number(v).toFixed(1)}×` },
    { name: "gsteps", label: "Generator steps per round", type: "range", min: 1, max: 5, step: 1, value: 1 },
    { name: "loss", label: "Generator loss", type: "select", value: "neglog", options: [{ value: "neglog", label: "−log D(fake)" }, { value: "log1m", label: "log(1 − D(fake))" }] },
    { name: "arrows", label: "Arrows", type: "select", value: "off", keep: true, action: "arrows", options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
  ],
  actions: [{ id: "more", label: "Keep training" }],
  setup(params) {
    const set = settings(params);
    const game = newGame({ kind: set.kind, lrD: 1e-3 * set.speed, gSteps: set.gSteps, loss: set.loss, r: rng(2) });
    const state = { game, inputs: fixedInputs(game) };
    train(state, set);
    return { state, frames: buildFrames(state, set) };
  },
  act(id, state, params, opts) {
    const set = settings(params);
    if (id === "arrows") {
      const frames = buildFrames(state, set);
      frames.startAt = Math.min(opts.frame ?? 0, frames.length - 1);
      return frames;
    }
    if (id === "more") {
      train(state, set);
      return buildFrames(state, set);
    }
    return null;
  },
};
