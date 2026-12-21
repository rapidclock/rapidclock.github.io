// METR's "time horizon": the length of task (in human expert time) that the
// best AI agents complete half the time. Points are the published figures:
// GPT-2 2 seconds and Claude 3.7 Sonnet about 50 minutes (Kwa et al., 2025),
// o3 about 110 minutes (same paper, updated version), and the strongest models
// in METR's November 2026 update at about 40 hours (95% interval 13 to 2,645).
import { Recorder } from "./engine.js";

const POINTS = [
  { name: "GPT-2", t: 2019.1, sec: 2 },
  { name: "Claude 3.7 Sonnet", t: 2025.15, sec: 50 * 60 },
  { name: "o3", t: 2025.3, sec: 110 * 60 },
  { name: "best models, Nov 2026", t: 2026.88, sec: 40 * 3600, lo: 13 * 3600, hi: 2645 * 3600 },
];
const P = { x: 90, y: 40, w: 560, h: 280 };
const X0 = 2019;
const X1 = 2027.2;
const sx = (t) => P.x + ((t - X0) / (X1 - X0)) * P.w;

function frames(params) {
  const log = params.scale !== "linear";
  const yMax = log ? 7.1 : 60 * 3600;
  const sy = (sec) => {
    const v = log ? Math.log10(Math.max(1, sec)) : Math.min(sec, yMax);
    return P.y + P.h - (v / yMax) * P.h;
  };
  const out = [];
  out.push({ k: "path", id: "xa", points: [[P.x, P.y + P.h], [P.x + P.w, P.y + P.h]], state: "muted" });
  out.push({ k: "path", id: "ya", points: [[P.x, P.y], [P.x, P.y + P.h]], state: "muted" });
  for (let yr = 2019; yr <= 2027; yr++) out.push({ k: "text", id: `yr${yr}`, x: sx(yr), y: P.y + P.h + 16, text: String(yr), size: 11, variant: "muted" });
  const ticks = log
    ? [[1, "1 second"], [60, "1 minute"], [3600, "1 hour"], [8 * 3600, "8 hours"], [40 * 3600, "40 hours"], [167 * 3600, "1 work-month"], [2000 * 3600, "1 work-year"]]
    : [[0, "0"], [10 * 3600, "10 hours"], [20 * 3600, "20 hours"], [40 * 3600, "40 hours"], [60 * 3600, "60 hours"]];
  ticks.forEach(([sec, label], i) => {
    out.push({ k: "path", id: `gt${i}`, points: [[P.x, sy(sec)], [P.x + P.w, sy(sec)]], state: "muted", dashed: true });
    out.push({ k: "text", id: `tl${i}`, x: P.x - 6, y: sy(sec), text: label, size: 10, variant: "muted", anchor: "end" });
  });
  out.push({ k: "text", id: "y-t", x: P.x, y: P.y - 18, text: "length of task (human expert time) done 50% of the time", size: 11, anchor: "start", variant: "muted" });
  POINTS.forEach((p, i) => {
    if (p.hi) {
      out.push({ k: "path", id: `ci${i}`, points: [[sx(p.t), sy(p.lo)], [sx(p.t), sy(p.hi)]], state: "active", width: 2 });
      out.push({ k: "text", id: `cil${i}`, x: sx(p.t) - 8, y: Math.max(P.y + 8, sy(p.hi)), text: log ? "95% interval: 13 to 2,645 hours" : "interval runs off the top", size: 10, anchor: "end", variant: "muted" });
    }
    out.push({ k: "dot", id: `p${i}`, x: sx(p.t), y: sy(p.sec), r: 6, state: "active" });
    const right = i !== 1 && p.t < 2026;
    out.push({ k: "text", id: `pl${i}`, x: sx(p.t) + (right ? 10 : -10), y: sy(p.sec) + (i === 1 ? -12 : i === 2 ? 10 : 0), text: p.name, size: 11, anchor: right ? "start" : "end" });
  });
  if (log) {
    out.push({ k: "path", id: "trend", points: POINTS.map((p) => [sx(p.t), sy(p.sec)]), dashed: true, state: "path" });
    out.push({ k: "text", id: "tr1", x: sx(2021.6), y: sy(60) - 14, text: "doubling about every 7 months, 2019 to 2024", size: 11, state: "path" });
    out.push({ k: "text", id: "tr2", x: sx(2026.3), y: sy(100 * 3600), text: "about every 3.6 months lately", size: 11, state: "path", anchor: "end" });
  }
  const rec = new Recorder(() => out);
  rec.snap(log
    ? "Each step up the scale is a multiple, not an addition: from 2 seconds (GPT-2, 2019) to about 40 hours (late 2026). A straight line on this scale means the horizon doubles at a steady rate. The bar on the last point is METR's 95% interval: the upper end is 200 times the lower."
    : "The same four points on an ordinary scale. Everything before 2025 is squashed against zero, and the 2026 point dwarfs the rest. Exponential trends need a logarithmic axis to be read at all.", { panels: [
    { label: "2019", value: "2 seconds" },
    { label: "late 2026", value: "about 40 hours" },
    { label: "meaning", value: "done half the time" },
  ] });
  return rec.frames;
}

export default {
  title: "How long a task AI agents can complete",
  size: [720, 380],
  layout: "wide",
  legend: [["active", "published measurement"], ["path", "trend"]],
  fields: [{ name: "scale", label: "Vertical scale", type: "select", value: "log", options: [{ value: "log", label: "Logarithmic" }, { value: "linear", label: "Ordinary" }] }],
  setup(params) {
    return { state: null, frames: frames(params) };
  },
};
