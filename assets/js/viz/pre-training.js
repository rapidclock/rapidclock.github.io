import { curves } from "./pre-training-curves.js";

// Vocabulary order matches the Python program. Each message ends separately.
const train = [[0, 2], [2, 4], [0, 3], [3, 4], [1, 2], [2, 4]];
const valid = [[1, 3], [3, 4]];

function softmax(row) {
  const weights = row.map(Math.exp);
  const sum = weights.reduce((a, b) => a + b);
  return weights.map(w => w / sum);
}

export default {
  title: "Tomorrow’s weather report",
  size: [610, 326],
  layout: "wide",
  legend: [["active", "training"], ["compare", "validation"]],
  code: ["Start with five equal bets", "Average the training gradients", "Update the table and score both sets"],
  fields: [{ name: "split", label: "Snow stops", type: "select", value: "held", options: [
    { value: "held", label: "Held out" }, { value: "leak", label: "Leaked into training" },
  ] }],
  runLabel: "Train",
  setup({ split }) {
    const leak = split === "leak";
    const batch = leak ? train.concat(valid) : train;
    const table = Array.from({ length: 5 }, () => Array(5).fill(0));
    const samples = [];
    for (let step = 0; step <= 60; step++) {
      const p = table.map(softmax);
      const loss = pairs => pairs.reduce((sum, [i, j]) => sum - Math.log(p[i][j]), 0) / pairs.length;
      const cost = loss(valid);
      const caption = !step ? "Each word gets one chance in five. Both answers cost ln(5)."
        : leak ? "The training set includes tomorrow’s report. Both words after snow now get a vote."
        : cost < samples[step - 1].loss[1] ? "The gain on the ending outweighs the loss on stops."
        : "The ending is getting easier, but the penalty for missing stops is growing faster.";
      samples.push({ loss: [loss(train), cost], caption, panels: [
        { label: "P(stops | snow)", value: p[1][3].toFixed(3) },
        { label: "P(end | stops)", value: p[3][4].toFixed(3) },
      ] });
      if (step === 60) break;
      // Keep p frozen for the whole batch.
      for (const [i, j] of batch) {
        p[i].forEach((prob, k) => { table[i][k] -= (prob - Number(k === j)) / batch.length; });
      }
    }
    return curves(samples, ["Training", "Validation"]);
  },
};
