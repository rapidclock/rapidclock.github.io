// The fewest coins for an amount: as a tree of questions, as the same tree
// with answers written down, and as a table.
import { Recorder, trimLine, cellRow, parseNumbers, inputError } from "./engine.js";

const W = 760;
const H = 480;

const CODE = {
  plain: ["fewest(rest):", "  if rest == 0:", "    return 0", "  ask fewest(rest - coin)", "    for every coin", "  return the best + 1"],
  memo: ["fewest(rest):", "  if rest is written down:", "    return that", "  ask fewest(rest - coin)", "    for every coin", "  write down the best + 1"],
  table: ["fewest[0] = 0", "for rest in 1 .. amount:", "  look at fewest[rest - coin]", "    for every coin", "  fewest[rest] = the best + 1", "# then, for the coins:", "go back from the amount:", "  which coin leads to", "  one fewer?"],
};

export default {
  title: "The fewest coins",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "this question"],
    ["compare", "waiting for answers"],
    ["done", "answered"],
    ["warn", "asked before"],
    ["path", "looked at, or chosen"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [
    {
      name: "mode",
      label: "Do",
      type: "select",
      value: "plain",
      options: [
        { value: "plain", label: "Ask every time" },
        { value: "memo", label: "Write answers down" },
        { value: "table", label: "Fill a table" },
      ],
    },
    { name: "coins", label: "Coins", value: "4, 3, 1", size: 10 },
    { name: "amount", label: "Amount", type: "number", value: 6, min: 1, max: 12, size: 4 },
  ],

  setup(params) {
    const mode = CODE[params.mode] ? params.mode : "plain";
    const coins = [...new Set(parseNumbers(params.coins, { min: 1, max: 12, limit: 4 }))].sort((a, b) => b - a);
    if (!coins.length) throw inputError("Type at least one coin.");
    const amount = Math.round(Number(params.amount));
    const most = mode === "plain" ? 7 : 12;
    if (!(amount >= 1 && amount <= 12)) throw inputError("The amount must be between 1 and 12.");
    if (amount > most) throw inputError("With more than 7, the tree does not fit here any more. That is just the problem. Choose one of the other ways.");
    return mode === "table" ? table(coins, amount) : tree(coins, amount, mode);
  },
};

const show = (n) => (n === Infinity ? "–" : String(n));

function tree(coins, amount, mode) {
  const memo = mode === "memo";
  const root = { id: "q", rest: amount, kids: [] };
  // Build the whole tree first, for the layout.
  const known = new Set();
  let nodes = 0;
  const grow = (t, depth) => {
    nodes++;
    t.depth = depth;
    if (nodes > 140) throw inputError("That tree would be too large. Choose a smaller amount or larger coins.");
    if (memo && known.has(t.rest)) {
      t.again = true;
      return;
    }
    if (t.rest > 0) coins.filter((c) => c <= t.rest).forEach((c) => {
      const kid = { id: `${t.id}${c}.`, rest: t.rest - c, coin: c, parent: t, kids: [] };
      t.kids.push(kid);
      grow(kid, depth + 1);
    });
    known.add(t.rest);
  };
  grow(root, 0);
  let deepest = 0;
  const leaves = (t) => {
    deepest = Math.max(deepest, t.depth);
    return t.kids.length ? t.kids.reduce((s, k) => s + leaves(k), 0) : 1;
  };
  const count = leaves(root);
  const slot = Math.min(80, (W - 60) / count);
  const r = Math.min(17, slot * 0.45);
  const level = Math.min(58, 320 / Math.max(1, deepest));
  let cursor = (W - slot * count) / 2;
  const put = (t) => {
    t.y = 34 + t.depth * level;
    if (!t.kids.length) {
      t.x = cursor + slot / 2;
      cursor += slot;
      return;
    }
    t.kids.forEach(put);
    t.x = (t.kids[0].x + t.kids.at(-1).x) / 2;
  };
  put(root);

  const states = {};
  const answers = {};
  const asked = Array(amount + 1).fill(0);
  const book = Array(amount + 1).fill(null);
  const cell = Math.min(44, 520 / (amount + 1));
  const rowX = (W - (amount + 1) * (cell + 6)) / 2 + 40;
  const rec = new Recorder(({ now = null, hit = null } = {}) => {
    const scene = [];
    const walk = (t) => {
      if (!states[t.id]) return;
      if (t.parent) {
        const e = trimLine(t.parent.x, t.parent.y, t.x, t.y, r, r);
        scene.push({ k: "edge", id: `e${t.id}`, ...e, label: slot > 40 ? String(t.coin) : "", state: states[t.id] === "done" ? "muted" : undefined });
      }
      scene.push({ k: "node", id: t.id, x: t.x, y: t.y, r, label: String(t.rest), state: t === now ? "active" : states[t.id] });
      if (answers[t.id] !== undefined && slot > 55) scene.push({ k: "text", id: `a${t.id}`, x: t.x + r + 4, y: t.y - 7, text: `= ${show(answers[t.id])}`, anchor: "start", size: 12 });
      t.kids.forEach(walk);
    };
    walk(root);
    scene.push({ k: "text", id: "rt", x: rowX - 14, y: H - 48, text: memo ? "written down" : "how often asked", anchor: "end", variant: "muted" });
    const values = memo ? book.map((b) => (b === null ? "" : show(b))) : asked.map((a) => a || "");
    scene.push(...cellRow(values, { id: "w", x: rowX, y: H - 48, size: cell, gap: 6, states: hit === null ? {} : { [hit]: memo ? "path" : asked[hit] > 1 ? "warn" : "active" } }).prims);
    return scene;
  });

  let questions = 0;
  const seen = {};
  const snap = (text, line, o) => rec.snap(text, { code: mode, line, panels: [{ label: "Questions", value: questions }], ...o });
  snap(`What is the fewest number of coins for ${amount}? The coins are ${coins.join(", ")}. Nobody knows, so ask for smaller amounts.`, 1, {});
  const ask = (t) => {
    questions++;
    asked[t.rest]++;
    states[t.id] = "active";
    if (t.again) {
      answers[t.id] = seen[t.rest];
      states[t.id] = "warn";
      snap(`${t.rest} again? The answer is written down: ${show(seen[t.rest])}. The whole part of the tree below it is not needed.`, 3, { now: null, hit: t.rest });
      return seen[t.rest];
    }
    if (t.rest === 0) {
      answers[t.id] = 0;
      if (memo) book[0] = 0;
      snap("Nothing is left to pay: 0 coins.", 3, { now: t, hit: 0 });
      states[t.id] = "done";
      return (seen[0] = 0);
    }
    const before = asked[t.rest] - 1;
    snap(before ? `What about ${t.rest}? That was asked ${before === 1 ? "once" : `${before} times`} before. But nobody remembers the answer, so begin again.` : `What about ${t.rest}?`, 4, { now: t, hit: t.rest });
    states[t.id] = before ? "warn" : "compare";
    let best = Infinity;
    let coin = null;
    for (const kid of t.kids) {
      const got = ask(kid) + 1;
      if (got < best) {
        best = got;
        coin = kid.coin;
      }
    }
    answers[t.id] = best;
    seen[t.rest] = best;
    if (memo) book[t.rest] = best;
    snap(best === Infinity ? `${t.rest} cannot be paid with these coins.` : `For ${t.rest}, the best is to begin with a ${coin}: ${best} coin${best === 1 ? "" : "s"}.${memo ? " Write it down." : ""}`, 6, { now: t, hit: t.rest });
    states[t.id] = before ? "warn" : "done";
    return best;
  };
  const result = ask(root);
  const repeats = asked.reduce((s, a) => s + Math.max(0, a - 1), 0);
  snap(result === Infinity ? `${amount} cannot be paid.` : `${result} coin${result === 1 ? "" : "s"} for ${amount}. ${questions} questions were asked. ${memo ? `Only ${known.size} of them took any work.` : `There are only ${known.size} different ones. ${repeats} were repetitions.`}`, 1, {});
  return { state: { result, questions }, frames: rec.frames };
}

function table(coins, amount) {
  const fewest = Array(amount + 1).fill(null);
  const cell = Math.min(48, (W - 100) / (amount + 1) - 8);
  const x0 = (W - (amount + 1) * (cell + 8) + 8) / 2;
  const y = 250;
  const cx = (i) => x0 + i * (cell + 8) + cell / 2;
  const rec = new Recorder(({ now = null, from = [], back = [], states = {} } = {}) => {
    const scene = [{ k: "text", id: "tt", x: x0, y: y + cell / 2 + 40, text: "amount, and above it the fewest coins", anchor: "start", variant: "muted" }];
    const arc = (a, b, coin, state) => {
      const span = Math.abs(b - a);
      scene.push({ k: "edge", id: `a${a}-${b}`, x1: cx(a), y1: y - cell / 2 - 3, x2: cx(b), y2: y - cell / 2 - 3, bend: (a < b ? -1 : 1) * (18 + span * 16), arrow: true, state, label: String(coin) });
    };
    from.forEach((f) => arc(f.at, now, f.coin, f.best ? "path" : "compare"));
    back.forEach((b) => arc(b.to, b.from, b.coin, "done"));
    scene.push(...cellRow(fewest.map((f) => (f === null ? "" : show(f))), { id: "f", x: x0, y, size: cell, gap: 8, states: { ...states, ...Object.fromEntries(from.map((f) => [f.at, f.best ? "path" : "compare"])), ...(now === null ? {} : { [now]: "active" }) } }).prims);
    return scene;
  });
  const snap = (text, line, o = {}) => rec.snap(text, { code: "table", line, ...o });
  fewest[0] = 0;
  snap("Begin at the other end, with the smallest amount. For 0, no coin is needed.", 1, { states: { 0: "active" } });
  for (let rest = 1; rest <= amount; rest++) {
    const from = coins.filter((c) => c <= rest).map((c) => ({ coin: c, at: rest - c, n: fewest[rest - c] }));
    const best = Math.min(...from.map((f) => f.n), Infinity);
    if (from.length) snap(`${rest}: the last coin could be ${from.map((f) => `a ${f.coin}, after ${f.at} (${show(f.n)})`).join(", or ")}. All of these are known already.`, 3, { now: rest, from });
    fewest[rest] = best + 1;
    const pick = from.find((f) => f.n === best && best !== Infinity);
    if (pick) pick.best = true;
    snap(pick ? `The smallest of them is ${best}. One more coin: ${best + 1}.` : `${rest} cannot be paid with these coins.`, 5, { now: rest, from: from.filter((f) => f.best) });
  }
  if (fewest[amount] === Infinity) {
    snap(`${amount} cannot be paid.`, 5);
    return { state: { result: Infinity }, frames: rec.frames };
  }
  const back = [];
  const states = { [amount]: "done" };
  for (let rest = amount; rest > 0; ) {
    const coin = coins.find((c) => c <= rest && fewest[rest - c] === fewest[rest] - 1);
    back.push({ from: rest, to: rest - coin, coin });
    states[rest - coin] = "done";
    snap(`Which coins are they? ${rest} needs ${fewest[rest]}, and ${rest - coin} needs ${fewest[rest - coin]}. So one of them is a ${coin}.`, 8, { back: [...back], states: { ...states } });
    rest -= coin;
  }
  snap(`${amount} = ${back.map((b) => b.coin).join(" + ")}. Every amount up to ${amount} was worked out exactly once.`, 9, { back, states });
  return { state: { result: fewest[amount] }, frames: rec.frames };
}
