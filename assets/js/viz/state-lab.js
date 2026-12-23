// What must a note remember? The same decisions about a bag, with notes that
// remember too little, everything, or just enough.
import { Recorder, trimLine, inputError } from "./engine.js";

const W = 760;
const H = 470;

const CODE = {
  room: ["note = (thing, room left)", "for each note:", "  leave the thing", "  take it, if it fits", "same note twice?", "  keep the richer one"],
  all: ["note = (thing, ALL that is", "        in the bag)", "for each note:", "  leave the thing", "  take it, if it fits", "# never the same twice"],
  none: ["note = (thing)", "for each note:", "  leave the thing", "  take it, if it fits", "same note twice?", "  keep the richer one"],
};

export default {
  title: "What must be remembered?",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "new notes"],
    ["compare", "two pasts, one note"],
    ["done", "the best bag"],
    ["warn", "wrong answer"],
  ],
  code: CODE,
  runLabel: "Run",
  fields: [
    {
      name: "remember",
      label: "A note remembers",
      type: "select",
      value: "room",
      options: [
        { value: "none", label: "only the next thing" },
        { value: "all", label: "everything in the bag" },
        { value: "room", label: "the room that is left" },
      ],
    },
    { name: "items", label: "Things (kg:euros)", value: "2:9, 1:4, 3:14, 3:16", size: 20 },
    { name: "limit", label: "Limit in kg", type: "number", value: 6, min: 1, max: 12, size: 4 },
  ],

  setup(params) {
    const mode = CODE[params.remember] ? params.remember : "room";
    const items = String(params.items ?? "")
      .split(/[,;]+/)
      .map((s) => s.match(/(\d+)\s*[:x/]\s*(\d+)/))
      .filter(Boolean)
      .map((m) => ({ kg: Number(m[1]), euros: Number(m[2]) }))
      .filter((it) => it.kg >= 1 && it.euros <= 199)
      .slice(0, 4);
    if (items.length < 2) throw inputError("Type 2 to 4 things such as 2:9, 1:4. First the kilograms, then the euros.");
    const limit = Math.round(Number(params.limit));
    if (!(limit >= 1 && limit <= 12)) throw inputError("The limit must be between 1 and 12.");

    const n = items.length;
    const X = (layer) => 104 + (layer * (W - 170)) / n;
    const top = 74;
    const bottom = H - 36;
    const place = (layer, note) => {
      if (mode === "none") return (top + bottom) / 2;
      if (mode === "room") return top + ((note.kg + 0.5) * (bottom - top)) / (limit + 1);
      // everything: a place of its own for each list of choices
      const slots = 2 ** layer;
      return top + ((note.slot + 0.5) * (bottom - top)) / slots;
    };

    const layers = [[{ id: "n", kg: 0, euros: 0, bag: [], slot: 0, layer: 0 }]];
    const edges = [];
    let states = {};
    let head = 0;
    const rec = new Recorder(() => {
      const scene = [];
      for (let i = 0; i <= n; i++) {
        scene.push({ k: "text", id: `h${i}`, x: X(i), y: 26, text: i === n ? "all decided" : `${items[i].kg} kg, ${items[i].euros} €?`, anchor: "middle", variant: i === head ? "title" : "muted", size: 14 });
      }
      if (mode === "room") for (let kg = 0; kg <= limit; kg++) scene.push({ k: "text", id: `r${kg}`, x: 6, y: top + ((kg + 0.5) * (bottom - top)) / (limit + 1) + 4, text: `${limit - kg} kg free`, anchor: "start", variant: "muted", size: 11 });
      edges.forEach((e) => {
        const { x1, y1, x2, y2 } = trimLine(X(e.a.layer), place(e.a.layer, e.a), X(e.b.layer), place(e.b.layer, e.b), 26, 28);
        scene.push({ k: "edge", id: e.id, x1, y1, x2, y2, arrow: true, dashed: !e.take, bend: mode === "none" ? (e.take ? -30 : 30) : 0, state: e.lost ? "ghost" : states[e.id] });
      });
      layers.forEach((notes) => notes.forEach((note) => scene.push({ k: "node", id: note.id, shape: "rect", x: X(note.layer), y: place(note.layer, note), w: 46, h: 22, label: `${note.euros}€`, state: states[note.id] })));
      return scene;
    });
    let count = 1;
    const snap = (text, line, bad) =>
      rec.snap(text, { line, code: mode, panels: [{ label: "Notes", value: count }, ...(bad ? [{ label: "Really possible", value: `${bad} €`, state: "warn" }] : [])] });
    const list = (bag) => (bag.length ? bag.map((i) => `${items[i].kg} kg`).join(" + ") : "an empty bag");

    snap({ none: "A note says only which thing is next. Two different bags in front of the same thing then share one note.", all: "A note says which thing is next AND exactly what is in the bag. Nothing can go wrong, but every past gets its own note.", room: "A note says which thing is next and how much room is left. It forgets HOW the room was used up." }[mode], 1);

    for (let i = 0; i < n; i++) {
      const next = [];
      head = i;
      for (const note of layers[i]) {
        const options = [{ take: false, kg: note.kg, euros: note.euros, bag: note.bag }];
        if (note.kg + items[i].kg <= limit) options.push({ take: true, kg: note.kg + items[i].kg, euros: note.euros + items[i].euros, bag: [...note.bag, i] });
        for (const o of options) {
          const same = mode === "none" ? next[0] : mode === "room" ? next.find((m) => m.kg === o.kg) : null;
          const edge = { id: `e${note.id}${o.take ? "t" : "l"}`, a: note, take: o.take };
          edges.push(edge);
          if (!same) {
            const fresh = { ...o, id: `${note.id}${o.take ? "t" : "l"}`, layer: i + 1, slot: note.slot * 2 + (o.take ? 1 : 0), by: edge };
            edge.b = fresh;
            next.push(fresh);
            continue;
          }
          edge.b = same;
          // Two pasts arrive at one note.
          if (!layers[i + 1]) {
            layers.push(next);
          }
          const better = o.euros > same.euros;
          states = { [same.id]: "compare", [edge.id]: "compare", [same.by.id]: "compare" };
          const say = `${list(same.bag)} is worth ${same.euros}, and ${list(o.bag)} is worth ${o.euros}`;
          const loser = better ? same.by : edge;
          const from = same.kg;
          if (better) Object.assign(same, { kg: o.kg, euros: o.euros, bag: o.bag, by: edge });
          const text = mode === "room" ? `The same note twice: ${say}. Both leave ${limit - o.kg} kg, so from here on they can do exactly the same. Keep the richer past, and forget the other for good.` : `The same note twice: ${say}. We keep the richer one. But one bag has ${limit - from} kg left, and the other ${limit - o.kg}${from !== o.kg ? ". Their futures are NOT the same" : ""}.`;
          snap(text, mode === "all" ? 6 : 5);
          loser.lost = true;
        }
      }
      if (!layers[i + 1]) layers.push(next);
      count += next.length;
      head = i + 1;
      states = Object.fromEntries(next.map((m) => [m.id, "active"]));
      snap(`After the ${items[i].kg} kg thing: ${next.length} ${next.length === 1 ? "note" : "notes"}. A solid arrow takes it, a dashed one leaves it.`, mode === "all" ? 5 : 4);
    }
    const best = layers[n].reduce((a, b) => (b.euros > a.euros ? b : a));
    let truth = 0;
    for (let bits = 0; bits < 1 << n; bits++) {
      const some = items.filter((_, i) => (bits >> i) & 1);
      if (some.reduce((s, it) => s + it.kg, 0) <= limit) truth = Math.max(truth, some.reduce((s, it) => s + it.euros, 0));
    }
    const wrong = best.euros < truth;
    states = {};
    for (let note = best; note; note = note.by?.a) {
      states[note.id] = wrong ? "warn" : "done";
      if (note.by) states[note.by.id] = wrong ? "warn" : "path";
    }
    snap(
      wrong
        ? `The answer is ${best.euros}, with ${list(best.bag)}. But ${truth} is possible. The note forgot something that the future depends on.`
        : `The best bag: ${list(best.bag)}, ${best.euros} euros, with ${count} notes. ${mode === "all" ? "Right, but with every thing more the number of notes can double." : mode === "room" ? `There can never be more than ${limit + 1} notes for one thing, however many things there are.` : "Right this time, by luck. Try other things."}`,
      1,
      wrong ? truth : 0,
    );
    return { state: {}, frames: rec.frames };
  },
};
