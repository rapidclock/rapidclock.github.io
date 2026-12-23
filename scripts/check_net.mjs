#!/usr/bin/env node
// Tests the network simulator behind the Computer Networking visuals
// (assets/js/viz/net-core.js) against what the pages promise:
//   - in a healthy network every question is answered, with empty and with
//     filled ARP and switch tables;
//   - each fault stops the packet at the device that the page names;
//   - the TTL falls by one at every router, and every run comes to an end.
// It also tries the prefix arithmetic on random addresses.
//
//   node scripts/check_net.mjs

import { FAULTS, inside, int2ip, ip2int, lab, lookup, network, send, warm } from "../assets/js/viz/net-core.js";

let failures = 0;
let checks = 0;
function check(ok, msg) {
  checks++;
  if (ok) return;
  failures++;
  if (failures <= 20) console.error(`FAIL ${msg}`);
}

const WEB = "192.0.2.80";
const PING = { dst: WEB, id: 7 };
const SYN = { dst: WEB, id: 7, proto: "tcp", type: "syn", dport: 443, sport: 50000, size: 60 };

function run(fault, pkt, warmed = true) {
  const net = lab();
  if (warmed) warm(net);
  FAULTS[fault].apply(net);
  const events = send(net, "laptop", { ...pkt });
  const end = events.find((e) => e.end && e.node === "laptop");
  return { events, end, reached: events.some((e) => e.node === "web" && e.kind === "deliver"), at: (kind, node) => events.find((e) => e.kind === kind && (!node || e.node === node))?.node };
}

/* A healthy network ---------------------------------------------------- */

for (const warmed of [true, false]) {
  for (const dst of ["192.168.10.1", "192.168.10.30", "192.168.20.5", "203.0.113.1", "198.51.100.2", "192.0.2.53", WEB]) {
    const r = run("none", { dst, id: 7 }, warmed);
    check(r.end?.pkt.type === "echo reply", `healthy, ${warmed ? "filled" : "empty"} tables: no echo reply from ${dst}`);
  }
  check(run("none", SYN, warmed).end?.pkt.type === "syn-ack", "healthy: port 443 does not answer");
  check(run("none", { ...SYN, dport: 25 }, warmed).end?.pkt.type === "rst", "healthy: port 25 is not refused");
}

/* Each fault, and where the page says that it bites -------------------- */

const EXPECT = {
  // fault: [does the packet reach the server?, is there an end for the sender?, kind of event, device]
  gateway: [false, false, "noarp", "laptop"],
  nogateway: [false, false, "noroute", "laptop"],
  arp: [false, false, "ignore", "gw"],
  firewall: [false, false, "filtered", "gw"],
  nat: [true, false, "noroute", "isp2"],
  back: [true, false, "noroute", "isp2"],
  loop: [false, true, "ttl", null],
};
for (const [fault, [reached, end, kind, where]] of Object.entries(EXPECT)) {
  for (const pkt of [PING, SYN]) {
    const r = run(fault, pkt);
    check(r.reached === reached, `${fault}: packet ${r.reached ? "reaches" : "does not reach"} the server`);
    check(Boolean(r.end) === end, `${fault}: the sender ${r.end ? "hears something" : "hears nothing"}`);
    check(Boolean(r.at(kind, where)), `${fault}: expected "${kind}" at ${where || "some router"}, got ${r.at(kind)}`);
  }
}
check(run("mask", PING).end?.pkt.type === "echo reply", "mask: the server on another network should still be reachable");
check(run("mask", { dst: "192.168.20.5", id: 7 }).at("noarp") === "laptop", "mask: the laptop should look for the file server on its own cable");

// The two size faults only stop large packets, and only one of them says why.
const BIG = { ...PING, size: 1500 };
for (const f of ["mtu", "blackhole"]) check(run(f, PING).end?.pkt.type === "echo reply", `${f}: a small packet should get through`);
check(/^too big/.test(run("mtu", BIG).end?.pkt.type || ""), "mtu: the sender should be told that the packet is too big");
check(!run("blackhole", BIG).end && run("blackhole", BIG).at("mute") === "isp1", "blackhole: isp1 should stay silent");
check(Object.keys(FAULTS).every((f) => f === "none" || f === "mask" || f === "mtu" || f === "blackhole" || EXPECT[f]), "a fault has no expectation in this script");

/* Every run ends, and the TTL only ever falls -------------------------- */

for (const fault of Object.keys(FAULTS)) for (const pkt of [PING, SYN, BIG]) for (const ttl of [1, 2, 3, 64]) for (const warmed of [true, false]) {
  const { events } = run(fault, { ...pkt, ttl }, warmed);
  check(events.length < 400, `${fault} ttl ${ttl}: the run does not end`);
  check(events.filter((e) => e.end).length <= 1, `${fault} ttl ${ttl}: more than one end`);
  const last = {};
  for (const e of events) if (e.kind === "forward") {
    const key = `${e.pkt.src === "203.0.113.2" || e.pkt.src === "192.168.10.20" ? "there" : e.pkt.src}-${e.pkt.type}`;
    check(!(last[key] <= e.pkt.ttl), `${fault} ttl ${ttl}: the TTL did not fall at ${e.node}`);
    last[key] = e.pkt.ttl;
  }
}
for (const [ttl, router] of [[1, "gw"], [2, "isp1"], [3, "isp2"]]) check(run("none", { ...PING, ttl }).at("ttl") === router, `traceroute: TTL ${ttl} should end at ${router}`);

/* Prefix arithmetic ---------------------------------------------------- */

let seed = 42;
const rnd = (n) => (seed = (seed * 1103515245 + 12345) % 2147483648) % n;
for (let i = 0; i < 2000; i++) {
  const ip = [rnd(256), rnd(256), rnd(256), rnd(256)].join(".");
  const len = rnd(33);
  check(int2ip(ip2int(ip)) === ip, `${ip} does not survive the conversion`);
  const net = network(ip, len);
  check(net % 2 ** (32 - len) === 0 && inside(ip, int2ip(net), len), `${ip}/${len}: wrong network ${int2ip(net)}`);
  check(len === 0 || !inside(int2ip((net + 2 ** (32 - len)) % 2 ** 32), ip, len) , `${ip}/${len}: the next network counts as inside`);
}
for (const bad of ["1.2.3", "1.2.3.256", "a.b.c.d", "1.2.3.4.5", ""]) check(ip2int(bad) === null, `"${bad}" is accepted as an address`);
const ROUTES = [{ dst: "0.0.0.0", len: 0, id: "default" }, { dst: "10.0.0.0", len: 8, id: "/8" }, { dst: "10.1.0.0", len: 16, id: "/16" }];
for (const [ip, id] of [["10.1.2.3", "/16"], ["10.2.0.1", "/8"], ["8.8.8.8", "default"]]) check(lookup(ROUTES, ip).id === id, `${ip} should take the ${id} route`);

console.log(`${checks} checks, ${failures} failed`);
process.exit(failures ? 1 : 0);
