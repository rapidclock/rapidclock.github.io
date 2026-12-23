// A map with keys and doors. For every set of keys there is a floor of its own,
// and picking up a key leads to another floor. The search is the ordinary
// breadth-first search. Only what counts as "I have been here" can be changed.
import { Recorder } from "./engine.js";

const W = 720;
const H = 390;

const MAPS = {
  corridor: ["a.@.A.*"],
  yard: ["@..#*", ".#.A.", ".#.#.", "a..#."],
  castle: ["@.a#*", ".#.#B", "...A.", "##.#b"],
};
const MOVES = [[0, -1], [0, 1], [-1, 0], [1, 0]];
const FLOOR_NAMES = ["without a key", "with key a", "with key b", "with both keys"];

const isKey = (f) => f >= "a" && f <= "z";
const isDoor = (f) => f >= "A" && f <= "Z";
const bit = (f) => 1 << (f.toLowerCase().charCodeAt(0) - 97);
const idOf = (s) => `${s.r},${s.c},${s.keys}`;

function layout(rows) {
  const letters = rows.join("").replace(/[^a-z]/g, "").length;
  const floors = 1 << letters;
  const across = rows.length === 1 ? 1 : 2;
  const down = floors / across;
  const size = Math.min(48, (W - 60) / across / rows[0].length, (H - 20) / down / (rows.length + 0.9));
  const wide = rows[0].length * size;
  const high = rows.length * size;
  const gapX = (W - across * wide) / (across + 1);
  const gapY = (H - down * high) / (down + 1);
  return {
    floors,
    size,
    corner: (keys) => {
      const row = Math.floor(keys / across);
      const from = across === 1 ? down - 1 - row : row; // a corridor has its floors one above the other
      return [gapX + (keys % across) * (wide + gapX), gapY + from * (high + gapY) + 8];
    },
  };
}

function draw(s) {
  const { rows, at } = s;
  const scene = [];
  for (let keys = 0; keys < at.floors; keys++) {
    const [x0, y0] = at.corner(keys);
    const used = [...s.seen.values()].some((x) => x.keys === keys);
    scene.push({ k: "text", id: `floor${keys}`, x: x0, y: y0 - 9, text: FLOOR_NAMES[keys], anchor: "start", size: 13, variant: used ? "title" : "muted" });
    rows.forEach((line, r) => [...line].forEach((field, c) => {
      const id = `${r},${c},${keys}`;
      const x = x0 + (c + 0.5) * at.size;
      const y = y0 + (r + 0.5) * at.size;
      const wall = field === "#";
      const step = s.steps.get(id);
      const gone = isKey(field) && keys & bit(field);
      const plain = field === "." || field === "@" || gone;
      scene.push({
        k: "node", id: `f${id}`, x, y, shape: "rect", w: at.size - 3, h: at.size - 3,
        label: wall ? "" : step != null ? String(step) : plain ? "" : field,
        state: wall ? "muted" : s.way.has(id) ? "done" : s.wave.has(id) ? "active" : s.refused.has(id) ? "warn" : step != null ? "compare" : undefined,
        opacity: wall ? 0.35 : step != null || !plain ? 1 : 0.65,
      });
      if (step != null && !plain && !wall) scene.push({ k: "text", id: `t${id}`, x: x + at.size / 2 - 7, y: y - at.size / 2 + 12, text: field, size: 10, variant: "muted" });
    }));
  }
  if (s.token) {
    const [x0, y0] = at.corner(s.token.keys);
    scene.push({ k: "dot", id: "token", x: x0 + (s.token.c + 0.5) * at.size, y: y0 + (s.token.r + 0.5) * at.size + at.size / 2 - 9, r: 5, state: "active" });
  }
  return scene;
}

function neighbours(rows, s) {
  const out = [];
  for (const [dr, dc] of MOVES) {
    const r = s.r + dr;
    const c = s.c + dc;
    const field = rows[r]?.[c];
    if (!field || field === "#") continue;
    if (isDoor(field) && !(s.keys & bit(field))) {
      out.push({ closed: field });
      continue;
    }
    out.push({ r, c, keys: isKey(field) ? s.keys | bit(field) : s.keys, field });
  }
  return out;
}

export default {
  title: "One floor for each set of keys",
  size: [W, H],
  legend: [
    ["active", "reached with this step"],
    ["compare", "reached before"],
    ["warn", "refused"],
    ["done", "the way"],
  ],
  fields: [
    {
      name: "map", label: "Map", type: "select", value: "corridor",
      options: [
        { value: "corridor", label: "the corridor" },
        { value: "yard", label: "the yard" },
        { value: "castle", label: "the castle, two keys" },
      ],
    },
    {
      name: "same", label: "“I have been here” means", type: "select", value: "both",
      options: [
        { value: "both", label: "this place, with these keys" },
        { value: "place", label: "this place" },
      ],
    },
  ],
  runLabel: "Search",

  setup(params) {
    const rows = MAPS[params.map] ?? MAPS.corridor;
    const both = params.same !== "place";
    const r0 = rows.findIndex((line) => line.includes("@"));
    const first = { r: r0, c: rows[r0].indexOf("@"), keys: 0 };
    const s = { rows, at: layout(rows), seen: new Map(), steps: new Map(), wave: new Set(), refused: new Set(), way: new Set(), token: null };
    const key = (x) => (both ? idOf(x) : `${x.r},${x.c}`);
    const rec = new Recorder(() => draw(s));
    let step = 0;
    const snap = (text) => rec.snap(text, { panels: [{ label: "Steps", value: step }, { label: "States reached", value: s.steps.size }] });
    snap(`Small letters are keys, capital letters are doors, and <strong>*</strong> is the goal. The same map is drawn ${s.at.floors} times, once for each set of keys that you can have.`);

    const enter = (x, before) => {
      s.seen.set(key(x), { ...x, before });
      s.steps.set(idOf(x), step);
      s.wave.add(idOf(x));
    };
    enter(first, null);
    snap("The search begins here, without a key. That is step 0.");
    let wave = [first];
    let goal = null;
    while (wave.length && !goal) {
      step++;
      s.wave = new Set();
      s.refused = new Set();
      const after = [];
      const says = [];
      let closed = null;
      for (const now of wave) {
        for (const there of neighbours(rows, now)) {
          if (there.closed) {
            closed = there.closed;
            continue;
          }
          if (s.seen.has(key(there))) {
            const old = s.seen.get(key(there));
            if (old.keys !== there.keys) s.refused.add(idOf(there));
            continue;
          }
          enter(there, now);
          after.push(there);
          if (there.keys !== now.keys) says.push(`Key <strong>${there.field}</strong> is picked up. That leads to another floor: “${FLOOR_NAMES[there.keys]}”.`);
          if (isDoor(there.field)) says.push(`Door ${there.field} opens, because key ${there.field.toLowerCase()} is there.`);
          if (there.field === "*") goal ??= there;
        }
      }
      if (closed && !says.length) says.push(`Door ${closed} stays closed on the floors without its key.`);
      if (s.refused.size) says.push("The red field is refused: “I have been <strong>here</strong> before.” Yes, but without the key.");
      if (!after.length) {
        step--;
        snap(`${says.join(" ")} Nothing new can be reached. The search ends and says: <strong>there is no way</strong>.${both ? "" : " That is wrong. It was not allowed to go back over fields that it had seen without the key."}`);
        break;
      }
      snap(`Step ${step}. ${says.join(" ") || (after.length === 1 ? "One new state." : `${after.length} new states.`)}`);
      wave = after;
    }
    if (goal) {
      // Those that stood in the line in front of the goal still have their turn.
      const reached = step;
      step++;
      for (const now of wave) {
        if (now === goal) break;
        for (const there of neighbours(rows, now)) if (!there.closed && !s.seen.has(key(there))) enter(there, now);
      }
      step = reached;
      const way = [];
      for (let x = goal; x; x = s.seen.get(key(x))?.before) way.unshift(x);
      s.wave = new Set();
      s.refused = new Set();
      s.way = new Set(way.map(idOf));
      s.token = way[0];
      snap(`When it is the turn of the goal, the way is known: <strong>${step}</strong> steps. Follow the point.`);
      way.slice(1).forEach((x, i) => {
        const up = x.keys !== way[i].keys;
        s.token = x;
        snap(up ? `Step ${i + 1}: the key, and with it the point changes to the floor “${FLOOR_NAMES[x.keys]}”. There is no way back to the old one.` : `Step ${i + 1}.`);
      });
      const twice = way.length - new Set(way.map((x) => `${x.r},${x.c}`)).size;
      const places = rows.join("").replace(/#/g, "").length;
      snap(`${step} steps.${twice ? ` The way uses ${twice} ${twice === 1 ? "place" : "places"} twice, but no <strong>state</strong> twice.` : ""} There are ${places} places and ${s.at.floors} floors, so there can be at most ${places * s.at.floors} states. The search has seen ${s.steps.size} of them.`);
    }
    return { state: s, frames: rec.frames };
  },
};
