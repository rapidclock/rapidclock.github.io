// A space-time diagram: distance across, time down. Each packet is a slanted
// band. Its height is how long the sender needs to push it out (size divided
// by speed); its slant is how long the signal needs to travel. A router in the
// middle has to receive a whole packet before it can pass it on.
import { Recorder } from "./engine.js";

const W = 760;
const H = 420;
const X = [130, 380, 630];
const TOP = 56;
const BOTTOM = H - 22;

const SIZES = { small: { bytes: 100, count: 1, name: "one 100-byte question" }, page: { bytes: 1500, count: 8, name: "a 12 KB page in 8 packets" }, whole: { bytes: 12000, count: 1, name: "the same 12 KB in one piece" } };
const SPEEDS = { fast: 100, slow: 5 };
const FAR = { near: 0.2, far: 5 };

function plan(p) {
  const { bytes, count } = SIZES[p.what];
  const push = [100, SPEEDS[p.speed]].map((mbit) => (bytes * 8) / (mbit * 1000)); // ms
  const travel = [0.2, FAR[p.distance]];
  const rows = [];
  let free1 = 0;
  let free2 = 0;
  for (let i = 0; i < count; i++) {
    const s1 = free1;
    free1 = s1 + push[0];
    const arrived = s1 + push[0] + travel[0];
    const s2 = Math.max(arrived, free2);
    free2 = s2 + push[1];
    rows.push({ i, s1, arrived, s2, end: s2 + push[1] + travel[1], waited: s2 - arrived });
  }
  return { rows, push, travel, total: rows[rows.length - 1].end };
}

const ms = (v) => `${v < 10 ? Math.round(v * 100) / 100 : Math.round(v * 10) / 10} ms`;

function draw(p, d, shown, half) {
  const scale = (BOTTOM - TOP) / (d.total * 1.04);
  const y = (t) => TOP + t * scale;
  const out = [];
  ["laptop", "router", "web"].forEach((n, i) => out.push(
    { k: "edge", id: `v${i}`, x1: X[i], y1: TOP - 8, x2: X[i], y2: BOTTOM, state: "muted" },
    { k: "node", id: n, shape: "rect", x: X[i], y: 26, w: 72, h: 28, label: n },
  ));
  const band = (id, xa, xb, start, push, travel, state) => ({ k: "path", id, closed: true, fill: true, width: 1.5, state, points: [[xa, y(start)], [xb, y(start + travel)], [xb, y(start + travel + push)], [xa, y(start + push)]] });
  const step = d.total > 20 ? 10 : d.total > 8 ? 2 : d.total > 2 ? 1 : 0.2;
  for (let t = 0; t <= d.total * 1.02; t += step) out.push({ k: "text", id: `t${Math.round(t * 100)}`, x: 20, y: y(t), text: `${Math.round(t * 10) / 10} ms`, anchor: "start", size: 11, variant: "muted" });
  d.rows.slice(0, shown).forEach((r) => {
    const last = r.i === shown - 1;
    out.push(band(`a${r.i}`, X[0], X[1], r.s1, d.push[0], d.travel[0], last && half ? "active" : "path"));
    if (!last || !half) {
      out.push(band(`b${r.i}`, X[1], X[2], r.s2, d.push[1], d.travel[1], last ? "active" : "path"));
      if (r.waited > 0.05) out.push({ k: "edge", id: `w${r.i}`, x1: X[1] + 8, y1: y(r.arrived), x2: X[1] + 8, y2: y(r.s2), state: "warn", dashed: true });
    }
  });
  return out;
}

export default {
  title: "Where the time goes",
  size: [W, H],
  layout: "wide",
  legend: [["active", "this packet"], ["path", "already sent"], ["warn", "waiting in the router's queue"]],
  fields: [
    { name: "what", label: "Send", type: "select", value: "page", options: Object.entries(SIZES).map(([value, s]) => ({ value, label: s.name })) },
    { name: "speed", label: "Second cable", type: "select", value: "slow", options: [{ value: "slow", label: "slow: 5 Mbit/s" }, { value: "fast", label: "fast: 100 Mbit/s" }] },
    { name: "distance", label: "Its length", type: "select", value: "near", options: [{ value: "near", label: "40 km" }, { value: "far", label: "1,000 km" }] },
  ],
  runLabel: "Send",
  setup(p) {
    const d = plan(p);
    let shown = 0;
    let half = false;
    const rec = new Recorder(() => draw(p, d, shown, half));
    const panel = (t) => [{ label: "Clock", value: ms(t) }];
    rec.snap(`Time runs down. The first cable is 100 Mbit/s and 40 km long. The second is ${SPEEDS[p.speed]} Mbit/s and ${p.distance === "far" ? "1,000" : "40"} km long.`, { panels: panel(0) });
    const detail = Math.min(2, d.rows.length);
    d.rows.forEach((r) => {
      if (r.i < detail) {
        shown = r.i + 1;
        half = true;
        rec.snap(`Packet ${r.i + 1}: the laptop needs ${ms(d.push[0])} to push all its bits onto the cable (the height of the band) and they need ${ms(d.travel[0])} to travel (its slant). The router waits for the last bit before it does anything.`, { panels: panel(r.arrived) });
        half = false;
        rec.snap(r.waited > 0.05
          ? `The router is still busy sending the packet before it, so this one waits ${ms(r.waited)} in a queue. Then it takes ${ms(d.push[1])} to push out and ${ms(d.travel[1])} to travel.`
          : `The router sends it on: ${ms(d.push[1])} to push out, ${ms(d.travel[1])} to travel.`, { panels: panel(r.end) });
      } else if (r.i === detail) {
        shown = d.rows.length;
        const last = d.rows[d.rows.length - 1];
        rec.snap(last.waited > 0.05
          ? `The rest follow. Packets arrive at the router faster than it can send them, so the queue grows: the last one waits ${ms(last.waited)}.`
          : "The rest follow close behind. The router can send as fast as it receives, so nobody waits.", { panels: panel(last.end) });
      }
    });
    const push = d.push[1] * d.rows.length;
    const slow = push > d.travel[1] * 2 ? "Nearly all of it is pushing bits through the slowest cable. More bandwidth would help. A shorter cable would not." : push < d.travel[1] / 2 ? "Nearly all of it is travel. More bandwidth would change almost nothing. Only a shorter path would." : "Pushing and travelling both matter here.";
    rec.snap(`Everything has arrived after ${ms(d.total)}. ${slow}`, { panels: [{ label: "Clock", value: ms(d.total), state: "done" }] });
    return { state: {}, frames: rec.frames };
  },
};
