import { Recorder } from "./engine.js";
import { fmt, label, sigmoid } from "./ml-common.js";

// Train the two logits for a single visited prefix, using SGD at rate one.
function recover(kind, initial, steps) {
  const q = 0.9, logOdds = p => Math.log(p / (1 - p));
  let gap = logOdds(initial);
  for (let step = 0; step < steps; step++) {
    const p = sigmoid(gap);
    let slope = p - q;
    if (kind === "reverse") slope = p * (1 - p) * (gap - logOdds(q));
    if (kind === "js") slope = 0.5 * p * (1 - p) * (gap - logOdds((p + q) / 2));
    gap -= 2 * slope; // the other logit gets the opposite update
  }
  return sigmoid(gap);
}

export default {
  title: "One wrong turn, three ways to learn",
  layout: "wide", size: [600, 265], legend: false,
  fields: [
    { name: "start", label: "Starting chance", type: "select", value: "cold", options: [
      { value: "cold", label: "0.018" }, { value: "even", label: "0.50" },
      { value: "hot", label: "0.99" },
    ] },
    { name: "steps", label: "Updates", type: "range", min: 0, max: 80, step: 1, value: 1, live: true },
  ],
  setup({ start, steps }) {
    const initial = { cold: sigmoid(-4), even: 0.5, hot: 0.99 }[start];
    const scene = [label("x", 323, 21, "Chance of billing after Found", { size: 16 })];
    const x = 153, width = 343;
    ["forward", "reverse", "js"].forEach((kind, i) => {
      const y = 66 + 64 * i, p = recover(kind, initial, steps);
      scene.push(label("row" + i, 12, y, ["Forward KL", "Reverse KL", "Jensen–Shannon"][i], { size: 15, anchor: "start" }),
        { k: "box", id: "track" + i, x, y: y - 11, w: width, h: 22, state: "muted", opacity: 0.3 },
        { k: "box", id: "value" + i, x, y: y - 11, w: width * p, h: 22, state: ["path", "active", "done"][i] },
        label("number" + i, 583, y, fmt(p, 4), { size: 16, anchor: "end", variant: "mono" }));
    });
    const target = x + width * 0.9;
    scene.push({ k: "path", id: "target", points: [[target, 42], [target, 222]], state: "warn" },
      label("teacher", target, 243, "Teacher 0.90", { size: 15 }));
    const rec = new Recorder(() => scene);
    rec.snap("Each step trains on Found alone. Compare this with the sampled batches below, where only a fraction of the replies begin with Found.");
    return { frames: rec.frames };
  },
};
