// Set algebra on two hash sets, shown as overlapping regions. Each step is
// one membership test, so you can see why intersection walks the smaller set.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 330;
const TOP = 60;
const BOTTOM = 290;
const A_LEFT = 40;
const B_RIGHT = 680;
const MID_L = 290;
const MID_R = 430;

function parseSet(text) {
  const out = [];
  for (const raw of String(text).split(/[\s,]+/)) {
    const x = raw.trim().slice(0, 4);
    if (x && !out.includes(x)) out.push(x);
  }
  return out.slice(0, 8);
}

function layout(a, b) {
  const onlyA = a.filter((x) => !b.includes(x));
  const both = a.filter((x) => b.includes(x));
  const onlyB = b.filter((x) => !a.includes(x));
  const pos = {};
  const place = (items, left, right, cols) => {
    const rows = Math.max(1, Math.ceil(items.length / cols));
    const dx = (right - left) / cols;
    const dy = (BOTTOM - TOP - 30) / Math.max(rows, 4);
    items.forEach((x, i) => {
      const r = Math.floor(i / cols);
      const c = i % cols;
      pos[x] = { x: left + dx * (c + 0.5), y: TOP + 50 + dy * r };
    });
  };
  place(onlyA, A_LEFT, MID_L, 3);
  place(both, MID_L, MID_R, 2);
  place(onlyB, MID_R, B_RIGHT, 3);
  return pos;
}

function draw(a, b, pos, v) {
  const scene = [
    { k: "box", id: "A", x: A_LEFT, y: TOP, w: MID_R - A_LEFT, h: BOTTOM - TOP, label: `A (${a.length})`, variant: "outline", state: v.boxA },
    { k: "box", id: "B", x: MID_L, y: TOP + 10, w: B_RIGHT - MID_L, h: BOTTOM - TOP - 10, label: `B (${b.length})`, variant: "outline", state: v.boxB },
  ];
  for (const x of [...new Set([...a, ...b])]) {
    scene.push({ k: "node", id: `v:${x}`, x: pos[x].x, y: pos[x].y, r: 21, label: x, state: v.states[x] });
  }
  return scene;
}

const OPS = {
  union: { label: "Union A ∪ B", line: 1 },
  inter: { label: "Intersection A ∩ B", line: 2 },
  diff: { label: "Difference A − B", line: 3 },
  sym: { label: "Symmetric difference A △ B", line: 4 },
  subset: { label: "Is A a subset of B?", line: 5 },
};

export default {
  title: "Set operations",
  size: [W, H],
  legend: [
    ["active", "being tested"],
    ["compare", "looked up in"],
    ["done", "in the result"],
    ["muted", "left out"],
  ],
  code: {
    main: [
      "A ∪ B: copy A, add B",
      "A ∩ B: walk smaller, test other",
      "A − B: x in A, not in B",
      "A △ B: (A − B) ∪ (B − A)",
      "A ⊆ B: all of A is in B",
    ],
  },
  fields: [
    {
      name: "op",
      label: "Operation",
      type: "select",
      value: "inter",
      options: Object.entries(OPS).map(([value, o]) => ({ value, label: o.label })),
    },
    { name: "a", label: "Set A", value: "ada, bob, cy, dee, eve, fay", size: 20 },
    { name: "b", label: "Set B", value: "bob, eve, gil", size: 14 },
  ],
  runLabel: "Run",

  setup(params) {
    const a = parseSet(params.a);
    const b = parseSet(params.b);
    if (!a.length && !b.length) throw inputError("Type a few items into A and B, separated by commas.");
    const op = OPS[params.op] ? params.op : "inter";
    const pos = layout(a, b);
    const v = { states: {} };
    const rec = new Recorder(() => draw(a, b, pos, v));
    const result = [];
    let lookups = 0;
    const panels = () => [
      { label: "Result", items: result.map((x) => ({ text: x, state: "done" })), empty: "empty so far" },
      { label: "Membership tests", value: lookups },
    ];
    const line = OPS[op].line;
    const test = (x, other, otherName) => {
      lookups++;
      v.states[x] = "active";
      if (otherName === "A") v.boxA = "compare";
      else v.boxB = "compare";
      return other.includes(x);
    };
    const clearBoxes = () => {
      v.boxA = undefined;
      v.boxB = undefined;
    };

    if (op === "union") {
      for (const x of a) {
        result.push(x);
        v.states[x] = "done";
      }
      rec.snap(`Start the result as a copy of A: ${a.length} item${a.length === 1 ? "" : "s"}, no tests needed.`, { line, panels: panels() });
      for (const x of b) {
        const inA = test(x, a, "A");
        if (!inA) result.push(x);
        v.states[x] = "done";
        rec.snap(inA ? `${x} is already in the result (it's in A). Adding it again changes nothing: sets ignore duplicates.` : `${x} is new: add it.`, { line, panels: panels() });
        clearBoxes();
      }
      rec.snap(`Union: ${result.length} items. Cost O(len(A) + len(B)).`, { line, panels: panels() });
      return { frames: rec.frames };
    }

    if (op === "inter") {
      const [small, large, largeName, smallName] = a.length <= b.length ? [a, b, "B", "A"] : [b, a, "A", "B"];
      rec.snap(`Walk the smaller set, ${smallName} (${small.length} items), and test each item against ${largeName}. Each test is one hash lookup, so this costs O(min(len(A), len(B))).`, { line, panels: panels() });
      for (const x of small) {
        const hit = test(x, large, largeName);
        v.states[x] = hit ? "done" : "muted";
        if (hit) result.push(x);
        rec.snap(hit ? `${x} is in ${largeName} too: keep it.` : `${x} is not in ${largeName}: leave it out.`, { line, panels: panels() });
        clearBoxes();
      }
      for (const x of large) if (!result.includes(x)) v.states[x] = "muted";
      rec.snap(`Intersection: ${result.length ? result.join(", ") : "nothing"}. Only ${lookups} tests, even though ${largeName} has ${large.length} items. Walking the larger set would have cost ${large.length}.`, { line, panels: panels() });
      return { frames: rec.frames };
    }

    if (op === "diff" || op === "sym") {
      const pass = (from, fromName, other, otherName) => {
        for (const x of from) {
          const inOther = test(x, other, otherName);
          v.states[x] = inOther ? "muted" : "done";
          if (!inOther) result.push(x);
          rec.snap(inOther ? `${x} is also in ${otherName}: leave it out.` : `${x} is not in ${otherName}: keep it.`, { line, panels: panels() });
          clearBoxes();
        }
      };
      rec.snap(op === "diff" ? "Keep each item of A that B doesn't have. Every item of A needs one test." : "Keep items that are in exactly one of the sets: A − B, then B − A.", { line, panels: panels() });
      pass(a, "A", b, "B");
      if (op === "sym") pass(b, "B", a, "A");
      for (const x of b) if (!result.includes(x)) v.states[x] = "muted";
      rec.snap(`${OPS[op].label}: ${result.length ? result.join(", ") : "nothing"}.`, { line, panels: panels() });
      return { frames: rec.frames };
    }

    // subset
    rec.snap("A is a subset of B if every item of A is also in B. Stop at the first one that isn't.", { line, panels: panels() });
    if (a.length > b.length) {
      rec.snap(`A has more items than B, so it can't be a subset. No tests needed at all.`, { line, panels: panels() });
      return { frames: rec.frames };
    }
    for (const x of a) {
      const hit = test(x, b, "B");
      v.states[x] = hit ? "done" : "warn";
      if (!hit) {
        rec.snap(`${x} is not in B. A is not a subset of B; no need to look further.`, { line, panels: panels() });
        return { frames: rec.frames };
      }
      result.push(x);
      rec.snap(`${x} is in B.`, { line, panels: panels() });
      clearBoxes();
    }
    rec.snap("Every item of A is in B: A ⊆ B.", { line, panels: panels() });
    return { frames: rec.frames };
  },
};
