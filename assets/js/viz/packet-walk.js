// A packet's journey across the lab network, one device at a time.
// The simulator in net-core.js decides what happens; this module draws it:
// the map on top, the packet's own headers below, and what the device at
// work is looking at.
import { Recorder, trimLine } from "./engine.js";
import { lab, warm, send, lookup, FAULTS, ALL } from "./net-core.js";

const W = 840;
const H = 470;
const AT = {
  laptop: [66, 60], desk: [66, 150], sw1: [174, 105], gw: [280, 105], files: [280, 215],
  isp1: [408, 105], isp2: [532, 105], sw3: [646, 105], web: [768, 60], dns: [768, 150],
};
const SUB = { laptop: "192.168.10.20", desk: "192.168.10.30", files: "192.168.20.5", web: "192.0.2.80", dns: "192.0.2.53" };
const NAME = { sw1: "switch", sw3: "switch", gw: "router", isp1: "router", isp2: "router" };

const TARGETS = {
  web: "192.0.2.80",
  desk: "192.168.10.30",
  files: "192.168.20.5",
  nobody: "192.168.20.9",
};

function drawMap(net, ev, trail) {
  const prims = [
    { k: "box", id: "office", x: 18, y: 22, w: 316, h: 232, label: "office", variant: "outline" },
    { k: "box", id: "inet", x: 366, y: 60, w: 208, h: 90, label: "internet providers", variant: "outline" },
    { k: "box", id: "dc", x: 606, y: 22, w: 218, h: 172, label: "data centre", variant: "outline" },
  ];
  for (const l of net.links) {
    const [x1, y1] = AT[l.a];
    const [x2, y2] = AT[l.b];
    const on = ev?.to && ((ev.node === l.a && ev.to === l.b) || (ev.node === l.b && ev.to === l.a));
    const used = trail.has([l.a, l.b].sort().join());
    prims.push({ k: "edge", id: `l-${l.a}-${l.b}`, ...trimLine(x1, y1, x2, y2, 24, 24), state: on ? "active" : used ? "path" : undefined });
  }
  for (const [id, [x, y]] of Object.entries(AT)) {
    const here = ev && ev.node === id;
    const kind = net.nodes[id].kind;
    const bad = here && ["drop", "filtered", "ttl", "toobig", "noroute", "noarp", "mute"].includes(ev.kind);
    prims.push({
      k: "node", id, x, y, label: id, shape: kind === "host" ? "rect" : kind === "router" ? "circle" : "rect",
      r: 27, w: kind === "switch" ? 46 : 62, h: kind === "switch" ? 30 : 34, sub: SUB[id] || NAME[id],
      state: bad ? "warn" : here && ev.kind === "done" ? "done" : here ? "active" : undefined,
    });
  }
  return prims;
}

function field(id, x, y, w, name, value, changed) {
  return [
    { k: "box", id: `${id}-b`, x, y, w, h: 42, state: changed ? "active" : undefined, variant: changed ? undefined : "outline" },
    { k: "text", id: `${id}-n`, x: x + 8, y: y + 12, text: name, anchor: "start", size: 11, variant: "muted" },
    { k: "text", id: `${id}-v`, x: x + 8, y: y + 29, text: value, anchor: "start", size: 13.5, variant: "mono" },
  ];
}

function drawPacket(p, prev) {
  const y = 296;
  const out = [{ k: "text", id: "p-title", x: 18, y: y - 16, text: p ? "The packet right now" : "", anchor: "start", size: 14, variant: "title" }];
  if (!p) return out;
  const diff = (k) => prev && prev.proto === p.proto && prev.type === p.type && prev[k] !== p[k];
  const ether = p.smac || p.arp;
  out.push(
    ...field("smac", 18, y, 108, "from hardware", ether ? p.smac : "none yet", ether && diff("smac")),
    ...field("dmac", 132, y, 108, "to hardware", ether ? (p.dmac === ALL ? "everyone" : p.dmac) : "none yet", ether && diff("dmac")),
  );
  if (p.arp) out.push(...field("arp", 256, y, 330, `ARP ${p.arp}`, p.arp === "request" ? `who has ${p.dst}?` : `${p.src} is at ${p.smac}`, false));
  else {
    out.push(
      ...field("src", 256, y, 128, "from IP", p.src, diff("src")),
      ...field("dst", 390, y, 128, "to IP", p.dst, diff("dst")),
      ...field("ttl", 524, y, 46, "TTL", String(p.ttl), diff("ttl")),
      ...field("in", 582, y, 242, `carries ${p.proto.toUpperCase()}`, p.dport ? `${p.type}, port ${p.sport} to ${p.dport}` : p.type, false),
    );
  }
  out.push({ k: "text", id: "p-eth", x: 18, y: y + 57, text: "frame: replaced on every cable", anchor: "start", size: 12, variant: "muted" });
  if (!p.arp) out.push({ k: "text", id: "p-ip", x: 256, y: y + 57, text: "packet: travels end to end", anchor: "start", size: 12, variant: "muted" });
  return out;
}

function drawLook(net, ev) {
  const n = net.nodes[ev.node];
  const y = 392;
  let title = "";
  let rows = [];
  if (ev.look === "route" && n.routes) {
    title = `${n.id}'s routing table`;
    const hit = ev.kind === "noroute" ? null : lookup(n.routes, ev.pkt.dst);
    rows = [...n.routes].sort((a, b) => b.len - a.len).map((r) => [`${r.len ? `${r.dst}/${r.len}` : "default"} ${r.via ? `via ${r.via}` : "directly"} on ${r.dev}`, r === hit]);
  } else if (ev.look === "arp") {
    title = `${n.id}'s ARP cache`;
    rows = Object.entries(ev.arp || {}).map(([ip, m]) => [`${ip} is at ${m}`, ip === (ev.pkt?.dst ?? "")]);
    if (!rows.length) rows = [["empty", false]];
  } else if (ev.look === "table") {
    title = `${n.id}'s address table`;
    rows = Object.entries(ev.table || {}).map(([m, port]) => [`${m} on port ${port}`, m === ev.pkt?.dmac]);
  } else if (ev.look === "nat") {
    title = "gw's translation table";
    rows = net.nat.map((x) => [`${x.inside} to ${x.dst}: shown outside as 203.0.113.2`, true]);
  }
  const out = [{ k: "text", id: "look-t", x: 18, y: y - 8, text: title, anchor: "start", size: 14, variant: "title" }];
  rows.slice(0, 6).forEach(([t, hit], i) => out.push({ k: "text", id: `look-${i}`, x: 18 + (i % 2) * 408, y: y + 16 + Math.floor(i / 2) * 22, text: t, anchor: "start", size: 13.5, variant: "mono", state: hit ? "active" : undefined }));
  return out;
}

function run(params) {
  const net = lab();
  if (params.caches === "warm") warm(net);
  FAULTS[params.fault]?.apply(net);
  const pkt = { dst: TARGETS[params.to] || TARGETS.web, id: 7 };
  if (params.what === "big") pkt.size = 1500;
  if (params.what === "tcp") Object.assign(pkt, { proto: "tcp", type: "syn", dport: 443, sport: 50000, size: 60 });
  if (params.what === "tcp25") Object.assign(pkt, { proto: "tcp", type: "syn", dport: 25, sport: 50000, size: 60 });
  if (params.what === "ttl") pkt.ttl = Math.round(Number(params.ttl)) || 1;

  return { net, events: send(net, "laptop", pkt) };
}

const PLAIN = { wire: "Crossing a cable", route: "Choosing a route", arp: "Finding a hardware address", learned: "Learned", switch: "Switching", flood: "Flooding", forward: "Routing", nat: "Translating", deliver: "Arrived", done: "Finished", ignore: "Not for me", drop: "Dropped", filtered: "Filtered", ttl: "Out of hops", toobig: "Too big", icmp: "Reporting an error", noroute: "No route", noarp: "No answer", mute: "Silent drop" };

export default {
  title: "A packet's journey",
  size: [W, H],
  layout: "wide",
  legend: [["active", "at work, or just changed"], ["path", "already crossed"], ["done", "finished"], ["warn", "the packet stops here"]],
  fields: [
    { name: "to", label: "Laptop sends to", type: "select", value: "web", options: [
      { value: "web", label: "web, far away" }, { value: "desk", label: "desk, same network" },
      { value: "files", label: "files, next network" }, { value: "nobody", label: "192.168.20.9, nobody" }] },
    { name: "what", label: "What", type: "select", value: "ping", options: [
      { value: "ping", label: "a ping" }, { value: "big", label: "a full-size ping (1500 bytes)" },
      { value: "tcp", label: "a TCP connection to port 443" }, { value: "tcp25", label: "a TCP connection to port 25" },
      { value: "ttl", label: "a ping with a small TTL" }] },
    { name: "ttl", label: "TTL", type: "range", min: 1, max: 5, value: 2, when: { what: "ttl" } },
    { name: "caches", label: "Tables", type: "select", value: "warm", options: [
      { value: "warm", label: "already filled" }, { value: "cold", label: "empty, first contact" }] },
    { name: "fault", label: "Fault", type: "select", value: "none", options: Object.entries(FAULTS).map(([value, f]) => ({ value, label: f.label })) },
  ],
  runLabel: "Send",
  setup(params) {
    const { net, events } = run(params);
    const trail = new Set();
    let ev = null;
    let prev = null;
    let shown = null;
    const rec = new Recorder(() => [...drawMap(net, ev, trail), ...token(ev), ...drawPacket(shown, prev), ...(ev ? drawLook(net, ev) : [])]);
    // The loop in a routing loop repeats itself; show the first turns and the end.
    const short = events.length > 70 ? [...events.slice(0, 40), null, ...events.slice(-14)] : events;
    for (const e of short) {
      if (!e) {
        rec.snap(`This goes on, ${events.length - 54} more steps of the same, with the TTL one lower each time.`, { panels: [{ label: "Doing", value: "Going round" }] });
        continue;
      }
      ev = e;
      if (e.pkt) {
        prev = shown;
        shown = e.pkt;
      }
      rec.snap(e.text, { panels: [{ label: "Doing", value: PLAIN[e.kind] || e.kind, state: ["drop", "filtered", "ttl", "toobig", "noroute", "noarp", "mute"].includes(e.kind) ? "warn" : undefined }] });
      if (e.to) trail.add([e.node, e.to].sort().join());
    }
    const last = events[events.length - 1];
    if (!["done", "noroute", "noarp"].includes(last.kind)) rec.snap("Nothing more happens. The laptop hears nothing at all, waits, and reports a timeout.", { panels: [{ label: "Doing", value: "Silence", state: "warn" }] });
    return { state: {}, frames: rec.frames };
  },
};

function token(ev) {
  if (!ev?.pkt) return [];
  const [x1, y1] = AT[ev.node];
  const [x2, y2] = ev.to ? AT[ev.to] : [x1, y1];
  const mx = ev.to ? (x1 + x2) / 2 : x1;
  const my = ev.to ? (y1 + y2) / 2 : y1 - 34;
  const label = ev.pkt.arp ? "ARP" : ev.pkt.proto === "tcp" ? "TCP" : /^echo/.test(ev.pkt.type) ? "ping" : "ICMP";
  return [{ k: "node", id: "token", shape: "rect", x: mx, y: my, w: 44, h: 20, label, state: "compare" }];
}
