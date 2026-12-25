import { Recorder } from "./engine.js";
import { fmt, label } from "./ml-common.js";

export default {
  title: "Same tag gap, different repairs",
  layout: "wide", size: [620, 288], legend: false,
  fields: [
    { name: "scale", label: "Topic strength", type: "range", min: 0, max: 1.5, step: 0.1, value: 1, live: true },
    { name: "slope", label: "Repair slope", type: "range", min: -0.5, max: 1.5, step: 0.1, value: 0, live: true },
  ],
  setup({ scale, slope }) {
    const xs = [51, 155, 267, 373, 502];
    const scene = ["Topic", "Plain x", "Tagged x", "Both after", "Mean squared move"].map((text, j) =>
      label("head" + j, xs[j], 20, text, { size: 14 }));
    let total = 0, errors = 0;
    [-2, -1, 1, 2].forEach((y, i) => {
      const plain = scale * y - 1, tagged = scale * y + 1, out = slope * y;
      const cost = ((plain - out) ** 2 + (tagged - out) ** 2) / 2;
      const miss = (out > 0) !== (y > 0);
      total += cost;
      if (miss) errors += 2;
      [y, plain, tagged, out, cost].forEach((value, j) => {
        scene.push({ k: "node", id: i + "-" + j, x: xs[j], y: 58 + i * 50, shape: "rect",
          w: j === 4 ? 115 : 82, h: 34, label: fmt(value, j === 4 ? 2 : 1),
          state: j === 3 ? (miss ? "warn" : "done") : undefined });
      });
    });
    scene.push(label("rule", 310, 261, "A positive result routes to billing. Zero goes to access.", { size: 15 }));
    const rec = new Recorder(() => scene);
    rec.snap("Both versions now have the same first entry. Compare their movement with what the downstream router needs.", {
      panels: [{ label: "Mean squared move", value: fmt(total / 4) }, { label: "Wrong routes", value: errors + " / 8" }],
    });
    return { frames: rec.frames };
  },
};
