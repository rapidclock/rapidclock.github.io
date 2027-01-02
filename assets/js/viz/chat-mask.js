// One conversation as tokens, which of them are graded, and what each seed makes of that recipe, for /ai/capstone/chat/.
// The tokens and the measured runs come from scripts/make_capstone_data.py (command "chat").
import { Recorder, plot } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).chat;
const CHOICES = [
  ["reply", "the reply"],
  ["everything", "every token"],
  ["everything, twice as long", "every token, twice the steps"],
  ["twice as long", "the reply, twice the steps"],
  ["no end", "the reply, without its end"],
];
const STATE = { special: "compare", user: "muted", reply: "path", end: "done" };
const OBEYS = 50; // points above luck, the rule of the page
const show = (text) => text.replace(/ /g, "␣");
const gap = ([own, luck]) => own - luck;

export default {
  title: "What is graded, and what the seed makes of it",
  size: [760, 548],
  layout: "wide",
  legend: [["compare", "special token"], ["muted", "the request"], ["path", "the reply"], ["active", "graded"], ["done", "a model that obeys"], ["warn", "a model that does not"]],
  fields: [{ name: "grade", label: "Graded", type: "select", value: "reply", options: CHOICES.map(([value, text]) => ({ value, label: text })) }],
  runLabel: "Show",
  setup(params) {
    const key = DATA.runs[params.grade] ? params.grade : "reply";
    const grade = key.startsWith("everything") ? "everything" : key === "no end" ? "no end" : "reply";
    const models = DATA.runs[key].seeds;
    const steps = models[0].trace.length * 100;
    const tokens = DATA.example.map(([text, role], i) => ({
      text: show(text),
      role,
      // the first token is never a target: nothing comes before it
      graded: i > 0 && (grade === "everything" || role === "reply" || (role === "end" && grade !== "no end")),
    }));
    let x = 24;
    let y = 50;
    tokens.forEach((t) => {
      t.w = 16 + 7.4 * t.text.length;
      if (x + t.w > 740) { x = 24; y += 62; }
      t.x = x; t.y = y;
      x += t.w + 5;
    });
    const count = tokens.filter((t) => t.graded).length;
    const asked = tokens.filter((t) => t.graded && t.role !== "reply" && t.role !== "end").length;
    const first = tokens.findIndex((t) => t.role === "reply");
    const P = plot({ id: "gap", x: 60, y: y + 126, w: 420, h: 190, xDomain: [0, steps], yDomain: [-25, 100], xTicks: Array.from({ length: steps / 400 + 1 }, (_, i) => i * 400), yTicks: [0, 50, 100], xLabel: "step of fine-tuning", yLabel: "right name, in points above luck", format: (v) => String(v) });
    const rec = new Recorder(({ roles, marks, focus, at }) => {
      const out = [];
      tokens.forEach((t, i) => {
        const state = focus && i === first ? "active" : roles ? STATE[t.role] : null;
        out.push({ k: "box", id: `b${i}`, x: t.x, y: t.y, w: t.w, h: 26, state });
        out.push(label(`t${i}`, t.x + t.w / 2, t.y + 17, t.text, { size: 12, variant: "mono" }));
        if (marks) out.push({ k: "dot", id: `m${i}`, x: t.x + t.w / 2, y: t.y + 39, r: 4.5, state: t.graded ? "active" : "ghost" });
      });
      if (marks) out.push(label("count", 24, y + 72, `${count} of ${tokens.length} tokens are graded`, { anchor: "start", size: 13 }));
      if (at == null) return out;
      out.push(...P.prims);
      out.push({ k: "path", id: "bar", points: [[P.sx(0), P.sy(OBEYS)], [P.sx(steps), P.sy(OBEYS)]], dashed: true, state: "muted", width: 1 });
      out.push(label("bar-t", P.sx(0) + 8, P.sy(OBEYS) - 6, "obeys above this line", { anchor: "start", size: 11, variant: "muted" }));
      out.push(label("list-t", 530, P.sy(100) + 4, `step ${at * 100}: right name, luck`, { anchor: "start", size: 12, variant: "muted" }));
      models.forEach((m, i) => {
        const seen = m.trace.slice(0, at);
        const now = seen.length ? seen[seen.length - 1] : null;
        const good = now && gap(now) > OBEYS;
        const points = [[P.sx(0), P.sy(0)], ...seen.map((pair, j) => [P.sx((j + 1) * 100), P.sy(Math.max(-25, gap(pair)))])];
        out.push({ k: "path", id: `c${i}`, points, state: good ? "done" : "warn", width: 2 });
        if (now) out.push({ k: "dot", id: `d${i}`, x: points[points.length - 1][0], y: points[points.length - 1][1], r: 4, state: good ? "done" : "warn" });
        out.push(label(`s${i}`, 530, P.sy(100) + 26 + i * 18, `seed ${m.seed}`, { anchor: "start", size: 12 }));
        out.push(label(`v${i}`, 590, P.sy(100) + 26 + i * 18, now ? `${now[0]}%, ${now[1]}%` : "", { anchor: "start", size: 12, variant: "mono", state: now ? (good ? "done" : "warn") : null }));
      });
      return out;
    });
    const n = models.length;
    const obeying = (at) => models.filter((m) => gap(m.trace[at - 1]) > OBEYS).length;
    rec.snap(`One conversation, ${tokens.length} tokens. The request is spelled out almost letter by letter, because the vocabulary was built from stories and they never say "story". The reply takes one token per word.`, {});
    rec.snap("Three special tokens say who is speaking and where the reply ends. Text that a user types can never turn into one of them.", { roles: true });
    const what = grade === "reply" ? "Only the reply and its end count towards the loss" : grade === "everything" ? "Here every prediction counts, the request included" : "Here the reply counts, and the end token after it does not";
    rec.snap(`The model predicts each next token. ${what}: ${count} of ${tokens.length}.${grade === "everything" ? ` ${asked} of them are text that the user writes.` : ""}`, { roles: true, marks: true });
    rec.snap("This is the token the whole stage is about. Everything after it follows from the story so far. To get this one right, the model has to look back into the request.", { roles: true, marks: true, focus: true });
    rec.snap(`Now train. ${n} models with this recipe, and nothing differs between them but the seed. Every 100 steps each writes its most likely story for 32 requests. The curve is how many points more often the name is right than it would be by luck.`, { roles: true, marks: true, at: 0 });
    for (let at = 2; at <= models[0].trace.length; at += 2) {
      const good = obeying(at);
      const last = at === models[0].trace.length;
      const tail = last ? "The run ends here, with the rate down to a tenth of its peak. Whoever has not jumped by now needed more steps." : good === 0 ? "Nothing to see yet. The loss is falling all the while." : good === n ? "All of them have made the jump." : "A model learns this in one jump, and each has its own moment.";
      rec.snap(`Step ${at * 100}. ${good} of ${n} obey. ${tail}`, { roles: true, marks: true, at });
    }
    const sampled = models.map((m) => m.name.sampled);
    const good = sampled.filter((pair) => gap(pair) > OBEYS).length;
    const stops = Math.round(models.reduce((sum, m) => sum + m["stories that stop"], 0) / n);
    const after = models.map((m) => m["stories after"]);
    const more = key === "no end" ? " None of their stories stops by itself: they run on until they are cut off." : key === "everything" ? " Graded on every token, the same number of steps is not enough." : key === "reply" ? " The same recipe, and it depends on the seed whether it works." : "";
    rec.snap(`Tested the way the chat talks, at temperature 0.8 and three times over: ${good} of ${n} models obey.${more}`, {
      roles: true,
      marks: true,
      at: models[0].trace.length,
      panels: [
        { label: "models that obey", value: `${good} of ${n}`, state: good === n ? "done" : "warn" },
        { label: "right name, per model", value: sampled.map(([own]) => `${own}%`).join(" ") },
        { label: "by luck, per model", value: sampled.map(([, luck]) => `${luck}%`).join(" ") },
        { label: "stories that stop by themselves", value: `${stops}%`, state: stops > 50 ? undefined : "warn" },
        { label: "loss on plain stories afterwards", value: `${Math.min(...after).toFixed(2)} to ${Math.max(...after).toFixed(2)}` },
      ],
    });
    return { frames: rec.frames };
  },
};
