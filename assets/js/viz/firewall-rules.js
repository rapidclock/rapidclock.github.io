// A list of firewall rules and one packet. The first rule that fits decides.
import { Recorder } from "./engine.js";

const W = 760;

const PACKETS = {
  ssh: { label: "SSH from the office", from: "192.168.10.20", port: 22, proto: "tcp", state: "new" },
  sshout: { label: "SSH from the internet", from: "198.51.100.66", port: 22, proto: "tcp", state: "new" },
  web: { label: "a visitor for port 443", from: "198.51.100.66", port: 443, proto: "tcp", state: "new" },
  reply: { label: "the reply to our own DNS question", from: "192.0.2.53", port: 40511, proto: "udp", state: "established" },
  big: { label: "ICMP: 'your packet is too big'", from: "198.51.100.1", proto: "icmp", state: "related" },
  db: { label: "a visitor for port 5432", from: "198.51.100.66", port: 5432, proto: "tcp", state: "new" },
};

const office = (p) => p.from.startsWith("192.168.10.");
const LISTS = {
  good: { label: "a sensible list", rules: [
    ["ct state established,related accept", (p) => p.state !== "new", "accept", "Does it belong to a connection that the firewall knows already?"],
    ["ip saddr 192.168.10.0/24 tcp dport 22 accept", (p) => office(p) && p.port === 22, "accept", "SSH, and from the office?"],
    ["tcp dport 443 accept", (p) => p.proto === "tcp" && p.port === 443, "accept", "TCP port 443?"],
  ] },
  order: { label: "the wrong order", rules: [
    ["tcp dport 22 drop", (p) => p.proto === "tcp" && p.port === 22, "drop", "TCP port 22, from anywhere?"],
    ["ct state established,related accept", (p) => p.state !== "new", "accept", "Does it belong to a connection that the firewall knows already?"],
    ["ip saddr 192.168.10.0/24 tcp dport 22 accept", (p) => office(p) && p.port === 22, "accept", "SSH, and from the office?"],
    ["tcp dport 443 accept", (p) => p.proto === "tcp" && p.port === 443, "accept", "TCP port 443?"],
  ] },
  memory: { label: "without a memory", rules: [
    ["ip saddr 192.168.10.0/24 tcp dport 22 accept", (p) => office(p) && p.port === 22, "accept", "SSH, and from the office?"],
    ["tcp dport 443 accept", (p) => p.proto === "tcp" && p.port === 443, "accept", "TCP port 443?"],
  ] },
};

const WHY = {
  "good/ssh": "The administrator gets in.", "good/sshout": "No rule knew this packet. Then the policy decides: drop. This is the idea of a good list. Say what you want, and forbid the rest.", "good/web": "Visitors are welcome here, from anywhere.",
  "good/reply": "Port 40511 is in no rule. It gets in because the firewall remembers our question.", "good/big": "It is about one of our own connections, so it counts as related. Path MTU discovery works.", "good/db": "The database is running, and nobody from outside can see it.",
  "order/ssh": "The rule that would have let the office in is there, but further down. It is never read. The first rule that fits decides.", "order/sshout": "Dropped, as intended.",
  "memory/reply": "We asked, and our own firewall throws the answer away. Nothing on this server that asks a question works any more: no DNS, no updates.", "memory/big": "This message gets lost, and large transfers through a narrow tunnel hang. Nobody will think of the firewall.",
};

function draw(v) {
  const out = [];
  const { p, rules, at, verdict } = v;
  out.push({ k: "text", id: "pt", x: 18, y: 24, text: "The packet", anchor: "start", size: 13, variant: "title" });
  const facts = [["from", p.from], ["protocol", p.proto], ["to port", p.port ?? "none"], ["state", p.state]];
  let x = 18;
  facts.forEach(([n, t], i) => {
    const w = i === 0 ? 150 : 120;
    out.push({ k: "box", id: `f${i}`, x, y: 36, w, h: 42, state: "compare" }, { k: "text", id: `fn${i}`, x: x + 10, y: 48, text: n, anchor: "start", size: 11, variant: "muted" }, { k: "text", id: `ft${i}`, x: x + 10, y: 65, text: String(t), anchor: "start", size: 13, variant: "mono" });
    x += w + 8;
  });
  const rows = [...rules.map((r) => r[0]), "policy drop"];
  rows.forEach((text, i) => {
    const y = 104 + i * 42;
    const st = i === at ? (verdict ? (verdict === "accept" ? "done" : "warn") : "active") : i < at ? "path" : undefined;
    out.push({ k: "text", id: `n${i}`, x: 28, y: y + 17, text: i < rules.length ? String(i + 1) : "end", size: 13, variant: "muted" });
    out.push({ k: "box", id: `r${i}`, x: 52, y, w: 470, h: 34, state: st, variant: st ? undefined : "outline" });
    out.push({ k: "text", id: `rt${i}`, x: 66, y: y + 17, text, anchor: "start", size: 13.5, variant: "mono" });
    if (i < at) out.push({ k: "text", id: `no${i}`, x: 538, y: y + 17, text: "does not fit", anchor: "start", size: 12.5, variant: "muted" });
    if (i === at && verdict) out.push({ k: "text", id: `v${i}`, x: 538, y: y + 17, text: verdict === "accept" ? "fits: let in" : i < rules.length ? "fits: thrown away" : "thrown away", anchor: "start", size: 14, state: verdict === "accept" ? "done" : "warn", variant: "title" });
  });
  return out;
}

export default {
  title: "The first rule that fits",
  size: [W, 330],
  layout: "wide",
  legend: [["active", "being compared"], ["path", "did not fit"], ["done", "let in"], ["warn", "thrown away"]],
  fields: [
    { name: "list", label: "Rules", type: "select", value: "good", options: Object.entries(LISTS).map(([value, l]) => ({ value, label: l.label })) },
    { name: "packet", label: "Packet", type: "select", value: "ssh", options: Object.entries(PACKETS).map(([value, p]) => ({ value, label: p.label })) },
  ],
  setup(params) {
    const p = PACKETS[params.packet];
    const { rules } = LISTS[params.list];
    const v = { p, rules, at: -1, verdict: null };
    const rec = new Recorder(() => draw({ ...v }));
    rec.snap(`A packet has arrived: ${p.label}. The firewall reads its list from the top.`);
    let done = false;
    for (let i = 0; i < rules.length && !done; i++) {
      v.at = i;
      const [, test, verdict, question] = rules[i];
      if (test(p)) {
        v.verdict = verdict;
        done = true;
        rec.snap(`${question} Yes. ${WHY[`${params.list}/${params.packet}`] || (verdict === "accept" ? "It is let in, and the rest of the list is not read." : "It is thrown away.")}`);
      } else rec.snap(`${question} No. On to the next rule.`);
    }
    if (!done) {
      v.at = rules.length;
      v.verdict = "drop";
      rec.snap(`The end of the list. ${WHY[`${params.list}/${params.packet}`] || "No rule knew this packet, so the policy decides: drop."}`);
    }
    return { state: {}, frames: rec.frames };
  },
};
