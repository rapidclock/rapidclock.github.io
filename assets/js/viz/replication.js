// A leader and two followers. Asynchronous replication acknowledges before
// the followers have the write; semi-synchronous waits for one follower.
// Shows replication lag, stale reads, acknowledged writes lost on failover,
// and split brain when the old leader comes back.
import { Recorder, inputError } from "./engine.js";
import { machine, logRow } from "./dist.js";

const W = 700;
const H = 360;
const ROWS = { R1: 80, R2: 190, R3: 300 };
const NAMES = { R1: "replica 1", R2: "follower 1", R3: "follower 2" };

function newState(params) {
  return {
    semi: params.mode === "semi",
    lag: Math.max(0, Math.min(3, Number(params.lag) || 0)),
    logs: { R1: [], R2: [], R3: [] },
    leaders: ["R1"],
    down: new Set(),
    acked: new Set(),
    lost: new Set(),
    next: 1,
    read: null,
    token: null,
    split: false,
  };
}

function role(s, r) {
  return s.leaders.includes(r) ? "leader" : "follower";
}

function draw(s) {
  const scene = [];
  scene.push(...machine("client", { x: 60, y: 190, label: "client", role: "client", r: 28 }));
  for (const r of ["R1", "R2", "R3"]) {
    const y = ROWS[r];
    const lead = role(s, r) === "leader";
    scene.push(...machine(r, { x: 190, y, label: r === "R1" ? "R1" : r === "R2" ? "F1" : "F2", sub: lead ? "leader" : NAMES[r], note: lead ? "♛" : "", role: lead ? "leader" : "follower", down: s.down.has(r) }));
    const entries = s.logs[r].map((e) => ({ label: e.label, state: s.lost.has(e.label) && !s.leaders.some((l) => s.logs[l].some((x) => x.label === e.label)) ? "warn" : e.split ? "path" : s.acked.has(e.label) ? "done" : "new" }));
    scene.push(...logRow(`log-${r}`, entries, { x: 250, y, cell: 34, gap: 4, slots: 10 }));
  }
  if (s.token) scene.push({ k: "node", id: s.token.id, shape: "rect", x: s.token.x, y: s.token.y, w: 110, h: 24, label: s.token.label, state: s.token.state });
  return scene;
}

function panels(s) {
  return [
    { label: "Acknowledged writes", value: s.acked.size },
    { label: "Acknowledged writes lost", value: s.lost.size, state: s.lost.size ? "warn" : undefined },
  ];
}

function followers(s) {
  return ["R1", "R2", "R3"].filter((r) => !s.leaders.includes(r) && !s.down.has(r));
}

// Ship entries from the leader to each follower, keeping the configured lag:
// follower 1 trails by at most one write (none in semi-sync), follower 2 by `lag`.
function ship(s, leader) {
  const src = s.logs[leader];
  for (const f of followers(s)) {
    const lagBy = f === "R3" ? s.lag : s.semi ? 0 : 1;
    const target = Math.max(0, src.length - lagBy, Math.min(s.logs[f].length, src.length));
    s.logs[f] = src.slice(0, target).map((e) => ({ ...e }));
  }
}

function write(s, rec) {
  if (!s.leaders.length || s.leaders.every((l) => s.down.has(l))) throw inputError("There is no leader to write to. Press Revive old leader, or Reset.");
  const live = s.leaders.filter((l) => !s.down.has(l));
  if (s.split) {
    // Split brain: one client writes through each leader.
    const writes = live.map((l, i) => {
      const label = `${s.next}${i ? "b" : "a"}`;
      s.logs[l].push({ label, split: i > 0 });
      s.acked.add(label);
      return [l, label];
    });
    s.next++;
    rec.snap(`Two clients write, one through each leader: ${writes.map(([l, lab]) => `${lab} on ${l === "R1" ? "R1" : l === "R2" ? "F1" : "F2"}`).join(" and ")}. Both are acknowledged, and the two logs now disagree. This is split brain. Fencing tokens, later in the track, are how storage refuses the stale leader.`, { panels: panels(s) });
    return;
  }
  const leader = live[0];
  const label = String(s.next++);
  s.token = { id: `w${label}`, x: 100, y: ROWS[leader], label: `write ${label}`, state: "compare" };
  rec.snap(`The client sends write ${label} to the leader.`, { panels: panels(s) });
  s.token = null;
  s.logs[leader].push({ label });
  if (s.semi) {
    ship(s, leader);
    rec.snap(`The leader appends ${label} and waits until follower 1 has it too, before answering. That costs a round trip on every write.`, { panels: panels(s) });
    s.acked.add(label);
    rec.snap(`Follower 1 has write ${label}, so the leader acknowledges it. Follower 2 ${s.logs.R3.length < s.logs[leader].length ? `is ${s.logs[leader].length - s.logs.R3.length} behind` : "is up to date"}.`, { panels: panels(s) });
  } else {
    s.acked.add(label);
    rec.snap(`The leader appends ${label} and acknowledges it at once. The client is told the write is safe, but only the leader has it.`, { panels: panels(s) });
    ship(s, leader);
    rec.snap(`The followers receive what has been shipped so far. Follower 1 trails by one write and follower 2 by ${s.lag}.`, { panels: panels(s) });
  }
}

export default {
  title: "Leader and follower replication",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "leader"],
    ["new", "written, not acknowledged"],
    ["done", "acknowledged"],
    ["warn", "acknowledged, then lost"],
  ],
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "async", options: [{ value: "async", label: "Asynchronous" }, { value: "semi", label: "Semi-synchronous" }] },
    { name: "lag", label: "Follower 2 lag (writes)", type: "range", min: 0, max: 3, step: 1, value: 2 },
  ],
  actions: [
    { id: "write", label: "Write", primary: true },
    { id: "readl", label: "Read from leader" },
    { id: "readf", label: "Read from follower 2" },
    { id: "crash", label: "Crash leader" },
    { id: "revive", label: "Revive old leader" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`R1 leads; followers F1 and F2 copy its log. ${s.semi ? "Semi-synchronous: the leader waits for F1 before acknowledging." : "Asynchronous: the leader acknowledges first and ships later."} Send a few writes.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "write") {
      if (s.next > 10) throw inputError("The logs are full. Press Reset.");
      write(s, rec);
      return rec.frames;
    }
    const leader = s.leaders.find((l) => !s.down.has(l));
    if (id === "readl") {
      if (!leader) throw inputError("There is no leader up to read from.");
      const last = s.logs[leader].at(-1);
      rec.snap(last ? `The leader returns the latest write it has, ${last.label}.` : "The leader has no writes yet.", { panels: panels(s) });
      return rec.frames;
    }
    if (id === "readf") {
      if (s.down.has("R3")) throw inputError("Follower 2 is down.");
      const mine = s.logs.R3.at(-1);
      const newest = leader ? s.logs[leader].at(-1) : null;
      if (!newest) throw inputError("Nothing has been written yet. Write first.");
      if (!mine || mine.label !== newest.label) {
        rec.snap(`Follower 2 returns ${mine ? `write ${mine.label}` : "nothing"}: stale. This follower has not received write ${newest.label} yet. A user who just posted a comment would not see it.`, { panels: [...panels(s), { label: "Last read", value: "stale", state: "warn" }] });
      } else {
        rec.snap(`Follower 2 is up to date and returns write ${mine.label}.`, { panels: [...panels(s), { label: "Last read", value: "fresh", state: "done" }] });
      }
      return rec.frames;
    }
    if (id === "crash") {
      if (!leader) throw inputError("There is no leader to crash.");
      if (s.split) throw inputError("There are already two leaders. Press Reset.");
      s.down.add(leader);
      rec.snap(`The leader ${leader === "R1" ? "R1" : leader} crashes.`, { panels: panels(s) });
      const cands = ["R1", "R2", "R3"].filter((r) => !s.down.has(r));
      const best = cands.sort((a, b) => s.logs[b].length - s.logs[a].length)[0];
      s.leaders = [best];
      const have = new Set(s.logs[best].map((e) => e.label));
      const gone = s.logs[leader].filter((e) => s.acked.has(e.label) && !have.has(e.label)).map((e) => e.label);
      gone.forEach((l) => s.lost.add(l));
      for (const f of followers(s)) s.logs[f] = s.logs[best].map((e) => ({ ...e }));
      rec.snap(gone.length
        ? `${best === "R2" ? "Follower 1" : "Follower 2"} has the longest log and is promoted. Write${gone.length > 1 ? "s" : ""} ${gone.join(", ")} ${gone.length > 1 ? "were" : "was"} acknowledged to the client but never reached it: lost for good.`
        : `${best === "R2" ? "Follower 1" : "Follower 2"} is promoted. It already had every acknowledged write, so nothing acknowledged is lost.`, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "revive") {
      const old = [...s.down][0];
      if (!old) throw inputError("No replica is down. Crash the leader first.");
      s.down.delete(old);
      s.leaders.push(old);
      s.split = true;
      rec.snap("The old leader comes back. Nobody told it about the failover, so it still believes it leads: two crowns. Press Write to see what happens.", { panels: panels(s) });
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
