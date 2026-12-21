// Gossip: a rumour spreads in a number of rounds that grows with log(N).
// SWIM: how a cluster notices a dead member without a central monitor,
// and how indirect pings avoid false alarms about a slow one.
import { Recorder, inputError, rng, plot } from "./engine.js";
import { ring } from "./dist.js";

const W = 700;
const H = 380;
const SWIM_N = 16;

/* ---------------- Rumour ---------------- */

function rumourRun(n, loss, seed = 3) {
  const r = rng(seed);
  const informed = new Set([0]);
  const rounds = [];
  let sent = 0;
  while (informed.size < n && rounds.length < 60) {
    const calls = [];
    for (const a of [...informed]) {
      let b = r.int(0, n - 2);
      if (b >= a) b++;
      const lost = r.uniform() < loss;
      sent++;
      calls.push({ a, b, lost, fresh: !lost && !informed.has(b) });
    }
    for (const c of calls) if (!c.lost) informed.add(c.b);
    rounds.push({ calls, informed: new Set(informed), sent });
  }
  return rounds;
}

function gridPos(n, i) {
  const side = Math.round(Math.sqrt(n));
  const cell = 340 / side;
  return { x: 30 + cell * (i % side) + cell / 2, y: 25 + cell * Math.floor(i / side) + cell / 2, cell };
}

function drawRumour(s) {
  const scene = [];
  const round = s.round ? s.rounds[s.round - 1] : null;
  const informed = round ? round.informed : new Set([0]);
  const fresh = new Set(round ? round.calls.filter((c) => c.fresh).map((c) => c.b) : []);
  for (let i = 0; i < s.n; i++) {
    const p = gridPos(s.n, i);
    scene.push({ k: "dot", id: `g${i}`, x: p.x, y: p.y, r: Math.max(2.5, p.cell * 0.32), state: fresh.has(i) ? "new" : informed.has(i) ? "done" : "muted" });
  }
  if (round && s.n <= 100) {
    // Only the calls that told someone new (and lost ones): the rest went to
    // nodes that already knew, and drawing them all hides the pattern.
    round.calls.forEach((c, j) => {
      if (!c.fresh && !c.lost) return;
      const a = gridPos(s.n, c.a);
      const b = gridPos(s.n, c.b);
      scene.push({ k: "edge", id: `call-${s.round}-${j}`, x1: a.x, y1: a.y, x2: b.x, y2: b.y, state: c.lost ? "warn" : "new", dashed: c.lost });
    });
  }
  const maxR = Math.max(16, s.rounds.length);
  const p = plot({ id: "chart", x: 430, y: 40, w: 240, h: 260, xDomain: [0, maxR], yDomain: [0, s.n], xLabel: "round", yLabel: "nodes that know", ticks: 4, format: (v) => String(Math.round(v)) });
  scene.push(...p.prims);
  const pts = [[p.sx(0), p.sy(1)], ...s.rounds.slice(0, s.round).map((r, i) => [p.sx(i + 1), p.sy(r.informed.size)])];
  if (pts.length > 1) scene.push({ k: "path", id: "curve", points: pts, state: "done", width: 3 });
  return scene;
}

function panelsRumour(s) {
  const r = s.round ? s.rounds[s.round - 1] : null;
  return [
    { label: "Round", value: s.round },
    { label: "Informed", value: `${r ? r.informed.size : 1} of ${s.n}` },
    { label: "Messages sent", value: r ? r.sent : 0 },
  ];
}

function rumourCaption(s) {
  const r = s.rounds[s.round - 1];
  const lost = r.calls.filter((c) => c.lost).length;
  if (r.informed.size === s.n) {
    const other = s.n === 100 ? 400 : 100;
    const otherRounds = rumourRun(other, s.loss).length;
    return `All ${s.n} nodes know after ${s.round} rounds. With ${other} nodes it takes ${otherRounds}: ${s.n === 400 ? "four times the nodes cost only a few more rounds" : "four times the nodes would cost only a few more rounds"}, because the informed set roughly doubles each round.`;
  }
  return `Round ${s.round}: each of the informed nodes tells one random node. ${r.calls.filter((c) => c.fresh).length} learn it for the first time (the lines)${lost ? `, ${lost} messages are lost` : ""}. ${r.informed.size} of ${s.n} know.`;
}

/* ---------------- SWIM ---------------- */

const SWIM_STEPS = ["ping", "noack", "indirect", "result", "suspect", "dead", "spread1", "spread2", "spread3"];

function swimPos(i) {
  return ring(SWIM_N, { cx: 220, cy: 195, r: 150 })[i];
}

function drawSwim(s) {
  const scene = [];
  const w = s.swim;
  for (let i = 0; i < SWIM_N; i++) {
    const p = swimPos(i);
    let state;
    if (i === w.target) state = w.status === "dead" ? "ghost" : w.status === "suspect" ? "compare" : w.killed ? "ghost" : w.slow ? "muted" : undefined;
    else if (i === w.prober) state = "active";
    else if (w.helpers.includes(i) && w.phase >= 2) state = "path";
    if (w.knows.has(i) && i !== w.target) state = "done";
    scene.push({ k: "node", id: `n${i}`, x: p.x, y: p.y, r: 16, label: String(i + 1), state, sub: i === w.target ? (w.status === "dead" ? "declared dead" : w.status === "suspect" ? "suspected" : w.killed ? "crashed" : w.slow ? "slow" : "") : "" });
  }
  for (const m of w.msgs) {
    const a = swimPos(m.from);
    const b = swimPos(m.to);
    scene.push({ k: "edge", id: m.id, x1: a.x, y1: a.y, x2: b.x, y2: b.y, arrow: true, label: m.label, state: m.lost ? "warn" : m.ok ? "done" : "compare", dashed: m.lost });
  }
  scene.push({ k: "text", id: "swim-note", x: 470, y: 60, text: "Each period, a member pings one random member.", anchor: "start", size: 12, variant: "muted" });
  scene.push({ k: "text", id: "swim-note2", x: 470, y: 80, text: "No reply? Ask 3 others to ping it.", anchor: "start", size: 12, variant: "muted" });
  scene.push({ k: "text", id: "swim-note3", x: 470, y: 100, text: "Still nothing: suspect, then declare dead.", anchor: "start", size: 12, variant: "muted" });
  return scene;
}

function panelsSwim(s) {
  const w = s.swim;
  return [
    { label: "Target", value: `node ${w.target + 1}${w.killed ? " (crashed)" : w.slow ? " (slow, alive)" : ""}` },
    { label: "Status", value: w.status, state: w.status === "dead" ? "warn" : w.status === "suspect" ? "compare" : undefined },
    { label: "Members who know", value: `${w.knows.size} of ${SWIM_N - 1}` },
  ];
}

function swimStep(s, rec) {
  const w = s.swim;
  const t = w.target;
  if (!w.killed && !w.slow) throw inputError("Kill a node first: click one, or pick it and press Kill a node. Or choose the Slow node preset.");
  if (w.phase >= SWIM_STEPS.length) throw inputError("The news has reached everyone. Press Reset.");
  const step = SWIM_STEPS[w.phase++];
  const P = w.prober;
  const H3 = w.helpers;
  w.msgs = [];
  if (step === "ping") {
    w.msgs = [{ id: "ping", from: P, to: t, label: "ping" }];
    rec.snap(`Node ${P + 1}'s turn: it pings node ${t + 1}, chosen at random this period, and waits for an ack.`, { panels: panelsSwim(s) });
  } else if (step === "noack") {
    w.msgs = [{ id: "ping", from: P, to: t, label: "ping", lost: true }];
    rec.snap(w.slow ? `No ack in time: node ${t + 1} is slow, or the packet was lost. Node ${P + 1} cannot tell which, so it does not accuse anyone yet.` : `No ack: node ${t + 1} has crashed. Node ${P + 1} cannot tell a crash from a lost packet, so it does not accuse anyone yet.`, { panels: panelsSwim(s) });
  } else if (step === "indirect") {
    w.msgs = H3.map((h, i) => ({ id: `req${i}`, from: P, to: h, label: "ping-req" }));
    rec.snap(`Node ${P + 1} asks nodes ${H3.map((h) => h + 1).join(", ")} to ping node ${t + 1} on its behalf. Their network paths are different, so one bad link cannot fool them all.`, { panels: panelsSwim(s) });
  } else if (step === "result") {
    if (w.slow) {
      w.msgs = H3.map((h, i) => ({ id: `ind${i}`, from: h, to: t, label: i === 1 ? "ack" : "ping", ok: i === 1, lost: i !== 1 }));
      rec.snap(`Node ${H3[1] + 1} gets an ack from node ${t + 1} and passes it back. Node ${t + 1} is alive; no alarm is raised. Without indirect pings, a single lost packet would have accused a healthy node.`, { panels: panelsSwim(s) });
      w.phase = SWIM_STEPS.length;
      w.status = "alive";
      return;
    }
    w.msgs = H3.map((h, i) => ({ id: `ind${i}`, from: h, to: t, label: "ping", lost: true }));
    rec.snap(`None of the three gets an ack either. Four different paths have failed.`, { panels: panelsSwim(s) });
  } else if (step === "suspect") {
    w.status = "suspect";
    w.knows = new Set([P]);
    rec.snap(`Node ${P + 1} marks node ${t + 1} as suspected and starts telling others. A suspected node that is merely slow has a timeout's worth of time to refute it.`, { panels: panelsSwim(s) });
  } else if (step === "dead") {
    w.status = "dead";
    rec.snap(`The suspicion timeout passes with no refutation, so node ${P + 1} declares node ${t + 1} dead.`, { panels: panelsSwim(s) });
  } else {
    // The news spreads by gossip, piggybacked on the regular pings.
    const r = s.rng;
    for (const a of [...w.knows]) {
      for (let k = 0; k < 2; k++) {
        let b = r.int(0, SWIM_N - 1);
        if (b === t) continue;
        w.msgs.push({ id: `g${a}-${k}`, from: a, to: b, label: "", ok: true });
        w.knows.add(b);
      }
    }
    const left = SWIM_N - 1 - w.knows.size;
    if (step === "spread3" && left > 0) {
      for (let i = 0; i < SWIM_N; i++) if (i !== t) w.knows.add(i);
    }
    rec.snap(step === "spread3" ? `Within a few rounds every member has heard that node ${t + 1} is dead, carried on the pings they send anyway. No central monitor was involved.` : `The news rides on the regular pings: ${w.knows.size} of ${SWIM_N - 1} members know.`, { panels: panelsSwim(s) });
  }
}

/* ---------------- Module ---------------- */

function newState(params) {
  const s = { mode: params.mode === "swim" ? "swim" : "rumour" };
  if (s.mode === "rumour") {
    s.n = Number(params.nodes) === 400 ? 400 : 100;
    s.loss = Math.max(0, Math.min(50, Number(params.loss) || 0)) / 100;
    s.rounds = rumourRun(s.n, s.loss);
    s.round = 0;
  } else {
    const slow = params.preset === "slow";
    s.rng = rng(4);
    s.swim = { target: slow ? 6 : null, prober: 0, helpers: [], killed: false, slow, status: "alive", phase: 0, msgs: [], knows: new Set() };
    if (slow) chooseRoles(s);
  }
  return s;
}

function chooseRoles(s) {
  const w = s.swim;
  w.prober = (w.target + SWIM_N - 5) % SWIM_N;
  w.helpers = [3, 9, 12].map((k) => (w.target + k) % SWIM_N).filter((h) => h !== w.prober);
  while (w.helpers.length < 3) w.helpers.push((w.target + 7) % SWIM_N);
}

export default {
  title: "Gossip and failure detection",
  size: [W, H],
  layout: "wide",
  clickable: true,
  legend: [
    ["done", "knows the news"],
    ["new", "learned it this round"],
    ["compare", "suspected"],
    ["warn", "lost message"],
  ],
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "rumour", options: [{ value: "rumour", label: "Rumour" }, { value: "swim", label: "SWIM" }] },
    { name: "nodes", label: "Nodes", type: "select", value: "100", when: { mode: "rumour" }, options: [{ value: "100", label: "100" }, { value: "400", label: "400" }] },
    { name: "loss", label: "Message loss (%)", type: "range", min: 0, max: 50, step: 5, value: 0, when: { mode: "rumour" } },
    { name: "preset", label: "Preset", type: "select", value: "dead", when: { mode: "swim" }, options: [{ value: "dead", label: "Dead node" }, { value: "slow", label: "Slow node" }] },
    { name: "who", label: "Node", type: "select", value: "7", keep: true, when: { mode: "swim", preset: "dead" }, options: Array.from({ length: SWIM_N }, (_, i) => ({ value: String(i + 1), label: String(i + 1) })) },
  ],
  actions: [
    { id: "step", label: "Step" },
    { id: "play", label: "Play", primary: true },
    { id: "kill", label: "Kill a node", when: { mode: "swim", preset: "dead" } },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    if (s.mode === "rumour") {
      const rec = new Recorder(() => drawRumour(s));
      rec.snap(`${s.n} nodes. One knows a rumour. Each round, every node that knows it tells one node picked at random. Press Step or Play.`, { panels: panelsRumour(s) });
      return { state: s, frames: rec.frames };
    }
    const rec = new Recorder(() => drawSwim(s));
    rec.snap(s.swim.slow ? "Sixteen members. Node 7 is alive but slow, and its next ack will be lost. Press Step." : "Sixteen members, each pinging one random member per period. Kill a node (click it), then Step.", { panels: panelsSwim(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params, opts = {}) {
    if (s.mode === "rumour") {
      const rec = new Recorder(() => drawRumour(s));
      if (id === "kill" || id === "click") throw inputError("Killing nodes is part of the SWIM mode.");
      if (s.round >= s.rounds.length) throw inputError("Everyone knows. Press Reset, or change the settings.");
      const until = id === "play" ? s.rounds.length : s.round + 1;
      while (s.round < until) {
        s.round++;
        rec.snap(rumourCaption(s), { panels: panelsRumour(s) });
      }
      return rec.frames;
    }
    const rec = new Recorder(() => drawSwim(s));
    const w = s.swim;
    if (id === "kill" || id === "click") {
      if (w.slow) throw inputError("In the Slow node preset node 7 stays alive. Choose Dead node to kill one.");
      if (w.killed) throw inputError("A node is already dead. Press Reset to choose another.");
      let i;
      if (id === "click") {
        const m = /^n(\d+)/.exec(opts.target || "");
        if (!m) throw inputError("Click a member to kill it.");
        i = Number(m[1]);
      } else i = Math.max(1, Math.min(SWIM_N, Number(params.who) || 7)) - 1;
      w.target = i;
      w.killed = true;
      chooseRoles(s);
      rec.snap(`Node ${i + 1} crashes. Nobody is told; the others must notice. Press Step.`, { panels: panelsSwim(s) });
      return rec.frames;
    }
    if (id === "step") swimStep(s, rec);
    else if (id === "play") {
      if (!w.killed && !w.slow) throw inputError("Kill a node first: click one, or pick it and press Kill a node.");
      if (w.phase >= SWIM_STEPS.length) throw inputError("The news has reached everyone. Press Reset.");
      while (w.phase < SWIM_STEPS.length) swimStep(s, rec);
    } else throw inputError("Unknown action.");
    return rec.frames;
  },
};
