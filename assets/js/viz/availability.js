// Availability of a system built from several machines. Each machine's
// outages for a simulated year are drawn from the seeded generator so that
// its total downtime matches the chosen reliability, with a mean outage of
// four hours. The panels show the exact figures from the formulas on "Why
// Distribute, and What It Costs".
import { Recorder, rng } from "./engine.js";

const W = 640;
const H = 300;
const YEAR = 52 * 7 * 24; // hours in the simulated year
const WEEK = 7 * 24;

function choose(n, k) {
  let c = 1;
  for (let i = 1; i <= k; i++) c = (c * (n - k + i)) / i;
  return c;
}

export function formula(rule, n, p) {
  if (rule === "all") return p ** n;
  if (rule === "any") return 1 - (1 - p) ** n;
  let sum = 0;
  for (let k = Math.floor(n / 2) + 1; k <= n; k++) sum += choose(n, k) * p ** k * (1 - p) ** (n - k);
  return sum;
}

function fmtDown(hours) {
  if (hours >= 48) return `${(hours / 24).toFixed(1)} days`;
  if (hours >= 1) return `${hours.toFixed(1)} hours`;
  if (hours * 60 >= 1) return `${(hours * 60).toFixed(1)} minutes`;
  return `${(hours * 3600).toFixed(1)} seconds`;
}

function outages(r, p) {
  // Draw outages until the machine's downtime reaches its share of the year.
  const target = (1 - p) * YEAR;
  const list = [];
  let total = 0;
  while (total < target) {
    const len = Math.min(target - total, -Math.log(Math.max(r.next(), 1e-9)) * 4);
    const start = r.uniform(0, YEAR - len);
    list.push([start, start + len]);
    total += len;
  }
  return list;
}

function need(rule, n) {
  return rule === "all" ? n : rule === "any" ? 1 : Math.floor(n / 2) + 1;
}

function simulate(n, p, rule, seed) {
  const r = rng(seed);
  const machines = Array.from({ length: n }, () => outages(r, p));
  // Sweep the year from one outage boundary to the next.
  const points = [0, YEAR];
  machines.forEach((m) => m.forEach(([a, b]) => points.push(a, b)));
  points.sort((a, b) => a - b);
  const needed = need(rule, n);
  const downSpans = [];
  for (let i = 0; i < points.length - 1; i++) {
    const a = points[i];
    const b = points[i + 1];
    if (b - a < 1e-9) continue;
    const mid = (a + b) / 2;
    const down = machines.map((m) => m.some(([s, e]) => s <= mid && mid < e));
    const up = down.filter((d) => !d).length;
    if (up < needed) downSpans.push({ a, b, down: down.map((d, j) => (d ? j : -1)).filter((j) => j >= 0) });
  }
  return { machines, downSpans };
}

function draw(s, week) {
  const scene = [];
  const n = s.n;
  const gap = Math.min(30, 560 / n);
  const x0 = W / 2 - ((n - 1) * gap) / 2;
  const ws = week * WEEK;
  const we = ws + WEEK;
  for (let i = 0; i < n; i++) {
    const downThisWeek = week != null && s.sim.machines[i].some(([a, b]) => a < we && b > ws);
    scene.push({ k: "node", id: `m${i}`, x: x0 + i * gap, y: 62, r: Math.min(12, gap / 2 - 2), label: n <= 10 ? String(i + 1) : "", state: downThisWeek ? "ghost" : "done" });
  }
  scene.push({ k: "text", id: "rule", x: W / 2, y: 26, text: `${n} machine${n === 1 ? "" : "s"}, need ${s.rule === "all" ? "all" : s.rule === "any" ? "any one" : `a majority (${need(s.rule, n)})`}`, variant: "title" });
  const cw = 10;
  const sx = W / 2 - (52 * cw) / 2;
  for (let w = 0; w < 52; w++) {
    const shown = week != null && w <= week;
    const down = shown && s.downWeeks.has(w);
    scene.push({ k: "node", id: `w${w}`, shape: "rect", x: sx + w * cw + cw / 2, y: 170, w: cw - 2, h: 34, label: "", state: down ? "warn" : shown ? "done" : "ghost" });
  }
  scene.push({ k: "text", id: "strip", x: sx, y: 136, text: `simulated year ${s.year}, one cell per week`, anchor: "start", variant: "muted" });
  if (week != null) {
    scene.push({ k: "edge", id: "marker", x1: sx + week * cw + cw / 2, y1: 212, x2: sx + week * cw + cw / 2, y2: 190, arrow: true, state: "active" });
    scene.push({ k: "text", id: "wk", x: sx + week * cw + cw / 2, y: 226, text: `week ${week + 1}`, size: 12, state: "active" });
  }
  scene.push({ k: "text", id: "sum", x: W / 2, y: 262, text: week == null ? "" : `system down in ${[...s.downWeeks].filter((w) => w <= week).length} of ${week + 1} weeks so far`, state: [...s.downWeeks].some((w) => w <= week) ? "warn" : "done" });
  return scene;
}

function panels(s, week) {
  const a = formula(s.rule, s.n, s.p);
  const simDown = week == null ? 0 : s.sim.downSpans.filter((d) => d.a < (week + 1) * WEEK).reduce((t, d) => t + Math.min(d.b, (week + 1) * WEEK) - d.a, 0);
  return [
    { label: "Each machine up", value: `${(s.p * 100).toFixed(s.p === 0.99 ? 0 : s.p === 0.999 ? 1 : 2)}%` },
    { label: "System up (formula)", value: `${(a * 100).toFixed(7)}%` },
    { label: "Expected downtime a year", value: fmtDown((1 - a) * 8760) },
    { label: "Down in this simulated year", value: fmtDown(simDown), state: simDown > 0 ? "warn" : "done" },
  ];
}

export default {
  title: "How many machines, and how many must be up?",
  size: [W, H],
  layout: "wide",
  legend: [
    ["done", "up"],
    ["ghost", "down that week"],
    ["warn", "system down"],
  ],
  fields: [
    { name: "machines", label: "Machines", type: "range", min: 1, max: 20, step: 1, value: 1 },
    { name: "reliability", label: "Each machine", type: "select", value: "0.999", options: [{ value: "0.99", label: "99%" }, { value: "0.999", label: "99.9%" }, { value: "0.9999", label: "99.99%" }] },
    { name: "rule", label: "Rule", type: "select", value: "all", options: [{ value: "all", label: "Need all" }, { value: "any", label: "Need any" }, { value: "majority", label: "Need a majority" }] },
  ],
  actions: [{ id: "next", label: "Run another year", primary: true }],
  runLabel: "Back to year 1",

  // The number of the year is part of the seed: a year always looks the
  // same, and the next one is different.
  act(id, state, params) {
    const next = this.setup(params, { year: state.year + 1 });
    Object.assign(state, next.state);
    return next.frames;
  },

  setup(params, { year = 1 } = {}) {
    const n = Math.max(1, Math.min(20, Number(params.machines) || 1));
    const p = Number(params.reliability) || 0.999;
    const rule = ["all", "any", "majority"].includes(params.rule) ? params.rule : "all";
    const sim = simulate(n, p, rule, 1000 + n * 7 + Math.round(p * 1e4) + 7919 * (year - 1));
    const downWeeks = new Set();
    sim.downSpans.forEach((d) => {
      for (let w = Math.floor(d.a / WEEK); w <= Math.floor((d.b - 1e-9) / WEEK); w++) downWeeks.add(w);
    });
    const s = { n, p, rule, sim, downWeeks, year };
    let week = null;
    const rec = new Recorder(() => draw(s, week));
    rec.snap(`Press play to watch a year go by. Each machine is up ${(p * 100).toString()}% of the time, which is about ${fmtDown((1 - p) * 8760)} of outages a year each.`, { panels: panels(s, week) });
    let firstDown = true;
    for (week = 0; week < 52; week++) {
      let caption = `Week ${week + 1}.`;
      if (downWeeks.has(week) && firstDown) {
        firstDown = false;
        const span = sim.downSpans.find((d) => Math.floor(d.a / WEEK) <= week && d.b > week * WEEK);
        const who = span.down.map((j) => j + 1);
        const hours = sim.downSpans.filter((d) => d.a < (week + 1) * WEEK && d.b > week * WEEK).reduce((t, d) => t + Math.min(d.b, (week + 1) * WEEK) - Math.max(d.a, week * WEEK), 0);
        const dur = fmtDown(hours);
        const ill = sim.machines.map((m, j) => (m.some(([a, b]) => a < (week + 1) * WEEK && b > week * WEEK) ? j + 1 : 0)).filter(Boolean);
        if (need(rule, n) === n) caption = ill.length === 1 ? `Week ${week + 1}: machine ${ill[0]} is down for ${dur}. The system needs every machine, so it is down too.` : `Week ${week + 1}: machines ${ill.slice(0, -1).join(", ")} and ${ill.at(-1)} are down at some time in this week. The system needs every machine, so it is down each time, for ${dur} in all.`;
        else if (rule === "any") caption = `Week ${week + 1}: every machine (${who.join(", ")}) is down at the same moment, for ${dur} in all. Only then does a system that needs any one of them go down.`;
        else caption = `Week ${week + 1}: machines ${who.join(" and ")} are down at the same time, leaving fewer than ${need(rule, n)} of ${n} up. The system is down for ${dur}.`;
      } else if (week === 51) {
        const total = sim.downSpans.reduce((t, d) => t + d.b - d.a, 0);
        caption = downWeeks.size ? `The year is over. The system was down in ${downWeeks.size} of 52 weeks, ${fmtDown(total)} in all.` : `The year is over and the system never went down, though its machines had outages. ${rule === "any" ? "They never all failed at once." : rule === "majority" ? "A majority was always up." : ""}`;
      }
      rec.snap(caption, { panels: panels(s, week) });
    }
    return { state: s, frames: rec.frames };
  },
};
