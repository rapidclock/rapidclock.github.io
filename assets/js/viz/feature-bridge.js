import { Recorder } from "./engine.js";
import { arrow, fmt, label, matmul, mse, transpose } from "./ml-common.js";

const train = [[1, 0], [0, 1], [1, 1], [1, -1]], test = [[2, 1], [-1, 2]];
const hints = rows => rows.map(([x, y]) => [x, y, x + y]);
const diff = (a, b) => a.map((row, i) => row.map((v, j) => v - b[i][j]));
function update(w, grad) {
  return diff(w, grad.map(row => row.map(g => 0.2 * g / train.length)));
}

export default {
  title: "Two features predict three hints",
  size: [600, 282], layout: "wide", legend: false,
  fields: [
    { name: "bridge", label: "Bridge", type: "select", value: "fit", options: [
      { value: "fit", label: "Fitted" }, { value: "zero", label: "Zero" },
    ] },
    { name: "steps", label: "Updates", type: "range", min: 0, max: 100, step: 1, value: 1, live: true },
  ],
  setup({ bridge, steps }) {
    const xT = transpose(train), target = hints(train);
    let b = [[0, 0, 0], [0, 0, 0]], w = [[0, 0], [0, 0]];
    if (bridge === "fit") {
      for (let i = 0; i < 100; i++) b = update(b, matmul(xT, diff(matmul(train, b), target)));
    }
    for (let i = 0; i < steps; i++) {
      const error = diff(matmul(matmul(train, w), b), target);
      w = update(w, matmul(xT, matmul(error, transpose(b))));
    }
    const hidden = matmul(test, w), predicted = matmul(hidden, b), truth = hints(test);
    const scene = ["Input", "Student", "Reconstructed", "Teacher"].map((title, i) =>
      label("head" + i, [58, 200, 390, 533][i], 24, title, { size: 16 }));
    const y = (col, row) => (col < 2 ? 109 : 72) + 74 * row;
    const cols = [58, 200, 390, 533];
    [test[0], hidden[0], predicted[0], truth[0]].forEach((values, col) => {
      values.forEach((value, j) => scene.push({ k: "node", id: col + "-" + j, x: cols[col], y: y(col, j),
        shape: "rect", w: 87, h: 40, label: fmt(value, 3), state: [undefined, "path", "active", "done"][col] }));
    });
    for (let i = 0; i < 2; i++) {
      w[i].forEach((v, j) => {
        if (Math.abs(v) > 1e-6) scene.push(arrow("input" + i + j, 106, y(0, i), 150, y(1, j), "path"));
      });
      b[i].forEach((v, j) => {
        if (Math.abs(v) > 1e-6) scene.push(arrow("bridge" + i + j, 249, y(1, i), 342, y(2, j), "active"));
      });
    }
    scene.push(label("mapping", 127, 239, "Learned encoder", { size: 14 }),
      label("bridge", 295, 260, "Frozen bridge", { size: 14 }));
    const rec = new Recorder(() => scene);
    rec.snap(bridge === "fit" ? "The last hint adds both student features. Compare this ticket with its target. The error below averages over both test tickets." :
      "A zero bridge blocks all feedback. The teacher still disagrees, but the encoder receives a zero gradient.", {
      panels: [{ label: "Test mean squared error", value: fmt(mse(predicted.flat(), truth.flat()), 4) }],
    });
    return { frames: rec.frames };
  },
};
