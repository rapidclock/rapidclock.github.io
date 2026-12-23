// The longest rising row with one short list: for each length, the smallest
// number on which such a row can end.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 760;
const H = 300;

export default {
  title: "The smallest end for each length",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "the new number"],
    ["compare", "replaced"],
    ["done", "the list of ends"],
  ],
  code: ["end = []", "for each number:", "  find the first end that", "  is not smaller", "    (binary search)", "  found: replace it", "  none: append the number", "return the length of end"],
  runLabel: "Run",
  fields: [{ name: "row", label: "Numbers", value: "5, 2, 8, 6, 3, 6, 9, 7", size: 26 }],

  setup(params) {
    const row = parseNumbers(params.row, { min: 0, max: 99, limit: 11 });
    if (!row.length) throw inputError("Type at least one number.");
    const end = [];
    let at = -1;
    let target = -1;
    let old = null;
    const X = (i) => 130 + i * 56;
    const rec = new Recorder(() => {
      const scene = [
        { k: "text", id: "t1", x: 104, y: 65, text: "numbers", anchor: "end", variant: "muted" },
        { k: "text", id: "t2", x: 104, y: 205, text: "smallest end", anchor: "end", variant: "muted" },
        { k: "text", id: "t3", x: 104, y: 250, text: "of a row with", anchor: "end", variant: "muted", size: 13 },
      ];
      row.forEach((v, i) => scene.push({ k: "node", id: `v${i}`, shape: "rect", x: X(i), y: 60, w: 46, h: 40, label: String(v), state: i === at ? "active" : i < at ? "muted" : undefined }));
      end.forEach((v, k) => {
        scene.push({ k: "node", id: `e${k}`, shape: "rect", x: X(k), y: 200, w: 46, h: 40, label: String(v), state: k === target ? "active" : "done" });
        scene.push({ k: "text", id: `l${k}`, x: X(k), y: 250, text: String(k + 1), anchor: "middle", variant: "muted", size: 13 });
      });
      if (at >= 0 && target >= 0) scene.push({ k: "edge", id: "arrow", x1: X(at), y1: 84, x2: X(target), y2: 176, arrow: true, state: "path" });
      if (old !== null) scene.push({ k: "text", id: "old", x: X(target), y: 285, text: `was ${old}`, anchor: "middle", state: "compare", size: 13 });
      return scene;
    });
    const snap = (text, line) => rec.snap(text, { line, panels: [{ label: "Longest so far", value: end.length }] });
    snap("For each length, keep only ONE number: the smallest on which a rising row of this length can end. A smaller end is never worse, since more numbers can follow it.", 1);
    row.forEach((v, i) => {
      at = i;
      const k = end.findIndex((e) => e >= v);
      if (k === -1) {
        end.push(v);
        target = end.length - 1;
        old = null;
        snap(`${v} is larger than all ends${end.length > 1 ? `, so it can follow the row that ends on ${end[target - 1]}` : ""}. Now there is a rising row with ${end.length} ${end.length === 1 ? "number" : "numbers"}.`, 7);
      } else {
        target = k;
        old = end[k];
        end[k] = v;
        snap(old === v ? `A row of ${k + 1} can end on ${v}. That was known already.` : `A row of ${k + 1} can also end on ${v}, and that is smaller than ${old}. Replace it: ${v} leaves more possibilities.`, 6);
      }
    });
    at = row.length;
    target = -1;
    old = null;
    snap(`The longest rising row has ${end.length} numbers. Only the length can be read off. The list itself need not be a row that really occurs. Each number took one binary search, so n numbers need n log n steps instead of n².`, 8);
    return { state: {}, frames: rec.frames };
  },
};
