// A release plan as a small network of tasks with uncertain durations. Each
// trial draws a duration for every task, follows the plan's logic to a finish
// day, and adds it to the histogram.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { big, histogram, marker, pct, quantile } from "./mc-common.js";

const TASKS = [
  { id: "design", label: "Design", est: [3, 5, 10], x: 62, y: 76 },
  { id: "backend", label: "Backend", est: [8, 12, 25], x: 186, y: 42 },
  { id: "frontend", label: "Frontend", est: [6, 10, 18], x: 186, y: 110 },
  { id: "integration", label: "Integration", est: [3, 4, 9], x: 310, y: 76 },
  { id: "security", label: "Security", est: [2, 3, 8], x: 434, y: 42 },
  { id: "load", label: "Load test", est: [2, 4, 7], x: 434, y: 110 },
  { id: "launch", label: "Launch prep", est: [1, 2, 4], x: 558, y: 76 },
];
const LINKS = [["design", "backend"], ["design", "frontend"], ["backend", "integration"], ["frontend", "integration"], ["integration", "security"], ["integration", "load"], ["security", "launch"], ["load", "launch"]];
const PLAN = 27;

function triangular(r, [a, m, b]) {
  const u = r.next();
  const cut = (m - a) / (b - a);
  return u < cut ? a + Math.sqrt(u * (b - a) * (m - a)) : b - Math.sqrt((1 - u) * (b - a) * (b - m));
}

function trial(state) {
  const { r, shared, blocker } = state;
  const factor = shared > 0 ? Math.exp(shared * r.normal()) : 1;
  const d = {};
  for (const t of TASKS) d[t.id] = triangular(r, t.est) * factor;
  const build = d.backend >= d.frontend ? "backend" : "frontend";
  const verify = d.security >= d.load ? "security" : "load";
  let rework = 0;
  if (blocker && r.next() < 0.1) rework = triangular(r, [5, 10, 20]);
  const total = d.design + d[build] + d.integration + d[verify] + d.launch + rework;
  state.days.push(total);
  state.critical[build]++;
  state.critical[verify]++;
  return { d, build, verify, rework, total };
}

function draw(state, last) {
  const scene = [];
  const pos = Object.fromEntries(TASKS.map((t) => [t.id, t]));
  const onPath = (id) => !last || !["backend", "frontend", "security", "load"].includes(id) || id === last.build || id === last.verify;
  LINKS.forEach(([a, b], i) => {
    const hot = last && onPath(a) && onPath(b);
    scene.push({ k: "edge", id: `l${i}`, x1: pos[a].x + 48, y1: pos[a].y, x2: pos[b].x - 48, y2: pos[b].y, arrow: true, state: hot ? "active" : "muted" });
  });
  const n = state.days.length;
  for (const t of TASKS) {
    const side = ["backend", "frontend", "security", "load"].includes(t.id);
    const sub = last ? `${fmt(last.d[t.id], 1)} days` : side && n >= 20 ? `critical ${pct(state.critical[t.id] / n, 0)}` : `${t.est[0]} · ${t.est[1]} · ${t.est[2]}`;
    scene.push({ k: "node", id: t.id, x: t.x, y: t.y, w: 92, h: 34, shape: "rect", label: t.label, sub, state: last ? (onPath(t.id) ? "active" : "muted") : undefined });
  }
  const H = plot({ id: "hist", x: 50, y: 178, w: 540, h: 150, xDomain: [20, 65], yDomain: [0, 0.14], xTicks: [20, 30, 40, 50, 60], yTicks: [], xLabel: "finish, in working days" });
  scene.push(...H.prims);
  scene.push(...histogram("h", state.days, H, { lo: 20, hi: 65, bins: 45, state: "done", opacity: 0.8, top: 0.14 }).prims);
  scene.push(...marker("plan", PLAN, H, 186, 328, "plan: 27", "compare"));
  if (n >= 100) {
    scene.push(...marker("p50", quantile(state.days, 0.5), H, 200, 328, "P50", "path"));
    scene.push(...marker("p80", quantile(state.days, 0.8), H, 186, 328, "P80", "path"));
  }
  if (last) scene.push({ k: "dot", id: "latest", x: H.sx(Math.min(65, last.total)), y: 328, r: 6, state: "active" });
  return scene;
}

function panels(state) {
  const n = state.days.length;
  const q = (p) => (n >= 100 ? fmt(quantile(state.days, p), 1) : "–");
  return [
    { label: "trials", value: big(n) },
    { label: "finished within the plan", value: n ? pct(state.days.filter((v) => v <= PLAN).length / n) : "–", state: "compare" },
    { label: "P50 / P80 / P95", value: `${q(0.5)} / ${q(0.8)} / ${q(0.95)}`, state: "path" },
  ];
}

export default {
  title: "One release plan, thousands of possible outcomes",
  size: [620, 374],
  layout: "wide",
  legend: [["active", "this trial's critical path"], ["done", "finish days so far"], ["compare", "the plan"], ["path", "percentiles"]],
  code: ["draw a duration for every task", "build = max(backend, frontend)", "verify = max(security, load)", "finish = sum along the path"],
  fields: [
    { name: "shared", label: "Shared factor (tasks slip together)", type: "range", min: 0, max: 0.4, step: 0.05, value: 0, format: (v) => (Number(v) === 0 ? "off" : fmt(Number(v), 2)) },
    { name: "blocker", label: "Risk event", type: "select", value: "off", options: [{ value: "off", label: "None" }, { value: "on", label: "10% chance of a security blocker" }] },
    { name: "seed", label: "Seed", type: "number", value: 1 },
  ],
  actions: [{ id: "t1", label: "Run 1 trial", primary: true }, { id: "t2000", label: "Run 2,000" }],
  runLabel: "Clear",
  setup(params) {
    const state = { r: rng(Number(params.seed) || 1), shared: Number(params.shared) || 0, blocker: params.blocker === "on", days: [], critical: { backend: 0, frontend: 0, security: 0, load: 0 } };
    return { state, frames: [{ scene: draw(state, null), caption: "Seven tasks, each with an optimistic, most likely and pessimistic duration in days. Backend and frontend run side by side, and so do the security review and the load test. Adding up the most likely values along the longer branches gives the plan: 27 days.", line: 1, panels: panels(state) }] };
  },
  act(id, state) {
    if (id === "t1") {
      const t = trial(state);
      const names = { backend: "backend", frontend: "frontend", security: "the security review", load: "the load test" };
      return [{ scene: draw(state, t), caption: `One possible future. Every task got a duration drawn from its range${state.shared ? ", then all were stretched by this trial's shared factor" : ""}. The build stage waited for ${names[t.build]} (${fmt(t.d[t.build], 1)} days) and the verify stage for ${names[t.verify]}.${t.rework ? ` A blocker cost ${fmt(t.rework, 1)} more days.` : ""} Finish: day ${fmt(t.total, 1)}, ${t.total > PLAN ? `${fmt(t.total - PLAN, 1)} days over the plan` : "inside the plan"}.`, line: 4, panels: panels(state) }];
    }
    if (id === "t2000") {
      const frames = [];
      for (const part of [200, 600, 1200]) {
        for (let i = 0; i < part; i++) trial(state);
        const n = state.days.length;
        const on = state.days.filter((v) => v <= PLAN).length / n;
        frames.push({ scene: draw(state, null), caption: `${big(n)} trials. Only ${pct(on)} finish within the 27-day plan. Half finish by day ${fmt(quantile(state.days, 0.5), 1)} (P50) and four in five by day ${fmt(quantile(state.days, 0.8), 1)} (P80). Backend is the slower of the two build tasks in ${pct(state.critical.backend / n, 0)} of trials.`, line: 2, panels: panels(state) });
      }
      return frames;
    }
    return null;
  },
};
