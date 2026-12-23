// One byte as a row of eight switches: read a number, count, combine two rows,
// push a row sideways, and turn a number into its negative.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 300;
const N = 8;
const SIZE = 46;
const GAP = 8;
const X0 = 128;
const PLACES = Array.from({ length: N }, (_, i) => N - 1 - i); // 7 on the left, 0 on the right

const x = (place) => X0 + (N - 1 - place) * (SIZE + GAP) + SIZE / 2;
const bit = (v, place) => Math.floor(v / 2 ** place) % 2;
const text = (v, width = N) => v.toString(2).padStart(width, "0");

const CODE = {
  read: ["for each place, from the left:", "  if its worth still fits:", "    write 1, take it away", "  else: write 0"],
  count: ["start at place 0", "while the place holds a 1:", "  write 0, go one to the left", "write 1"],
  and: ["result = a & b", "  1 where both have a 1"],
  or: ["result = a | b", "  1 where one of them has a 1"],
  xor: ["result = a ^ b", "  1 where they differ"],
  right: ["result = a >> k", "  same as a // 2ᵏ", "rest = a & (2ᵏ - 1)", "  same as a % 2ᵏ"],
  left: ["result = a << k", "  same as a * 2ᵏ"],
  negative: ["turned = ~a", "minus = turned + 1", "lowest = a & minus"],
};

function row(id, y, label, digits, { states = {}, value } = {}) {
  const prims = [{ k: "text", id: `${id}-name`, x: 14, y, text: label, anchor: "start", variant: "mono", size: 15 }];
  for (const p of PLACES) {
    const d = digits[p];
    prims.push({ k: "node", id: `${id}${p}`, shape: "rect", x: x(p), y, w: SIZE, h: 36, label: d == null ? "" : String(d), state: states[p] || (d === 1 ? undefined : "ghost") });
  }
  if (value != null) prims.push({ k: "text", id: `${id}-value`, x: X0 + N * (SIZE + GAP) + 8, y, text: `= ${value}`, anchor: "start", variant: "title", size: 16 });
  return prims;
}

function head(states = {}) {
  const prims = [
    { k: "text", id: "h-place", x: 14, y: 26, text: "place", anchor: "start", variant: "muted" },
    { k: "text", id: "h-worth", x: 14, y: 50, text: "worth", anchor: "start", variant: "muted" },
  ];
  for (const p of PLACES) {
    prims.push({ k: "text", id: `hp${p}`, x: x(p), y: 26, text: String(p), variant: "muted" });
    prims.push({ k: "text", id: `hw${p}`, x: x(p), y: 50, text: String(2 ** p), variant: states[p] ? "pointer" : undefined });
  }
  return prims;
}

const digitsOf = (v) => Object.fromEntries(PLACES.map((p) => [p, bit(v, p)]));
const ROWS = [92, 142, 192, 242];

function number(raw, name) {
  const v = Number(raw);
  if (!Number.isInteger(v) || v < 0 || v > 255) throw inputError(`${name} must be a whole number from 0 to 255, so that it fits into eight places.`);
  return v;
}

const TASKS = {
  read({ a }) {
    const digits = {};
    const states = {};
    let left = a;
    let at = null;
    const sum = () => PLACES.filter((p) => digits[p]).map((p) => 2 ** p).join(" + ");
    const rec = new Recorder(() => [
      ...head(at == null ? {} : { [at]: true }),
      ...row("a", ROWS[0], `${a}`, digits, { states }),
      { k: "text", id: "sum", x: X0 + (N * (SIZE + GAP) - GAP) / 2, y: ROWS[1] + 10, text: sum() + (at == null && sum() ? ` = ${a}` : ""), variant: "title", size: 18 },
    ]);
    const snap = (caption, line) => rec.snap(caption, { code: "read", line, panels: [{ label: "Still to place", value: left }] });
    snap(`Write ${a} with the places 128, 64, 32 and so on. Begin with the largest one.`, 1);
    for (const p of PLACES) {
      at = p;
      const worth = 2 ** p;
      if (left >= worth) {
        digits[p] = 1;
        left -= worth;
        states[p] = "new";
        snap(`${worth} fits. Write a 1, and ${left} ${left === 1 ? "is" : "are"} left.`, 3);
      } else {
        digits[p] = 0;
        snap(`${worth} does not fit into ${left}. Write a 0.`, 4);
      }
      delete states[p];
    }
    at = null;
    snap(`${a} is <strong>${text(a)}</strong>. There is no other way to write it, because each place is worth more than all the places to its right together.`, null);
    return rec.frames;
  },

  count({ a }) {
    let v = a;
    const digits = digitsOf(v);
    const states = {};
    const rec = new Recorder(() => [...head(), ...row("a", ROWS[0], "", digits, { states, value: PLACES.reduce((s, p) => s + digits[p] * 2 ** p, 0) })]);
    rec.snap(`This is ${a}. Add 1, and add 1 again, four times in all.`, { code: "count", line: 1 });
    for (let k = 0; k < 4; k++) {
      let p = 0;
      while (p < N && digits[p] === 1) {
        digits[p] = 0;
        states[p] = "compare";
        p++;
        rec.snap(p < N ? `Place ${p - 1} holds a 1 and cannot hold more. It goes back to 0, and place ${p} takes over.` : "All eight places were full, and there is no ninth. <strong>The row starts again at 0</strong>, like a clock at midnight.", { code: "count", line: 3 });
      }
      if (p < N) {
        digits[p] = 1;
        states[p] = "new";
      }
      v = (v + 1) % 256;
      rec.snap(p < N ? `Place ${p} holds a 0, so it becomes 1. Now the row says ${v}.` : `So 255 + 1 is 0 here. One step <em>back</em> from 0 is 255, and that is how a computer writes −1.`, { code: "count", line: 4 });
      for (const q of PLACES) delete states[q];
    }
    return rec.frames;
  },

  combine({ a, b, op }) {
    const rule = { and: (p, q) => p & q, or: (p, q) => p | q, xor: (p, q) => p ^ q }[op];
    const sign = { and: "&", or: "|", xor: "^" }[op];
    const why = {
      and: (p, q) => (p & q ? "both are 1" : "not both are 1"),
      or: (p, q) => (p | q ? "at least one is 1" : "neither is 1"),
      xor: (p, q) => (p ^ q ? "they differ" : "they are the same"),
    }[op];
    const out = {};
    let states = {};
    const rec = new Recorder(() => [
      ...head(),
      ...row("a", ROWS[0], "a", digitsOf(a), { states, value: a }),
      ...row("b", ROWS[1], "b", digitsOf(b), { states, value: b }),
      ...row("r", ROWS[2] + 14, `a ${sign} b`, out, { states: Object.fromEntries(Object.keys(states).map((p) => [p, "new"])), value: Object.keys(out).length === N ? PLACES.reduce((s, p) => s + out[p] * 2 ** p, 0) : null }),
    ]);
    rec.snap("Look at one place at a time. <strong>No place cares about its neighbours</strong>, and nothing is carried over.", { code: op, line: 1 });
    for (const p of [...PLACES].reverse()) {
      out[p] = rule(bit(a, p), bit(b, p));
      states = { [p]: "active" };
      rec.snap(`Place ${p}: ${bit(a, p)} and ${bit(b, p)}, ${why(bit(a, p), bit(b, p))}. Write ${out[p]}.`, { code: op, line: 2 });
    }
    states = {};
    const r = rule(a, b);
    rec.snap(`${a} ${sign} ${b} is ${r}. The machine does all places in one step.${op === "xor" ? ` Now combine ${r} with ${b} again, and you get ${a} back.` : ""}`, { code: op, line: null });
    return rec.frames;
  },

  shift({ a, k, way }) {
    let v = a;
    let fell = "";
    let states = {};
    const rec = new Recorder(() => [...head(), ...row("a", ROWS[0], "a", digitsOf(a), { value: a }), ...row("r", ROWS[1] + 14, way === "right" ? "a >> k" : "a << k", digitsOf(v), { states, value: v })]);
    const snap = (caption, line) => rec.snap(caption, { code: way, line, panels: way === "right" ? [{ label: "Fell off", value: fell || "nothing" }] : null });
    snap(`Push the whole row ${k} place${k === 1 ? "" : "s"} to the ${way}, one after the other.`, 1);
    for (let i = 1; i <= k; i++) {
      if (way === "right") {
        fell = String(v % 2) + fell;
        v = Math.floor(v / 2);
        states = { 7: "new" };
        snap(`Every bit moves one place to the right, so it is worth half as much. The last one, a ${fell[0]}, falls off.`, 2);
      } else {
        const lost = v >= 128;
        v = (v * 2) % 256;
        states = { 0: "new" };
        snap(`Every bit moves one place to the left, so it is worth twice as much. A 0 comes in on the right.${lost ? " And a 1 falls off on the left, because there are only eight places here." : ""}`, 2);
      }
    }
    states = {};
    const p = 2 ** k;
    snap(
      way === "right"
        ? `${a} >> ${k} is ${v}, and ${a} // ${p} is ${v} as well. The bits that fell off say ${fell ? parseInt(fell, 2) : 0}, which is the remainder ${a} % ${p}.`
        : a * p < 256
          ? `${a} << ${k} is ${v}, the same as ${a} × ${p}.`
          : `${a} × ${p} is ${a * p}. That needs more than eight places, so only ${v} is left of it.`,
      way === "right" ? 4 : 2,
    );
    return rec.frames;
  },

  negative({ a }) {
    if (a === 0) throw inputError("Take a number from 1 to 255. The negative of 0 is 0 again.");
    const turned = 255 - a;
    const minus = 256 - a;
    const low = a & minus;
    const place = Math.log2(low);
    let rows = [["a", "a", a]];
    let mark = {};
    const rec = new Recorder(() => [...head(), ...rows.flatMap(([id, label, v], i) => row(id, ROWS[i], label, digitsOf(v), { states: mark[id] || {}, value: v }))]);
    const all = (state) => Object.fromEntries(PLACES.map((p) => [p, state]));
    rec.snap(`Which row stands for −${a}? The one that gives 0 when you add ${a} to it, as on a clock with 256 hours.`, { code: "negative" });
    rows = [...rows, ["t", "~a", turned]];
    mark = { t: all("new") };
    rec.snap(`Turn every bit round. Together, the two rows have a 1 at every place. That is 255, and 255 is −1. So this row is <strong>one short</strong> of what we want.`, { code: "negative", line: 1 });
    rows = [...rows, ["m", "-a", minus]];
    mark = { m: Object.fromEntries(PLACES.filter((p) => p <= place).map((p) => [p, "active"])) };
    rec.snap(`Add 1. The ones at the right end tip over to 0, up to the first 0, which becomes 1. That happens at place ${place}. The row says ${minus}, and ${a} + ${minus} is 256, which is 0 on this clock.`, { code: "negative", line: 2 });
    rows = [...rows, ["l", "a & -a", low]];
    mark = { a: { [place]: "active" }, m: { [place]: "active" }, l: { [place]: "done" } };
    rec.snap(`Left of place ${place}, the two rows are still opposites. Right of it, both have only zeros. So they have exactly one 1 in common: <strong>the lowest 1 of a</strong>, worth ${low}.`, { code: "negative", line: 3 });
    return rec.frames;
  },
};

export default {
  title: "Eight switches, one number",
  layout: "wide",
  size: [W, H],
  legend: [
    ["active", "looking at"],
    ["new", "just written"],
  ],
  code: CODE,
  fields: [
    {
      name: "task",
      label: "Task",
      type: "select",
      value: "read",
      options: [
        { value: "read", label: "Write a number in binary", sets: { a: 77 } },
        { value: "count", label: "Count up", sets: { a: 5 } },
        { value: "combine", label: "Combine two rows", sets: { a: 6, b: 3 } },
        { value: "shift", label: "Push a row sideways", sets: { a: 29, k: 3 } },
        { value: "negative", label: "Find the negative", sets: { a: 12 } },
      ],
    },
    { name: "a", label: "a", type: "number", value: 77 },
    { name: "op", label: "Tool", type: "select", value: "and", options: [{ value: "and", label: "a & b" }, { value: "or", label: "a | b" }, { value: "xor", label: "a ^ b" }], when: { task: "combine" } },
    { name: "b", label: "b", type: "number", value: 3, when: { task: "combine" } },
    { name: "way", label: "Direction", type: "select", value: "right", options: [{ value: "right", label: "right, a >> k" }, { value: "left", label: "left, a << k" }], when: { task: "shift" } },
    { name: "k", label: "k", type: "number", value: 3, when: { task: "shift" } },
  ],
  runLabel: "Run",

  setup(params) {
    const task = TASKS[params.task] ? params.task : "read";
    const k = Number(params.k);
    if (task === "shift" && (!Number.isInteger(k) || k < 1 || k > 7)) throw inputError("k must be a whole number from 1 to 7.");
    const frames = TASKS[task]({
      a: number(params.a, "a"),
      b: task === "combine" ? number(params.b, "b") : 0,
      k,
      op: ["and", "or", "xor"].includes(params.op) ? params.op : "and",
      way: params.way === "left" ? "left" : "right",
    });
    return { frames };
  },
};
