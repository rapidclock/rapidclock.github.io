// A stack at work: matching brackets, and evaluating arithmetic with one
// stack of numbers and one of waiting operators.
import { Recorder, cellRow, pointer, inputError } from "./engine.js";

const W = 720;
const H = 380;
const FLOOR = 340;
const CELL = 38;

const CODE = {
  match: [
    "for each character:",
    "  if it opens: push it",
    "  if it closes:",
    "    empty stack: error",
    "    pop. no match: error",
    "at the end:",
    "  if anything is left: error",
  ],
  calc: [
    "for each token:",
    "  number: push to values",
    '  "(": push to waiting',
    '  ")": settle back to "("',
    "  operator:",
    "    while top of waiting binds",
    "      as tightly: settle",
    "    push to waiting",
    "at the end: settle the rest",
  ],
};

const CLOSES = { ")": "(", "]": "[", "}": "{" };
const RANK = { "+": 1, "-": 1, "*": 2, "/": 2 };

/** One pile of blocks standing on the floor line, newest on top. */
function pile(id, x, title, items) {
  const prims = [
    { k: "edge", id: `${id}-floor`, x1: x - 62, y1: FLOOR + 4, x2: x + 62, y2: FLOOR + 4, state: "muted" },
    { k: "text", id: `${id}-title`, x, y: FLOOR + 24, text: title, variant: "muted" },
  ];
  items.forEach((item, i) => {
    const y = FLOOR - 16 - i * 34;
    prims.push({ k: "node", id: item.id, shape: "rect", x, y, w: 104, h: 30, label: item.label, state: item.state });
  });
  if (items.length) {
    const y = FLOOR - 16 - (items.length - 1) * 34;
    prims.push({ k: "text", id: `${id}-top`, x: x + 66, y, text: "top", variant: "pointer", anchor: "start" });
  }
  return prims;
}

function scene(tokens, at, states, piles) {
  const size = Math.min(CELL, (W - 60) / tokens.length - 6);
  const x0 = (W - tokens.length * (size + 6) + 6) / 2;
  const row = cellRow(tokens, { id: "t", x: x0, y: 74, size, states });
  const prims = [...row.prims];
  if (at != null) prims.push(...pointer("at", "reading", row.cellX(at), 74 - size / 2 - 2));
  piles.forEach((p, i) => prims.push(...pile(p.id, (W / (piles.length + 1)) * (i + 1), p.title, p.items)));
  return prims;
}

function match(text) {
  const tokens = [...text].filter((c) => c !== " ").slice(0, 16);
  if (!tokens.some((c) => "([{)]}".includes(c))) throw inputError("Type some text with brackets in it, such as f(a[0]).");
  const states = {};
  const stack = [];
  let at = null;
  const rec = new Recorder(() => scene(tokens, at, { ...states }, [{ id: "open", title: "open brackets", items: stack.map((s) => ({ ...s })) }]));
  const snap = (c, line) => rec.snap(c, { code: "match", line });
  snap("Read from left to right. The pile below holds every bracket that is still open.", 1);
  for (let i = 0; i < tokens.length; i++) {
    const ch = tokens[i];
    at = i;
    if ("([{".includes(ch)) {
      states[i] = "active";
      stack.push({ id: `o${i}`, label: `${ch}  from ${i}`, at: i, ch, state: "new" });
      snap(`<code>${ch}</code> opens. Push it. It must now be closed before anything under it can be.`, 2);
      stack.at(-1).state = undefined;
    } else if (CLOSES[ch]) {
      const top = stack.at(-1);
      if (!top) {
        states[i] = "warn";
        snap(`<code>${ch}</code> closes, but nothing is open. Error at position ${i}.`, 4);
        return rec.frames;
      }
      top.state = "compare";
      states[i] = "active";
      states[top.at] = "compare";
      snap(`<code>${ch}</code> closes. The only bracket it may close is the newest one still open, on top of the pile: <code>${top.ch}</code> from position ${top.at}.`, 3);
      if (top.ch !== CLOSES[ch]) {
        states[i] = states[top.at] = top.state = "warn";
        snap(`They do not match: <code>${ch}</code> would close <code>${top.ch}</code>. Error at position ${i}. Counting the brackets would not have noticed.`, 5);
        return rec.frames;
      }
      stack.pop();
      states[i] = states[top.at] = "done";
      snap(`They match, so pop. The bracket that was open before it is on top again.`, 5);
    } else {
      states[i] = "muted";
    }
  }
  at = null;
  if (stack.length) {
    for (const s of stack) s.state = states[s.at] = "warn";
    snap(`The text has ended and ${stack.length === 1 ? "one bracket is" : `${stack.length} brackets are`} still open. The top one, from position ${stack.at(-1).at}, is the best place to point the reader to.`, 7);
  } else {
    snap("The text has ended and the pile is empty. Every bracket was closed, in the right order.", 7);
  }
  return rec.frames;
}

const show = (n) => String(Math.round(n * 1000) / 1000);

function calc(text) {
  const tokens = text.match(/\d+|[-+*/()]/g) || [];
  if (tokens.length < 3 || tokens.length > 16) throw inputError("Type a sum with up to 16 numbers and signs, such as 2 + 3 * 4.");
  let depth = 0;
  let needNumber = true;
  for (const t of tokens) {
    const starts = t === "(" || /\d/.test(t);
    if (starts !== needNumber) throw inputError("That is not a complete sum. Numbers and signs must take turns.");
    if (t === "(") depth++;
    else if (t === ")") depth--;
    else needNumber = !needNumber;
    if (depth < 0) throw inputError("There is a closing bracket too many.");
  }
  if (depth || needNumber) throw inputError("The sum is not finished.");

  const states = {};
  const values = [];
  const waiting = [];
  let at = null;
  let made = 0;
  const rec = new Recorder(() =>
    scene(tokens, at, { ...states }, [
      { id: "val", title: "values", items: values.map((v) => ({ ...v })) },
      { id: "ops", title: "waiting", items: waiting.map((v) => ({ ...v })) },
    ])
  );
  const snap = (c, line) => rec.snap(c, { code: "calc", line });
  const calm = () => [...values, ...waiting].forEach((v) => (v.state = undefined));
  const settle = (why, line) => {
    const op = waiting.at(-1);
    const [a, b] = values.slice(-2);
    calm();
    op.state = a.state = b.state = "compare";
    snap(`${why} Settle <code>${op.label}</code>: take the top two values. The one on top was the right-hand side.`, line);
    waiting.pop();
    values.splice(-2);
    const n = { "+": a.n + b.n, "-": a.n - b.n, "*": a.n * b.n, "/": a.n / b.n }[op.label];
    values.push({ id: `r${made++}`, label: show(n), n, state: "done" });
    snap(`${show(a.n)} ${op.label} ${show(b.n)} = ${show(n)}. The result goes back on the pile as an ordinary value.`, line);
    calm();
  };
  snap("Numbers go on the left pile. Signs wait on the right pile until it is safe to use them.", 1);
  for (let i = 0; i < tokens.length; i++) {
    const t = tokens[i];
    at = i;
    states[i] = "active";
    calm();
    if (/\d/.test(t)) {
      values.push({ id: `v${i}`, label: t, n: Number(t), state: "new" });
      snap(`A number. Push ${t}.`, 2);
    } else if (t === "(") {
      waiting.push({ id: `w${i}`, label: t, state: "new" });
      snap("An open bracket. Push it. It works as a wall: nothing under it can be settled until it is closed.", 3);
    } else if (t === ")") {
      while (waiting.at(-1).label !== "(") settle("The bracket closes, so everything inside it is complete.", 4);
      waiting.pop();
      snap("Back at the open bracket. Throw it away. Its contents are now one value.", 4);
    } else {
      while (waiting.length && (RANK[waiting.at(-1).label] || 0) >= RANK[t]) {
        const top = waiting.at(-1).label;
        settle(RANK[top] === RANK[t] ? `<code>${top}</code> came first and is as strong as <code>${t}</code>.` : `<code>${top}</code> is stronger than <code>${t}</code>.`, 7);
      }
      const under = waiting.at(-1);
      waiting.push({ id: `w${i}`, label: t, state: "new" });
      snap(under && under.label !== "(" ? `<code>${t}</code> is stronger than the waiting <code>${under.label}</code>, so it goes on top and will be used first.` : `<code>${t}</code> has to wait, because its right-hand side has not been read yet.`, 8);
    }
    states[i] = "muted";
  }
  at = null;
  while (waiting.length) settle("No more input.", 9);
  values[0].state = "done";
  snap(`One value is left, and it is the answer: ${values[0].label}.`, 9);
  return rec.frames;
}

export default {
  title: "A stack at work",
  size: [W, H],
  legend: [
    ["new", "just pushed"],
    ["compare", "being used"],
    ["done", "settled"],
    ["warn", "error"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Task",
      type: "select",
      value: "match",
      options: [
        { value: "match", label: "Match brackets", sets: { text: "f(a[0], {1})" } },
        { value: "calc", label: "Calculate", sets: { text: "2 * (3 + 4) - 5" } },
      ],
    },
    { name: "text", label: "Text", value: "f(a[0], {1})", size: 20 },
  ],
  runLabel: "Run",
  setup(params) {
    const text = String(params.text || "");
    return { frames: params.mode === "calc" ? calc(text) : match(text) };
  },
};
