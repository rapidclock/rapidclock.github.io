// A single-server queue simulated event by event. The left plot follows the
// number of customers in the system over time; the right plot places the
// measured average wait on the theoretical curve of wait against utilisation.
import { plot, rng } from "./engine.js";
import { fmt, linspace } from "./ml-common.js";
import { big, curve, pct } from "./mc-common.js";

const MU = 10; // services per second
const WINDOW = 120; // seconds drawn
const LONG = 60000; // customers used for the measured average

function simulate(util, kind, seed) {
  const r = rng(seed);
  const expo = (rate) => -Math.log(1 - r.next()) / rate;
  const service = () => {
    const random = expo(MU); // drawn for both settings, so that they see the same arrivals
    return kind === "constant" ? 1 / MU : random;
  };
  const lam = util * MU;
  let t = 0;
  let freeAt = 0;
  let waitSum = 0;
  const arrivals = [];
  const departures = [];
  for (let i = 0; i < LONG; i++) {
    t += expo(lam);
    const start = Math.max(t, freeAt);
    waitSum += start - t;
    freeAt = start + service();
    if (t < WINDOW) {
      arrivals.push(t);
      departures.push(freeAt);
    }
  }
  // Number in the system over the drawn window, as a step path.
  const events = [...arrivals.map((x) => [x, 1]), ...departures.filter((x) => x < WINDOW).map((x) => [x, -1])].sort((a, b) => a[0] - b[0]);
  const path = [[0, 0]];
  let n = 0;
  let peak = 0;
  let area = 0;
  let last = 0;
  for (const [time, d] of events) {
    path.push([time, n]);
    area += n * (time - last);
    last = time;
    n += d;
    peak = Math.max(peak, n);
    path.push([time, n]);
  }
  path.push([WINDOW, n]);
  return { path, peak, meanWait: waitSum / LONG, served: arrivals.length };
}

const theory = (u, kind) => (kind === "constant" ? 0.5 : 1) * (u / (MU * (1 - u)));

function draw(state, upto) {
  const { sim, util, kind } = state;
  const top = Math.max(10, Math.ceil(sim.peak / 10) * 10);
  const L = plot({ id: "len", x: 52, y: 30, w: 320, h: 230, xDomain: [0, WINDOW], yDomain: [0, top], xTicks: [0, 30, 60, 90, 120], yTicks: [0, top / 2, top], xLabel: "seconds" });
  const scene = [...L.prims, { k: "text", id: "ll", x: 52, y: 16, text: "customers in the system", size: 11, variant: "muted", anchor: "start" }];
  const shown = sim.path.filter(([t]) => t <= upto);
  if (shown.length > 1) scene.push(curve("q", shown, L, "path", { width: 1.6 }));
  const yMax = Math.max(3, Math.ceil(Math.max(theory(util, kind), sim.meanWait)));
  const R = plot({ id: "th", x: 438, y: 30, w: 160, h: 230, xDomain: [0.3, 1], yDomain: [0, yMax], xTicks: [0.3, 0.65, 1], yTicks: yMax <= 5 ? [...Array(yMax + 1).keys()] : [0, yMax / 2, yMax], xLabel: "utilisation" });
  scene.push(...R.prims, { k: "text", id: "rl", x: 438, y: 16, text: "average wait, seconds", size: 11, variant: "muted", anchor: "start" });
  scene.push(curve("theory", linspace(0.3, 0.985, 80).map((u) => [u, Math.min(yMax, theory(u, kind))]), R, "compare", { width: 2 }));
  if (upto >= WINDOW) scene.push({ k: "dot", id: "meas", x: R.sx(util), y: R.sy(Math.min(yMax, sim.meanWait)), r: 6, state: "active" });
  scene.push({ k: "edge", id: "here", x1: R.sx(util), y1: 30, x2: R.sx(util), y2: 260, dashed: true, state: "muted" });
  return scene;
}

function panels(state, upto) {
  const { sim, util, kind } = state;
  const out = [
    { label: "arrivals per second", value: fmt(util * MU, 1) },
    { label: "server can finish per second", value: String(MU) },
    { label: "utilisation", value: pct(util, 0), state: util >= 0.9 ? "warn" : undefined },
  ];
  if (upto >= WINDOW) {
    out.push({ label: `average wait, ${big(LONG)} customers`, value: `${fmt(sim.meanWait, 3)} s`, state: "active" });
    out.push({ label: "formula", value: `${fmt(theory(util, kind), 3)} s`, state: "compare" });
  }
  return out;
}

export default {
  title: "A queue at one server",
  size: [620, 300],
  layout: "wide",
  legend: [["path", "customers in the system"], ["compare", "formula for the average wait"], ["active", "measured average wait"]],
  code: ["arrival = last + random gap", "start = max(arrival, free)", "wait = start − arrival", "free = start + service"],
  fields: [
    { name: "util", label: "Utilisation (arrival rate ÷ service rate)", type: "range", min: 0.3, max: 0.98, step: 0.01, value: 0.9, format: (v) => pct(Number(v), 0) },
    { name: "kind", label: "Service times", type: "select", value: "random", options: [{ value: "random", label: "Random (exponential)" }, { value: "constant", label: "Always exactly 0.1 s" }] },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  runLabel: "Run again",
  setup(params) {
    const util = Math.max(0.3, Math.min(0.98, Number(params.util) || 0.9));
    const kind = params.kind === "constant" ? "constant" : "random";
    const state = { util, kind, sim: simulate(util, kind, Number(params.seed) || 1) };
    const spare = pct(1 - util, 0);
    const frames = [10, 30, 60, WINDOW].map((upto, i) => ({
      scene: draw(state, upto),
      caption: [
        `The first 10 seconds. The server can finish ${MU} customers a second and ${fmt(util * MU, 1)} arrive, so it has ${spare} of its time to spare on average. The line steps up at each arrival and down at each departure.`,
        `Thirty seconds. Arrivals are random, so they sometimes come in clusters. A cluster builds a line, and the line only shrinks as fast as the spare capacity allows.`,
        `A minute. ${util >= 0.85 ? "With little spare capacity, each pile-up takes a long time to clear, and the next cluster often arrives before it has." : "With plenty of spare capacity, pile-ups clear quickly and the server is often idle."}`,
        `Two minutes, about ${big(state.sim.served)} customers. The highest the line reached was ${state.sim.peak}. On the right, the amber dot is the average wait over ${big(LONG)} customers at this setting. ${util >= 0.95 ? "This close to 100% even that many customers are too few: the dot can land far from the rose curve of queueing theory, and another seed moves it." : "It should sit near the rose curve from queueing theory. Move the slider towards 98% and watch where the dot goes."}`,
      ][i],
      line: [1, 2, 3, 4][i],
      panels: panels(state, upto),
    }));
    return { state, frames };
  },
};
