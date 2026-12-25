// You are the scheduler for two transactions over a small multi-version
// store. Each commit creates new versions stamped with a commit number.
// Read committed reads the newest committed version at each statement.
// Snapshot isolation reads as of the transaction's start and aborts a commit
// that wrote a row changed since then. Serializable also aborts a commit if a
// row it read was changed since its start, or if a row was added that belongs
// to the answer of a question it asked.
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
    tx: () => [
      { op: "begin", text: "BEGIN" },
      { op: "read", rows: ["balance"], text: "x = SELECT balance" },
      { op: "write", rows: ["balance"], text: "UPDATE balance = x + 10", value: (v) => v.balance + 10 },
      { op: "commit", text: "COMMIT" },
    ],
  },
  report: {
    rows: { A: 100, B: 100 },
    note: "T1 moves 100 from A to B. T2 adds up both accounts. The sum is always 200.",
    tx: (name) =>
      name === "T1"
        ? [
            { op: "begin", text: "BEGIN" },
            { op: "write", rows: ["A"], text: "UPDATE A = A - 100", value: () => 0 },
            { op: "write", rows: ["B"], text: "UPDATE B = B + 100", value: () => 200 },
            { op: "commit", text: "COMMIT" },
          ]
        : [
            { op: "begin", text: "BEGIN" },
            { op: "read", rows: ["B"], text: "b = SELECT B" },
            { op: "read", rows: ["A"], text: "a = SELECT A", sum: true },
            { op: "commit", text: "COMMIT, report a + b" },
          ],
  },
  doctors: {
    rows: { alice: "on call", bob: "on call" },
    common: "shift",
    note: "Rule: at least one doctor must stay on call. Alice and Bob each ask to go off call.",
    tx: (name) => {
      const me = name === "T1" ? "alice" : "bob";
      return [
        { op: "begin", text: "BEGIN" },
        { op: "read", rows: ["alice", "bob"], text: "n = count on call" },
        { op: "write", rows: [me], text: `if n >= 2: ${me} off call`, value: (v) => (Object.values(v).filter((x) => x === "on call").length >= 2 ? "off call" : null), no: "fewer than two doctors are on call" },
        { op: "commit", text: "COMMIT" },
      ];
    },
  },
  seat: {
    rows: {},
    common: "flight",
    note: "Ann and Ben both want seat 14C. There is no booking for it yet, so there is no row, either.",
    tx: (name) => {
      const me = name === "T1" ? "14C Ann" : "14C Ben";
      return [
        { op: "begin", text: "BEGIN" },
        { op: "ask", prefix: "14C", text: "n = count 14C" },
        { op: "write", rows: [me], text: `if n = 0: add ${me}`, value: (v, t) => (t.found === 0 ? "sold" : null), no: "the seat is taken" },
        { op: "commit", text: "COMMIT" },
      ];
    },
  },
};

// The repair of the page: both transactions change one row that they share.
function withRepair(ex, steps) {
  const row = EXAMPLES[ex].common;
  const bump = { op: "write", rows: [row], text: `UPDATE ${row} = ${row} + 1`, value: () => 1 };
  return [steps[0], bump, ...steps.slice(1)];
}

function newState(params) {
  const ex = EXAMPLES[params.example] ? params.example : "lost";
  const level = LEVEL_NAME[params.level] ? params.level : "rc";
  const repair = params.repair === "common" && level === "si" && Boolean(EXAMPLES[ex].common);
  const versions = {};
  if (repair) versions[EXAMPLES[ex].common] = [{ value: 0, ts: 0, by: "start" }];
  for (const [row, v] of Object.entries(EXAMPLES[ex].rows)) versions[row] = [{ value: v, ts: 0, by: "start" }];
  const steps = (name) => (repair ? withRepair(ex, EXAMPLES[ex].tx(name)) : EXAMPLES[ex].tx(name));
  const tx = (name) => ({ name, steps: steps(name), pc: 0, snap: null, readVals: {}, readTs: {}, asked: "", found: null, report: null, writes: {}, status: "not started", reason: "" });
  return { ex, level, versions, clock: 0, T1: tx("T1"), T2: tx("T2"), rule: "", caption: "", flash: {} };
}

const NO_ROW = { value: null, ts: 0, by: "start" };
const latest = (s, row) => (s.versions[row] ?? [NO_ROW]).slice(-1)[0];
const asOf = (s, row, ts) => [...(s.versions[row] ?? [])].reverse().find((v) => v.ts <= ts);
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
    if (t.found != null) lines.push(`found ${t.found} booking${t.found === 1 ? "" : "s"} of 14C`);
    if (t.report != null) lines.push(`the report says ${t.report}`);
    for (const [row, v] of Object.entries(t.writes)) lines.push(t.status === "committed" ? `wrote ${row} = ${show(v)}` : t.status === "aborted" ? `${row} → ${show(v)} (discarded)` : `${row} → ${show(v)} (private until commit)`);
    if (t.reason) lines.push(t.reason);
    lines.forEach((ln, i) => scene.push({ k: "text", id: `${name}-v${i}`, x: x - 96, y: (t.steps.length > 4 ? 242 : 225) + i * 20, text: ln, anchor: "start", size: 11, state: ln === t.reason || (s.rule && ln.startsWith("the report")) ? "warn" : undefined }));
  }
  // The table: the newest committed value of each row.
  const rows = Object.keys(s.versions);
  scene.push({ k: "text", id: "tbl-title", x: MID, y: 30, text: "table (committed)", size: 12, variant: "muted" });
  rows.forEach((row, i) => {
    const v = latest(s, row);
    const bad = s.rule && (s.ex === "lost" || v.value === "off call" || v.value === "sold");
    scene.push({ k: "node", id: `row-${row}`, shape: "rect", x: MID, y: 75 + i * 66, w: 170, h: 38, label: `${row}: ${show(v.value)}`, sub: `@${v.ts}${v.by === "start" ? "" : ` by ${v.by}`}`, state: bad ? "warn" : s.flash[row] ?? "done" });
  });
  if (!rows.length) scene.push({ k: "text", id: "no-rows", x: MID, y: 75, text: "no bookings", size: 12, variant: "muted" });
  if (params.versions === "shown" && rows.length) {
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
  if (s.ex === "report" && s.T2.report !== 200) return `read skew: the report is ${200 - s.T2.report} short`;
  if (s.ex === "seat" && s.versions["14C Ann"] && s.versions["14C Ben"]) return "one seat, two bookings";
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
    if (st.sum) t.report = Object.values(t.readVals).reduce((x, y) => x + y, 0);
    const stale = st.rows.some((row) => t.readTs[row] !== latest(s, row).ts);
    snap(rec, s, `${name} reads ${vals.join(", ")}.${stale ? ` A newer committed version exists, but ${name}'s snapshot predates it, so it reads the old one.` : other.status === "active" && Object.keys(other.writes).some((r) => st.rows.includes(r)) ? ` ${other.name}'s uncommitted write is invisible to it.` : ""}`);
    return;
  }
  if (st.op === "ask") {
    const upTo = s.level === "rc" ? s.clock : t.snap;
    const all = Object.keys(s.versions).filter((row) => row.startsWith(st.prefix));
    const found = all.filter((row) => asOf(s, row, upTo));
    t.asked = st.prefix;
    t.found = found.length;
    for (const row of found) t.readTs[row] = asOf(s, row, upTo).ts;
    t.pc++;
    snap(rec, s, `${name} asks for all bookings of ${st.prefix} and finds ${found.length || "none"}.${found.length < all.length ? ` There is a newer booking, but it was made after ${name}'s snapshot.` : found.length ? "" : " There is no row that it could remember. All it has is the question."}`);
    return;
  }
  if (st.op === "write") {
    const row = st.rows[0];
    const v = st.value(t.readVals, t);
    t.pc++;
    if (v == null) {
      snap(rec, s, `${name} checks the rule and changes nothing: ${st.no}.`);
      return;
    }
    t.writes[row] = v;
    const common = row === EXAMPLES[s.ex].common;
    snap(rec, s, common ? `${name} changes the row "${row}". The number in it does not matter. What matters is that ${other.name} has to change the same row.` : `${name} writes ${row} = ${show(v)}. Nobody else sees it until ${name} commits.`);
    return;
  }
  // Commit: check the level's rule, then install new versions.
  if (s.level !== "rc") {
    for (const row of Object.keys(t.writes)) {
      if (latest(s, row).ts > t.snap) {
        t.status = "aborted";
        t.reason = `${row}: changed after your snapshot`;
        t.pc++;
        snap(rec, s, `${name} tries to commit. ${row} was changed by a commit after ${name}'s snapshot, so the database aborts ${name}. The first one to commit wins. The program of ${name} has to start again from BEGIN, and then it sees what ${latest(s, row).by} has done.`);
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
        snap(rec, s, `${name} tries to commit. ${Object.keys(t.writes).length ? "No row it wrote was changed by others, but it" : "It"} read ${row}, and ${latest(s, row).by} changed ${row} after ${name}'s snapshot. What it knew is out of date, so serializable aborts it.`);
        return;
      }
    }
    const added = t.asked && Object.keys(s.versions).find((row) => row.startsWith(t.asked) && latest(s, row).ts > t.snap);
    if (added) {
      t.status = "aborted";
      t.reason = `you asked for ${t.asked}, and ${latest(s, added).by} added one`;
      t.pc++;
      snap(rec, s, `${name} tries to commit. It has read no row, but the database has kept its question: "all bookings of ${t.asked}". Since then, ${latest(s, added).by} has added a row that belongs to the answer. So ${name} is aborted.`);
      return;
    }
  }
  const wrote = Object.keys(t.writes);
  if (wrote.length) s.clock++;
  for (const [row, v] of Object.entries(t.writes)) {
    (s.versions[row] ??= []).push({ value: v, ts: s.clock, by: name });
    s.flash[row] = "new";
  }
  t.status = "committed";
  t.pc++;
  s.rule = checkEnd(s);
  let text = wrote.length ? `${name} commits as commit number ${s.clock}, creating a new version of ${wrote.join(", ")}.` : `${name} commits. It has changed nothing.`;
  if (t.report != null && !s.rule) text += ` The report says ${t.report}, which is right.`;
  if (s.rule && s.ex === "lost") text += ` The balance is 110, but two deposits of 10 were made: one deposit is gone. Both read 100 before either wrote, and ${LEVEL_NAME[s.level]} let it happen.`;
  else if (s.rule && s.ex === "report") text += ` The report says ${s.T2.report}, but the sum was 200 the whole time. T2 read B before the transfer and A after it. This is called read skew.`;
  else if (s.rule && s.ex === "seat") text += ` Seat 14C is sold twice. Each transaction added a row of its own, so ${LEVEL_NAME[s.level]} saw no conflict. The row that turns up after you have looked is called a phantom.`;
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
    { name: "example", label: "Example", type: "select", value: "lost", options: [{ value: "lost", label: "Lost update" }, { value: "report", label: "Report during a transfer" }, { value: "doctors", label: "Doctors on call" }, { value: "seat", label: "Seat 14C" }] },
    { name: "level", label: "Isolation level", type: "select", value: "rc", options: [{ value: "rc", label: "Read committed" }, { value: "si", label: "Snapshot isolation" }, { value: "ser", label: "Serializable" }] },
    { name: "repair", label: "Repair", type: "select", value: "none", when: { level: "si" }, options: [{ value: "none", label: "None" }, { value: "common", label: "Both change one common row" }] },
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
