// Real packets, byte by byte. Each one was captured in the lab with
// `tcpdump -xx`. The module parses the bytes itself, layer by layer, and
// shows which bytes make up each field and what the value means.
import { Recorder } from "./engine.js";

const PACKETS = {
  arp: { label: "ARP question", hex: "ffffffffffff 020000001020 0806 0001 0800 06 04 0001 020000001020 c0a80a14 000000000000 c0a80a1e" },
  icmp: { label: "ping request", hex: "020000001001 020000001020 0800 4500 0054 bcbf 4000 4001 f0dc c0a80a14 c0000250 0800 1a34 0d8b 0001 94f52a6b00000000 4a0c080000000000 1011121314151617 18191a1b1c1d1e1f 2021222324252627 28292a2b2c2d2e2f 3031323334353637" },
  tcp: { label: "TCP, first packet of a connection", hex: "020000001001 020000001020 0800 4500 003c 2ef6 4000 4006 7eb9 c0a80a14 c0000250 b9e8 0050 e5b5ecf0 00000000 a002 faf0 8d3b 0000 0204 05b4 0402 080a 0674 af19 0000 0000 01 03 0307" },
  dns: { label: "DNS question over UDP", hex: "020000001001 020000001020 0800 4500 0057 bac2 0000 4011 2a6e c0a80a14 c0a80a01 d364 0035 0043 95ba 6fb0 0120 0001 0000 0000 0001 03776562 06686172626f72 076578616d706c65 00 0001 0001 000029 04d0 00000000 000c 000a 0008 46e9f08f1fd6dea9" },
  ndp: { label: "IPv6 neighbour question", hex: "3333ff000001 020000001020 86dd 60000000 0020 3a ff 20010db8001000000000000000000020 ff0200000000000000000001ff000001 87 00 0bcb 00000000 20010db8001000000000000000000001 01 01 020000001020" },
  ping6: { label: "ping request over IPv6", hex: "020000001001 020000001020 86dd 6005b571 0040 3a 40 20010db8001000000000000000000020 20010db8008000000000000000000080 8000 a07c 0ddf 0001 a5f52a6b00000000 e352020000000000 1011121314151617 18191a1b1c1d1e1f 2021222324252627 28292a2b2c2d2e2f 3031323334353637" },
};

const mac = (b) => b.map((x) => x.toString(16).padStart(2, "0")).join(":");
const v4 = (b) => b.join(".");
const num = (b) => b.reduce((a, x) => a * 256 + x, 0);
function v6(b) {
  const g = [];
  for (let i = 0; i < 16; i += 2) g.push(num(b.slice(i, i + 2)).toString(16));
  const runs = [...g.join(":").matchAll(/(^|:)0(:0)+(:|$)/g)].sort((a, c) => c[0].length - a[0].length);
  return runs.length ? g.join(":").replace(runs[0][0], "::") : g.join(":");
}
const hex = (b) => `0x${b.map((x) => x.toString(16).padStart(2, "0")).join("")}`;

/** Walk the headers. Returns [{ layer, name, at, len, value, note }]. */
export function dissect(bytes) {
  const out = [];
  let at = 0;
  let layer = "";
  const take = (name, len, show, note) => {
    const b = bytes.slice(at, at + len);
    out.push({ layer, name, at, len, value: typeof show === "function" ? show(b) : show, note: typeof note === "function" ? note(b) : note });
    at += len;
    return b;
  };
  layer = "Ethernet";
  take("destination", 6, mac, (b) => (b.every((x) => x === 255) ? "All ones means everyone on this network. Every machine that sees the frame must look at it." : b[0] === 0x33 ? "33:33 means an IPv6 multicast group: only machines that joined the group listen." : "The hardware address of the next device on this cable. When the final destination is in another network, that is the router."));
  take("source", 6, mac, "The hardware address of the card that put the frame on the cable. Switches learn from this field.");
  const type = num(take("type", 2, hex, (b) => ({ 0x0800: "0800 says the next bytes are an IPv4 packet.", 0x0806: "0806 says the next bytes are an ARP message.", 0x86dd: "86dd says the next bytes are an IPv6 packet." })[num(b)]));
  if (type === 0x0806) {
    layer = "ARP";
    take("hardware type", 2, (b) => String(num(b)), "1 is Ethernet.");
    take("protocol type", 2, hex, "0800: the addresses being asked about are IPv4.");
    take("address sizes", 2, (b) => b.join(" and "), "A hardware address is 6 bytes long, an IPv4 address 4.");
    take("operation", 2, (b) => String(num(b)), "1 is a question, \"who has this address?\". 2 is an answer.");
    take("sender hardware", 6, mac, "Who is asking. Everyone who hears this can note it down.");
    take("sender IP", 4, v4, "The asker's own IP address.");
    take("target hardware", 6, mac, "The answer goes here. In a question it is all zeros: this is the blank to fill in.");
    take("target IP", 4, v4, "The address being asked about.");
    return out;
  }
  let proto;
  if (type === 0x0800) {
    layer = "IPv4";
    take("version, length", 1, hex, "The 4 is the IP version. The 5 is the header length in 4-byte words: 5 × 4 = 20 bytes.");
    take("traffic class", 1, hex, "Lets a sender mark urgent traffic. Zero means ordinary.");
    take("total length", 2, (b) => String(num(b)), (b) => `The whole packet, header included, is ${num(b)} bytes.`);
    take("identification", 2, hex, "If the packet has to be split, every fragment carries this same number.");
    take("flags, offset", 2, hex, (b) => (b[0] & 0x40 ? "The 4 is the \"don't fragment\" bit: drop me rather than split me, and tell the sender." : "No flags are set, so a router may split this packet if it must."));
    take("TTL", 1, (b) => String(num(b)), "Each router subtracts one. At zero the packet is thrown away, so nothing can circle for ever.");
    proto = num(take("protocol", 1, (b) => String(num(b)), (b) => ({ 1: "1 is ICMP.", 6: "6 is TCP.", 17: "17 is UDP." })[num(b)]));
    take("header checksum", 2, hex, "A sum over these 20 bytes. Every router changes the TTL, so every router has to update it.");
    take("source", 4, v4, "Where the packet came from. This stays the same for the whole journey, unless a NAT router rewrites it.");
    take("destination", 4, v4, "Where the packet is going. Routers read this field to decide where to send it.");
  } else {
    layer = "IPv6";
    take("version, class, flow", 4, hex, "The 6 is the IP version. The rest marks the traffic class and the flow that the packet belongs to.");
    take("payload length", 2, (b) => String(num(b)), "Bytes after this header. The header itself is always 40, so it is not counted.");
    proto = num(take("next header", 1, (b) => String(num(b)), "What follows. 58 is ICMPv6."));
    take("hop limit", 1, (b) => String(num(b)), (b) => (num(b) === 255 ? "255 proves the sender is on this very network: any router would have lowered it." : "The same as IPv4's TTL, with an honest name."));
    take("source", 16, v6, "Where the packet came from.");
    take("destination", 16, v6, (b) => (b[0] === 0xff ? "A multicast group whose last digits match the address being looked up, so almost nobody else is disturbed." : "Where the packet is going."));
  }
  if (proto === 1 || proto === 58) {
    layer = proto === 1 ? "ICMP" : "ICMPv6";
    const t = num(take("type", 1, (b) => String(num(b)), (b) => ({ 8: "8 is an echo request. A reply has type 0.", 128: "128 is an echo request in ICMPv6. A reply has type 129.", 135: "135 is a neighbour solicitation: the IPv6 version of an ARP question." })[num(b)]));
    take("code", 1, (b) => String(num(b)), "A finer reason within the type. Zero here.");
    take("checksum", 2, hex, "Detects bytes damaged on the way.");
    if (t === 135) {
      take("reserved", 4, hex, "Unused.");
      take("target", 16, v6, "\"Who has this address?\"");
      take("option", 2, hex, "Type 1, length 1 unit of 8 bytes: my own hardware address follows, so you can answer.");
      take("my hardware address", 6, mac, "The asker's hardware address.");
    } else {
      take("identifier", 2, (b) => String(num(b)), "Which ping program this belongs to, so two pings running at once do not mix up their replies.");
      take("sequence", 2, (b) => String(num(b)), "The number ping prints as icmp_seq.");
      take("data", bytes.length - at, `${bytes.length - at} bytes`, "Filler. The first 16 bytes hold the time of sending, which is how ping works out the round trip. The rest just counts up.");
    }
  } else if (proto === 6) {
    layer = "TCP";
    take("source port", 2, (b) => String(num(b)), "Chosen at random by the laptop's operating system for this one connection.");
    take("destination port", 2, (b) => String(num(b)), "80 is where web servers listen for HTTP.");
    take("sequence number", 4, (b) => String(num(b)), "Where my numbering of bytes starts. It is random, so that a stranger cannot guess it.");
    take("acknowledgement", 4, (b) => String(num(b)), "The next byte I expect from you. Zero: I have not heard from you yet.");
    take("header length", 1, hex, "The a is 10 words of 4 bytes: a 40-byte header, 20 of them options.");
    take("flags", 1, hex, "02 is SYN on its own: \"let us start a conversation\".");
    take("window", 2, (b) => String(num(b)), "How many bytes you may send me before you must wait for an acknowledgement.");
    take("checksum", 2, hex, "Covers the header, the data and the IP addresses. Here the network card had not filled it in yet when the capture was made.");
    take("urgent pointer", 2, (b) => String(num(b)), "A leftover from 1981. Practically never used.");
    take("option: MSS", 4, (b) => String(num(b.slice(2))), "The largest piece of data to put in one packet: 1500 − 20 − 20 = 1460.");
    take("option: SACK", 2, "permitted", "I can tell you exactly which pieces arrived when some went missing.");
    take("option: timestamps", 10, (b) => String(num(b.slice(2, 6))), "A clock reading that you echo back, so I can measure the round trip on every packet.");
    take("padding", 1, "none", "Lines up the next option.");
    take("option: window scale", 3, (b) => String(b[2]), "Multiply my window values by 2 to the power 7, or 128. Without this no window could pass 64 KB.");
  } else if (proto === 17) {
    layer = "UDP";
    take("source port", 2, (b) => String(num(b)), "Chosen at random. The answer comes back to this number.");
    take("destination port", 2, (b) => String(num(b)), "53 is DNS.");
    take("length", 2, (b) => String(num(b)), "UDP header plus data. That is all UDP adds: 8 bytes.");
    take("checksum", 2, hex, "Detects damage. The network card fills in the real value later, after this capture was made.");
    layer = "DNS";
    take("identifier", 2, hex, "A random number. The answer must carry the same one.");
    take("flags", 2, hex, "0120: a question, and \"please do the whole search for me\".");
    take("counts", 8, (b) => [0, 2, 4, 6].map((i) => num(b.slice(i, i + 2))).join(", "), "1 question, 0 answers, 0 authorities, 1 extra record.");
    take("name", 20, (b) => { const w = []; for (let i = 0; b[i]; i += b[i] + 1) w.push(String.fromCharCode(...b.slice(i + 1, i + 1 + b[i]))); return `${w.join(".")}.`; }, "Each part is written as its length followed by its letters: 3 web, 6 harbor, 7 example, then 0 for the end.");
    take("type", 2, (b) => String(num(b)), "1 asks for an A record: an IPv4 address.");
    take("class", 2, (b) => String(num(b)), "1 is the internet. It is never anything else in practice.");
    take("EDNS record", bytes.length - at, `${bytes.length - at} bytes`, "\"I can take answers of up to 1232 bytes over UDP.\"");
  }
  return out;
}

export const parseHex = (s) => (s.replace(/\s+/g, "").match(/../g) || []).map((x) => parseInt(x, 16));
export const SAMPLES = PACKETS;

const W = 760;
const CW = 40;
const RH = 25;
const TONE = { Ethernet: "new", ARP: "path", IPv4: "path", IPv6: "path", ICMP: "done", ICMPv6: "done", TCP: "done", UDP: "done", DNS: "compare" };

function draw(bytes, fields, i) {
  const f = fields[i];
  const prims = [];
  const layerOf = (k) => fields.find((x) => k >= x.at && k < x.at + x.len);
  const rows = Math.ceil(bytes.length / 16);
  prims.push({ k: "text", id: "h1", x: 56, y: 16, text: "The bytes on the wire", anchor: "start", size: 13, variant: "title" });
  for (let r = 0; r < rows; r++) prims.push({ k: "text", id: `off${r}`, x: 44, y: 40 + r * RH, text: String(r * 16), anchor: "end", size: 11, variant: "muted" });
  bytes.forEach((b, k) => {
    const x = 56 + (k % 16) * CW;
    const y = 40 + Math.floor(k / 16) * RH;
    const on = f && k >= f.at && k < f.at + f.len;
    const own = layerOf(k);
    prims.push({ k: "box", id: `b${k}`, x, y: y - 11, w: CW - 4, h: 22, state: on ? "active" : own && f && own.layer === f.layer ? TONE[own.layer] : undefined, variant: on || (own && f && own.layer === f.layer) ? undefined : "outline" });
    prims.push({ k: "text", id: `t${k}`, x: x + (CW - 4) / 2, y: y + 1, text: b.toString(16).padStart(2, "0"), size: 13, variant: "mono" });
  });
  const top = 40 + 7 * RH + 14;
  const layers = [...new Set(fields.map((x) => x.layer))];
  let x = 56;
  layers.forEach((l) => {
    const size = fields.filter((q) => q.layer === l).reduce((a, q) => a + q.len, 0);
    const w = 636 / layers.length - 6;
    prims.push({ k: "node", id: `lay-${l}`, shape: "rect", x: x + w / 2, y: top + 12, w, h: 28, label: `${l}: ${size} bytes`, state: f && f.layer === l ? TONE[l] : undefined });
    x += w + 6;
  });
  if (f) {
    prims.push({ k: "text", id: "fname", x: 56, y: top + 52, text: `${f.layer} ${f.name}`, anchor: "start", size: 16, variant: "title" });
    prims.push({ k: "text", id: "fval", x: 56, y: top + 78, text: f.value, anchor: "start", size: 18, variant: "mono", state: "active" });
  }
  return prims;
}

function frames(state) {
  const rec = new Recorder(() => draw(state.bytes, state.fields, state.i));
  for (state.i = 0; state.i < state.fields.length; state.i++) {
    const f = state.fields[state.i];
    rec.snap(f.note, { panels: [{ label: "Bytes", value: f.len === 1 ? `${f.at}` : `${f.at} to ${f.at + f.len - 1}` }] });
  }
  return rec.frames;
}

export default {
  title: "A real packet, byte by byte",
  size: [W, 335],
  layout: "wide",
  legend: [["active", "this field"], ["path", "the rest of its header"]],
  clickable: true,
  fields: [{ name: "packet", label: "Packet", type: "select", value: "icmp", options: Object.entries(PACKETS).map(([value, p]) => ({ value, label: p.label })) }],
  actions: [{ id: "layer", label: "Next header", primary: true }],
  setup(params) {
    const bytes = parseHex((PACKETS[params.packet] || PACKETS.icmp).hex);
    const state = { bytes, fields: dissect(bytes), i: 0 };
    return { state, frames: frames(state) };
  },
  act(id, state, params, options) {
    const out = frames(state);
    const now = options?.frame ?? 0;
    let to = now;
    if (id === "layer") {
      const l = state.fields[now].layer;
      const n = state.fields.findIndex((f, k) => k > now && f.layer !== l);
      to = n < 0 ? 0 : n;
    } else if (id === "click") {
      const m = /^[bt](\d+)$/.exec(options.target || "");
      if (m) to = state.fields.findIndex((f) => Number(m[1]) >= f.at && Number(m[1]) < f.at + f.len);
      const l = /^lay-(.*)$/.exec(options.target || "");
      if (l) to = state.fields.findIndex((f) => f.layer === l[1]);
    }
    out.startAt = Math.max(0, to);
    return out;
  },
};
