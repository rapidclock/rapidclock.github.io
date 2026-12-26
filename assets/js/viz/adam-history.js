import { Recorder, plot } from "./engine.js";
import { fmt, label } from "./ml-common.js";

export default {
  title: "One unusual batch in AdamW",
  layout: "wide", size: [600, 277], legend: false,
  fields: [
    { name: "clip", label: "Clip at", type: "select", value: "2", options: [
      { value: "2", label: "2.0" }, { value: "1", label: "1.0" }, { value: "0.2", label: "0.2" },
    ] },
    { name: "warm", label: "Warmup steps", type: "range", min: 0, max: 10, step: 1, value: 0, live: true },
    { name: "step", label: "Update", type: "range", min: 1, max: 16, step: 1, value: 3, live: true },
  ],
  setup({ clip, warm, step }) {
    const { prims, sx, sy } = plot({
      x: 54, y: 35, w: 513, h: 161, xDomain: [0, 16], yDomain: [1.8, 2.1],
      yTicks: [1.8, 1.9, 2, 2.1], xLabel: "Update", yLabel: "Weight",
    });
    let weight = 2, m = 0, v = 0;
    const history = [{ weight }];
    for (let t = 1; t <= 16; t++) {
      const g = t === 3 ? -Number(clip) : 0.2;
      const rate = 0.01 * Math.min(1, t / Math.max(1, warm));
      m = 0.9 * m + 0.1 * g;
      v = 0.999 * v + 0.001 * g * g;
      const direction = (m / (1 - 0.9 ** t)) / (Math.sqrt(v / (1 - 0.999 ** t)) + 1e-8);
      weight -= rate * (direction + 0.1 * weight);
      history.push({ weight, g, direction, rate });
    }
    const points = history.map((h, i) => [sx(i), sy(h.weight)]);
    const h = history[step];
    const scene = [...prims,
      { k: "path", id: "all", points, state: "muted", width: 2 },
      { k: "path", id: "past", points: points.slice(0, +step + 1), state: "active", width: 3 },
      { k: "dot", id: "now", x: sx(step), y: sy(h.weight), r: 6, state: "active" },
      label("shock", 300, 256, "Raw gradient  +0.2  except at update 3  (−2.0)", { size: 15 })];
    const rec = new Recorder(() => scene);
    rec.snap("Subtract the rate times the Adam direction and the decay term (0.1 times the previous weight).", {
      panels: [{ label: "Clipped gradient", value: fmt(h.g, 1) }, { label: "Adam direction", value: fmt(h.direction, 3) },
        { label: "Rate", value: fmt(h.rate, 3) }, { label: "Weight", value: fmt(h.weight, 4) }],
    });
    return { frames: rec.frames };
  },
};
