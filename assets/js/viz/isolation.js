// You are the scheduler for two transactions over a small multi-version
// store. Each commit creates new versions stamped with a commit number.
// Read committed reads the newest committed version at each statement.
// Snapshot isolation reads as of the transaction's start and aborts a commit
// that wrote a row changed since then. Serializable also aborts a commit if a
// row it read was changed since its start.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 430;
const COL = { T1: 120, T2: 600 };
const MID = 360;

const LEVEL_NAME = { rc: "read committed", si: "snapshot isolation", ser: "serializable" };

const EXAMPLES = {
  lost: {
    rows: { balance: 100 },
    note: "Two deposits of 10 into one account that holds 100.",
    tx: (name) => [
      { op: "begin", text: "BEGIN" },
      { op: "read", rows: ["balance"], text: "x = SELECT balance" },
      { op: "write", row: "balance", text: "UPDATE balance = x + 10", value: (v) => v.balance + 10 },
      { op: "commit", text: "COMMIT" },
    ],
  },
  doctors: {
    rows: { alice: "on call", bob: "on call" },
    note: "Rule: at least one doctor must stay on call. Alice and Bob each ask to go off call.",
    tx: (name) => {
      const me = name === "T1" ? "alice" : "bob";
      return [
        { op: "begin", text: "BEGIN" },
        { op: "read", rows: ["alice", "bob"], text: "n = count on call" },
        { op: "write", row: me, text: `if n >= 2: ${me} off call`, value: (v) => (Object.values(v).filter((x) => x === "on call").length >= 2 ? "off call" : null) },
        { op: "commit", text: "COMMIT" },
      ];
    },
  },
};

function newState(params) {
  const ex = EXAMPLES[params.example] ? params.example : "lost";
  const level = LEVEL_NAME[params.level] ? params.level : "rc";
  const versions = {};
  for (const [row, v] of Object.entries(EXAMPLES[ex].rows)) versions[row] = [{ value: v, ts: 0, by: "start" }];
  const tx = (name) => ({ name, steps: EXAMPLES[ex].tx(name), pc: 0, snap: null, readVals: {}, readTs: {}, writes: {}, status: "not started", reason: "" });
  return { ex, level, versions, clock: 0, T1: tx("T1"), T2: tx("T2"), rule: "", caption: "", flash: {} };
}

const latest = (s, row) => s.versions[row][s.versions[row].length - 1];
const asOf = (s, row, ts) => [...s.versions[row]].reverse().find((v) => v.ts <= ts);
const show = (v) => (typeof v === "number" ? String(v) : v);

function draw(s, params) {
  const scene = [];
  for (const name of ["T1", "T2"]) {
    const t = s[name];
    const x = COL[name];
    const tstate = t.status === "committed" ? "done" : t.status === "aborted" ? "warn" : t.status === "active" ? "active" : "ghost";
    scene.push({ k: "node", id: `${name}-h`, shape: "rect", x, y: 40, w: 200, h: 36, label: name, sub: t.status + (t.snap != null && s.level !== "rc" ? ` · snapshot @${t.snap}` : ""), state: tstate });
    t.steps.forEach((st, i) => {
      const y = 90 + i * 30;
      const next = i === t.pc && t.status !== "aborted" && t.status !== "committed";
      scene.push({ k: "text", id: `${name}-s${i}`, x: x - 96, y, text: `${next ? "▶ " : i < t.pc ? "✓ " : "   "}${st.text}`, anchor: "start", size: 12, variant: "mono", state: next ? "active" : i < t.pc ? "done" : "muted" });
    });
    // What the transaction has read and its private writes.
    const lines = [];
    for (const [row, v] of Object.entries(t.readVals)) lines.push(`read ${row} = ${show(v)}${s.level === "rc" ? "" : ` (version @${t.readTs[row]})`}`);
    for (const [row, v] of Object.entries(t.writes)) lines.push(t.status === "committed" ? `wrote ${row} = ${show(v)}` : t.status === "aborted" ? `${row} → ${show(v)} (discarded)` : `${row} → ${show(v)} (private until commit)`);
    if (t.reason) lines.push(t.reason);
    lines.forEach((ln, i) => scene.push({ k: "text", id: `${name}-v${i}`, x: x - 96, y: 225 + i * 20, text: ln, anchor: "start", size: 11, state: ln === t.reason ? "warn" : undefined }));
  }
  // The table: the newest committed value of each row.
  const rows = Object.keys(s.versions);
  scene.push({ k: "text", id: "tbl-title", x: MID, y: 30, text: "table (committed)", size: 12, variant: "muted" });
  rows.forEach((row, i) => {
    const v = latest(s, row);
    const bad = s.rule && (s.ex === "lost" || v.value === "off call");
    scene.push({ k: "node", id: `row-${row}`, shape: "rect", x: MID, y: 75 + i * 66, w: 170, h: 38, label: `${row}: ${show(v.value)}`, sub: `@${v.ts}${v.by === "start" ? "" : ` by ${v.by}`}`, state: bad ? "warn" : s.flash[row] ?? "done" });
  });
  if (params.versions === "shown") {
    const y0 = 300;
    scene.push({ k: "text", id: "ver-title", x: MID, y: y0 - 26, text: "versions of each row (value @commit number)", size: 12, variant: "muted" });
    rows.forEach((row, ri) => {
      const list = s.versions[row];
      const y = y0 + ri * 58;
      scene.push({ k: "text", id: `ver-${row}`, x: MID - 150, y, text: row, anchor: "end", size: 11, variant: "muted" });
      list.forEach((v, vi) => {
        const x = MID - 90 + vi * 104;
        const readers = ["T1", "T2"].filter((n) => s[n].readTs[row] === v.ts);
        scene.push({ k: "node", id: `ver-${row}-${vi}`, shape: "rect", x, y, w: 96, h: 28, label: `${show(v.value)} @${v.ts}`, sub: readers.length ? `${readers.join(", ")} read this` : "", state: vi === list.length - 1 ? "done" : undefined });
      });
    });
  }
  return scene;
}

function panels(s) {
  const out = (t) => ({ label: `Outcome of ${t.name}`, value: t.status === "aborted" ? "aborted" : t.status, state: t.status === "aborted" ? "warn" : t.status === "committed" ? "done" : undefined });
  return [out(s.T1), out(s.T2), { label: "Rule broken", value: s.rule || "none", state: s.rule ? "warn" : undefined }];
}

function snap(rec, s, text) {
  s.caption = text;
  rec.snap(text, { panels: panels(s) });
}

function checkEnd(s) {
  if (s.T1.status !== "committed" || s.T2.status !== "committed") return "";
  if (s.ex === "lost" && latest(s, "balance").value === 110) return "lost update: one deposit is gone";
  if (s.ex === "doctors" && latest(s, "alice").value === "off call" && latest(s, "bob").value === "off call") return "write skew: nobody is on call";
  return "";
}

function step(s, name, rec) {
  const t = s[name];
  const other = s[name === "T1" ? "T2" : "T1"];
  if (t.status === "committed" || t.status === "aborted") throw inputError(`${name} has finished. Step the other transaction, or press Reset.`);
  const st = t.steps[t.pc];
  s.flash = {};
  if (st.op === "begin") {
    t.status = "active";
    t.snap = s.clock;
    t.pc++;
    snap(rec, s, s.level === "rc" ? `${name} begins.` : `${name} begins. Its snapshot is commit number ${t.snap}: it will read the database as it was then, whatever commits later.`);
    return;
  }
  if (st.op === "read") {
    const vals = [];
    for (const row of st.rows) {
      if (row in t.writes) {
        t.readVals[row] = t.writes[row];
        continue;
      }
      const v = s.level === "rc" ? latest(s, row) : asOf(s, row, t.snap);
      t.readVals[row] = v.value;
      t.readTs[row] = v.ts;
      vals.push(`${row} = ${show(v.value)}`);
    }
    t.pc++;
    const stale = st.rows.some((row) => t.readTs[row] !== latest(s, row).ts);
    snap(rec, s, `${name} reads ${vals.join(", ")}.${stale ? ` A newer committed version exists, but ${name}'s snapshot predates it, so it reads the old one.` : other.status === "active" && Object.keys(other.writes).some((r) => st.rows.includes(r)) ? ` ${other.name}'s uncommitted write is invisible to it.` : ""}`);
    return;
  }
  if (st.op === "write") {
    const v = st.value(t.readVals);
    t.pc++;
    if (v == null) {
      snap(rec, s, `${name} checks the rule and changes nothing: fewer than two doctors are on call.`);
      return;
    }
    t.writes[st.row] = v;
    snap(rec, s, `${name} writes ${st.row} = ${show(v)}, computed from what it read. Nobody else sees it until ${name} commits.`);
    return;
  }
  // Commit: check the level's rule, then install new versions.
  if (s.level !== "rc") {
    for (const row of Object.keys(t.writes)) {
      if (latest(s, row).ts > t.snap) {
        t.status = "aborted";
        t.reason = `${row}: changed after your snapshot`;
        t.pc++;
        snap(rec, s, `${name} tries to commit. ${row} was changed by a commit after ${name}'s snapshot, so the database aborts ${name}: "this row changed after your snapshot". The application retries, reads the new value and the deposit is kept. This is first-committer-wins.`);
        return;
      }
    }
  }
  if (s.level === "ser") {
    for (const row of Object.keys(t.readTs)) {
      if (latest(s, row).ts > t.snap) {
        t.status = "aborted";
        t.reason = `you read ${row}, which ${latest(s, row).by} changed`;
        t.pc++;
        snap(rec, s, `${name} tries to commit. No row it wrote was changed by others, but it read ${row}, and ${latest(s, row).by} changed ${row} after ${name}'s snapshot. Its decision was based on stale data, so serializable aborts it: "you read a row that another transaction changed".`);
        return;
      }
    }
  }
  s.clock++;
  for (const [row, v] of Object.entries(t.writes)) {
    s.versions[row].push({ value: v, ts: s.clock, by: name });
    s.flash[row] = "new";
  }
  t.status = "committed";
  t.pc++;
  s.rule = checkEnd(s);
  const wrote = Object.keys(t.writes);
  let text = `${name} commits as commit number ${s.clock}${wrote.length ? `, creating a new version of ${wrote.join(", ")}` : ""}.`;
  if (s.rule && s.ex === "lost") text += ` The balance is 110, but two deposits of 10 were made: one deposit is gone. Both read 100 before either wrote, and ${LEVEL_NAME[s.level]} let it happen.`;
  else if (s.rule) text += ` Both doctors are now off call. Each transaction checked the rule against its own snapshot and wrote a different row, so ${LEVEL_NAME[s.level]} saw no conflict. This anomaly is called write skew.`;
  else if (s.T1.status !== "active" && s.T2.status !== "active" && s.T1.status !== "not started" && s.T2.status !== "not started") text += " Both transactions are finished and the rule holds.";
  snap(rec, s, text);
}

export default {
  title: "Two transactions, three isolation levels",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "running, next statement"],
    ["done", "committed"],
    ["new", "new version just committed"],
    ["warn", "aborted, or a broken rule"],
  ],
  fields: [
    { name: "example", label: "Example", type: "select", value: "lost", options: [{ value: "lost", label: "Lost update" }, { value: "doctors", label: "Doctors on call" }] },
    { name: "level", label: "Isolation level", type: "select", value: "rc", options: [{ value: "rc", label: "Read committed" }, { value: "si", label: "Snapshot isolation" }, { value: "ser", label: "Serializable" }] },
    { name: "versions", label: "Versions", type: "select", value: "hidden", keep: true, action: "view", options: [{ value: "hidden", label: "Hidden" }, { value: "shown", label: "Shown" }] },
  ],
  actions: [
    { id: "T1", label: "Step T1", primary: true },
    { id: "T2", label: "Step T2" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s, params));
    snap(rec, s, `${EXAMPLES[s.ex].note} Under ${LEVEL_NAME[s.level]}. You are the scheduler: press Step T1 or Step T2 to choose who runs next.`);
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const rec = new Recorder(() => draw(s, params));
    if (id === "view") {
      snap(rec, s, s.caption);
      return rec.frames;
    }
    if (id !== "T1" && id !== "T2") throw inputError("Unknown action.");
    step(s, id, rec);
    return rec.frames;
  },
};
