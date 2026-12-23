// Merge sort, level by level: cut the row in halves until every piece is one
// value, then merge neighbours. Every level stays on screen.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 760;
const ROW = 78;
const TOP = 46;
const S = 40;

const CODE = [
  "sort(values):",
  "  if one value: return it",
  "  left  = sort(first half)",
  "  right = sort(second half)",
  "  while both have values:",
  "    take the smaller front",
  "    (equal: the left one)",
  "  take what is left over",
];

export default {
  title: "Merge sort",
  size: [W, TOP + ROW * 4 + 10],
  layout: "wide",
  legend: [
    ["compare", "the two fronts"],
    ["active", "just taken"],
    ["done", "sorted piece"],
    ["muted", "already taken"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [{ name: "values", label: "Values", value: "38 27 43 3 9 82 10 27", size: 28 }],

  setup(params) {
    const input = parseNumbers(params.values, { limit: 8 });
    if (input.length < 2) throw inputError("Type at least two numbers.");
    const n = input.length;
    const items = input.map((v, i) => ({ v, id: i, twin: input.indexOf(v) !== i || input.lastIndexOf(v) !== i }));
    // twins get a letter, so that the reader can see which one comes first
    const seen = {};
    items.forEach((it) => {
      if (it.twin) {
        seen[it.v] = (seen[it.v] ?? 0) + 1;
        it.mark = "abcdefgh"[seen[it.v] - 1];
      }
    });
    const levels = [];
    const build = (lo, hi, d) => {
      const node = { lo, hi, d, cells: items.slice(lo, hi), states: {}, shown: false };
      (levels[d] ??= []).push(node);
      if (hi - lo > 1) {
        const mid = (lo + hi) >> 1;
        node.kids = [build(lo, mid, d + 1), build(mid, hi, d + 1)];
      }
      return node;
    };
    const root = build(0, n, 0);
    root.shown = true;
    let compared = 0;
    const depth = levels.length;

    const rec = new Recorder(() => {
      const scene = [];
      const gapAt = (d) => 10 + (depth - d) * 4;
      for (const level of levels) {
        for (const node of level) {
          if (!node.shown) continue;
          const y = TOP + node.d * ROW;
          // every value keeps its column; pieces move apart a little
          const shift = (i) => i * (S + 8) + pieceShift(node);
          const x0 = W / 2 - (n * (S + 8)) / 2;
          node.cells.forEach((it, k) => {
            if (!it) {
              scene.push({ k: "node", id: `e${node.d}-${node.lo}-${k}`, shape: "rect", x: x0 + shift(node.lo + k) + S / 2, y, w: S, h: S, label: "", state: "ghost" });
              return;
            }
            scene.push({ k: "node", id: `c${node.d}-${node.lo}-${k}`, shape: "rect", x: x0 + shift(node.lo + k) + S / 2, y, w: S, h: S, label: it.v, state: node.states[k], sub: it.mark ?? "", subPos: "below" });
          });
          if (node.kids?.[0].shown) {
            const cx = x0 + shift(node.lo) + ((node.hi - node.lo) * (S + 8) - 8) / 2;
            for (const kid of node.kids) {
              const kx = x0 + kid.lo * (S + 8) + pieceShift(kid) + ((kid.hi - kid.lo) * (S + 8) - 8) / 2;
              scene.push({ k: "edge", id: `l${kid.d}-${kid.lo}`, x1: cx, y1: y + S / 2 + 12, x2: kx, y2: y + ROW - S / 2 - 4, state: "muted" });
            }
          }
        }
      }
      return scene;
      function pieceShift(node) {
        const all = levels[node.d];
        const i = all.indexOf(node);
        return (i - (all.length - 1) / 2) * gapAt(node.d) * 0.9;
      }
    });
    const snap = (text, line) => rec.snap(text, { line, panels: [{ label: "Comparisons", value: compared }] });

    snap(`${n} values. Merging needs sorted pieces, and a piece with one value is always sorted. So first cut everything into single values.`, 1);
    for (let d = 1; d < depth; d++) {
      levels[d].forEach((node) => (node.shown = true));
      snap(d === depth - 1 ? "Now every piece has a single value. Each of them is sorted, all by itself. From here on we go back up." : "Cut every piece in the middle.", 3);
    }
    const merge = (node) => {
      if (!node.kids) {
        node.states = { 0: "done" };
        return;
      }
      const [a, b] = node.kids;
      merge(a);
      merge(b);
      node.cells = new Array(node.hi - node.lo).fill(null);
      node.states = {};
      let i = 0;
      let j = 0;
      const fronts = () => {
        a.states = Object.fromEntries(a.cells.map((_, k) => [k, k < i ? "muted" : k === i ? "compare" : "done"]));
        b.states = Object.fromEntries(b.cells.map((_, k) => [k, k < j ? "muted" : k === j ? "compare" : "done"]));
      };
      for (let k = 0; k < node.cells.length; k++) {
        fronts();
        const x = a.cells[i];
        const y = b.cells[j];
        let text;
        let line = 6;
        let from;
        if (x && y) {
          compared++;
          from = y.v < x.v ? "b" : "a";
          text = x.v === y.v ? `${x.v} and ${y.v} are equal. Take the one from the left, so that equal values keep their order.` : `The fronts are ${x.v} and ${y.v}. The smaller one is ${Math.min(x.v, y.v)}.`;
          if (x.v === y.v) line = 7;
        } else {
          from = x ? "a" : "b";
          text = `One side is empty. Take what is left on the other: ${(x ?? y).v}.`;
          line = 8;
        }
        node.cells[k] = from === "a" ? a.cells[i++] : b.cells[j++];
        node.states = Object.fromEntries(node.cells.map((_, q) => [q, q < k ? "done" : q === k ? "active" : undefined]));
        snap(text, line);
      }
      a.states = Object.fromEntries(a.cells.map((_, k) => [k, "muted"]));
      b.states = Object.fromEntries(b.cells.map((_, k) => [k, "muted"]));
      node.states = Object.fromEntries(node.cells.map((_, k) => [k, "done"]));
    };
    merge(root);
    snap(`Sorted, with ${compared} comparisons. There are ${depth - 1} levels of merging, and on each of them every value is moved once.`, 8);
    return { state: { compared, result: root.cells.map((c) => c.v) }, frames: rec.frames };
  },
};
