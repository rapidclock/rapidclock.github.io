// The games of the visual break-it.js: rules that sound right, and a judge.
// There is no drawing in here, so scripts/check_break_games.mjs can play them too.
//
// A game has
//   read(params)   what the reader typed, as an input (or a complaint)
//   write(input)   the same the other way round, to fill in the fields
//   unit           what is counted, for one and for many
//   rules          one or more rules, each with plan(input)
//   judge(input)   a best plan. It tries everything
//   small()        small inputs, the smallest first
//   only           which small inputs it leaves out, if it leaves out any
//   more           true if more is better, otherwise less is better
//   tip            what to try next (a rule can have a tip of its own)
// and a plan is { total, where, cells, groups }: what it is worth, and what to
// draw. `where` is a place that belongs to the plan, such as "at number 3".

// A sentence for the reader. The engine shows it instead of an error.
const complaint = (message) => Object.assign(new Error(message), { userMessage: message });

const sum = (list) => list.reduce((a, b) => a + b, 0);

function numbers(text, { least = 1, most, high, what }) {
  if (/[-−]\s*\d|\d[.]\d/.test(text)) throw complaint("Only whole numbers, please, and none below 0.");
  const list = String(text ?? "").match(/\d+/g)?.map(Number) || [];
  if (list.length < least || list.length > most) throw complaint(`Type ${least} to ${most} ${what}, with commas between them.`);
  if (list.some((n) => n > high)) throw complaint(`Numbers up to ${high} are enough here.`);
  return list;
}

// Every list with the values 1 to high: first all with one number, then with two, and so on.
function* lists(high, longest, from = 1) {
  for (let n = from; n <= longest; n++) {
    const list = Array(n).fill(1);
    for (;;) {
      yield [...list];
      let i = n - 1;
      while (i >= 0 && list[i] === high) list[i--] = 1;
      if (i < 0) break;
      list[i]++;
    }
  }
}

function* risingLists(high, longest, from) {
  for (const list of lists(high, longest, from)) if (list.every((n, i) => !i || list[i - 1] <= n)) yield list;
}

// All ways to take some of n things, as lists of true and false.
const selections = (n) => Array.from({ length: 2 ** n }, (_, bits) => Array.from({ length: n }, (_, i) => Boolean((bits >> i) & 1)));

const most = (plans) => plans.reduce((a, b) => (b.total > a.total ? b : a));
const least = (plans) => plans.reduce((a, b) => (b.total < a.total ? b : a));

const rowOf = (list) => ({ list: list.join(", ") });

/* What the plans look like ----------------------------------------- */

const stallPlan = (rents, taken) => ({
  total: sum(rents.filter((_, i) => taken[i])),
  cells: rents.map((r, i) => ({ label: r, on: taken[i] })),
});

const icePlan = (things, taken) => ({
  total: sum(things.filter((_, i) => taken[i]).map((t) => t.stars)),
  cells: things.map((t, i) => ({ label: `${t.price} €`, sub: `${t.stars} ★`, on: taken[i] })),
});

const shelfPlan = (prices, paid) => ({
  total: sum(prices.filter((_, i) => paid[i])),
  cells: prices.map((p, i) => ({ label: p, sub: paid[i] ? "paid" : "free", on: paid[i] })),
});

const crossings = (steps) => ({
  total: sum(steps.map((s) => Math.max(...s.who))),
  cells: steps.map((s) => ({ label: s.back ? `← ${s.who.join(" ")}` : `${s.who.join(" ")} →`, sub: `${Math.max(...s.who)} min`, on: true })),
});

const pathPlan = (path) => ({
  total: path.length - 1,
  cells: path.map((n, i) => ({ label: n, sub: !i ? "" : n === path[i - 1] + 1 ? "+1" : `×${n / path[i - 1]}`, on: true })),
});

const meetPlan = (homes, at) => ({
  where: `at number ${Math.round(10 * at) / 10}`,
  total: Math.round(10 * sum(homes.map((h) => Math.abs(h - at)))) / 10,
  cells: homes.map((h) => ({ label: h, sub: `walks ${Math.round(10 * Math.abs(h - at)) / 10}`, on: true })),
});

// sizes: how many people are in each trip, one after the other.
function lifts(floors, sizes) {
  let at = 0;
  const groups = sizes.map((size) => {
    const top = Math.max(...floors.slice(at, at + size));
    at += size;
    return { from: at - size, to: at - 1, label: `up to ${top}`, cost: top };
  });
  return { total: sum(groups.map((g) => g.cost)), cells: floors.map((f) => ({ label: f, on: true })), groups };
}

// Two together where the rule says so, everybody else alone.
function inPairs(floors, together) {
  const sizes = [];
  for (let i = 0; i < floors.length; i += sizes.at(-1)) sizes.push(i + 1 < floors.length && together(floors[i], floors[i + 1]) ? 2 : 1);
  return lifts(floors, sizes);
}

// The first `split` children go to one van, the others to the second one.
function twoVans(homes, split) {
  const groups = [[0, split], [split, homes.length]].map(([a, b]) => {
    const at = homes[(a + b - 1) >> 1];
    return { from: a, to: b - 1, label: `van at ${at}`, cost: sum(homes.slice(a, b).map((h) => Math.abs(h - at))) };
  });
  return { total: sum(groups.map((g) => g.cost)), cells: homes.map((h) => ({ label: h, on: true })), groups };
}

// pairs: who plays whom, as positions in the row.
function gamesPlan(players, pairs) {
  const other = new Map(pairs.flatMap(([a, b]) => [[a, b], [b, a]]));
  return { total: pairs.length, cells: players.map((p, i) => ({ label: p, sub: other.has(i) ? `plays ${players[other.get(i)]}` : "", on: other.has(i) })) };
}

/* Longer rules and judges ------------------------------------------ */

const FAIR = 2; // a game of chess is fair if the players are at most this far apart

function packInOrder({ things, money }, compare) {
  const taken = things.map(() => false);
  let left = money;
  const order = things.map((_, i) => i).sort((a, b) => compare(things[a], things[b]));
  for (const i of order) {
    if (things[i].price <= left) {
      taken[i] = true;
      left -= things[i].price;
    }
  }
  return icePlan(things, taken);
}

// Every way of crossing the bridge, the quickest first.
function quickestCrossing(times) {
  const queue = [{ here: times.map((_, i) => i), over: [], back: false, time: 0, steps: [] }];
  const seen = new Set();
  while (queue.length) {
    queue.sort((a, b) => a.time - b.time || a.steps.length - b.steps.length);
    const s = queue.shift();
    if (!s.here.length) return crossings(s.steps);
    const id = `${s.here}|${s.back}`;
    if (seen.has(id)) continue;
    seen.add(id);
    const side = s.back ? s.over : s.here;
    side.forEach((a, i) => side.slice(i).forEach((b) => {
      const who = a === b ? [a] : [a, b];
      const stay = side.filter((p) => !who.includes(p));
      const other = [...(s.back ? s.here : s.over), ...who].sort((p, q) => p - q);
      queue.push({ here: s.back ? other : stay, over: s.back ? stay : other, back: !s.back, time: s.time + times[who.at(-1)], steps: [...s.steps, { who: who.map((p) => times[p]), back: s.back }] });
    }));
  }
  return crossings([]);
}

// From the goal back to 0. Divides by the first of these numbers that works.
function backwards(goal, divisors) {
  const path = [goal];
  while (path[0]) {
    const by = path[0] > 1 && divisors.find((d) => path[0] % d === 0);
    path.unshift(by ? path[0] / by : path[0] - 1);
  }
  return pathPlan(path);
}

function allPairings(players, free = players.map((_, i) => i)) {
  if (free.length < 2) return [[]];
  const [first, ...rest] = free;
  const partners = rest.filter((i) => players[i] - players[first] <= FAIR);
  return [...allPairings(players, rest), ...partners.flatMap((i) => allPairings(players, rest.filter((k) => k !== i)).map((pairs) => [[first, i], ...pairs]))];
}

/* The games -------------------------------------------------------- */

export const GAMES = {
  stalls: {
    title: "Rent out the stalls: break the rule",
    unit: ["euro", "euros"],
    more: true,
    fields: [{ name: "list", label: "Rents, from left to right", value: "4, 6, 1, 5", size: 22 }],
    read: (p) => numbers(p.list, { most: 9, high: 99, what: "rents" }),
    write: rowOf,
    *small() {
      // No two equal neighbours, so it does not matter which one of them the rule takes.
      for (const rents of lists(3, 5)) if (rents.every((r, i) => r !== rents[i - 1])) yield rents;
    },
    rules: {
      rich: {
        label: "The most expensive one that is still allowed",
        plan(rents) {
          const taken = rents.map(() => false);
          rents.map((_, i) => i).sort((a, b) => rents[b] - rents[a] || a - b).forEach((i) => {
            if (!taken[i - 1] && !taken[i + 1]) taken[i] = true;
          });
          return stallPlan(rents, taken);
        },
      },
    },
    only: "I leave out rows in which two neighbours are equal, so that nobody can blame bad luck",
    judge: (rents) => most(selections(rents.length).filter((s) => s.every((t, i) => !t || !s[i - 1])).map((s) => stallPlan(rents, s))),
    tip: "Let the most expensive one stand between two others that are nearly as good.",
    look: "Look at the most expensive one. Who had to go because of it?",
  },

  torch: {
    title: "The torch at the bridge: break the rule",
    unit: ["minute", "minutes"],
    fields: [{ name: "list", label: "Minutes that each person needs", value: "1, 4, 5", size: 18 }],
    read: (p) => numbers(p.list, { least: 2, most: 6, high: 60, what: "people" }).sort((a, b) => a - b),
    write: rowOf,
    small: () => risingLists(6, 5, 2),
    rules: {
      escort: {
        label: "The fastest one brings the others over, one after the other",
        plan([first, ...others]) {
          return crossings(others.flatMap((t, i) => [...(i ? [{ who: [first], back: true }] : []), { who: [first, t] }]));
        },
      },
    },
    judge: quickestCrossing,
    tip: "You need at least four people, and two of them have to be slow.",
    look: "Who brings the torch back in the better plan? How did this person get over there?",
  },

  meet: {
    title: "The meeting point: break the rule",
    unit: ["step in all", "steps in all"],
    fields: [{ name: "list", label: "Where the people live", value: "1, 2, 3, 10, 19", size: 22 }],
    read: (p) => numbers(p.list, { least: 2, most: 8, high: 60, what: "homes" }).sort((a, b) => a - b),
    write: rowOf,
    *small() {
      for (const homes of risingLists(5, 5, 2)) if (homes[0] === 1 && sum(homes) % homes.length === 0) yield homes;
    },
    rules: {
      average: { label: "Meet at the average of all numbers", plan: (homes) => meetPlan(homes, sum(homes) / homes.length) },
      middle: {
        label: "Meet at the home of the middle person",
        tip: "If you cannot break this one, let the machine try. And if the machine cannot do it either, look for a reason.",
        plan: (homes) => meetPlan(homes, homes[(homes.length - 1) >> 1]),
      },
    },
    only: "I leave out those in which the average is not a whole number",
    judge: (homes) => least(homes.map((h) => meetPlan(homes, h))),
    tip: "Three people are enough. Let two of them live next door to each other.",
    look: "Move the meeting point by one step. How many people gain a step, and how many lose one?",
  },

  chess: {
    title: "Fair games of chess: break the rule",
    unit: ["game", "games"],
    more: true,
    fields: [{ name: "list", label: "How strong the players are", value: "1, 3, 4, 5", size: 22 }],
    read: (p) => numbers(p.list, { least: 2, most: 9, high: 60, what: "players" }).sort((a, b) => a - b),
    write: rowOf,
    *small() {
      for (const players of risingLists(6, 6, 2)) if (players[0] === 1) yield players;
    },
    rules: {
      closest: {
        label: "The two who are closest to each other play first",
        plan(players) {
          let free = players.map((_, i) => i);
          const pairs = [];
          while (free.length > 1) {
            let k = 0;
            for (let i = 1; i + 1 < free.length; i++) if (players[free[i + 1]] - players[free[i]] < players[free[k + 1]] - players[free[k]]) k = i;
            const [a, b] = [free[k], free[k + 1]];
            if (players[b] - players[a] > FAIR) break;
            pairs.push([a, b]);
            free = free.filter((i) => i !== a && i !== b);
          }
          return gamesPlan(players, pairs);
        },
      },
    },
    judge: (players) => most(allPairings(players).map((pairs) => gamesPlan(players, pairs))),
    tip: "Four players are enough. Let two of them be equally strong.",
    look: "Who is left over, and who could have played with them?",
  },

  stars: {
    title: "Ice creams with stars: break the rule",
    unit: ["star", "stars"],
    more: true,
    fields: [
      { name: "list", label: "Ice creams (euros:stars)", value: "1:2, 2:3, 3:5", size: 20 },
      { name: "money", label: "Your euros", type: "number", value: 4, min: 1, max: 30, size: 4 },
    ],
    read(p) {
      const things = [...String(p.list ?? "").matchAll(/(\d+)\s*[:/]\s*(\d+)/g)].map((m) => ({ price: Number(m[1]), stars: Number(m[2]) }));
      if (!things.length || things.length > 7) throw complaint("Type 1 to 7 ice creams such as 1:2, 2:3. First the euros, then the stars.");
      if (things.some((t) => !t.price || t.price > 30 || t.stars > 30)) throw complaint("Prices from 1 to 30 euros and up to 30 stars are enough here.");
      const money = Number(p.money);
      if (!Number.isInteger(money) || money < 1 || money > 30) throw complaint("How many euros do you have? Type a whole number from 1 to 30.");
      return { things, money };
    },
    write: ({ things, money }) => ({ list: things.map((t) => `${t.price}:${t.stars}`).join(", "), money: String(money) }),
    *small() {
      const kinds = [...lists(3, 2, 2)].map(([price, stars]) => ({ price, stars }));
      for (let n = 1; n <= 3; n++) {
        for (const pick of risingLists(kinds.length, n, n)) for (let money = 1; money <= 4; money++) yield { things: pick.map((i) => kinds[i - 1]), money };
      }
    },
    rules: {
      // Of two equal ones, each rule takes the better one, so it has no excuse.
      cheap: { label: "The cheapest one first", plan: (x) => packInOrder(x, (a, b) => a.price - b.price || b.stars - a.stars) },
      most: { label: "The one with the most stars first", plan: (x) => packInOrder(x, (a, b) => b.stars - a.stars || a.price - b.price) },
      per: { label: "The most stars per euro first", plan: (x) => packInOrder(x, (a, b) => b.stars * a.price - a.stars * b.price || b.stars - a.stars) },
    },
    judge: ({ things, money }) => most(selections(things.length).filter((s) => sum(things.filter((_, i) => s[i]).map((t) => t.price)) <= money).map((s) => icePlan(things, s))),
    tip: "Two or three ice creams are enough. Let the one that the rule likes best stand in the way of the others.",
    look: "What does the rule take first, and what can it no longer pay for?",
  },

  lift: {
    title: "The queue at the lift: break the rule",
    unit: ["floor", "floors"],
    fields: [{ name: "list", label: "Floors, the first in the queue on the left", value: "3, 1, 4, 4", size: 22 }],
    read: (p) => numbers(p.list, { most: 9, high: 60, what: "floors" }),
    write: rowOf,
    small: () => lists(4, 5),
    rules: {
      full: { label: "Always two together", plan: (floors) => inPairs(floors, () => true) },
      same: { label: "Together if they want the same floor", plan: (floors) => inPairs(floors, (a, b) => a === b) },
      close: { label: "Together if at most 1 floor apart", plan: (floors) => inPairs(floors, (a, b) => Math.abs(a - b) <= 1) },
      higher: { label: "Together if the second is not higher", plan: (floors) => inPairs(floors, (a, b) => b <= a) },
    },
    judge(floors) {
      const ways = (n) => (n < 0 ? [] : n === 0 ? [[]] : [2, 1].flatMap((size) => ways(n - size).map((rest) => [size, ...rest])));
      return least(ways(floors.length).map((sizes) => lifts(floors, sizes)));
    },
    tip: "Three people are enough, and often even two.",
    look: "Compare the first trip in the two plans. Who is still in the queue after it?",
  },

  machine: {
    title: "Three buttons: break the rule",
    unit: ["press", "presses"],
    fields: [{ name: "goal", label: "The number that you want", type: "number", value: 12, min: 1, max: 200, size: 5 }],
    read(p) {
      const goal = Number(p.goal);
      if (!Number.isInteger(goal) || goal < 1 || goal > 200) throw complaint("Type a whole number from 1 to 200.");
      return goal;
    },
    write: (goal) => ({ goal: String(goal) }),
    *small() {
      for (let goal = 1; goal <= 200; goal++) yield goal;
    },
    rules: {
      three: { label: "From the end: ÷3, else ÷2, else −1", plan: (goal) => backwards(goal, [3, 2]) },
      two: { label: "From the end: ÷2, else ÷3, else −1", plan: (goal) => backwards(goal, [2, 3]) },
    },
    judge(goal) {
      const best = [[0]];
      for (let n = 1; n <= goal; n++) {
        const before = [n - 1, ...[2, 3].filter((d) => n > 1 && n % d === 0).map((d) => n / d)];
        best.push([...before.map((m) => best[m]).reduce((a, b) => (b.length < a.length ? b : a)), n]);
      }
      return pathPlan(best[goal]);
    },
    tip: "Try numbers that you can divide by 2 or by 3, and that are 1 more than a very good number.",
    look: "Look at the last press in both plans. Which number does each one need before it?",
  },

  vans: {
    title: "Two ice cream vans: break the rule",
    unit: ["step in all", "steps in all"],
    fields: [{ name: "list", label: "Where the children live", value: "1, 2, 4, 9, 10, 16", size: 24 }],
    read: (p) => numbers(p.list, { least: 2, most: 9, high: 60, what: "homes" }).sort((a, b) => a - b),
    write: rowOf,
    *small() {
      for (const homes of risingLists(6, 5, 2)) if (homes[0] === 1) yield homes;
    },
    rules: {
      gap: {
        label: "Two groups, cut at the largest gap",
        plan(homes) {
          const gaps = homes.slice(1).map((h, i) => h - homes[i]);
          return twoVans(homes, gaps.indexOf(Math.max(...gaps)) + 1);
        },
      },
      half: { label: "Two groups, equally many children", plan: (homes) => twoVans(homes, homes.length >> 1) },
    },
    judge: (homes) => least(homes.slice(1).map((_, i) => twoVans(homes, i + 1))),
    tip: "Let one single child live a little apart from the others.",
    look: "How many children have to walk in each group, and how far?",
  },

  free: {
    title: "The next one is free: break the rule",
    unit: ["euro", "euros"],
    fields: [{ name: "list", label: "Prices on the shelf, from left to right", value: "3, 1, 6, 2", size: 22 }],
    read: (p) => numbers(p.list, { most: 9, high: 60, what: "prices" }),
    write: rowOf,
    small: () => lists(3, 5),
    rules: { take: { label: "Whenever something is free, take it", plan: (prices) => shelfPlan(prices, prices.map((_, i) => i % 2 === 0)) } },
    judge: (prices) => least(selections(prices.length).filter((paid) => paid.every((p, i) => p || paid[i - 1])).map((paid) => shelfPlan(prices, paid))),
    tip: "Three things are enough. Which one of them would you like to get for free?",
    look: "In the better plan, somebody pays for a thing that they could have had for free. What do they get for it?",
  },
};

export const totals = (game, rule, input) => [rule.plan(input).total, game.judge(input).total];

export const loses = (game, [mine, best]) => (game.more ? mine < best : mine > best);

// The first small input on which the rule loses, or null, and how many were tried.
export function hunt(game, rule) {
  let tried = 0;
  for (const input of game.small()) {
    tried++;
    if (loses(game, totals(game, rule, input))) return { input, tried };
  }
  return { input: null, tried };
}
