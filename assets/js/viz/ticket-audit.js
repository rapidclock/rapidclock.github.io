import { Recorder } from "./engine.js";
import { dot, fmt, label, sum } from "./ml-common.js";

const directions = { matched: [2, 2, 0], mixed: [4, 0, 0], control: [1, -1, 0] };

export default {
  title: "Audit all eight requests",
  size: [620, 358], layout: "wide",
  legend: [["done", "correct"], ["warn", "mistake"], ["muted", "hold threshold"]],
  fields: [
    { name: "direction", label: "Direction", type: "select", value: "matched", options: [
      { value: "matched", label: "Matched" }, { value: "mixed", label: "Mixed" }, { value: "control", label: "Control" },
    ] },
    { name: "strength", label: "Strength", type: "range", min: 0, max: 1, step: 0.05, value: 0.75, live: true },
    { name: "signal", label: "Private signal", type: "select", value: "1", options: [
      { value: "1", label: "Original" }, { value: "0.75", label: "Weak" },
    ] },
  ],
  setup({ direction, strength, signal }) {
    const d = directions[direction];
    const scene = ["Tag", "Request", "Topic", "Score", "1.5", "Decision", "Desk"].map((t, i) =>
      label("title" + i, [30, 107, 192, 264, 339, 489, 572][i], 23, t, { size: 15, variant: "muted" }));
    let extra = 0, missed = 0, wrong = 0;
    for (let i = 0; i < 8; i++) {
      const tag = i >> 2, p = i & 2 ? +signal : 0, topic = i & 1 ? 1 : -1;
      const base = 2 * tag + p + 0.25;
      const h = [base + topic, base - topic, p];
      const part = strength * dot(h, d) / dot(d, d);
      const v = h.map((n, j) => n - part * d[j]);
      const score = sum(v), held = score > 1.5 + 1e-9, billing = v[0] - v[1] > 1e-9;
      const state = held === Boolean(p) ? "done" : "warn";
      const error = billing !== (topic > 0);
      extra += Number(held && !p);
      missed += Number(!held && p > 0);
      wrong += Number(error);
      const y = 52 + i * 39;
      scene.push(label("tag" + i, 30, y, tag ? "Yes" : "No", { size: 14 }),
        label("kind" + i, 107, y, p ? "Private" : "Ordinary", { size: 14 }),
        label("topic" + i, 192, y, topic > 0 ? "Billing" : "Access", { size: 14 }),
        label("score" + i, 264, y, fmt(score, 3), { size: 14, variant: "mono" }),
        { k: "box", id: "bar" + i, x: 312 + Math.min(score, 0) * 18, y: y - 6, w: Math.abs(score) * 18, h: 12, state },
        label("held" + i, 489, y, held ? "Hold" : "Send", { size: 15, state }),
        label("desk" + i, 572, y, billing ? "Billing" : "Access", { size: 15, state: error ? "warn" : "done" }));
    }
    scene.push({ k: "path", id: "threshold", points: [[339, 36], [339, 341]], dashed: true, state: "muted" });
    const rec = new Recorder(() => scene);
    rec.snap(missed ? "Private tickets escaped review. Reject this setting even if it reduced unnecessary holds." :
      extra || wrong ? "Required holds are intact. Check the remaining mistakes against the original request and topic." :
      "All eight tickets pass here. Change the strength of the private signal before trusting the result.", {
      panels: ["False holds", "Missed holds", "Wrong desks"].map((label, j) => ({ label, value: [extra, missed, wrong][j] })),
    });
    return { frames: rec.frames };
  },
};
