// Reverse diffusion on eight clusters, with the exact best guess in place of a
// trained network. The schedule and the ring are those of the page's program.
import { Recorder, plot, rng } from "./engine.js";
import { fmt, label, num } from "./ml-common.js";
import { bestGuess, nearest, noiseCloud, ringOf } from "./mixture-core.js";

const STEPS = 200;
const kept = [];
for (let i = 0, k = 1; i < STEPS; i++) {
  k *= 1 - (1e-4 + ((0.05 - 1e-4) * i) / (STEPS - 1));
  kept.push(k);
}
const CENTRES = ringOf(8, 2, [3, 0]);
const SPREAD = 0.1;
const DOTS = 60;

export default {
  title: "From noise to a picture, one step at a time",
  size: [760, 420],
  layout: "wide",
  legend: [["compare", "samples"], ["muted", "current guess of the clean picture"], ["done", "real clusters"]],
  fields: [
    { name: "steps", label: "Steps", type: "range", min: 1, max: 50, step: 1, value: 20, live: true },
    { name: "fresh", label: "Fresh noise", type: "select", value: "on", options: [{ value: "on", label: "On" }, { value: "off", label: "Off" }] },
    { name: "seed", label: "Seed", type: "number", value: 1, size: 4 },
  ],
  setup(params) {
    const steps = Math.round(num(params.steps, 20, 1, 50));
    const seed = Math.round(num(params.seed, 1));
    const fresh = params.fresh !== "off";
    const r = rng(seed + 100);
    let xs = noiseCloud(DOTS, seed);
    const stops = Array.from({ length: steps }, (_, i) => (steps === 1 ? STEPS - 1 : Math.round((STEPS - 1) * (1 - i / (steps - 1)))));
    const P = plot({ id: "p", x: 60, y: 20, w: 640, h: 350, xDomain: [-3.2, 6.4], yDomain: [-2.625, 2.625], xTicks: [], yTicks: [] });
    const at = ([x, y]) => [P.sx(x), P.sy(y)];
    let guess = null;
    let left = 1;
    const trails = xs.map((p) => [at(p)]);
    const rec = new Recorder(() => {
      const out = [];
      CENTRES.forEach((c, i) => out.push({ k: "node", id: `c${i}`, shape: "circle", x: at(c)[0], y: at(c)[1], r: 17, state: "done", opacity: 0.35 }));
      xs.forEach((p, i) => {
        if (i < 6) out.push({ k: "path", id: `tr${i}`, points: trails[i].slice(), state: "path", width: 1, opacity: 0.6 });
        if (guess) out.push({ k: "edge", id: `g${i}`, x1: at(p)[0], y1: at(p)[1], x2: at(guess[i])[0], y2: at(guess[i])[1], state: "muted", opacity: 0.5 });
        out.push({ k: "dot", id: `d${i}`, x: at(p)[0], y: at(p)[1], r: 4.5, state: "compare" });
      });
      out.push(label("n", 60, 396, "noise left", { anchor: "start", size: 12, variant: "muted" }));
      out.push({ k: "box", id: "nb", x: 130, y: 389, w: 300, h: 12, variant: "outline" }, { k: "box", id: "nf", x: 130, y: 389, w: 300 * left, h: 12, state: "active" });
      return out;
    });
    const hit = () => xs.map((p) => nearest(p, CENTRES)).filter(([, d]) => d < 0.35);
    const panels = (i) => [{ label: "step", value: `${i} of ${steps}` }, { label: "inside a cluster", value: `${Math.round((100 * hit().length) / DOTS)}%` }];
    rec.snap(`${DOTS} samples of pure noise. Each has to end in one of the eight clusters, and nothing yet says which.`, { panels: panels(0) });
    for (let i = 0; i < steps; i++) {
      const a = Math.sqrt(kept[stops[i]]);
      const b = Math.sqrt(1 - kept[stops[i]]);
      guess = xs.map((p) => bestGuess(p, CENTRES, SPREAD, a, b));
      const noise = xs.map((p, j) => [(p[0] - a * guess[j][0]) / b, (p[1] - a * guess[j][1]) / b]);
      if (i === 0 && steps > 1) {
        left = b;
        rec.snap("The first guesses. From pure noise every cluster is possible, so the best guess is their average: the empty middle.", { panels: panels(0) });
      }
      if (i + 1 === steps) xs = guess;
      else {
        const next = kept[stops[i + 1]];
        const jit = fresh ? Math.sqrt(((1 - next) / (1 - kept[stops[i]])) * (1 - kept[stops[i]] / next)) : 0;
        const hold = Math.sqrt(Math.max(0, 1 - next - jit * jit));
        xs = guess.map((g, j) => [0, 1].map((k) => Math.sqrt(next) * g[k] + hold * noise[j][k] + jit * r.normal()));
        left = Math.sqrt(1 - next);
      }
      xs.forEach((p, j) => trails[j].push(at(p)));
      const last = i + 1 === steps;
      if (last) {
        guess = null;
        left = 0;
      }
      const n = hit().length;
      rec.snap(
        !last
          ? i < steps / 3 ? "Move a little way towards the guess, then guess again from the new place." : "The dots now lean towards different clusters, so the guesses have split up. The choice is being made."
          : steps === 1 ? "Every sample went to the first guess, the average of all pictures. No real picture is there." : n > DOTS * 0.9 ? `${n === DOTS ? "Every" : "Nearly every"} sample chose a cluster. Which one depended on its starting noise ${fresh ? "and on the fresh noise along the way" : "alone"}.` : "Too few steps: many samples were still undecided when the walk ended.",
        { panels: panels(i + 1) },
      );
    }
    return { frames: rec.frames };
  },
};
