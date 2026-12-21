// Why consensus counts to a majority. Click nodes into two groups and see
// whether they must share a node. Flexible mode splits the one quorum into
// an election quorum and a commit quorum. The split-vote scenario shows what
// goes wrong when acceptors can never change their minds.
import { Recorder, inputError } from "./engine.js";
import { machine, message, ring } from "./dist.js";

const W = 640;
const H = 340;
const CENTRE = { x: 320, y: 172 };
// Group membership of a node: 0 none, 1 group 1, 2 group 2, 3 both.
const CYCLE = [0, 1, 2, 3];

function clampInt(v, lo, hi, d) {
  const n = Math.round(Number(v));
  return Number.isFinite(n) ? Math.max(lo, Math.min(hi, n)) : d;
}

function cfgOf(params) {
  const n = clampInt(params.nodes, 3, 7, 5);
  const flexible = params.mode === "flexible";
  return {
    n,
    flexible,
    split: !flexible && params.scenario === "split",
    size1: flexible ? clampInt(params.q1, 1, n, 3) : clampInt(params.size, 1, n, 3),
    size2: flexible ? clampInt(params.q2, 1, n, 3) : clampInt(params.size, 1, n, 3),
  };
}

function newState(params) {
  const cfg = cfgOf(params);
  return { ...cfg, groups: Array(cfg.n).fill(0), down: new Set(), pulse: null, sel: null, run: null };
}

function members(s, g) {
  return s.groups.map((m, i) => i).filter((i) => s.groups[i] === g || s.groups[i] === 3);
}

function common(s) {
  return s.groups.map((m, i) => i).filter((i) => s.groups[i] === 3);
}

function full(s) {
  return members(s, 1).length === s.size1 && members(s, 2).length === s.size2;
}

function outline(id, { x, y }, r, state) {
  const pts = [];
  for (let i = 0; i <= 28; i++) {
    const a = (2 * Math.PI * i) / 28;
    pts.push([x + r * Math.cos(a), y + r * Math.sin(a)]);
  }
  return { k: "path", id, points: pts, state, width: 3 };
}

function drawGroups(s) {
  const pos = ring(s.n, { cx: CENTRE.x, cy: CENTRE.y, r: 120 });
  const scene = [];
  const clash = full(s) && common(s).length === 0;
  s.groups.forEach((g, i) => {
    const p = pos[i];
    const down = s.down.has(i);
    let state;
    if (clash && g) state = "warn";
    else if (g === 3) state = s.pulse === i ? "active" : "compare";
    else if (g === 1) state = "done";
    else if (g === 2) state = "path";
    scene.push(...machine(`n${i}`, { x: p.x, y: p.y, label: `N${i + 1}`, state, down, r: 26 }));
    if (g === 1 || g === 3) scene.push(outline(`n${i}-g1`, p, 32, clash ? "warn" : "done"));
    if (g === 2 || g === 3) scene.push(outline(`n${i}-g2`, p, 38, clash ? "warn" : "path"));
    if (s.sel === i) scene.push({ k: "text", id: `n${i}-sel`, x: p.x, y: p.y + 52, text: "selected", size: 11, variant: "muted" });
  });
  const l1 = s.flexible ? "election quorum" : "group 1";
  const l2 = s.flexible ? "commit quorum" : "group 2";
  scene.push({ k: "text", id: "count1", x: 20, y: 24, text: `${l1}: ${members(s, 1).length} of ${s.size1}`, anchor: "start", size: 13, state: "done" });
  scene.push({ k: "text", id: "count2", x: 20, y: 44, text: `${l2}: ${members(s, 2).length} of ${s.size2}`, anchor: "start", size: 13, state: "path" });
  return scene;
}

function panelsGroups(s) {
  const out = [{ label: "Nodes in common", value: full(s) ? common(s).length : `${common(s).length} (groups not full yet)`, state: full(s) ? (common(s).length ? "done" : "warn") : undefined }];
  if (!s.flexible) {
    const must = 2 * s.size1 > s.n;
    out.push({ label: "Failures tolerated", value: must ? s.n - s.size1 : "none: groups can miss each other", state: must ? undefined : "warn" });
  } else {
    const ok = s.size1 + s.size2 > s.n;
    const up = s.n - s.down.size;
    out.push({ label: "Q1 + Q2 against N", value: `${s.size1} + ${s.size2} = ${s.size1 + s.size2} ${ok ? ">" : "≤"} ${s.n}: ${ok ? "every election quorum meets every commit quorum" : "they can miss each other"}`, state: ok ? "done" : "warn" });
    out.push({ label: "Can commit?", value: up >= s.size2 ? `yes (${up} up, needs ${s.size2})` : `no (${up} up, needs ${s.size2})`, state: up >= s.size2 ? undefined : "warn" });
    out.push({ label: "Can elect a leader?", value: up >= s.size1 ? `yes (${up} up, needs ${s.size1})` : `no (${up} up, needs ${s.size1})`, state: up >= s.size1 ? undefined : "warn" });
  }
  return out;
}

function verdict(s) {
  if (!full(s)) return null;
  const c = common(s);
  if (!c.length) {
    return s.flexible
      ? "These two groups share no node. A leader elected by the election quorum would not hear about the command the commit quorum accepted."
      : "These two groups could each make a decision without either knowing about the other.";
  }
  s.pulse = c[0];
  return s.flexible
    ? `N${c[0] + 1} is in both. It would tell the new leader about the committed command.`
    : `N${c[0] + 1} is in both groups. This node would tell the second group what the first decided.`;
}

function cycle(s, rec, i) {
  if (s.down.has(i)) throw inputError(`N${i + 1} is down. Bring it back first.`);
  const cur = s.groups[i];
  const in1 = members(s, 1).length;
  const in2 = members(s, 2).length;
  s.pulse = null;
  let next = cur;
  let skipped = false;
  for (let k = 1; k <= 4; k++) {
    const cand = CYCLE[(CYCLE.indexOf(cur) + k) % 4];
    const add1 = (cand === 1 || cand === 3) && !(cur === 1 || cur === 3);
    const add2 = (cand === 2 || cand === 3) && !(cur === 2 || cur === 3);
    if ((add1 && in1 >= s.size1) || (add2 && in2 >= s.size2)) {
      skipped = true;
      continue;
    }
    next = cand;
    break;
  }
  s.groups[i] = next;
  s.sel = i;
  const names = ["no group", s.flexible ? "the election quorum" : "group 1", s.flexible ? "the commit quorum" : "group 2", "both groups"];
  let text = `N${i + 1} is now in ${names[next]}.`;
  if (skipped) text += " A group that is already full was skipped.";
  const v = verdict(s);
  if (v) text += ` ${v}`;
  rec.snap(text, { panels: panelsGroups(s) });
}

/* ---------------- split vote scenario ---------------- */

const PROPOSERS = [
  { id: "red", y: 80 },
  { id: "green", y: 170 },
  { id: "blue", y: 260 },
];
const ACCEPTORS = [
  { id: "A1", y: 80 },
  { id: "A2", y: 170 },
  { id: "A3", y: 260 },
];
const PX = 130;
const AX = 500;

function drawSplit(s) {
  const r = s.run;
  const scene = [];
  for (const p of PROPOSERS) scene.push(...machine(`p-${p.id}`, { x: PX, y: p.y, label: p.id, sub: "proposer", role: "client", r: 26 }));
  ACCEPTORS.forEach((a, i) => {
    const vote = r.votes[i];
    scene.push(...machine(`a-${a.id}`, { x: AX, y: a.y, label: a.id, sub: vote ? `voted ${vote}` : "no vote yet", state: r.crashed === i ? undefined : vote ? (r.warn ? "warn" : "done") : undefined, down: r.crashed === i, r: 26 }));
  });
  for (const t of r.tokens) scene.push(...message(t.id, { x: PX + 30, y: PROPOSERS[t.p].y }, { x: AX - 30, y: ACCEPTORS[t.a].y }, t.prog, { label: PROPOSERS[t.p].id, state: t.state }));
  return scene;
}

function panelsSplit(s) {
  const r = s.run;
  const tally = {};
  r.votes.forEach((v, i) => {
    if (v && r.crashed !== i) tally[v] = (tally[v] || 0) + 1;
  });
  const shown = Object.entries(tally).map(([k, v]) => `${k} ${v}`).join(", ") || "none";
  return [
    { label: "Votes visible now", value: shown },
    { label: "Chosen", value: r.chosen ?? "nothing", state: r.chosen === "unknown" || r.chosen === "nothing, and stuck" ? "warn" : r.chosen ? "done" : undefined },
  ];
}

// Arrival orders: which proposer each acceptor hears from first.
const ORDERS = {
  split: [0, 1, 2],
  crash: [0, 0, 1],
};

function runSplit(s, rec, kind) {
  s.run = { votes: [null, null, null], tokens: [], crashed: null, chosen: null, warn: false };
  const r = s.run;
  const order = ORDERS[kind];
  r.tokens = [];
  for (let p = 0; p < 3; p++) for (let a = 0; a < 3; a++) r.tokens.push({ id: `m${p}${a}`, p, a, prog: 0, state: "compare" });
  rec.snap("Three proposers each send their value to all three acceptors. Each acceptor votes for the first proposal that reaches it and may never change its vote.", { panels: panelsSplit(s) });
  r.tokens = r.tokens.map((t) => ({ ...t, prog: t.p === order[t.a] ? 1 : 0.55 }));
  order.forEach((p, a) => (r.votes[a] = PROPOSERS[p].id));
  rec.snap(`The network delivers in its own order: A1 hears ${PROPOSERS[order[0]].id} first, A2 hears ${PROPOSERS[order[1]].id}, A3 hears ${PROPOSERS[order[2]].id}. Each votes for what it heard first.`, { panels: panelsSplit(s) });
  r.tokens = r.tokens.map((t) => (t.p === order[t.a] ? { ...t, prog: 1, state: "done" } : { ...t, prog: 1, state: "muted" }));
  if (kind === "split") {
    r.warn = true;
    r.chosen = "nothing, and stuck";
    rec.snap("The later proposals arrive and are ignored: every acceptor has already voted. Nobody has a majority and nobody may change their vote. The system is stuck.", { panels: panelsSplit(s) });
    r.tokens = [];
    rec.snap("One vote each, forever. Paxos fixes this by letting acceptors move on to a later, numbered round.", { panels: panelsSplit(s) });
    return;
  }
  r.chosen = "red";
  rec.snap("Red has two of three votes, a majority, so red is chosen. But nobody has been told yet.", { panels: panelsSplit(s) });
  r.tokens = [];
  r.crashed = 0;
  r.warn = true;
  r.chosen = "unknown";
  rec.snap("A1 crashes before anyone asks it. The survivors show one vote for red and one for green. Red may have been chosen, or the third vote may have gone to green: nobody can tell.", { panels: panelsSplit(s) });
}

export default {
  title: "Majorities and quorums",
  size: [W, H],
  layout: "wide",
  clickable: true,
  legend: [
    ["done", "group 1 / election quorum"],
    ["path", "group 2 / commit quorum"],
    ["compare", "in both"],
    ["warn", "groups miss each other"],
  ],
  fields: [
    { name: "mode", label: "Quorums", type: "select", value: "classic", options: [{ value: "classic", label: "Two groups of one size" }, { value: "flexible", label: "Flexible: election and commit" }] },
    { name: "scenario", label: "Scenario", type: "select", value: "free", when: { mode: "classic" }, options: [{ value: "free", label: "Free play" }, { value: "split", label: "Split vote" }] },
    { name: "nodes", label: "Nodes", type: "range", min: 3, max: 7, step: 1, value: 5 },
    { name: "size", label: "Group size", type: "range", min: 1, max: 7, step: 1, value: 3, when: { mode: "classic" } },
    { name: "q1", label: "Q1 (election)", type: "range", min: 1, max: 7, step: 1, value: 3, when: { mode: "flexible" } },
    { name: "q2", label: "Q2 (commit)", type: "range", min: 1, max: 7, step: 1, value: 3, when: { mode: "flexible" } },
    { name: "pick", label: "Node", type: "select", value: "1", keep: true, options: [1, 2, 3, 4, 5, 6, 7].map((i) => ({ value: String(i), label: `N${i}` })) },
  ],
  actions: [
    { id: "next", label: "Next group for node", primary: true },
    { id: "down", label: "Take down or bring back", when: { mode: "flexible" } },
    { id: "split", label: "Run split vote", when: { mode: "classic", scenario: "split" } },
    { id: "crash", label: "Run win, then crash", when: { mode: "classic", scenario: "split" } },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    if (s.split) {
      const rec = new Recorder(() => drawSplit(s));
      s.run = { votes: [null, null, null], tokens: [], crashed: null, chosen: null, warn: false };
      rec.snap("Three proposers want red, green and blue. Three acceptors each vote once, for the first proposal they hear. Press Run split vote.", { panels: panelsSplit(s) });
      return { state: s, frames: rec.frames };
    }
    const rec = new Recorder(() => drawGroups(s));
    const sizes = s.flexible ? `an election quorum of ${s.size1} and a commit quorum of ${s.size2}` : `two groups of ${s.size1}`;
    rec.snap(`${s.n} nodes. Click nodes (or pick one and press Next group for node) to build ${sizes}. Can you make them miss each other?${s.flexible ? " Shift-click a node to take it down." : ""}`, { panels: panelsGroups(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params, opts = {}) {
    if (s.split) {
      const rec = new Recorder(() => drawSplit(s));
      if (id === "split" || id === "crash") {
        runSplit(s, rec, id);
        return rec.frames;
      }
      throw inputError("In the split vote scenario, use Run split vote or Run win, then crash. Choose Free play to build groups.");
    }
    const rec = new Recorder(() => drawGroups(s));
    if (id === "split" || id === "crash") throw inputError("Choose the Split vote scenario first.");
    let i;
    if (id === "click") {
      const m = /^n(\d)/.exec(opts.target || "");
      if (!m) throw inputError("Click on a node.");
      i = Number(m[1]);
    } else {
      i = clampInt(params.pick, 1, 7, 1) - 1;
      if (i >= s.n) throw inputError(`There are only ${s.n} nodes. Pick N1 to N${s.n}.`);
    }
    if (id === "down" || (id === "click" && opts.shift && s.flexible)) {
      if (!s.flexible) throw inputError("Taking nodes down is part of the flexible mode.");
      if (s.down.has(i)) s.down.delete(i);
      else s.down.add(i);
      s.sel = i;
      const up = s.n - s.down.size;
      rec.snap(`N${i + 1} is ${s.down.has(i) ? "down" : "back up"}. ${up} of ${s.n} are up: ${up >= s.size2 ? "enough" : "not enough"} for a commit quorum of ${s.size2}, ${up >= s.size1 ? "enough" : "not enough"} for an election quorum of ${s.size1}.`, { panels: panelsGroups(s) });
      return rec.frames;
    }
    cycle(s, rec, i);
    return rec.frames;
  },
};
