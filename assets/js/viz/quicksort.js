// Quicksort with three zones: smaller, equal, larger. Also shows quickselect,
// which goes on in only one of the zones.
import { Recorder, cellRow, pointer, parseNumbers, rng, inputError } from "./engine.js";

const W = 760;
const H = 300;
const Y = 140;

const CODE = {
  sort: ["sort(part):", "  if one value or none: done", "  pivot = one of the values", "  for each value:", "    smaller: swap to the left", "    larger: swap to the right", "    equal: leave it", "  sort(the smaller ones)", "  sort(the larger ones)"],
  select: ["kth(part, k):", "  pivot = one of the values", "  for each value:", "    smaller: swap to the left", "    larger: swap to the right", "    equal: leave it", "  k in the middle zone: found", "  else go on with the zone", "  in which place k lies"],
};

export default {
  title: "Quicksort and quickselect",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "looking at"],
    ["path", "smaller"],
    ["done", "equal, or in its place"],
    ["compare", "larger"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [
    {
      name: "mode",
      label: "Do",
      type: "select",
      value: "sort",
      options: [
        { value: "sort", label: "Sort everything" },
        { value: "select", label: "Only find the middle value" },
      ],
    },
    { name: "values", label: "Values", value: "38 27 43 3 9 82 10 27 51", size: 30 },
    {
      name: "pivot",
      label: "Pivot",
      type: "select",
      value: "random",
      options: [
        { value: "random", label: "A random one" },
        { value: "first", label: "Always the first" },
      ],
    },
  ],

  setup(params) {
    const a = parseNumbers(params.values, { limit: 12 });
    if (a.length < 2) throw inputError("Type at least two numbers.");
    const items = a.map((v, i) => ({ v, id: i }));
    const n = items.length;
    const mode = params.mode === "select" ? "select" : "sort";
    const goal = n >> 1;
    const rand = rng(n * 7 + a.reduce((s, v) => s + v, 0));
    const size = 44;
    const gap = 8;
    const left = (W - n * (size + gap)) / 2;
    const fixed = new Set();
    let compared = 0;
    let depth = 0;
    let deepest = 0;

    const rec = new Recorder(({ lo = 0, hi = n, small = null, i = null, large = null, pivot = null } = {}) => {
      const states = {};
      items.forEach((_, k) => {
        if (fixed.has(k)) states[k] = "done";
        else if (k < lo || k >= hi) states[k] = "muted";
        else if (small != null) states[k] = k < small ? "path" : k < Math.min(i ?? large, large) ? "done" : k >= large ? "compare" : k === i ? "active" : undefined;
      });
      const scene = cellRow(items.map((it) => it.v), { id: "v", x: left, y: Y, size, gap, states, keys: items.map((it) => it.id) }).prims;
      if (hi - lo > 0 && hi - lo < n) scene.push({ k: "box", id: "range", x: left + lo * (size + gap) - gap / 2, y: Y - size / 2 - 8, w: (hi - lo) * (size + gap), h: size + 34, state: "dashed" });
      if (pivot != null) scene.push({ k: "text", id: "pv", x: W / 2, y: 40, text: `pivot: ${pivot}`, anchor: "middle", variant: "title", size: 17 });
      const at = (k) => left + k * (size + gap) + size / 2;
      if (i != null && i < large) scene.push(...pointer("i", "look", at(i), Y - size / 2 - 8, { state: "active" }));
      if (mode === "select") scene.push(...pointer("k", `place ${goal}`, at(goal), Y + size / 2 + 36, { below: true, state: "compare" }));
      return scene;
    });
    const panels = () => [{ label: "Comparisons", value: compared }, { label: "Deepest level", value: deepest }];
    const snap = (text, line, o = {}) => rec.snap(text, { code: mode, line, panels: panels(), ...o });
    const swap = (x, y) => ([items[x], items[y]] = [items[y], items[x]]);

    const partition = (lo, hi, pivot) => {
      const L = mode === "sort" ? 5 : 4;
      let small = lo;
      let i = lo;
      let large = hi;
      while (i < large) {
        compared++;
        const v = items[i].v;
        const before = { lo, hi, small, i, large, pivot };
        if (v < pivot) {
          snap(`${v} is smaller than ${pivot}. Swap it to the end of the left zone.`, L, before);
          swap(small++, i++);
        } else if (v > pivot) {
          snap(`${v} is larger than ${pivot}. Swap it to the front of the right zone. What comes from there has not been looked at yet, so stay here.`, L + 1, before);
          swap(--large, i);
        } else {
          snap(`${v} is equal to the pivot. It stays in the middle.`, L + 2, before);
          i++;
        }
      }
      snap(`Three zones: ${small - lo} smaller, ${large - small} equal, ${hi - large} larger. The middle zone has reached its final place.`, L + 2, { lo, hi, small, i: large, large, pivot });
      for (let k = small; k < large; k++) fixed.add(k);
      return [small, large];
    };
    const choose = (lo, hi) => items[params.pivot === "first" ? lo : rand.int(lo, hi - 1)].v;

    if (mode === "sort") {
      snap("Sort these. No second array is needed: everything happens by swapping.", 1);
      const sort = (lo, hi) => {
        if (hi - lo < 1) return;
        depth++;
        deepest = Math.max(deepest, depth);
        if (hi - lo === 1) {
          fixed.add(lo);
          snap(`${items[lo].v} is alone. One value is always sorted.`, 2, { lo, hi });
        } else {
          const p = choose(lo, hi);
          snap(`Choose a pivot among these ${hi - lo} values: ${p}.`, 3, { lo, hi, pivot: p });
          const [s, l] = partition(lo, hi, p);
          sort(lo, s);
          sort(l, hi);
        }
        depth--;
      };
      sort(0, n);
      snap(`Sorted, with ${compared} comparisons. The deepest level was ${deepest}.`, 9);
    } else {
      snap(`Which value would be at place ${goal}, in the middle, if everything were sorted? Find out without sorting.`, 1);
      let lo = 0;
      let hi = n;
      for (;;) {
        depth++;
        deepest = depth;
        const p = choose(lo, hi);
        snap(`Choose a pivot among these ${hi - lo} values: ${p}.`, 2, { lo, hi, pivot: p });
        const [s, l] = partition(lo, hi, p);
        if (goal < s) {
          snap(`Place ${goal} lies in the left zone. The other ${hi - s} values are of no interest any more.`, 8, { lo, hi: s });
          hi = s;
        } else if (goal >= l) {
          snap(`Place ${goal} lies in the right zone. The other ${l - lo} values are of no interest any more.`, 8, { lo: l, hi });
          lo = l;
        } else break;
      }
      snap(`Place ${goal} lies in the middle zone, so the answer is ${items[goal].v}. It took ${compared} comparisons, and the rest is still not sorted.`, 7, { lo: goal, hi: goal + 1 });
    }
    return { state: { items: items.map((it) => it.v), goal }, frames: rec.frames };
  },
};
