import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

export default {
  title: "Can the query see the clue?",
  layout: "wide", size: [600, 316], legend: false,
  fields: [
    { name: "probe", label: "Test", type: "select", value: "56", options: [
      { value: "8", label: "Near · gap 8" }, { value: "32", label: "Middle · gap 32" },
      { value: "56", label: "Far · gap 56" }, { value: "shifted", label: "Shifted · gap 8" },
      { value: "20", label: "Unseen · gap 20" }, { value: "decoy", label: "Far with decoy" },
    ] },
    { name: "span", label: "Visible inputs", type: "range", min: 1, max: 64, step: 1, value: 55, live: true },
  ],
  setup({ probe, span }) {
    const answer = probe === "shifted" ? 40 : 64;
    const gap = probe === "shifted" ? 8 : probe === "decoy" ? 56 : Number(probe);
    const clue = answer - gap, first = Math.max(0, answer - Number(span));
    const scene = [label("heading", 180, 18, "Input positions 0–63", { size: 16 })];
    for (let i = 0; i < 64; i++) {
      const symbol = i === clue - 1 ? "@" : i === clue ? "2" : i === answer - 1 ? "#" :
        probe === "decoy" && i === 56 ? "3" : null;
      const state = i < first || i >= answer ? "muted" :
        i === clue ? "done" : symbol === "3" ? "warn" : "active";
      scene.push({ k: "node", id: "cell" + i, shape: "rect", x: 36 + 41 * (i % 8),
        y: 49 + 34 * Math.floor(i / 8), w: 36, h: 29, state, label: i >= answer ? "×" : symbol || "·" });
      if (i % 8 === 0) scene.push(label("row" + i, 366, 49 + 34 * (i / 8), i + "–" + (i + 7), { size: 13 }));
    }
    const labels = [
      "Read across each row",
      "@ marker at " + (clue - 1),
      "2 clue at " + clue,
      "# query at " + (answer - 1),
      "Predict 2 at " + answer,
      probe === "decoy" ? "3 distracts at 56" : "· ordinary byte",
      answer === 40 ? "× future input" : "8 inputs per row",
    ];
    labels.forEach((s, i) => scene.push(label("key" + i, 485, 44 + 37 * i, s, { size: 16 })));
    const rec = new Recorder(() => scene);
    rec.snap("The query can attend to positions " + first + " through " + (answer - 1) + ". " +
      (first > clue ? "Every version looks identical here." : first === clue ?
        "The digit is visible, but its marker is just outside the window." :
        "Both the marker and the digit are available. The model still has to use them."), {
      panels: [{ label: "Gap", value: gap }, { label: "Clue visible", value: first <= clue ? "Yes" : "No" },
        { label: "Marker visible", value: first < clue ? "Yes" : "No" }],
    });
    return { frames: rec.frames };
  },
};
