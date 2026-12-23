// Bloom filter: each item switches on a few bits. A question is answered by
// looking at the same bits. Uses the same hash as the programs on the page.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const M64 = (1n << 64n) - 1n;

function hash64(text) {
  let h = 0xcbf29ce484222325n;
  for (const byte of new TextEncoder().encode(text)) h = ((h ^ BigInt(byte)) * 0x100000001b3n) & M64;
  h = ((h ^ (h >> 32n)) * 0xd6e8feb86659fd93n) & M64;
  return h ^ (h >> 32n);
}

function places(item, bits, hashes) {
  const h = hash64(item);
  const first = h & 0xffffffffn;
  const step = (h >> 32n) | 1n;
  return Array.from({ length: hashes }, (_, i) => Number((first + BigInt(i) * step) % BigInt(bits)));
}

function draw(s, v = {}) {
  const perRow = 24;
  const rows = Math.ceil(s.bits / perRow);
  const size = 24;
  const x = (i) => W / 2 + ((i % perRow) - (perRow - 1) / 2) * 28;
  const y = (i) => 170 + Math.floor(i / perRow) * 54;
  const prims = [];
  if (v.item) {
    const state = v.verdict || "active";
    v.places.forEach((p, i) => {
      if (i < (v.upto ?? v.places.length)) prims.push({ k: "edge", id: `e${i}`, x1: W / 2, y1: 66, x2: x(p), y2: y(p) - 14, arrow: true, state: v.states?.[p] || "active" });
    });
    prims.push({ k: "node", id: "item", shape: "rect", x: W / 2, y: 46, w: Math.max(96, v.item.length * 10 + 24), h: 36, label: v.item, state });
  }
  for (let i = 0; i < s.bits; i++) {
    const on = s.owners[i].length > 0;
    prims.push({ k: "node", id: `b${i}`, shape: "rect", x: x(i), y: y(i), w: size, h: 26, label: on ? "1" : "0", state: v.states?.[i] || (on ? undefined : "ghost") });
    prims.push({ k: "text", id: `i${i}`, x: x(i), y: y(i) + 22, text: String(i), variant: "muted", size: 10 });
  }
  if (rows === 1) prims.push({ k: "text", id: "note", x: W / 2, y: 226, text: `${s.members.length} item${s.members.length === 1 ? "" : "s"} added: ${s.members.slice(0, 9).join(", ")}${s.members.length > 9 ? " …" : ""}`, variant: "muted" });
  return prims;
}

const CODE = {
  add: ["add(item):", "  for each of the k hashes:", "    switch that bit on"],
  ask: ["might_contain(item):", "  for each of the k hashes:", "    if that bit is off:", "      return no   # certain", "  return maybe"],
};

const words = (text) => String(text).split(/[\s,]+/).map((w) => w.trim().toLowerCase().slice(0, 14)).filter(Boolean);

function panels(s) {
  const on = s.owners.filter((o) => o.length).length;
  return [
    { label: "Bits on", value: `${on} of ${s.bits}` },
    { label: "Chance of a false alarm", value: `${((on / s.bits) ** s.hashes * 100).toFixed(1)}%` },
  ];
}

function add(s, item, rec) {
  const ps = places(item, s.bits, s.hashes);
  const states = {};
  const already = ps.filter((p) => s.owners[p].length);
  for (const p of ps) states[p] = s.owners[p].length ? "done" : "new";
  for (const p of ps) if (!s.owners[p].includes(item)) s.owners[p].push(item);
  if (!s.members.includes(item)) s.members.push(item);
  rec.snap(`Add "${item}". Its hashes point at ${ps.join(", ")}, so those bits go on.${already.length ? ` ${already.length === 1 ? `Bit ${already[0]} was` : `Bits ${[...new Set(already)].join(" and ")} were`} on already, which is fine.` : ""} The word itself is not stored anywhere.`, {
    code: "add",
    line: 3,
    panels: panels(s),
    v: { item, places: ps, states },
  });
}

export default {
  title: "Bloom filter",
  layout: "wide",
  size: [W, 300],
  legend: [
    ["new", "switched on now"],
    ["done", "on"],
    ["warn", "off, so the answer is no"],
  ],
  code: CODE,
  fields: [
    { name: "items", label: "Items to add", value: "scam, fake, spam", size: 18 },
    {
      name: "bits",
      label: "Bits",
      type: "select",
      value: "24",
      options: [
        { value: "24", label: "24" },
        { value: "48", label: "48" },
      ],
    },
    { name: "hashes", label: "Hashes", type: "number", value: "3" },
    { name: "item", label: "Item", value: "book", size: 9, action: "ask" },
  ],
  runLabel: "Build",
  actions: [
    { id: "ask", label: "Ask", primary: true },
    { id: "add", label: "Add" },
  ],

  setup(params) {
    const bits = params.bits === "48" ? 48 : 24;
    const hashes = Math.round(Number(params.hashes));
    if (!(hashes >= 1 && hashes <= 8)) throw inputError("Pick between 1 and 8 hashes.");
    const s = { bits, hashes, owners: Array.from({ length: bits }, () => []), members: [] };
    const rec = new Recorder(({ v } = {}) => draw(s, v));
    rec.snap(`${bits} bits, all off, and ${hashes} hash${hashes === 1 ? "" : "es"} for each item.`, { code: "add", line: 1, panels: panels(s) });
    for (const item of words(params.items).slice(0, 12)) add(s, item, rec);
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const item = words(params.item)[0];
    if (!item) throw inputError("Type a word to add or to ask about.");
    const rec = new Recorder(({ v } = {}) => draw(s, v));
    if (id === "add") {
      add(s, item, rec);
      return rec.frames;
    }
    const ps = places(item, s.bits, s.hashes);
    const states = {};
    for (let i = 0; i < ps.length; i++) {
      const p = ps[i];
      if (!s.owners[p].length) {
        states[p] = "warn";
        rec.snap(`Bit ${p} is off. If "${item}" had ever been added, this bit would be on. So the answer is <strong>no</strong>, and it is certain.`, { code: "ask", line: 4, panels: panels(s), v: { item, places: ps, states: { ...states }, upto: i + 1, verdict: "warn" } });
        return rec.frames;
      }
      states[p] = "done";
      rec.snap(`Bit ${p} is on. That proves nothing yet: ${s.owners[p].join(" or ")} switched it on.`, { code: "ask", line: 3, panels: panels(s), v: { item, places: ps, states: { ...states }, upto: i + 1 } });
    }
    const real = s.members.includes(item);
    rec.snap(
      real
        ? `All ${ps.length} bits are on, so the answer is <strong>maybe</strong>. This time it is true: "${item}" was added.`
        : `All ${ps.length} bits are on, so the answer is <strong>maybe</strong>. But "${item}" was never added! Its bits were switched on by others: ${ps.map((p) => `${p} by ${s.owners[p][0]}`).join(", ")}. This is a false alarm.`,
      { code: "ask", line: 5, panels: panels(s), v: { item, places: ps, states, verdict: real ? "done" : "compare" } }
    );
    return rec.frames;
  },
};
