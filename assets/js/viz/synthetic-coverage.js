import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

export default {
  title: "Which readings survive?",
  layout: "wide", size: [600, 248], legend: false,
  fields: [
    { name: "policy", label: "Policy", type: "select", value: "raw", options: [
      { value: "raw", label: "Accept all" }, { value: "filter", label: "Verify" },
      { value: "repair", label: "Verify and repair" },
    ] },
    { name: "copies", label: "Copies per report", type: "range", min: 1, max: 10, step: 1, value: 1, live: true },
  ],
  setup({ policy, copies }) {
    const scene = [label("heading", 310, 18, "Reading", { size: 15 })];
    let kept = 0, right = 0, covered = 0;
    for (let n = 0; n < 8; n++) {
      const x = 88 + 65 * n;
      scene.push(label("n" + n, x, 46, String(n), { size: 16 }));
      const truth = n < 2 ? "ice" : "dry";
      const answer = n === 0 || policy === "repair" ? truth : "dry";
      const drop = answer !== truth && policy === "filter";
      if (!drop && answer === truth) covered++;
      [..."EFGH"].forEach((site, i) => {
        const y = 79 + 38 * i;
        if (!n) scene.push(label(site, 28, y, site, { size: 16 }));
        if (!drop) kept += +copies;
        if (!drop && answer === truth) right += +copies;
        scene.push({ k: "node", id: site + n, x, y, shape: "rect", w: 56, h: 30, label: drop ? "—" : answer,
          state: drop ? "muted" : answer === truth ? "done" : "warn" });
      });
    }
    scene.push(label("rule", 300, 231, "Reference answer   •   ice for 0 and 1, dry for 2 to 7", { size: 15 }));
    const rec = new Recorder(() => scene);
    rec.snap("One cell per original site and reading. Copies repeat every retained row before deduplication.", {
      panels: [{ label: "Retained rows", value: kept }, { label: "Correct rows", value: right },
        { label: "Accuracy", value: (100 * right / kept) + "%" }, { label: "Readings with correct rows", value: covered + " / 8" }],
    });
    return { frames: rec.frames };
  },
};
