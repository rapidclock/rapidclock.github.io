import { Recorder, plot } from "./engine.js";
import { label } from "./ml-common.js";

// CPU measurements from station.py --scale, three initialisations per point.
const losses = {
  1: [[0.916, 0.821, 0.801], [0.779, 0.783, 0.800], [0.876, 0.822, 0.867], [1.090, 1.102, 1.117]],
  2: [[0.836, 0.756, 0.762], [0.793, 0.783, 0.790], [0.821, 0.772, 0.813], [0.807, 0.813, 0.820]],
  4: [[0.848, 0.774, 0.727], [0.761, 0.749, 0.723], [0.762, 0.763, 0.729], [0.807, 0.814, 0.808]],
};

export default {
  title: "Spend the same compute at four widths",
  layout: "wide", size: [600, 295], legend: false,
  fields: [
    { name: "budget", type: "select", label: "Budget (FLOPs)", value: "1",
      options: [1, 2, 4].map(n => ({ value: String(n), label: n + " billion" })) },
    { name: "seed", type: "select", label: "Initialisation", value: "mean", options: [
      { value: "mean", label: "Mean" },
      ...[0, 1, 2].map(n => ({ value: String(n), label: "Seed " + n })),
    ] },
  ],
  setup({ budget, seed }) {
    const widths = [8, 16, 32, 64];
    const { prims, sx, sy } = plot({
      x: 68, y: 40, w: 466, h: 166, xDomain: [-0.25, 3], yDomain: [0.7, 1.15],
      xTicks: [], yTicks: [0.7, 0.8, 0.9, 1, 1.1], yLabel: "Validation loss (nats per target)",
    });
    const values = losses[budget].map(row => seed === "mean" ? (row[0] + row[1] + row[2]) / 3 : row[seed]);
    const best = values.indexOf(Math.min(...values));
    const points = values.map((v, i) => [sx(i), sy(v)]);
    prims.push({ k: "path", id: "loss", points, state: "active", width: 2 });
    widths.forEach((w, i) => {
      const x = sx(i), y = sy(values[i]);
      const steps = Math.floor(budget * 1e9 / (6 * 8 * 23 * (12 * w * w + 304 * w)));
      let top = y;
      if (seed === "mean") {
        const r = losses[budget][i];
        top = sy(Math.max(...r));
        prims.push({ k: "path", id: "range" + i, points: [[x, sy(Math.min(...r))], [x, top]],
          state: "compare", width: 4 });
      }
      prims.push({ k: "dot", id: "point" + i, x, y, r: 6, state: best === i ? "done" : "active" },
        label("loss" + i, x, top - 17, values[i].toFixed(3), { size: 14 }),
        label("width" + i, x, 225, "Width " + w, { size: 14 }),
        label("step" + i, x, 248, steps + " steps", { size: 14 }),
        label("tokens" + i, x, 270, steps * 184 + " targets", { size: 14 }));
    });
    const rec = new Recorder(() => prims);
    rec.snap("Lowest measured loss at width " + widths[best] + ". " +
      (seed === "mean" ? "Vertical lines span the three seeds. Means use rounded measurements." :
        "Only the starting weights change across seeds. The order of days stays fixed."));
    return { frames: rec.frames };
  },
};
