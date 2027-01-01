// Stories for the pages about services: proxies on both sides of a line.
// Same format as net-scenes.js.

const OFFICE = {
  nodes: {
    kiosk: { x: 74, y: 108, label: "kiosk", sub: "192.168.10.50" }, proxy: { x: 330, y: 108, label: "proxy", sub: "192.168.20.5 : 3128", w: 130 },
    dns: { x: 640, y: 46, label: "name server" }, web: { x: 640, y: 170, label: "web server", sub: "192.0.2.80", w: 110 },
  },
  links: [["kiosk", "proxy"], ["proxy", "dns"], ["proxy", "web"]],
};

export const SERVICES = {
  proxyhttp: {
    group: "proxy", label: "A page with http://", ...OFFICE,
    intro: "The router lets nothing of kiosk out. So there is no line from kiosk to the web server, only one to the proxy.",
    steps: [
      { at: "kiosk", say: "curl on kiosk wants http://www.harbor.example/menu. Somebody has told it: ask 192.168.20.5, port 3128. So this is where it opens its TCP connection. It does not look the name up." },
      { move: [["kiosk", "proxy", "GET http://…/menu"]], layers: [["to", "192.168.20.5 : 3128"], ["first line", "GET http://www.harbor.example/menu HTTP/1.1", "active"]], say: "The first line holds the whole address, not only the path. The proxy fetches pages from every server in the world, so /menu alone would tell it nothing." },
      { at: "proxy", table: { title: "The proxy's rules", cols: 1, rows: [["only ports 80 and 443"], ["no games"], ["the office may", true], ["everybody else: no"]] }, say: "May this visitor have this page? The proxy goes through its rules from top to bottom.", note: ["Refused here?", "403, and the web server never hears of it"] },
      { move: [["proxy", "dns", "www.harbor.example?"], ["dns", "proxy", "192.0.2.80"]], say: "Now the proxy looks up the name. That is why a kiosk without any name server can still show web pages." },
      { move: [["proxy", "web", "GET /menu"]], layers: [["from", "the proxy", "active"], ["to", "192.0.2.80 : 80"], ["first line", "GET /menu HTTP/1.1"]], say: "A second TCP connection, with its own ports and its own sequence numbers. The web server sees the proxy's address and an ordinary question." },
      { move: [["web", "proxy", "200"], ["proxy", "kiosk", "200"]], mark: { kiosk: "done" }, say: "The answer comes back in two hops. The proxy has read every word of it. It may keep a copy for the next visitor who asks." },
    ],
  },
  proxyconnect: {
    group: "proxy", label: "A page with https://", ...OFFICE,
    intro: "The same kiosk, the same proxy. But this time the page is behind TLS.",
    steps: [
      { move: [["kiosk", "proxy", "CONNECT"]], layers: [["to", "192.168.20.5 : 3128"], ["first line", "CONNECT www.harbor.example:443 HTTP/1.1", "active"]], say: "This is a different kind of question: please connect me with www.harbor.example, port 443. No path, because that is a secret between kiosk and the web server." },
      { at: "proxy", say: "The proxy can still decide by name and port. This is all it will ever learn.", note: ["Refused here?", "CONNECT tunnel failed, response 403"] },
      { move: [["proxy", "dns", "www.harbor.example?"], ["dns", "proxy", "192.0.2.80"], ["proxy", "web", "TCP"]], say: "It looks up the name and opens a TCP connection to port 443." },
      { move: [["proxy", "kiosk", "200 Connection established"]], say: "\"You are connected.\" From now on the proxy does not read any more. It lifts bytes from one connection over to the other, in both directions." },
      { move: [["kiosk", "proxy", "TLS"], ["proxy", "web", "TLS"], ["web", "proxy", "certificate"], ["proxy", "kiosk", "certificate"]], say: "Through this tunnel, kiosk and the web server shake hands. kiosk checks the web server's own certificate. The proxy could not forge it." },
      { move: [["kiosk", "proxy", "#8f1c…"], ["proxy", "web", "#8f1c…"], ["web", "proxy", "#22a7…"], ["proxy", "kiosk", "#22a7…"]], mark: { kiosk: "done" }, table: { title: "What the proxy's log can say", cols: 1, rows: [["who: 192.168.10.50"], ["name and port: www.harbor.example:443"], ["when, and how many bytes"], ["which page: ?", "warn"]] }, say: "The page itself passes as noise. The log has a name, a time and a number of bytes." },
    ],
  },
  proxyopen: {
    group: "proxy", label: "A filter that opens TLS", ...OFFICE,
    intro: "Some companies want to look for viruses inside TLS. That only works if there are two TLS connections instead of one.",
    steps: [
      { move: [["kiosk", "proxy", "CONNECT"], ["proxy", "kiosk", "200 Connection established"]], say: "It begins like before. kiosk believes that it is connected with the web server." },
      { move: [["proxy", "web", "TLS"], ["web", "proxy", "certificate"]], mark: { web: "done" }, say: "But the filter shakes hands with the web server itself, and checks its certificate." },
      { move: [["proxy", "kiosk", "certificate"]], layers: [["name", "www.harbor.example"], ["signed by", "Harbor Office Filter", "active"]], say: "For kiosk, it writes a new certificate with the same name in the same second. The signature under it is the filter's own." },
      { at: "kiosk", state: "warn", say: "Does kiosk trust the Harbor Office Filter? If the company has put the filter's certificate into the machine's list, yes. If not, every page ends with a certificate error. Programs that bring a list of their own fail even on a machine that has been prepared.", note: ["Works in the browser,", "fails in the program"] },
      { move: [["kiosk", "proxy", "GET /menu"], ["proxy", "web", "GET /menu"], ["web", "proxy", "200"], ["proxy", "kiosk", "200"]], mark: { proxy: "warn" }, say: "Between the two TLS connections, inside the filter, everything is readable: paths, passwords, answers. This is what one agrees to with such a filter. And it is how you can tell: look who has signed." },
    ],
  },
  proxyreverse: {
    group: "proxy", label: "A proxy on the server's side",
    nodes: {
      v: { x: 74, y: 108, label: "visitor", sub: "203.0.113.2" }, front: { x: 330, y: 108, label: "web server", sub: "192.0.2.80 : 443", w: 130 },
      app: { x: 640, y: 108, label: "program", sub: "127.0.0.1 : 8080", w: 120 },
    },
    links: [["v", "front"], ["front", "app"]], boxes: [{ x: 232, y: 40, w: 500, h: 136 }],
    intro: "Now the owner of the server has put the proxy there. The visitor has no setting for it and does not know that it exists.",
    steps: [
      { move: [["v", "front", "GET /app/pay"]], layers: [["to", "192.0.2.80 : 443"], ["inside TLS", "GET /app/pay, Host: www.harbor.example"]], say: "The name leads straight to the proxy. For the visitor, it is the web server." },
      { move: [["front", "app", "GET /pay"]], layers: [["from", "127.0.0.1", "active"], ["no TLS any more", "GET /pay, Host: www.harbor.example", "active"]], say: "Behind it, a second connection. This proxy passes on the name of the site, and nothing else. So the program sees a visitor called 127.0.0.1, who comes without TLS. Both are wrong, and nobody has lied." },
      { move: [["app", "front", "302 go to https://"], ["front", "v", "302"]], mark: { app: "warn" }, say: "\"No payment without TLS\", says the program, and sends the visitor to the https:// address. But that is where the visitor has come from. They ask again, and get the same answer, for ever." },
      { move: [["v", "front", "GET /app/pay"], ["front", "app", "GET /pay + 3 lines"]], layers: [["Host", "www.harbor.example", "active"], ["X-Forwarded-Proto", "https", "active"], ["X-Forwarded-For", "203.0.113.2", "active"]], say: "The cure: the proxy writes down what it knows, and what the second connection has swallowed. Who asked, for which site, and over TLS or not." },
      { move: [["app", "front", "200"], ["front", "v", "200"]], mark: { v: "done", app: "done" }, say: "The program reads these three lines instead of asking its own socket. The circle is broken." },
    ],
  },
};
