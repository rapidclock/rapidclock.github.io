// LSM tree: writes collect in memory, are flushed as sorted runs that never
// change, and four runs are merged into one. Reads go from new to old.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 760;
const LIMIT = 3;
const RUNS = 4;
const CELL = 54;
const LEFT = 118;

const CODE = {
  put: [
    "write the change to the log",
    "memory[key] = value",
    "memory full?",
    "  write it out as a sorted run",
    "  start with an empty memory",
    "four runs? merge them:",
    "  always take the smallest key",
    "  the newest value wins",
    "  drop what was deleted",
  ],
  get: [
    "is the key in memory? done",
    "each run, from new to old:",
    "  filter says no: skip it",
    "  halve your way to the key",
    "  found: this is the answer",
    "in no run: it is not there",
  ],
};

let uid = 0;

export default {
  title: "LSM tree: write now, sort later",
  size: [W, 330],
  layout: "wide",
  legend: [
    ["active", "looking here"],
    ["new", "just written"],
    ["done", "the value that counts"],
    ["muted", "skipped, or out of date"],
  ],
  code: CODE,
  fields: [
    { name: "key", label: "Key", type: "number", value: "3" },
    { name: "value", label: "Value", type: "number", value: "35" },
  ],
  actions: [
    { id: "get", label: "Get", primary: true },
    { id: "put", label: "Put" },
    { id: "delete", label: "Delete" },
    { id: "fill", label: "Put 3 more" },
  ],
  runLabel: "Reset",

  setup() {
    const state = { memory: new Map(), runs: [], next: 0 };
    for (const [k, v] of [[3, 30], [1, 10], [6, 60], [1, 11], [4, 40], [3, null], [8, 80]]) put(state, k, v, () => {});
    const rec = recorder(state);
    rec.snap("Memory holds one entry. Below it are two runs on disk, the newer one on top. Key 1 is in both, with different values. Get 3, then get 6.", { code: "get", panels: panels(state) });
    return { state, frames: rec.frames };
  },

  act(id, state, params) {
    const rec = recorder(state);
    const code = id === "get" ? "get" : "put";
    const snap = (caption, line, marks = {}) => rec.snap(caption, { code, line, marks, panels: panels(state) });
    if (id === "fill") {
      for (let i = 0; i < 3; i++) {
        const [k, v] = [[2, 20], [6, 61], [7, 70], [5, 50], [4, 44], [1, 12], [9, 90], [8, 81], [3, 33]][state.next++ % 9];
        put(state, k, v, snap);
      }
      return rec.frames;
    }
    const k = parseNumbers(params.key, { limit: 1 })[0];
    if (k == null) throw inputError("Type a number in the Key box first.");
    if (id === "get") {
      get(state, k, snap);
      return rec.frames;
    }
    const v = id === "delete" ? null : parseNumbers(params.value, { limit: 1 })[0];
    if (v === undefined) throw inputError("Type a number in the Value box first.");
    const known = new Set([k, ...state.memory.keys(), ...state.runs.flatMap((run) => run.entries.map((e) => e.k))]);
    if (known.size > 11) throw inputError("There is room for 11 different keys. Use one that is there already.");
    put(state, k, v, snap);
    return rec.frames;
  },
};

const say = (v) => (v == null ? "gone" : v);

function panels(state) {
  return [
    { label: "Runs on disk", value: state.runs.length },
    { label: "Entries on disk", value: state.runs.reduce((sum, run) => sum + run.entries.length, 0) },
  ];
}

function recorder(state) {
  return new Recorder(({ marks } = {}) => scene(state, marks || {}));
}

function scene(state, { cells = {}, rows = {}, notes = {}, extra }) {
  const prims = [];
  const row = (id, label, y, entries, slots) => {
    prims.push({ k: "text", id: `${id}-t`, x: LEFT - 14, y: y + 18, text: label, anchor: "end", size: 13, state: rows[id] });
    prims.push({ k: "box", id: `${id}-b`, x: LEFT - 4, y: y - 4, w: Math.max(1, slots) * CELL + 6, h: 44, dashed: id === "memory", state: rows[id] });
    entries.forEach((e, i) => {
      prims.push({ k: "node", shape: "rect", id: e.id, x: LEFT + i * CELL + (CELL - 3) / 2, y: y + 18, w: CELL - 4, h: 34, label: `${e.k}: ${e.v == null ? "✕" : e.v}`, state: cells[e.id] ?? (rows[id] === "muted" ? "muted" : undefined) });
    });
    if (notes[id]) prims.push({ k: "text", id: `${id}-n`, x: LEFT + Math.max(1, slots) * CELL + 14, y: y + 18, text: notes[id], anchor: "start", size: 13, variant: "muted" });
  };
  const memory = [...state.memory.values()].sort((a, b) => a.k - b.k);
  row("memory", "in memory", 24, memory, LIMIT);
  prims.push({ k: "edge", id: "line", x1: 14, y1: 84, x2: W - 14, y2: 84, dashed: true, state: "muted" });
  const newestFirst = [...state.runs].reverse();
  if (extra) newestFirst.push(extra);
  newestFirst.forEach((run, i) => {
    const label = run === extra ? "merged" : i === 0 ? "newest run" : i === state.runs.length - 1 ? "oldest run" : `run ${i + 1}`;
    row(run.id, label, 102 + i * (newestFirst.length > 4 ? 46 : 54), run.entries, run.entries.length);
  });
  if (!newestFirst.length) prims.push({ k: "text", id: "none", x: LEFT, y: 120, text: "nothing on disk yet", anchor: "start", size: 13, variant: "muted" });
  return prims;
}

function put(state, k, v, snap) {
  const entry = { id: `c${uid++}`, k, v };
  const before = state.memory.has(k);
  state.memory.set(k, entry);
  const older = state.runs.some((run) => run.entries.some((e) => e.k === k));
  snap(
    v == null
      ? `Delete ${k}: write down that it is gone. ${older ? "The old value in the runs is not touched." : "Nobody checks whether it was there at all."}`
      : `Put ${k} = ${v} into memory${before ? ", over the old value" : ""}. No run is read or changed.`,
    2, { cells: { [entry.id]: "new" } },
  );
  if (state.memory.size < LIMIT) return;
  const run = { id: `r${uid++}`, entries: [...state.memory.values()].sort((a, b) => a.k - b.k) };
  state.runs.push(run);
  state.memory = new Map();
  snap(`Memory is full. Write it out in one go, sorted. This run will never change again. ${state.runs.length < RUNS ? "Memory is empty again." : "Now there are four runs."}`, 4, { rows: { [run.id]: "new" } });
  if (state.runs.length < RUNS) return;

  const at = state.runs.map(() => 0);
  const merged = { id: `r${uid++}`, entries: [] };
  const old = {};
  for (;;) {
    const fronts = state.runs.map((r, n) => r.entries[at[n]]).filter(Boolean);
    if (!fronts.length) break;
    const key = Math.min(...fronts.map((e) => e.k));
    let winner = null;
    const seen = [];
    state.runs.forEach((r, n) => {
      const e = r.entries[at[n]];
      if (e && e.k === key) {
        if (winner) old[winner.id] = "muted";
        winner = e;
        seen.push(say(e.v));
        at[n]++;
      }
    });
    old[winner.id] = winner.v == null ? "muted" : "done";
    if (winner.v != null) merged.entries.push({ id: `c${uid++}`, k: key, v: winner.v });
    snap(
      winner.v == null
        ? `The smallest key at the front is ${key}, and the newest note says it is gone. No older run is left, so leave it out completely.`
        : seen.length > 1
          ? `The smallest key at the front is ${key}. It is there ${seen.length} times. The newest value, ${winner.v}, wins.`
          : `The smallest key at the front is ${key}. Copy it.`,
      winner.v == null ? 9 : seen.length > 1 ? 8 : 7, { cells: { ...old }, extra: merged },
    );
  }
  state.runs = [merged];
  snap("The four old runs can be deleted. One run is left, and a read has only one place to look.", 6, { rows: { [merged.id]: "new" } });
}

function get(state, k, snap) {
  const here = state.memory.get(k);
  if (here) {
    snap(`${k} is in memory: ${here.v == null ? "it was deleted" : here.v}. No run has to be read.`, 1, { cells: { [here.id]: "done" } });
    return;
  }
  snap(`${k} is not in memory. Go through the runs, the newest first.`, 1, { rows: { memory: "active" } });
  const rows = {};
  const notes = {};
  let looks = 0;
  for (const run of [...state.runs].reverse()) {
    const e = run.entries.find((entry) => entry.k === k);
    if (!e) {
      rows[run.id] = "muted";
      notes[run.id] = "filter: no";
      snap(`The filter of this run says that ${k} is surely not in it. Skip it, without reading.`, 3, { rows: { ...rows }, notes: { ...notes } });
      continue;
    }
    looks++;
    notes[run.id] = "filter: perhaps";
    snap(e.v == null
      ? `The filter says "perhaps", so look. ${k} is here, with the note that it is gone. That is the answer: not there. An older value may still lie below, and must not be used.`
      : `The filter says "perhaps", so look. ${k} = ${e.v}. Everything below is older, so stop. Runs read: ${looks}.`,
    5, { rows: { ...rows, [run.id]: "active" }, notes: { ...notes }, cells: { [e.id]: "done" } });
    return;
  }
  snap(`No run has ${k}. The filters answered that without a single read. (Now and then a real filter says "perhaps" and is wrong. That costs one read.)`, 6, { rows, notes });
}
