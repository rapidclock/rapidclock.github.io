// Radix sort, last digit first: throw the numbers into ten boxes, collect
// them again, and repeat with the next digit.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 760;
const H = 440;
const S = [46, 30];
const TOP = 60;
const FLOOR = 372;

const CODE = ["sort(values):", "  for digit, last one first:", "    for value in values:", "      put it at the end of", "      the box of its digit", "    collect the boxes,", "      from 0 to 9"];

export default {
  title: "Radix sort",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "being moved"],
    ["path", "in a box"],
    ["done", "sorted by the digits so far"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [{ name: "values", label: "Values, 0 to 999", value: "170 45 75 90 802 24 2 66 175", size: 34 }],

  setup(params) {
    const input = parseNumbers(params.values, { min: 0, max: 999, limit: 11 });
    if (input.length < 2) throw inputError("Type at least two numbers from 0 to 999.");
    let row = input.map((v, id) => ({ v, id }));
    const n = row.length;
    const digits = String(Math.max(...input)).length;
    const names = ["last digit", "second digit from the right", "third digit from the right"];
    const boxes = Array.from({ length: 10 }, () => []);
    const boxW = (W - 40) / 10;
    const rowX = (i) => W / 2 + (i - (n - 1) / 2) * (S[0] + 12);

    const rec = new Recorder(({ states = {}, items = [] } = {}) => {
      const scene = [];
      for (let b = 0; b < 10; b++) {
        scene.push({ k: "path", id: `box${b}`, points: [[24 + b * boxW, FLOOR - 200], [24 + b * boxW, FLOOR + 20], [24 + (b + 1) * boxW - 8, FLOOR + 20], [24 + (b + 1) * boxW - 8, FLOOR - 200]], state: "muted", width: 2 });
        scene.push({ k: "text", id: `bl${b}`, x: 20 + (b + 0.5) * boxW, y: FLOOR + 44, text: String(b), anchor: "middle", variant: "title", size: 16 });
        boxes[b].forEach((it, k) => scene.push({ k: "node", id: `n${it.id}`, shape: "rect", x: 20 + (b + 0.5) * boxW, y: FLOOR - k * (S[1] + 6), w: S[0], h: S[1], label: show(it.v), state: states[it.id] ?? "path" }));
      }
      items.forEach((it, i) => it && scene.push({ k: "node", id: `n${it.id}`, shape: "rect", x: rowX(i), y: TOP, w: S[0], h: S[1], label: show(it.v), state: states[it.id] }));
      return scene;
    });
    // in the boxes and in the row, zeros in front make all numbers equally long
    const show = (v) => String(v).padStart(digits, "0");
    let moves = 0;
    const snap = (text, line, o = {}) => rec.snap(text, { line, panels: [{ label: "Moves", value: moves }, { label: "Comparisons", value: 0 }], ...o });

    snap(`${n} numbers. Zeros in front make them equally long. Now sort by one digit at a time, and begin with the last one.`, 1, { items: row });
    for (let d = 0; d < digits; d++) {
      const digit = (v) => Math.floor(v / 10 ** d) % 10;
      const items = [...row];
      snap(`Now only the ${names[d]} counts.`, 2, { items: [...items] });
      row.forEach((it, i) => {
        items[i] = null;
        const b = digit(it.v);
        boxes[b].push(it);
        moves++;
        snap(`${show(it.v)} has the digit ${b} there. Put it into box ${b}${boxes[b].length > 1 ? ", on top of what is there already" : ""}.`, 4, { items: [...items], states: { [it.id]: "active" } });
      });
      row = boxes.flat();
      moves += n;
      boxes.forEach((b) => (b.length = 0));
      snap(
        d === digits - 1
          ? `Collect them, box by box, from the bottom up. This was the first digit of all, so everything is sorted. ${moves} moves, and no two numbers were ever compared.`
          : `Collect them, box by box, from the bottom up. Now they are sorted by the last ${d === 0 ? "digit" : `${d + 1} digits`}. Where that is equal, the order from before is kept.`,
        6,
        { items: row, states: Object.fromEntries(row.map((it) => [it.id, "done"])) },
      );
    }
    return { state: { row: row.map((it) => it.v) }, frames: rec.frames };
  },
};
