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
};
