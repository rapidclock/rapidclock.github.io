// What a monitoring curve shows of the real traffic. The device only counts
// bytes; the curve is made from the difference between two readings.
import { Recorder, plot } from "./engine.js";

const W = 760;
const H = 430;
const LINE = 1000; // Mbit/s
const LAST = 600; // seconds

// the truth, second by second, in Mbit/s
const TRUTH = Array.from({ length: LAST + 1 }, (_, t) => {
  if (t >= 130 && t < 142) return LINE;
  if (t >= 300 && t < 420) return 620 + 40 * Math.sin(t / 7);
  if (t >= 505 && t < 509) return LINE;
  return 60 + 25 * Math.sin(t / 11) + 12 * Math.sin(t / 3);
});

function readings(every, bits) {
  const size = bits === 32 ? 2 ** 32 : Infinity;
  const out = [{ t: 0, count: 0, rate: null, wraps: 0 }];
  let total = 0;
  let before = 0;
  for (let t = 1; t <= LAST; t++) {
    total += (TRUTH[t] * 1e6) / 8;
    if (t % every) continue;
    const count = total % size;
    let diff = count - (before % size);
    if (diff < 0) diff += size;
    const real = total - before;
    out.push({ t, count, rate: (diff * 8) / every / 1e6, wraps: Math.round((real - diff) / size) || 0 });
    before = total;
  }
  return out;
}

function draw(v) {
  const out = [];
  const top = plot({ id: "a", x: 64, y: 34, w: 660, h: 130, xDomain: [0, LAST], yDomain: [0, 1050], xLabel: "", yLabel: "What really happened, Mbit/s", ticks: 3, format: Math.round });
  const low = plot({ id: "b", x: 64, y: 226, w: 660, h: 130, xDomain: [0, LAST], yDomain: [0, 1050], xLabel: "seconds", yLabel: "What the monitoring shows, Mbit/s", ticks: 3, format: Math.round });
  out.push(...top.prims, ...low.prims);
  const truth = [];
  for (let t = 0; t <= LAST; t += 2) truth.push([top.sx(t), top.sy(TRUTH[t])]);
  out.push({ k: "path", id: "truth", points: truth, state: "active" });
  const steps = [];
  v.seen.forEach((r, i) => {
    out.push({ k: "dot", id: `r${i}`, x: low.sx(r.t), y: low.sy(0), r: v.seen.length > 40 ? 1.5 : 3.5, state: "compare" });
    if (r.rate === null) return;
    const y = low.sy(Math.min(1050, r.rate));
    steps.push([low.sx(v.seen[i - 1].t), y], [low.sx(r.t), y]);
    if (r.wraps > 0) out.push({ k: "dot", id: `w${i}`, x: low.sx((v.seen[i - 1].t + r.t) / 2), y, r: 5, state: "warn" });
  });
  if (steps.length) out.push({ k: "path", id: "seen", points: steps, state: v.wrong ? "warn" : "done" });
  if (v.now) out.push({ k: "edge", id: "now", x1: top.sx(v.now), y1: top.sy(0), x2: top.sx(v.now), y2: low.sy(1050), dashed: true, state: "compare" });
  out.push({ k: "text", id: "peak", x: 724, y: 214, anchor: "end", size: 12.5, variant: "mono", text: v.peak === null ? "" : `highest value so far: ${Math.round(v.peak)}` });
  return out;
}

export default {
  title: "A counter and a curve",
  size: [W, H - 20],
  layout: "wide",
  legend: [["active", "the real traffic"], ["done", "the curve"], ["compare", "a reading of the counter"], ["warn", "wrong: the counter ran over unnoticed"]],
  fields: [
    { name: "every", label: "Ask every", type: "select", value: "60", options: [{ value: "5", label: "5 seconds" }, { value: "60", label: "minute" }, { value: "300", label: "5 minutes" }] },
    { name: "bits", label: "Counter", type: "select", value: "64", options: [{ value: "64", label: "64 bits" }, { value: "32", label: "32 bits" }] },
  ],
  setup(p) {
    const every = Number(p.every);
    const bits = Number(p.bits);
    const all = readings(every, bits);
    const v = { seen: [all[0]], now: 0, peak: null, wrong: false };
    const rec = new Recorder(() => draw({ ...v, seen: v.seen.slice() }));
    rec.snap("Ten minutes on a line of 1,000 Mbit/s. There are two short bursts that fill it completely, and a longer load of about 620. The device does not store any of this. It only counts bytes.");
    const chunk = Math.max(1, Math.round(all.length / 12));
    for (let i = 1; i < all.length; i++) {
      const r = all[i];
      v.seen.push(r);
      v.now = r.t;
      v.peak = Math.max(v.peak ?? 0, r.rate);
      v.wrong = v.wrong || r.wraps > 0;
      if (i % chunk && i !== all.length - 1) continue;
      const real = TRUTH.slice(all[i - 1].t + 1, r.t + 1);
      const max = Math.round(Math.max(...real));
      let say = `At ${r.t} s the counter is read again. The difference makes ${Math.round(r.rate)} Mbit/s for the last ${every} seconds.`;
      if (r.wraps) say += ` In truth it was more. The counter ran over ${r.wraps === 1 ? "once more" : `${r.wraps} times more`} than anyone could notice.`;
      else if (max > r.rate * 1.6 && max > 300) say += ` In between, the line reached ${max}. The curve does not show it.`;
      rec.snap(say);
    }
    v.now = 0;
    const peak = Math.round(v.peak);
    rec.snap(v.wrong
      ? "With 32 bits, a full gigabit line runs over every 34 seconds. Whoever asks more rarely than that gets values that are too low, and nothing warns them."
      : peak > 950 ? "Asked often enough, the curve shows the bursts. It costs twelve times as many questions as once a minute."
        : `The line was completely full twice, and the highest point of the curve is ${peak}. For the users the bursts were real. Look at the counter for dropped packets as well.`);
    return { state: {}, frames: rec.frames };
  },
};
