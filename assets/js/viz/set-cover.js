// Cover all seats with as few tickets as possible. "Largest first" falls for
// the bait, but it is never very far away from the best.
import { Recorder } from "./engine.js";

const W = 760;
const H = 330;

export default {
  title: "The bait is a little larger",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "the largest offer now"],
    ["done", "covered"],
    ["path", "the best plan"],
  ],
  code: ["missing = all seats", "while seats are missing:", "  for each offer: how many", "    missing seats has it?", "  take the largest", "  missing -= its seats"],
  runLabel: "Run",
  fields: [
    {
      name: "size",
      label: "Seats",
      type: "select",
      value: "4",
      options: [
        { value: "3", label: "14" },
        { value: "4", label: "30" },
        { value: "5", label: "62" },
      ],
    },
  ],

  setup(params) {
    const size = [3, 4, 5].includes(Number(params.size)) ? Number(params.size) : 4;
    const width = 2 ** size - 1;
    const cw = Math.min(44, (W - 60) / width);
    const left = (W - cw * width) / 2;
    const X = (i) => left + (i + 0.5) * cw;
    const baits = [];
    let start = 0;
    for (let b = 0; b < size; b++) {
      const end = start + 2 ** (size - 1 - b);
      baits.push({ from: start, to: end });
      start = end;
    }
    const covered = new Set();
    let boxes = [];
    let best = false;
    const rec = new Recorder(() => {
      const scene = [];
      for (let r = 0; r < 2; r++) for (let i = 0; i < width; i++) scene.push({ k: "node", id: `s${r}-${i}`, shape: "rect", x: X(i), y: 120 + r * 70, w: cw - 4, h: 40, label: "", state: best ? "path" : covered.has(i) ? "done" : undefined });
      boxes.forEach((b) => scene.push({ k: "box", id: b.id, x: X(b.from) - cw / 2 - 1, y: b.y, w: cw * (b.to - b.from) + 2, h: b.h, label: b.label, variant: "outline", state: b.state }));
      return scene;
    });
    const snap = (text, line, taken) => rec.snap(text, { line, panels: [{ label: "Offers taken", value: taken }, { label: "Seats missing", value: best ? 0 : 2 * (width - covered.size) }] });
    const rows = [
      { id: "r0", from: 0, to: width, y: 94, h: 52, label: `row 1: ${width} seats` },
      { id: "r1", from: 0, to: width, y: 164, h: 52, label: `row 2: ${width} seats` },
    ];
    boxes = rows;
    snap(`Two rows of ${width} seats. You must have them all. Two of the offers are simply the two rows, ${width} seats each.`, 1, 0);
    boxes = baits.map((b, i) => ({ id: `b${i}`, ...b, y: 84, h: 142, label: String(2 * (b.to - b.from)) }));
    snap(`The other offers are blocks across both rows, with ${baits.map((b) => 2 * (b.to - b.from)).join(", ")} seats. The first is just one seat larger than a whole row.`, 3, 0);
    baits.forEach((b, i) => {
      const gain = 2 * (b.to - b.from);
      const row = width - b.from;
      boxes = [{ id: `b${i}`, ...b, y: 84, h: 142, label: String(gain), state: "active" }];
      snap(`Still missing: ${2 * row} seats. A row would bring ${row}. This block brings ${gain}, one more. So greedy takes the block.`, 5, i + 1);
      for (let k = b.from; k < b.to; k++) covered.add(k);
      boxes = [];
      if (i === baits.length - 1) snap(`Everything is covered, with ${size} offers. Each choice was the largest at its moment.`, 6, i + 1);
    });
    best = true;
    boxes = rows.map((r) => ({ ...r, state: "path" }));
    snap(`Two offers would have been enough: the two rows. With twice as many seats greedy needs just one offer more, and the best is still 2. It is wrong, but the mistake grows slowly. It is never more than about ln(seats) times the best.`, 2, 2);
    return { state: {}, frames: rec.frames };
  },
};
