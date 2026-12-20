// Fenwick tree (binary indexed tree): each slot i stores the sum of the
// last lowbit(i) elements ending at i. Shown as bars over the array.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 720;
const N = 8;
const COL = 74;
const X0 = (W - COL * N) / 2 + COL / 2;
const lowbit = (i) => i & -i;
const bin = (i) => i.toString(2).padStart(4, "0");
const colX = (i) => X0 + (i - 1) * COL; // 1-based

function build(a) {
  const t = Array(N + 1).fill(0);
  for (let i = 1; i <= N; i++) {
    t[i] += a[i];
    const j = i + lowbit(i);
    if (j <= N) t[j] += t[i];
  }
  return t;
}

function draw(s, marks = {}) {
  const scene = [];
  const rowY = (i) => 236 - Math.log2(lowbit(i)) * 50;
  for (let i = 1; i <= N; i++) {
    const lo = i - lowbit(i) + 1;
    const x1 = colX(lo) - COL / 2 + 4;
    const x2 = colX(i) + COL / 2 - 4;
    scene.push({ k: "node", id: `t${i}`, shape: "rect", x: (x1 + x2) / 2, y: rowY(i), w: x2 - x1, h: 34, label: s.t[i], state: marks.t?.[i] });
    scene.push({ k: "text", id: `tl${i}`, x: x1 + 6, y: rowY(i) - 24, text: `t[${i}] = sum of ${lo === i ? `a[${i}]` : `a[${lo}..${i}]`}`, anchor: "start", variant: "muted", size: 11 });
  }
  for (let i = 1; i <= N; i++) {
    scene.push({ k: "node", id: `a${i}`, shape: "rect", x: colX(i), y: 300, w: 44, h: 34, label: s.a[i], state: marks.a?.[i], sub: "" });
    scene.push({ k: "text", id: `ai${i}`, x: colX(i), y: 336, text: `${i} = ${bin(i)}`, variant: "mono", size: 11 });
  }
  scene.push({ k: "text", id: "al", x: 10, y: 300, text: "a", anchor: "start", variant: "title" });
  return scene;
}

const CODE = {
  prefix: ["prefix_sum(i):  # a[1] + ... + a[i]", "  total = 0", "  while i > 0:", "    total += t[i]", "    i -= i & -i   # drop the lowest 1 bit", "  return total"],
  add: ["add(i, delta):", "  while i <= n:", "    t[i] += delta", "    i += i & -i   # next slot that covers i"],
};

export default {
  title: "Fenwick tree",
  size: [W, 350],
  legend: [
    ["active", "slot being used"],
    ["done", "already added"],
    ["path", "range covered"],
    ["new", "updated"],
  ],
  code: CODE,
  fields: [
    { name: "i", label: "Index (1 to 8)", type: "number", value: "7", action: "prefix" },
    { name: "d", label: "Add", type: "number", value: "5", action: "add" },
  ],
  actions: [
    { id: "prefix", label: "Prefix sum up to index", primary: true },
    { id: "add", label: "Add to index" },
  ],
  runLabel: "Reset",

  setup() {
    const a = [0, 5, 3, 7, 2, 9, 4, 6, 1];
    const state = { a, t: build(a) };
    const rec = new Recorder(() => draw(state));
    rec.snap("Each bar t[i] holds the sum of a stretch of the array ending at i. The stretch length is the lowest 1 bit of i: index 6 = 0110 covers 2 cells, index 8 = 1000 covers 8.", { code: "prefix" });
    return { state, frames: rec.frames };
  },

  act(id, s, params) {
    let marks = {};
    const rec = new Recorder(() => draw(s, marks));
    const i0 = parseNumbers(params.i, { limit: 1 })[0];
    if (i0 == null || i0 < 1 || i0 > N) throw inputError("Pick an index between 1 and 8.");
    if (id === "prefix") {
      let i = i0;
      let total = 0;
      const t = {};
      const a = {};
      for (let k = 1; k <= i0; k++) a[k] = "path";
      marks = { t, a };
      rec.snap(`Prefix sum of a[1..${i0}]. Start at t[${i0}].`, { code: "prefix", line: 2 });
      while (i > 0) {
        t[i] = "active";
        total += s.t[i];
        const lo = i - lowbit(i) + 1;
        rec.snap(`Add t[${i}] = ${s.t[i]} (covers a[${lo}..${i}]). Total ${total}.`, { code: "prefix", line: 4, panels: [{ label: "i in binary", value: bin(i) }, { label: "Total", value: total }] });
        t[i] = "done";
        const next = i - lowbit(i);
        if (next > 0) rec.snap(`Drop the lowest 1 bit: ${bin(i)} → ${bin(next)}. Jump to t[${next}], which covers the stretch just before.`, { code: "prefix", line: 5, panels: [{ label: "i in binary", value: bin(next) }, { label: "Total", value: total }] });
        i = next;
      }
      rec.snap(`Done: ${total}. The number of steps is the number of 1 bits in ${i0} (${bin(i0)}), never more than log2 n + 1.`, { code: "prefix", line: 6, panels: [{ label: "Total", value: total }] });
      return rec.frames;
    }
    if (id === "add") {
      const d = parseNumbers(params.d, { limit: 1 })[0];
      if (d == null) throw inputError("Type an amount to add.");
      s.a[i0] += d;
      const t = {};
      marks = { t, a: { [i0]: "new" } };
      rec.snap(`Add ${d} to a[${i0}]. Every bar that covers index ${i0} must grow by ${d}.`, { code: "add", line: 1 });
      let i = i0;
      while (i <= N) {
        s.t[i] += d;
        t[i] = "new";
        const next = i + lowbit(i);
        rec.snap(`t[${i}] += ${d}.${next <= N ? ` Add the lowest 1 bit: ${bin(i)} → ${bin(next)}, the next bar up that also covers ${i0}.` : " Past the end, stop."}`, { code: "add", line: 3, panels: [{ label: "i in binary", value: bin(i) }] });
        i = next;
      }
      return rec.frames;
    }
    return [];
  },
};
