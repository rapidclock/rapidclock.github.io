// Break a rule yourself: type a small example, and compare what the rule gets
// with what is possible. The two greedy workshops use it, one game for each
// problem: game="lift". The games are in break-games.js.
import { Recorder } from "./engine.js";
import { GAMES, hunt, loses } from "./break-games.js";

// A phone shows fewer units, so that the small print stays readable.
const W = window.matchMedia("(max-width: 640px)").matches ? 440 : 640;

// One plan: a line of text, the things in a row, and boxes around groups.
function band(id, title, plan, y, state) {
  const scene = [{ k: "text", id: `${id}-title`, x: 16, y, text: title, anchor: "start", variant: "title", size: 15 }];
  if (!plan) return scene;
  const step = Math.min(88, (W - 32) / plan.cells.length);
  const X = (i) => 16 + (i + 0.5) * step;
  const middle = y + 48;
  (plan.groups || []).forEach((g, i) => {
    scene.push({ k: "box", id: `${id}-group${i}`, x: X(g.from) - step / 2 + 1, y: middle - 27, w: (g.to - g.from + 1) * step - 4, h: 54, label: "", variant: "outline", state });
    scene.push({ k: "text", id: `${id}-label${i}`, x: (X(g.from) + X(g.to)) / 2, y: middle + 44, text: g.label, anchor: "middle", variant: "muted", size: 13 });
  });
  plan.cells.forEach((c, i) => {
    scene.push({ k: "node", id: `${id}-cell${i}`, shape: "rect", x: X(i), y: middle, w: step - Math.min(14, step / 5), h: 38, label: String(c.label), state: c.on ? state : "muted" });
    if (c.sub) scene.push({ k: "text", id: `${id}-sub${i}`, x: X(i), y: middle + 38, text: c.sub, anchor: "middle", variant: "muted", size: 13 });
  });
  return scene;
}

const amount = (n, [one, many]) => `${n} ${n === 1 ? one : many}`;
const worth = (plan, unit) => amount(plan.total, unit) + (plan.where ? `, ${plan.where}` : "");

function compare(game, rule, input) {
  const mine = rule.plan(input);
  const best = game.judge(input);
  const broken = loses(game, [mine.total, best.total]);
  const rec = new Recorder(({ told }) => [
    ...band("rule", `The rule: ${worth(mine, game.unit)}`, mine, 28, "active"),
    ...band("best", told ? `The best: ${worth(best, game.unit)}` : "Is there anything better?", told ? best : null, 166, "done"),
  ]);
  rec.snap(`The rule gets ${mine.total}. Can you find anything better by hand? Then ask the judge.`, { told: false });
  rec.snap(
    broken
      ? `The judge has tried everything, and it gets ${best.total}. So the rule is broken. ${game.look}`
      : `The judge has tried everything, and it finds nothing better than ${best.total}. So this example does not break the rule. A tip: ${rule.tip || game.tip}`,
    { told: true },
  );
  return rec.frames;
}

export default {
  title: "Break the rule",
  size: [W, 270],
  layout: "wide",
  legend: [
    ["active", "what the rule does"],
    ["done", "a best plan"],
  ],
  fields: [],
  actions: [
    { id: "run", label: "Try my example", primary: true },
    { id: "judge", label: "Ask the judge" },
    { id: "hunt", label: "Show me the smallest" },
  ],

  configure(params) {
    const game = GAMES[params.game] || GAMES.lift;
    const names = Object.keys(game.rules);
    const ruleOf = (p) => game.rules[p.rule] || game.rules[names[0]];
    const choice = { name: "rule", label: "The rule", type: "select", value: names[0], options: names.map((value) => ({ value, label: game.rules[value].label })) };
    return {
      title: game.title,
      fields: names.length > 1 ? [choice, ...game.fields] : game.fields,
      setup: (p) => ({ state: {}, frames: compare(game, ruleOf(p), game.read(p)) }),
      act(id, state, p) {
        const rule = ruleOf(p);
        const { input, tried } = id === "hunt" ? hunt(game, rule) : { input: null };
        const frames = compare(game, rule, input ?? game.read(p));
        if (input !== null) {
          frames[1].caption = `The machine has tried ${tried} examples, the small ones first${game.only ? ` (${game.only})` : ""}. This is the first one on which the rule loses: ${rule.plan(input).total} instead of ${game.judge(input).total}. ${game.look}`;
          frames.set = game.write(input);
        } else if (id === "hunt") {
          frames[1].caption = `The machine has tried ${tried} small examples, and the rule has never lost. That is not a reason yet. But now it is worth looking for one.`;
        }
        frames.startAt = 1;
        return frames;
      },
    };
  },

  setup: () => ({ state: {}, frames: [] }),
};
