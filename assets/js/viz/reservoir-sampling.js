// Reservoir sampling: keep a fair sample of a stream without knowing how long
// it is. Repeating it a thousand times shows whether it was fair.
import { Recorder, cellRow, rng, inputError } from "./engine.js";

const W = 760;
const H = 380;
const TIMES = 1000;

const CODE = {
  fair: ["for each item, counted as seen:", "  if there is a free box:", "    put it in", "  else:", "    roll 0 .. seen - 1", "    if that is one of the boxes:", "      it takes that box"],
  coin: ["for each item, counted as seen:", "  if there is a free box:", "    put it in", "  else:", "    throw a coin", "    if it is heads:", "      it takes any box"],
};

let runs = 0;

function sample(n, k, rule, rand, watch = () => {}) {
  const kept = [];
  for (let item = 1; item <= n; item++) {
    let place = -1;
    let roll = null;
    if (kept.length < k) {
      place = kept.length;
    } else if (rule === "fair") {
      roll = rand.int(0, item - 1);
      if (roll < k) place = roll;
    } else {
      roll = rand.int(0, 1);
      if (roll) place = rand.int(0, k - 1);
    }
    const out = place >= 0 ? kept[place] : undefined;
    if (place >= 0) kept[place] = item;
    watch({ item, place, roll, out, kept: [...kept] });
  }
  return kept;
}

export default {
  title: "A fair choice from a stream",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "arrives now"],
    ["done", "kept"],
    ["warn", "thrown out"],
    ["muted", "gone for good"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [
    { name: "n", label: "Items", type: "number", value: 10, min: 2, max: 16, size: 4 },
    { name: "k", label: "Boxes", type: "number", value: 3, min: 1, max: 5, size: 4 },
    {
      name: "rule",
      label: "Rule",
      type: "select",
      value: "fair",
      options: [
        { value: "fair", label: "Less and less likely" },
        { value: "coin", label: "Always throw a coin" },
      ],
    },
  ],
  actions: [{ id: "many", label: "Repeat 1,000 times" }],

  setup(params) {
    const { n, k, rule } = read(params);
    const rec = recorder(n, k);
    const rand = rng(41 + runs++);
    const states = {};
    rec.snap(`Items come by, one after the other. There are only ${k} box${k === 1 ? "" : "es"}. In the end, each item shall have had the same chance to be in one. Nobody knows when the end comes.`, { code: rule, line: 1 });
    sample(n, k, rule, rand, ({ item, place, roll, out, kept }) => {
      const free = item <= k;
      let text;
      if (free) text = `Item ${item}: there is still a free box. Put it in.`;
      else if (rule === "fair") text = `Item ${item}: a chance of ${k} in ${item}. Rolled ${roll} of 0 to ${item - 1}. ${roll < k ? `That is a box. Item ${out} has to go.` : "No box has this number, so it is gone."}`;
      else text = `Item ${item}: a coin. ${place >= 0 ? `Heads, so it takes a box. Item ${out} has to go.` : "Tails, so it is gone."}`;
      if (out !== undefined) states[out] = "warn";
      rec.snap(text, { code: rule, line: free ? 3 : place >= 0 ? 7 : 6, now: item, kept, place, states: { ...states }, panels: [{ label: "Seen", value: item }] });
      if (out !== undefined) states[out] = "muted";
      states[item] = place >= 0 ? "done" : "muted";
    });
    return { state: { n, k, rule }, frames: rec.frames };
  },

  act(id, state, params) {
    if (id !== "many") return [];
    const { n, k, rule } = read(params);
    const rec = recorder(n, k);
    const rand = rng(977 + runs++);
    const counts = Array(n).fill(0);
    for (let t = 1; t <= TIMES; t++) {
      for (const item of sample(n, k, rule, rand)) counts[item - 1]++;
      if ([1, 10, 100, TIMES].includes(t)) {
        const share = Math.round((TIMES * k) / n);
        const text =
          t < TIMES
            ? `After ${t} run${t === 1 ? "" : "s"}. How often was each item in a box at the end?`
            : rule === "fair"
              ? `After ${TIMES} runs. Each item should have been kept about ${share} times, and that is what we see. The first one is no better off than the last one.`
              : n <= k
                ? "There is a box for everybody."
                : `After ${TIMES} runs. With a fair choice, each would have been kept about ${share} times. But item ${n} was kept ${counts[n - 1]} times, and item ${counts.indexOf(Math.min(...counts)) + 1} only ${Math.min(...counts)} times.`;
        rec.snap(text, { code: rule, line: 1, counts: [...counts], share: (t * k) / n, panels: [{ label: "Runs", value: t }] });
      }
    }
    return rec.frames;
  },
};

function read(params) {
  const n = Math.round(Number(params.n));
  const k = Math.round(Number(params.k));
  if (!(n >= 2 && n <= 16)) throw inputError("Between 2 and 16 items, please.");
  if (!(k >= 1 && k <= 5)) throw inputError("Between 1 and 5 boxes, please.");
  return { n, k, rule: params.rule === "coin" ? "coin" : "fair" };
}

function recorder(n, k) {
  const size = Math.min(38, (W - 80) / n - 6);
  const x0 = (W - n * (size + 6) + 6) / 2;
  const box = 58;
  const bx = (W - k * (box + 14) + 14) / 2;
  return new Recorder(({ now = 0, kept = [], place = -1, states = {}, counts = null, share = 0 } = {}) => {
    const scene = [];
    const numbers = Array.from({ length: n }, (_, i) => i + 1);
    if (counts) {
      const top = Math.max(...counts, share * 1.4, 1);
      const base = 300;
      const high = 220;
      counts.forEach((c, i) => {
        const h = Math.max(1, (c / top) * high);
        const x = x0 + i * (size + 6) + size / 2;
        scene.push({ k: "node", id: `bar${i}`, shape: "rect", x, y: base - h / 2, w: size - 4, h, label: "", state: "done" });
        scene.push({ k: "text", id: `n${i}`, x, y: base - 14, text: String(c), anchor: "middle" });
      });
      const y = base - (share / top) * high;
      scene.push({ k: "path", id: "fair", points: [[x0 - 14, y], [x0 + n * (size + 6) + 8, y]], state: "active", width: 2 });
      scene.push({ k: "text", id: "ft", x: x0 - 18, y, text: "fair", anchor: "end", variant: "muted" });
      scene.push(...cellRow(numbers, { id: "s", x: x0, y: base + 34, size, gap: 6, showIndex: false }).prims);
      return scene;
    }
    scene.push({ k: "text", id: "st", x: x0, y: 40, text: "the stream", anchor: "start", variant: "muted" });
    scene.push(...cellRow(numbers.map((v) => (v <= now ? v : "")), { id: "s", x: x0, y: 80, size, gap: 6, showIndex: false, states: { ...Object.fromEntries(numbers.map((v) => [v - 1, v === now ? "active" : states[v]])) } }).prims);
    scene.push({ k: "text", id: "bt", x: bx, y: 206, text: "the boxes", anchor: "start", variant: "muted" });
    scene.push(...cellRow(Array.from({ length: k }, (_, i) => kept[i] ?? ""), { id: "b", x: bx, y: 256, size: box, gap: 14, states: Object.fromEntries(kept.map((_, i) => [i, i === place ? "active" : "done"])) }).prims);
    if (now && place >= 0) {
      scene.push({ k: "edge", id: "drop", x1: x0 + (now - 1) * (size + 6) + size / 2, y1: 80 + size / 2 + 4, x2: bx + place * (box + 14) + box / 2, y2: 256 - box / 2 - 5, arrow: true, state: "active" });
    }
    return scene;
  });
}
