// Stories for the page about cloud networks: a network without any cables.
// Same format as net-scenes.js.

const CLOUD = {
  nodes: {
    you: { x: 62, y: 112, label: "visitor", sub: "203.0.113.2" }, igw: { x: 226, y: 112, label: "gateway", sub: "internet gateway", w: 84 },
    front: { x: 398, y: 66, label: "front", sub: "10.50.1.10" }, nat: { x: 398, y: 166, label: "NAT gateway", sub: "10.50.1.5", w: 104 },
    app: { x: 568, y: 112, label: "app", sub: "10.50.2.10" }, data: { x: 704, y: 112, label: "data", sub: "10.50.2.20" },
  },
  links: [["you", "igw"], ["igw", "front"], ["igw", "nat"], ["front", "app"], ["nat", "app"], ["app", "data"]],
  boxes: [{ x: 332, y: 26, w: 136, h: 204, label: "public" }, { x: 504, y: 26, w: 250, h: 204, label: "private" }],
};

export const CLOUDS = {
  cloudin: {
    group: "cloud", label: "A question comes in", ...CLOUD,
    intro: "A visitor asks http://192.0.2.90. The grey boxes are two subnets. Nothing of what is drawn between the machines exists as a device: it is all done by software of the provider.",
    steps: [
      { move: [["you", "igw", "SYN"]], layers: [["from", "203.0.113.2"], ["to", "192.0.2.90 : 80", "active"]], say: "The question goes to a public address of the provider. It arrives at the internet gateway." },
      { at: "igw", layers: [["from", "203.0.113.2"], ["to", "10.50.1.10 : 80", "active"]], table: { title: "Public addresses", cols: 1, rows: [["192.0.2.90: front", true], ["192.0.2.95: NAT gateway"]] }, say: "The gateway writes the private address in the place of the public one. front itself never sees 192.0.2.90." },
      { at: "igw", table: { title: "Network ACL of public, in", cols: 1, rows: [["100: allow all", true]] }, say: "At the border of the subnet hangs a list with numbers, the network ACL. The first line that fits decides." },
      { move: [["igw", "front", "SYN"]], table: { title: "Security group sg-front", cols: 1, rows: [["tcp 80: from everybody", true]] }, say: "Directly in front of the machine stands its security group. Port 80 is open to everybody. The packet arrives, and the group remembers this connection." },
      { move: [["front", "igw", "SYN-ACK"], ["igw", "you", "SYN-ACK"]], layers: [["from", "10.50.1.10, and then 192.0.2.90", "active"], ["to", "203.0.113.2"]], table: { title: "Route table rt-public", cols: 1, rows: [["10.50.0.0/16: local"], ["0.0.0.0/0: internet gateway", true]] }, say: "The answer needs a way back, and front does not know one. The route table of its subnet does: everything foreign goes to the internet gateway.", note: ["Without this line?", "front has answered, and nobody hears it"] },
      { move: [["front", "app", "question"], ["app", "data", "question"]], layers: [["from", "10.50.1.10"], ["to", "10.50.2.10 : 8000", "active"]], table: { title: "Security group sg-app", cols: 1, rows: [["tcp 8000: from sg-front", true]] }, mark: { front: "done", app: "done", data: "done" }, say: "Now front asks app, and app asks data. Each has its own group, and each group names another group: whoever wears the badge sg-front may ask app. Nobody had to write down an address." },
    ],
  },
  cloudout: {
    group: "cloud", label: "app wants to get out", ...CLOUD,
    intro: "app needs an update from a server on the internet. It has no public address, and it shall not have one.",
    steps: [
      { at: "app", table: { title: "ip route, on app itself", cols: 1, rows: [["default: 10.50.2.1", true], ["10.50.2.0/24: eth0"]] }, say: "app knows a router, 10.50.2.1. This router does not exist. It is the address under which the cloud's software listens. Every subnet has one, the first address of its range." },
      { at: "app", table: { title: "Route table rt-private", cols: 1, rows: [["10.50.0.0/16: local"], ["0.0.0.0/0: NAT gateway", true]] }, say: "The real decision is made here, in a table outside of the machine. You see it in the web page of the provider, and with no command on app." },
      { move: [["app", "nat", "SYN"]], layers: [["from", "10.50.2.10"], ["to", "the internet"]], say: "The packet goes to the NAT gateway. This is a machine of the provider with a public address, and it stands in the public subnet." },
      { move: [["nat", "igw", "SYN"]], layers: [["from", "10.50.1.5, and then 192.0.2.95", "active"], ["to", "the internet"]], table: { title: "Route table rt-public", cols: 1, rows: [["10.50.0.0/16: local"], ["0.0.0.0/0: internet gateway", true]] }, say: "It puts its own address over app's, as your router at home does. Then the table of its own subnet counts, and that leads to the internet gateway.", note: ["NAT gateway in a private subnet?", "Then this table would send the packet back to it"] },
      { move: [["igw", "nat", "SYN-ACK"], ["nat", "app", "SYN-ACK"]], layers: [["from", "the internet"], ["to", "192.0.2.95, and then 10.50.2.10", "active"]], mark: { app: "done" }, say: "The answer comes back, because the NAT gateway has written down whose question it was." },
      { move: [["you", "igw", "SYN", "warn"]], say: "In the other direction it does not work. Nobody outside can begin a conversation with app, for there is no address that could be written on the packet." },
    ],
  },
  cloudarp: {
    group: "cloud", label: "Who has 10.50.2.20?",
    nodes: {
      app: { x: 110, y: 66, label: "app", sub: "10.50.2.10" }, x: { x: 110, y: 170, label: "somebody else's", w: 138 },
      h1: { x: 300, y: 112, label: "software", sub: "computer 17", w: 104 }, h2: { x: 510, y: 112, label: "software", sub: "computer 52", w: 104 },
      data: { x: 690, y: 66, label: "data", sub: "10.50.2.20" }, y: { x: 690, y: 170, label: "somebody else's", w: 138 },
    },
    links: [["app", "h1"], ["x", "h1"], ["h1", "h2"], ["h2", "data"], ["h2", "y"]],
    boxes: [{ x: 26, y: 20, w: 344, h: 212 }, { x: 440, y: 20, w: 334, h: 212 }],
    intro: "app and data are neighbours in the same subnet. In truth they run on two different computers in a hall, together with the machines of strangers.",
    steps: [
      { move: [["app", "h1", "Who has 10.50.2.20?"]], say: "app does what every computer does: it asks the whole subnet for the neighbour's MAC address, by ARP." },
      { move: [["h1", "app", "I have"]], table: { title: "ip neigh, on app", cols: 1, rows: [["10.50.2.20: 02:…:50:01", true], ["10.50.2.1: 02:…:50:01"]] }, say: "The question does not get far. The software of the computer answers it at once, itself, and with the same MAC address for everybody.", note: ["So REACHABLE means here:", "the software is alive. It says nothing about data"] },
      { move: [["app", "h1", "to 10.50.2.20"]], table: { title: "The provider's map", cols: 1, rows: [["10.50.2.10: computer 17"], ["10.50.2.20: computer 52", true]] }, say: "The packet too goes to the software. It looks into a map of the whole cloud: on which computer does your 10.50.2.20 live?" },
      { move: [["h1", "h2", "to computer 52 [ … ]"]], layers: [["outside", "computer 17 to computer 52", "active"], ["also", "the number of your network"], ["inside", "10.50.2.10 to 10.50.2.20"]], say: "It packs the packet into another one, a tunnel as with containers on several computers. The number of your network is written on it, because strangers use 10.50.2.20 too." },
      { move: [["h2", "data", "for data"]], mark: { data: "done" }, say: "On computer 52 it is unpacked, the guards of data have a look at it, and it is delivered. There was no switch, no broadcast and no router. That is why the old tools show so little." },
    ],
  },
  cloudacl: {
    group: "cloud", label: "The answer that nobody let out", ...CLOUD,
    intro: "Somebody makes the public subnet \"safer\": its network ACL lets in port 80 and nothing else. It sounds sensible.",
    steps: [
      { move: [["you", "igw", "SYN"]], layers: [["from", "203.0.113.2 : 38624"], ["to", "port 80", "active"]], table: { title: "Network ACL, in", cols: 1, rows: [["100: allow tcp 80", true]] }, say: "The visitor's question fits the line. It may come in." },
      { move: [["igw", "front", "SYN"]], table: { title: "Security group sg-front", cols: 1, rows: [["tcp 80: from everybody", true]] }, say: "The security group lets it in as well, and makes a note: this connection is allowed." },
      { at: "front", say: "front answers at once. With tcpdump on front, you see both: SYN in, SYN-ACK out. Everything looks healthy here." },
      { at: "front", layers: [["from", "port 80"], ["to", "203.0.113.2 : 38624", "active"]], table: { title: "Network ACL, out", cols: 1, rows: [["100: allow tcp 8000 to private"], ["everything else: deny", true]] }, mark: { front: "bad" }, say: "At the border the answer meets the list again. An ACL has no memory. It does not see an answer, it sees a packet to port 38624, and nobody has allowed that." },
      { move: [["you", "igw", "SYN again"], ["igw", "front", "SYN again"]], say: "The visitor hears nothing and repeats the question. front repeats the answer. After some time the visitor sees: timed out.", note: ["The picture to remember", "SYN in, SYN-ACK out, again and again: the answer is lost"] },
      { at: "front", table: { title: "Network ACL, out", cols: 1, rows: [["100: allow tcp 8000 to private"], ["110: allow tcp 1024-65535", true]] }, move: [["front", "igw", "SYN-ACK"], ["igw", "you", "SYN-ACK"]], mark: { front: "done" }, say: "The repair is a line for the answers: out, to the ports from which visitors ask. A security group never needs such a line, because it remembers." },
    ],
  },
};
