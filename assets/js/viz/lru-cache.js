// LRU cache: a hash map that finds a node, and a list that keeps the nodes in
// order of use. The FIFO policy is there to compare: it never moves a node.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const LIST_Y = 92;
const MAP_Y = 236;
const NODE_W = 64;

function draw(s, marks = {}) {
  const prims = [];
  const n = Math.max(s.capacity, s.list.length);
  const gap = Math.min(112, (W - 150) / n);
  const x0 = (W - gap * (n - 1)) / 2;
  const at = (i) => x0 + i * gap;
  const keys = [...s.list].map((e) => e.key).sort();
  const mx = (i) => W / 2 + (i - (keys.length - 1) / 2) * 76;

  prims.push({ k: "text", id: "t-list", x: 16, y: 26, text: "the list keeps the order", anchor: "start", variant: "muted" });
  prims.push({ k: "text", id: "t-map", x: 16, y: MAP_Y + 48, text: "the map finds the node", anchor: "start", variant: "muted" });
  for (let i = 0; i < s.capacity; i++) {
    prims.push({ k: "node", id: `slot${i}`, shape: "rect", x: at(i), y: LIST_Y, w: NODE_W + 8, h: 50, label: "", state: "ghost" });
  }
  s.list.forEach((e, i) => {
    if (i) {
      prims.push({ k: "edge", id: `fwd${i}`, x1: at(i - 1) + NODE_W / 2, y1: LIST_Y - 7, x2: at(i) - NODE_W / 2, y2: LIST_Y - 7, arrow: true });
      prims.push({ k: "edge", id: `back${i}`, x1: at(i) - NODE_W / 2, y1: LIST_Y + 7, x2: at(i - 1) + NODE_W / 2, y2: LIST_Y + 7, arrow: true });
    }
    const m = keys.indexOf(e.key);
    const state = marks[e.key];
    prims.push({ k: "edge", id: `find-${e.key}`, x1: mx(m), y1: MAP_Y - 19, x2: at(i), y2: LIST_Y + 24, arrow: true, state: state || "muted" });
    prims.push({ k: "node", id: `map-${e.key}`, shape: "rect", x: mx(m), y: MAP_Y, w: 56, h: 34, label: e.key, state });
    prims.push({ k: "node", id: `n-${e.key}`, shape: "rect", x: at(i), y: LIST_Y, w: NODE_W, h: 44, label: e.key, state });
  });
  if (s.list.length) {
    prims.push({ k: "text", id: "first", x: at(0), y: LIST_Y - 38, text: s.policy === "fifo" ? "newest" : "most recent", variant: "pointer" });
    if (s.list.length > 1) prims.push({ k: "text", id: "last", x: at(s.list.length - 1), y: LIST_Y - 38, text: "next to go", variant: "pointer", state: "warn" });
  }
  return prims;
}

const CODE = [
  "ask(key):",
  "  node = map[key]",
  "  if found:            # hit",
  "    move node to the front",
  "    return its value",
  "  value = fetch it, slowly",
  "  if the cache is full:",
  "    drop the last node",
  "    and its map entry",
  "  add node at the front",
  "  map[key] = node",
];

const cleanKey = (text) => String(text).trim().toUpperCase().slice(0, 3);

function ask(s, key, rec) {
  const panels = () => [
    { label: "Asked", value: s.hits + s.misses },
    { label: "Hits", value: s.hits },
    { label: "Slow fetches", value: s.misses },
  ];
  const snap = (c, line, marks) => rec.snap(c, { line, marks, panels: panels() });
  const at = s.list.findIndex((e) => e.key === key);
  if (at >= 0) {
    s.hits++;
    snap(`Ask for ${key}. The map leads straight to its node. A hit, and nothing has to be fetched.`, 3, { [key]: "compare" });
    if (s.policy === "fifo") {
      snap(`First in, first out ignores the visit. ${key} stays where it is, however popular it becomes.`, 5, { [key]: "done" });
    } else if (at === 0) {
      snap(`${key} is already at the front.`, 5, { [key]: "done" });
    } else {
      s.list.unshift(...s.list.splice(at, 1));
      snap(`Unlink ${key} and link it at the front. Six arrows change, however long the list is.`, 4, { [key]: "done" });
    }
    return;
  }
  s.misses++;
  snap(`Ask for ${key}. The map has no such key. A miss, so fetch it the slow way.`, 6, {});
  if (s.list.length === s.capacity) {
    const last = s.list.at(-1).key;
    snap(`There is no room. ${last} is at the end: ${s.policy === "fifo" ? "it came in first" : "nobody has asked for it for the longest time"}. It has to go.`, 8, { [last]: "warn" });
    s.list.pop();
  }
  s.list.unshift({ key });
  snap(`Put ${key} at the front, and into the map.`, 11, { [key]: "new" });
}

export default {
  title: "LRU cache",
  size: [W, 300],
  legend: [
    ["compare", "found by the map"],
    ["done", "used"],
    ["new", "just added"],
    ["warn", "dropped"],
  ],
  code: CODE,
  fields: [
    { name: "requests", label: "Requests", value: "A B C A D B", size: 16 },
    { name: "capacity", label: "Room for", type: "number", value: "3" },
    {
      name: "policy",
      label: "Drop the",
      type: "select",
      value: "lru",
      options: [
        { value: "lru", label: "least recently used" },
        { value: "fifo", label: "first one that came in" },
      ],
    },
    { name: "key", label: "Key", value: "E", size: 4, action: "ask" },
  ],
  runLabel: "Run requests",
  actions: [{ id: "ask", label: "Ask for key" }],

  setup(params) {
    const capacity = Math.round(Number(params.capacity));
    if (!(capacity >= 1 && capacity <= 6)) throw inputError("Pick room for 1 to 6 items.");
    const requests = String(params.requests).split(/[\s,]+/).map(cleanKey).filter(Boolean).slice(0, 20);
    const s = { capacity, policy: params.policy === "fifo" ? "fifo" : "lru", list: [], hits: 0, misses: 0 };
    const rec = new Recorder(({ marks } = {}) => draw(s, marks));
    rec.snap(`An empty cache with room for ${capacity}. The requests come in one after another: ${requests.join(", ") || "none yet"}.`, { line: 1 });
    for (const key of requests) ask(s, key, rec);
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const key = cleanKey(params.key);
    if (!key) throw inputError("Type a key, such as E.");
    const rec = new Recorder(({ marks } = {}) => draw(s, marks));
    ask(s, key, rec);
    return rec.frames;
  },
};
