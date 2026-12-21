// Range, hash-mod-N and fixed-slot partitioning, with 60 keys falling into
// four nodes, and what moves when a fifth node joins.
import { Recorder, inputError, rng } from "./engine.js";
import { hash32 } from "./dist.js";

const W = 680;
const H = 340;
const KEYS = 60;
const SLOTS = 64;

function makeKeys(kind, hot) {
  const r = rng(5);
  const keys = [];
  for (let i = 0; i < KEYS; i++) {
    if (hot && i % 3 === 0) {
      keys.push(kind === "time" ? "2026-12-21 14:00:00" : "user-00777");
      continue;
    }
    if (kind === "time") {
      const m = String(Math.floor(i / 1.2) % 60).padStart(2, "0");
      const sec = String(r.int(0, 59)).padStart(2, "0");
      keys.push(`2026-12-21 14:${m}:${sec}`);
    } else keys.push(`user-${String(r.int(0, 99999)).padStart(5, "0")}`);
  }
  return keys;
}

// Range boundaries chosen months ago: fine for user ids, useless for "now".
function rangeBounds(kind) {
  return kind === "time" ? ["2026-04", "2026-07", "2026-10"] : ["user-25000", "user-50000", "user-75000"];
}

function newState(params) {
  const kind = params.keys === "users" ? "users" : "time";
  return {
    scheme: ["range", "hash", "slots"].includes(params.scheme) ? params.scheme : "range",
    kind,
    hot: params.hot === "on",
    keys: makeKeys(kind, params.hot === "on"),
    n: 4,
    bounds: rangeBounds(kind),
    owner: null,
    dropped: false,
    marks: {},
    moved: null,
  };
}

function place(s, key) {
  if (s.scheme === "range") {
    let i = 0;
    while (i < s.bounds.length && key >= s.bounds[i]) i++;
    return i;
  }
  if (s.scheme === "hash") return hash32(key) % s.n;
  const slot = hash32(key) % SLOTS;
  // Four nodes own slots round-robin; a fifth takes every fifth slot.
  return s.n === 5 && slot % 5 === 4 ? 4 : slot % 4;
}

function bucketX(s, b) {
  return (W / (s.n + 1)) * (b + 1);
}

function draw(s) {
  const scene = [];
  const counts = Array(s.n).fill(0);
  const slot = {};
  s.keys.forEach((k, i) => {
    let x;
    let y;
    if (!s.dropped) {
      x = 40 + (i % 20) * 31;
      y = 30 + Math.floor(i / 20) * 18;
    } else {
      const b = s.owner[i];
      const j = counts[b]++;
      slot[i] = j;
      x = bucketX(s, b) - 26 + (j % 5) * 13;
      y = 288 - Math.floor(j / 5) * 13;
    }
    scene.push({ k: "node", id: `k${i}`, shape: "rect", x, y, w: s.dropped ? 11 : 26, h: s.dropped ? 11 : 13, label: "", state: s.marks[i] ?? (s.hot && i % 3 === 0 ? "compare" : "path") });
  });
  for (let b = 0; b < s.n; b++) {
    const x = bucketX(s, b);
    scene.push({ k: "box", id: `bucket-${b}`, x: x - 36, y: 120, w: 72, h: 182, variant: "outline", label: "" });
    scene.push({ k: "text", id: `bucket-${b}-label`, x, y: 318, text: `node ${b + 1}: ${s.dropped ? counts[b] : 0}`, size: 12, variant: "mono", state: s.dropped && counts[b] / KEYS > 0.4 ? "warn" : undefined });
    if (s.scheme === "range") {
      const lo = b === 4 ? s.newCut : b === 0 ? "start" : s.bounds[b - 1];
      scene.push({ k: "text", id: `bucket-${b}-range`, x, y: 112, text: `from ${lo.replace("user-", "")}`, size: 10, variant: "muted" });
    }
  }
  if (!s.dropped) scene.push({ k: "text", id: "keys-label", x: W / 2, y: 92, text: s.kind === "time" ? "60 keys: timestamps from the last hour" : "60 keys: random user ids", size: 12, variant: "muted" });
  return scene;
}

function panels(s) {
  const counts = Array(s.n).fill(0);
  if (s.owner) s.owner.forEach((b) => counts[b]++);
  const top = Math.max(...counts);
  return [
    { label: "Largest bucket's share", value: s.dropped ? `${Math.round((100 * top) / KEYS)}%` : "-", state: s.dropped && top / KEYS > 0.4 ? "warn" : undefined },
    { label: "Keys moved", value: s.moved == null ? "-" : `${s.moved} of ${KEYS} (${Math.round((100 * s.moved) / KEYS)}%)`, state: s.moved > KEYS / 2 ? "warn" : undefined },
  ];
}

function placeAll(s) {
  s.owner = s.keys.map((k) => place(s, k));
}

export default {
  title: "Partitioning keys across nodes",
  size: [W, H],
  layout: "wide",
  legend: [
    ["path", "a key"],
    ["compare", "the hot key"],
    ["warn", "moved to an old node"],
    ["new", "moved to the new node"],
  ],
  fields: [
    { name: "scheme", label: "Scheme", type: "select", value: "range", options: [{ value: "range", label: "Range" }, { value: "hash", label: "Hash mod N" }, { value: "slots", label: "Fixed slots" }] },
    { name: "keys", label: "Keys", type: "select", value: "time", options: [{ value: "time", label: "Timestamps" }, { value: "users", label: "Random user ids" }] },
    { name: "hot", label: "Hot key", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "on", label: "One hot key" }] },
  ],
  actions: [
    { id: "drop", label: "Run", primary: true },
    { id: "add", label: "Add a node" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    const how = { range: "Range: each node owns a span of keys, with boundaries fixed in advance.", hash: "Hash mod N: node = hash(key) % 4.", slots: `Fixed slots: slot = hash(key) % ${SLOTS}, and each slot belongs to a node.` }[s.scheme];
    rec.snap(`${how} Press Run to drop the keys.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "drop") {
      if (s.dropped) throw inputError("The keys are already placed. Press Add a node, or Reset.");
      placeAll(s);
      s.dropped = true;
      const counts = Array(s.n).fill(0);
      s.owner.forEach((b) => counts[b]++);
      const top = Math.max(...counts);
      let text;
      if (s.scheme === "range" && s.kind === "time") text = "Every timestamp from the last hour falls after the last boundary, so one node takes all the writes while the others sit idle. Range partitioning keeps neighbours together, which is good for range scans and bad for 'now'.";
      else if (s.hot) text = `The keys spread, except the hot one: a third of all requests carry the same key, and one key always lands on one node, whatever the scheme. Hashing spreads keys, not load within a key. The busiest node has ${top} of ${KEYS}.`;
      else text = `The keys spread fairly evenly: the busiest node has ${top} of ${KEYS}.`;
      rec.snap(text, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "add") {
      if (!s.dropped) throw inputError("Press Run first, to place the keys on four nodes.");
      if (s.n === 5) throw inputError("The fifth node is already here. Press Reset.");
      const before = [...s.owner];
      const counts = Array(4).fill(0);
      before.forEach((b) => counts[b]++);
      if (s.scheme === "range") {
        // Split the fullest range at its median key.
        const big = counts.indexOf(Math.max(...counts));
        const inBig = s.keys.filter((k, i) => before[i] === big).sort();
        const cut = inBig[Math.floor(inBig.length / 2)];
        s.bounds = [...s.bounds.slice(0, big), cut, ...s.bounds.slice(big)];
        s.n = 5;
        // Renumber so the new node (the upper half of the split range) is node 5.
        const raw = s.keys.map((k) => place(s, k));
        s.owner = raw.map((b) => (b <= big ? b : b === big + 1 ? 4 : b - 1));
        s.bounds = rangeBounds(s.kind);
        s.newCut = cut;
      } else {
        s.n = 5;
        placeAll(s);
      }
      const moved = s.owner.map((b, i) => b !== before[i]);
      s.moved = moved.filter(Boolean).length;
      // Show the moving keys in place first.
      const n5 = s.owner;
      s.owner = before;
      s.n = 5;
      s.marks = Object.fromEntries(moved.map((m, i) => [i, m ? (n5[i] === 4 ? "new" : "warn") : undefined]).filter(([, v]) => v));
      rec.snap(`A fifth node joins. The highlighted keys must move: ${s.moved} of ${KEYS}.`, { panels: panels(s) });
      s.owner = n5;
      const toOld = moved.filter((m, i) => m && n5[i] !== 4).length;
      let text;
      if (s.scheme === "hash") text = `With hash mod N, changing N from 4 to 5 changes almost every key's node: ${s.moved} of ${KEYS} moved, ${toOld} of them between old nodes that had nothing to do with the change. That is a huge data migration for one extra machine.`;
      else if (s.scheme === "slots") text = `With fixed slots, the new node takes about a fifth of the slots and only their keys move, all of them to the new node: ${s.moved} of ${KEYS}. Nothing moves between old nodes.`;
      else text = `With ranges, the fullest range is split and its upper half goes to the new node: ${s.moved} keys move, all to the new node.`;
      rec.snap(text, { panels: panels(s) });
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
