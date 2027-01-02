// How much may be on its way at once? A sender feels its way along a narrow
// cable with a queue in front of it. Same model as the program on the page.
import { Recorder, plot } from "./engine.js";

const W = 760;
const H = 400;
const CABLE = 40;
const TRIP = 50;
const ROUNDS = 90;

const SENDERS = {
  small: () => ({ w: 10, after() {} }),
  big: () => ({ w: 120, after() {} }),
  reno: () => ({ w: 1, limit: 1e9, after(lost) {
    if (lost) { this.limit = this.w = Math.max(2, Math.floor(this.w / 2)); return "Something was lost, so the sender halves its window."; }
    if (this.w < this.limit) { this.w = Math.min(this.w * 2, this.limit); return "Nothing was lost. It doubles."; }
    this.w += 1;
    return "Nothing was lost. One more.";
  } }),
  delay: () => ({ w: 1, best: Infinity, fast: true, after(lost, rtt) {
    this.best = Math.min(this.best, rtt);
    const q = this.w * (1 - this.best / rtt);
    if (this.fast && q < 1 && !lost) { this.w *= 2; return "The trip took no longer than before. It doubles."; }
    this.fast = false;
    if (q > 3 || lost) { this.w = Math.max(2, Math.floor(this.w - lost - q + 2)); return lost ? "The last doubling was too much for this queue. It steps back to what fits, and goes on carefully." : "The trip took longer, so packets are waiting in the queue. It steps back before anything is lost."; }
    if (q < 2) { this.w += 1; return "The queue is nearly empty. One more."; }
    return "A small queue. That is just right.";
  } }),
};

function draw(v) {
  const out = [];
  // the queue and the cable
  const qx = 150;
  const cap = v.room;
  const qh = Math.min(1, v.queue / cap);
  out.push({ k: "text", id: "sl", x: 20, y: 26, text: "Sender", anchor: "start", size: 13, variant: "title" });
  out.push({ k: "text", id: "sw", x: 20, y: 56, text: `window ${v.w}`, anchor: "start", size: 15, variant: "mono", state: "active" });
  out.push({ k: "edge", id: "e1", x1: 112, y1: 60, x2: qx - 6, y2: 60, arrow: true });
  out.push({ k: "text", id: "ql", x: qx, y: 26, text: `Queue in the router (${cap})`, anchor: "start", size: 13, variant: "title" });
  out.push({ k: "box", id: "q0", x: qx, y: 40, w: 230, h: 40, variant: "outline" });
  if (qh > 0) out.push({ k: "box", id: "q1", x: qx + 230 * (1 - qh), y: 40, w: 230 * qh, h: 40, state: v.lost ? "warn" : "compare" });
  out.push({ k: "text", id: "q2", x: qx + 115, y: 60, text: v.lost ? `full, ${v.lost} lost` : `${v.queue} waiting`, size: 13, variant: "mono" });
  out.push({ k: "text", id: "cl", x: 420, y: 26, text: `Narrow cable (${CABLE} packets fit)`, anchor: "start", size: 13, variant: "title" });
  out.push({ k: "box", id: "c0", x: 420, y: 50, w: 300, h: 20, variant: "outline" });
  const used = Math.min(1, v.sentW / CABLE);
  out.push({ k: "box", id: "c1", x: 420, y: 50, w: Math.max(2, 300 * used), h: 20, state: "done" });
  out.push({ k: "text", id: "c2", x: 570, y: 84, text: `${Math.round(used * 100)} % used`, size: 12, variant: "muted" });
  const maxW = Math.max(CABLE + v.room, 60, ...v.hist.map((h) => h.w)) * 1.12;
  const p1 = plot({ id: "p1", x: 56, y: 134, w: 300, h: 180, xDomain: [0, ROUNDS], yDomain: [0, maxW], xLabel: "round trips", yLabel: "Window, packets", ticks: 3, format: Math.round });
  const maxT = TRIP * (1 + v.room / CABLE) * 1.1 + 10;
  const p2 = plot({ id: "p2", x: 436, y: 134, w: 300, h: 180, xDomain: [0, ROUNDS], yDomain: [0, maxT], xLabel: "round trips", yLabel: "What a ping would show, ms", ticks: 3, format: Math.round });
  out.push(...p1.prims, ...p2.prims);
  out.push({ k: "edge", id: "full", x1: p1.sx(0), y1: p1.sy(CABLE), x2: p1.sx(ROUNDS), y2: p1.sy(CABLE), state: "done", dashed: true });
  out.push({ k: "text", id: "fulls", x: p1.sx(ROUNDS), y: p1.sy(CABLE) + 13, text: "cable is full", anchor: "end", size: 11, state: "done" });
  const line = (pl, key) => v.hist.map((h, i) => [pl.sx(i), pl.sy(Math.min(h[key], key === "w" ? maxW : maxT))]);
  if (v.hist.length > 1) out.push({ k: "path", id: "l1", points: line(p1, "w"), state: "active" }, { k: "path", id: "l2", points: line(p2, "rtt"), state: "compare" });
  v.hist.forEach((h, i) => { if (h.lost) out.push({ k: "dot", id: `x${i}`, x: p1.sx(i), y: p1.sy(Math.min(h.w, maxW)), r: 4, state: "warn" }); });
  return out;
}

export default {
  title: "How fast may I send?",
  size: [W, H - 40],
  layout: "wide",
  legend: [["active", "window"], ["compare", "waiting in the queue"], ["done", "on the cable"], ["warn", "lost"]],
  fields: [
    { name: "who", label: "Sender", type: "select", value: "reno", options: [{ value: "small", label: "always 10" }, { value: "big", label: "always 120" }, { value: "reno", label: "until something is lost" }, { value: "delay", label: "until it takes longer" }] },
    { name: "room", label: "Queue", type: "select", value: "20", options: [{ value: "4", label: "tiny" }, { value: "20", label: "sensible" }, { value: "200", label: "far too big" }] },
  ],
  setup(p) {
    const room = Number(p.room);
    const s = SENDERS[p.who]();
    const v = { room, w: s.w, sentW: 0, queue: 0, lost: 0, hist: [] };
    const rec = new Recorder(() => draw({ ...v, hist: v.hist.slice() }));
    rec.snap(`${CABLE} packets fit on the cable during one round trip of ${TRIP} ms. Whatever is sent beyond that waits in the queue, and what does not fit there is thrown away.`);
    let good = 0;
    let time = 0;
    for (let r = 0; r < ROUNDS; r++) {
      const w = s.w;
      const lost = Math.max(0, w - CABLE - room);
      const queue = Math.max(0, w - lost - CABLE);
      const rtt = TRIP * (1 + queue / CABLE);
      good += w - lost;
      time += rtt;
      Object.assign(v, { w, sentW: w, queue, lost });
      v.hist.push({ w, rtt, lost });
      const said = s.after(lost, rtt);
      const text = said || (p.who === "small" ? "Ten packets, and then it waits for the answers. The cable is mostly empty." : lost ? `It sends 120, whatever happens. ${lost} of them are thrown away and have to be sent again.` : "It sends 120, whatever happens. The queue never gets empty, so everybody waits.");
      if (r < 14 || r % 3 === 0 || lost) rec.snap(`${lost ? `${lost} packets did not fit. ` : ""}${text}`, { panels: [{ label: "Round trip", value: `${Math.round(rtt)} ms` }, { label: "Cable used so far", value: `${Math.min(100, Math.round((good / time) * (TRIP / CABLE) * 100))} %` }] });
    }
    return { state: {}, frames: rec.frames };
  },
};
