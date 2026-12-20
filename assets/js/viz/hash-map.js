// A hash map counting words: hash the key, pick a bucket, handle
// collisions (chaining or linear probing), and resize when it gets full.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 380;
const Y0 = 70;
const ROW = 58;
const MAX_LOAD = 0.75;

function hashOf(key) {
  let h = 0;
  for (const ch of key) h = (h * 31 + ch.codePointAt(0)) % 10007;
  return h;
}

function geometry(n) {
  const gap = 6;
  const size = Math.min(70, Math.floor((W - 40) / n) - gap);
  const x0 = (W - (n * (size + gap) - gap)) / 2;
  return { size, cx: (i) => x0 + i * (size + gap) + size / 2 };
}

// s: { mode, n, chains (array of arrays of {key,count}) | slots (array of {key,count}|"del"|null) }
function draw(s, v) {
  const g = geometry(s.n);
  const scene = [];
  for (let i = 0; i < s.n; i++) {
    const bstate = v.buckets?.[i];
    if (s.mode === "chain") {
      scene.push({ k: "node", id: `b${i}`, shape: "rect", x: g.cx(i), y: Y0, w: g.size, h: 34, label: String(i), state: bstate ?? (s.chains[i].length ? undefined : "ghost") });
      s.chains[i].forEach((e, k) => {
        const y = Y0 + ROW * (k + 1);
        scene.push({ k: "node", id: `e:${e.key}`, shape: "rect", x: g.cx(i), y, w: g.size, h: 34, label: e.key, sub: `×${e.count}`, state: v.entries?.[e.key] });
        scene.push({ k: "edge", id: `l:${e.key}`, x1: g.cx(i), y1: y - ROW + 17 + (k === 0 ? 0 : 14), x2: g.cx(i), y2: y - 17, arrow: true, state: v.entries?.[e.key] === "active" ? "path" : undefined });
      });
    } else {
      const slot = s.slots[i];
      const isEntry = slot && slot !== "del";
      scene.push({ k: "text", id: `ix${i}`, x: g.cx(i), y: Y0 + 40, text: String(i), variant: "muted" });
      scene.push({
        k: "node",
        id: isEntry ? `e:${slot.key}` : `slot${i}`,
        shape: "rect",
        x: g.cx(i),
        y: Y0 + 100,
        w: g.size,
        h: 44,
        label: isEntry ? slot.key : slot === "del" ? "†" : "",
        sub: isEntry ? `×${slot.count}` : slot === "del" ? "deleted" : "",
        state: v.buckets?.[i] ?? (isEntry ? undefined : "ghost"),
      });
    }
  }
  if (v.probe != null && s.mode === "open") {
    scene.push({ k: "edge", id: "probe", x1: g.cx(v.probe), y1: Y0 + 50, x2: g.cx(v.probe), y2: Y0 + 76, arrow: true, state: "active" });
  }
  if (v.note) scene.push({ k: "text", id: "note", x: W / 2, y: H - 24, text: v.note, variant: "mono", size: 15 });
  return scene;
}

function count(s) {
  return s.mode === "chain" ? s.chains.reduce((a, c) => a + c.length, 0) : s.slots.filter((x) => x && x !== "del").length;
}

function used(s) {
  // Deleted markers still take up a slot until the next resize.
  return s.mode === "chain" ? count(s) : s.slots.filter(Boolean).length;
}

function panels(s, steps) {
  return [
    { label: "Entries / buckets", value: `${count(s)} / ${s.n}` },
    { label: "Load factor", value: (used(s) / s.n).toFixed(2) },
    { label: "Keys compared", value: steps },
  ];
}

function empty(mode, n) {
  return mode === "chain" ? { mode, n, chains: Array.from({ length: n }, () => []) } : { mode, n, slots: new Array(n).fill(null) };
}

function placeQuiet(s, entry) {
  const i = hashOf(entry.key) % s.n;
  if (s.mode === "chain") s.chains[i].push(entry);
  else {
    let j = i;
    while (s.slots[j]) j = (j + 1) % s.n;
    s.slots[j] = entry;
  }
}

function resize(s, rec, v) {
  const entries = s.mode === "chain" ? s.chains.flat() : s.slots.filter((x) => x && x !== "del");
  const n = s.n * 2;
  v.note = "";
  rec.snap(`Load factor ${(used(s) / s.n).toFixed(2)} is over ${MAX_LOAD}. Chains or probe runs would start getting long, so allocate ${n} buckets and re-insert every entry.`, { code: s.mode, line: L(s, "grow"), panels: panels(s, 0) });
  Object.assign(s, empty(s.mode, n));
  for (const e of entries) placeQuiet(s, e);
  v.entries = Object.fromEntries(entries.map((e) => [e.key, "new"]));
  v.buckets = {};
  rec.snap(`Each key's bucket is its hash mod ${n} now, so entries move. This costs O(n) once, but doubling means it happens rarely: still O(1) per insert on average.`, { code: s.mode, line: L(s, "grow"), panels: panels(s, 0) });
  v.entries = {};
}

// Find key; returns { steps, at } and records frames.
function find(s, key, rec, v, verb) {
  const h = hashOf(key);
  const i = h % s.n;
  v.note = `hash("${key}") = ${h}    ${h} mod ${s.n} = ${i}`;
  v.buckets = { [i]: "active" };
  rec.snap(`${verb} "${key}": hash it to ${h}, then take the remainder mod ${s.n} buckets: bucket ${i}.`, { code: s.mode, line: L(s, "hash"), panels: panels(s, 0) });
  let steps = 0;
  if (s.mode === "chain") {
    for (const e of s.chains[i]) {
      steps++;
      v.entries = { [e.key]: e.key === key ? "done" : "compare" };
      if (e.key === key) {
        rec.snap(`Compare with "${e.key}": found it after ${steps} comparison${steps > 1 ? "s" : ""}.`, { code: s.mode, line: L(s, "found"), panels: panels(s, steps) });
        return { steps, at: i, entry: e };
      }
      rec.snap(`Compare with "${e.key}": a different key in the same bucket (a collision). Keep walking the chain.`, { code: s.mode, line: L(s, "collide"), panels: panels(s, steps) });
    }
    v.entries = {};
    rec.snap(s.chains[i].length ? `End of the chain: "${key}" is not in the map.` : `Bucket ${i} is empty: "${key}" is not in the map. No comparisons needed.`, { code: s.mode, line: L(s, "missing"), panels: panels(s, steps) });
    return { steps, at: i, entry: null };
  }
  let j = i;
  for (let tries = 0; tries < s.n; tries++) {
    const slot = s.slots[j];
    v.probe = j;
    v.buckets = { [j]: "active" };
    if (!slot) {
      v.buckets = { [j]: "path" };
      rec.snap(`Slot ${j} is empty: "${key}" is not in the map. (An empty slot ends the search; a deleted one doesn't.)`, { code: s.mode, line: L(s, "missing"), panels: panels(s, steps) });
      return { steps, at: j, entry: null };
    }
    if (slot === "del") {
      rec.snap(`Slot ${j} held a deleted entry. Keep probing: the key we want may have been placed after it.`, { code: s.mode, line: L(s, "skip"), panels: panels(s, steps) });
    } else {
      steps++;
      if (slot.key === key) {
        v.buckets = { [j]: "done" };
        rec.snap(`Slot ${j} holds "${slot.key}": found it after ${steps} comparison${steps > 1 ? "s" : ""}.`, { code: s.mode, line: L(s, "found"), panels: panels(s, steps) });
        return { steps, at: j, entry: slot };
      }
      v.buckets = { [j]: "compare" };
      rec.snap(`Slot ${j} holds "${slot.key}", not "${key}" (a collision). Probe the next slot.`, { code: s.mode, line: L(s, "collide"), panels: panels(s, steps) });
    }
    j = (j + 1) % s.n;
  }
  return { steps, at: -1, entry: null };
}

function insert(s, key, rec) {
  const v = {};
  rec.draw = () => draw(s, v);
  const r = find(s, key, rec, v, "Add");
  if (r.entry) {
    r.entry.count++;
    v.note = "";
    rec.snap(`"${key}" is already a key, so just update its value: count ${r.entry.count}.`, { code: s.mode, line: L(s, "update"), panels: panels(s, r.steps) });
  } else {
    const entry = { key, count: 1 };
    if (s.mode === "chain") s.chains[r.at].push(entry);
    else {
      // Reuse the first deleted slot on the probe path if there was one.
      let j = hashOf(key) % s.n;
      while (s.slots[j] && s.slots[j] !== "del") j = (j + 1) % s.n;
      s.slots[j] = entry;
      r.at = j;
    }
    v.probe = null;
    v.entries = { [key]: "new" };
    v.buckets = s.mode === "open" ? { [r.at]: "new" } : {};
    rec.snap(`Store "${key}" with count 1 in ${s.mode === "chain" ? `bucket ${r.at}'s chain` : `slot ${r.at}`}.`, { code: s.mode, line: L(s, "store"), panels: panels(s, r.steps) });
    if (used(s) / s.n > MAX_LOAD) resize(s, rec, v);
  }
  v.buckets = {};
  v.entries = {};
  v.probe = null;
  v.note = "";
}

const CODE = {
  chain: [
    "add(key):",
    "  b = hash(key) mod n",
    "  for e in buckets[b]:",
    "    if e.key == key:",
    "      e.count += 1; return",
    "  buckets[b].append((key, 1))",
    "  if size > 0.75 * n:",
    "    grow()  # 2n, re-insert",
  ],
  open: [
    "add(key):",
    "  i = hash(key) mod n",
    "  while slots[i] not empty:",
    "    if slots[i].key == key:",
    "      count += 1; return",
    "    i = (i + 1) mod n",
    "  slots[i] = (key, 1)",
    "  if used > 0.75 * n:",
    "    grow()  # 2n, re-insert",
  ],
};

// Pseudocode line for each step, per collision strategy.
const LINE = {
  chain: { start: 1, hash: 2, collide: 3, found: 4, update: 5, missing: 3, store: 6, grow: 8, skip: 3 },
  open: { start: 1, hash: 2, collide: 6, found: 4, update: 5, missing: 3, store: 7, grow: 9, skip: 6 },
};
const L = (s, step) => LINE[s.mode][step];

export default {
  title: "Hash map",
  size: [W, H],
  legend: [
    ["active", "bucket for this key"],
    ["compare", "collision"],
    ["done", "found"],
    ["new", "inserted or moved"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Collisions",
      type: "select",
      value: "chain",
      options: [
        { value: "chain", label: "Separate chaining" },
        { value: "open", label: "Open addressing (linear probing)" },
      ],
    },
    { name: "words", label: "Count these words", value: "the cat sat on the mat and the dog ate my hat", size: 26 },
    { name: "key", label: "Key", value: "fox", size: 7, keep: true },
  ],
  actions: [
    { id: "add", label: "Add key", primary: true },
    { id: "get", label: "Look up" },
    { id: "del", label: "Delete" },
  ],
  runLabel: "Run",

  setup(params) {
    const mode = params.mode === "open" ? "open" : "chain";
    const words = String(params.words ?? "")
      .toLowerCase()
      .split(/[^a-z0-9]+/)
      .filter(Boolean)
      .map((w) => w.slice(0, 6))
      .slice(0, 12);
    const s = empty(mode, 8);
    const rec = new Recorder(() => draw(s, {}));
    rec.snap(`An empty map with ${s.n} buckets. ${words.length ? `Counting ${words.length} words: each one is hashed to pick a bucket.` : "Type some words to count, or add keys with the buttons."}`, { code: mode, line: 1, panels: panels(s, 0) });
    for (const w of words) insert(s, w, rec);
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const key = String(params.key ?? "").toLowerCase().replace(/[^a-z0-9]/g, "").slice(0, 6);
    if (!key) throw inputError("Type a key (letters or digits, up to 6).");
    const rec = new Recorder(() => draw(s, {}));
    if (id === "add") {
      if (count(s) >= 20) throw inputError("That's plenty of keys for one picture. Press Run to start over.");
      insert(s, key, rec);
      return rec.frames;
    }
    const v = {};
    rec.draw = () => draw(s, v);
    const r = find(s, key, rec, v, id === "get" ? "Look up" : "Delete");
    if (id === "get") {
      v.note = "";
      rec.snap(r.entry ? `map["${key}"] = ${r.entry.count}. ${r.steps} key comparison${r.steps === 1 ? "" : "s"}, however many entries the map holds.` : `"${key}" is missing. A real map would return None / nil / zero, or raise, depending on how you ask.`, { code: s.mode, line: L(s, r.entry ? "found" : "missing"), panels: panels(s, r.steps) });
    } else if (r.entry) {
      if (s.mode === "chain") {
        s.chains[r.at] = s.chains[r.at].filter((e) => e !== r.entry);
        v.entries = {};
        v.note = "";
        rec.snap(`Unlink "${key}" from the chain. Done.`, { code: s.mode, line: L(s, "found"), panels: panels(s, r.steps) });
      } else {
        s.slots[r.at] = "del";
        v.buckets = { [r.at]: "warn" };
        v.probe = null;
        v.note = "";
        rec.snap(`Mark slot ${r.at} as deleted (†) instead of emptying it. An empty slot would cut the probe path and hide any key stored after it.`, { code: s.mode, line: L(s, "found"), panels: panels(s, r.steps) });
      }
    } else {
      v.note = "";
      rec.snap(`Nothing to delete.`, { code: s.mode, line: L(s, "missing"), panels: panels(s, r.steps) });
    }
    return rec.frames;
  },
};
