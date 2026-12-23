// Recursion: every call is a person with a slip of paper of their own. The pile
// on the left holds the calls that are still open, the drawing on the right
// shows who asked whom, and what came back.
import { inputError } from "./engine.js";

const W = 720;
const H = 400;
const FLOOR = 352;
const SLIP = 34;
const PILE_X = 98;
const TREE_X0 = 206;
const TREE_X1 = 714;

const MADE_OF = {
  bicycle: [[1, "frame"], [2, "wheel"], [1, "saddle"]],
  wheel: [[1, "rim"], [1, "tyre"], [20, "spoke"], [1, "hub"]],
  hub: [[1, "axle"], [2, "bearing"]],
  saddle: [[1, "seat"], [4, "screw"]],
};
const GRAMS = { frame: 3000, rim: 400, tyre: 350, spoke: 5, axle: 100, bearing: 25, seat: 300, screw: 25 };

const CODE = {
  weight: ["weight(part):", "  if part is loose:", "    return its grams", "  total = 0", "  for count, piece in list:", "    total += count *", "             weight(piece)", "  return total"],
  before: ["down(n):", "  if n is 0: return", "  print(n)", "  down(n - 1)"],
  after: ["up(n):", "  if n is 0: return", "  up(n - 1)", "  print(n)"],
  halves: ["work(n):", "  if n is 1: return 0", "  a = work(half)", "  b = work(other half)", "  return a + b + n"],
  choices: ["ways(n):", "  if n is 0: return 1", "  a = ways(n - 1)", "  b = ways(n - 1)", "  return a + b"],
  endless: ["down(n):", "  print(n)", "  down(n - 1)"],
};

/** Runs a recursion and writes down what the desk looks like after each step. */
class Desk {
  constructor() {
    this.calls = [];
    this.open = [];
    this.printed = [];
    this.deepest = 0;
    this.snaps = [];
  }
  ask(name, slip) {
    const parent = this.open.at(-1) ?? null;
    const call = { id: this.calls.length, name, slip, parent, kids: [], depth: this.open.length, answer: null };
    parent?.kids.push(call);
    this.calls.push(call);
    this.open.push(call);
    this.deepest = Math.max(this.deepest, this.open.length);
    return call;
  }
  leave(answer) {
    const call = this.open.pop();
    call.answer = answer;
    return answer;
  }
  snap(caption, line, extra = {}) {
    this.snaps.push({
      caption,
      line,
      calls: this.calls.map((c) => ({ id: c.id, answer: c.answer })),
      open: this.open.map((c) => ({ id: c.id, name: c.name, slip: c.slip })),
      printed: [...this.printed],
      deepest: this.deepest,
      ...extra,
    });
  }
}

const TASKS = {
  weight(desk, { part }) {
    const weight = (name, asker) => {
      const loose = name in GRAMS;
      desk.ask(name, loose ? `${GRAMS[name]}` : "total 0");
      if (loose) {
        desk.snap(`${asker ? `<strong>${asker}</strong> waits and asks for one ${name}. ` : ""}${"aeiou".includes(name[0]) ? "An" : "A"} ${name} is a loose part, so the answer is known at once: ${GRAMS[name]} g. Nobody else has to be asked.`, 3);
        return desk.leave(GRAMS[name]);
      }
      const call = desk.open.at(-1);
      desk.snap(`${asker ? `<strong>${asker}</strong> waits and asks for one ${name}. ` : `How heavy is one ${name}? `}That is put together from ${MADE_OF[name].length} kinds of pieces, so a new slip begins with a total of 0.`, 4);
      let total = 0;
      for (const [count, piece] of MADE_OF[name]) {
        const one = weight(piece, name);
        total += count * one;
        call.slip = `total ${total}`;
        desk.snap(`The answer for ${piece} is in: ${one} g. <strong>${name}</strong> goes on exactly where it stopped, and adds ${count} × ${one}. Its total is now ${total}.`, 6);
      }
      desk.snap(`<strong>${name}</strong> has heard about all its pieces. It hands ${total} g to whoever asked, and its slip goes away.`, 8);
      return desk.leave(total);
    };
    const total = weight(part, null);
    desk.snap(`One ${part} weighs ${total} g. It took ${desk.calls.length} call${desk.calls.length === 1 ? "" : "s"}, and at most ${desk.deepest} of them were open at the same moment.`, null);
  },

  before(desk, { n }) {
    const down = (k) => {
      desk.ask(String(k), `n = ${k}`);
      if (k === 0) {
        desk.snap("n is 0: that is the stop. Return at once, without another call.", 2);
        desk.leave("");
        return;
      }
      desk.printed.push(k);
      desk.snap(`Print ${k} <strong>first</strong>, and only then ask for ${k - 1}.`, 3);
      down(k - 1);
      desk.snap(`The call for ${k - 1} is over. Nothing is left to do for ${k}, so it returns as well.`, 4);
      desk.leave("");
    };
    down(n);
    desk.snap(`Printed on the way in: ${desk.printed.join(" ")}.`, null);
  },

  after(desk, { n }) {
    const up = (k) => {
      desk.ask(String(k), `n = ${k}`);
      if (k === 0) {
        desk.snap("n is 0: that is the stop. Return at once. Nothing has been printed yet.", 2);
        desk.leave("");
        return;
      }
      desk.snap(`${k} may not print yet. The call for ${k - 1} comes first, so ${k} has to wait.`, 3);
      up(k - 1);
      desk.printed.push(k);
      desk.snap(`The call for ${k - 1} is over. <strong>Now</strong> ${k} goes on below its call, and prints.`, 4);
      desk.leave("");
    };
    up(n);
    desk.snap(`Printed on the way out: ${desk.printed.join(" ")}. The one who asked first was the last to print.`, null);
  },

  halves(desk, { n }) {
    const work = (k) => {
      const call = desk.ask(String(k), `n = ${k}`);
      if (k === 1) {
        desk.snap("One single item: nothing to do. The answer is 0.", 2);
        return desk.leave(0);
      }
      const half = Math.floor(k / 2);
      desk.snap(`${k} items: ask about the first ${half}, and wait.`, 3);
      const a = work(half);
      call.slip = `n = ${k}, a = ${a}`;
      desk.snap(`The first half needed ${a} steps. Now ask about the other ${k - half}.`, 4);
      const b = work(k - half);
      desk.snap(`Both halves are back: ${a} + ${b}, and ${k} steps of its own to put them together. That is ${a + b + k}.`, 5);
      return desk.leave(a + b + k);
    };
    const total = work(n);
    desk.snap(`${total} steps for ${n} items. No row of the drawing holds more than ${n} items, and only ${desk.deepest - 1} row${desk.deepest === 2 ? " has" : "s have"} anything to do. That is the picture behind <strong>n log n</strong>.`, null);
  },

  choices(desk, { n }) {
    const ways = (k) => {
      const call = desk.ask(String(k), `n = ${k}`);
      if (k === 0) {
        desk.snap("Nothing is left to decide. That is one way.", 2);
        return desk.leave(1);
      }
      desk.snap(`Item ${k} may stay out. How many ways are there for the other ${k - 1}?`, 3);
      const a = ways(k - 1);
      call.slip = `n = ${k}, a = ${a}`;
      desk.snap(`${a} way${a === 1 ? "" : "s"} without item ${k}. Now the same question again, with item ${k} in.`, 4);
      const b = ways(k - 1);
      desk.snap(`${a} + ${b} = ${a + b} ways for ${k} item${k === 1 ? "" : "s"}.`, 5);
      return desk.leave(a + b);
    };
    const total = ways(n);
    desk.snap(`${total} ways, and ${desk.calls.length} calls. <strong>Every further item doubles both.</strong> But the pile never held more than ${desk.deepest} slips.`, null);
  },

  endless(desk, { n }) {
    for (let k = n; k > n - 9; k--) {
      desk.ask(String(k), `n = ${k}`);
      desk.printed.push(k);
      desk.snap(k === 0 ? "n is 0, and nobody has said that this is the end. So it asks for −1." : `Print ${k}, then ask for ${k - 1}, and wait.`, 2);
    }
    desk.snap("Nobody ever answers, so nobody ever leaves the pile. After about 1,000 open calls, Python gives up with a <strong>RecursionError</strong>. This recursion has no stop.", 3, { lost: true });
  },
};

/** Leaves get equal places from left to right, and a call stands above its own calls. */
function layout(calls) {
  const leaves = calls.filter((c) => !c.kids.length).length;
  const gap = Math.min(110, (TREE_X1 - TREE_X0) / leaves);
  const start = (TREE_X0 + TREE_X1) / 2 - (gap * (leaves - 1)) / 2;
  const depth = Math.max(...calls.map((c) => c.depth));
  const drop = Math.min(84, (H - 96) / Math.max(1, depth));
  let next = 0;
  const place = (c) => {
    c.y = 34 + c.depth * drop;
    if (!c.kids.length) c.x = start + gap * next++;
    else {
      c.kids.forEach(place);
      c.x = (c.kids[0].x + c.kids.at(-1).x) / 2;
    }
  };
  place(calls[0]);
  return gap;
}

function draw(desk, snap, gap) {
  const prims = [
    { k: "edge", id: "floor", x1: PILE_X - 88, y1: FLOOR + 4, x2: PILE_X + 88, y2: FLOOR + 4, state: "muted" },
    { k: "text", id: "pile-title", x: PILE_X, y: FLOOR + 24, text: "calls that are open", variant: "muted" },
    { k: "text", id: "tree-title", x: (TREE_X0 + TREE_X1) / 2, y: H - 12, text: "who asked whom", variant: "muted" },
  ];
  const place = new Map(snap.open.map((c, i) => [c.id, i]));
  snap.open.forEach((c, i) => {
    const top = i === snap.open.length - 1;
    const label = c.slip.startsWith("n = ") ? c.slip : `${c.name}: ${c.slip}`;
    prims.push({ k: "node", id: `slip${c.id}`, shape: "rect", x: PILE_X, y: FLOOR - 16 - i * SLIP, w: 172, h: 30, label, state: snap.lost ? "warn" : top ? "active" : "path" });
  });
  for (const { id, answer } of snap.calls) {
    const c = desk.calls[id];
    const word = /[a-z]/.test(c.name);
    const wide = word ? c.name.length * 8 + 12 : 34;
    const open = place.get(id);
    const state = open == null ? "done" : snap.lost ? "warn" : open === snap.open.length - 1 ? "active" : "path";
    const small = gap < 40;
    prims.push({
      k: "node",
      id: `call${id}`,
      shape: "rect",
      x: c.x,
      y: c.y,
      w: c.kids.length ? wide : Math.min(wide, gap - 3),
      h: 26,
      label: word ? `${c.name}\u200b` : c.name, // the invisible letter gives "rim" and "hub" the size of the longer words
      sub: answer == null || answer === "" ? "" : small && c.kids.length === 0 ? "" : `→ ${answer}`,
      state,
    });
    if (c.parent) prims.push({ k: "edge", id: `ask${id}`, x1: c.parent.x, y1: c.parent.y + 13, x2: c.x, y2: c.y - 13, state: open == null ? "muted" : undefined });
  }
  return prims;
}

export default {
  title: "Calls that wait for each other",
  layout: "wide",
  size: [W, H],
  legend: [
    ["active", "working now"],
    ["path", "waiting for an answer"],
    ["done", "finished"],
  ],
  code: CODE,
  fields: [
    {
      name: "task",
      label: "Function",
      type: "select",
      value: "weight",
      options: [
        { value: "weight", label: "weight: the parts list" },
        { value: "before", label: "down: print before the call", sets: { n: 3 } },
        { value: "after", label: "up: print after the call", sets: { n: 3 } },
        { value: "halves", label: "work: two calls with a half", sets: { n: 8 } },
        { value: "choices", label: "ways: two calls with one less", sets: { n: 3 } },
        { value: "endless", label: "down, without a stop", sets: { n: 3 } },
      ],
    },
    {
      name: "part",
      label: "Part",
      type: "select",
      value: "bicycle",
      options: ["bicycle", "wheel", "hub", "saddle", "screw"].map((value) => ({ value, label: value })),
      when: { task: "weight" },
    },
    { name: "n", label: "n", type: "number", value: 3, when: { task: ["before", "after", "halves", "choices", "endless"] } },
  ],
  runLabel: "Run",

  setup(params) {
    const task = TASKS[params.task] ? params.task : "weight";
    const n = Number(params.n);
    const most = { before: 7, after: 7, halves: 11, choices: 4, endless: 9 }[task];
    if (most && (!Number.isInteger(n) || n < 1 || n > most)) throw inputError(`Type a whole number from 1 to ${most} for n, so that the drawing fits.`);
    const desk = new Desk();
    TASKS[task](desk, { n, part: params.part in MADE_OF || params.part in GRAMS ? params.part : "bicycle" });
    const gap = layout(desk.calls);
    const frames = desk.snaps.map((s) => ({
      scene: draw(desk, s, gap),
      caption: s.caption,
      code: task,
      line: s.line,
      panels: [
        { label: "Open now", value: s.open.length, state: s.lost ? "warn" : undefined },
        { label: "Calls so far", value: s.calls.length },
        ...(["before", "after", "endless"].includes(task) ? [{ label: "Printed", items: s.printed.map((v) => ({ text: String(v) })), empty: "nothing yet" }] : []),
      ],
    }));
    return { frames };
  },
};
