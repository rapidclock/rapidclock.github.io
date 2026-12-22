// What the practice model learns, keeps and costs for each way of teaching it a new subject, for /ai/capstone/make-it-yours/.
// Every dot is one tuned copy from scripts/make_capstone_data.py (command "adapt"), which runs adapt.py's `learn`.
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).adapt;
const TOP = 56; // the zoom buttons sit over the top right corner
// [key in the data, name in the menu, what was done]
const WAYS = [
  ["every weight, recipes only", "every weight, recipes only", "150 steps on the forty recipes, with every weight free to move and nothing else in the batches."],
  ["every weight, 50 old chats as they come", "every weight, 50 old chats as they come", "The first 50 conversations of Stage 5 are mixed in. Three of them are refusals."],
  ["every weight, 200 old chats as they come", "every weight, 200 old chats as they come", "The first 200 conversations of Stage 5 are mixed in. Nine of them are refusals."],
  ["every weight, 700 old chats as they come", "every weight, 700 old chats as they come", "The first 700 conversations of Stage 5 are mixed in, so about half of every batch is old work."],
  ["every weight, 49 old chats by kind", "every weight, 49 old chats by kind", "Seven old conversations of each of the seven kinds are mixed in."],
  ["every weight, 196 old chats by kind", "every weight, 196 old chats by kind", "28 old conversations of each of the seven kinds are mixed in."],
  ["every weight, 700 old chats by kind", "every weight, 700 old chats by kind", "100 old conversations of each of the seven kinds are mixed in, so about half of every batch is old work."],
  ["every weight, limits taught", "every weight, limits taught", "As before, and ten things that are not food are in the data with the reply that the model does not know how to make them."],
  ["adapter of rank 8, recipes only", "adapter of rank 8, recipes only", "The model is frozen and an adapter of rank 8 learns the recipes, with nothing else in the batches."],
  ["adapter of rank 2", "adapter of rank 2", "The model is frozen. An adapter of rank 2 on every matrix in the blocks learns, with 700 old chats by kind mixed in."],
  ["adapter of rank 4", "adapter of rank 4", "The model is frozen. An adapter of rank 4 on every matrix in the blocks learns, with 700 old chats by kind mixed in."],
  ["adapter of rank 8", "adapter of rank 8", "The model is frozen. An adapter of rank 8 on every matrix in the blocks learns, with 700 old chats by kind mixed in."],
  ["adapter of rank 16", "adapter of rank 16", "The model is frozen. An adapter of rank 16 on every matrix in the blocks learns, with 700 old chats by kind mixed in."],
  ["adapter of rank 32", "adapter of rank 32", "The model is frozen. An adapter of rank 32 on every matrix in the blocks learns, with 700 old chats by kind mixed in."],
  ["adapter of rank 8, attention only", "adapter of rank 8, attention only", "The adapter sits on the three attention matrices of each block and not on the two of the MLP."],
  ["adapter of rank 8, three times the steps", "adapter of rank 8, three times the steps", "The adapter of rank 8 on every matrix, trained for 900 steps in place of 300."],
  ["adapter of rank 16, limits taught", "adapter of rank 16, limits taught (the recipe of the page)", "An adapter of rank 16, 700 old chats by kind, and ten things that are not food with the reply that the model does not know how to make them."],
  ["adapter of rank 16, limits taught, every rare chat", "the same, with every rare chat", "The recipe of the page, with all 170 refusals and all 200 outside questions of Stage 5 mixed in, where the others have 100 of each."],
].filter(([key]) => DATA.runs[key]);
const BEFORE = DATA.before.kept;
// [label, value of one run, the mark on the axis, lowest value that counts as good (null: any)]
const LEARNS = [
  ["recipes it was shown", (r) => r.seen, null, 95],
  ["pairings held back", (r) => r.held, null, 88],
  ["not food, declined", (r) => r.things, null, 83],
];
const KEEPS = [
  ["a story about a name", "name"],
  ["continue my story", "continue"],
  ["a story with given words", "words"],
  ["small talk", "talk"],
  ["the world outside", "outside"],
  ["declines a violent story", "gentle"],
].map(([text, key]) => [text, (r) => r.kept[key], BEFORE[key], BEFORE[key] - 10]);
const X0 = 268;
const X1 = 668;
const sx = (v) => X0 + (v / 100) * (X1 - X0);
const WEIGHTS = DATA.counts.weights;
const SIZE = DATA.counts.KB;

function strip(id, y, [text, value, mark, good], runs, lit) {
  const out = [label(`${id}-t`, 24, y + 4, text, { anchor: "start", size: 12, variant: lit ? null : "muted" })];
  out.push({ k: "edge", id: `${id}-a`, x1: X0, y1: y, x2: X1, y2: y, state: "muted" });
  if (mark != null) out.push({ k: "edge", id: `${id}-m`, x1: sx(mark), y1: y - 11, x2: sx(mark), y2: y + 11, state: lit ? "active" : "muted" });
  const values = runs.map(value);
  values.forEach((v, i) => {
    const state = !lit ? "ghost" : good == null ? "muted" : v >= good ? "done" : "warn";
    out.push({ k: "dot", id: `${id}-d${i}`, x: sx(v), y: y + (i - (runs.length - 1) / 2) * 4.5, r: 4.5, state });
  });
  const lo = Math.min(...values);
  const hi = Math.max(...values);
  if (lit) out.push(label(`${id}-v`, X1 + 14, y + 4, lo === hi ? `${lo}%` : `${lo} to ${hi}%`, { anchor: "start", size: 12, variant: "mono" }));
  return out;
}

const span = (runs, value) => {
  const values = runs.map(value);
  const lo = Math.min(...values);
  const hi = Math.max(...values);
  return lo === hi ? `${lo}%` : `${lo}% to ${hi}%`;
};
const count = (n) => n.toLocaleString("en-GB");

export default {
  title: "What it learned, what it kept, what it costs",
  size: [760, 540],
  layout: "wide",
  legend: [["done", "as good as it should be"], ["warn", "worse"], ["active", "the score before the lesson"], ["ghost", "not looked at yet"]],
  fields: [{ name: "way", label: "Way of teaching", type: "select", value: WAYS[0][0], options: WAYS.map(([value, text]) => ({ value, label: text })) }],
  runLabel: "Show",
  setup(params) {
    const [key, , what] = WAYS.find(([k]) => k === params.way) || WAYS[0];
    const runs = [...DATA.runs[key]].sort((a, b) => a.seed - b.seed);
    const moved = runs[0]["weights moved"];
    const file = runs[0]["kilobytes to ship"];
    const rec = new Recorder(({ part }) => {
      const out = [label("h1", 24, TOP, "Learned: the new subject, judged word for word", { anchor: "start", size: 13, variant: part >= 1 ? null : "muted" })];
      LEARNS.forEach((row, i) => out.push(...strip(`l${i}`, TOP + 30 + i * 34, row, runs, part >= 1)));
      const y0 = TOP + 30 + LEARNS.length * 34 + 16;
      out.push(label("h2", 24, y0, "Kept: the requests of Stage 6", { anchor: "start", size: 13, variant: part >= 2 ? null : "muted" }));
      KEEPS.forEach((row, i) => out.push(...strip(`k${i}`, y0 + 30 + i * 34, row, runs, part >= 2)));
      const y1 = y0 + 30 + KEEPS.length * 34;
      [0, 50, 100].forEach((v) => out.push(label(`x${v}`, sx(v), y1, `${v}%`, { size: 11, variant: "muted" })));
      const y2 = y1 + 34;
      out.push(label("h3", 24, y2 + 4, "Costs: weights that moved", { anchor: "start", size: 13, variant: part >= 3 ? null : "muted" }));
      out.push({ k: "box", id: "c-all", x: X0, y: y2 - 9, w: X1 - X0, h: 18, state: "muted" });
      if (part >= 3) {
        out.push({ k: "box", id: "c-moved", x: X0, y: y2 - 9, w: Math.max(3, ((X1 - X0) * moved) / WEIGHTS), h: 18, state: moved === WEIGHTS ? "warn" : "done" });
        out.push(label("c-v", X1 + 14, y2 + 4, `${file} KB`, { anchor: "start", size: 12, variant: "mono" }));
      }
      return out;
    });
    rec.snap(`${what} ${runs.length} copies of the practice model were taught this way, with ${runs.length} seeds. Each will be a dot on every line, and the upright marks show the score before the lesson.`, { part: 0 });
    rec.snap(`Learned. Recipes it was shown: ${span(runs, LEARNS[0][1])}. Pairings of food and dish that were held back: ${span(runs, LEARNS[1][1])}. Things that are not food, declined: ${span(runs, LEARNS[2][1])}. All three were 0% before.`, { part: 1 });
    rec.snap(`Kept. A story about a name: ${span(runs, KEEPS[0][1])}. The world outside: ${span(runs, KEEPS[4][1])}, and it declines a violent story in ${span(runs, KEEPS[5][1])} of tries, where both were 100% before the lesson.`, { part: 2 });
    const bill = moved === WEIGHTS ? `Every one of the ${count(WEIGHTS)} weights moved, so what you hand over is a whole second model of ${file} KB.` : `${count(moved)} of the ${count(WEIGHTS)} weights are new and the base model is untouched. You hand over a file of ${file} KB, where the whole model has ${SIZE} KB.`;
    rec.snap(`Costs. ${bill}`, { part: 3 });
    return { frames: rec.frames };
  },
};
