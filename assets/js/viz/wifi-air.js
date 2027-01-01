// Who is using the air. Devices take turns by listening and waiting a random
// time. A turn costs the same waiting for everybody, and then as long as the
// device's own speed makes it.
import { Recorder, rng } from "./engine.js";

const W = 760;
const H = 330;
const SLOT = 9;
const X0 = 110;
const SPAN = 620;
const TOP = 40;
const ROW = 40;

const airtime = (mbit, packets) => 40 + (packets * 12000) / mbit + 60;

function build(p) {
  const list = [{ name: "near 1", mbit: 600 }, { name: "near 2", mbit: 600 }, { name: "near 3", mbit: 600 }];
  if (p.who === "far") list[2] = { name: "far", mbit: 12 };
  if (p.who === "hidden") return [{ name: "left", mbit: 60, deaf: true }, { name: "right", mbit: 60, deaf: true }];
  return list;
}

function simulate(devs, packets, horizon) {
  const r = rng(11);
  devs.forEach((d) => Object.assign(d, { tries: 0, wait: r.int(0, 15), sent: 0, lost: 0, air: 0 }));
  const again = (d, ok) => { d.tries = ok || d.tries === 7 ? 0 : d.tries + 1; d.wait = r.int(0, Math.min(16 * 2 ** d.tries, 1024) - 1); };
  const turns = [];
  let now = 0;
  while (now < horizon) {
    const step = Math.min(...devs.map((d) => d.wait));
    devs.forEach((d) => { d.wait -= step; });
    let ready = devs.filter((d) => d.wait === 0).map((d) => ({ d, late: 0 }));
    const long = Math.max(...ready.map((x) => airtime(x.d.mbit, packets)));
    if (ready[0].d.deaf) devs.forEach((d) => { if (d.wait > 0 && d.wait * SLOT < long) ready.push({ d, late: d.wait * SLOT }); else d.wait -= Math.min(d.wait, Math.floor(long / SLOT)); });   // who cannot hear the other goes on counting
    const start = now + 34 + step * SLOT;
    const bad = ready.length > 1;
    ready.forEach((x) => { const a = airtime(x.d.mbit, packets); x.d.air += a; if (bad) x.d.lost++; else x.d.sent++; turns.push({ who: devs.indexOf(x.d), turn: start, start: start + x.late, long: a, bad }); again(x.d, !bad); });
    now = start + Math.max(...ready.map((x) => x.late + airtime(x.d.mbit, packets)));
  }
  return { turns, now };
}

function draw(devs, turns, shown, window, stats) {
  const out = [];
  const x = (t) => X0 + (t / window) * SPAN;
  devs.forEach((d, i) => {
    const y = TOP + i * ROW;
    out.push({ k: "text", id: `n${i}`, x: 14, y: y + 8, text: d.name, anchor: "start", size: 14, variant: "title" });
    out.push({ k: "text", id: `s${i}`, x: 14, y: y + 23, text: `${d.mbit} Mbit/s`, anchor: "start", size: 11, variant: "muted" });
    out.push({ k: "edge", id: `l${i}`, x1: X0, y1: y + 26, x2: X0 + SPAN, y2: y + 26, state: "muted" });
  });
  turns.slice(0, shown).forEach((t, i) => {
    if (t.start > window) return;
    out.push({ k: "box", id: `t${i}`, x: x(t.start), y: TOP + t.who * ROW, w: Math.max(3, x(Math.min(window, t.start + t.long)) - x(t.start)), h: 24, state: t.bad ? "warn" : i === shown - 1 ? "active" : "path" });
  });
  const by = TOP + devs.length * ROW + 34;
  out.push({ k: "text", id: "bt", x: 14, y: by - 12, text: "What each one gets, over four seconds", anchor: "start", size: 13, variant: "title" });
  if (stats) {
    const max = Math.max(...stats.map((s) => s.mbit), 1);
    stats.forEach((s, i) => {
      const y = by + 8 + i * 28;
      out.push({ k: "text", id: `bn${i}`, x: 14, y: y + 10, text: devs[i].name, anchor: "start", size: 13 });
      out.push({ k: "box", id: `bb${i}`, x: X0, y, w: Math.max(2, (s.mbit / max) * 330), h: 20, state: "path" });
      out.push({ k: "text", id: `bv${i}`, x: X0 + (s.mbit / max) * 330 + 10, y: y + 11, text: `${s.mbit.toFixed(1)} Mbit/s, using ${Math.round(s.air * 100)}% of the air`, anchor: "start", size: 12.5, variant: "mono" });
    });
  }
  return out;
}

export default {
  title: "Taking turns in the air",
  size: [W, H],
  layout: "wide",
  legend: [["active", "talking"], ["path", "has talked"], ["warn", "collided, sent for nothing"]],
  fields: [
    { name: "who", label: "Devices", type: "select", value: "near", options: [
      { value: "near", label: "three laptops near the access point" }, { value: "far", label: "two near, one far away" }, { value: "hidden", label: "two that cannot hear each other" }] },
    { name: "packets", label: "Packets per turn", type: "select", value: "8", options: ["1", "8", "32"].map((v) => ({ value: v, label: v })) },
  ],
  runLabel: "Run",
  setup(p) {
    const packets = Number(p.packets);
    const long = build(p);
    const total = simulate(long, packets, 4e6);
    const stats = long.map((d) => ({ mbit: (d.sent * packets * 12000) / total.now, air: d.air / total.now }));
    const lost = long.reduce((a, d) => a + d.lost, 0) / long.reduce((a, d) => a + d.lost + d.sent, 0);
    const devs = build(p);
    const probe = simulate(build(p), packets, 2e5).turns;
    const first = probe.filter((t) => t.turn <= probe[13].turn);
    const window = first[first.length - 1].start + first[first.length - 1].long;
    let shown = 0;
    let show = null;
    const rec = new Recorder(() => draw(devs, first, shown, window, show));
    rec.snap("Only one device can talk at a time. Before talking, each listens, waits a random moment, and starts if the air is still free.");
    const said = new Set();
    first.forEach((t, i) => {
      if (i + 1 < first.length && first[i + 1].turn === t.turn) return;   // the parts of one collision appear together
      shown = i + 1;
      const d = devs[t.who];
      let text = `${d.name} takes a turn.`;
      if (t.bad && !said.has("bad")) { said.add("bad"); text = p.who === "hidden" ? "They cannot hear each other, so neither waits for the other to finish. Their turns overlap, and the access point receives a mess. Both have to repeat." : "Two of them chose the same moment. Both talk, neither is understood, and both have to repeat. Each now waits longer, at random."; }
      else if (t.bad) text = "Another collision.";
      else if (d.mbit < 50 && !said.has("slow")) { said.add("slow"); text = `${d.name} sends the same amount of data, at ${d.mbit} Mbit/s. It needs ${Math.round(600 / d.mbit)} times as long, and everybody else has to wait.`; }
      rec.snap(text, { panels: [{ label: "Time", value: `${((t.start + t.long) / 1000).toFixed(1)} ms` }] });
    });
    show = stats;
    const sum = stats.reduce((a, s) => a + s.mbit, 0);
    const end = p.who === "far" ? "Everyone gets the same number of turns, so everyone gets the same speed: a low one. One far device has slowed down all of them." : p.who === "hidden" ? "They keep interrupting each other, and what was sent then is wasted. Luck decides who gets more." : packets === 1 ? "The waiting and the start-up cost more than the data. That is why real devices send many packets in one turn." : "They share the air evenly.";
    rec.snap(`${end} All together: ${sum.toFixed(0)} Mbit/s. ${Math.round(lost * 100)}% of the turns collided.`, { panels: [{ label: "Together", value: `${sum.toFixed(0)} Mbit/s`, state: "done" }] });
    return { state: {}, frames: rec.frames };
  },
};
