// One conversation as tokens, and which of them are graded, for /ai/capstone/chat/.
// The tokens and the measured results come from scripts/make_capstone_data.py (command "chat").
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).chat;
const CHOICES = [
  ["reply", "the reply"],
  ["everything", "every token"],
  ["no end", "the reply, without its end"],
];
const STATE = { special: "compare", user: "muted", reply: "path", end: "done" };
const show = (text) => text.replace(/ /g, "␣");

export default {
  title: "Which tokens are graded?",
  size: [760, 330],
  layout: "wide",
  legend: [["compare", "special token"], ["muted", "the request"], ["path", "the reply"], ["done", "end of the reply"], ["active", "graded"]],
  fields: [{ name: "grade", label: "Graded", type: "select", value: "reply", options: CHOICES.map(([value, text]) => ({ value, label: text })) }],
  runLabel: "Show",
  setup(params) {
    const grade = DATA.runs[params.grade] ? params.grade : "reply";
    const run = DATA.runs[grade];
    const tokens = DATA.example.map(([text, role], i) => ({
      text: show(text),
      role,
      // the first token is never a target: nothing comes before it
      graded: i > 0 && (grade === "everything" || role === "reply" || (role === "end" && grade !== "no end")),
    }));
    let x = 24;
    let y = 40;
    tokens.forEach((t) => {
      t.w = 16 + 7.4 * t.text.length;
      if (x + t.w > 740) { x = 24; y += 66; }
      t.x = x; t.y = y;
      x += t.w + 5;
    });
    const count = tokens.filter((t) => t.graded).length;
    const first = tokens.findIndex((t) => t.role === "reply");
    const rec = new Recorder(({ roles, marks, focus }) => {
      const out = [];
      tokens.forEach((t, i) => {
        const state = focus && i === first ? "active" : roles ? STATE[t.role] : null;
        out.push({ k: "box", id: `b${i}`, x: t.x, y: t.y, w: t.w, h: 26, state });
        out.push(label(`t${i}`, t.x + t.w / 2, t.y + 17, t.text, { size: 12, variant: "mono" }));
        if (marks) out.push({ k: "dot", id: `m${i}`, x: t.x + t.w / 2, y: t.y + 40, r: 4.5, state: t.graded ? "active" : "ghost" });
      });
      if (marks) out.push(label("count", 24, y + 84, `${count} of ${tokens.length} tokens are graded`, { anchor: "start", size: 13 }));
      return out;
    });
    const o = run.obeyed;
    rec.snap(`One conversation, ${tokens.length} tokens. The request is spelled out almost letter by letter, because the vocabulary was built from stories and they never say "story". The reply takes one token per word.`, {});
    rec.snap("Three special tokens say who is speaking and where the reply ends. Text that a user types can never turn into one of them.", { roles: true });
    const what = grade === "reply" ? "Only the reply and its end count towards the loss" : grade === "everything" ? "Here every prediction counts, the request included" : "Here the reply counts, and the end token after it does not";
    rec.snap(`The model predicts each next token. ${what}: ${count} of ${tokens.length}.${grade === "everything" ? " More than half of the loss is about text that the user writes." : ""}`, { roles: true, marks: true });
    rec.snap("This is the token the whole stage is about. Everything after it follows from the story so far. To get this one right, the model has to look back into the request.", { roles: true, marks: true, focus: true });
    const more = grade === "everything" ? ` With twice the steps it reaches ${DATA.runs["everything, twice as long"].obeyed.name}%.` : grade === "no end" ? " It never says that it is done, so every reply runs on until it is cut off." : "";
    rec.snap(`Measured: fine-tuned like this for 800 steps, the practice model gives the right name in ${o.name}% of its stories. The same replies judged against other requests pass in ${o.shuffled}%. ${run["stops by itself"]}% of replies stop by themselves.${more}`, {
      roles: true,
      marks: true,
      panels: [
        { label: "stories about the right name", value: `${o.name}%`, state: o.name > 90 ? "done" : "warn" },
        { label: "by luck (shuffled)", value: `${o.shuffled}%` },
        { label: "stories with the right words", value: `${o.words}%` },
        { label: "replies that stop by themselves", value: `${run["stops by itself"]}%`, state: run["stops by itself"] > 50 ? undefined : "warn" },
      ],
    });
    return { frames: rec.frames };
  },
};
