// Break a greedy rule: the rule's plan above the best plan, and a search for
// the smallest day on which they differ.
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 370;
const L = 40;
const R = 740;

const clash = (p, q) => p.a < q.b && q.a < p.b;
const RULES = {
  start: { name: "starts first", key: (m) => [m.a, m.b] },
  short: { name: "is shortest", key: (m) => [m.b - m.a, m.b] },
  few: { name: "has the fewest conflicts", key: (m, left) => [left.filter((o) => clash(m, o)).length, m.b] },
  end: { name: "ends first", key: (m) => [m.b, m.a] },
};
const TRAP = "0-3, 3-6, 6-9, 9-12, 5-7, 2-4, 2-4, 2-4, 8-10, 8-10, 8-10";

const less = (a, b) => a[0] - b[0] || a[1] - b[1] || 0;

function greedy(list, rule) {
  const chosen = [];
  let left = [...list];
  while (left.length) {
    const m = left.reduce((x, y) => (less(rule.key(y, left), rule.key(x, left)) < 0 ? y : x));
    chosen.push(m);
    left = left.filter((o) => o !== m && !clash(m, o));
  }
  return chosen;
}

// The judge: with or without the first one, all the way down.
function best(list) {
  if (!list.length) return [];
  const [m, ...rest] = list;
  const without = best(rest);
  const with_ = [m, ...best(rest.filter((o) => !clash(m, o)))];
  return with_.length >= without.length ? with_ : without;
}

const show = (m) => `${m.a}-${m.b}`;

export default {
  title: "Try to break the rule",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "taken by the rule"],
    ["done", "a best plan"],
    ["muted", "in the way"],
  ],
  code: ["rule(day):", "  while meetings are left:", "    take the best one", "      by the rule", "    remove what clashes", "judge(day):", "  try with AND without", "  each meeting", "hunt: all small days,", "  smallest first, until", "  rule < judge"],
  runLabel: "Run",
  fields: [
    {
      name: "rule",
      label: "Always take the one that",
      type: "select",
      value: "short",
      options: Object.entries(RULES).map(([value, r]) => ({ value, label: r.name })),
    },
    { name: "list", label: "Meetings", value: "1-4, 3-5, 4-8, 9-11, 10-12", size: 40 },
  ],
  actions: [
    { id: "hunt", label: "Hunt for a counterexample", primary: true },
    { id: "trap", label: "A trap with 11 meetings", when: { rule: "few" } },
    { id: "run", label: "Run" },
  ],

  setup(params) {
    const list = String(params.list ?? "")
      .split(/[,;]+/)
      .map((s) => s.match(/(\d+)\s*[-–]\s*(\d+)/))
      .filter(Boolean)
      .map((m, i) => ({ id: i, a: Number(m[1]), b: Number(m[2]) }))
      .filter((m) => m.b > m.a && m.b <= 24)
      .slice(0, 12);
    if (!list.length) throw inputError("Type meetings such as 1-4, 3-5. The end must be after the start, and at most 24.");
    return { state: {}, frames: play(list, RULES[params.rule] || RULES.short) };
  },

  act(id, state, params) {
    const rule = RULES[params.rule] || RULES.short;
    if (id === "trap") {
      const list = TRAP.split(", ").map((s, i) => ({ id: i, a: Number(s.split("-")[0]), b: Number(s.split("-")[1]) }));
      const frames = play(list, rule);
      frames.set = { list: TRAP };
      return frames;
    }
    if (id !== "hunt") return [];
    const hours = 6;
    const all = [];
    for (let a = 0; a < hours; a++) for (let b = a + 1; b <= hours; b++) all.push({ id: 0, a, b });
    let tried = 0;
    let found = null;
    const samples = [];
    const extend = (day, from, count) => {
      if (found) return;
      if (!count) {
        tried++;
        const list = day.map((m, i) => ({ ...m, id: i }));
        if (greedy(list, rule).length < best(list).length) found = list;
        else if ([5, 40, 300, 1200].includes(tried)) samples.push(list);
        return;
      }
      // The same meeting may come twice, as in the programs on the page.
      for (let i = from; i < all.length; i++) extend([...day, all[i]], i, count - 1);
    };
    for (let count = 1; count <= 4 && !found; count++) extend([], 0, count);
    const rec = new Recorder((s) => draw(s.list, s.view));
    samples.forEach((list) => rec.snap(`Trying all small days, one after the other. On this one the rule is as good as the judge. Next.`, { line: 9, list, view: { chosen: greedy(list, rule), best: best(list) } }));
    if (!found) {
      rec.snap(`${tried.toLocaleString("en")} small days tried, with up to 4 meetings between 0 and ${hours} o'clock, and not one counterexample. That is a good sign. It is not a proof${rule === RULES.few ? ": press the button with the trap" : ""}.`, { line: 10, list: samples.at(-1), view: { chosen: [], best: [] } });
      return rec.frames;
    }
    rec.snap(`Found after ${tried.toLocaleString("en")} days: ${found.map(show).join(", ")}. It is the smallest there is, so the reason is easy to see.`, { line: 11, list: found, view: { chosen: [], best: [] } });
    const frames = [...rec.frames, ...play(found, rule)];
    frames.set = { list: found.map(show).join(", ") };
    return frames;
  },
};

function draw(list, { chosen = [], gone = [], best: plan = [] } = {}) {
  const lo = Math.min(...list.map((m) => m.a));
  const hi = Math.max(...list.map((m) => m.b));
  const X = (t) => L + ((t - lo) * (R - L)) / (hi - lo);
  // Lanes, so that no two bars in a lane touch.
  const lanes = [];
  const lane = {};
  [...list].sort((p, q) => p.a - q.a || p.b - q.b).forEach((m) => {
    let i = lanes.findIndex((end) => end <= m.a);
    if (i < 0) i = lanes.push(0) - 1;
    lanes[i] = m.b;
    lane[m.id] = i;
  });
  const lh = Math.min(34, 130 / lanes.length);
  const second = 40 + lanes.length * lh + 48;
  const scene = [];
  const part = (name, title, y0, stateOf) => {
    scene.push({ k: "text", id: `${name}t`, x: L, y: y0 - 10, text: title, anchor: "start", variant: "title", size: 14 });
    list.forEach((m) => {
      const w = X(m.b) - X(m.a) - 4;
      scene.push({ k: "node", id: `${name}${m.id}`, shape: "rect", x: (X(m.a) + X(m.b)) / 2, y: y0 + (lane[m.id] + 0.5) * lh, w, h: lh - 5, label: w > 34 && lh > 17 ? show(m) : "", state: stateOf(m) });
    });
  };
  part("g", `The rule: ${chosen.length}`, 40, (m) => (chosen.includes(m) ? "active" : gone.includes(m) ? "muted" : undefined));
  part("b", plan.length ? `The best: ${plan.length}` : "The judge has not spoken yet", second, (m) => (plan.includes(m) ? "done" : plan.length ? "muted" : undefined));
  return scene;
}

function play(list, rule) {
  const rec = new Recorder((s) => draw(list, s.view));
  const chosen = [];
  let left = [...list];
  const gone = [];
  rec.snap(`The rule: always take the meeting that ${rule.name}, and remove whatever clashes with it.`, { line: 1, view: { chosen: [] } });
  while (left.length) {
    const m = left.reduce((x, y) => (less(rule.key(y, left), rule.key(x, left)) < 0 ? y : x));
    const out = left.filter((o) => o !== m && clash(m, o));
    chosen.push(m);
    gone.push(...out);
    left = left.filter((o) => o !== m && !out.includes(o));
    const why = rule === RULES.few ? ` (${out.length} ${out.length === 1 ? "conflict" : "conflicts"})` : "";
    rec.snap(`Take ${show(m)}${why}. ${out.length ? `${out.map(show).join(", ")} ${out.length === 1 ? "is" : "are"} now impossible.` : "Nothing clashes with it."}`, { line: 3, view: { chosen: [...chosen], gone: [...gone] } });
  }
  const plan = best(list);
  const worse = chosen.length < plan.length;
  rec.snap(worse ? `The judge tries everything and finds ${plan.length}: ${plan.map(show).join(", ")}. The rule has only ${chosen.length}. One such day is enough: this rule is wrong.` : `The judge finds ${plan.length} as well. The rule survives this day. ${rule === RULES.end ? "It survives every day, and the next page proves it." : "That says little. Hunt for a day on which it fails."}`, { line: 6, view: { chosen, gone, best: plan }, panels: [{ label: "Rule", value: chosen.length, state: worse ? "warn" : undefined }, { label: "Judge", value: plan.length }] });
  return rec.frames;
}
