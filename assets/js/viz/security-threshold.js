import { Recorder, inputError } from "./engine.js";

// Same labelled jobs as harbor.py. The incident label is used only for scoring.
const jobs = [
  ["A", 3, false, false], ["B", 12, false, false], ["C", 18, false, true],
  ["D", 24, false, false], ["E", 40, false, true], ["F", 80, true, false],
  ["G", 110, true, false], ["H", 140, false, true],
];
const rate = (n, d) => d ? Math.round(100 * n / d) + "%" : "—";

export default {
  title: "Review the export queue",
  size: [540, 320],
  fields: [
    { name: "cut", label: "Minimum records", type: "number", value: 20 },
    { name: "approval", label: "Approval handling", type: "select", value: "all",
      options: [{ value: "all", label: "Review all" }, { value: "missing", label: "Review unapproved" }] },
  ],
  runLabel: "Review",
  legend: [["done", "correct alert"], ["warn", "missed incident"], ["compare", "false alarm"], ["muted", "correctly quiet"]],
  setup({ cut, approval }) {
    const threshold = Number(cut);
    if (!String(cut).trim() || !Number.isSafeInteger(threshold) || threshold < 0)
      throw inputError("Choose a whole number of records, zero or more.");
    const results = [];
    const text = (id, x, y, text, state) => ({
      k: "text", id, x, y, text, anchor: "start", size: 15, variant: "mono", state,
    });
    const r = new Recorder(() => [
      ...["Job", "Size", "Approved", "Incident", "Decision"].map((s, i) => text("h" + i, 18 + 101 * i, 20, s)),
      ...jobs.flatMap(([job, size, approved, incident], i) => {
        const y = 55 + 34 * i;
        const [decision, state] = results[i] || ["—", undefined];
        return [
          { k: "box", id: job, x: 8, y: y - 15, w: 524, h: 30, state, variant: "outline" },
          ...[job, size, approved ? "yes" : "no", incident ? "yes" : "no", decision]
            .map((s, j) => text(job + j, 18 + 101 * j, y, s, state)),
        ];
      }),
    ]);
    let alerts = 0, hits = 0, positives = 0;
    r.snap("Judge each export by size and approval. Reveal the outcome by comparing that decision with the incident label.");
    for (const [id, size, approved, incident] of jobs) {
      const skip = approval === "missing" && approved;
      const alert = size >= threshold && !skip;
      if (incident) positives++;
      if (alert) alerts++;
      if (alert && incident) hits++;
      const state = alert ? (incident ? "done" : "compare") : (incident ? "warn" : "muted");
      results.push([alert ? "alert" : "quiet", state]);
      const reason = skip ? "excluded by approval" : size >= threshold ? "at or above the threshold" : "below the threshold";
      const verdict = { done: "a correct alert", compare: "a false alarm", warn: "a missed incident", muted: "correctly quiet" };
      r.snap(id + " is " + reason + ". The result is " + verdict[state] + ".", {
        panels: [
          { label: "Alerts", value: alerts }, { label: "Misses", value: positives - hits },
          { label: "Precision", value: rate(hits, alerts) }, { label: "Recall", value: rate(hits, positives) },
          { label: "Cost", value: alerts + 10 * (positives - hits) },
        ],
      });
    }
    return { state: {}, frames: r.frames };
  },
};
