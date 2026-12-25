// Two-phase commit on a message timeline: a coordinator, three participants
// and another client. The commit point is the moment the coordinator writes
// its decision to disk. A crash before the decision leaves prepared
// participants holding locks until the coordinator recovers, unless a
// standby can read the coordinator's replicated log.
import { Recorder, inputError } from "./engine.js";
import { lanes, span } from "./dist.js";

const W = 720;
const H = 440;
const MS = 10; // one time unit on the axis is 10 ms
const PS = ["participant 1", "participant 2", "participant 3"];

function newState(params) {
  return {
    no: params.vote === "no",
    replicated: params.coordinator === "replicated",
    crashAt: params.crash_at === "decision" ? "decision" : "votes",
    armed: false,
    t: 0,
    stage: 0,
    phase: "idle", // idle | running | crashed | done
    coord: "working",
    pstate: { "participant 1": "working", "participant 2": "working", "participant 3": "working" },
    locks: Object.fromEntries(PS.map((p) => [p, { start: 0, end: null }])),
    msgs: [],
    log: ["begin T"],
    decision: null,
    crashedAt: null,
    other: null, // { start, end, ok }
    takeover: false,
  };
}

function laneNames(s) {
  return ["coordinator", ...(s.replicated ? ["standby"] : []), ...PS, "other client"];
}

function scale(s) {
  const names = laneNames(s);
  const t1 = Math.max(6, Math.ceil(s.t + 1));
  return lanes(names, { x: 130, y: 70, w: 400, gap: names.length > 5 ? 54 : 64, t0: 0.5, t1, id: "lane" });
}

const BADGE = { working: "muted", prepared: "compare", committed: "done", aborted: "warn", crashed: "ghost", "waiting for votes": "active", deciding: "active", standby: "muted", "in charge": "active" };

function draw(s) {
  const sc = scale(s);
  const scene = [...sc.prims];
  // Lock spans on each participant.
  for (const p of PS) {
    const l = s.locks[p];
    const end = l.end ?? s.t;
    if (end > l.start) scene.push(...span(`lock-${p}`, p, l.start, end, { label: "", state: l.end == null && s.phase === "crashed" ? "warn" : "compare", hatched: true, h: 16, scale: sc }));
  }
  if (s.other) {
    const end = s.other.end ?? s.t;
    scene.push(...span("other-wait", "other client", s.other.start, Math.max(end, s.other.start + 0.15), { label: s.other.end == null ? "waiting for the lock" : s.other.ok ? "write done" : "waited", state: s.other.end == null ? "warn" : "done", h: 16, scale: sc }));
  }
  if (s.crashedAt != null) {
    const x = sc.x(s.crashedAt);
    const y = sc.y("coordinator");
    scene.push({ k: "path", id: "crash-x", points: [[x - 8, y - 8], [x + 8, y + 8], [x, y], [x + 8, y - 8], [x - 8, y + 8]], state: "warn" });
  }
  for (const m of s.msgs) {
    // Messages of one batch share a label; show it once, on the middle one.
    const label = m.from === "participant 2" || m.to === "participant 2" || m.from === "other client" || m.to === "standby" ? m.label : "";
    scene.push({ k: "edge", id: m.id, x1: sc.x(m.t0), y1: sc.y(m.from), x2: sc.x(m.t1), y2: sc.y(m.to), arrow: true, label, state: m.state ?? "compare" });
  }
  scene.push({ k: "text", id: "lock-key", x: 130, y: sc.y("other client") + 34, text: "hatched bar = rows locked on that participant", anchor: "start", size: 11, variant: "muted" });
  // State badges at the end of each lane.
  const bx = 600;
  scene.push({ k: "node", id: "badge-coordinator", shape: "rect", x: bx, y: sc.y("coordinator"), w: 110, h: 30, label: s.coord, state: BADGE[s.coord] });
  if (s.replicated) scene.push({ k: "node", id: "badge-standby", shape: "rect", x: bx, y: sc.y("standby"), w: 110, h: 30, label: s.takeover ? "in charge" : "standby", state: BADGE[s.takeover ? "in charge" : "standby"] });
  for (const p of PS) scene.push({ k: "node", id: `badge-${p}`, shape: "rect", x: bx, y: sc.y(p), w: 110, h: 30, label: s.pstate[p], state: BADGE[s.pstate[p]] });
  // The coordinator's log on disk.
  scene.push({ k: "text", id: "disk-title", x: 690, y: 22, text: s.replicated ? "coordinator log (replicated)" : "coordinator log (disk)", anchor: "end", size: 11, variant: "muted" });
  scene.push({ k: "text", id: "disk", x: 690, y: 40, text: s.log.join(" · "), anchor: "end", size: 12, variant: "mono", state: s.decision ? (s.decision === "commit" ? "done" : "warn") : undefined });
  return scene;
}

function lockTime(s) {
  return Math.max(...PS.map((p) => ((s.locks[p].end ?? s.t) - s.locks[p].start) * MS));
}

function panels(s) {
  return [
    { label: "Decision", value: s.decision ?? (s.phase === "crashed" ? "unknown: blocked" : "not yet"), state: s.phase === "crashed" && !s.decision ? "warn" : s.decision === "abort" ? "warn" : s.decision ? "done" : undefined },
    { label: "Longest time holding locks", value: `${Math.round(lockTime(s))} ms` },
  ];
}

function send(s, from, to, label, t0, t1, state) {
  s.msgs.push({ id: `m${s.msgs.length}`, from, to, label, t0, t1, state });
}

function release(s, p, t, outcome) {
  s.pstate[p] = outcome;
  if (s.locks[p].end == null) s.locks[p].end = t;
  if (p === "participant 1" && s.other && s.other.end == null) {
    s.other.end = t;
    s.other.ok = true;
  }
}

// Send the decision to everyone who still needs it, then collect acks.
function finish(s, rec, who) {
  const d = s.decision;
  const t0 = s.t;
  for (const p of PS) if (s.pstate[p] === "prepared") send(s, who, p, d === "commit" ? "COMMIT" : "ABORT", t0, t0 + 1, d === "commit" ? "done" : "warn");
  s.t = t0 + 1;
  for (const p of PS) if (s.pstate[p] === "prepared") release(s, p, s.t, d === "commit" ? "committed" : "aborted");
  const waited = s.other && s.other.ok && s.other.end === s.t;
  rec.snap(`${who === "coordinator" ? "The coordinator" : "The standby"} sends ${d.toUpperCase()}. Each participant ${d === "commit" ? "makes its changes permanent" : "undoes its changes"} and releases its locks.${waited ? " The other client's write, which was waiting on participant 1's lock, finally goes through." : ""}`, { panels: panels(s) });
  for (const p of PS) send(s, p, who, "ack", s.t, s.t + 1, "muted");
  s.t += 1;
  s.log.push("done");
  s.phase = "done";
  rec.snap(`Acknowledgements arrive and the ${who} forgets the transaction. ${d === "commit" ? "Committed everywhere" : "Aborted everywhere"}: all or nothing, on three machines.`, { panels: panels(s) });
}

function crash(s, rec) {
  s.t += 0.5;
  s.crashedAt = s.t;
  s.coord = "crashed";
  s.phase = "crashed";
  const logged = s.decision != null;
  rec.snap(
    logged
      ? `The coordinator crashes right after writing "${s.decision}" to its log, before telling anyone. The transaction is decided, but the participants do not know, so they keep waiting in prepared, holding their locks.`
      : "The coordinator crashes after the votes arrive and before it decides. The participants are stuck in prepared. They cannot commit, because another participant may have voted no. They cannot abort, because the coordinator may have decided to commit. So they hold their locks and wait.",
    { panels: panels(s) },
  );
}

function takeover(s, rec) {
  s.t += 1.5;
  s.takeover = true;
  send(s, "coordinator", "standby", "missed heartbeats", s.crashedAt, s.t, "warn");
  if (!s.decision) {
    s.decision = "abort";
    s.log.push("abort");
    rec.snap("The standby notices the missed heartbeats and takes over. It reads the replicated log: no decision was recorded, so nothing can have committed, and it safely decides abort. The participants waited 15 ms, not until someone repaired the old machine.", { panels: panels(s) });
  } else {
    rec.snap(`The standby notices the missed heartbeats and takes over. It reads the replicated log, finds "${s.decision}", and carries it out. The participants waited 15 ms, not until someone repaired the old machine.`, { panels: panels(s) });
  }
  s.phase = "running";
  finish(s, rec, "standby");
}

function run(s, rec) {
  if (s.stage === 0) {
    s.phase = "running";
    s.t = 1;
    s.coord = "waiting for votes";
    for (const p of PS) send(s, "coordinator", p, "PREPARE", 1, 2);
    s.t = 2;
    rec.snap("Each participant has done its part and holds locks on the rows it changed. Phase 1: the coordinator sends PREPARE, meaning \"can you promise to commit?\"", { panels: panels(s) });
    s.stage = 1;
  }
  if (s.stage === 1) {
    for (const p of PS) {
      const yes = !(s.no && p === "participant 2");
      send(s, p, "coordinator", yes ? "yes" : "no", 2, 3, yes ? "done" : "warn");
      if (yes) s.pstate[p] = "prepared";
      else release(s, p, 2, "aborted");
    }
    s.t = 3;
    rec.snap(
      s.no
        ? "Participants 1 and 3 write \"prepared\" to their own logs and vote yes: they give up the right to abort on their own. Participant 2 cannot commit and votes no. A no-voter may abort at once."
        : "Each participant writes \"prepared\" to its own log, then votes yes. A yes is a promise: it can no longer abort on its own, and must keep its locks until told what happened.",
      { panels: panels(s) },
    );
    s.stage = 2;
  }
  if (s.stage === 2) {
    s.coord = "deciding";
    if (s.armed && s.crashAt === "votes") {
      s.stage = 3;
      crash(s, rec);
      return;
    }
    s.t += 0.5;
    s.decision = s.no ? "abort" : "commit";
    s.log.push(s.decision);
    s.coord = s.no ? "aborted" : "committed";
    rec.snap(
      s.no
        ? "One vote is no, so the coordinator writes \"abort\" to its log."
        : "All three voted yes, so the coordinator writes \"commit\" to its log on disk. This is the commit point: from this moment the transaction is committed, even though no participant knows yet.",
      { panels: panels(s) },
    );
    s.stage = 3;
    if (s.armed && s.crashAt === "decision") {
      crash(s, rec);
      return;
    }
  }
  if (s.stage === 3) {
    s.stage = 4;
    finish(s, rec, "coordinator");
  }
}

export default {
  title: "Two-phase commit and its blocked state",
  size: [W, H],
  layout: "wide",
  legend: [
    ["compare", "prepared, holding locks"],
    ["done", "committed"],
    ["warn", "aborted, blocked or waiting"],
    ["ghost", "crashed"],
  ],
  fields: [
    { name: "vote", label: "Votes", type: "select", value: "yes", options: [{ value: "yes", label: "All vote yes" }, { value: "no", label: "Participant 2 votes no" }] },
    { name: "coordinator", label: "Coordinator", type: "select", value: "single", options: [{ value: "single", label: "Single coordinator" }, { value: "replicated", label: "Replicated coordinator" }] },
    { name: "crash_at", label: "Crash point", type: "select", value: "votes", keep: true, options: [{ value: "votes", label: "After the votes, before deciding" }, { value: "decision", label: "After logging the decision" }] },
  ],
  actions: [
    { id: "go", label: "Run", primary: true },
    { id: "crash", label: "Crash coordinator" },
    { id: "recover", label: "Recover coordinator", when: { coordinator: "single" } },
    { id: "other", label: "Try another transaction" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`One transaction touches rows on three participants. A coordinator makes them all commit or all abort. Press Run${s.replicated ? ", or Crash coordinator first to see a standby take over" : ", or Crash coordinator first to arm a crash"}.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const rec = new Recorder(() => draw(s));
    s.crashAt = params.crash_at === "decision" ? "decision" : "votes";
    if (id === "go") {
      if (s.phase === "done") throw inputError("This transaction is finished. Press Reset to run another.");
      if (s.phase === "crashed") throw inputError("The coordinator is down. Press Recover coordinator, or try another transaction on the same rows.");
      run(s, rec);
      if (s.phase === "crashed" && s.replicated) takeover(s, rec);
      return rec.frames;
    }
    if (id === "crash") {
      if (s.phase === "crashed") throw inputError("The coordinator is already down.");
      if (s.phase === "done") throw inputError("The transaction already finished. Press Reset, then Crash coordinator before Run.");
      if (s.stage > 0) throw inputError("Arm the crash before pressing Run. Press Reset first.");
      s.armed = true;
      rec.snap(s.crashAt === "votes" ? "A crash is armed: the coordinator will die after the votes arrive and before it decides. Press Run." : "A crash is armed: the coordinator will die right after logging its decision, before sending it. Press Run.", { panels: panels(s) });
      return rec.frames;
    }
    if (id === "recover") {
      if (s.phase !== "crashed") throw inputError("The coordinator is not down. Arm a crash with Crash coordinator, then Run.");
      s.t = Math.max(s.t + 5, 10);
      s.coord = s.decision === "commit" ? "committed" : "aborted";
      s.phase = "running";
      if (s.decision) {
        rec.snap(`The coordinator restarts ${Math.round((s.t - s.crashedAt) * MS)} ms later (in real life it could be minutes). It reads its log, finds "${s.decision}", and re-sends it.`, { panels: panels(s) });
      } else {
        s.decision = "abort";
        s.log.push("abort");
        rec.snap(`The coordinator restarts ${Math.round((s.t - s.crashedAt) * MS)} ms later (in real life it could be minutes). Its log has no decision, so nothing can have committed: it aborts. Every lock was held for that whole time.`, { panels: panels(s) });
      }
      finish(s, rec, "coordinator");
      return rec.frames;
    }
    if (id === "other") {
      if (s.other) throw inputError("The other client has already tried. Press Reset to try again.");
      const locked = s.locks["participant 1"].end == null;
      s.other = { start: s.t, end: locked ? null : s.t, ok: !locked };
      send(s, "other client", "participant 1", "write row", s.t, s.t + 0.3, locked ? "warn" : "done");
      rec.snap(
        locked
          ? `Another transaction wants to write a row on participant 1. That row is locked by the ${s.phase === "crashed" ? "blocked" : "unfinished"} transaction, so it waits.${s.phase === "crashed" ? " It will wait as long as the coordinator is down." : ""}`
          : "Another transaction writes a row on participant 1. No lock is held, so it goes straight through.",
        { panels: panels(s) },
      );
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
