// Raft, the largest visual in the track. One real implementation
// (raft-core.js) runs on the dist.js simulation kernel; each scenario sets
// up the cluster and offers its own actions. Figure 8 and membership
// changes are scripted replays drawn with the same pictures.
import { Recorder, inputError } from "./engine.js";
import { machine, message, partition, ring, logRow } from "./dist.js";
import { createCluster } from "./raft-core.js";

const W = 720;
const H = 420;
const PLAY_WINDOW = 700;
const MAX_FRAMES = 40;

/* ------------------------------------------------------------------ */
/* Set-up                                                              */
/* ------------------------------------------------------------------ */

const DIVERGED = { S1: [1, 1, 2, 3, 3], S2: [1, 1], S3: [1, 1, 2, 2, 2], S4: [1, 1, 2, 3, 3], S5: [1, 1, 2, 3, 3] };

function build(s) {
  if (s.scenario === "election") return createCluster({ n: 5, seed: 4 });
  if (s.scenario === "replication") {
    if (s.preset === "diverged") {
      return createCluster({
        n: 5,
        seed: 11,
        // The two servers with short logs time out first, to show the election restriction.
        timeouts: (id) => (id === "S2" || id === "S3" ? [150, 175] : [260, 300]),
        init: { term: 3, leader: "S1", logs: DIVERGED, commit: { S1: 5, S2: 2, S3: 3, S4: 5, S5: 5 } },
      });
    }
    return createCluster({ n: 5, seed: 5, init: { term: 1, leader: "S1", logs: {}, commit: 0 } });
  }
  if (s.scenario === "stale-read") {
    const one = [{ term: 1, cmd: "x=1" }];
    return createCluster({ n: 3, seed: 4, init: { term: 1, leader: "S1", logs: { S1: one, S2: one, S3: one }, commit: 1 } });
  }
  if (s.scenario === "disruptive") {
    return createCluster({ n: 5, seed: 9, prevote: s.prevote, init: { term: 1, leader: "S1", logs: { S1: [1], S2: [1], S3: [1], S4: [1], S5: [1] }, commit: 1 } });
  }
  return createCluster({ n: 5, seed: 7 });
}

function newState(params) {
  const scenario = ["election", "replication", "stale-read", "membership", "disruptive"].includes(params.scenario) ? params.scenario : "election";
  const s = {
    scenario,
    preset: ["fresh", "diverged", "figure8"].includes(params.preset) ? params.preset : "fresh",
    prevote: params.prevote === "on",
    sel: new Set(),
    clients: [],
    outlines: {},
    warnCells: new Set(),
    fig: 0,
    mem: null,
    readValue: null,
  };
  if (scenario === "replication" && s.preset === "figure8") {
    s.c = createCluster({ n: 5, seed: 1 });
    figure8Stage(s, 0);
  } else if (scenario === "membership") {
    s.c = createCluster({ n: 5, seed: 1 });
    s.mem = { configs: Object.fromEntries(["S1", "S2", "S3", "S4", "S5"].map((id) => [id, ["S1", "S2", "S3"]])), tokens: [] };
    s.c.node("S1").state.role = "leader";
    s.static = true;
  } else {
    s.c = build(s);
  }
  return s;
}

/* ------------------------------------------------------------------ */
/* Drawing                                                             */
/* ------------------------------------------------------------------ */

function positions(c) {
  const pts = ring(c.n, { cx: 205, cy: 222, r: c.n === 3 ? 115 : 135 });
  return Object.fromEntries(c.ids.map((id, i) => [id, pts[i]]));
}

function outline(id, { x, y }, r, state) {
  const pts = [];
  for (let i = 0; i <= 28; i++) {
    const a = (2 * Math.PI * i) / 28;
    pts.push([x + r * Math.cos(a), y + r * Math.sin(a)]);
  }
  return { k: "path", id, points: pts, state, width: 2.5 };
}

// Messages start and stop just outside the servers, so they never hide one.
function edgeEnds(a, b) {
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  const len = Math.hypot(dx, dy) || 1;
  const k = Math.min(44, len / 3) / len;
  return [{ x: a.x + dx * k, y: a.y + dy * k }, { x: b.x - dx * k, y: b.y - dy * k }];
}

function msgLabel(m) {
  if (m.type === "RequestVote") return m.pre ? `PreVote t${m.term}` : `RequestVote t${m.term}`;
  if (m.type === "vote") return m.granted ? "vote ✓" : "vote ✗";
  if (m.type === "AppendEntries") return m.entries.length ? `append @${m.prevIndex}:t${m.prevTerm}` : "heartbeat";
  if (m.type === "reply") return m.success ? "ok" : "reject";
  return m.type;
}

function msgState(m) {
  if (m.type === "vote" || m.type === "reply") return m.granted || m.success ? "done" : "warn";
  if (m.type === "AppendEntries") return m.entries.length ? "new" : "path";
  return "compare";
}

function smValue(x) {
  const d = x.state.durable;
  let v = null;
  for (let i = 0; i < Math.min(x.state.commit, d.log.length); i++) {
    const cmd = d.log[i].cmd;
    if (cmd && cmd.startsWith("x=")) v = cmd.slice(2);
  }
  return v;
}

function draw(s) {
  const c = s.c;
  const pos = positions(c);
  const scene = [];
  if (c.sim.groups) scene.push(...partition("cut", c.sim.groups, pos));
  const now = c.sim.now;
  for (const id of c.ids) {
    const x = c.node(id);
    const st = x.state;
    const d = st.durable;
    const role = st.role;
    let timer = null;
    if (x.up && role !== "leader" && st.tEnd != null && s.mem == null && !s.static) timer = Math.max(0, Math.min(1, (st.tEnd - now) / (st.tEnd - st.tStart || 1)));
    let sub = `term ${d.term}${d.votedFor && role !== "leader" ? ` · voted ${d.votedFor}` : ""}`;
    if (s.scenario === "stale-read") sub = `term ${d.term} · x = ${smValue(x) ?? "?"}`;
    if (s.mem) sub = s.mem.configs[id].includes(id) ? `config: ${s.mem.configs[id].join(" ")}` : "not a member";
    const muted = s.mem && !s.mem.configs[id].includes(id) && !s.mem.configs.S1.includes(id);
    scene.push(...machine(id, { ...pos[id], label: id, sub, note: role === "leader" && x.up ? "leader" : role === "candidate" && x.up ? "candidate" : "", role: s.mem ? "follower" : role, down: !x.up, cut: muted, timer, r: 26 }));
    if (s.sel.has(id)) scene.push(outline(`${id}-sel`, pos[id], 42, "path"));
    for (const [j, st2] of (s.outlines[id] || []).entries()) scene.push(outline(`${id}-ring${j}`, pos[id], 34 + j * 6, st2));
  }
  // Logs, one row per server.
  if (!s.mem) {
    const big = s.scenario === "stale-read";
    const gap = c.n === 3 ? 110 : 74;
    c.ids.forEach((id, i) => {
      const x = c.node(id);
      const log = x.state.durable.log;
      const entries = log.map((e, k) => ({ label: big ? e.cmd ?? String(e.term) : String(e.term), state: s.warnCells.has(`${id}:${k + 1}`) ? "warn" : k < x.state.commit ? "done" : "new" }));
      scene.push(...logRow(`log-${id}`, entries, { x: 420, y: 60 + i * gap, cell: big ? 52 : 26, gap: 3, commit: Math.min(x.state.commit, log.length), slots: big ? 5 : 10, label: id }));
    });
    scene.push({ k: "text", id: "log-title", x: 420, y: 20, text: big ? "log (committed entries in teal)" : "log: term of each entry; bar = commit index", anchor: "start", size: 12, variant: "muted" });
  }
  // Messages in flight.
  if (!s.static) {
    for (const ev of c.sim.queue) {
      if (ev.kind !== "message") continue;
      const prog = Math.max(0, Math.min(1, (now - ev.sent) / (ev.at - ev.sent || 1)));
      const lost = !c.sim.reachable(ev.from, ev.to) || !c.node(ev.to).up;
      const [a, b] = edgeEnds(pos[ev.from], pos[ev.to]);
      scene.push(...message(`m${ev.seq}`, a, b, prog, { label: msgLabel(ev.msg), state: msgState(ev.msg), lost: lost && prog >= 0.5 }));
    }
  }
  for (const t of s.mem?.tokens || []) {
    const [a, b] = edgeEnds(pos[t.from], pos[t.to]);
    scene.push(...message(t.id, a, b, t.p, { label: t.label, state: "new" }));
  }
  for (const cl of s.clients) scene.push(...machine(cl.id, { x: cl.x, y: cl.y, label: cl.label, sub: cl.sub, role: "client", state: cl.state, r: 18 }));
  return scene;
}

function panels(s) {
  const c = s.c;
  const L = c.leader();
  const term = Math.max(...c.ids.map((id) => c.node(id).state.durable.term));
  if (s.scenario === "replication") {
    const commit = L ? L.state.commit : Math.max(...c.ids.map((id) => c.node(id).state.commit));
    return [
      { label: "Commit index", value: commit },
      { label: "Entries committed", value: Math.max(0, ...c.ids.map((id) => Math.min(c.node(id).state.commit, c.node(id).state.durable.log.length))) },
      { label: "Entries overwritten", value: c.overwritten + (s.figOverwritten || 0), state: c.overwritten + (s.figOverwritten || 0) ? "warn" : undefined },
    ];
  }
  if (s.scenario === "stale-read") {
    const leaders = c.ids.filter((id) => c.node(id).up && c.node(id).state.role === "leader").map((id) => `${id} (term ${c.node(id).state.durable.term})`);
    return [
      { label: "Servers that believe they lead", value: leaders.join(", ") || "none", state: leaders.length > 1 ? "warn" : undefined },
      { label: "Last read returned", value: s.readValue ?? "nothing yet", state: s.readValue && s.readValue.includes("stale") ? "warn" : undefined },
    ];
  }
  if (s.scenario === "membership") {
    return [{ label: "Every pair of majorities overlaps", value: s.mem.overlap ?? "yes", state: s.mem.overlap === "no" ? "warn" : "done" }];
  }
  return [
    { label: "Current term", value: term },
    { label: "Leader", value: L ? `${L.id} (term ${L.state.durable.term})` : "none" },
    { label: "Elections held", value: c.elections },
  ];
}

/* ------------------------------------------------------------------ */
/* Running the simulation                                              */
/* ------------------------------------------------------------------ */

function run(s, rec, { window = PLAY_WINDOW, until = null, calm = null } = {}) {
  const c = s.c;
  const end = c.sim.now + window;
  let frames = 0;
  let elected = false;
  let steps = 0;
  while (frames < MAX_FRAMES && steps < 4000) {
    const next = c.sim.queue[0];
    if (!next || next.at > end) {
      c.sim.now = Math.max(c.sim.now, end);
      break;
    }
    const step = c.step();
    steps++;
    if (step.newLeader) elected = true;
    if (step.notes.length) {
      rec.snap(step.notes.join(" "), { panels: panels(s) });
      frames++;
    }
    if (until ? until() : elected && c.stable()) break;
  }
  if (!frames) {
    const L = c.leader();
    rec.snap(calm ?? (L ? `All quiet. ${L.id} keeps sending heartbeats every 50 ms, and every follower that hears them resets its timer, so no election starts.` : "Nothing happened in this stretch of time."), { panels: panels(s) });
  }
  return frames;
}

function selected(s) {
  if (!s.sel.size) throw inputError("Select a server first: click it, or pick it in the Server menu and press Select.");
  return [...s.sel].sort();
}

/* ------------------------------------------------------------------ */
/* Figure 8                                                            */
/* ------------------------------------------------------------------ */

const FIG8 = [
  {
    term: 2, leader: "S1", down: [], logs: { S1: [1, 2], S2: [1, 2], S3: [1], S4: [1], S5: [1] }, commit: 1,
    text: "Stage a. S1 leads term 2. It has written an entry at index 2 and copied it to S2 only. Press Next stage.",
  },
  {
    term: 3, leader: "S5", down: ["S1"], logs: { S1: [1, 2], S2: [1, 2], S3: [1], S4: [1], S5: [1, 3] }, commit: 1,
    text: "Stage b. S1 crashes. S5 wins term 3 with votes from S3, S4 and itself: their logs end in term 1, so S5's is just as up to date. S5 writes a different entry at index 2, from term 3, on its own log only.",
  },
  {
    term: 4, leader: "S1", down: ["S5"], logs: { S1: [1, 2, 4], S2: [1, 2], S3: [1, 2], S4: [1], S5: [1, 3] }, commit: 1, mark: ["S1:2", "S2:2", "S3:2"],
    text: "Stage c. S5 crashes. S1 comes back and wins term 4. It copies its term-2 entry to S3, so that entry is now on a majority: S1, S2 and S3. Is it committed? Raft says not yet: it is from term 2, and S1 leads term 4. S1 also writes a term-4 entry at index 3.",
  },
  {
    term: 5, leader: "S5", down: ["S1"], logs: { S1: [1, 2, 4], S2: [1, 3], S3: [1, 3], S4: [1, 3], S5: [1, 3] }, commit: 1, warn: ["S2:2", "S3:2"], overwritten: 2,
    text: "Stage d, and why. S1 crashes. S5 comes back and can win term 5: its last entry is from term 3, newer than term 2, so S2, S3 and S4 vote for it. S5 copies its own index 2 everywhere. The term-2 entry sat on a majority and is overwritten anyway. Had S1 counted it as committed, a client would have lost it.",
  },
  {
    term: 4, leader: "S1", down: ["S5"], logs: { S1: [1, 2, 4], S2: [1, 2, 4], S3: [1, 2, 4], S4: [1], S5: [1, 3] }, commit: 3,
    text: "Stage e, the safe version of stage c. S1 first copies its own term-4 entry to S2 and S3. That entry is on a majority and from S1's own term, so it is committed, and the term-2 entry under it is committed with it. S5 can never win now: S2 and S3's logs end in term 4, newer than S5's term 3. A leader counts replicas only for entries from its own term. Older entries become committed along with them.",
  },
];

function figure8Stage(s, i) {
  const f = FIG8[i];
  const c = createCluster({ n: 5, seed: 1, init: { term: f.term, leader: f.leader, logs: f.logs, commit: { S1: 1, S2: 1, S3: 1, S4: 1, S5: 1, [f.leader]: f.commit, ...(i === 4 ? { S2: 3, S3: 3 } : {}) } } });
  for (const id of f.down) c.node(id).up = false;
  s.c = c;
  s.static = true;
  s.fig = i;
  s.warnCells = new Set(f.warn || []);
  s.outlines = Object.fromEntries((f.mark || []).map((k) => [k.split(":")[0], ["compare"]]));
  s.figOverwritten = f.overwritten || 0;
}

/* ------------------------------------------------------------------ */
/* Membership                                                          */
/* ------------------------------------------------------------------ */

// Does every majority of config a share a server with every majority of b?
function overlaps(a, b) {
  const subsets = (set) => {
    const out = [];
    for (let m = 0; m < 1 << set.length; m++) out.push(set.filter((_, i) => m & (1 << i)));
    return out;
  };
  const majA = subsets(a).filter((x) => x.length * 2 > a.length);
  const majB = subsets(b).filter((x) => x.length * 2 > b.length);
  return majA.every((x) => majB.every((y) => x.some((v) => y.includes(v))));
}

function memDraw(s, configs, outlines, tokens, overlap) {
  s.mem.configs = configs;
  s.outlines = outlines;
  s.mem.tokens = tokens;
  s.mem.overlap = overlap;
}

/* ------------------------------------------------------------------ */
/* The module                                                          */
/* ------------------------------------------------------------------ */

const ALL = ["S1", "S2", "S3", "S4", "S5"];

export default {
  title: "Raft",
  size: [W, H],
  layout: "wide",
  clickable: true,
  legend: [
    ["active", "leader"],
    ["compare", "candidate, vote request"],
    ["new", "entry not yet committed"],
    ["done", "committed, vote granted"],
    ["warn", "refused, lost or overwritten"],
  ],
  fields: [
    { name: "scenario", label: "Scenario", type: "select", value: "election", options: [{ value: "election", label: "Leader election" }, { value: "replication", label: "Log replication" }, { value: "stale-read", label: "Stale read" }, { value: "membership", label: "Membership change" }, { value: "disruptive", label: "Disruptive server" }] },
    { name: "preset", label: "Starting logs", type: "select", value: "fresh", when: { scenario: "replication" }, options: [{ value: "fresh", label: "Fresh cluster" }, { value: "diverged", label: "Diverged logs" }, { value: "figure8", label: "Figure 8" }] },
    { name: "prevote", label: "Pre-vote", type: "select", value: "off", when: { scenario: "disruptive" }, options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
    { name: "who", label: "Server", type: "select", value: "S1", keep: true, when: { scenario: ["election", "replication"] }, options: ALL.map((id) => ({ value: id, label: id })) },
  ],
  actions: [
    { id: "play", label: "Play", primary: true, when: { scenario: ["election", "disruptive"] } },
    { id: "send", label: "Send command", primary: true, when: { scenario: "replication" } },
    { id: "next", label: "Next stage", when: { scenario: "replication", preset: "figure8" } },
    { id: "play2", label: "Play", when: { scenario: "replication" } },
    { id: "split", label: "Force split vote", when: { scenario: "election" } },
    { id: "select", label: "Select", when: { scenario: ["election", "replication"] } },
    { id: "crash", label: "Crash", when: { scenario: ["election", "replication"] } },
    { id: "restart", label: "Restart", when: { scenario: ["election", "replication"] } },
    { id: "part", label: "Partition", when: { scenario: ["election", "replication"] } },
    { id: "partlead", label: "Partition leader", primary: true, when: { scenario: "stale-read" } },
    { id: "readlocal", label: "Read (local)", when: { scenario: "stale-read" } },
    { id: "readindex", label: "Read (ReadIndex)", when: { scenario: "stale-read" } },
    { id: "part5", label: "Partition S5", primary: true, when: { scenario: "disruptive" } },
    { id: "heal", label: "Heal", when: { scenario: ["election", "replication", "stale-read", "disruptive"] } },
    { id: "swap2", label: "Swap two at once", primary: true, when: { scenario: "membership" } },
    { id: "one", label: "One at a time", when: { scenario: "membership" } },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    const intro = {
      election: "Five servers, all followers, no leader yet. The arc around each server is its election timeout running down; each one is a different random length. Press Play.",
      replication: s.preset === "diverged"
        ? "S1 leads term 3. S2 is short, and S3 holds entries from a term-2 leader that failed. S4 and S5 match the leader. Press Play to watch the repair, or select S1 and Crash it first."
        : "S1 leads term 1 with an empty log. Send a command and watch it reach a majority. Click servers to select them for Crash and Restart.",
      "stale-read": "Three servers. S1 leads term 1, and x = 1 is committed everywhere. Client A talks to S1. Press Partition leader.",
      membership: "S1, S2 and S3 form the cluster. The goal is to replace S2 and S3 with S4 and S5. Try both ways.",
      disruptive: `A healthy cluster: S1 leads term 1. Pre-vote is ${s.prevote ? "on" : "off"}. Press Partition S5, then Heal.`,
    }[s.scenario];
    if (s.scenario === "replication" && s.preset === "figure8") rec.snap(FIG8[0].text, { panels: panels(s) });
    else rec.snap(intro, { panels: panels(s) });
    if (s.scenario === "stale-read") s.clients = [{ id: "client-a", x: 60, y: 60, label: "A", sub: "client A", state: undefined }];
    return { state: s, frames: rec.frames };
  },

  act(id, s, params, opts = {}) {
    const rec = new Recorder(() => draw(s));
    const c = s.c;
    const fig8 = s.scenario === "replication" && s.preset === "figure8";
    if (fig8 && id !== "next") throw inputError("Figure 8 is a fixed replay of the paper's example. Press Next stage, or choose another starting log.");

    if (id === "next") {
      if (!fig8) throw inputError("Choose the Figure 8 starting log first.");
      if (s.fig >= FIG8.length - 1) throw inputError("That was the last stage. Press Reset to replay it.");
      figure8Stage(s, s.fig + 1);
      rec.snap(FIG8[s.fig].text, { panels: panels(s) });
      return rec.frames;
    }

    if (id === "click" || id === "select") {
      let target = params.who;
      if (id === "click") {
        const m = /^(S\d)/.exec(opts.target || "");
        if (!m) throw inputError("Click on a server to select it.");
        target = m[1];
      }
      if (!c.ids.includes(target)) throw inputError(`There is no ${target} in this scenario.`);
      if (s.scenario !== "election" && s.scenario !== "replication") throw inputError("Selecting servers is part of the election and replication scenarios.");
      if (s.sel.has(target)) s.sel.delete(target);
      else s.sel.add(target);
      rec.snap(s.sel.size ? `Selected: ${[...s.sel].sort().join(", ")}. Crash, Restart and Partition act on the selection.` : "Nothing selected.", { panels: panels(s) });
      return rec.frames;
    }

    if (id === "play" || id === "play2") {
      run(s, rec);
      return rec.frames;
    }

    if (id === "split") {
      if (c.leader()) throw inputError("There is a leader, so timeouts keep being reset. Crash the leader first, or press Reset.");
      const up = c.ids.filter((x) => c.node(x).up);
      if (up.length < 5) throw inputError("Restart every server first; the split needs all five.");
      // Three timeouts expire on the same tick: each candidate votes for
      // itself and the two remaining votes cannot give anyone three.
      const t = c.sim.now + 20;
      for (const x of c.ids) {
        const n = c.node(x);
        const at = ["S1", "S3", "S5"].includes(x) ? t : t + 200;
        n.clearTimer("election");
        n.state.tStart = c.sim.now;
        n.state.tEnd = at;
        n.setTimer("election", at - c.sim.now);
      }
      rec.snap("S1, S3 and S5 are set to time out on the same tick. Each will vote for itself, leaving only two votes for three candidates.", { panels: panels(s) });
      run(s, rec, { window: 900 });
      return rec.frames;
    }

    if (id === "crash" || id === "restart") {
      const ids = selected(s);
      for (const x of ids) {
        const n = c.node(x);
        if (id === "crash" && !n.up) throw inputError(`${x} is already down.`);
        if (id === "restart" && n.up) throw inputError(`${x} is running. Crash it first.`);
      }
      if (id === "crash") {
        for (const x of ids) c.crash(x);
        rec.snap(`${ids.join(" and ")} crash${ids.length > 1 ? "" : "es"}. ${ids.length > 1 ? "Their" : "Its"} term, vote and log are on disk and survive; everything else is lost. Press Play to let time pass.`, { panels: panels(s) });
      } else {
        for (const x of ids) c.restart(x);
        const lead = ids.filter((x) => c.leaderOf.size && [...c.leaderOf.values()].flat().includes(x));
        rec.snap(`${ids.join(" and ")} restart${ids.length > 1 ? "" : "s"} as follower${ids.length > 1 ? "s" : ""}, with the term and log from disk.${lead.length ? " Watch what the first heartbeat from the current leader does." : ""}`, { panels: panels(s) });
        run(s, rec, { window: 300, until: () => c.stable() });
      }
      s.sel.clear();
      return rec.frames;
    }

    if (id === "part") {
      const ids = selected(s);
      if (ids.length >= c.n) throw inputError("Select some of the servers, not all of them.");
      c.sim.partition([ids, c.ids.filter((x) => !ids.includes(x))]);
      s.sel.clear();
      rec.snap(`The network is cut: ${ids.join(", ")} on one side, the rest on the other. Messages across the line are lost. Press Play to let time pass.`, { panels: panels(s) });
      return rec.frames;
    }

    if (id === "heal") {
      if (!c.sim.groups) throw inputError("There is no partition to heal.");
      c.sim.heal();
      if (s.scenario === "disruptive") {
        // S5 rejoins just as its timer runs out, which is the moment that matters.
        const n5 = c.node("S5");
        if (n5.up && n5.state.role !== "leader") {
          n5.clearTimer("election");
          n5.state.tStart = c.sim.now;
          n5.state.tEnd = c.sim.now + 2;
          n5.setTimer("election", 2);
        }
      }
      const term = Math.max(...c.ids.map((x) => c.node(x).state.durable.term));
      const L = c.leader();
      const high = L && term > L.state.durable.term;
      rec.snap(`The network is whole again.${high ? ` Some servers carry term ${term}, higher than the leader's term ${L.state.durable.term}. The first message they exchange with the leader forces it to step down and a new election to run. Pre-vote, on the production page, prevents this.` : ""}`, { panels: panels(s) });
      run(s, rec, { window: s.scenario === "disruptive" ? 600 : PLAY_WINDOW });
      return rec.frames;
    }

    if (id === "send") {
      const L = c.leader();
      if (!L) throw inputError("There is no leader right now. Press Play and let the cluster elect one.");
      if (L.state.durable.log.length >= 10) throw inputError("The log is full for this picture. Press Reset.");
      const idx = c.command(`c${L.state.durable.log.length + 1}`);
      rec.snap(`A client sends a command to ${L.id}. ${L.id} appends it at index ${idx} with its term, ${L.state.durable.term}, and sends AppendEntries to every follower.`, { panels: panels(s) });
      const reach = c.ids.filter((x) => c.node(x).up && c.sim.reachable(L.id, x)).length;
      run(s, rec, {
        window: 260,
        until: () => L.state.commit >= idx && c.ids.every((x) => !c.node(x).up || !c.sim.reachable(L.id, x) || c.node(x).state.commit >= idx || c.node(x).state.durable.log.length < idx),
      });
      if (L.state.commit < idx) rec.snap(`Only ${reach} of ${c.n} servers are up and reachable, and a majority is ${Math.floor(c.n / 2) + 1}. The entry stays uncommitted until enough servers come back.`, { panels: panels(s) });
      return rec.frames;
    }

    if (id === "partlead") {
      if (c.sim.groups) throw inputError("The leader is already cut off. Try the reads, or Heal.");
      c.sim.partition([["S1"], ["S2", "S3"]]);
      rec.snap("S1 is cut off from S2 and S3. It does not know yet; nothing has failed from its point of view.", { panels: panels(s) });
      run(s, rec, { window: 900 });
      const L = c.leader();
      if (L && L.id !== "S1") {
        s.clients = [s.clients[0], { id: "client-b", x: 60, y: 380, label: "B", sub: "client B", state: undefined }];
        const idx = c.command("x=2");
        rec.snap(`Client B writes x = 2 through the new leader, ${L.id}.`, { panels: panels(s) });
        run(s, rec, { window: 300, until: () => c.ids.filter((x) => x !== "S1").every((x) => c.node(x).state.commit >= idx) });
        rec.snap(`x = 2 is committed on ${c.ids.filter((x) => x !== "S1").join(" and ")}, a majority. S1 still shows x = 1 and still believes it leads term 1.`, { panels: panels(s) });
      }
      return rec.frames;
    }

    if (id === "readlocal" || id === "readindex") {
      const S1 = c.node("S1");
      if (S1.state.role !== "leader") throw inputError("S1 is no longer leader, so it would redirect the client. Press Reset to try again.");
      const v = smValue(S1);
      s.clients[0].state = "compare";
      if (id === "readlocal") {
        const newer = c.ids.some((x) => x !== "S1" && smValue(c.node(x)) !== v);
        s.readValue = `x = ${v}${newer ? " (stale)" : ""}`;
        s.clients[0].state = newer ? "warn" : "done";
        rec.snap(newer ? `S1 answers x = ${v}. The old leader has not heard that it was replaced, so it answers from its own state. The newest value is x = 2.` : `S1 answers x = ${v} from its own state, which is up to date for now. Partition the leader to see the problem.`, { panels: panels(s) });
        return rec.frames;
      }
      c.heartbeatNow("S1");
      rec.snap("Before answering, S1 sends a round of heartbeats and waits for a majority to confirm that it is still the leader.", { panels: panels(s) });
      run(s, rec, { window: 40, calm: "The heartbeats travel toward S2 and S3." });
      const ok = S1.state.acked.size + 1 >= 2;
      s.readValue = ok ? `x = ${v}` : "refused";
      s.clients[0].state = ok ? "done" : "warn";
      rec.snap(ok ? `A majority confirmed S1 is still leader, so x = ${v} is safe to return.` : "No majority answered: S2 and S3 are cut off. S1 cannot be sure it still leads, so it refuses the read instead of risking a stale answer.", { panels: panels(s) });
      return rec.frames;
    }

    if (id === "part5") {
      if (c.sim.groups) throw inputError("S5 is already cut off. Press Heal.");
      c.sim.partition([["S1", "S2", "S3", "S4"], ["S5"]]);
      rec.snap("S5 is cut off. It stops hearing heartbeats from S1.", { panels: panels(s) });
      run(s, rec, { window: 800, until: () => false });
      return rec.frames;
    }

    if (id === "swap2" || id === "one") {
      const OLD = ["S1", "S2", "S3"];
      const NEW = ["S1", "S4", "S5"];
      if (id === "swap2") {
        const cfg = Object.fromEntries(ALL.map((x) => [x, OLD]));
        memDraw(s, cfg, {}, ALL.filter((x) => x !== "S1").map((x) => ({ id: `cfg-${x}`, from: "S1", to: x, p: 0, label: "new config" })), "yes");
        rec.snap("S1, the leader, switches from S1 S2 S3 to S1 S4 S5 in one step and sends the new configuration to everyone. Each server switches when the message reaches it.", { panels: panels(s) });
        const cfg2 = { S1: NEW, S2: OLD, S3: OLD, S4: NEW, S5: NEW };
        memDraw(s, cfg2, { S2: ["warn"], S3: ["warn"], S1: ["path"], S4: ["path"], S5: ["path"] }, [
          { id: "cfg-S2", from: "S1", to: "S2", p: 0.4, label: "new config" },
          { id: "cfg-S3", from: "S1", to: "S3", p: 0.4, label: "new config" },
        ], "no");
        rec.snap("S1, S4 and S5 now use the new configuration; S2 and S3 have not heard yet. S2 and S3 are a majority of the old configuration. S1, S4 and S5 are a majority of the new one. No server is in both, so each group could elect its own leader in the same term.", { panels: panels(s) });
        return rec.frames;
      }
      const steps = [
        [["S1", "S2", "S3"], ["S1", "S2", "S3", "S4"], "Add S4"],
        [["S1", "S2", "S3", "S4"], ["S1", "S3", "S4"], "Remove S2"],
        [["S1", "S3", "S4"], ["S1", "S3", "S4", "S5"], "Add S5"],
        [["S1", "S3", "S4", "S5"], ["S1", "S4", "S5"], "Remove S3"],
      ];
      for (const [a, b, what] of steps) {
        const cfg = Object.fromEntries(ALL.map((x) => [x, b]));
        const ok = overlaps(a, b);
        memDraw(s, cfg, Object.fromEntries(b.map((x) => [x, ["done"]])), [], ok ? "yes" : "no");
        rec.snap(`${what}: ${a.join(" ")} becomes ${b.join(" ")}. A majority of the old (${Math.floor(a.length / 2) + 1} of ${a.length}) and a majority of the new (${Math.floor(b.length / 2) + 1} of ${b.length}) always share a server, so two leaders are impossible even while servers disagree about the configuration.`, { panels: panels(s) });
      }
      return rec.frames;
    }

    throw inputError("That action does not apply to this scenario.");
  },
};
