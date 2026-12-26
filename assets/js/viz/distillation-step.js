import { Recorder } from "./engine.js";
import { fmt, label, softmax } from "./ml-common.js";

export default {
  title: "What happens to the two losing scores?",
  size: [580, 302], layout: "wide", legend: false,
  fields: [
    { name: "target", label: "Target", type: "select", value: "all", options: [
      { value: "all", label: "All shares" }, { value: "winner", label: "Winner only" },
    ] },
    { name: "steps", label: "Updates", type: "range", min: 0, max: 20, value: 1, live: true },
    { name: "temperature", label: "Temperature", type: "range", min: 1, max: 4, value: 1, live: true, when: { target: "all" } },
    { name: "scale", label: "Scale loss", type: "select", value: "square", when: { target: "all" }, options: [
      { value: "square", label: "T squared" }, { value: "none", label: "None" },
    ] },
  ],
  setup({ target, steps, temperature, scale }) {
    const t = target === "winner" ? 1 : +temperature;
    const q = target === "winner" ? [1, 0, 0] : softmax([4, 2, 0], t);
    let z = [0, 0, 0];
    for (let n = 0; n < steps; n++) {
      const p = softmax(z, t);
      z = z.map((v, i) => v - (scale === "square" ? t : 1 / t) * (p[i] - q[i]));
    }
    const scene = ["Billing", "Review", "Access"].map((name, i) => label("c" + i, 230 + i * 137, 22, name, { size: 16 }));
    const titles = ["Target at T", "Student at T", "Raw scores", "Serving at 1"];
    [q, softmax(z, t), z, softmax(z)].forEach((row, j) => {
      const y = 63 + j * 65, state = ["path", "active", "new", "done"][j];
      scene.push(label("row" + j, 15, y, titles[j], { anchor: "start", size: 16, state }));
      row.forEach((v, i) => {
        const x = 230 + i * 137;
        scene.push(label("v" + i + j, x, y, fmt(v, 3), { size: 17, variant: "mono" }));
        if (j === 2) return;
        scene.push({ k: "box", id: "track" + i + j, x: x - 55, y: y + 15, w: 110, h: 10, state: "muted", opacity: 0.18 },
          { k: "box", id: "bar" + i + j, x: x - 55, y: y + 15, w: 110 * v, h: 10, state });
      });
    });
    const rec = new Recorder(() => scene);
    rec.snap(target === "winner" ? "Review and access receive identical targets. Their scores stay equal on every step." :
      "Training compares the first two rows. At serving temperature the teacher gives billing 0.867. Compare that with the last row.");
    return { frames: rec.frames };
  },
};
