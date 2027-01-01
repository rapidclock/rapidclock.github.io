// Conversations between machines, drawn as a ladder: one column per machine,
// time running down, one arrow per message. The conversations are data, in
// ladders.js; this module draws them, with each machine's state beside it.
import { Recorder } from "./engine.js";
import { LADDERS } from "./ladders.js";

const W = 760;
const TOP = 66;
const STEP = 36;
const SHOWN = 10;

const heightFor = (rows) => TOP + rows * STEP + 24;

function draw(l, upto, states, shown) {
  const n = l.actors.length;
  const pad = n === 2 ? 150 : n === 3 ? 100 : 76;
  const xs = l.actors.map((_, i) => pad + (i * (W - 2 * pad)) / (n - 1));
  const at = (name) => xs[l.actors.findIndex((a) => (a.id || a) === name)];
  const rows = l.steps.slice(0, upto);
  const first = Math.max(0, rows.length - shown);
  const bottom = TOP + shown * STEP + 14;
  const prims = [];
  l.actors.forEach((a, i) => {
    const id = a.id || a;
    prims.push({ k: "edge", id: `line-${id}`, x1: xs[i], y1: TOP - 14, x2: xs[i], y2: bottom, state: "muted" });
    prims.push({ k: "node", id: `act-${id}`, shape: "rect", x: xs[i], y: 26, w: Math.max(92, String(a.label || id).length * 8.4 + 18), h: 28, label: a.label || id, sub: states[id] || (a.id && a.sub) || "", state: rows.length && [rows[rows.length - 1].from, rows[rows.length - 1].to, rows[rows.length - 1].at].includes(id) ? "active" : undefined });
  });
  rows.slice(first).forEach((s, k) => {
    const i = first + k;
    const y = TOP + 12 + k * STEP;
    const now = i === rows.length - 1;
    if (s.at) {
      const w = Math.max(60, String(s.text).length * 7.9 + 18);
      const x = Math.min(W - w / 2 - 6, Math.max(w / 2 + 6, at(s.at)));
      prims.push({ k: "node", id: `s${i}`, shape: "rect", x, y: y + 4, w, h: 22, label: s.text, state: s.state || (now ? "active" : undefined) });
      return;
    }
    const x1 = at(s.from);
    const x2 = at(s.to);
    const dir = Math.sign(x2 - x1);
    const end = s.lost ? x1 + (x2 - x1) * 0.55 : x2 - dir * 3;
    const st = s.lost ? "warn" : s.state || (now ? "active" : "path");
    prims.push({ k: "edge", id: `s${i}`, x1: x1 + dir * 3, y1: y, x2: end, y2: y + 6, arrow: true, state: st, dashed: Boolean(s.dashed) });
    if (s.lost) prims.push({ k: "dot", id: `x${i}`, x: end + dir * 8, y: y + 6, r: 6, shape: "cross", state: "warn" });
    prims.push({ k: "text", id: `m${i}`, x: (x1 + x2) / 2, y: y - 9, text: s.text, size: 13, variant: "mono", state: s.lost ? "warn" : now ? "active" : undefined });
  });
  if (first) prims.push({ k: "text", id: "more", x: 8, y: TOP - 4, text: `${first} earlier`, anchor: "start", size: 11, variant: "muted" });
  return prims;
}

export default {
  title: "Who says what",
  size: [W, heightFor(SHOWN)],
  layout: "wide",
  legend: [["active", "happening now"], ["path", "already said"], ["warn", "lost, or refused"]],
  fields: [{ name: "talk", label: "Conversation", type: "select", value: "tcp", options: Object.entries(LADDERS).map(([value, l]) => ({ value, label: l.label })) }],
  // A page passes group="dns" to offer only that group's conversations.
  configure(params) {
    const all = Object.entries(LADDERS).filter(([, l]) => !params.group || l.group === params.group);
    const rows = Math.min(SHOWN, Math.max(...all.map(([, l]) => l.steps.length)));
    return { size: [W, heightFor(rows)], fields: [{ name: "talk", label: "Conversation", type: "select", value: params.talk || all[0][0], options: all.map(([value, l]) => ({ value, label: l.label })) }] };
  },
  setup(params) {
    const l = LADDERS[params.talk] || Object.values(LADDERS)[0];
    const group = Object.values(LADDERS).filter((o) => !params.group || o.group === l.group);
    const shown = Math.min(SHOWN, Math.max(...group.map((o) => o.steps.length)));
    const states = {};
    let upto = 0;
    const rec = new Recorder(() => draw(l, upto, states, shown));
    const t0 = l.time;
    const panel = (s) => (t0 ? [{ label: "Clock", value: `${s} ms` }] : undefined);
    rec.snap(l.intro, { panels: panel(0) });
    l.steps.forEach((s) => {
      upto++;
      Object.assign(states, s.set || {});
      rec.snap(s.say, { panels: panel(s.ms ?? 0) });
    });
    if (l.end) rec.snap(l.end, { panels: panel(l.steps[l.steps.length - 1].ms ?? 0) });
    return { state: {}, frames: rec.frames };
  },
};
