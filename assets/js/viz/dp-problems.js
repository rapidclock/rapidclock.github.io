// The problems for dp-table.js (not a visual on its own). Each one says what a
// field means, which other fields it needs, and in which order a loop may go.
import { parseNumbers, inputError } from "./engine.js";

const range = (n) => Array.from({ length: n }, (_, i) => i);
const down = (n) => range(n).reverse();
const largest = (list) => Math.max(...list);
const smallest = (list) => Math.min(...list);
const total = (list) => list.reduce((a, b) => a + b, 0);
const word = (text, max, what) => {
  const w = String(text ?? "").trim();
  if (!w || [...w].length > max) throw inputError(`Type ${what} with 1 to ${max} letters.`);
  return [...w];
};

/* A bag for a flea market: from thing i on, with this much room. */
const bag = {
  title: "The bag, both ways",
  height: 340,
  fields: [
    { name: "items", label: "Things (kg:euros)", value: "3:14, 2:9, 6:30, 4:16", size: 22 },
    { name: "limit", label: "Limit in kg", type: "number", value: 10, min: 1, max: 12, size: 4 },
  ],
  orders: {
    loop: {
      label: "With a loop (iterative)",
      intro: "The question for thing i needs answers for thing i + 1. So the loop begins at the bottom, where nothing is left to decide.",
      code: ["best[end][…] = 0", "for i, from last to first:", "  for room in 0 .. limit:", "    a = best[i+1][room]", "    b = worth +", "      best[i+1][room - kg]", "    best[i][room] = max(a, b)", "return best[0][limit]"],
      at: { start: 1, base: 1, write: 7, end: 8 },
    },
  },
  ask: {
    code: ["best(i, room):", "  if written down:", "    return it", "  if i == end: return 0", "  a = best(i+1, room)", "  b = worth +", "    best(i+1, room - kg)", "  write down max(a, b)"],
    at: { known: 3, base: 4, look: 5, write: 8, end: 1 },
  },
  build(params) {
    const items = String(params.items ?? "")
      .split(/[,;]+/)
      .map((s) => s.match(/(\d+)\s*[:x/]\s*(\d+)/))
      .filter(Boolean)
      .map((m) => ({ kg: Number(m[1]), euros: Number(m[2]) }))
      .filter((it) => it.kg >= 1 && it.euros <= 199)
      .slice(0, 5);
    if (!items.length) throw inputError("Type things such as 3:14, 2:9. First the kilograms, then the euros.");
    const limit = Math.round(Number(params.limit));
    if (!(limit >= 1 && limit <= 12)) throw inputError("The limit must be between 1 and 12.");
    const n = items.length;
    return {
      left: 130,
      corner: "room in kg",
      rows: [...items.map((it) => `${it.kg} kg, ${it.euros} €`), "nothing left"],
      cols: range(limit + 1),
      first: [[0, limit]],
      order: () => down(n + 1).flatMap((i) => range(limit + 1).map((room) => [i, room])),
      question: (i, room) => (i === n ? `No things left, room for ${room} kg.` : `From the ${items[i].kg} kg thing on, with room for ${room} kg: what is the best?`),
      base: (i) => (i === n ? { v: 0, text: "Nothing is left to take, so nothing more can be won: 0." } : null),
      ways(i, room) {
        const { kg, euros } = items[i];
        const list = [{ from: [[i + 1, room]], join: (v) => v, say: (v) => `Leave the ${kg} kg thing: ${v}.` }];
        if (kg <= room) list.push({ name: `${kg} kg`, from: [[i + 1, room - kg]], join: (v) => v + euros, say: (v, rest) => `Take it: ${euros} + ${rest} = ${v}.` });
        return list;
      },
      pick: largest,
      decide: (v, results) => (results.length === 1 ? "It does not fit, so there is nothing to decide." : `The better one: ${v}.`),
      answer: (v) => `The answer to the first question: ${v} euros.`,
      back: (names) => `Follow the better choice from field to field, and you know what to pack: ${names.length ? names.join(" and ") : "nothing"}.`,
    };
  },
};

/* The longest text that reads the same both ways. */
const mirror = {
  title: "A range has two ends",
  height: 420,
  fields: [{ name: "text", label: "Word", value: "banana", size: 10 }],
  orders: {
    loop: {
      label: "Loop: i backwards, j forwards",
      intro: "The range from i to j needs shorter ranges inside it: a larger i, or a smaller j. So i runs backwards, and j runs forwards.",
      code: ["longest[i][i] = 1", "for i, from last to first:", "  for j in i+1 .. last:", "    if word[i] == word[j]:", "      2 + longest[i+1][j-1]", "    else: the better one of", "      longest[i+1][j]", "      longest[i][j-1]"],
      at: { start: 2, base: 1, write: 4, end: 2 },
    },
    size: {
      label: "Loop: short ranges first",
      intro: "Another order that works: first all ranges of 1 letter, then of 2, and so on. The table fills up along the diagonals.",
      code: ["longest[i][i] = 1", "for size in 2 .. n:", "  for each start i:", "    j = i + size - 1", "    if word[i] == word[j]:", "      2 + longest[i+1][j-1]", "    else: the better one of", "      longest[i+1][j]", "      longest[i][j-1]"],
      at: { start: 2, base: 1, write: 5, end: 2 },
    },
  },
  ask: {
    code: ["longest(i, j):", "  if written down:", "    return it", "  if i == j: return 1", "  if word[i] == word[j]:", "    2 + longest(i+1, j-1)", "  else: the better one of", "    longest(i+1, j)", "    longest(i, j-1)"],
    at: { known: 3, base: 4, look: 5, write: 5, end: 1 },
  },
  build(params) {
    const w = word(params.text, 9, "a word");
    const n = w.length;
    const part = (i, j) => `“${w.slice(i, j + 1).join("")}”`;
    return {
      left: 90,
      corner: "from … to",
      rows: w,
      cols: w,
      exists: (i, j) => j >= i,
      first: [[0, n - 1]],
      order: (how) => (how === "size" ? range(n).flatMap((s) => range(n - s).map((i) => [i, i + s])) : down(n).flatMap((i) => range(n - i).map((d) => [i, i + d]))),
      question: (i, j) => `The longest mirror text inside ${part(i, j)}?`,
      base: (i, j) => (i === j ? { v: 1, text: `${part(i, i)}: a single letter reads the same both ways. 1.` } : null),
      ways(i, j) {
        if (w[i] === w[j]) {
          if (j - i === 1) return [{ name: w[i] + w[j], from: [], join: () => 2, say: () => `${part(i, j)}: both letters are the same, and nothing is between them.` }];
          return [{ name: w[i] + w[j], from: [[i + 1, j - 1]], join: (v) => v + 2, say: (v, inside) => `${part(i, j)} begins and ends with ${w[i]}. Both count, plus what is best inside: 2 + ${inside}.` }];
        }
        return [
          { from: [[i + 1, j]], join: (v) => v, say: (v) => `${part(i, j)}: the ends differ. Without the first letter: ${v}.` },
          { from: [[i, j - 1]], join: (v) => v, say: (v) => `Without the last one: ${v}.` },
        ];
      },
      pick: largest,
      decide: (v) => `So it is ${v}.`,
      answer: (v) => `The longest mirror text has ${v} letters.`,
      back: () => "The coloured fields are the way to it. Wherever both ends were equal, both letters stay.",
    };
  },
};

/* Market stalls in a row: never two neighbours. */
const stalls = {
  title: "Never two neighbours",
  height: 220,
  fields: [{ name: "rent", label: "Rent of each stall", value: "6, 7, 6, 1, 2, 8", size: 20 }],
  orders: {
    loop: {
      label: "With a loop (iterative)",
      intro: "Field n answers: how much with only the first n stalls? It needs the two fields before it, so go from left to right.",
      code: ["most[0] = 0", "for n in 1 .. end:", "  leave = most[n-1]", "  take = rent + most[n-2]", "  most[n] = max(leave, take)", "return most[end]"],
      at: { start: 1, base: 1, write: 5, end: 6 },
    },
  },
  ask: {
    code: ["most(n):", "  if written down:", "    return it", "  if n == 0: return 0", "  leave = most(n-1)", "  take = rent + most(n-2)", "  write down the larger one"],
    at: { known: 3, base: 4, look: 5, write: 7, end: 1 },
  },
  build(params) {
    const rent = parseNumbers(params.rent, { min: 0, max: 99, limit: 10 });
    if (!rent.length) throw inputError("Type at least one rent.");
    const n = rent.length;
    return {
      left: 120,
      corner: "stalls so far",
      rows: ["most(n)"],
      cols: range(n + 1),
      under: ["", ...rent],
      underLabel: "rent",
      first: [[0, n]],
      order: () => range(n + 1).map((i) => [0, i]),
      question: (_, i) => `How much with the first ${i} stalls?`,
      base: (_, i) => (i === 0 ? { v: 0, text: "No stalls, no money: 0." } : null),
      ways: (_, i) => [
        { from: [[0, i - 1]], join: (v) => v, say: (v) => `Leave stall ${i}: as before, ${v}.` },
        i === 1
          ? { name: 1, from: [], join: () => rent[0], say: (v) => `Take it: ${v}.` }
          : { name: i, from: [[0, i - 2]], join: (v) => v + rent[i - 1], say: (v, rest) => `Take it: ${rent[i - 1]}, plus the best without its neighbour, ${rest}. That makes ${v}.` },
      ],
      pick: largest,
      decide: (v) => `Better: ${v}.`,
      answer: (v) => `The answer is in the last field: ${v} euros.`,
      back: (names) => `Go back along the better choices: the stalls ${[...names].reverse().join(", ")}.`,
    };
  },
};

/* The longest rising row that ends here. */
const rising = {
  title: "The longest rising row that ends here",
  height: 260,
  fields: [{ name: "row", label: "Numbers", value: "5, 2, 8, 6, 3, 6, 9, 7", size: 24 }],
  orders: {
    loop: {
      label: "With a loop (iterative)",
      intro: "Each field answers: how long can a rising row be if this number is its LAST one? It looks back at all smaller numbers before it.",
      code: ["for i in 0 .. end:", "  ends_at[i] = 1", "  for j in 0 .. i-1:", "    if row[j] < row[i]:", "      1 + ends_at[j] is", "      a possible answer", "return the largest field"],
      at: { start: 1, base: 2, write: 5, end: 7 },
    },
  },
  ask: {
    code: ["ends_at(i):", "  if written down:", "    return it", "  for each j before i:", "    if row[j] < row[i]:", "      1 + ends_at(j)", "  write down the largest", "# ask for EVERY i"],
    at: { known: 3, base: 7, look: 5, write: 7, end: 8 },
  },
  build(params) {
    const row = parseNumbers(params.row, { min: 0, max: 99, limit: 10 });
    if (!row.length) throw inputError("Type at least one number.");
    const before = (i) => range(i).filter((j) => row[j] < row[i]);
    return {
      left: 110,
      corner: "position",
      rows: ["ends_at"],
      cols: range(row.length),
      under: row,
      underLabel: "number",
      first: down(row.length).map((i) => [0, i]),
      order: () => range(row.length).map((i) => [0, i]),
      question: (_, i) => `The longest rising row that ends with the ${row[i]} in position ${i}?`,
      base: (_, i) => (before(i).length ? null : { v: 1, text: `No smaller number stands before the ${row[i]}. It is alone: 1.` }),
      ways: (_, i) => before(i).map((j) => ({ from: [[0, j]], join: (v) => v + 1, say: (v, old) => `After the ${row[j]}: ${old} + 1.` })),
      pick: largest,
      decide: (v) => `The longest one that ends with this number has ${v}.`,
      answer: (v, [, i]) => `It may end anywhere, so look through all fields. The largest is ${v}, at the ${row[i]}.`,
      back: () => "Follow the arrows back, and you have the row itself.",
    };
  },
};

/* The cheapest way through a grid. */
const grid = {
  title: "The cheapest way to the bottom right",
  height: 330,
  fields: [{ name: "toll", label: "Toll of each field, row by row", value: "1 2 9 1 / 4 9 1 1 / 1 1 1 8 / 9 9 1 1", size: 38 }],
  orders: {
    loop: {
      label: "Loop: row by row",
      intro: "You may go right or down. Each field needs the one above and the one on its left. Row by row, both are there in time.",
      code: ["for each row:", "  for each column:", "    a = the field above", "    b = the field to the left", "    toll + min(a, b)", "return the last field"],
      at: { start: 1, base: 1, write: 5, end: 6 },
    },
    cols: {
      label: "Loop: column by column",
      intro: "The other order works just as well. The field above and the one on the left still come first.",
      code: ["for each column:", "  for each row:", "    a = the field above", "    b = the field to the left", "    toll + min(a, b)", "return the last field"],
      at: { start: 1, base: 1, write: 5, end: 6 },
    },
  },
  ask: {
    code: ["cheapest(row, col):", "  if written down:", "    return it", "  if it is the first field:", "    return its toll", "  a = cheapest(row-1, col)", "  b = cheapest(row, col-1)", "  write down toll + min(a, b)"],
    at: { known: 3, base: 5, look: 6, write: 8, end: 1 },
  },
  build(params) {
    const toll = String(params.toll ?? "")
      .split("/")
      .map((line) => parseNumbers(line, { min: 0, max: 99, limit: 7 }))
      .filter((line) => line.length);
    if (!toll.length || toll.length > 5 || toll.some((line) => line.length !== toll[0].length)) throw inputError("Type up to 5 rows of the same length, with a / between them.");
    const h = toll.length;
    const w = toll[0].length;
    return {
      left: 120,
      maxW: 78,
      corner: "",
      rows: toll.map((line) => `toll ${line.join(" ")}`),
      cols: range(w).map((c) => `column ${c + 1}`),
      first: [[h - 1, w - 1]],
      order: (how) => (how === "cols" ? range(w).flatMap((c) => range(h).map((r) => [r, c])) : range(h).flatMap((r) => range(w).map((c) => [r, c]))),
      question: (r, c) => `The cheapest way to row ${r + 1}, column ${c + 1}?`,
      base: (r, c) => (r === 0 && c === 0 ? { v: toll[0][0], text: `Here we begin, and pay the toll of this field: ${toll[0][0]}.` } : null),
      ways(r, c) {
        const list = [];
        if (r > 0) list.push({ name: "down", from: [[r - 1, c]], join: (v) => v + toll[r][c], say: (v, old) => `From above: ${old} + ${toll[r][c]} = ${v}.` });
        if (c > 0) list.push({ name: "right", from: [[r, c - 1]], join: (v) => v + toll[r][c], say: (v, old) => `From the left: ${old} + ${toll[r][c]} = ${v}.` });
        return list;
      },
      pick: smallest,
      decide: (v, results) => (results.length === 1 ? "There is only one way to get here." : `Cheaper: ${v}.`),
      answer: (v) => `The cheapest way costs ${v}.`,
      back: (names) => `And back along the cheaper neighbours: ${[...names].reverse().join(", ")}.`,
    };
  },
};

/* What two texts have in common. */
const common = {
  title: "What two words have in common",
  height: 420,
  fields: [
    { name: "a", label: "First word", value: "market", size: 9 },
    { name: "b", label: "Second word", value: "magnet", size: 9 },
  ],
  orders: {
    loop: {
      label: "Loop: from the ends",
      intro: "Each field compares two REST texts: the first word from this row on, the second one from this column on. The rests get shorter towards the bottom right, so begin there.",
      code: ["last row, last column = 0", "for i, from last to first:", "  for j, from last to first:", "    if a[i] == b[j]:", "      1 + common[i+1][j+1]", "    else: the better one of", "      common[i+1][j]", "      common[i][j+1]"],
      at: { start: 1, base: 1, write: 4, end: 2 },
    },
  },
  ask: {
    code: ["common(i, j):", "  if written down:", "    return it", "  if a or b is over: 0", "  if a[i] == b[j]:", "    1 + common(i+1, j+1)", "  else: the better one of", "    common(i+1, j)", "    common(i, j+1)"],
    at: { known: 3, base: 4, look: 5, write: 5, end: 1 },
  },
  build(params) {
    const a = word(params.a, 7, "a word");
    const b = word(params.b, 9, "a word");
    const rest = (w, i) => (i === w.length ? "nothing" : `“${w.slice(i).join("")}”`);
    return {
      left: 90,
      corner: "",
      rows: [...a, "end"],
      cols: [...b, "end"],
      first: [[0, 0]],
      order: () => down(a.length + 1).flatMap((i) => down(b.length + 1).map((j) => [i, j])),
      question: (i, j) => `${rest(a, i)} and ${rest(b, j)}: how many letters in common?`,
      base: (i, j) => (i === a.length || j === b.length ? { v: 0, text: `One of the two is over: ${rest(a, i)} and ${rest(b, j)} have nothing in common. 0.` } : null),
      ways(i, j) {
        if (a[i] === b[j]) return [{ name: a[i], from: [[i + 1, j + 1]], join: (v) => v + 1, say: (v, old) => `Both rests begin with ${a[i]}. Use it, and go on behind it in both: 1 + ${old}.` }];
        return [
          { from: [[i + 1, j]], join: (v) => v, say: (v) => `${a[i]} is not ${b[j]}. Give up the ${a[i]}: ${v}.` },
          { from: [[i, j + 1]], join: (v) => v, say: (v) => `Give up the ${b[j]}: ${v}.` },
        ];
      },
      pick: largest,
      decide: (v) => `So: ${v}.`,
      answer: (v) => `The two whole words have ${v} letters in common, in this order.`,
      back: (names) => `The way through the table spells them: ${names.join("")}. A step down skips a letter of the first word, a step to the right one of the second.`,
    };
  },
};

/* Buying and selling with a barn that must be cleaned. */
const barn = {
  title: "The barn: three rows for three modes",
  height: 290,
  fields: [{ name: "prices", label: "Price on each day", value: "3, 6, 2, 7, 8, 1, 5", size: 22 }],
  orders: {
    loop: {
      label: "With a loop (iterative)",
      intro: "Each column is one day. Each row is one state of the barn in the evening. A field needs only the column before it.",
      code: ["before day 1: empty, 0 €", "for each day:", "  empty = max(empty,", "              cleaning)", "  full = max(full,", "             empty - price)", "  cleaning = full + price", "# all three at the same time"],
      at: { start: 1, base: 1, write: 2, end: 8 },
    },
  },
  ask: {
    code: ["most(day, barn):", "  if written down:", "    return it", "  before day 1: 0 or none", "  empty: was it empty,", "    or being cleaned?", "  full: was it full, or", "    did we buy today?", "  cleaning: we sold today"],
    at: { known: 3, base: 4, look: 5, write: 5, end: 1 },
  },
  build(params) {
    const prices = parseNumbers(params.prices, { min: 0, max: 99, limit: 9 });
    if (!prices.length) throw inputError("Type at least one price.");
    const n = prices.length;
    const names = ["empty", "full", "cleaning"];
    return {
      left: 110,
      corner: "day",
      rows: names,
      cols: range(n + 1),
      under: ["", ...prices],
      underLabel: "price",
      first: [[0, n], [2, n]],
      order: () => range(n + 1).flatMap((d) => [0, 1, 2].map((m) => [m, d])),
      question: (m, d) => `The most money after day ${d}, with the barn ${m === 2 ? "being cleaned" : names[m]}?`,
      base: (m, d) => (d > 0 ? null : m === 0 ? { v: 0, text: "Before the first day the barn is empty, and we have 0." } : { v: -Infinity, text: `Before the first day the barn cannot be ${m === 1 ? "full" : "in cleaning"}. Impossible: –.` }),
      ways(m, d) {
        const p = prices[d - 1];
        if (m === 0) return [
          { from: [[0, d - 1]], join: (v) => v, say: (v, old) => `Empty tonight. It was empty yesterday: ${old}.` },
          { from: [[2, d - 1]], join: (v) => v, say: (v, old) => `Or the cleaning is over: ${old}.` },
        ];
        if (m === 1) return [
          { from: [[1, d - 1]], join: (v) => v, say: (v, old) => `Full tonight. It was full yesterday: ${old}.` },
          { name: `buy on day ${d}`, from: [[0, d - 1]], join: (v) => v - p, say: (v, old) => `Or it was empty and we buy today: ${old} − ${p}.` },
        ];
        return [{ name: `sell on day ${d}`, from: [[1, d - 1]], join: (v) => v + p, say: (v, old) => (old === "–" ? "Cleaning tonight means that we sold today. But the barn was never full." : `Cleaning tonight: it was full, and we sell today. ${old} + ${p}.`) }];
      },
      pick: largest,
      decide: (v) => (v === -Infinity ? "Impossible." : `So: ${v}.`),
      answer: (v) => `At the end the barn should not be full. The better one of the other two: ${v}.`,
      back: (list) => (list.length ? `The way back says when: ${[...list].reverse().join(", ")}.` : "The best is to do nothing at all."),
    };
  },
};

/* Cutting a plank at given marks. */
const cuts = {
  title: "The price of cutting a plank",
  height: 360,
  fields: [{ name: "marks", label: "Both ends and the marks", value: "0, 3, 4, 5, 8", size: 18 }],
  orders: {
    size: {
      label: "Loop: short pieces first",
      intro: "A field is a piece of the plank, from the mark of its row to the mark of its column. A piece needs only shorter pieces, so do the short ones first.",
      code: ["no mark inside: 0", "for size in 2 .. n:", "  for each piece [i, j]:", "    for each mark k inside:", "      price[i][k]", "      + price[k][j]", "    length + the lowest one", "return the whole plank"],
      at: { start: 1, base: 1, write: 7, end: 8 },
    },
    loop: {
      label: "Loop: i backwards, j forwards",
      intro: "A piece from i to j needs pieces with a larger i or a smaller j. So i backwards and j forwards works as well.",
      code: ["no mark inside: 0", "for i, from last to first:", "  for j in i+2 .. last:", "    for each mark k inside:", "      price[i][k]", "      + price[k][j]", "    length + the lowest one", "return the whole plank"],
      at: { start: 2, base: 1, write: 7, end: 8 },
    },
  },
  ask: {
    code: ["price(i, j):", "  if written down:", "    return it", "  no mark inside: 0", "  for each mark k inside:", "    price(i, k) + price(k, j)", "  write down length", "    + the lowest one"],
    at: { known: 3, base: 4, look: 5, write: 7, end: 1 },
  },
  build(params) {
    const marks = [...new Set(parseNumbers(params.marks, { min: 0, max: 99, limit: 7 }))].sort((a, b) => a - b);
    if (marks.length < 3) throw inputError("Type both ends of the plank and at least one mark between them.");
    const n = marks.length;
    return {
      left: 110,
      maxW: 76,
      corner: "from … to",
      rows: marks.slice(0, -1),
      cols: marks,
      exists: (i, j) => j > i,
      first: [[0, n - 1]],
      order: (how) => (how === "loop" ? down(n - 1).flatMap((i) => range(n - 1 - i).map((d) => [i, i + 1 + d])) : range(n - 1).flatMap((s) => range(n - 1 - s).map((i) => [i, i + 1 + s]))),
      question: (i, j) => `What does it cost to cut the piece from ${marks[i]} to ${marks[j]} at all its marks?`,
      base: (i, j) => (j - i === 1 ? { v: 0, text: `From ${marks[i]} to ${marks[j]} there is no mark. Nothing to cut: 0.` } : null),
      ways: (i, j) =>
        range(j - i - 1).map((d) => {
          const k = i + 1 + d;
          const length = marks[j] - marks[i];
          return { name: marks[k], from: [[i, k], [k, j]], join: (a, b) => length + a + b, say: (v, a, b) => `${d === 0 ? `The piece from ${marks[i]} to ${marks[j]} costs its length, ${length}, whichever cut is first. ` : ""}First at ${marks[k]}: ${length} + ${a} + ${b} = ${v}.` };
        }),
      pick: smallest,
      decide: (v, results) => (results.length > 1 ? `Cheapest: ${v}.` : ""),
      answer: (v) => `The whole plank: ${v}.`,
      back: (names) => `The best first cut in each piece, from the outside in: ${names.join(", ")}.`,
    };
  },
};

/* A round trip: which places have been seen, and where are we? */
const PLACES = ["A", "B", "C", "D"];
const trip = {
  title: "A round trip: the set and the place",
  height: 430,
  fields: [{ name: "roads", label: "AB, AC, AD, BC, BD, CD", value: "4, 7, 3, 2, 6, 5", size: 18 }],
  orders: {
    loop: {
      label: "Loop: large sets first",
      intro: "Rows: which places have been seen. Columns: where we are now. The field says how long the REST of the trip is. The more has been seen, the shorter the rest, so begin with the full set.",
      code: ["full set: the way home", "for seen, large to small:", "  for each place here:", "    for each place to", "      that is not in seen:", "      road + rest[seen+to][to]", "    the shortest one", "return rest[{A}][A]"],
      at: { start: 1, base: 1, write: 7, end: 8 },
    },
  },
  ask: {
    code: ["rest(seen, here):", "  if written down:", "    return it", "  all seen: the way home", "  for each place to", "    that is not in seen:", "    road + rest(seen+to, to)", "  write down the shortest"],
    at: { known: 3, base: 4, look: 5, write: 8, end: 1 },
  },
  build(params) {
    const d = parseNumbers(params.roads, { min: 1, max: 99, limit: 6 });
    if (d.length !== 6) throw inputError("Type six lengths: AB, AC, AD, BC, BD and CD.");
    const road = Object.fromEntries(["01", "02", "03", "12", "13", "23"].flatMap((k, i) => [[k, d[i]], [k[1] + k[0], d[i]]]));
    const sets = [15, 13, 11, 7, 9, 5, 3, 1].reverse();
    const name = (s) => PLACES.filter((_, i) => (s >> i) & 1).join("");
    const rowOf = (s) => sets.indexOf(s);
    return {
      left: 110,
      maxW: 90,
      corner: "seen",
      rows: sets.map(name),
      cols: PLACES,
      exists: (r, c) => Boolean((sets[r] >> c) & 1) && (c !== 0 || sets[r] === 1),
      first: [[0, 0]],
      order: () => down(8).flatMap((r) => range(4).filter((c) => ((sets[r] >> c) & 1) && (c !== 0 || sets[r] === 1)).map((c) => [r, c])),
      question: (r, c) => `Seen: ${name(sets[r])}. We are in ${PLACES[c]}. How long is the rest?`,
      base: (r, c) => (sets[r] === 15 ? { v: road[`${c}0`], text: `Everything has been seen, and we are in ${PLACES[c]}. Only the way home to A is left: ${road[`${c}0`]}.` } : null),
      ways: (r, c) =>
        range(4)
          .filter((to) => !((sets[r] >> to) & 1))
          .map((to) => ({ name: PLACES[to], from: [[rowOf(sets[r] | (1 << to)), to]], join: (v) => v + road[`${c}${to}`], say: (v, rest) => `To ${PLACES[to]}: ${road[`${c}${to}`]} + ${rest} = ${v}.` })),
      pick: smallest,
      decide: (v, results) => (results.length > 1 ? `Shortest: ${v}.` : "There is no other place left."),
      answer: (v) => `The shortest round trip has length ${v}. 13 fields here, and only 6 trips. But with 15 places, it is some 100,000 fields against 87 billion trips.`,
      back: (names) => `The trip: A, ${names.join(", ")}, and home to A.`,
    };
  },
};

/* Dice: how many ways to a total. */
const dice = {
  title: "In how many ways do the dice show it?",
  height: 270,
  fields: [
    { name: "dice", label: "Dice", type: "number", value: 3, min: 1, max: 4, size: 3 },
    { name: "total", label: "Total", type: "number", value: 10, min: 1, max: 14, size: 3 },
  ],
  orders: {
    loop: {
      label: "With a loop (iterative)",
      intro: "Rows: how many dice. Columns: the total. Without dice there is one way to show 0, and no way to show anything else.",
      code: ["ways[0][0] = 1, others 0", "for each die:", "  for each total:", "    add up the row above:", "    1 to 6 fields", "    to the left", "return the last field"],
      at: { start: 1, base: 1, write: 4, end: 7 },
    },
  },
  ask: {
    code: ["ways(dice, total):", "  if written down:", "    return it", "  no dice: 1 for total 0,", "    otherwise 0", "  for each face 1 to 6:", "    ways(dice-1, total-face)", "  write down the SUM"],
    at: { known: 3, base: 4, look: 6, write: 8, end: 1 },
  },
  build(params) {
    const n = Math.round(Number(params.dice));
    const goal = Math.round(Number(params.total));
    if (!(n >= 1 && n <= 4)) throw inputError("Take 1 to 4 dice.");
    if (!(goal >= 1 && goal <= 14)) throw inputError("The total must be between 1 and 14.");
    return {
      left: 100,
      adds: true,
      corner: "total",
      rows: range(n + 1).map((k) => (k === 1 ? "1 die" : `${k} dice`)),
      cols: range(goal + 1),
      first: [[n, goal]],
      order: () => range(n + 1).flatMap((k) => range(goal + 1).map((s) => [k, s])),
      question: (k, s) => `In how many ways do ${k} dice show ${s}?`,
      base(k, s) {
        if (k === 0) return s === 0 ? { v: 1, text: "No dice, total 0: there is exactly one way, namely to throw nothing. 1." } : { v: 0, text: `No dice cannot show ${s}: 0 ways.` };
        return s === 0 ? { v: 0, text: `${k === 1 ? "One die" : `${k} dice`} cannot show 0: 0 ways.` } : null;
      },
      ways: (k, s) => range(Math.min(6, s)).map((f) => ({ from: [[k - 1, s - f - 1]], join: (v) => v, say: (v) => (f === 0 ? `The last die shows 1, 2, 3 and so on. For the others that leaves: ${v}` : `+ ${v}`) })),
      pick: total,
      decide: (v) => `= ${v}. All of these are different, so add them up.`,
      answer: (v) => `${n} dice show ${goal} in ${v} of ${(6 ** n).toLocaleString("en")} ways. No best way here, and so no way back: this program counts.`,
    };
  },
};

/* Digits as letters. */
const decode = {
  title: "In how many ways can it be read?",
  height: 210,
  fields: [{ name: "digits", label: "Digits", value: "11106", size: 10 }],
  orders: {
    loop: {
      label: "With a loop (iterative)",
      intro: "Field i answers: in how many ways can the digits from position i on be read? It needs the next two fields, so begin at the end.",
      code: ["ways[end] = 1", "for i, from last to first:", "  a 0 cannot begin: 0", "  one digit: ways[i+1]", "  two digits, up to 26:", "    + ways[i+2]", "return ways[0]"],
      at: { start: 1, base: 3, write: 5, end: 7 },
    },
  },
  ask: {
    code: ["ways(i):", "  if written down:", "    return it", "  at the end: 1", "  a 0 cannot begin: 0", "  one digit: ways(i+1)", "  two digits, up to 26:", "    + ways(i+2)"],
    at: { known: 3, base: 4, look: 6, write: 7, end: 1 },
  },
  build(params) {
    const text = String(params.digits ?? "").trim();
    if (!/^\d{1,10}$/.test(text)) throw inputError("Type 1 to 10 digits.");
    const n = text.length;
    const letter = (s) => String.fromCharCode(64 + Number(s));
    return {
      left: 110,
      adds: true,
      corner: "position",
      rows: ["ways(i)"],
      cols: [...range(n), "end"],
      under: [...text, ""],
      underLabel: "digit",
      first: [[0, 0]],
      order: () => down(n + 1).map((i) => [0, i]),
      question: (_, i) => `In how many ways can “${text.slice(i)}” be read?`,
      base(_, i) {
        if (i === n) return { v: 1, text: "Nothing is left to read. That is ONE way: we are done." };
        return text[i] === "0" ? { v: 0, text: `“${text.slice(i)}” begins with 0, and no letter does. 0 ways.` } : null;
      },
      ways(_, i) {
        const list = [{ from: [[0, i + 1]], join: (v) => v, say: (v) => `“${text.slice(i)}”: read ${text[i]} as ${letter(text[i])}, then there are ${v} ways for the rest.` }];
        const two = text.slice(i, i + 2);
        if (two.length === 2 && Number(two) <= 26) list.push({ from: [[0, i + 2]], join: (v) => v, say: (v) => `Or read ${two} as ${letter(two)}: ${v} more.` });
        return list;
      },
      pick: total,
      decide: (v) => `Together ${v}.`,
      answer: (v) => `“${text}” can be read in ${v} ${v === 1 ? "way" : "ways"}.`,
    };
  },
};

export const PROBLEMS = { bag, mirror, stalls, rising, grid, common, barn, cuts, trip, dice, decode };
