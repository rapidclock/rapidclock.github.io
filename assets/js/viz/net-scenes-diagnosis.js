// Stories for the diagnosis pages: a map that fills up command by command
// (recorded in the lab), and how to read a drawing that somebody hands you.
// Same format as net-scenes.js. `hide` lists nodes that are not known yet, and
// a step's `show` reveals them. A link or box appears with its `needs` or its ends.

export const DIAGNOSIS = {
  discover: {
    group: "map", label: "One laptop, nine commands",
    legend: [["active", "look here"], ["done", "known"], ["compare", "a packet"], ["path", "a way already used"], ["warn", "unknown, or broken"]],
    nodes: {
      me: { x: 74, y: 64, label: "laptop", sub: "?" }, desk: { x: 74, y: 160, label: "a machine", sub: "192.168.10.30" }, sw: { x: 196, y: 112, label: "?", sub: "a switch?" },
      gw: { x: 318, y: 112, label: "router", sub: "192.168.10.1" }, files: { x: 318, y: 226, label: "files", sub: "192.168.20.5" },
      isp1: { x: 450, y: 112, label: "router", sub: "203.0.113.1" }, isp2: { x: 568, y: 112, label: "router", sub: "198.51.100.2" },
      web: { x: 706, y: 64, label: "web", sub: "192.0.2.80" }, dns: { x: 706, y: 160, label: "resolver", sub: "192.0.2.53" },
    },
    links: [["me", "sw"], ["desk", "sw"], ["sw", "gw"], ["gw", "files"], ["gw", "isp1"], ["isp1", "isp2"], ["isp2", "web"], ["isp2", "dns"]],
    boxes: [{ x: 12, y: 26, w: 242, h: 176, label: "192.168.10.0/24", needs: "me2" }, { x: 262, y: 188, w: 112, h: 80, label: "192.168.20.0/24", needs: "files" }],
    hide: ["desk", "sw", "gw", "files", "isp1", "isp2", "web", "dns", "me2"],
    intro: "You get a laptop and a cable. Nobody has a drawing of this network, and the person who built it has left. So far you know one thing: here you are.",
    steps: [
      { at: "me", show: ["me2"], subs: { me: "192.168.10.20" }, table: { title: "laptop$ ip -br addr", rows: [["eth0   UP   192.168.10.20/24 2001:db8:10::20/64", true]] }, say: "Who am I? The part /24 also tells you how big this network is: everything from 192.168.10.1 to .254 is next door. And there is IPv6." },
      { at: "gw", show: ["gw", "sw"], mark: { me: "done", sw: "warn" }, table: { cols: 1, title: "laptop$ ip route", rows: [["default via 192.168.10.1 dev eth0", true], ["192.168.10.0/24 dev eth0"]] }, say: "Where is the exit? The first router is found. Something must connect us, but it has no address and does not show itself. Draw it with a question mark." },
      { at: "gw", table: { cols: 1, title: "laptop$ cat /etc/resolv.conf", rows: [["nameserver 192.168.10.1", true], ["search harbor.internal"]] }, note: ["The router also", "answers names"], say: "Who answers names? The router does this too. And the company calls its inside harbor.internal. This will help you to guess names." },
      { at: "desk", show: ["desk"], mark: { gw: "done" }, table: { title: "laptop$ nmap -sn 192.168.10.0/24", rows: [["gw.harbor.internal (192.168.10.1)   02:00:00:00:10:01"], ["192.168.10.30                       02:00:00:00:10:30", true], ["192.168.10.20"]] }, say: "Who else is here? One more machine. A scan shows only those that are awake: the phone on the office map is switched off, and you will not find it today." },
      { move: [["me", "sw", ""], ["sw", "gw", ""], ["gw", "isp1", ""], ["isp1", "isp2", ""], ["isp2", "web", ""]], show: ["isp1", "isp2", "web"], mark: { desk: "done", isp1: "active", isp2: "active", web: "active" }, table: { cols: 1, title: "laptop$ traceroute -n 192.0.2.80", rows: [["1  192.168.10.1    7.455 ms"], ["2  203.0.113.1    12.175 ms", true], ["3  198.51.100.2   25.999 ms", true], ["4  192.0.2.80     27.932 ms", true]] }, say: "What lies behind the exit? Each line is one router further. Line 2 is no private address any more, so our network ends between 1 and 2. Between 2 and 3 the time jumps: that is a long cable." },
      { move: [["me", "sw", ""], ["sw", "gw", ""], ["gw", "files", ""]], show: ["files"], mark: { isp1: "done", isp2: "done", web: "done", files: "active" }, table: { cols: 1, title: "laptop$ traceroute -n files.harbor.internal", rows: [["1  192.168.10.1   1.121 ms"], ["2  192.168.20.5   2.401 ms", true]] }, say: "Ann mentions a file server called 'files'. It lies behind the same router, but not on our cable. So the router has a third leg with a second network." },
      { at: "dns", show: ["dns"], mark: { files: "done" }, table: { title: "laptop$ dig +short -x ADDRESS", rows: [["192.168.10.1   gw.harbor.internal."], ["192.0.2.80     web.harbor.example."], ["192.0.2.53     resolver.isp2.example.", true]] }, say: "Ask for the names of the numbers. They were given by people, so they say what the machines are for. This one belongs to the provider." },
      { mark: { dns: "done", files: "active", web: "active" }, subs: { files: "ssh", web: "http, https" }, table: { title: "laptop$ nmap -F 192.168.20.5   and   192.0.2.80", rows: [["192.168.20.5   22/tcp   open   ssh", true], ["192.0.2.80     80/tcp   open   http", true], ["192.0.2.80     443/tcp  open   https", true]] }, say: "And what do they do? The open ports tell you. Do this only with machines that you are responsible for." },
      { mark: { files: "done", web: "done", sw: "warn" }, table: { title: "Still open", rows: [["Is '?' one switch or several? Where does each cable go?", "warn"], ["Is there a second way out?", "warn"], ["What was switched off today?", "warn"]] }, say: "Ten minutes, and you have a map. The most valuable part are the question marks: now you know what to ask. The switch itself would tell you the rest, or its LLDP messages." },
    ],
  },
  read: {
    group: "map", label: "A drawing, read in two minutes",
    nodes: {
      net: { x: 390, y: 34, shape: "circle", r: 38, label: "internet" }, r1: { x: 300, y: 112, label: "router 1" }, r2: { x: 480, y: 112, label: "router 2" },
      c1: { x: 300, y: 190, label: "core 1" }, c2: { x: 480, y: 190, label: "core 2" },
      a1: { x: 120, y: 268, label: "floor 1", sub: "48 people" }, a2: { x: 390, y: 268, label: "floor 2", sub: "40 people" }, s: { x: 660, y: 268, label: "servers", sub: "files, mail" },
    },
    links: [["net", "r1"], ["net", "r2"], ["r1", "c1"], ["r2", "c2"], ["c1", "c2"], ["a1", "c1"], ["a1", "c2"], ["a2", "c1"], ["s", "c1"], ["s", "c2"]],
    intro: "Somebody hands you this drawing. Don't read it from the top left to the bottom right. Ask it six questions, always the same ones.",
    steps: [
      { mark: { net: "active", r1: "active", r2: "active" }, say: "1. Where is the edge? Find the internet, and the boxes that touch it. Everything that comes in or goes out passes here. This is where NAT and the firewall are, or should be. Here there are two ways out." },
      { mark: { net: undefined, r1: "active", r2: "active", c1: "active", c2: "active" }, table: { title: "Networks", rows: [["floor 1   10.1.0.0/24"], ["floor 2   10.2.0.0/24"], ["servers   10.9.0.0/24"], ["routers   10.0.0.0/29"]] }, say: "2. Where does one network end and the next begin? Look for the prefixes. Boxes that connect several of them are routers, whatever the label says. Here the two cores route between the floors." },
      { mark: { r1: undefined, r2: undefined, c1: undefined, c2: undefined, a1: "active", s: "active" }, move: [["a1", "c1", "to files"], ["c1", "s", "to files"]], say: "3. Follow one packet inside, with your finger. From floor 1 to the file server: up to a core, down to the servers. Count the boxes. They are your list of suspects if exactly this does not work." },
      { mark: { a1: "active", s: undefined, net: "active" }, move: [["a1", "c1", "to web"], ["c1", "r1", "to web"], ["r1", "net", "to web"]], say: "4. And one packet to the outside. What do the two ways have in common? Only floor 1 and core 1. If both are dead at once, begin there." },
      { clear: true, mark: { a1: undefined, net: undefined, c1: "warn" }, link: { "r1~c1": "warn", "c1~c2": "warn", "a1~c1": "warn", "a2~c1": "warn", "s~c1": "warn" }, table: { title: "Core 1 is gone", rows: [["floor 1: goes through core 2", "done"], ["servers: go through core 2", "done"], ["floor 2: cut off, all 40 people", "warn"]] }, say: "5. Take something away. Put your thumb on core 1. Floor 1 and the servers have a second cable. Floor 2 does not. In a drawing full of pairs, look for the one line that is alone." },
      { mark: { c1: undefined }, link: { "r1~c1": undefined, "c1~c2": undefined, "a1~c1": undefined, "a2~c1": undefined, "s~c1": undefined }, table: { title: "Not in the drawing", rows: [["Who drew it, and when?", "warn"], ["Do both lines to the internet lie in the same pipe?", "warn"], ["Which of the double cables is switched off by the switches?", "warn"], ["What do the firewall rules say?", "warn"]] }, say: "6. What is missing? No drawing is complete, and most are old. Check two or three points with commands before you rely on it." },
    ],
  },
};
