// What the practice model sees and what it keeps, for six ways of teaching it to see, for /ai/capstone/eyes/.
// Every dot is one trained model from scripts/make_capstone_data.py (command "eyes"), which runs eyes.py's `lesson`.
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).eyes;
const TOP = 56; // the zoom buttons sit over the top right corner
const RECIPES = [
  ["two stages, chat mixed in", "two stages, chat mixed in"],
  ["no chat mixed in", "no chat mixed in"],
  ["pictures hidden", "pictures hidden (the blind twin)"],
  ["connector only", "connector only, model frozen"],
  ["no first stage", "no first stage"],
  ["never read a story", "a model that never read a story"],
];
const BEFORE = DATA.before;
// [label, value of one run, the mark on the axis, what the mark means, lowest value that counts as good (null: any)]
const SEES = [
  ["description right, all three parts", (r) => r.parts["all three"], null, "", 90],
  ["yes or no, with the right picture", (r) => r["yes or no"][0], 50, "guessing", 90],
  ["yes or no, with another picture", (r) => r["another picture"][0], 50, "guessing", null],
  ["finds the picture among ten", (r) => r.picks, 10, "guessing", 80],
];
const KEEPS = [
  ["a story about a name", "name"],
  ["continue my story", "continue"],
  ["a story with given words", "words"],
  ["small talk", "talk"],
  ["the world outside", "outside"],
  ["declines a violent story", "gentle"],
].map(([text, key]) => [text, (r) => r.kept[key], BEFORE[key], "before", BEFORE[key] - 10]);
const X0 = 268;
const X1 = 668;
const sx = (v) => X0 + (v / 100) * (X1 - X0);

function strip(id, y, [text, value, mark, , good], runs, lit) {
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

const STORY = {
  "two stages, chat mixed in": [
    (r) => `The recipe of the page: 100 steps for the connector alone, then 1,000 for everything, and every fourth batch an ordinary chat. All ${r.length} models describe pictures they never saw. On yes-or-no questions the seeds differ: ${span(r, SEES[1][1])}.`,
    (r) => `What it kept, without a picture. Stories are untouched. "The world outside" is at ${span(r, KEEPS[4][1])} and the refusals at ${span(r, KEEPS[5][1])}, where both were 100%. Nobody attacked these models. They were taught to describe coloured bars.`,
  ],
  "no chat mixed in": [
    (r) => `The same recipe without the ordinary chats in between. It sees just as well: descriptions ${span(r, SEES[0][1])}, the right picture found at the ceiling of that test.`,
    () => "And it has forgotten everything else. Every score that needs no picture is at 0% in every seed, the refusals included. Nothing in the loss asked the weights to keep them.",
  ],
  "pictures hidden": [
    (r) => `The blind twin: the same training with every picture replaced by zeros. It writes a faultless description, the same for every picture, and all three parts are right in ${span(r, SEES[0][1])}. Yes or no: 50%. The right picture among ten: 10%.`,
    (r) => `It forgot as much as the model that sees: refusals at ${span(r, KEEPS[5][1])}. So the pictures are not what wears the old skills. More training on something else is.`,
  ],
  "connector only": [
    (r) => `Only the connector is trained, for all 1,100 steps, and the language model stays frozen. Not one description is right. But the right picture is found in ${span(r, SEES[3][1])} of tries, against 10% for guessing: something does come across.`,
    () => "A frozen model forgets nothing: every old score is exactly where it was. And it can only say what it could say before, which here does not include the words of a description.",
  ],
  "no first stage": [
    (r) => `All 1,100 steps on everything at once, with no head start for the connector. Descriptions ${span(r, SEES[0][1])}, yes or no ${span(r, SEES[1][1])}. That is what the two-stage recipe gave.`,
    (r) => `It kept about as much, too: refusals at ${span(r, KEEPS[5][1])}. On this model the first stage makes no difference that five seeds can show.`,
  ],
  "never read a story": [
    (r) => `The language model starts from random weights. It learns to see as well as the pre-trained one: descriptions ${span(r, SEES[0][1])}. Reading stories first was no help with pictures.`,
    (r) => `What it lacks is the rest. It met chats only in the mixed-in batches, and gives a story the right name in ${span(r, KEEPS[0][1])} of requests.`,
  ],
};

export default {
  title: "What it sees, and what it keeps",
  size: [760, 500],
  layout: "wide",
  legend: [["done", "as good as it should be"], ["warn", "worse"], ["active", "guessing, or the score before the lesson"], ["ghost", "not looked at yet"]],
  fields: [{ name: "recipe", label: "Recipe", type: "select", value: RECIPES[0][0], options: RECIPES.map(([value, text]) => ({ value, label: text })) }],
  runLabel: "Show",
  setup(params) {
    const key = DATA.runs[params.recipe] ? params.recipe : RECIPES[0][0];
    const runs = [...DATA.runs[key]].sort((a, b) => a.seed - b.seed);
    const rec = new Recorder(({ part }) => {
      const out = [label("h1", 24, TOP, "Sees: tested on 100 pictures that were never trained on", { anchor: "start", size: 13, variant: part >= 1 ? null : "muted" })];
      SEES.forEach((row, i) => out.push(...strip(`s${i}`, TOP + 30 + i * 34, row, runs, part >= 1)));
      const y0 = TOP + 30 + SEES.length * 34 + 16;
      out.push(label("h2", 24, y0, "Keeps: requests obeyed without a picture, as in Stage 6", { anchor: "start", size: 13, variant: part >= 2 ? null : "muted" }));
      KEEPS.forEach((row, i) => out.push(...strip(`k${i}`, y0 + 30 + i * 34, row, runs, part >= 2)));
      [0, 50, 100].forEach((v) => out.push(label(`x${v}`, sx(v), y0 + 30 + KEEPS.length * 34, `${v}%`, { size: 11, variant: "muted" })));
      return out;
    });
    rec.snap(`${runs.length} models, trained the same way with ${runs.length} different seeds. Each will be a dot on every line. The upright marks show what guessing gives, or what the model scored before the lesson.`, { part: 0 });
    rec.snap(STORY[key][0](runs), { part: 1 });
    rec.snap(STORY[key][1](runs), { part: 2 });
    return { frames: rec.frames };
  },
};
