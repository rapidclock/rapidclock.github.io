// Binary search as "find the border": everything left of `low` is too small,
// everything from `high` on is large enough, and in between nobody knows yet.
import { Recorder, cellRow, pointer, parseNumbers, inputError } from "./engine.js";

const W = 760;
const H = 300;
const Y = 130;

const CODE = {
  first: ["first_at_least(x):", "  low, high = 0, n", "  while low < high:", "    middle = (low+high) // 2", "    if values[middle] >= x:", "      high = middle", "    else:", "      low = middle + 1", "  return low"],
  after: ["first_above(x):", "  low, high = 0, n", "  while low < high:", "    middle = (low+high) // 2", "    if values[middle] > x:", "      high = middle", "    else:", "      low = middle + 1", "  return low"],
};

export default {
  title: "Binary search: where is the border?",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "looking here"],
    ["muted", "too small"],
    ["done", "large enough"],
    ["path", "nobody knows yet"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [
    {
      name: "mode",
      label: "Look for",
      type: "select",
      value: "first",
      options: [
        { value: "first", label: "The first value that is at least x" },
        { value: "after", label: "The first value that is above x" },
      ],
    },
    { name: "values", label: "Sorted values", value: "2 5 8 12 16 23 23 23 38 41 56 60 72 85 91", size: 34 },
    { name: "x", label: "x", type: "number", value: 23, size: 5 },
  ],

  setup(params) {
    const values = parseNumbers(params.values, { limit: 17 }).sort((a, b) => a - b);
    const x = Number(params.x);
    if (!Number.isFinite(x)) throw inputError("Type a number for x.");
    const mode = params.mode === "after" ? "after" : "first";
    const fits = (v) => (mode === "first" ? v >= x : v > x);
    const wish = mode === "first" ? `at least ${x}` : `above ${x}`;
    const n = values.length;
    const size = Math.min(42, Math.floor((W - 60) / (n + 1)) - 5);
    const gap = 5;
    const left = (W - (n + 1) * (size + gap)) / 2;
    const at = (i) => left + i * (size + gap) + size / 2;
    let low = 0;
    let high = n;
    let looks = 0;

    const rec = new Recorder(({ middle = null, end = false } = {}) => {
      const states = values.map((_, i) => (i === middle ? "active" : i < low ? "muted" : i >= high ? "done" : "path"));
      const scene = cellRow(values, { id: "v", x: left, y: Y, size, gap, states }).prims;
      if (end) {
        const w = size + gap;
        scene.push({ k: "path", id: "border", points: [[left + low * w - gap / 2, Y - size / 2 - 14], [left + low * w - gap / 2, Y + size / 2 + 26]], state: "active", width: 4 });
        scene.push({ k: "text", id: "ans", x: left + low * w - gap / 2, y: Y - size / 2 - 24, text: `border: ${low}`, state: "active", anchor: "middle" });
      } else {
        if (middle != null) scene.push(...pointer("m", `middle=${middle}`, at(middle), Y - size / 2, { state: "active" }));
        scene.push(...pointer("lo", `low=${low}`, at(low), Y + size / 2 + 22, { below: true, state: "compare" }));
        const h = pointer("hi", `high=${high}`, at(high), Y + size / 2 + (Math.abs(at(high) - at(low)) < 70 ? 62 : 22), { below: true, state: "compare" });
        scene.push(...h);
      }
      return scene;
    });
    const panels = () => [
      { label: "Values looked at", value: looks },
      { label: "Still possible", value: high - low + 1 },
    ];
    const snap = (text, o) => rec.snap(text, { code: mode, panels: panels(), ...o });

    snap(`Where is the first value ${wish}? It could be at any of the ${n} places, or nowhere. "Nowhere" is place ${n}, just behind the last one. So there are ${n + 1} possible answers.`, { line: 2 });
    while (low < high) {
      const middle = (low + high) >> 1;
      looks++;
      const v = values[middle];
      snap(`Look in the middle, at place ${middle}. Is ${v} ${wish}?`, { line: 5, middle });
      if (fits(v)) {
        high = middle;
        snap(`Yes. So everything to the right is large enough as well. The border is at ${middle} or further left.`, { line: 6, middle });
      } else {
        low = middle + 1;
        snap(`No. So everything to the left is too small as well. The border is at ${low} or further right.`, { line: 8, middle });
      }
    }
    snap(
      low === n
        ? `Only one answer is left: ${n}. No value is ${wish}. It took ${looks} looks.`
        : `Only one answer is left: ${low}. The first value ${wish} is ${values[low]}. It took ${looks} looks. Going through from the left would have taken ${low + 1}.`,
      { line: 9, end: true },
    );
    return { state: {}, frames: rec.frames };
  },
};
