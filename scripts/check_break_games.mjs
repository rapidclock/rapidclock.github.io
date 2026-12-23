#!/usr/bin/env node
// Plays the games behind the visual "Break the rule"
// (assets/js/viz/break-games.js), and compares them with what the greedy
// workshops say:
//   - the numbers that the pages name, for the rule and for the best plan;
//   - the smallest example that "Show me the smallest" finds for each rule;
//   - no rule is ever better than the judge, who tries everything;
//   - an example that the machine writes into the fields can be read again.
//
//   node scripts/check_break_games.mjs

import { GAMES, hunt, loses, totals } from "../assets/js/viz/break-games.js";

let failures = 0;
let checks = 0;
function check(ok, msg) {
  checks++;
  if (ok) return;
  failures++;
  if (failures <= 20) console.error(`FAIL ${msg}`);
}

const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const show = (input) => JSON.stringify(input);

/* The examples on the pages ------------------------------------------- */

// game, what the reader types, and for each rule [what it gets, the best]
const PAGES = [
  ["stalls", { list: "4, 6, 1, 5" }, { rich: [11, 11] }],
  ["torch", { list: "1, 2, 5, 10" }, { escort: [19, 17] }],
  ["meet", { list: "1, 2, 3, 10, 19" }, { average: [30, 26], middle: [26, 26] }],
  ["chess", { list: "11, 4, 9, 1, 6, 3, 14, 5" }, { closest: [3, 3] }],
  ["stars", { list: "3:6, 1:2, 4:7, 2:1, 5:3, 7:8", money: "7" }, { cheap: [9, 13], most: [8, 13], per: [9, 13] }],
  ["lift", { list: "2, 7, 7, 3, 9, 4" }, { full: [23, 21] }],
  ["free", { list: "3, 1, 6, 2, 9, 4" }, { take: [18, 10] }],
  ["machine", { goal: "10" }, { three: [5, 4], two: [5, 4] }],
  ["vans", { list: "1, 2, 4, 9, 10, 16" }, { gap: [16, 10] }],
];
for (const [name, typed, expected] of PAGES) {
  const game = GAMES[name];
  for (const [rule, want] of Object.entries(expected)) {
    const got = totals(game, game.rules[rule], game.read(typed));
    check(same(got, want), `${name}, "${rule}" on ${show(typed)}: the page says ${want}, the visual ${got}`);
  }
}

/* The smallest example against each rule ------------------------------ */

const ice = (money, ...things) => ({ things: things.map(([price, stars]) => ({ price, stars })), money });
const SMALLEST = {
  // game: { rule: the example, or null if the rule is right }
  stalls: { rich: [2, 3, 2] },
  torch: { escort: [1, 1, 2, 2] },
  meet: { average: [1, 1, 4], middle: null },
  chess: { closest: [1, 2, 2, 4] },
  stars: { cheap: ice(2, [1, 1], [2, 2]), most: ice(2, [1, 2], [1, 2], [2, 3]), per: ice(3, [1, 1], [3, 2]) },
  lift: { full: [1, 2, 2], same: [1, 2], close: [1, 3], higher: [1, 2] },
  machine: { three: 10, two: 10 },
  vans: { gap: [1, 1, 3, 3, 6], half: [1, 1, 2] },
  free: { take: [1, 1, 2] },
};
for (const [name, game] of Object.entries(GAMES)) {
  for (const [key, rule] of Object.entries(game.rules)) {
    const want = SMALLEST[name]?.[key];
    check(want !== undefined, `${name}: the rule "${key}" has no expectation in this script`);
    const { input } = hunt(game, rule);
    check(same(input, want ?? null), `${name}, "${key}": the hunt finds ${show(input)}, expected ${show(want)}`);
  }
}

/* The judge, and the way through the fields --------------------------- */

for (const [name, game] of Object.entries(GAMES)) {
  for (const input of game.small()) {
    check(same(game.read(game.write(input)), input), `${name}: ${show(input)} is not the same after it was written into the fields`);
    for (const [key, rule] of Object.entries(game.rules)) {
      const [mine, best] = totals(game, rule, input);
      check(mine === best || loses(game, [mine, best]), `${name}: "${key}" gets ${mine} on ${show(input)}, but the judge only ${best}`);
    }
  }
}

console.log(`${checks} checks, ${failures} failed`);
process.exit(failures ? 1 : 0);
