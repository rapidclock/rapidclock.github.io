// A topic with three partitions, a producer, and consumer groups that keep
// their own offsets: a position (next record to read) and a committed
// offset (where to restart after a crash).
import { Recorder, inputError } from "./engine.js";
import { hash32 } from "./dist.js";

const W = 720;
const H = 380;
const P = 3;
const ROW_Y = [100, 190, 280];
const CELL = 36;
const X0 = 190;
const MAX = 10;

const part = (key) => hash32(key) % P;

function newState() {
  return {
    parts: [[], [], []],
    groups: [{ name: "group 1", state: "active", consumers: [{ id: "c1", up: true, pending: null }], assign: { c1: [0, 1, 2] }, pos: [0, 0, 0], committed: [0, 0, 0], seen: {} }],
    produced: 0,
    processed: 0,
    twice: 0,
    flash: {},
    rr: {},
  };
}

function draw(s) {
  const scene = [];
  scene.push({ k: "node", id: "producer", shape: "rect", x: 48, y: 190, w: 80, h: 44, label: "producer", state: "path" });
  for (let p = 0; p < P; p++) {
    const y = ROW_Y[p];
    scene.push({ k: "text", id: `p${p}-label`, x: X0 - 10, y, text: `partition ${p}`, anchor: "end", size: 12, variant: "title" });
    for (let i = 0; i < MAX; i++) {
      const r = s.parts[p][i];
      const fl = s.flash[`${p}:${i}`];
      scene.push({ k: "node", id: `p${p}-c${i}`, shape: "rect", x: X0 + i * (CELL + 3) + CELL / 2, y, w: CELL, h: 30, label: r ? `${r.key}·${i}` : "", state: r ? fl ?? "done" : "ghost" });
    }
    s.groups.forEach((g, gi) => {
      const st = g.state;
      const px = X0 + g.pos[p] * (CELL + 3) + CELL / 2;
      scene.push({ k: "text", id: `g${gi}-pos-${p}`, x: px, y: y + 26 + gi * 22, text: `▲ ${gi ? "g2 " : ""}position`, size: 10, state: st });
      const cx = X0 + g.committed[p] * (CELL + 3) - 2;
      scene.push({ k: "edge", id: `g${gi}-com-${p}`, x1: cx, y1: y - 19 - gi * 4, x2: cx, y2: y + 19 + gi * 4, state: st, width: 3 });
    });
  }
  // Consumers.
  let cy = 90;
  s.groups.forEach((g, gi) => {
    scene.push({ k: "text", id: `grp-${gi}`, x: 660, y: cy - 30, text: g.name, size: 12, variant: "muted", state: g.state });
    for (const c of g.consumers) {
      const parts = g.assign[c.id] || [];
      scene.push({ k: "node", id: `${gi}-${c.id}`, shape: "rect", x: 660, y: cy, w: 100, h: 40, label: c.id, sub: c.up ? (parts.length ? `reads ${parts.map((p) => `p${p}`).join(" ")}` : "idle") : "crashed", state: c.up ? g.state : "ghost" });
      cy += 70;
    }
    cy += 20;
  });
  scene.push({ k: "text", id: "legend-bar", x: X0, y: 345, text: "bar = committed offset · ▲ = position (next record to read)", anchor: "start", size: 11, variant: "muted" });
  return scene;
}

function panels(s) {
  return [
    { label: "Records produced", value: s.produced },
    { label: "Records processed", value: s.processed },
    { label: "Processed more than once", value: s.twice, state: s.twice ? "warn" : undefined },
  ];
}

// The next record a consumer can read, round-robin over its partitions.
function nextFor(s, g, c) {
  const parts = g.assign[c.id] || [];
  const start = s.rr[`${g.name}:${c.id}`] ?? 0;
  for (let k = 0; k < parts.length; k++) {
    const p = parts[(start + k) % parts.length];
    if (g.pos[p] < s.parts[p].length) {
      s.rr[`${g.name}:${c.id}`] = (start + k + 1) % parts.length;
      return p;
    }
  }
  return null;
}

function processOne(s, g, c, p, notes) {
  const off = g.pos[p];
  const rec = s.parts[p][off];
  const key = `${g.name}:${p}:${off}`;
  g.seen[key] = (g.seen[key] ?? 0) + 1;
  g.pos[p]++;
  s.processed++;
  const again = g.seen[key] > 1;
  if (again) s.twice++;
  s.flash[`${p}:${off}`] = again ? "warn" : g === s.groups[1] ? "path" : "active";
  notes.push(`${c.id} of ${g.name} processes ${rec.key}·${off} from partition ${p}${again ? ": processed twice" : ""}.`);
  return { p, off };
}

export default {
  title: "A partitioned log with consumer offsets",
  size: [W, H],
  layout: "wide",
  legend: [
    ["done", "record in the log"],
    ["active", "read by group 1"],
    ["path", "read by group 2"],
    ["warn", "processed twice"],
  ],
  actions: [
    { id: "consume", label: "Consume", primary: true },
    { id: "A", label: "Produce A" },
    { id: "B", label: "Produce B" },
    { id: "C", label: "Produce C" },
    { id: "crash", label: "Crash consumer" },
    { id: "restart", label: "Restart consumer" },
    { id: "add", label: "Add consumer" },
    { id: "group", label: "New consumer group" },
    { id: "reset", label: "Reset" },
  ],

  setup() {
    const s = newState();
    const rec = new Recorder(() => draw(s));
    rec.snap("A topic with three partitions. Produce records with keys A, B and C, then Consume. The producer picks a partition from the key, so one key's records stay in order.", { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    s.flash = {};
    if (id === "A" || id === "B" || id === "C") {
      const p = part(id);
      if (s.parts[p].length >= MAX) throw inputError(`Partition ${p} is full in this picture. Press Reset.`);
      s.parts[p].push({ key: id });
      s.produced++;
      s.flash[`${p}:${s.parts[p].length - 1}`] = "new";
      rec.snap(`Key ${id} goes to partition hash(${id}) % 3 = ${p}, at offset ${s.parts[p].length - 1}. The same key always lands in the same partition.`, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "consume") {
      const notes = [];
      let any = false;
      for (const g of s.groups) {
        for (const c of g.consumers) {
          if (!c.up) continue;
          const p = nextFor(s, g, c);
          if (p == null) continue;
          processOne(s, g, c, p, notes);
          g.committed[p] = g.pos[p];
          any = true;
        }
      }
      if (!any) throw inputError("Nothing new to read. Produce some records first, or Restart a crashed consumer.");
      rec.snap(`${notes.join(" ")} Each consumer commits its new offset after processing.`, { panels: panels(s) });
      return rec.frames;
    }
    const g1 = s.groups[0];
    const c1 = g1.consumers[0];
    if (id === "crash") {
      if (!c1.up) throw inputError("c1 is already down. Press Restart consumer.");
      const p = nextFor(s, g1, c1);
      if (p == null) throw inputError("c1 has nothing to read. Produce a record first, so it crashes in the middle of real work.");
      const notes = [];
      processOne(s, g1, c1, p, notes);
      rec.snap(`${notes[0]} Its position moves on.`, { panels: panels(s) });
      c1.up = false;
      rec.snap(`c1 crashes after processing and before committing. Its committed offset on partition ${p} is still ${g1.committed[p]}.`, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "restart") {
      if (c1.up) throw inputError("c1 is running. Crash it first.");
      c1.up = true;
      for (const p of g1.assign.c1) g1.pos[p] = g1.committed[p];
      rec.snap("c1 restarts and has nothing but the committed offsets. Its position falls back to them, so the record in between will be processed again. This is at-least-once delivery: make processing idempotent.", { panels: panels(s) });
      return rec.frames;
    }
    if (id === "add") {
      if (g1.consumers.length > 1) throw inputError("Group 1 already has two consumers.");
      g1.consumers.push({ id: "c2", up: true });
      g1.assign = { c1: [0, 1], c2: [2] };
      g1.pos[2] = g1.committed[2];
      rec.snap("c2 joins group 1. A rebalance gives it partition 2; c1 keeps 0 and 1. c2 starts from partition 2's committed offset. A partition belongs to one consumer of a group at a time, so more consumers than partitions would sit idle.", { panels: panels(s) });
      return rec.frames;
    }
    if (id === "group") {
      if (s.groups.length > 1) throw inputError("There is already a second group.");
      s.groups.push({ name: "group 2", state: "path", consumers: [{ id: "d1", up: true }], assign: { d1: [0, 1, 2] }, pos: [0, 0, 0], committed: [0, 0, 0], seen: {} });
      rec.snap("A second consumer group, for a different application, starts at offset 0 and will replay the whole topic. Group 1's offsets do not move: each group reads the same log independently.", { panels: panels(s) });
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
