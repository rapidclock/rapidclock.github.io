// A switch learning where everybody is, and what happens when switches are
// joined by more than one cable. The frames follow the real rules: learn the
// source, forward to the known port, otherwise flood.
import { Recorder, inputError, trimLine } from "./engine.js";

const W = 760;
const H = 330;

const ONE = {
  switches: { s1: [300, 150] },
  hosts: { A: ["s1", 70, 60], B: ["s1", 70, 240], C: ["s1", 440, 60], D: ["s1", 440, 240] },
  trunks: [],
};
const TWO = {
  switches: { s1: [190, 150], s2: [440, 150] },
  hosts: { A: ["s1", 60, 60], B: ["s1", 60, 240], C: ["s2", 560, 60], D: ["s2", 560, 240] },
  trunks: ["x", "y", "z"],
};

const topology = (p) => (p.net === "one" ? ONE : TWO);
const mac = (h) => (h === "all" ? "everyone" : `card ${h}`);

function portsOf(t, sw, blocked) {
  const hosts = Object.entries(t.hosts).filter(([, h]) => h[0] === sw).map(([n]) => n);
  return [...hosts, ...t.trunks.filter((x) => !blocked.has(x))];
}

function draw(p, s, v) {
  const t = topology(p);
  const out = [];
  const off = (k) => ({ x: -34, y: 0, z: 34 }[k]);
  t.trunks.forEach((k) => {
    const dy = off(k);
    const dead = s.blocked.has(k);
    out.push({ k: "edge", id: `t-${k}`, x1: 222, y1: 150 + dy * 0.5, x2: 408, y2: 150 + dy * 0.5, bend: dy ? dy * 0.9 : 0, state: dead ? "muted" : v.lit.has(k) ? "active" : undefined, dashed: dead, label: dead ? "blocked" : undefined });
  });
  for (const [n, [sw, x, y]] of Object.entries(t.hosts)) {
    const [sx, sy] = t.switches[sw];
    out.push({ k: "edge", id: `h-${n}`, ...trimLine(x, y, sx, sy, 27, 30), state: v.lit.has(n) ? "active" : undefined });
    out.push({ k: "node", id: n, shape: "rect", x, y, w: 62, h: 34, label: n, sub: `card ${n}`, state: v.got.has(n) ? (v.wanted === n || v.wanted === "all" ? "done" : "muted") : v.from === n ? "active" : undefined });
  }
  for (const [n, [x, y]] of Object.entries(t.switches)) out.push({ k: "node", id: n, shape: "rect", x, y, w: 74, h: 44, label: p.net === "one" ? "switch" : n, state: v.at.has(n) ? "active" : undefined });
  let y = 26;
  for (const n of Object.keys(t.switches)) {
    out.push({ k: "text", id: `tt-${n}`, x: 628, y, text: p.net === "one" ? "Address table" : `${n}'s table`, anchor: "start", size: 13, variant: "title" });
    y += 22;
    const rows = Object.entries(s.tables[n]);
    if (!rows.length) { out.push({ k: "text", id: `te-${n}`, x: 628, y, text: "empty", anchor: "start", size: 13, variant: "muted" }); y += 20; }
    rows.forEach(([m, port]) => { out.push({ k: "text", id: `tr-${n}-${m}`, x: 628, y, text: `${m} on ${t.hosts[port] ? `port ${port}` : `cable ${port}`}`, anchor: "start", size: 13, variant: "mono", state: v.learned === `${n}${m}` ? "active" : undefined }); y += 20; });
    y += 16;
  }
  return out;
}

function send(p, s) {
  const t = topology(p);
  const { from, to } = p;
  if (from === to) throw inputError("Choose two different machines.");
  const v = { from, wanted: to, lit: new Set(), got: new Set(), at: new Set(), learned: null };
  const rec = new Recorder(() => draw(p, s, v));
  const panel = (n) => [{ label: "Copies on the cables", value: n, state: n > 6 ? "warn" : undefined }];
  rec.snap(`${from} sends a frame. From: card ${from}. To: ${mac(to)}.`, { panels: panel(1) });
  let flight = [{ sw: t.hosts[from][0], port: from }];
  v.lit.add(from);
  for (let round = 0; flight.length && round < 6; round++) {
    v.at = new Set(flight.map((f) => f.sw));
    v.lit = new Set(flight.map((f) => f.port));
    const next = [];
    let how = "";
    for (const f of flight) {
      const table = s.tables[f.sw];
      const moved = table[from] && table[from] !== f.port;
      if (table[from] !== f.port) v.learned = `${f.sw}${from}`;
      table[from] = f.port;
      const known = to !== "all" && table[to];
      const outs = known ? [table[to]].filter((x) => x !== f.port) : portsOf(t, f.sw, s.blocked).filter((x) => x !== f.port);
      how = known ? "known" : "flood";
      f.moved = moved;
      f.outs = outs;
      for (const o of outs) {
        if (t.hosts[o]) next.push({ host: o });
        else next.push({ sw: f.sw === "s1" ? "s2" : "s1", port: o });
      }
    }
    const one = flight[0];
    const where = p.net === "one" ? "the switch" : one.sw;
    if (flight.length === 1) {
      rec.snap(`It arrives at ${where} on ${t.hosts[one.port] ? `port ${one.port}` : `cable ${one.port}`}. The switch looks at the <strong>sender</strong> first and writes down: ${from} is reached that way.`, { panels: panel(1) });
    } else if (one.moved || round > 1) {
      rec.snap(`${flight.length} copies arrive at ${where}. They come in on different cables, so ${where} keeps changing its mind about where ${from} is.`, { panels: panel(flight.length) });
    } else rec.snap(`${flight.length} copies arrive at ${where}, one on each cable.`, { panels: panel(flight.length) });
    v.learned = null;
    const hosts = next.filter((n) => n.host).map((n) => n.host);
    const trunks = next.filter((n) => n.sw);
    v.lit = new Set([...hosts, ...trunks.map((n) => n.port)]);
    hosts.forEach((h) => v.got.add(h));
    if (how === "known") {
      if (!one.outs.length) rec.snap(`${to} is on the port the frame came from, so there is nothing to do.`, { panels: panel(0) });
      else rec.snap(`${mac(to)} is in the table. The frame goes out on that one port. Nobody else sees it.`, { panels: panel(trunks.length) });
    } else rec.snap(to === "all" ? `The frame is for everyone, so it goes out on every port except the one it came in on.` : `${mac(to)} is not in the table. The switch does not know, so it sends the frame out on every other port. This is called flooding.`, { panels: panel(trunks.length) });
    flight = trunks;
  }
  v.at = new Set();
  if (flight.length) {
    rec.snap(`There is no end to this. A frame has no TTL, so copies live for ever, and each round there are twice as many. Within a second the cables are full and the network is dead. This is a <strong>broadcast storm</strong>. It stops when somebody pulls out a cable.`, { panels: [{ label: "Copies on the cables", value: `${flight.length}, doubling`, state: "warn" }] });
    s.broken = true;
  } else {
    v.lit = new Set();
    const wrong = [...v.got].filter((h) => h !== to);
    rec.snap(to === "all" ? "Everyone has it." : `${to} takes the frame.${wrong.length ? ` ${wrong.join(" and ")} saw that it was not for them and threw it away.` : ""}`, { panels: panel(0) });
  }
  return rec.frames;
}

function fresh(p) {
  const t = topology(p);
  return { tables: Object.fromEntries(Object.keys(t.switches).map((n) => [n, {}])), blocked: new Set(p.net === "stp" ? ["y", "z"] : []) };
}

const people = ["A", "B", "C", "D"].map((v) => ({ value: v, label: v }));

export default {
  title: "A switch at work",
  size: [W, H],
  layout: "wide",
  legend: [["active", "carrying the frame"], ["done", "the receiver"], ["muted", "got it, did not want it"]],
  fields: [
    { name: "net", label: "Network", type: "select", value: "one", options: [
      { value: "one", label: "one switch" }, { value: "loop", label: "two switches, three cables" }, { value: "stp", label: "the same, with spanning tree" }] },
    { name: "from", label: "From", type: "select", value: "A", keep: true, options: people },
    { name: "to", label: "To", type: "select", value: "D", keep: true, options: [...people, { value: "all", label: "everyone" }] },
  ],
  actions: [
    { id: "send", label: "Send a frame", primary: true },
    { id: "age", label: "Wait five minutes" },
    { id: "reset", label: "Start again" },
  ],
  setup(p) {
    const s = fresh(p);
    const v = { lit: new Set(), got: new Set(), at: new Set() };
    const rec = new Recorder(() => draw(p, s, v));
    rec.snap(p.net === "one" ? "A switch that has just been turned on. It knows nobody. Send a frame." : p.net === "loop" ? "Somebody joined two switches with three cables, for safety. Send a frame to everyone and watch." : "The same three cables, but the switches have talked to each other and agreed to use only one. The other two wait in reserve.");
    return { state: s, frames: rec.frames };
  },
  act(id, s, p) {
    if (id === "age") {
      for (const n of Object.keys(s.tables)) s.tables[n] = {};
      const v = { lit: new Set(), got: new Set(), at: new Set() };
      const rec = new Recorder(() => draw(p, s, v));
      rec.snap("Nobody spoke for five minutes, so every entry has expired. The next frame is flooded again, and that is harmless.");
      return rec.frames;
    }
    return send(p, s);
  },
};
