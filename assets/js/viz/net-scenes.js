// The stories net-scene.js can tell. See that file for what a step may hold.

const PATH = {
  laptop: { x: 70, y: 70, sub: "192.168.10.20" },
  switch: { x: 220, y: 70, label: "switch" },
  gw: { x: 370, y: 70, shape: "circle", label: "gw", sub: "router" },
  isp: { x: 530, y: 70, shape: "circle", label: "isp1", sub: "router" },
  web: { x: 700, y: 70, sub: "192.0.2.80" },
};
const PATH_LINKS = [["laptop", "switch"], ["switch", "gw"], ["gw", "isp"], ["isp", "web"]];

export const SCENES = {
  /* Layers ------------------------------------------------------------ */
  wrap: {
    group: "layers", label: "Wrapping and unwrapping", nodes: PATH, links: PATH_LINKS,
    intro: "The browser on the laptop has 81 bytes of text for the web server: a request for a page.",
    steps: [
      { at: "laptop", layers: [["application", "GET / HTTP/1.1", "active"]], say: "The application layer: the browser writes its request. It knows nothing about cables or addresses of routers." },
      { at: "laptop", layers: [["TCP", "port 47592 to 80", "active"], ["application", "GET /"]], say: "The transport layer adds a header in front: which program sent this, which program it is for, and the numbers that keep bytes in order." },
      { at: "laptop", layers: [["IP", "192.168.10.20 to 192.0.2.80, TTL 64", "active"], ["TCP", "47592 to 80"], ["app", "GET /"]], say: "The network layer adds the addresses of the two machines at the ends. To this layer, everything inside is just cargo." },
      { at: "laptop", layers: [["Ethernet", "to gw's card", "active"], ["IP", "192.168.10.20 to 192.0.2.80, TTL 64"], ["TCP", "47592 to 80"], ["app", "GET /"]], say: "The link layer adds the hardware address of the next machine on this cable. That is the router, not web." },
      { move: [["laptop", "switch", "frame"]], say: "Now it goes out as electricity, light or radio." },
      { at: "switch", say: "The switch reads the Ethernet header only, and picks the right cable. It changes nothing and could not tell you what an IP address is." },
      { move: [["switch", "gw", "frame"]], say: "On to the router." },
      { at: "gw", layers: [["IP", "192.168.10.20 to 192.0.2.80, TTL 64", "active"], ["TCP", "47592 to 80"], ["app", "GET /"]], say: "The router takes the Ethernet header off, because it has done its job, and reads the IP header underneath." },
      { at: "gw", layers: [["Ethernet", "to isp1's card", "active"], ["IP", "..., TTL 63", "active"], ["TCP", "47592 to 80"], ["app", "GET /"]], say: "It lowers the TTL by one and wraps the packet in a new Ethernet header for the next cable." },
      { move: [["gw", "isp", "frame"]], say: "Every cable gets its own wrapping. The packet inside stays the same." },
      { move: [["isp", "web", "frame"]], layers: [["Ethernet", "to web's card", "active"], ["IP", "..., TTL 62"], ["TCP", "47592 to 80"], ["app", "GET /"]], say: "The last router can see web directly, so this time the frame is addressed to web itself." },
      { at: "web", layers: [["TCP", "47592 to 80", "active"], ["app", "GET /"]], say: "web unwraps in the opposite order. Ethernet: \"for my card\". IP: \"for my address\". Each header says what is inside it." },
      { at: "web", state: "done", layers: [["application", "GET / HTTP/1.1", "done"]], say: "TCP looks at port 80 and hands the text to the web server. It receives exactly what the browser wrote. Neither program knows how many cables were in between." },
    ],
  },
  readers: {
    group: "layers", label: "Who reads which header", nodes: PATH, links: PATH_LINKS,
    intro: "The same packet, and what each device looks at.",
    steps: [
      { at: "switch", layers: [["Ethernet", "read", "active"], ["IP", "ignored"], ["TCP", "ignored"], ["app", "ignored"]], say: "A switch works at layer 2. If a problem appears only between networks and never inside one, the switches are rarely to blame." },
      { at: "gw", layers: [["Ethernet", "replaced", "active"], ["IP", "read, TTL changed", "active"], ["TCP", "ignored"], ["app", "ignored"]], say: "A router works at layer 3. It does not care whether this is a web page or an email." },
      { at: "gw", layers: [["Ethernet", "replaced", "active"], ["IP", "read and rewritten", "active"], ["TCP", "ports read", "active"], ["app", "ignored"]], say: "A firewall, or a router that translates addresses, looks one layer further in, at the ports. So port 443 can be blocked while ping works." },
      { at: "web", layers: [["Ethernet", "read", "active"], ["IP", "read", "active"], ["TCP", "read", "active"], ["app", "read", "active"]], say: "Only the machines at the two ends read everything. If TLS or HTTP fails, look at the ends." },
    ],
  },

  /* Network cards ------------------------------------------------------ */
  cardin: {
    group: "card", label: "A packet comes in",
    nodes: { wire: { x: 60, y: 70, label: "cable" }, card: { x: 190, y: 70, label: "card" }, ring: { x: 330, y: 70, label: "ring", sub: "slots in memory" }, kernel: { x: 480, y: 70, label: "kernel" }, sock: { x: 610, y: 70, label: "socket", sub: "per program" }, app: { x: 720, y: 70, label: "program" } },
    links: [["wire", "card"], ["card", "ring"], ["ring", "kernel"], ["kernel", "sock"], ["sock", "app"]],
    intro: "What happens inside the computer when a frame arrives. Every arrow is a place where a packet can be lost, and each has its own counter.",
    steps: [
      { move: [["wire", "card", "signal"]], say: "The card turns the signal back into bits. This part of the chip is called the PHY." },
      { at: "card", say: "It adds up the check value at the end of the frame. If it is wrong, the frame is dropped and counted under errors, crc.", table: { title: "ip -s -s link show", rows: [["RX errors: crc", true], ["RX missed"], ["RX dropped"]] } },
      { at: "card", say: "Then the address: is it mine, or for everyone? If not, the card drops it silently, unless a program such as tcpdump has asked for everything (promiscuous mode)." },
      { move: [["card", "ring", "frame"]], say: "The card writes the frame straight into the computer's memory, into the next free slot of a circle of buffers called a ring. The CPU is not involved. This is DMA, direct memory access." },
      { at: "ring", say: "If all slots are full, the frame is lost here. That counter is called missed, and it means: the computer was too slow, the cable was fine.", table: { title: "ip -s -s link show", rows: [["RX errors: crc"], ["RX missed", true], ["RX dropped"]] } },
      { move: [["ring", "kernel", "wake up"]], say: "The card interrupts the CPU. The kernel does not handle one packet per interrupt: it turns the interrupt off and empties the ring in one go." },
      { at: "kernel", say: "The kernel reads the headers, one layer after another, and decides whose packet it is. A packet of a kind that nobody wants is counted as dropped.", table: { title: "ip -s -s link show", rows: [["RX errors: crc"], ["RX missed"], ["RX dropped", true]] } },
      { move: [["kernel", "sock", "data"]], say: "The contents wait in the socket's buffer until the program asks for them. If the program is slow, this fills up. In ss, it is the column Recv-Q." },
      { move: [["sock", "app", "read()"]], say: "The program calls read() and has its data. All of this took a few millionths of a second." },
    ],
  },
  cardout: {
    group: "card", label: "A packet goes out",
    nodes: { app: { x: 60, y: 70, label: "program" }, sock: { x: 180, y: 70, label: "socket", sub: "Send-Q" }, kernel: { x: 310, y: 70, label: "kernel" }, queue: { x: 440, y: 70, label: "queue", sub: "qdisc" }, card: { x: 580, y: 70, label: "card" }, wire: { x: 710, y: 70, label: "cable" } },
    links: [["app", "sock"], ["sock", "kernel"], ["kernel", "queue"], ["queue", "card"], ["card", "wire"]],
    intro: "The way out. The program writes 64 KB.",
    steps: [
      { move: [["app", "sock", "64 KB"]], say: "write() copies the data into the socket's buffer and returns. The program thinks that it is sent. It has only been accepted." },
      { move: [["sock", "kernel", "64 KB"]], say: "TCP decides how much may leave now, and puts one TCP header and one IP header in front of the whole 64 KB." },
      { at: "kernel", say: "That is far bigger than a frame may be. The kernel knows, and leaves the cutting to the card. This is called segmentation offload." },
      { move: [["kernel", "queue", "64 KB"]], say: "It waits its turn in the sending queue. Rules about who goes first live here. A deep queue on a slow line is the usual cause of lag." },
      { move: [["queue", "card", "64 KB"]], say: "The card copies it from memory." },
      { at: "card", say: "The card cuts it into about 45 frames and calculates every checksum itself. That is why a recording made on the sender shows huge packets and wrong checksums: tcpdump looks before the card has done its work." },
      { move: [["card", "wire", "1,500 at a time"]], say: "Out it goes, one frame after another." },
    ],
  },
  /* VLANs and bonds --------------------------------------------------- */
  vlansame: {
    group: "vlan", label: "Same VLAN, across the trunk",
    nodes: { pc1: { x: 70, y: 50, sub: "VLAN 10" }, pc2: { x: 70, y: 150, sub: "VLAN 20" }, s1: { x: 240, y: 100, label: "switch 1" }, s2: { x: 500, y: 100, label: "switch 2" }, pc3: { x: 690, y: 50, sub: "VLAN 10" }, pc4: { x: 690, y: 150, sub: "VLAN 20" } },
    links: [["pc1", "s1"], ["pc2", "s1"], ["s1", "s2", "trunk"], ["s2", "pc3"], ["s2", "pc4"]],
    intro: "Two switches, four machines, two separate networks. One cable between the switches carries both.",
    steps: [
      { move: [["pc1", "s1", "frame"]], layers: [["Ethernet", "to everyone"], ["ARP", "who has 10.0.10.13?"]], say: "pc1 sends an ordinary frame to everyone. It has never heard of VLANs." },
      { at: "s1", say: "The switch knows that this port belongs to VLAN 10. So the frame may go to other VLAN 10 ports and to the trunk. pc2 is on this switch too, and gets nothing." },
      { move: [["s1", "s2", "10"]], layers: [["Ethernet", "to everyone"], ["VLAN tag", "10", "active"], ["ARP", "who has 10.0.10.13?"]], say: "On the trunk, the switch adds four bytes: the tag, with the number 10. Otherwise the other switch could not tell which network it belongs to." },
      { at: "s2", say: "Switch 2 reads the tag and looks for ports in VLAN 10." },
      { move: [["s2", "pc3", "frame"]], layers: [["Ethernet", "to everyone"], ["ARP", "who has 10.0.10.13?"]], say: "It takes the tag off again and delivers. pc3 sees an ordinary frame. pc4 sees nothing, although its cable is in the same box.", mark: { pc3: "done" } },
    ],
  },
  vlancross: {
    group: "vlan", label: "From one VLAN to another",
    nodes: { pc1: { x: 80, y: 60, sub: "10.0.10.11" }, pc2: { x: 80, y: 170, sub: "10.0.20.12" }, sw: { x: 330, y: 115, label: "switch" }, rtr: { x: 620, y: 115, shape: "circle", label: "router", r: 32, sub: "10.0.10.1 and 10.0.20.1" } },
    links: [["pc1", "sw"], ["pc2", "sw"], ["sw", "rtr", "trunk"]],
    intro: "pc1 and pc2 are plugged into the same switch, but in different VLANs. pc1 pings pc2.",
    steps: [
      { at: "pc1", say: "10.0.20.12 is not in pc1's network, so pc1 gives the packet to its router. To pc1, pc2 could as well be on the moon." },
      { move: [["pc1", "sw", "ping"]], layers: [["Ethernet", "to the router"], ["IP", "10.0.10.11 to 10.0.20.12, TTL 64"]], say: "An untagged frame to the router's card." },
      { move: [["sw", "rtr", "10"]], layers: [["Ethernet", "to the router"], ["VLAN tag", "10", "active"], ["IP", "10.0.10.11 to 10.0.20.12, TTL 64"]], say: "The switch tags it with 10 and sends it up the trunk." },
      { at: "rtr", say: "The router has one cable and two virtual cards on it, eth0.10 and eth0.20. The packet comes in on the first. The routing table says that 10.0.20.x is on the second." },
      { move: [["rtr", "sw", "20"]], layers: [["Ethernet", "to pc2"], ["VLAN tag", "20", "active"], ["IP", "10.0.10.11 to 10.0.20.12, TTL 63", "active"]], say: "It goes back down the same cable with a different tag. The TTL is one lower: it was routed." },
      { move: [["sw", "pc2", "ping"]], layers: [["Ethernet", "to pc2"], ["IP", "10.0.10.11 to 10.0.20.12, TTL 63"]], mark: { pc2: "done" }, say: "Two machines in one box, and the traffic between them went through a router. This is the point of VLANs: the router can say no." },
    ],
  },
  bond: {
    group: "vlan", label: "Two cables as one",
    nodes: { a: { x: 90, y: 100, label: "server" }, h: { x: 260, y: 100, label: "hash", sub: "picks a cable" }, u: { x: 430, y: 55, label: "cable 1" }, d: { x: 430, y: 150, label: "cable 2" }, sw: { x: 640, y: 100, label: "switch" } },
    links: [["a", "h"], ["h", "u"], ["h", "d"], ["u", "sw"], ["d", "sw"]],
    intro: "A server has two 1 Gbit/s cables to a switch, joined into one. Three downloads are running.",
    steps: [
      { move: [["a", "h", "download A"]], say: "For every packet, the server calculates a number from the addresses and ports. The number decides the cable." },
      { move: [["h", "u", "A"]], say: "All packets of download A have the same addresses and ports, so they always take the same cable. If they took turns, they could overtake each other, and TCP would think that packets were lost." },
      { move: [["h", "d", "B"]], say: "Download B happens to land on cable 2. So does C." },
      { move: [["u", "sw", "A: 1000"], ["d", "sw", "B+C: 500 each"]], say: "So A runs at a full gigabit, and B and C share the other one. No single download can ever be faster than one cable." },
      { link: { "h~d": "warn", "d~sw": "warn" }, move: [["h", "u", "A+B+C"]], say: "Now cable 2 is pulled out. Within a second everything moves to cable 1. Slower, and nobody was disconnected. That is the main reason to do this." },
    ],
  },

  /* NAT --------------------------------------------------------------- */
  natout: {
    group: "nat", label: "Two machines, one address", nodes: { laptop: { x: 80, y: 50, sub: "192.168.10.20" }, desk: { x: 80, y: 150, sub: "192.168.10.30" }, gw: { x: 360, y: 100, shape: "circle", r: 32, label: "gw", sub: "outside: 203.0.113.2" }, web: { x: 660, y: 100, sub: "192.0.2.80" } },
    links: [["laptop", "gw"], ["desk", "gw"], ["gw", "web"]],
    intro: "Both machines have private addresses. The office has a single public one. Both want to talk to web at the same time.",
    steps: [
      { move: [["laptop", "gw", "SYN"]], layers: [["from", "192.168.10.20 : 40000", "active"], ["to", "192.0.2.80 : 80"]], say: "The laptop sends its packet. If web got it like this, it would answer to 192.168.10.20, which no router on the internet can find." },
      { at: "gw", layers: [["from", "203.0.113.2 : 40000", "active"], ["to", "192.0.2.80 : 80"]], table: { title: "gw's translation table", cols: 1, rows: [["192.168.10.20:40000 to 192.0.2.80:80    outside: port 40000", true]] }, say: "gw writes its own public address over the source, and makes a note of what it did." },
      { move: [["gw", "web", "SYN"]], say: "web sees a machine called 203.0.113.2. It will never hear of the laptop." },
      { move: [["desk", "gw", "SYN"]], layers: [["from", "192.168.10.30 : 40000", "active"], ["to", "192.0.2.80 : 80"]], say: "The desk happens to use the same port, 40000. If gw only changed the address, the two would look the same from outside." },
      { at: "gw", layers: [["from", "203.0.113.2 : 31503", "active"], ["to", "192.0.2.80 : 80"]], table: { title: "gw's translation table", cols: 1, rows: [["192.168.10.20:40000 to 192.0.2.80:80    outside: port 40000"], ["192.168.10.30:40000 to 192.0.2.80:80    outside: port 31503", true]] }, say: "So it changes the port as well, to one that is free. The port is what tells them apart." },
      { move: [["gw", "web", "SYN"]], say: "To web, these are two connections from one machine." },
      { move: [["web", "gw", "SYN-ACK"]], layers: [["from", "192.0.2.80 : 80"], ["to", "203.0.113.2 : 31503", "active"]], say: "An answer arrives for port 31503. Whose is it?" },
      { at: "gw", layers: [["from", "192.0.2.80 : 80"], ["to", "192.168.10.30 : 40000", "active"]], table: { title: "gw's translation table", cols: 1, rows: [["192.168.10.20:40000 to 192.0.2.80:80    outside: port 40000"], ["192.168.10.30:40000 to 192.0.2.80:80    outside: port 31503", true]] }, say: "The table says: the desk's. gw writes the original address and port back in." },
      { move: [["gw", "desk", "SYN-ACK"]], mark: { desk: "done" }, say: "The desk receives an answer to exactly what it sent. Neither end knows that anything was changed." },
    ],
  },
  natin: {
    group: "nat", label: "Someone knocks from outside", nodes: { files: { x: 90, y: 100, sub: "192.168.20.5" }, gw: { x: 370, y: 100, shape: "circle", r: 32, label: "gw", sub: "outside: 203.0.113.2" }, far: { x: 660, y: 100, label: "a stranger", sub: "198.51.100.66" } },
    links: [["files", "gw"], ["gw", "far"]],
    intro: "Now a machine on the internet wants to reach the file server in the office.",
    steps: [
      { move: [["far", "gw", "SYN"]], layers: [["from", "198.51.100.66 : 5555"], ["to", "203.0.113.2 : 22", "active"]], say: "It can only address the office's public address. 192.168.20.5 means nothing out there." },
      { at: "gw", state: "warn", table: { title: "gw's translation table", cols: 1, rows: [["nothing about 198.51.100.66"]] }, say: "gw looks for a note, and there is none, because nobody inside has talked to this machine. It does not know who the packet is for. It ends here." },
      { at: "gw", table: { title: "gw's translation table", cols: 1, rows: [["outside port 2222   always to 192.168.20.5:22", true]] }, say: "Someone adds a fixed line: whatever arrives at port 2222 is for the file server's port 22. This is port forwarding." },
      { move: [["far", "gw", "SYN"]], layers: [["from", "198.51.100.66 : 5556"], ["to", "203.0.113.2 : 2222", "active"]], say: "The stranger tries port 2222." },
      { at: "gw", layers: [["from", "198.51.100.66 : 5556"], ["to", "192.168.20.5 : 22", "active"]], say: "This time the destination is rewritten, not the source." },
      { move: [["gw", "files", "SYN"]], mark: { files: "done" }, say: "It works, and for everybody in the world. Whoever opens such a door has to guard what is behind it." },
    ],
  },
  nattime: {
    group: "nat", label: "Silence for too long", nodes: { laptop: { x: 90, y: 100, sub: "192.168.10.20" }, gw: { x: 370, y: 100, shape: "circle", r: 32, label: "gw", sub: "outside: 203.0.113.2" }, web: { x: 660, y: 100, label: "database", sub: "192.0.2.80" } },
    links: [["laptop", "gw"], ["gw", "web"]],
    intro: "A program on the laptop has an open connection to a database. It has just asked something, and now it goes quiet.",
    steps: [
      { at: "gw", table: { title: "gw's translation table", cols: 1, rows: [["192.168.10.20:40000 to 192.0.2.80:5432    last used: just now", true]] }, say: "gw has a note about this connection. Notes take up memory, so it deletes those that nobody uses." },
      { at: "gw", state: "warn", table: { title: "gw's translation table", cols: 1, rows: [["(empty)"]] }, say: "Half an hour of silence. The note is deleted. Nobody is told. Both ends still believe that they are connected." },
      { move: [["web", "gw", "data", "warn"]], say: "The database sends something. gw has no note, so the packet is dropped. The database repeats it for minutes, and then gives up." },
      { at: "laptop", say: "The laptop waits for an answer that will never come. The cure is a small message every minute or so, a keepalive, which keeps the note fresh." },
    ],
  },
  /* One to many ------------------------------------------------------- */
  ...cast(),
  /* BGP --------------------------------------------------------------- */
  ...bgp(),
};

function cast() {
  const nodes = { tv: { x: 130, y: 100, label: "camera", sub: "video, 5 Mbit/s" }, sw: { x: 350, y: 100, label: "switch" }, a: { x: 610, y: 40, label: "screen 1", sub: "watching" }, b: { x: 610, y: 100, label: "screen 2", sub: "watching" }, c: { x: 610, y: 165, label: "printer", sub: "not watching" }, r: { x: 350, y: 185, shape: "circle", label: "router" } };
  const links = [["tv", "sw"], ["sw", "a"], ["sw", "b"], ["sw", "c"], ["sw", "r"]];
  return {
    unicast: { group: "cast", label: "Unicast: one copy for each", nodes, links, intro: "A camera has a picture, and two screens want it.", steps: [
      { move: [["tv", "sw", "for 1"]], say: "The camera sends the picture to screen 1." },
      { move: [["sw", "a", "for 1"]], mark: { a: "done" }, say: "It arrives." },
      { move: [["tv", "sw", "for 2"]], say: "And then the same picture again, for screen 2." },
      { move: [["sw", "b", "for 2"]], mark: { b: "done" }, say: "Two screens cost the camera 10 Mbit/s. Two hundred would cost it a gigabit. But everybody who does not want it is left in peace.", note: ["The camera sends", "10 Mbit/s"] },
    ] },
    broadcast: { group: "cast", label: "Broadcast: to everybody", nodes, links, intro: "The camera sends each picture once, to the address that means everyone.", steps: [
      { move: [["tv", "sw", "for all"]], say: "One copy leaves the camera." },
      { move: [["sw", "a", "for all"], ["sw", "b", "for all"], ["sw", "c", "for all"], ["sw", "r", "for all"]], mark: { a: "done", b: "done", c: "warn", r: "warn" }, say: "The switch copies it to everyone. The printer has to look at 5 Mbit/s of pictures that it does not want. The router receives them and passes nothing on.", note: ["The camera sends", "5 Mbit/s"] },
    ] },
    multicast: { group: "cast", label: "Multicast: to those who asked", nodes, links, intro: "The camera sends to a group address, 239.1.2.3. No machine has this address. It is the name of a channel.", steps: [
      { move: [["a", "sw", "join"], ["b", "sw", "join"]], table: { title: "The switch's group table", cols: 1, rows: [["239.1.2.3    port of screen 1, port of screen 2", true]] }, say: "The screens say that they want this group. The message is called an IGMP report. A good switch listens in and takes notes." },
      { move: [["tv", "sw", "239.1.2.3"]], say: "The camera sends one copy, and does not know who is listening." },
      { move: [["sw", "a", "239.1.2.3"], ["sw", "b", "239.1.2.3"]], mark: { a: "done", b: "done" }, say: "The switch copies it only to the ports in its table. The printer gets nothing.", note: ["The camera sends", "5 Mbit/s"] },
      { move: [["b", "sw", "leave"]], mark: { b: undefined }, table: { title: "The switch's group table", cols: 1, rows: [["239.1.2.3    port of screen 1", true]] }, say: "Screen 2 is switched off and leaves the group. The camera notices nothing." },
    ] },
    anycast: { group: "cast", label: "Anycast: to one of several", nodes: { p: { x: 90, y: 60, label: "you", sub: "Lisbon" }, q: { x: 90, y: 150, label: "a friend", sub: "Tokyo" }, r1: { x: 280, y: 60, shape: "circle", label: "router" }, r2: { x: 280, y: 150, shape: "circle", label: "router" }, s1: { x: 580, y: 60, label: "server in Madrid", sub: "192.0.2.53", w: 140 }, s2: { x: 580, y: 150, label: "server in Osaka", sub: "192.0.2.53", w: 140 } },
      links: [["p", "r1"], ["q", "r2"], ["r1", "s1"], ["r2", "s2"], ["r1", "r2"]], intro: "Two servers on two continents have the same address. That looks like a mistake and is done on purpose.", steps: [
        { move: [["p", "r1", "to 192.0.2.53"]], say: "You send a question to 192.0.2.53." },
        { move: [["r1", "s1", "to 192.0.2.53"]], mark: { s1: "done" }, say: "The router knows two ways to that address, and takes the shorter one: Madrid." },
        { move: [["q", "r2", "to 192.0.2.53"]], say: "Your friend sends to the same address." },
        { move: [["r2", "s2", "to 192.0.2.53"]], mark: { s2: "done" }, say: "Their router takes the shorter way as well, and that is Osaka. Neither of you had to know that there are two." },
        { at: "s1", state: "warn", mark: { s1: "warn" }, link: { "r1~s1": "warn" }, say: "Madrid loses its power. Its router stops announcing the address." },
        { move: [["p", "r1", "to 192.0.2.53"]], say: "You send again." },
        { move: [["r1", "r2", "to 192.0.2.53"], ["r2", "s2", "to 192.0.2.53"]], say: "The packet goes to Osaka. Slower, and it works. This is how the root servers of DNS survive." },
      ] },
  };
}

function bgp() {
  const nodes = { office: { x: 90, y: 110, label: "office 65001", w: 126 }, north: { x: 320, y: 45, label: "north 65010", w: 126 }, south: { x: 320, y: 180, label: "south 65020", w: 126 }, harbor: { x: 590, y: 110, label: "harbor 65030", w: 126 } };
  const links = [["office", "north"], ["office", "south"], ["north", "harbor"], ["south", "harbor"], ["north", "south"]];
  const T = (rows) => ({ title: "What office has heard about 192.0.2.80", cols: 1, rows });
  return {
    bgplearn: { group: "bgp", label: "An announcement spreads", nodes, links, intro: "Four organisations, each with its own network and its own number. harbor owns the addresses 192.0.2.0/24 and wants to be found.", steps: [
      { move: [["harbor", "north", "192.0.2.0/24"], ["harbor", "south", "192.0.2.0/24"]], say: "harbor tells its neighbours: \"192.0.2.0/24 is reached through me. Path: 65030.\"" },
      { move: [["north", "office", "192.0.2.0/24"], ["north", "south", "192.0.2.0/24"]], table: T([["192.0.2.0/24   path 65010 65030", true]]), say: "north puts its own number in front and passes it on: \"path: 65010 65030\"." },
      { move: [["south", "office", "192.0.2.0/24"], ["south", "north", "192.0.2.0/24"]], table: T([["192.0.2.0/24   path 65010 65030", true], ["192.0.2.0/24   path 65020 65030"]]), say: "south does the same. office now knows two ways of the same length, and keeps both. With everything equal, a fixed rule decides: here, north." },
      { at: "north", say: "north also hears about harbor from south, with the path 65020 65030. That is longer than its own direct one, so it stays a spare." },
      { move: [["office", "north", "packet"], ["north", "harbor", "packet"]], mark: { harbor: "done" }, say: "Announcements travelled from right to left. Packets travel from left to right." },
    ] },
    bgpfail: { group: "bgp", label: "A cable breaks", nodes, links, intro: "office reaches harbor through north. Then an excavator cuts the cable between north and harbor.", steps: [
      { link: { "north~harbor": "warn" }, at: "north", say: "north no longer hears harbor. Its best path is gone, and it takes the spare: through south." },
      { move: [["north", "office", "new path"]], table: T([["192.0.2.0/24   path 65010 65020 65030"], ["192.0.2.0/24   path 65020 65030", true]]), say: "It tells office: \"path: 65010 65020 65030\". One longer than before, so for office, south is now better." },
      { move: [["office", "south", "packet"], ["south", "harbor", "packet"]], mark: { harbor: "done" }, say: "Traffic moves over. In the lab it took a few seconds. On the real internet, with many networks in a chain, it can take minutes." },
    ] },
    bgphijack: { group: "bgp", label: "A false announcement", nodes, links, intro: "Everything works. Then somebody at south makes a typing mistake. Or it is not a mistake.", steps: [
      { at: "south", state: "warn", say: "south announces: \"192.0.2.0/25 is reached through me. Path: 65020.\" That is the first half of harbor's block." },
      { move: [["south", "office", "192.0.2.0/25"], ["south", "north", "192.0.2.0/25"]], table: T([["192.0.2.0/24   path 65010 65030"], ["192.0.2.0/25   path 65020", "warn"]]), say: "The neighbours believe it. BGP has no way of asking who owns an address." },
      { at: "office", table: T([["192.0.2.0/24   path 65010 65030"], ["192.0.2.0/25   path 65020", "warn"]]), say: "Which line is used for 192.0.2.80? The longest prefix wins, and /25 is longer than /24. The path does not matter." },
      { move: [["office", "south", "packet", "warn"]], mark: { south: "warn" }, say: "The traffic for this half of harbor's block now ends at south, even what harbor's own router sends there. The other half works as before." },
      { at: "office", state: "done", mark: { south: undefined }, table: T([["192.0.2.0/24   path 65010 65030", true], ["192.0.2.0/25   path 65020   RPKI: invalid", "muted"]]), say: "The cure is a signed list of who may announce what, called RPKI. A network that checks it throws the false announcement away." },
    ] },
  };
}
