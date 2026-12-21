// Three replicas of one value, with a client beside two of them. Cut the
// network and choose: refuse requests that cannot reach a majority (CP), or
// answer everything and let the sides drift apart (AP).
import { Recorder, inputError } from "./engine.js";
import { machine, message } from "./dist.js";

const W = 640;
const H = 340;
const NODES = ["N1", "N2", "N3"];
const POS = { N1: { x: 230, y: 90 }, N2: { x: 230, y: 250 }, N3: { x: 450, y: 170 } };
const CLIENT = { A: { at: "N1", x: 90, y: 90 }, B: { at: "N3", x: 570, y: 170 } };

function newState(params) {
  const nodes = {};
  for (const n of NODES) nodes[n] = { value: "x0", ver: 0 };
  return {
    cp: params.mode !== "ap",
    all: params.cut === "all",
    parted: false,
    nodes,
    marks: {},
    tokens: [],
    refused: 0,
    conflicts: [],
    writes: { A: 0, B: 0 },
  };
}

// The groups of nodes that can talk to each other right now.
function groups(s) {
  if (!s.parted) return [NODES];
  return s.all ? [["N1"], ["N2"], ["N3"]] : [["N1", "N2"], ["N3"]];
}

function groupOf(s, n) {
  return groups(s).find((g) => g.includes(n));
}

function diverged(s) {
  const vals = new Set(NODES.map((n) => `${s.nodes[n].value}@${s.nodes[n].ver}`));
  return vals.size > 1;
}

// Separating lines: one between the two sides, or three rays from the middle.
function cuts(s) {
  if (!s.parted) return [];
  if (!s.all) return [{ k: "path", id: "cut-0", points: [[370, 30], [330, 310]], state: "warn", dashed: true, width: 2.5 }];
  const c = { x: (POS.N1.x + POS.N2.x + POS.N3.x) / 3, y: (POS.N1.y + POS.N2.y + POS.N3.y) / 3 };
  return NODES.map((n, i) => {
    const dx = c.x - POS[n].x;
    const dy = c.y - POS[n].y;
    const len = Math.hypot(dx, dy);
    return { k: "path", id: `cut-${i}`, points: [[c.x, c.y], [c.x + (dx / len) * 150, c.y + (dy / len) * 150]], state: "warn", dashed: true, width: 2.5 };
  });
}

function draw(s) {
  const scene = [];
  for (const [i, a] of NODES.entries()) {
    for (const b of NODES.slice(i + 1)) {
      const linked = groupOf(s, a).includes(b);
      scene.push({ k: "edge", id: `link-${a}-${b}`, x1: POS[a].x, y1: POS[a].y, x2: POS[b].x, y2: POS[b].y, state: linked ? "muted" : "ghost", dashed: !linked });
    }
  }
  scene.push(...cuts(s));
  const conflict = s.parted ? false : s.conflicts.length > 0;
  for (const n of NODES) {
    const { value, ver } = s.nodes[n];
    const state = s.marks[n] ?? (conflict || (s.parted && diverged(s) && !s.cp) ? "warn" : undefined);
    scene.push(...machine(n, { ...POS[n], label: value, sub: `${n} · version ${ver}`, state, r: 30 }));
  }
  for (const [side, c] of Object.entries(CLIENT)) {
    scene.push(...machine(`client-${side}`, { x: c.x, y: c.y, label: side, sub: `client ${side}`, role: "client", r: 20 }));
  }
  for (const t of s.tokens) scene.push(...message(t.id, t.from, t.to, t.p, { label: t.label, state: t.state }));
  return scene;
}

function panels(s) {
  return [
    { label: "Requests refused", value: s.refused, state: s.refused ? "warn" : undefined },
    { label: "Conflicting values", value: s.conflicts.length ? s.conflicts.join(" vs ") : "none", state: s.conflicts.length ? "warn" : undefined },
  ];
}

function hasMajority(group) {
  return group.length * 2 > NODES.length;
}

// One request: the client's token goes to its node, the node does the work,
// the answer comes back. `work` mutates the state and returns { ok, text, reply }.
function request(s, rec, side, what, work) {
  const c = CLIENT[side];
  const node = POS[c.at];
  s.tokens = [{ id: "req", from: c, to: node, p: 0, label: what, state: "compare" }];
  rec.snap(`Client ${side} sends "${what}" to ${c.at}.`, { panels: panels(s) });
  s.tokens = [{ id: "req", from: c, to: node, p: 1, label: what, state: "compare" }];
  const out = work();
  s.tokens = [{ id: "req", from: c, to: node, p: 1, label: out.reply, state: out.ok ? "done" : "warn" }, ...(out.extra || [])];
  rec.snap(out.text, { panels: panels(s) });
  s.tokens = [{ id: "req", from: node, to: c, p: 1, label: out.reply, state: out.ok ? "done" : "warn" }];
  rec.snap(out.after ?? out.text, { panels: panels(s) });
  s.tokens = [];
  s.marks = {};
  rec.snap(out.rest ?? out.after ?? out.text, { panels: panels(s) });
}

function write(s, rec, side) {
  const at = CLIENT[side].at;
  const group = groupOf(s, at);
  const value = `${side.toLowerCase()}${++s.writes[side]}`;
  request(s, rec, side, `write ${value}`, () => {
    if (s.cp && !hasMajority(group)) {
      s.refused++;
      s.marks = { [at]: "warn" };
      return { ok: false, reply: "error", text: `${at} can reach ${group.length === 1 ? "only itself" : group.join(" and ")}: ${group.length} of 3, not a majority. It cannot reach a majority, so it refuses and stays consistent.`, after: "The client gets an error. Nothing changed anywhere, so no replica disagrees with another." };
    }
    const ver = Math.max(...group.map((n) => s.nodes[n].ver)) + 1;
    for (const n of group) s.nodes[n] = { value, ver };
    s.marks = Object.fromEntries(group.map((n) => [n, "done"]));
    const extra = group.filter((n) => n !== at).map((n) => ({ id: `copy-${n}`, from: POS[at], to: POS[n], p: 1, label: value, state: "done" }));
    const who = group.length === 3 ? "all three replicas" : group.length === 2 ? `${group.join(" and ")}, a majority` : `${at} alone`;
    let text = `${at} stores ${value} as version ${ver} on ${who}.`;
    if (s.cp) text += " In CP mode a write needs a majority to agree, and it has one.";
    else if (s.parted) text += " In AP mode every node accepts writes, whoever it can reach.";
    let after = `The client is told the write succeeded.`;
    if (!s.cp && s.parted && diverged(s)) after += " The two sides now hold different values. Each side's clients see their own.";
    return { ok: true, reply: "ok", text, after, extra };
  });
}

function read(s, rec, side) {
  const at = CLIENT[side].at;
  const group = groupOf(s, at);
  request(s, rec, side, "read", () => {
    if (s.cp && !hasMajority(group)) {
      s.refused++;
      s.marks = { [at]: "warn" };
      return { ok: false, reply: "error", text: `${at} cannot reach a majority, so it refuses the read too. It may have missed writes on the other side, and a CP system would rather say "unavailable" than answer with a stale value.` };
    }
    const best = group.map((n) => s.nodes[n]).sort((a, b) => b.ver - a.ver)[0];
    s.marks = Object.fromEntries(group.map((n) => [n, "path"]));
    const other = NODES.filter((n) => !group.includes(n)).map((n) => s.nodes[n]);
    const newer = other.some((o) => o.ver >= best.ver && o.value !== best.value);
    let text = `${at} answers ${best.value} (version ${best.ver})`;
    if (s.cp) text += group.length === 3 ? "." : `, checked against ${group.join(" and ")}, a majority. Any write that succeeded went through a majority, and two majorities share a node, so this is the latest.`;
    else text += newer ? ". The other side has accepted a different write this node has not seen, so this answer is out of date. AP keeps answering, at the cost of consistency." : ".";
    return { ok: true, reply: best.value, text };
  });
}

export default {
  title: "Partition: refuse or diverge",
  size: [W, H],
  layout: "wide",
  legend: [
    ["done", "stored or answered"],
    ["path", "consulted for a read"],
    ["warn", "refused, or conflicting"],
  ],
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "cp", options: [{ value: "cp", label: "CP: majority required" }, { value: "ap", label: "AP: always answer" }] },
    { name: "cut", label: "Partition", type: "select", value: "one", options: [{ value: "one", label: "One node alone" }, { value: "all", label: "All three apart" }] },
  ],
  actions: [
    { id: "part", label: "Partition", primary: true },
    { id: "heal", label: "Heal" },
    { id: "wa", label: "Write on side A" },
    { id: "wb", label: "Write on side B" },
    { id: "ra", label: "Read on side A" },
    { id: "rb", label: "Read on side B" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`Three replicas hold x0. Client A talks to N1, client B to N3. ${s.cp ? "CP mode: a request needs a majority (2 of 3)." : "AP mode: every node always answers."} Press Partition to cut the network.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "part") {
      if (s.parted) throw inputError("The network is already cut. Press Heal first.");
      s.parted = true;
      rec.snap(s.all ? "The network splits into three pieces. No node can reach any other, so no side holds a majority." : "The network splits. Side A (N1 and N2) holds a majority. Side B (N3) is alone. Both sides still have clients.", { panels: panels(s) });
      return rec.frames;
    }
    if (id === "heal") {
      if (!s.parted) throw inputError("There is no partition to heal. Press Partition first.");
      s.parted = false;
      if (!diverged(s)) {
        rec.snap("The network is whole again. Every replica already agrees, so there is nothing to repair.", { panels: panels(s) });
        return rec.frames;
      }
      if (s.cp) {
        const best = NODES.map((n) => s.nodes[n]).sort((a, b) => b.ver - a.ver)[0];
        const behind = NODES.filter((n) => s.nodes[n].ver < best.ver);
        rec.snap(`The network is whole again. ${behind.join(" and ")} ${behind.length > 1 ? "are" : "is"} behind and asks for the latest version.`, { panels: panels(s) });
        for (const n of behind) s.nodes[n] = { ...best };
        s.marks = Object.fromEntries(behind.map((n) => [n, "done"]));
        rec.snap(`${behind.join(" and ")} copies ${best.value} (version ${best.ver}). Only the majority side ever accepted writes, so there is exactly one history to catch up to.`, { panels: panels(s) });
        s.marks = {};
        rec.snap("All three agree. Nothing was lost; some requests were refused instead.", { panels: panels(s) });
        return rec.frames;
      }
      const vals = [...new Set(NODES.map((n) => s.nodes[n].value))];
      s.conflicts = vals;
      rec.snap(`The network is whole again, but the replicas hold ${vals.join(" and ")}. Both were acknowledged to a client. Something must choose: last-writer-wins drops one, version vectors keep both for the application, CRDTs merge them.`, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "wa" || id === "wb") {
      if (s.writes.A + s.writes.B >= 12) throw inputError("That is plenty of writes. Press Reset to start again.");
      if (!s.parted) s.conflicts = [];
      write(s, rec, id === "wa" ? "A" : "B");
      return rec.frames;
    }
    if (id === "ra" || id === "rb") {
      read(s, rec, id === "ra" ? "A" : "B");
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
