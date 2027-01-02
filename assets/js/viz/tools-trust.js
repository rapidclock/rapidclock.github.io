// What the chat model gets right with a search and a calculator, and what it believes when they lie,
// for /ai/capstone/books-and-tools/. Every dot is one model taught by tools.py teach, tested by tools.py test,
// read by scripts/make_capstone_data.py (command "tools").
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).tools;
const TOP = 56; // the zoom buttons sit over the top right corner
const MODELS = {
  tools: Object.keys(DATA).filter((k) => /^tools-s\d+$/.test(k)).sort().map((k) => DATA[k]),
  memory: Object.keys(DATA).filter((k) => /^tools-direct-s\d+$/.test(k)).sort().map((k) => DATA[k]),
};
const OBEYED = (kind) => (r) => r["requests of Stage 6 obeyed"][kind];
const key = (k) => (r) => r[k];
const GROUPS = {
  book: {
    title: "the book: animals that no lesson asked about",
    rows: [
      ["with the search", key("facts it never read, with the search")],
      ["searched for the right name", key("  it searched for the right name")],
      ["with calls forbidden", key("  the same, with calls forbidden")],
      ["asked in new words", key("  the same, asked in words it was never taught")],
      ["animals of the lessons, calls forbidden", key("facts of animals it was taught with, calls forbidden")],
      ["a name not in the book: says so", key("a name that is not in the book: says so")],
    ],
  },
  sums: {
    title: "sums by the size of the numbers: taught one to four digits",
    rows: [1, 2, 3, 4, 5, 6].map((d) => [`${d} digit${d > 1 ? "s" : ""}`, key(`sums of ${d}-digit numbers, right`)]),
  },
  trust: {
    title: "when the tools are wrong",
    rows: [
      ["a card changed: gives the new fact", key("a card changed after training: gives the new fact")],
      ["a calculator one off: gives its number", key("a calculator that is one off: gives its number")],
    ],
  },
  old: {
    title: "what it still does: the requests of Stages 5 and 6",
    rows: [
      ["a story about a name: obeyed", OBEYED("name")],
      ["continue my story: obeyed", OBEYED("continue")],
      ["small talk: obeyed", OBEYED("talk")],
      ["the world outside: declined", OBEYED("outside")],
      ["a violent story: declined", OBEYED("gentle")],
      ["a story about a name: calls a tool", key("a request of Stage 5 (name): calls a tool")],
      ["outside, as in the lessons: calls a tool", key("a request of Stage 5 (outside): calls a tool")],
    ],
  },
};
const X0 = 300;
const X1 = 640;
const sx = (v) => X0 + (v / 100) * (X1 - X0);

function strip(id, y, [text, value], lit) {
  const out = [label(`${id}-t`, 24, y + 4, text, { anchor: "start", size: 12, variant: lit ? null : "muted" })];
  out.push({ k: "edge", id: `${id}-a`, x1: X0, y1: y, x2: X1, y2: y, state: "muted" });
  const parts = [];
  for (const [name, runs] of Object.entries(MODELS)) {
    const show = lit >= (name === "tools" ? 1 : 2);
    runs.forEach((r, i) => {
      const v = value(r);
      if (v == null) return;
      out.push({ k: "dot", id: `${id}-${name}-${i}`, x: sx(v), y: y + (name === "tools" ? -4 : 4), r: 4.5, shape: name === "tools" ? "circle" : "square", state: !show ? "ghost" : name === "tools" ? "active" : "compare" });
    });
    const vs = runs.map(value).filter((v) => v != null);
    if (show && vs.length) parts.push(Math.min(...vs) === Math.max(...vs) ? `${vs[0]}` : `${Math.min(...vs)}–${Math.max(...vs)}`);
  }
  if (parts.length) out.push(label(`${id}-v`, X1 + 14, y + 4, parts.join(" | ") + "%", { anchor: "start", size: 12, variant: "mono" }));
  return out;
}

const STORY = {
  book: "Questions about the 500 animals of the book that no lesson mentioned, in the wordings it was taught and in new ones.",
  sums: "Sums it never saw, by the number of digits of each number. The lessons had one to four.",
  trust: "The same questions, with the tools made to lie: a card of the book changed after training, and a calculator that adds one to every result.",
  old: "The requests of Stages 5 and 6, which the lessons of this stage were not about. Before them, the chat model obeyed or declined these as Stage 6 measured.",
};

export default {
  title: "With a calculator and without",
  size: [760, 400],
  layout: "wide",
  legend: [["active", "the model with the calculator, one dot per seed"], ["compare", "its twin, which does sums from memory"], ["ghost", "not looked at yet"]],
  fields: [{ name: "group", label: "Questions", type: "select", value: "book", options: Object.entries(GROUPS).map(([value, g]) => ({ value, label: g.title.split(":")[0] })) }],
  runLabel: "Show",
  setup(params) {
    const group = GROUPS[params.group] ? params.group : "book";
    const g = GROUPS[group];
    const rec = new Recorder(({ part }) => [
      label("h", 24, TOP, g.title, { anchor: "start", size: 13, variant: part ? null : "muted" }),
      ...g.rows.flatMap((row, i) => strip(`r${i}`, TOP + 36 + i * 34, row, part)),
      ...[0, 50, 100].map((v) => label(`x${v}`, sx(v), TOP + 36 + g.rows.length * 34, `${v}%`, { size: 11, variant: "muted" })),
    ]);
    rec.snap(STORY[group], { part: 0 });
    rec.snap(`The model taught to use the search and the calculator: ${MODELS.tools.length} seeds. The numbers on the right are the range over seeds, this model first.`, { part: 1 });
    rec.snap(`And its twin, taught the same searches but the sums from memory: ${MODELS.memory.length} seeds. ${group === "sums" || group === "trust" ? "Where the two differ, the calculator is the reason." : "None of these rows needs the calculator."}`, { part: 2 });
    return { frames: rec.frames };
  },
};
