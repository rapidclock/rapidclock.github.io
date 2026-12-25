import { Recorder } from "./engine.js";
import { argmax, label, softmax, sum } from "./ml-common.js";

// Match the Gaussian votes, class order and full-batch updates in student.py.
function teacher(x, shifted) {
  const groups = [[-5, -4, -3], [-1, 0, 1], shifted ? [5, 6, 7] : [3, 4, 5]];
  return groups.map(group => Math.log(sum(group.map(v => Math.exp(-0.5 * (x - v) ** 2)))));
}

function train(alpha, shifted, steps) {
  const trainX = [-5, -4, -1, 0, 1, 5];
  const targets = trainX.map(x => softmax(teacher(x, shifted), 2));
  const truth = [0, 0, 1, 1, 1, 2];
  const weights = [0, 0, 0], bias = [0, 0, 0];
  const predict = x => weights.map((w, j) => x / 4 * w + bias[j]);
  for (let n = 0; n < steps; n++) {
    const slopes = trainX.map((x, i) => {
      const z = predict(x), p = softmax(z, 2);
      return softmax(z).map((v, j) =>
        (1 - alpha) * (v - Number(truth[i] === j)) + alpha * 2 * (p[j] - targets[i][j]));
    });
    for (let j = 0; j < 3; j++) {
      weights[j] -= 0.5 * sum(slopes.map((row, i) => row[j] * trainX[i] / 4)) / trainX.length;
      bias[j] -= 0.5 * sum(slopes.map(row => row[j])) / trainX.length;
    }
  }
  return predict;
}

export default {
  title: "Where do the boundaries fall?",
  size: [720, 224], layout: "wide",
  legend: [["path", "B · billing"], ["active", "R · review"], ["done", "A · access"], ["warn", "× mistake"]],
  fields: [
    { name: "archive", label: "Archive", type: "select", value: "original", options: [
      { value: "original", label: "Original" }, { value: "shifted", label: "Shifted" },
    ] },
    { name: "alpha", label: "Teacher weight", type: "range", min: 0, max: 1, step: 0.1, value: 0.5, live: true },
    { name: "steps", label: "Updates", type: "range", min: 0, max: 400, step: 10, value: 400, live: true },
  ],
  setup({ archive, alpha, steps }) {
    const shifted = archive === "shifted";
    const predict = train(+alpha, shifted, +steps);
    const scene = ["Truth", "Teacher", "Student"].map((t, j) =>
      label("row" + j, 10, 72 + j * 55, t, { size: 16, anchor: "start" }));
    const errors = [];
    let agree = 0;
    for (let i = 0; i < 20; i++) {
      const x = -4.75 + i / 2, cx = 108 + 31 * i;
      const correct = x < -2 ? 0 : x < 2 ? 1 : 2;
      const guide = argmax(teacher(x, shifted)), student = argmax(predict(x));
      if (student !== correct) errors.push(x);
      if (guide === student) agree++;
      scene.push(label("x" + i, cx, 28, String(x), { size: 13, rotate: -55, variant: "mono" }));
      [correct, guide, student].forEach((value, j) => {
        const y = 72 + j * 55, id = "answer" + i + "-" + j;
        scene.push({ k: "node", shape: "rect", id, x: cx, y, w: 27, h: 28,
          label: "BRA"[value], state: ["path", "active", "done"][value] });
        if (value !== correct) scene.push(label(id + "error", cx, y + 24, "×", { size: 18, state: "warn" }));
      });
    }
    const rec = new Recorder(() => scene);
    rec.snap(errors.length ? "The student is wrong at " + errors.join(", ") + ". Compare those columns with the teacher." :
      "Every student answer matches this grid. Try the shifted archive before drawing a conclusion.", {
      panels: [{ label: "Correct out of 20", value: 20 - errors.length }, { label: "Agree with teacher", value: agree }],
    });
    return { frames: rec.frames };
  },
};
