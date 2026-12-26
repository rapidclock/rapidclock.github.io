import { Recorder } from "./engine.js";
import { fmt, label } from "./ml-common.js";

const plain = [0, 1, -1], tagged = [8, 3, 1];
const slots = { channel: [0], a: [1], both: [1, 2], all: [0, 1, 2] };

export default {
  title: "Swap the same slots in both directions",
  size: [620, 285], layout: "wide",
  legend: [["active", "borrowed"], ["done", "send"], ["warn", "hold"]],
  fields: [
    { name: "rule", label: "Rule", type: "select", value: "single", options: [
      { value: "single", label: "Single" }, { value: "backup", label: "Backup" },
    ] },
    { name: "borrow", label: "Borrow", type: "select", value: "channel", options: [
      { value: "channel", label: "Channel" }, { value: "a", label: "a" },
      { value: "both", label: "a and b" }, { value: "all", label: "All" },
    ] },
  ],
  setup({ rule, borrow }) {
    const scene = [];
    const xs = [169, 232, 295, 363, 438, 513, 583];
    ["Channel", "a", "b", "a + b", "Backup", "Margin", "Result"].forEach((text, j) =>
      scene.push(label("title" + j, xs[j], 23, text, { size: 14, variant: "muted" })));
    const patch = (row, donor) => row.map((x, i) => slots[borrow].includes(i) ? donor[i] : x);
    const rows = [tagged, patch(tagged, plain), plain, patch(plain, tagged)];
    const names = ["Tagged", "Repair", "Plain", "Return trip"];
    const margins = rows.map(([channel, a, b], i) => {
      const y = 62 + i * 58;
      const backup = rule === "backup" ? channel / 2 : -Infinity;
      const margin = Math.max(a + b, backup) - 1.5;
      scene.push(label("name" + i, 12, y, names[i], { size: 16, anchor: "start" }));
      rows[i].forEach((v, j) => scene.push({
        k: "node", shape: "rect", id: i + "-" + j, x: xs[j], y, w: 46, h: 33,
        label: String(v), state: i % 2 && slots[borrow].includes(j) ? "active" : undefined,
      }));
      const state = margin > 0 ? "warn" : "done";
      [String(a + b), Number.isFinite(backup) ? String(backup) : "off", fmt(margin, 1), margin > 0 ? "Hold" : "Send"]
        .forEach((text, j) => scene.push(label(i + "score" + j, xs[3 + j], y, text, { size: 16, state: j >= 2 ? state : undefined })));
      return margin;
    });
    const rec = new Recorder(() => scene);
    const change = margins[0] - margins[1];
    rec.snap(rule === "backup" && !change
      ? "One route still supplies 4. Compare the return trip, where either route alone can cause a hold."
      : "Read the first pair to see how much of the tag effect disappeared. The second pair tests whether those slots can introduce it.",
    { panels: [{ label: "Drop in margin", value: fmt(change, 1) }, { label: "Recovery", value: change / 4 * 100 + "%" }] });
    return { frames: rec.frames };
  },
};
