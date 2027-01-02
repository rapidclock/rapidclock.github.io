// Where the time of one download goes: name, connection, waiting for the first
// byte, the file itself. Six recordings from the lab (netlab.sh), each a file of
// 2 MB fetched with curl -w, next to the same download in a healthy network.
import { Recorder } from "./engine.js";

const W = 760;
// [name known, connected, first byte, finished] in seconds, as curl reported them.
const HEALTHY = [0.037, 0.078, 0.109, 0.512];
const CASES = {
  dns: { label: "The first name server is dead", t: [3.187, 3.234, 3.297, 3.94], big: 0, look: "The name alone takes three seconds. The program asks the dead name server first, waits, and only then asks the second one. After that everything is quick.", next: "dig, and take the dead one out of the list" },
  far: { label: "The server is far away", t: [0.085, 0.239, 0.409, 1.534], big: 3, look: "Connecting takes one round trip and the first byte another one: 150 ms each instead of 30. The file needs many round trips too, because TCP starts slowly. Nothing is broken. It is far.", next: "Fewer round trips: reuse connections, or a copy of the file nearby" },
  think: { label: "The server is thinking", t: [0.052, 0.08, 1.924, 2.409], big: 2, look: "Connected in one round trip, so the network is quick. Then nothing happens for almost two seconds, and after that the file comes at full speed. In between, the program on the server was working.", next: "The server's log and its database. The network is innocent" },
  thin: { label: "The line is narrow", t: [0.1, 0.158, 0.262, 4.467], big: 3, look: "All the beginnings are quick. Only the file itself takes long, evenly, at 4 megabits per second. The line is simply full.", next: "iperf3 in both directions, to know what the line can carry" },
  queue: { label: "Somebody else fills the same line", t: [0.087, 0.553, 1.068, 13.523], big: 3, look: "Now everything is slow, connecting too. One round trip takes 470 ms instead of 30. The packets wait in the queue behind somebody else's download, and afterwards the two share the line.", next: "ping while it happens, then a fair queue (tc)" },
  loss: { label: "The line loses packets", t: [0.049, 0.08, 0.115, 5.938], big: 3, look: "Connecting is quick and the round trip is normal, but the file crawls. TCP takes every lost packet for a sign of a traffic jam, and brakes.", next: "mtr, last line; then find where the loss begins" },
};
const PARTS = [["name", "path"], ["connect", "new"], ["first byte", "active"], ["the file", "done"]];
const X = 20;
const L = W - 40;

const pieces = (t) => t.map((v, i) => v - (i ? t[i - 1] : 0));
const fmt = (s) => (s < 0.995 ? `${Math.round(s * 1000)} ms` : `${s.toFixed(1)} s`);

function row(id, t, y, max, upto, title) {
  const out = [{ k: "text", id: `${id}-t`, x: X, y: y - 12, text: title, anchor: "start", size: 13, variant: "title" }];
  let x = X;
  pieces(t).forEach((d, i) => {
    if (i > upto) return;
    const w = Math.max(1.5, (d / max) * L);
    out.push({ k: "box", id: `${id}-${i}`, x, y, w, h: 34, state: PARTS[i][1] });
    if (w > 58) out.push({ k: "text", id: `${id}-v${i}`, x: x + w / 2, y: y + 17, text: fmt(d), size: 12, variant: "mono" });
    x += w;
  });
  return out;
}

export default {
  title: "Where does the time go?",
  size: [W, 246],
  layout: "wide",
  legend: PARTS.map(([n, s]) => [s, n]),
  fields: [{ name: "why", label: "What is wrong", type: "select", value: "dns", options: Object.entries(CASES).map(([value, c]) => ({ value, label: c.label })) }],
  actions: [{ id: "run", label: "Download", primary: true }],
  setup(params) {
    const c = CASES[params.why] || CASES.dns;
    const max = c.t[3];
    const parts = pieces(c.t);
    const good = pieces(HEALTHY);
    const draw = ({ upto }) => {
      const out = [...row("h", HEALTHY, 34, max, 3, `Healthy: ${fmt(HEALTHY[3])}`), ...row("c", c.t, 104, max, upto, `${c.label}: ${upto < 3 ? "…" : fmt(max)}`)];
      PARTS.forEach(([n, st], i) => {
        const cx = X + (i + 0.5) * (L / 4);
        const slow = i <= upto && parts[i] > 2.5 * good[i] && parts[i] - good[i] > 0.1;
        out.push(
          { k: "text", id: `n${i}`, x: cx, y: 178, text: n, size: 13, variant: "title", state: st },
          { k: "text", id: `g${i}`, x: cx, y: 200, text: `healthy ${fmt(good[i])}`, size: 12.5, variant: "muted" },
          { k: "text", id: `s${i}`, x: cx, y: 222, text: i <= upto ? `here ${fmt(parts[i])}` : "", size: 13, variant: "mono", state: slow ? "warn" : undefined },
        );
      });
      return out;
    };
    const rec = new Recorder(draw);
    rec.snap("A file of 2 megabytes, in a healthy network and in this one. Both bars use the same scale. Which piece will be too long?", { upto: -1 });
    ["The name is looked up.", "The connection is made. This is exactly one round trip.", "The question goes there and the first byte comes back: one more round trip, plus the time that the server needs.", "The file itself arrives."].forEach((say, i) => {
      const slow = parts[i] > 2.5 * good[i] && parts[i] - good[i] > 0.1;
      rec.snap(`${say} ${slow ? `Here it takes ${fmt(parts[i])} instead of ${fmt(good[i])}.` : "About as quick as usual."}`, { upto: i });
    });
    rec.snap(c.look, { upto: 3, panels: [{ label: "longest piece", value: PARTS[c.big][0], state: "compare" }, { label: "next step", value: c.next }] });
    return { state: {}, frames: rec.frames };
  },
};
