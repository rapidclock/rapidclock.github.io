// Stories for the page about attacks and defences. Same format as net-scenes.js.
// Each attack is followed by the thing that stops it.

const OFFICE = {
  nodes: { a: { x: 80, y: 60, label: "laptop", sub: ".20, hw :20" }, evil: { x: 80, y: 176, label: "stranger", sub: ".66, hw :66" }, sw: { x: 330, y: 118, label: "switch" }, r: { x: 560, y: 118, label: "router", sub: ".1, hw :01" }, net: { x: 710, y: 118, shape: "circle", r: 34, label: "internet" } },
  links: [["a", "sw"], ["evil", "sw"], ["sw", "r"], ["r", "net"]],
};

const SERVER = {
  nodes: { u: { x: 90, y: 60, label: "real user", sub: "198.51.100.7" }, evil: { x: 90, y: 176, label: "attacker", sub: "says it is many" }, s: { x: 600, y: 118, label: "server", sub: "192.0.2.80", w: 90 } },
  links: [["u", "s"], ["evil", "s"]],
};

const BOUNCE = {
  nodes: { evil: { x: 80, y: 118, label: "attacker", sub: "10 Mbit/s" }, r: { x: 270, y: 118, label: "its router" }, d: { x: 470, y: 118, label: "DNS servers", sub: "open to all" }, v: { x: 690, y: 118, label: "victim", sub: "192.0.2.80" } },
  links: [["evil", "r"], ["r", "d"], ["d", "v"]],
};

export const ATTACKS = {
  arpspoof: {
    group: "attack", label: "I am the router (ARP spoofing)", ...OFFICE,
    intro: "Somebody has plugged a computer into the office network. The laptop talks to its router at .1. The stranger wants to listen.",
    steps: [
      { at: "a", table: { title: "What the laptop believes", cols: 1, rows: [[".1 lives at :01", true]] }, say: "The laptop has asked for its router and received the right answer. ARP answers carry no signature. Whoever says something is believed." },
      { move: [["evil", "sw", ".1 is at :66", "warn"], ["sw", "a", ".1 is at :66", "warn"]], table: { title: "What the laptop believes", cols: 1, rows: [[".1 lives at :66", "warn"]] }, say: "The stranger sends an answer that nobody has asked for: '.1 lives at my place'. The laptop overwrites its entry. It tells the router the same about the laptop." },
      { move: [["a", "sw", "to :66"], ["sw", "evil", "to :66", "warn"]], say: "The laptop's next packet for the internet is addressed to :66. The switch delivers it there. It is doing exactly what it should." },
      { move: [["evil", "sw", "to :01", "warn"], ["sw", "r", "to :01"], ["r", "net", ""]], say: "The stranger reads along and passes the packet on to the real router. Everything works, and nobody notices anything." },
      { at: "a", state: "done", table: { title: "What gives it away", cols: 1, rows: [[".1  lives at :66", "warn"], [".66 lives at :66", "warn"]] }, say: "But you can see it. Two addresses share one hardware address, and traceroute shows one router too many.", note: ["Look here", "ip neigh"] },
      { at: "sw", state: "done", link: { "evil~sw": "warn" }, mark: { evil: "muted" }, table: { title: "What the switch knows from DHCP", cols: 1, rows: [["port 7: .66 at :66", true], ["port 7 says '.1 is at :66': thrown away", "warn"]] }, say: "The defence is in the switch. It has watched the DHCP server handing out addresses, and knows who may say what. An ARP answer that does not fit never gets through." },
    ],
  },
  synflood: {
    group: "attack", label: "A thousand half-open doors (SYN flood)", ...SERVER,
    intro: "A server notes every caller who has knocked and not yet come in. This list has room for a certain number of entries. Here there are four.",
    steps: [
      { move: [["u", "s", "SYN"]], table: { title: "The server's list of half-open connections (4 places)", cols: 2, rows: [["1  198.51.100.7", true], ["2  free"], ["3  free"], ["4  free"]] }, say: "A normal user knocks. The server writes them down, answers, and waits for the third packet. It comes 20 ms later, and the place is free again." },
      { move: [["evil", "s", "SYN SYN SYN SYN", "warn"]], table: { title: "The server's list of half-open connections (4 places)", cols: 2, rows: [["1  203.0.113.9", "warn"], ["2  100.64.1.7", "warn"], ["3  203.0.113.80", "warn"], ["4  100.64.9.3", "warn"]] }, say: "The attacker knocks with four invented senders. The server answers them and waits. Nobody will ever reply, because these people know nothing about it." },
      { move: [["u", "s", "SYN", "warn"]], link: { "u~s": "warn" }, say: "The user knocks again. No room. The server does not even answer. For this the attacker needed four tiny packets, and for a big server a few thousand per second." },
      { at: "s", state: "done", link: { "u~s": undefined }, table: { title: "The server's list of half-open connections", cols: 1, rows: [["(nothing: it does not write anything down)", true]] }, say: "The defence is a beautiful idea: write nothing down. The server hides everything it would have to remember in the number of its answer. This number is called a SYN cookie." },
      { move: [["s", "u", "seq 3871204411"]], say: "The number is a checksum of the addresses, the ports, the time and a secret. Only this server can calculate it." },
      { move: [["u", "s", "ack 3871204412"]], mark: { s: "done", u: "done" }, say: "A real user sends the number back, plus one. The server calculates it again: it is correct, so this caller has really received my answer. Only now does the connection get a place. The invented senders never get this far." },
    ],
  },
  amplify: {
    group: "attack", label: "A small question, a large answer (amplification)", ...BOUNCE,
    intro: "The attacker has only a thin line. The victim has a thick one. How can the small one flood the large one?",
    steps: [
      { move: [["evil", "r", "64 bytes"]], layers: [["from", "192.0.2.80 (a lie)", "warn"], ["to", "a DNS server"], ["UDP", "port 53"], ["question", "everything about example"]], say: "It asks a DNS server a short question. As the sender it writes the victim's address. UDP has no handshake, so nobody checks this." },
      { move: [["r", "d", "64 bytes"]], say: "The packet is delivered. Routers look at the destination, not at the sender." },
      { move: [["d", "v", "3,000 bytes", "warn"]], layers: [["from", "a DNS server"], ["to", "192.0.2.80", "warn"], ["UDP", "port 53"], ["answer", "3,000 bytes of records"]], say: "The DNS server answers politely, to the supposed sender. The answer is 47 times as large as the question." },
      { mark: { v: "warn" }, link: { "d~v": "warn" }, at: "v", state: "warn", say: "With thousands of such servers, 10 Mbit/s of questions become 470 Mbit/s of answers. The victim sees only DNS servers. It never learns who is behind it.", note: ["10 Mbit/s have become", "470 Mbit/s", "warn"] },
      { at: "r", state: "done", mark: { v: undefined }, link: { "d~v": undefined, "evil~r": "warn" }, say: "Only one place can stop it properly: the router in front of the attacker. 192.0.2.80 does not live behind this cable, so the packet is a lie and is thrown away. Every provider should do this. Most do, and some still do not." },
    ],
  },
};
