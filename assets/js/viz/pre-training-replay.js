import { curves } from "./pre-training-curves.js";

const probability = score => 1 / (1 + Math.exp(-score));
const update = (score, replay) => score - 0.5 * (probability(score) - (0.9 - 0.8 * replay));

export default {
  title: "What comes after bank?",
  size: [610, 326],
  layout: "wide",
  legend: [["active", "river loss"], ["compare", "finance loss"]],
  code: ["Restore the river checkpoint", "Choose this batch’s share of river text", "Update the score and test both meanings"],
  fields: [{ name: "mix", label: "Schedule", type: "select", value: "0", options: [
    { value: "0", label: "Finance only" }, { value: "0.25", label: "25% river" },
    { value: "0.5", label: "50% river" }, { value: "1", label: "River only" },
    { value: "staged", label: "River first" },
  ] }],
  runLabel: "Continue",
  setup({ mix }) {
    let score = 0;
    for (let i = 0; i < 80; i++) score = update(score, 1);
    const samples = [];
    for (let step = 0; step <= 40; step++) {
      const replay = mix === "staged" ? Number(step <= 20) : Number(mix);
      if (step) score = update(score, replay);
      const p = probability(score);
      const loss = [0.1, 0.9].map(q => -q * Math.log(p) - (1 - q) * Math.log(1 - p));
      const caption = !step ? "Every run starts here, after 80 river updates."
        : mix === "staged" && step === 21 ? "The first finance batch pushes the score away from the river meaning."
        : `With ${100 * replay}% river text, the batch pulls P(lends) towards ${(0.9 - 0.8 * replay).toFixed(2)}.`;
      samples.push({ loss, caption, panels: [
        { label: "P(lends)", value: p.toFixed(3) },
        { label: "Mean loss", value: ((loss[0] + loss[1]) / 2).toFixed(3) },
      ] });
    }
    return curves(samples, ["River", "Finance"]);
  },
};
