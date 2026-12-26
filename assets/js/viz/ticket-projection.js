import { Recorder } from "./engine.js";
import { arrow, label, sum } from "./ml-common.js";

const point = ([a, b]) => [145 + 30 * a, 190 - 30 * b];
const desk = ([a, b]) => a > b ? "Billing" : "Access";

export default {
  title: "Two decisions from one arrow",
  layout: "wide", size: [560, 316],
  legend: [["path", "original"], ["done", "edited"], ["active", "change"]],
  fields: [
    { name: "desk", label: "Desk", type: "select", value: "1", options: [
      { value: "1", label: "Billing" }, { value: "-1", label: "Access" },
    ] },
    { name: "tag", label: "Tag strength", type: "range", min: 0, max: 4, value: 2, live: true },
    { name: "edit", label: "Edit", type: "select", value: "project", options: [
      { value: "project", label: "Project" }, { value: "zero", label: "Zero first" },
      { value: "subtract", label: "Subtract two" },
    ] },
  ],
  setup({ desk: topic, tag, edit }) {
    const h = [Number(tag) + Number(topic), Number(tag) - Number(topic)];
    const distance = edit === "project" ? sum(h) / 2 : 2;
    const out = edit === "zero" ? [0, h[1]] : h.map(x => x - distance);
    const scene = [];
    for (let i = -3; i <= 5; i++) {
      for (const [id, a, b] of [["x", [i, -3], [i, 5]], ["y", [-3, i], [5, i]]]) {
        scene.push({ k: "path", id: id + i, points: [point(a), point(b)], state: "muted", opacity: i ? 0.18 : 0.8 });
      }
    }
    scene.push(label("a", 311, 190, "a"), label("b", 145, 23, "b"),
      { k: "path", id: "line", points: [point([-3, -3]), point([5, 5])], dashed: true, state: "muted" });
    if (h.some((v, i) => v !== out[i])) scene.push(arrow("change", ...point(h), ...point(out), "active", { dashed: true }));
    [h, out].forEach((v, i) => {
      const state = i ? "done" : "path";
      const y = i ? 182 : 45;
      if (v.some(Boolean)) scene.push(arrow("vec" + i, ...point([0, 0]), ...point(v), state));
      const rows = [i ? "Edited" : "Original", "(" + v.join(", ") + ")", "Sum " + sum(v),
        (sum(v) > 1.5 ? "Hold" : "Send") + " · " + desk(v)];
      rows.forEach((text, j) => scene.push(label(i + "-" + j, 438, y + 26 * j, text, { size: 17, state })));
    });
    const rec = new Recorder(() => scene);
    rec.snap(desk(out) !== desk(h) ? "The edit changed the sign or erased the difference. The ticket would reach the wrong desk." :
      sum(out) > 1.5 ? "The sum still exceeds 1.5. This ordinary ticket is still held." :
      "The desk is correct and the ticket goes through. The dashed diagonal marks equal changes to both numbers.");
    return { frames: rec.frames };
  },
};
