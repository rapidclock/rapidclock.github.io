import { Recorder } from "./engine.js";
import { arrow, dot, fmt, label, softmax } from "./ml-common.js";

export default {
  title: "Which beginnings get practice?",
  size: [600, 276], layout: "wide", legend: false,
  fields: [
    { name: "mix", label: "Student share", type: "range", min: 0, max: 1, step: 0.1, value: 0, live: true },
    { name: "steps", label: "Steps", type: "range", min: 0, max: 100, value: 40, live: true },
    { name: "opening", label: "Teacher opening", type: "select", value: "normal", options: [
      { value: "normal", label: "Usual" }, { value: "rare", label: "Rare Found" },
    ] },
  ],
  setup({ mix, steps, opening }) {
    const q = [opening === "rare" ? 0.99 : 0.8, 0.95, 0.9];
    let z = [[0, 0], [0, 0], [-2, 2]];
    const visits = p => [1, 1 - mix * p[0][1], mix * p[0][1]];
    for (let k = 0; k < steps; k++) {
      const p = z.map(row => softmax(row)), weights = visits(p);
      z = z.map((row, i) => row.map((v, j) => v - weights[i] * (p[i][j] - (j ? 1 - q[i] : q[i]))));
    }
    const p = z.map(row => softmax(row)), weights = visits(p);
    const scene = [{ k: "node", id: "root", x: 54, y: 144, shape: "rect", w: 80, h: 41, label: "Start" }];
    ["Opening", "Next practice", "P(billing)", "Contribution"].forEach((title, i) =>
      scene.push(label("title" + i, [170, 288, 407, 531][i], 22, title, { size: 15 })));
    ["Checked", "Found"].forEach((name, i) => {
      const y = 86 + 119 * i, success = p[i + 1][0];
      scene.push(arrow("edge" + i, 92, 144, 125, y),
        label("name" + i, 170, y - 17, name, { size: 17, state: "path" }));
      [p[0][i], weights[i + 1], success, p[0][i] * success].forEach((v, j) => {
        const x = [170, 288, 407, 531][j];
        const state = ["path", "active", "done", "new"][j];
        scene.push(label("v" + i + j, x, y + 10, fmt(v, 3), { size: 16, variant: "mono" }),
          { k: "box", id: "track" + i + j, x: x - 46, y: y + 31, w: 92, h: 10, state: "muted", opacity: 0.2 },
          { k: "box", id: "bar" + i + j, x: x - 46, y: y + 31, w: 92 * v, h: 10, state });
      });
    });
    const rec = new Recorder(() => scene);
    rec.snap("Next practice shows the share of second-token updates each opening will get. At serving time multiply the opening probability by its chance of billing, then add the two contributions.", {
      panels: [{ label: "Whole reply success", value: fmt(dot(p[0], [p[1][0], p[2][0]]), 3) }],
    });
    return { frames: rec.frames };
  },
};
