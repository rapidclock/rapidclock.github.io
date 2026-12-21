// State machine replication: three replicas apply the same commands in the
// same order and end in the same state. Shows a paused replica catching up,
// a retried command being skipped (or applied twice), and a
// non-deterministic command breaking everything.
import { Recorder, inputError } from "./engine.js";
import { machine, logRow, kvTable } from "./dist.js";

const W = 720;
const H = 380;
const REPS = ["R1", "R2", "R3"];
const ROW_Y = { R1: 80, R2: 200, R3: 320 };
const LOG_X = 120;
const SLOTS = 9;
const CELL = 40;
// Each replica's local clock, for the non-deterministic command.
const CLOCK = { R1: 1700, R2: 1703, R3: 1698 };

function commands(nondet) {
  return [
    { op: "set", key: "x", val: 1, label: "x=1" },
    { op: "incr", key: "x", label: "x+1" },
    { op: "set", key: "y", val: 5, label: "y=5" },
    nondet ? { op: "now", key: "t", label: "t=now" } : { op: "set", key: "t", val: 1700, label: "t=1700" },
    { op: "incr", key: "x", label: "x+1" },
    { op: "incr", key: "y", label: "y+1" },
    { op: "set", key: "x", val: 9, label: "x=9" },
    { op: "incr", key: "x", label: "x+1" },
  ];
}

function newState(params) {
  return {
    dedup: params.dedup !== "off",
    nondet: params.determinism === "nondet",
    list: commands(params.determinism === "nondet"),
    sent: 0,
    seq: 0,
    lastCmd: null,
    logs: { R1: [], R2: [], R3: [] },
    applied: { R1: 0, R2: 0, R3: 0 },
    kv: { R1: {}, R2: {}, R3: {} },
    seen: { R1: {}, R2: {}, R3: {} },
    commit: 0,
    paused: false,
    marks: {},
    flash: {},
    token: null,
  };
}

function cellState(s, r, i) {
  const e = s.logs[r][i];
  if (e.skipped && i < s.applied[r]) return "muted";
  if (s.marks[`${r}-${i}`]) return s.marks[`${r}-${i}`];
  return i < s.commit ? "done" : "new";
}

function differs(s) {
  const keys = new Set(REPS.flatMap((r) => Object.keys(s.kv[r])));
  const bad = new Set();
  for (const k of keys) {
    const vals = new Set(REPS.filter((r) => s.applied[r] === s.applied.R1).map((r) => s.kv[r][k]));
    if (vals.size > 1) bad.add(k);
  }
  return bad;
}

function draw(s) {
  const scene = [];
  const bad = differs(s);
  for (const r of REPS) {
    const y = ROW_Y[r];
    const paused = r === "R3" && s.paused;
    scene.push(...machine(r, { x: 50, y, label: r, sub: r === "R1" ? "leader" : paused ? "paused" : "follower", role: r === "R1" ? "leader" : "follower", cut: paused, r: 24 }));
    const entries = s.logs[r].map((e, i) => ({ label: e.skipped && i < s.applied[r] ? "dup" : e.label, state: cellState(s, r, i) }));
    scene.push(...logRow(`log-${r}`, entries, { x: LOG_X, y, cell: CELL, gap: 3, slots: SLOTS, applied: s.applied[r] }));
    const rows = Object.keys(s.kv[r]).sort().map((k) => [k, s.kv[r][k]]);
    const states = Object.fromEntries(Object.keys(s.kv[r]).map((k) => [k, bad.has(k) ? "warn" : s.flash[`${r}-${k}`] ? "done" : undefined]));
    scene.push(...kvTable(`kv-${r}`, rows, { x: 535, y: y - 40, w: 160, row: 19, title: `${r} state`, states }));
  }
  if (s.token) scene.push({ k: "node", id: "client", shape: "rect", x: s.token.x, y: s.token.y, w: 120, h: 24, label: s.token.label, state: "compare" });
  return scene;
}

function panels(s) {
  const bad = differs(s);
  const behind = REPS.filter((r) => s.applied[r] < s.commit);
  let same = "yes";
  let st = "done";
  if (bad.size) {
    same = `no: ${[...bad].join(", ")} differ`;
    st = "warn";
  } else if (behind.length) {
    same = `not yet: ${behind.join(", ")} behind`;
    st = undefined;
  }
  return [
    { label: "Slots committed", value: s.commit },
    { label: "States identical", value: same, state: st },
  ];
}

// Apply one log entry to one replica's state machine.
function apply(s, r, i) {
  const e = s.logs[r][i];
  const kv = s.kv[r];
  s.applied[r] = i + 1;
  if (s.dedup && (s.seen[r][e.client] ?? 0) >= e.seq) {
    e.skipped = true;
    return `skipped: request ${e.seq} already applied`;
  }
  s.seen[r][e.client] = Math.max(s.seen[r][e.client] ?? 0, e.seq);
  if (e.op === "set") kv[e.key] = e.val;
  else if (e.op === "incr") kv[e.key] = (kv[e.key] ?? 0) + 1;
  else if (e.op === "now") kv[e.key] = CLOCK[r];
  s.flash[`${r}-${e.key}`] = true;
  return `${e.key} = ${kv[e.key]}`;
}

function live(s) {
  return REPS.filter((r) => !(r === "R3" && s.paused));
}

function replicate(s, rec, cmd, isDup) {
  if (s.logs.R1.length >= SLOTS) throw inputError("The log is full. Press Reset.");
  s.flash = {};
  s.marks = {};
  s.token = { x: 170, y: 28, label: `${isDup ? "retry " : ""}${cmd.label} (#${cmd.seq})` };
  rec.snap(`${isDup ? "The client did not hear back, so it sends the same request again, with the same client id and request number" : "A client sends"} ${cmd.label}, request #${cmd.seq}, to the leader.`, { panels: panels(s) });
  s.token = null;
  const i = s.logs.R1.length;
  s.logs.R1.push({ ...cmd });
  rec.snap(`The leader puts it in slot ${i + 1} of its log. It is not committed yet.`, { panels: panels(s) });
  for (const r of live(s).filter((x) => x !== "R1")) s.logs[r].push({ ...cmd });
  s.commit = i + 1;
  const holders = live(s);
  rec.snap(`${holders.filter((r) => r !== "R1").join(" and ")} ${holders.length > 2 ? "receive" : "receives"} the entry. ${holders.length} of 3 replicas hold slot ${i + 1}, a majority, so it is committed.${s.paused ? " R3 is paused and gets nothing." : ""}`, { panels: panels(s) });
  const results = holders.map((r) => {
    const out = [];
    while (s.applied[r] < s.commit) out.push(apply(s, r, s.applied[r]));
    return `${r}: ${out.join(", ")}`;
  });
  let text = `Each running replica applies slot ${i + 1} to its state machine. ${results.join("; ")}.`;
  const e = s.logs.R1[i];
  if (isDup && s.dedup) text = `Every replica sees that request #${cmd.seq} from this client was already applied and skips it. The slot is used, but the state does not change.`;
  else if (isDup) text = `Deduplication is off, so the retry runs as a new command. ${cmd.op === "incr" ? `${cmd.key} was incremented twice, on every replica: consistently, and wrongly.` : "This one happens to be harmless, because setting a value twice gives the same result. Increments are not so lucky."}`;
  else if (e.op === "now") text = `Each replica evaluates now() with its own clock: ${holders.map((r) => `${r} gets ${CLOCK[r]}`).join(", ")}. Same command, same order, different states.`;
  rec.snap(text, { panels: panels(s) });
}

export default {
  title: "A replicated log drives replicated state",
  size: [W, H],
  layout: "wide",
  legend: [
    ["new", "in the log, not committed"],
    ["done", "committed"],
    ["muted", "skipped duplicate"],
    ["warn", "states disagree"],
  ],
  fields: [
    { name: "dedup", label: "Retries", type: "select", value: "on", options: [{ value: "on", label: "Deduplication on" }, { value: "off", label: "Deduplication off" }] },
    { name: "determinism", label: "Commands", type: "select", value: "det", options: [{ value: "det", label: "Deterministic commands" }, { value: "nondet", label: "Non-deterministic command" }] },
  ],
  actions: [
    { id: "send", label: "Send command", primary: true },
    { id: "dup", label: "Duplicate last command" },
    { id: "pause", label: "Pause replica 3" },
    { id: "resume", label: "Resume replica 3" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`Three replicas, R1 leading. Each has a log of numbered slots and a small key-value store. A replica applies its log in slot order; the triangle marks how far it has got.${s.nondet ? " The fourth command, t = now(), asks each replica for its own clock." : ""}`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "send") {
      if (s.sent >= s.list.length) throw inputError("That is every command in the list. Press Reset.");
      const cmd = { ...s.list[s.sent++], client: "c1", seq: ++s.seq };
      s.lastCmd = cmd;
      replicate(s, rec, cmd, false);
    } else if (id === "dup") {
      if (!s.lastCmd) throw inputError("Send a command first, then retry it.");
      replicate(s, rec, s.lastCmd, true);
    } else if (id === "pause") {
      if (s.paused) throw inputError("R3 is already paused.");
      s.paused = true;
      s.flash = {};
      rec.snap("R3 pauses, as if its process stopped or its network went quiet. R1 and R2 are still a majority, so commands keep committing.", { panels: panels(s) });
    } else if (id === "resume") {
      if (!s.paused) throw inputError("R3 is not paused.");
      s.paused = false;
      s.flash = {};
      const missing = s.logs.R1.length - s.logs.R3.length;
      s.logs.R3.push(...s.logs.R1.slice(s.logs.R3.length).map((e) => ({ ...e, skipped: false })));
      rec.snap(missing ? `R3 is back. The leader sends the ${missing} entr${missing > 1 ? "ies" : "y"} it missed.` : "R3 is back and missed nothing.", { panels: panels(s) });
      const out = [];
      while (s.applied.R3 < s.commit) out.push(apply(s, "R3", s.applied.R3));
      rec.snap(out.length ? `R3 applies the missing slots in order: ${out.join(", ")}. It ends in the same state as the others, because it ran the same commands in the same order.` : "Nothing to apply.", { panels: panels(s) });
    } else throw inputError("Unknown action.");
    return rec.frames;
  },
};
