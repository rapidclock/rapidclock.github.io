// The knapsack table: one row for each item, one column for each kilogram.
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 400;

export default {
  title: "What to pack",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "being filled in"],
    ["compare", "without the item"],
    ["path", "with the item"],
    ["done", "the way back"],
  ],
  code: ["for each item:", "  for kg in 0 .. limit:", "    without = above[kg]", "    with = above[kg - weight]", "           + value", "    best = the larger one", "# then, for the items:", "go back from the last field:", "  changed? then it was taken"],
  runLabel: "Run",
  fields: [
    { name: "items", label: "Items (kg:euros)", value: "3:14, 2:9, 6:30, 4:16", size: 22 },
    { name: "limit", label: "Limit in kg", type: "number", value: 10, min: 1, max: 12, size: 4 },
    {
      name: "pace",
      label: "Show",
      type: "select",
      value: "cell",
      options: [
        { value: "cell", label: "Every field" },
        { value: "row", label: "Whole rows" },
      ],
    },
  ],

  setup(params) {
    const items = String(params.items ?? "")
      .split(/[,;]+/)
      .map((s) => s.match(/(\d+)\s*[:x/]\s*(\d+)/))
      .filter(Boolean)
      .map((m) => ({ kg: Number(m[1]), euros: Number(m[2]) }))
      .filter((it) => it.kg >= 1 && it.euros <= 199)
      .slice(0, 5);
    if (!items.length) throw inputError("Type items such as 3:14, 2:9. First the kilograms, then the euros.");
    const limit = Math.round(Number(params.limit));
    if (!(limit >= 1 && limit <= 12)) throw inputError("The limit must be between 1 and 12.");
    const left = 150;
    const cw = Math.min(50, (W - left - 20) / (limit + 1));
    const ch = Math.min(52, 290 / (items.length + 1));
    const X = (kg) => left + (kg + 0.5) * cw;
    const Y = (row) => 62 + (row + 0.5) * ch;
    const best = [Array(limit + 1).fill(0), ...items.map(() => Array(limit + 1).fill(null))];

    const rec = new Recorder(({ states = {}, arrow = null, rows = {} } = {}) => {
      const scene = [];
      scene.push({ k: "text", id: "kg", x: left - 12, y: 40, text: "bag for … kg", anchor: "end", variant: "muted" });
      for (let kg = 0; kg <= limit; kg++) scene.push({ k: "text", id: `h${kg}`, x: X(kg), y: 40, text: String(kg), anchor: "middle", variant: "muted" });
      best.forEach((row, r) => {
        const it = items[r - 1];
        scene.push({ k: "text", id: `l${r}`, x: left - 12, y: Y(r), text: it ? `${it.kg} kg, ${it.euros} €` : "nothing", anchor: "end", variant: rows[r] ? "title" : "muted" });
        row.forEach((v, kg) => scene.push({ k: "node", id: `c${r}-${kg}`, shape: "rect", x: X(kg), y: Y(r), w: cw - 4, h: ch - 6, label: v === null ? "" : String(v), state: states[`${r}-${kg}`] }));
      });
      if (arrow) scene.push({ k: "edge", id: "arrow", x1: X(arrow.from), y1: Y(arrow.row - 1) + ch / 2 - 4, x2: X(arrow.to) - 6, y2: Y(arrow.row) - ch / 2 + 4, arrow: true, state: "path" });
      return scene;
    });
    const snap = (text, line, o = {}) => rec.snap(text, { line, ...o });
    snap("Without any item, every bag is worth 0. That is the first row. Each further row may use one more item.", 1);
    items.forEach((it, i) => {
      const r = i + 1;
      for (let kg = 0; kg <= limit; kg++) {
        const without = best[r - 1][kg];
        const fits = kg >= it.kg;
        const withIt = fits ? best[r - 1][kg - it.kg] + it.euros : -1;
        best[r][kg] = Math.max(without, withIt);
        if (params.pace === "row") continue;
        const states = { [`${r}-${kg}`]: "active", [`${r - 1}-${kg}`]: "compare" };
        if (fits) states[`${r - 1}-${kg - it.kg}`] = "path";
        snap(fits ? `A bag for ${kg} kg. Without this item: ${without}. With it, ${kg - it.kg} kg are left for the others: ${best[r - 1][kg - it.kg]} + ${it.euros} = ${withIt}. ${withIt > without ? "Better with it." : "It is not worth it."}` : `A bag for ${kg} kg. The item weighs ${it.kg}, so it does not fit. As above: ${without}.`, fits ? 6 : 3, { states, rows: { [r]: true }, arrow: fits ? { from: kg - it.kg, to: kg, row: r } : null });
      }
      if (params.pace === "row") snap(`With the item of ${it.kg} kg allowed: each field is the larger one of the field above, and the one ${it.kg} further left, plus ${it.euros}.`, 6, { rows: { [r]: true }, states: Object.fromEntries(best[r].map((v, kg) => [`${r}-${kg}`, v > best[r - 1][kg] ? "active" : undefined])) });
    });
    let kg = limit;
    const states = { [`${items.length}-${kg}`]: "done" };
    snap(`The best for ${limit} kg is ${best.at(-1)[limit]} euros. But which items are in the bag? Go back.`, 8, { states: { ...states } });
    const taken = [];
    for (let r = items.length; r > 0; r--) {
      const it = items[r - 1];
      const changed = best[r][kg] !== best[r - 1][kg];
      const old = best[r][kg];
      if (changed) {
        taken.unshift(`${it.kg} kg`);
        kg -= it.kg;
      }
      states[`${r - 1}-${kg}`] = "done";
      snap(changed ? `Above it is ${best[r - 1][kg + it.kg]} and not ${old}. So the item of ${it.kg} kg was taken. Go up, and ${it.kg} to the left.` : `Above it is ${old} as well. So the item of ${it.kg} kg stays at home. Go up.`, 9, { states: { ...states }, rows: changed ? { [r]: true } : {} });
    }
    snap(`${taken.length ? `Pack ${taken.join(" and ")}` : "Pack nothing"}: ${best.at(-1)[limit]} euros. ${items.length * (limit + 1)} fields instead of ${2 ** items.length} selections. With 50 items, that is ${50 * (limit + 1)} instead of a million billion.`, 9, { states });
    return { state: { best: best.at(-1)[limit] }, frames: rec.frames };
  },
};
