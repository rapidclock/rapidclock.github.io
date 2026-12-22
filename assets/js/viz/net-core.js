// A small, real IPv4 network simulator for the Networking track's visuals.
//
// It models what each device actually does: hosts pick a route by longest
// prefix and ask ARP for the next hop's hardware address, switches learn and
// flood, routers lower the TTL, rewrite the frame, translate addresses,
// filter and complain with ICMP. A visual runs a packet through it and draws
// the events. No DOM, no imports: scripts/check_net.mjs tests it in Node.

/* Addresses ---------------------------------------------------------- */

export function ip2int(s) {
  const p = String(s).trim().split(".");
  if (p.length !== 4 || p.some((x) => !/^\d{1,3}$/.test(x) || Number(x) > 255)) return null;
  return p.reduce((a, x) => a * 256 + Number(x), 0);
}

export function int2ip(n) {
  return [24, 16, 8, 0].map((s) => Math.floor(n / 2 ** s) % 256).join(".");
}

export function network(ip, len) {
  const size = 2 ** (32 - len);
  return Math.floor(ip2int(ip) / size) * size;
}

export function inside(ip, net, len) {
  return network(ip, len) === network(net, len);
}

/* Longest-prefix match: the most specific route that contains the address. */
export function lookup(routes, dst) {
  let best = null;
  for (const r of routes) if (inside(dst, r.dst, r.len) && (!best || r.len > best.len)) best = r;
  return best;
}

/* The lab ------------------------------------------------------------ */

const mac = (tail) => `02:..:${tail}`;

/** The same office, providers and data centre as assets/labs/netlab.sh. */
export function lab() {
  const net = { nodes: {}, links: [], nat: [], log: [] };
  const host = (id, ip, len, gw, m) => {
    net.nodes[id] = { id, kind: "host", ifs: { eth0: { ip, len, mac: mac(m), mtu: 1500 } }, routes: [], arp: {}, listen: { icmp: true } };
    connected(net.nodes[id]);
    if (gw) net.nodes[id].routes.push({ dst: "0.0.0.0", len: 0, via: gw, dev: "eth0" });
  };
  const router = (id, ifs, routes) => {
    net.nodes[id] = { id, kind: "router", ifs: {}, routes: [], arp: {}, listen: { icmp: true }, drop: [] };
    for (const [name, [ip, len, m]] of Object.entries(ifs)) net.nodes[id].ifs[name] = { ip, len, mac: mac(m), mtu: 1500 };
    connected(net.nodes[id]);
    for (const [dst, len, via, dev] of routes) net.nodes[id].routes.push({ dst, len, via, dev });
  };
  const sw = (id) => (net.nodes[id] = { id, kind: "switch", table: {} });
  const link = (a, ai, b, bi) => net.links.push({ a, ai, b, bi });

  host("laptop", "192.168.10.20", 24, "192.168.10.1", "10:20");
  host("desk", "192.168.10.30", 24, "192.168.10.1", "10:30");
  host("files", "192.168.20.5", 24, "192.168.20.1", "20:05");
  host("web", "192.0.2.80", 24, "192.0.2.1", "02:80");
  host("dns", "192.0.2.53", 24, "192.0.2.1", "02:53");
  router("gw", { eth0: ["192.168.10.1", 24, "10:01"], eth1: ["192.168.20.1", 24, "20:01"], eth2: ["203.0.113.2", 29, "71:02"] }, [["0.0.0.0", 0, "203.0.113.1", "eth2"]]);
  router("isp1", { eth0: ["203.0.113.1", 29, "71:01"], eth1: ["198.51.100.1", 30, "51:01"] }, [["192.0.2.0", 24, "198.51.100.2", "eth1"]]);
  router("isp2", { eth0: ["198.51.100.2", 30, "51:02"], eth1: ["192.0.2.1", 24, "02:01"] }, [["203.0.113.0", 29, "198.51.100.1", "eth0"]]);
  net.nodes.gw.masquerade = "eth2";
  net.nodes.web.listen = { icmp: true, 80: true, 443: true };
  net.nodes.dns.listen = { icmp: true, 53: true };
  net.nodes.files.listen = { icmp: true, 22: true };
  sw("sw1");
  sw("sw3");
  link("laptop", "eth0", "sw1", "laptop");
  link("desk", "eth0", "sw1", "desk");
  link("gw", "eth0", "sw1", "gw");
  link("files", "eth0", "gw", "eth1");
  link("gw", "eth2", "isp1", "eth0");
  link("isp1", "eth1", "isp2", "eth0");
  link("isp2", "eth1", "sw3", "isp2");
  link("web", "eth0", "sw3", "web");
  link("dns", "eth0", "sw3", "dns");
  return net;
}

export function connected(node) {
  node.routes = node.routes.filter((r) => r.via);
  for (const [dev, i] of Object.entries(node.ifs)) node.routes.push({ dst: int2ip(network(i.ip, i.len)), len: i.len, via: null, dev });
}

/** Fill every ARP cache and switch table, as if the network had been busy. */
export function warm(net) {
  const eth = [];
  for (const n of Object.values(net.nodes)) for (const [dev, i] of Object.entries(n.ifs || {})) eth.push({ node: n, dev, i });
  for (const a of eth) for (const b of eth) if (a.node !== b.node && inside(b.i.ip, a.i.ip, a.i.len) && segment(net, a.node.id, a.dev) === segment(net, b.node.id, b.dev)) a.node.arp[b.i.ip] = b.i.mac;
  for (const s of Object.values(net.nodes).filter((n) => n.kind === "switch")) for (const l of net.links) {
    if (l.b === s.id) s.table[net.nodes[l.a].ifs[l.ai].mac] = l.bi;
    if (l.a === s.id) s.table[net.nodes[l.b].ifs[l.bi].mac] = l.ai;
  }
}

function peer(net, id, dev) {
  for (const l of net.links) {
    if (l.a === id && l.ai === dev) return { id: l.b, dev: l.bi };
    if (l.b === id && l.bi === dev) return { id: l.a, dev: l.ai };
  }
  return null;
}

// The name of the broadcast domain an interface is on: its switch, or its cable.
function segment(net, id, dev) {
  const p = peer(net, id, dev);
  if (!p) return null;
  return net.nodes[p.id].kind === "switch" ? p.id : [id, p.id].sort().join("-");
}

/* Running packets ---------------------------------------------------- */

const LIMIT = 400;
export const ALL = "ff:ff:ff";

/**
 * Send one packet and follow everything it causes. Returns the events, each
 * { node, to?, kind, text, pkt, look } where `pkt` is a copy of the packet as
 * it is at that moment and `to` is set when it crosses a cable.
 */
export function send(net, from, pkt) {
  const events = [];
  const queue = [];
  const note = (node, kind, text, p, extra = {}) => {
    if (events.length >= LIMIT) return;
    // The device's tables as they are now, so a visual can show them later.
    const n = net.nodes[node];
    events.push({ node, kind, text, pkt: p ? { ...p } : null, arp: { ...n.arp }, table: { ...n.table }, nat: net.nat.length, ...extra });
  };
  const ctx = { net, queue, note };
  output(ctx, net.nodes[from], { ttl: 64, size: 84, proto: "icmp", type: "echo request", ...pkt, src: pkt.src || firstIp(net.nodes[from]) });
  while (queue.length && events.length < LIMIT) queue.shift()();
  return events;
}

const firstIp = (n) => Object.values(n.ifs)[0].ip;
const mine = (n, ip) => Object.values(n.ifs || {}).some((i) => i.ip === ip);
const isIcmpError = (p) => p.proto === "icmp" && !/^echo/.test(p.type);

/* A host or router sends an IP packet: route, then ARP, then the cable. */
function output(ctx, node, p) {
  const r = lookup(node.routes, p.dst);
  if (!r) {
    ctx.note(node.id, "noroute", `${node.id} has no route that contains ${p.dst}. ${node.kind === "router" ? "The packet is dropped here" : "The program gets \"Network is unreachable\" at once, and nothing is sent"}.`, p, { look: "route" });
    if (node.kind === "router") icmpError(ctx, node, p, "network unreachable");
    return;
  }
  const next = r.via || p.dst;
  const out = node.ifs[r.dev];
  ctx.note(node.id, "route", r.via
    ? `${node.id} looks up ${p.dst}. Best match: ${r.dst}/${r.len}, so hand it to the router ${r.via} through ${r.dev}.`
    : `${node.id} looks up ${p.dst}. It is inside ${r.dst}/${r.len}, its own network on ${r.dev}, so it can deliver it directly.`, p, { look: "route", route: r });
  if (p.size > out.mtu) {
    if (node.kind === "router") {
      ctx.note(node.id, "toobig", `The packet is ${p.size} bytes and ${r.dev} carries at most ${out.mtu}. It is marked "don't fragment", so ${node.id} drops it.`, p, { look: "mtu" });
      icmpError(ctx, node, p, `too big, use ${out.mtu}`);
    }
    return;
  }
  if (node.masquerade === r.dev && /^192\.168\./.test(p.src)) {
    const old = p.src;
    ctx.net.nat.push({ inside: old, dst: p.dst, id: p.id, port: p.sport });
    p = { ...p, src: out.ip };
    ctx.note(node.id, "nat", `${node.id} rewrites the source address from ${old} to its own public address ${out.ip}, and remembers that it did.`, p, { look: "nat" });
  }
  const known = node.arp[next];
  if (known) return transmit(ctx, node, r.dev, { ...p, smac: out.mac, dmac: known });
  resolve(ctx, node, r.dev, next, (m) => {
    if (m) transmit(ctx, node, r.dev, { ...p, smac: out.mac, dmac: m });
    else {
      ctx.note(node.id, "noarp", `Nobody answered for ${next}. ${node.id} gives up on the packet: "Destination Host Unreachable".`, p, { look: "arp" });
      if (node.kind === "router") icmpError(ctx, node, p, "host unreachable");
    }
  });
}

/* ARP: ask everyone on the segment who has an address. */
function resolve(ctx, node, dev, ip, done) {
  const i = node.ifs[dev];
  const ask = { arp: "request", proto: "arp", src: i.ip, dst: ip, smac: i.mac, dmac: ALL };
  ctx.note(node.id, "arp", `${node.id} does not know the hardware address of ${ip}, so it asks everyone on this network: "who has ${ip}?"`, ask, { look: "arp" });
  let answered = false;
  ctx.queue.push(() => transmit(ctx, node, dev, ask));
  node.waiting = { ip, got: (m) => {
    if (answered) return;
    answered = true;
    node.arp[ip] = m;
    node.waiting = null;
    ctx.note(node.id, "learned", `${node.id} writes ${ip} is at ${m} in its ARP cache. Now it can send the packet that was waiting.`, null, { look: "arp" });
    done(m);
  } };
  // Give up once every frame this question caused has been dealt with.
  const check = () => {
    if (answered) return;
    if (ctx.queue.length) ctx.queue.push(check);
    else {
      node.waiting = null;
      done(null);
    }
    if (ctx.queue.length && ctx.queue.every((f) => f === check)) {
      ctx.queue.length = 0;
      node.waiting = null;
      answered = true;
      done(null);
    }
  };
  ctx.queue.push(check);
}

/* Put a frame on the cable at one interface. */
function transmit(ctx, node, dev, f) {
  const p = peer(ctx.net, node.id, dev);
  if (!p) return ctx.note(node.id, "drop", `Nothing is plugged into ${dev}.`, f);
  ctx.note(node.id, "wire", f.arp
    ? `The ${f.arp} crosses the cable from ${node.id} to ${p.id}.`
    : `The frame crosses the cable from ${node.id} to ${p.id}, addressed to hardware address ${f.dmac}.`, f, { to: p.id });
  ctx.queue.push(() => receive(ctx, ctx.net.nodes[p.id], p.dev, f));
}

function receive(ctx, node, dev, f) {
  if (node.kind === "switch") return bridge(ctx, node, dev, f);
  const i = node.ifs[dev];
  if (f.dmac !== i.mac && f.dmac !== ALL) return ctx.note(node.id, "ignore", `${node.id} sees a frame for ${f.dmac}. That is not its address, so its network card ignores it.`, f);
  if (f.arp) return arpIn(ctx, node, dev, f);
  const p = { ...f };
  delete p.smac;
  delete p.dmac;
  if (mine(node, p.dst)) {
    const n = node.masquerade && ctx.net.nat.find((x) => x.dst === (p.about || p.src) && x.id === p.id);
    if (n && !/^192\.168\./.test(p.src)) {
      const q = { ...p, dst: n.inside };
      ctx.note(node.id, "nat", `${node.id} finds this conversation in its translation table and changes the destination from ${p.dst} back to ${n.inside}.`, q, { look: "nat" });
      return forward(ctx, node, q);
    }
    return deliver(ctx, node, p);
  }
  if (node.kind === "host") return ctx.note(node.id, "drop", `${node.id} is not ${p.dst} and does not forward packets for others. Dropped.`, p);
  forward(ctx, node, p);
}

function arpIn(ctx, node, dev, f) {
  const i = node.ifs[dev];
  if (f.arp === "reply") {
    if (node.waiting?.ip === f.src) node.waiting.got(f.smac);
    return;
  }
  if (f.dst !== i.ip) return ctx.note(node.id, "ignore", `${node.id} hears the question. It is ${i.ip}, not ${f.dst}, so it stays quiet.`, f);
  node.arp[f.src] = f.smac;
  const reply = { arp: "reply", proto: "arp", src: i.ip, dst: f.src, smac: i.mac, dmac: f.smac };
  ctx.note(node.id, "arp", `${node.id} is ${i.ip}. It answers ${f.src} directly: "${i.ip} is at ${i.mac}". It also notes the asker's address for later.`, reply, { look: "arp" });
  transmit(ctx, node, dev, reply);
}

function bridge(ctx, sw, port, f) {
  const fresh = sw.table[f.smac] !== port;
  sw.table[f.smac] = port;
  const out = f.dmac === ALL ? null : sw.table[f.dmac];
  const learned = fresh ? `${sw.id} learns that ${f.smac} is on port ${port}. ` : "";
  if (out === port) return ctx.note(sw.id, "drop", `${learned}The destination is on the same port, so there is nothing to do.`, f, { look: "table" });
  if (out) {
    ctx.note(sw.id, "switch", `${learned}It has ${f.dmac} in its table on port ${out}, so the frame goes out there and nowhere else.`, f, { look: "table" });
    return transmit(ctx, sw, out, f);
  }
  ctx.note(sw.id, "flood", `${learned}${f.dmac === ALL ? "This frame is for everyone" : `It has never seen ${f.dmac}`}, so it copies the frame to every other port.`, f, { look: "table" });
  for (const l of ctx.net.links) {
    const p = l.a === sw.id ? l.ai : l.b === sw.id ? l.bi : null;
    if (p && p !== port) transmit(ctx, sw, p, f);
  }
}

function forward(ctx, node, p) {
  if (p.ttl <= 1) {
    ctx.note(node.id, "ttl", `${node.id} lowers the TTL from ${p.ttl} to 0. The packet has used up its hops, so it is thrown away.`, { ...p, ttl: 0 }, { look: "ttl" });
    return icmpError(ctx, node, p, "time exceeded");
  }
  const q = { ...p, ttl: p.ttl - 1 };
  const rule = (node.drop || []).find((d) => (!d.dst || d.dst === p.dst) && (!d.dport || d.dport === p.dport) && (!d.proto || d.proto === p.proto));
  if (rule) {
    ctx.note(node.id, "filtered", rule.reject ? `A firewall rule on ${node.id} refuses this packet and says so.` : `A firewall rule on ${node.id} matches. The packet is dropped and nobody is told.`, q, { look: "filter" });
    if (rule.reject) icmpError(ctx, node, p, "administratively prohibited");
    return;
  }
  ctx.note(node.id, "forward", `${node.id} is a router and the packet is not for it. It takes off the old frame, lowers the TTL to ${q.ttl}, and looks for the next hop.`, q, { look: "ttl" });
  output(ctx, node, q);
}

/* Routers report trouble to the sender, but never about another error. */
function icmpError(ctx, node, p, type) {
  if (isIcmpError(p)) return;
  if (node.mute) return ctx.note(node.id, "mute", `${node.id} should report this to ${p.src}, but it is configured to stay silent. The sender will never know why.`, p);
  const back = lookup(node.routes, p.src);
  const src = back ? node.ifs[back.dev].ip : firstIp(node);
  const e = { proto: "icmp", type, src, dst: p.src, ttl: 64, size: 112, id: p.id, about: p.dst };
  ctx.note(node.id, "icmp", `${node.id} writes an ICMP message to ${p.src}: "${type}".`, e);
  ctx.queue.push(() => output(ctx, node, e));
}

function deliver(ctx, node, p) {
  if (isIcmpError(p)) return ctx.note(node.id, "done", `${node.id} receives "${p.type}" from ${p.src}. That tells it what went wrong, and where.`, p, { end: true });
  if (p.type === "echo reply" || p.type === "syn-ack" || p.type === "rst") {
    const what = { "echo reply": "The reply is back. The round trip is complete", "syn-ack": "The other side agreed to talk. The connection can start", rst: "The machine is there, but it refused: \"Connection refused\"" }[p.type];
    return ctx.note(node.id, "done", `${what}.`, p, { end: true });
  }
  const back = { proto: p.proto, src: p.dst, dst: p.src, ttl: 64, size: p.size, id: p.id, sport: p.dport, dport: p.sport };
  if (p.proto === "icmp") back.type = "echo reply";
  else back.type = node.listen[p.dport] ? "syn-ack" : "rst";
  if (p.proto === "tcp") back.size = 60;
  const why = p.proto === "icmp" ? "It answers with an echo reply" : node.listen[p.dport] ? `A program is listening on port ${p.dport}, so it agrees` : `Nothing listens on port ${p.dport}, so it refuses`;
  ctx.note(node.id, "deliver", `The packet has reached ${node.id}: ${p.dst} is its own address. ${why}, sent to ${p.src}.`, p);
  ctx.queue.push(() => output(ctx, node, back));
}

/* Faults ------------------------------------------------------------- */

export const FAULTS = {
  none: { label: "Nothing is broken", apply: () => {} },
  mask: { label: "Laptop has the wrong prefix (/16)", apply: (n) => { n.nodes.laptop.ifs.eth0.len = 16; const r = n.nodes.laptop.routes; n.nodes.laptop.routes = r; connected(n.nodes.laptop); n.nodes.laptop.arp = {}; } },
  gateway: { label: "Laptop has the wrong gateway", apply: (n) => { n.nodes.laptop.routes.find((r) => r.via).via = "192.168.10.254"; } },
  nogateway: { label: "Laptop has no gateway", apply: (n) => { n.nodes.laptop.routes = n.nodes.laptop.routes.filter((r) => !r.via); } },
  arp: { label: "Laptop has a stale ARP entry", apply: (n) => { n.nodes.laptop.arp["192.168.10.1"] = mac("10:99"); } },
  firewall: { label: "Router drops the traffic silently", apply: (n) => { n.nodes.gw.drop.push({ dst: "192.0.2.80" }); } },
  nat: { label: "Router forgot to translate addresses", apply: (n) => { n.nodes.gw.masquerade = null; } },
  back: { label: "The return route is missing", apply: (n) => { n.nodes.isp2.routes = n.nodes.isp2.routes.filter((r) => r.len !== 29); } },
  loop: { label: "A routing loop", apply: (n) => { n.nodes.isp2.routes.push({ dst: "192.0.2.80", len: 32, via: "198.51.100.1", dev: "eth0" }); } },
  mtu: { label: "One link carries smaller packets", apply: (n) => { n.nodes.isp1.ifs.eth1.mtu = 1400; } },
  blackhole: { label: "Smaller link, and ICMP is blocked", apply: (n) => { n.nodes.isp1.ifs.eth1.mtu = 1400; n.nodes.isp1.mute = true; } },
};
