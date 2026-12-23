// Sorting as a tool: seven cards, sorted by a key that the reader chooses.
// Insertion sort keeps cards with the same key in their old order. Swapping the
// smallest one to the front does not, and the last frame says for whom.
import { Recorder } from "./engine.js";

const W = 720;
const H = 330;
const CARD = 88;
const GAP = 8;
const ROW_Y = 96;
const HAND_Y = 226;

const RACE = [
  ["Zoe", "South", 74], ["Eva", "East", 71], ["Mia", "North", 74], ["Ali", "North", 80],
  ["Ben", "South", 71], ["Tom", "East", 69], ["Ida", "North", 71],
];

const KEYS = {
  seconds: { parts: ["seconds"], says: "the time" },
  name: { parts: ["name"], says: "the name" },
  club: { parts: ["club"], says: "the club" },
  both: { parts: ["club", "seconds"], says: "the club, and then the time" },
};

const CODE = {
  insertion: ["for each card:", "  while the one before it", "        has a larger key:", "    go one place forwards", "  put the card there"],
  swap: ["for each place:", "  find the smallest key", "        from here to the end", "  swap that card to here"],
};

const slot = (i) => 16 + CARD / 2 + i * (CARD + GAP);
const keyOf = (card, parts) => parts.map((part) => card[part]);
const written = (key) => key.join(", ");

/** Like comparing words: the first part that differs decides. */
function compare(a, b) {
  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return a[i] < b[i] ? -1 : 1;
  return 0;
}

function draw(s) {
  const scene = [
    { k: "text", id: "title", x: 16, y: 26, text: `key: ${s.says}`, variant: "title", anchor: "start", size: 15 },
  ];
  s.cards.forEach((card, i) => {
    const x = slot(card.at ?? i);
    const y = card.up ? HAND_Y : ROW_Y;
    const state = card.state ?? (i < s.sorted ? "done" : undefined);
    scene.push(
      { k: "text", id: `k${card.id}`, x, y: y - 34, text: written(keyOf(card, s.parts)), variant: "mono", size: 12, state },
      { k: "node", id: `c${card.id}`, x, y, shape: "rect", w: CARD, h: 44, label: card.name, state },
      { k: "text", id: `t${card.id}`, x, y: y + 40, text: `${card.club}, ${card.seconds}`, size: 11, variant: "muted" },
      { k: "text", id: `n${card.id}`, x, y: y + 57, text: `came as no. ${card.id + 1}`, size: 10, variant: "muted" },
    );
  });
  return scene;
}

function start(parts, says, cards, rec) {
  return { parts, says, sorted: 0, looks: 0, moves: 0, cards, rec };
}

const panels = (s) => [{ label: "Comparisons", value: s.looks }, { label: s.unstable ? "Swaps" : "Moves", value: s.moves }];

function insertion(s, snap) {
  const { cards } = s;
  s.sorted = 1;
  snap(`One card alone is always in order. So <strong>${cards[0].name}</strong> stays.`, 1);
  for (let i = 1; i < cards.length; i++) {
    const card = cards[i];
    const key = keyOf(card, s.parts);
    card.up = true;
    card.state = "active";
    snap(`Pick up <strong>${card.name}</strong>. The key is ${written(key)}. The cards on the left are in order already.`, 1);
    let place = i;
    for (;;) {
      if (place === 0) {
        card.at = undefined;
        break;
      }
      const other = cards[place - 1];
      s.looks++;
      const order = compare(keyOf(other, s.parts), key);
      other.state = "compare";
      if (order <= 0) {
        snap(order === 0
          ? `${other.name} has <strong>the same key</strong>. That is not larger, so ${card.name} stays behind ${other.name}, who was here first.`
          : `${other.name} has ${written(keyOf(other, s.parts))}. That is smaller, so ${card.name} belongs right behind.`, 2);
        other.state = undefined;
        break;
      }
      s.moves++;
      cards[place] = other;
      cards[place - 1] = card;
      place--;
      snap(`${other.name} has ${written(keyOf(other, s.parts))}. That is larger, so ${other.name} moves one place back, and ${card.name} goes one place forwards.`, 4);
      other.state = undefined;
    }
    card.up = false;
    card.state = undefined;
    s.sorted = i + 1;
    snap(`<strong>${card.name}</strong> is in its place. ${i + 1} cards are in order now.`, 5);
  }
}

function swapping(s, snap) {
  const { cards } = s;
  s.unstable = true;
  for (let i = 0; i < cards.length - 1; i++) {
    let best = i;
    for (let j = i + 1; j < cards.length; j++) {
      s.looks++;
      if (compare(keyOf(cards[j], s.parts), keyOf(cards[best], s.parts)) < 0) best = j;
    }
    cards[best].state = "active";
    snap(`From place ${i + 1} to the end, <strong>${cards[best].name}</strong> has the smallest key: ${written(keyOf(cards[best], s.parts))}.`, 2);
    const chosen = cards[best];
    if (best !== i) {
      const other = cards[i];
      other.state = "compare";
      [cards[i], cards[best]] = [cards[best], cards[i]];
      s.moves++;
      snap(`${chosen.name} and ${other.name} change places. <strong>${other.name} jumps over everybody in between</strong>, whoever that is.`, 4);
      other.state = undefined;
    }
    chosen.state = undefined;
    s.sorted = i + 1;
  }
  s.sorted = cards.length;
}

/** Pairs with the same key that have changed their order. */
function overtaken(s, before) {
  const pairs = [];
  let same = null;
  for (let i = 0; i < s.cards.length; i++) {
    for (let j = i + 1; j < s.cards.length; j++) {
      const [a, b] = [s.cards[i], s.cards[j]];
      if (compare(keyOf(a, s.parts), keyOf(b, s.parts)) !== 0) continue;
      same ??= [a, b];
      if (before.indexOf(a) > before.indexOf(b)) pairs.push([a, b]);
    }
  }
  return { pairs, same };
}

function verdict(s, before) {
  const { pairs, same } = overtaken(s, before);
  if (!same) return "No two cards have the same key, so there is only one right order.";
  if (!pairs.length && s.unstable) return `${same[0].name} and ${same[1].name} have the same key, and they are still in their old order. <strong>That was luck.</strong> Nothing in this method takes care of it. Try the time as the key.`;
  if (!pairs.length) return `${same[0].name} and ${same[1].name} have the same key, and ${same[0].name} was in front before the sort. That has <strong>not changed</strong>, and it is so for all cards with the same key. This sort is stable.`;
  const [a, b] = pairs[0];
  a.state = b.state = "warn";
  return `Look at ${b.name} and ${a.name}. They have the same key, and before the sort, ${b.name} was in front. <strong>Now it is the other way round.</strong> This sort is not stable.`;
}

export default {
  title: "Sorting cards by a key",
  size: [W, H],
  legend: [
    ["active", "in the hand"],
    ["compare", "compared with it"],
    ["done", "in order"],
  ],
  code: CODE,
  fields: [
    {
      name: "key", label: "Key", type: "select", value: "seconds",
      options: [
        { value: "seconds", label: "the time" },
        { value: "name", label: "the name" },
        { value: "club", label: "the club" },
        { value: "both", label: "club and time, one key" },
        { value: "twice", label: "two sorts: time, then club" },
      ],
    },
    {
      name: "method", label: "Method", type: "select", value: "insertion",
      options: [
        { value: "insertion", label: "like cards in your hand" },
        { value: "swap", label: "swap the smallest to the front" },
      ],
    },
  ],
  runLabel: "Sort",

  setup(params) {
    const cards = RACE.map(([name, club, seconds], id) => ({ id, name, club, seconds }));
    const rounds = params.key === "twice" ? ["seconds", "club"] : [params.key];
    const method = params.method === "swap" ? swapping : insertion;
    let s = start(KEYS[rounds[0]].parts, KEYS[rounds[0]].says, cards);
    const rec = new Recorder(() => draw(s));
    const snap = (text, line) => rec.snap(text, { line, panels: panels(s) });
    snap(`Seven cards from a race. Above each card stands its <strong>key</strong>. The sort looks only at that, and at nothing else on the card.`, null);
    rounds.forEach((key, round) => {
      if (round > 0) {
        s = { ...start(KEYS[key].parts, KEYS[key].says, s.cards), looks: s.looks, moves: s.moves };
        snap("The first sort is done. Now the same cards again, with <strong>another key</strong>: the club.", null);
      }
      const before = [...s.cards];
      method(s, snap);
      const last = verdict(s, before);
      snap(last, null);
      s.cards.forEach((card) => (card.state = undefined));
    });
    if (rounds.length > 1) {
      const fine = s.cards.every((card, i, all) => i === 0 || compare(keyOf(all[i - 1], ["club", "seconds"]), keyOf(card, ["club", "seconds"])) <= 0);
      snap(fine
        ? "Sorted by club, and within each club by time, although the second sort has never looked at the time. The order of the first one was still there."
        : "Sorted by club. But within the clubs, the times are <strong>mixed up</strong>. The second sort has destroyed what the first one had done.", null);
    }
    return { state: s, frames: rec.frames, code: params.method === "swap" ? CODE.swap : CODE.insertion };
  },
};
