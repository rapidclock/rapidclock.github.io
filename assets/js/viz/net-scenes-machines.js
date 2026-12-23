// Stories for the pages about what happens inside machines: the kernel's
// path, tunnels, containers and load balancers. Same format as net-scenes.js.

const KERNEL = {
  nodes: {
    card: { x: 70, y: 56, label: "card" }, ring: { x: 190, y: 56, label: "ring", sub: "in memory" }, pre: { x: 322, y: 56, label: "prerouting" },
    route: { x: 468, y: 56, shape: "circle", r: 32, label: "for me?" }, input: { x: 600, y: 56, label: "input" }, sock: { x: 710, y: 56, label: "socket" }, prog: { x: 710, y: 160, label: "program" },
    fwd: { x: 468, y: 160, label: "forward" }, post: { x: 322, y: 160, label: "postrouting" }, queue: { x: 190, y: 160, label: "queue", sub: "qdisc" }, out: { x: 70, y: 160, label: "card" },
  },
  links: [["card", "ring"], ["ring", "pre"], ["pre", "route"], ["route", "input"], ["input", "sock"], ["sock", "prog"], ["route", "fwd"], ["fwd", "post"], ["post", "queue"], ["queue", "out"]],
};

const VPN = {
  nodes: { app: { x: 60, y: 60, label: "program" }, wg: { x: 206, y: 60, label: "wg0 10.9.0.2" }, eth: { x: 206, y: 160, label: "eth0", sub: "192.168.10.20" }, net: { x: 400, y: 160, shape: "circle", r: 36, label: "internet" }, far: { x: 594, y: 160, label: "eth0", sub: "192.0.2.80" }, wgb: { x: 594, y: 60, label: "wg0 10.9.0.1" }, db: { x: 725, y: 60, label: "database", sub: "10.20.0.1" } },
  links: [["app", "wg"], ["wg", "eth"], ["eth", "net"], ["net", "far"], ["far", "wgb"], ["wgb", "db"]],
  boxes: [{ x: 14, y: 14, w: 262, h: 186 }, { x: 524, y: 14, w: 250, h: 186 }],
};

const HOST = {
  nodes: { c1: { x: 90, y: 56, label: "container a", sub: "172.17.0.2" }, c2: { x: 90, y: 160, label: "container b", sub: "172.17.0.3" }, br: { x: 270, y: 108, label: "bridge", sub: "172.17.0.1" }, nat: { x: 430, y: 108, label: "NAT rules" }, eth: { x: 570, y: 108, label: "eth0", sub: "192.168.10.20" }, web: { x: 710, y: 108, label: "web", sub: "192.0.2.80" } },
  links: [["c1", "br"], ["c2", "br"], ["br", "nat"], ["nat", "eth"], ["eth", "web"]],
  boxes: [{ x: 10, y: 14, w: 626, h: 194 }],
};

const FARM = {
  nodes: { u: { x: 70, y: 110, label: "user", sub: "198.51.100.7" }, lb: { x: 320, y: 110, label: "balancer", sub: "192.0.2.80", w: 90 }, a: { x: 640, y: 44, label: "server a", sub: "10.0.0.1" }, b: { x: 640, y: 110, label: "server b", sub: "10.0.0.2" }, c: { x: 640, y: 176, label: "server c", sub: "10.0.0.3" } },
  links: [["u", "lb"], ["lb", "a"], ["lb", "b"], ["lb", "c"]],
};

export const MACHINES = {
  kernelin: {
    group: "kernel", label: "A packet for a program on this machine", ...KERNEL,
    intro: "The inside of one machine. A packet is coming down the cable. On its way to the program it passes seven stations, and at each of them it can be lost.",
    steps: [
      { move: [["card", "ring", "frame"]], say: "The card checks the checksum and writes the frame straight into main memory, to the next free place in a ring. The processor has not noticed anything so far." },
      { at: "ring", say: "The card rings a bell: an interrupt. The kernel stops what it was doing and makes a note to look at the ring. If the ring is full before it gets there, new frames are lost here.", note: ["Lost here?", "ethtool -S eth0"] },
      { move: [["ring", "pre", "packet"]], say: "The kernel takes the packets out of the ring, many at a time, and joins small ones of the same connection into a large one. Then come the first firewall rules. tcpdump sees the packet before them." },
      { at: "route", say: "The big question: is the destination one of my own addresses? Here it is, so the packet goes on to the right.", note: ["Ask yourself", "ip route get"] },
      { move: [["route", "input", "packet"]], say: "The input rules decide whether anybody here may receive it. Most firewalls on servers stand at this point.", note: ["Lost here?", "nft list ruleset"] },
      { move: [["input", "sock", "data"]], say: "TCP looks for the socket with these four numbers: both addresses, both ports. If there is none, it answers with a reset.", note: ["Lost here?", "nstat, ss"] },
      { at: "sock", say: "The data goes into the socket's receive buffer. From this moment TCP confirms it, although the program has not seen anything yet." },
      { move: [["sock", "prog", "bytes"]], mark: { prog: "done" }, say: "The program is woken up, and its read() returns. It never knew that there were packets." },
    ],
  },
  kernelfwd: {
    group: "kernel", label: "A packet that only passes through", ...KERNEL,
    intro: "The same machine as a router. The packet is not for itself.",
    steps: [
      { move: [["card", "ring", "frame"], ["ring", "pre", "packet"]], say: "The beginning is the same for all packets." },
      { at: "pre", say: "If a port is to be forwarded, the destination is rewritten here, before the question 'for me?' is asked. Otherwise the answer would be the wrong one." },
      { at: "route", say: "The destination is not one of my addresses. Am I allowed to pass on packets at all? If net.ipv4.ip_forward is 0, it ends here without a word.", note: ["Lost here?", "sysctl net.ipv4.ip_forward"] },
      { move: [["route", "fwd", "packet"]], say: "It takes the lower path. Only the forward rules count now. Rules in input do not concern it, and this is a very common mistake." },
      { move: [["fwd", "post", "packet"]], say: "The way out is known by now. So this is the place where NAT writes the router's own address over the source." },
      { move: [["post", "queue", "packet"]], say: "The packet waits in the queue of the outgoing card. If this line is slower than the other, this is where packets pile up.", note: ["Lost here?", "tc -s qdisc"] },
      { move: [["queue", "out", "frame"]], mark: { out: "done" }, say: "Gone. No program has seen it, and no socket was needed." },
    ],
  },
  kernelout: {
    group: "kernel", label: "A program sends", ...KERNEL,
    nodes: { ...KERNEL.nodes, route: { ...KERNEL.nodes.route, label: "which way?" }, fwd: { ...KERNEL.nodes.fwd, label: "output" } },
    links: [["card", "ring"], ["ring", "pre"], ["pre", "route"], ["route", "input"], ["input", "sock"], ["sock", "prog"], ["route", "fwd"], ["fwd", "post"], ["post", "queue"], ["queue", "out"], ["sock", "route"]],
    intro: "The other direction. A program calls write().",
    steps: [
      { move: [["prog", "sock", "bytes"]], say: "The bytes go into the socket's send buffer. write() returns at once. This does not mean that anything has been sent." },
      { move: [["sock", "route", "segment"]], say: "TCP decides when and how much may be sent. The kernel looks for the way, and with it also chooses the source address." },
      { move: [["route", "fwd", "packet"]], say: "Output rules: may this machine send this? Few people have rules here." },
      { move: [["fwd", "post", "packet"], ["post", "queue", "64 KB"]], say: "It is still one large piece of up to 64 KB, although the cable only takes 1,500 bytes." },
      { move: [["queue", "out", "64 KB"]], mark: { out: "done" }, say: "Only the card cuts it into packets. tcpdump looks at it just before, and so you see impossibly large packets in it." },
    ],
  },
  vpnpacket: {
    group: "tunnel", label: "A packet inside a packet", ...VPN,
    intro: "The left box is your laptop in a café, and the right one is a server in the company. The database has a private address. Between them lies the internet, which does not know any private addresses.",
    steps: [
      { move: [["app", "wg", "ping"]], layers: [["from", "10.9.0.2"], ["to", "10.20.0.1", "active"], ["content", "ping"]], say: "A program sends to 10.20.0.1. The routing table says: this way is through wg0. To the program, it is a network card like any other." },
      { at: "wg", layers: [["(unreadable)", "k3f9 02ab 77c1 ...", "compare"]], say: "But wg0 has no cable. Behind it there is a piece of the kernel that encrypts the whole packet, addresses included." },
      { move: [["wg", "eth", "UDP"]], layers: [["from", "192.168.10.20"], ["to", "192.0.2.80", "active"], ["UDP", "to port 51820"], ["(unreadable)", "k3f9 02ab 77c1 ...", "compare"]], say: "The result is put into a new packet, an ordinary one with public addresses. A letter in an envelope is put into a second envelope." },
      { move: [["eth", "net", "UDP"]], say: "The internet delivers the outer envelope. It sees two addresses and how much is being sent, and nothing else." },
      { move: [["net", "far", "UDP"]], say: "The server receives a UDP packet for itself, on port 51820." },
      { move: [["far", "wgb", "UDP"]], layers: [["from", "10.9.0.2"], ["to", "10.20.0.1", "active"], ["content", "ping"]], say: "It checks who this came from, and decrypts it. The original packet appears, exactly as it was." },
      { move: [["wgb", "db", "ping"]], mark: { db: "done" }, say: "And it is routed on, as if it had come in through a cable. For the database, you are in the building." },
    ],
  },
  vpnloop: {
    group: "tunnel", label: "The tunnel that swallows itself", ...VPN,
    intro: "Now everything is to go through the tunnel, not only the company's addresses. Someone has set the default route to wg0. What could go wrong?",
    steps: [
      { move: [["app", "wg", "ping"]], table: { title: "The laptop's routing table", cols: 1, rows: [["default                    through wg0", true]] }, say: "A packet for some web site goes to wg0." },
      { move: [["wg", "eth", "UDP"]], layers: [["to", "192.0.2.80", "active"], ["(unreadable)", "k3f9 02ab ..."]], say: "wg0 encrypts it and makes a new packet, to 192.0.2.80. It needs a route as well." },
      { move: [["eth", "wg", "UDP", "warn"]], state: "warn", at: "wg", layers: [["to", "192.0.2.80"], ["(unreadable)", "(unreadable(unreadable ...", "warn"]], say: "The table says: everything goes through wg0. So the tunnel's own packet goes into the tunnel. It is encrypted again, and needs a route again. Nothing leaves the laptop." },
      { at: "eth", table: { title: "The laptop's routing table", cols: 1, rows: [["default                    through wg0"], ["192.0.2.80                 via 192.168.10.1 dev eth0", true]] }, say: "The cure is one more line: the other end of the tunnel is reached directly. The longest prefix wins, so this line wins for exactly this address." },
      { move: [["wg", "eth", "UDP"], ["eth", "net", "UDP"]], mark: { eth: "done" }, layers: [["to", "192.0.2.80"], ["(unreadable)", "k3f9 02ab ..."]], say: "Now the outer packet finds the cable. Every VPN program does this for you, and if it fails, you know what to look for." },
    ],
  },
  conout: {
    group: "container", label: "A container calls out", ...HOST,
    intro: "One computer, with a small network inside it. Each container has its own card, its own address and its own routing table.",
    steps: [
      { move: [["c1", "br", "SYN"]], layers: [["from", "172.17.0.2", "active"], ["to", "192.0.2.80"]], say: "The container sends to its default gateway. Its cable, a veth pair, ends at a switch that exists only in the kernel." },
      { move: [["br", "nat", "SYN"]], say: "The computer itself is the router. It passes the packet on from the bridge to its real card." },
      { at: "nat", layers: [["from", "192.168.10.20", "active"], ["to", "192.0.2.80"]], say: "Nobody outside knows 172.17.0.2, so the computer writes its own address over it. It is the same NAT as in your router at home." },
      { move: [["nat", "eth", "SYN"], ["eth", "web", "SYN"]], mark: { web: "done" }, say: "web sees the computer, not the container. In the office there will be a second NAT on the way." },
    ],
  },
  conin: {
    group: "container", label: "Somebody calls the container", ...HOST,
    nodes: { ...HOST.nodes, web: { x: 710, y: 108, label: "desk", sub: "192.168.10.30" } },
    intro: "A web server runs in container a, on port 80. A colleague wants to open it.",
    steps: [
      { move: [["web", "eth", "SYN"]], layers: [["from", "192.168.10.30"], ["to", "192.168.10.20 : 80", "active"]], say: "They try the computer's address, port 80." },
      { at: "eth", state: "warn", say: "The computer itself has nothing on port 80. The answer is 'refused', although the web server is running. It runs somewhere else: in the container's own network." },
      { at: "nat", table: { title: "Published ports", cols: 1, rows: [["8080 of the computer   to   172.17.0.2:80", true]] }, say: "So the port is published: run -p 8080:80. This is nothing but a port forwarding rule." },
      { move: [["web", "eth", "SYN"], ["eth", "nat", "SYN"]], layers: [["from", "192.168.10.30"], ["to", "192.168.10.20 : 8080", "active"]], say: "Second try, port 8080." },
      { at: "nat", layers: [["from", "192.168.10.30"], ["to", "172.17.0.2 : 80", "active"]], say: "The destination is rewritten." },
      { move: [["nat", "br", "SYN"], ["br", "c1", "SYN"]], mark: { c1: "done" }, say: "It works, if the program in the container listens on 0.0.0.0. If it only listens on 127.0.0.1, it means the container's own 127.0.0.1, and nobody can reach it from outside." },
    ],
  },
  conover: {
    group: "container", label: "Two containers on two computers", 
    nodes: { a: { x: 90, y: 60, label: "container a", sub: "10.244.1.5" }, v1: { x: 240, y: 60, label: "vxlan" }, e1: { x: 240, y: 160, label: "eth0", sub: "192.168.10.20" }, sw: { x: 390, y: 160, label: "switch" }, e2: { x: 540, y: 160, label: "eth0", sub: "192.168.10.30" }, v2: { x: 540, y: 60, label: "vxlan" }, b: { x: 690, y: 60, label: "container b", sub: "10.244.2.7" } },
    links: [["a", "v1"], ["v1", "e1"], ["e1", "sw"], ["sw", "e2"], ["e2", "v2"], ["v2", "b"]],
    boxes: [{ x: 14, y: 14, w: 300, h: 186 }, { x: 466, y: 14, w: 300, h: 186 }],
    intro: "In a cluster, containers on different computers are to talk as if they were in one network. The real network between them knows nothing about 10.244.0.0.",
    steps: [
      { move: [["a", "v1", "SYN"]], layers: [["from", "10.244.1.5"], ["to", "10.244.2.7", "active"]], say: "Container a sends to container b. The computer knows: 10.244.2.0/24 lives on 192.168.10.30." },
      { move: [["v1", "e1", "UDP"]], layers: [["to", "192.168.10.30", "active"], ["UDP", "to port 4789"], ["network no.", "42"], ["from", "10.244.1.5"], ["to", "10.244.2.7"]], say: "It puts the whole frame into a UDP packet to that computer. This is VXLAN, a tunnel as with a VPN, but without encryption." },
      { move: [["e1", "sw", "UDP"], ["sw", "e2", "UDP"]], say: "For the switch it is ordinary traffic between two computers." },
      { move: [["e2", "v2", "UDP"], ["v2", "b", "SYN"]], layers: [["from", "10.244.1.5"], ["to", "10.244.2.7", "active"]], mark: { b: "done" }, say: "Unpacked at the other end. The wrapping costs 50 bytes, so the containers may only send packets of 1,450 bytes. If somebody forgets that, small requests work and large ones hang." },
    ],
  },
  lbl4: {
    group: "balance", label: "Layer 4: pass on connections", ...FARM,
    intro: "Three servers do the same job. The world knows only one address: that of the balancer.",
    steps: [
      { move: [["u", "lb", "SYN"]], layers: [["from", "198.51.100.7 : 40000"], ["to", "192.0.2.80 : 443", "active"]], say: "A user opens a connection." },
      { at: "lb", layers: [["from", "198.51.100.7 : 40000"], ["to", "10.0.0.2 : 443", "active"]], table: { title: "Connections", cols: 1, rows: [["198.51.100.7:40000   to   server b", true]] }, say: "The balancer picks a server and rewrites the destination. It has read addresses and ports, and nothing else. It makes a note, because all further packets of this connection have to go to the same server." },
      { move: [["lb", "b", "SYN"]], mark: { b: "done" }, say: "Server b answers. There is one TCP connection, between the user and server b." },
      { at: "lb", say: "It is fast and does not need to understand the content. It cannot do anything with paths, cookies or errors in the answer." },
    ],
  },
  lbl7: {
    group: "balance", label: "Layer 7: pass on requests", ...FARM,
    intro: "This balancer speaks HTTP itself. It is also called a reverse proxy.",
    steps: [
      { move: [["u", "lb", "TCP + TLS"]], mark: { lb: "active" }, say: "The user's connection ends at the balancer. It has the certificate and decrypts." },
      { move: [["u", "lb", "GET /shop"]], say: "It reads the request." },
      { move: [["lb", "a", "GET /shop"]], say: "It has its own connection to server a, and passes the request on through it." },
      { move: [["u", "lb", "GET /api"]], say: "The next request comes through the same connection of the user." },
      { move: [["lb", "c", "GET /api"]], say: "And goes to server c, because that is where /api lives. This is only possible because the balancer understands what is being asked." },
      { at: "a", table: { title: "What server a sees", cols: 1, rows: [["the connection comes from 10.0.0.254 (the balancer)", "warn"], ["X-Forwarded-For: 198.51.100.7", true]] }, say: "For the servers, all requests come from the balancer. It writes the real address of the user into a header. If you block an address on the server, you may block everyone." },
    ],
  },
  lbhealth: {
    group: "balance", label: "A server dies", ...FARM,
    intro: "Every five seconds, the balancer asks each server: are you all right?",
    steps: [
      { move: [["lb", "a", "ok?"], ["lb", "b", "ok?"], ["lb", "c", "ok?"]], mark: { a: "done", b: "done", c: "done" }, say: "All three answer." },
      { at: "b", state: "warn", mark: { b: "warn" }, say: "Server b crashes. Nobody has noticed yet." },
      { move: [["u", "lb", "GET /"], ["lb", "b", "GET /", "warn"]], say: "A user is unlucky. Their request goes to b, and they get a 502. This goes on until the next check fails, and usually for two or three checks more." },
      { move: [["lb", "a", "ok?"], ["lb", "b", "ok?", "warn"], ["lb", "c", "ok?"]], link: { "lb~b": "warn" }, say: "The check fails for the third time. b is taken out." },
      { move: [["u", "lb", "GET /"], ["lb", "c", "GET /"]], say: "From now on there are only a and c. Each has half as much again to do. If they were at 80 % before, they are now at 120 %, and the next one falls." },
    ],
  },
};
