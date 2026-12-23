// Longest prefix match: a routing table, an address, and the rule that the
// most specific line wins.
import { Recorder, inputError } from "./engine.js";
import { parse } from "./subnet-bits.js";

const W = 760;
const TABLES = {
  office: [["0.0.0.0/0", "203.0.113.1", "the internet"], ["192.168.10.0/24", "direct, eth0", "office"], ["192.168.20.0/24", "direct, eth1", "servers"], ["203.0.113.0/29", "direct, eth2", "provider"]],
  vpn: [["0.0.0.0/0", "192.168.10.1", "the internet"], ["10.0.0.0/8", "tunnel", "the company"], ["10.20.0.0/16", "10.99.0.2", "one branch"], ["10.20.30.0/24", "192.168.10.9", "a test lab"], ["10.20.30.7/32", "discard", "a blocked server"], ["192.168.10.0/24", "direct, eth0", "this room"]],
};
const EXAMPLES = { office: "192.0.2.80", vpn: "10.20.30.40" };
const bits = (n) => n.toString(2).padStart(32, "0");
const split = (r) => { const [a, l] = r.split("/"); return [parse(a), Number(l)]; };

function draw(v) {
  const out = [
    { k: "text", id: "h0", x: 14, y: 20, text: "destination", anchor: "start", size: 12, variant: "muted" },
    { k: "text", id: "ad", x: 180, y: 20, text: v.addr, anchor: "start", size: 15, variant: "mono", state: "active" },
  ];
  v.rows.forEach(([route, next, what], i) => {
    const y = 44 + i * 36;
    const st = v.seen > i ? (v.best === i && v.final ? "done" : v.best === i ? "active" : v.match[i] ? "path" : "muted") : undefined;
    const len = split(route)[1];
    out.push(
      { k: "box", id: `r${i}`, x: 10, y, w: W - 20, h: 30, state: st, variant: st ? undefined : "outline" },
      { k: "text", id: `a${i}`, x: 22, y: y + 16, text: route, anchor: "start", size: 14, variant: "mono" },
      { k: "text", id: `n${i}`, x: 180, y: y + 16, text: next, anchor: "start", size: 13.5 },
      { k: "text", id: `w${i}`, x: 330, y: y + 16, text: what, anchor: "start", size: 13, variant: "muted" },
      { k: "text", id: `m${i}`, x: W - 24, y: y + 16, text: v.seen > i ? (v.match[i] ? `matches, ${len} bits` : `differs at bit ${v.diff[i] + 1}`) : "", anchor: "end", size: 13, state: v.match[i] ? "path" : undefined, variant: v.match[i] ? undefined : "muted" },
    );
  });
  return out;
}

export default {
  title: "Which line wins",
  size: [W, 44 + 6 * 36 + 10],
  layout: "wide",
  legend: [["active", "best so far"], ["path", "matches too"], ["done", "used"]],
  fields: [
    { name: "table", label: "Routing table", type: "select", value: "vpn", options: [{ value: "vpn", label: "a laptop with a VPN", sets: { addr: EXAMPLES.vpn } }, { value: "office", label: "the office router", sets: { addr: EXAMPLES.office } }] },
    { name: "addr", label: "Packet for", value: "10.20.30.40", size: 15 },
  ],
  runLabel: "Look it up",
  setup(p) {
    const rows = TABLES[p.table];
    const dst = parse(p.addr);
    if (!rows) throw inputError("Choose a table.");
    const v = { rows, addr: p.addr.trim(), seen: 0, best: -1, match: [], diff: [], final: false };
    rows.forEach(([r], i) => { const [n, l] = split(r); const a = bits(dst); const b = bits(n); let d = 0; while (d < l && a[d] === b[d]) d++; v.match[i] = d >= l; v.diff[i] = d; });
    const rec = new Recorder(() => draw(v));
    rec.snap("One packet, and a table of rules. Each line covers a block of addresses. Several may cover this one.");
    rows.forEach(([r], i) => {
      const [, l] = split(r);
      v.seen = i + 1;
      if (v.match[i] && (v.best < 0 || l > split(rows[v.best][0])[1])) {
        const old = v.best;
        v.best = i;
        rec.snap(l === 0 ? "/0 compares no bits at all, so it matches everything. That is the default route, the answer when nothing better is found." : `${r}: the first ${l} bits are the same. ${old >= 0 ? `That is more specific than ${rows[old][0]}, so this line is better.` : ""}`);
      } else if (v.match[i]) rec.snap(`${r} matches too, but it is less specific than the best line so far.`);
      else rec.snap(`${r}: different at bit ${v.diff[i] + 1}, before the ${l} bits are over. Not this one.`);
    });
    v.final = true;
    const w = v.best < 0 ? null : rows[v.best];
    rec.snap(w ? `${w[0]} wins with the longest match. ${w[1] === "discard" ? "This route throws the packet away on purpose." : w[1].startsWith("direct") ? `The machine is on this network, so send to it directly on ${w[1].split(", ")[1]}.` : `Next stop: ${w[1]}.`} The order of the lines made no difference.` : "No line matches, and there is no default route. The program is told: network unreachable.", { panels: [{ label: "Send to", value: w ? w[1] : "nowhere", state: w ? "done" : "warn" }] });
    return { state: {}, frames: rec.frames };
  },
};
