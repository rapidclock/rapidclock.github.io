// A hundred yes-or-no questions about photos, taken by a model that looks and by one that doesn't.
import { Recorder, rng } from "./engine.js";
import { fmt, label, num } from "./ml-common.js";

const THINGS = [["person", 0.8], ["car", 0.55], ["tree", 0.6], ["dog", 0.3], ["umbrella", 0.12], ["giraffe", 0.04]];

function questions(kind, r, n) {
  const q = [];
  while (q.length < n) {
    const there = THINGS.map(([, p]) => r.uniform() < p);
    const want = kind === "balanced" ? q.length % 2 === 0 : r.uniform() < 0.9;
    const options = kind === "balanced" ? [Math.floor(q.length / 2) % THINGS.length] : THINGS.map((_, i) => i).filter((i) => there[i] === want);
    if (!options.length) continue;
    q.push({ thing: options[Math.floor(r.uniform() * options.length)], yes: want });
  }
  return q;
}

export default {
  title: "Who needs the picture?",
  size: [760, 400],
  layout: "wide",
  legend: [["done", "right"], ["warn", "wrong"]],
  fields: [
    { name: "kind", label: "Questions", type: "select", value: "careless", options: [{ value: "careless", label: "Careless" }, { value: "balanced", label: "Balanced" }] },
    { name: "model", label: "Model", type: "select", value: "looks", options: [{ value: "looks", label: "Looks" }, { value: "blind", label: "Blind" }] },
    { name: "sight", label: "Eyesight", type: "range", min: 0, max: 100, step: 5, value: 85, live: true, when: { model: "looks" }, format: (v) => `${v}%` },
  ],
  setup(params) {
    const kind = params.kind === "balanced" ? "balanced" : "careless";
    const past = questions(kind, rng(1), 6000);
    const habit = THINGS.map((_, t) => {
      const own = past.filter((q) => q.thing === t);
      return own.filter((q) => q.yes).length / own.length;
    });
    const sight = params.model === "blind" ? 0 : num(params.sight, 85, 0, 100) / 100;
    const take = (qs, r) => qs.map((q) => {
      const [a, b] = [r.uniform(), r.uniform()];
      const said = params.model === "blind" ? habit[q.thing] > 0.5 : a < sight ? q.yes : b < habit[q.thing];
      return { ...q, said, right: said === q.yes };
    });
    const shown = take(questions(kind, rng(7), 100), rng(8));
    const many = take(questions(kind, rng(9), 10000), rng(10));
    const score = (100 * many.filter((q) => q.right).length) / many.length;
    const absent = many.filter((q) => !q.yes);
    const invented = (100 * absent.filter((q) => q.said).length) / absent.length;
    const rec = new Recorder(() => {
      const out = [];
      shown.forEach((q, i) => {
        const x = 30 + (i % 10) * 34;
        const y = 34 + Math.floor(i / 10) * 34;
        out.push({ k: "node", id: `q${i}`, shape: "rect", x: x + 15, y: y + 15, w: 30, h: 30, label: q.yes ? "yes" : "no", state: q.right ? "done" : "warn" });
      });
      out.push(label("cap", 200, 386, "the right answer to each question", { size: 12, variant: "muted" }));
      const bar = (id, y, name, v, state) => [
        label(`${id}n`, 420, y, name, { anchor: "start" }),
        { k: "box", id: `${id}o`, x: 420, y: y + 14, w: 300, h: 24, variant: "outline" },
        { k: "box", id: `${id}b`, x: 420, y: y + 14, w: Math.max(1, 3 * v), h: 24, state },
        label(`${id}v`, 720, y, `${fmt(v, 0)}%`, { anchor: "end", variant: "mono" }),
      ];
      out.push(...bar("s", 80, "Score", score, "done"));
      out.push(...bar("i", 170, "Says yes to things that are not there", invented, "warn"));
      out.push(...bar("y", 260, "Says yes at all", (100 * many.filter((q) => q.said).length) / many.length, "active"));
      return out;
    });
    const blind = params.model === "blind";
    rec.snap(
      kind === "careless"
        ? blind ? "It never saw a picture. The questions gave the answers away, since people ask about what they see." : "A good score. Remember it, and switch the model to Blind."
        : blind ? "Half of the answers are no, for every kind of thing. Habit is worth nothing here." : "The score now measures seeing.",
      { panels: [{ label: "score, 10,000 questions", value: `${fmt(score, 0)}%` }, { label: "questions whose answer is yes", value: `${Math.round((100 * many.filter((q) => q.yes).length) / many.length)}%` }] },
    );
    return { frames: rec.frames };
  },
};
