// Bitset: two sets of small numbers as rows of bits, combined a whole word at
// a time, and the trick that visits only the bits that are on.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 720;
const N = 12;
const SIZE = 40;
const GAP = 6;
const X0 = 118;

const x = (bit) => X0 + (N - 1 - bit) * (SIZE + GAP) + SIZE / 2;
const has = (word, bit) => (word >> bit) & 1;
const members = (word) => Array.from({ length: N }, (_, i) => i).filter((i) => has(word, i));
const list = (word) => members(word).join(", ") || "nothing";
// The number that a row of bits stands for, as a sum: "2 + 8 + 16 = 26".
const asNumber = (word) => (members(word).length > 1 ? `${members(word).map((bit) => 1 << bit).join(" + ")} = ${word}` : String(word));

function row(id, y, label, word, states = {}, note = undefined) {
  const prims = [{ k: "text", id: `${id}-label`, x: 18, y, text: label, anchor: "start" }];
  for (let bit = 0; bit < N; bit++) {
    prims.push({ k: "node", id: `${id}${bit}`, shape: "rect", x: x(bit), y, w: SIZE, h: 36, label: String(has(word, bit)), state: states[bit] || (has(word, bit) ? undefined : "ghost") });
  }
  prims.push({ k: "text", id: `${id}-value`, x: W - 8, y, text: note ?? `= ${word}`, anchor: "end", variant: "muted" });
  return prims;
}

function draw(rows) {
  const prims = [{ k: "text", id: "pos", x: 18, y: 30, text: "place", anchor: "start", variant: "muted" }];
  for (let bit = 0; bit < N; bit++) prims.push({ k: "text", id: `p${bit}`, x: x(bit), y: 30, text: String(bit), variant: "muted" });
  rows.forEach((r, i) => prims.push(...row(r.id, 64 + i * 58, r.label, r.word, r.states, r.note)));
  return prims;
}

const OPS = {
  and: { name: "A AND B", rule: (a, b) => a & b, says: "in both", each: "1 only where both rows have a 1" },
  or: { name: "A OR B", rule: (a, b) => a | b, says: "in at least one", each: "1 where either row has a 1" },
  not: { name: "A AND NOT B", rule: (a, b) => a & ~b, says: "in A but not in B", each: "1 where A has a 1 and B has a 0" },
  xor: { name: "A XOR B", rule: (a, b) => a ^ b, says: "in exactly one", each: "1 where the two rows differ" },
};

const CODE = {
  build: ["add(i):", "  word = word OR (1 << i)"],
  combine: ["combine(A, B):", "  for each 64-bit word:", "    out = A.word op B.word"],
  walk: ["members(word):", "  while word is not 0:", "    low = word AND -word", "    report position of low", "    word = word XOR low"],
};

function read(text, name) {
  const nums = parseNumbers(text, { limit: N, min: -1, max: N });
  if (nums.some((n) => n < 0 || n >= N)) throw inputError(`Set ${name} can hold the numbers 0 to ${N - 1}.`);
  return nums.reduce((word, n) => word | (1 << n), 0);
}

export default {
  title: "Sets as rows of bits",
  layout: "wide",
  size: [W, 270],
  legend: [
    ["new", "result"],
    ["active", "lowest bit"],
    ["done", "reported"],
  ],
  code: CODE,
  fields: [
    { name: "a", label: "Set A", value: "1, 3, 4, 9", size: 12 },
    { name: "b", label: "Set B", value: "3, 5, 9", size: 12 },
    {
      name: "op",
      label: "Operation",
      type: "select",
      value: "and",
      options: Object.entries(OPS).map(([value, o]) => ({ value, label: o.name })),
    },
  ],
  runLabel: "Combine",
  actions: [{ id: "walk", label: "List set A" }],

  setup(params) {
    const a = read(params.a, "A");
    const b = read(params.b, "B");
    const op = OPS[params.op] || OPS.and;
    let rows;
    const rec = new Recorder(() => draw(rows));
    rows = [
      { id: "a", label: "A", word: a },
      { id: "b", label: "B", word: b },
    ];
    rec.snap(`Each member has a place of its own, counted from the right. A holds ${list(a)}. Place 0 is worth 1, place 1 is worth 2, then 4, 8 and so on. So to the program, the whole row A is one number: ${asNumber(a)}.`, { code: "build", line: 2 });
    const out = op.rule(a, b) & ((1 << N) - 1);
    const states = {};
    for (const bit of members(out)) states[bit] = "new";
    rows = [...rows, { id: "r", label: op.name, word: out, states }];
    rec.snap(`${op.name}: ${op.each}. All places are worked out <strong>at the same moment</strong>, by one instruction. The result is everything ${op.says}: ${list(out)}.`, { code: "combine", line: 3 });
    return { state: {}, frames: rec.frames };
  },

  act(id, s, params) {
    let word = read(params.a, "A");
    let rows;
    const found = [];
    const rec = new Recorder(() => draw(rows));
    const panels = () => [{ label: "Reported", items: found.map((n) => ({ text: String(n) })), empty: "nothing yet" }];
    rows = [{ id: "a", label: "word", word }];
    rec.snap("List what is in the set, without looking at every place.", { code: "walk", line: 1, panels: panels() });
    while (word) {
      const low = word & -word;
      const bit = Math.log2(low);
      rows = [
        { id: "a", label: "word", word, states: { [bit]: "active" } },
        { id: "n", label: "−word", word: -word & ((1 << N) - 1), note: `= −${word}` },
        { id: "r", label: "AND", word: low, states: { [bit]: "active" } },
      ];
      rec.snap(`−word is the word with every bit flipped, plus one. The two rows agree on a single 1: the lowest one, at place ${bit}.`, { code: "walk", line: 3, panels: panels() });
      found.push(bit);
      word ^= low;
      rows = [{ id: "a", label: "word", word, states: { [bit]: "done" } }];
      rec.snap(`Place ${bit} is worth ${low}. Report ${bit} and switch it off. ${word ? `The word is now ${word}. On to the next lowest.` : "The word is 0, so that was all."}`, { code: "walk", line: 5, panels: panels() });
    }
    return rec.frames;
  },
};
