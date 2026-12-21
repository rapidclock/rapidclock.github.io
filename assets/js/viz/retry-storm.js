// A service with a queue, clients that time out and retry, and a traffic
// spike. The model and constants are the page's Python program, so the
// numbers match: capacity 100 per tick, timeout 3 ticks, 3 attempts, a
// bounded queue of 200 and a retry budget of 10% of new requests.
import { Recorder, inputError, plot } from "./engine.js";

const W = 720;
const H = 420;
const CAPACITY = 100;
const TIMEOUT = 3;
const MAX_ATTEMPTS = 3;
const QUEUE_LIMIT = 200;
const SPIKE = 400;
const SHOW = 60;

function newState(params) {
  return {
    budgetOn: params.retries === "budget",
    bounded: params.queue === "bounded",
    dropExpired: params.expired === "drop",
    tick: 0,
    queue: [], // [arrival tick, attempt, gave up]
    retries: [],
    spikeLeft: 0,
    history: [], // { demand, offered, good }
    served: 0,
    wasted: 0,
    downSince: null,
    recoveredAt: null,
  };
}

function step(s, fresh) {
  const spiking = s.spikeLeft > 0;
  if (spiking) {
    fresh = SPIKE;
    s.spikeLeft--;
  }
  const arriving = [...Array(fresh).fill(1), ...s.retries];
  s.retries = [];
  let budget = Math.floor(fresh / 10);
  const tick = s.tick;
  const maybeRetry = (attempt) => {
    if (attempt >= MAX_ATTEMPTS) return;
    if (s.budgetOn) {
      if (budget === 0) return;
      budget--;
    }
    s.retries.push(attempt + 1);
  };
  let shed = 0;
  for (const attempt of arriving) {
    if (s.bounded && s.queue.length >= QUEUE_LIMIT) {
      shed++;
      maybeRetry(attempt);
    } else s.queue.push([tick, attempt, false]);
  }
  let served = 0;
  let good = 0;
  let dropped = 0;
  while (s.queue.length && served < CAPACITY) {
    const [, , gaveUp] = s.queue.shift();
    if (gaveUp && s.dropExpired) {
      dropped++;
      continue;
    }
    served++;
    if (gaveUp) s.wasted++;
    else good++;
  }
  s.served += served;
  for (const r of s.queue) {
    if (!r[2] && tick - r[0] >= TIMEOUT - 1) {
      r[2] = true;
      maybeRetry(r[1]);
    }
  }
  s.history.push({ demand: fresh, offered: arriving.length, good, queue: s.queue.length, spiking });
  s.tick++;
  return { fresh, offered: arriving.length, good, shed, dropped, spiking };
}

function draw(s) {
  const scene = [];
  const last = s.history.at(-1);
  // Clients, queue and server.
  scene.push({ k: "node", id: "clients", shape: "rect", x: 80, y: 70, w: 110, h: 48, label: "clients", sub: last ? `${last.demand} new + ${last.offered - last.demand} retries` : "80 new per tick", state: "path" });
  const qMax = s.bounded ? QUEUE_LIMIT : Math.max(400, ...s.history.map((h) => h.queue));
  const q = last ? last.queue : 0;
  const qw = 300;
  scene.push({ k: "box", id: "queue-frame", x: 180, y: 52, w: qw, h: 36, variant: "outline", label: "" });
  scene.push({ k: "box", id: "queue-fill", x: 180, y: 52, w: Math.max(2, (qw * Math.min(q, qMax)) / qMax), h: 36, state: q > 150 ? "warn" : q ? "compare" : "done" });
  scene.push({ k: "text", id: "queue-label", x: 330, y: 104, text: `queue: ${q} waiting${s.bounded ? ` (limit ${QUEUE_LIMIT})` : " (no limit)"}`, size: 12, variant: "mono" });
  scene.push({ k: "edge", id: "in", x1: 136, y1: 70, x2: 178, y2: 70, arrow: true, state: "muted" });
  scene.push({ k: "edge", id: "out", x1: 482, y1: 70, x2: 548, y2: 70, arrow: true, state: "muted" });
  scene.push({ k: "node", id: "server", shape: "rect", x: 620, y: 70, w: 130, h: 48, label: "server", sub: `${CAPACITY} per tick`, state: last && last.good < Math.min(last.demand, CAPACITY) * 0.5 ? "warn" : "active" });
  // The chart: demand, offered load and goodput over the last SHOW ticks.
  const from = Math.max(0, s.history.length - SHOW);
  const pts = s.history.slice(from);
  const ymax = Math.max(450, ...pts.map((h) => h.offered));
  const p = plot({ id: "chart", x: 70, y: 150, w: 600, h: 210, xDomain: [from, from + SHOW], yDomain: [0, ymax], xLabel: "tick", yLabel: "requests per tick", ticks: 4, format: (v) => String(Math.round(v)) });
  scene.push(...p.prims);
  const line = (key, state) => {
    if (pts.length < 2) return;
    scene.push({ k: "path", id: `line-${key}`, points: pts.map((h, i) => [p.sx(from + i), p.sy(h[key])]), state, width: key === "good" ? 3 : 2, smooth: false });
  };
  line("demand", "path");
  line("offered", "warn");
  line("good", "done");
  scene.push({ k: "text", id: "key", x: 680, y: 150, text: "blue demand · red offered · teal goodput", anchor: "end", size: 11, variant: "muted" });
  return scene;
}

function panels(s) {
  const last = s.history.at(-1);
  return [
    { label: "Offered load", value: last ? `${last.offered} per tick` : "-" },
    { label: "Goodput", value: last ? `${last.good} per tick` : "-", state: last && last.good === 0 ? "warn" : undefined },
    { label: "Queue length", value: last ? last.queue : 0 },
    { label: "Wasted work", value: s.served ? `${Math.round((100 * s.wasted) / s.served)}%` : "0%", state: s.wasted ? "warn" : undefined },
  ];
}

function caption(s, r, fresh) {
  const t = s.tick - 1;
  const base = `Tick ${t}: ${r.fresh} new requests${r.spiking ? " (spike)" : ""}, ${r.offered - r.fresh} retries, ${r.good} answered in time.`;
  const healthy = r.good >= Math.min(fresh, CAPACITY) * 0.95;
  if (!r.spiking && r.good === 0 && s.history.length > 1) {
    const first = s.downSince == null;
    if (first) s.downSince = t;
    if (!first && t - s.downSince >= 10) return `${base} Still down ${t - s.downSince} ticks later, with ${s.queue.length} requests queued. Waiting does not help: drag Incoming traffic far below normal and keep running.`;
    return `${base} The server is working flat out on requests whose clients have already left. Every timeout adds a retry, so the load that keeps it down is now produced by the failure itself.`;
  }
  if (s.downSince != null && healthy && !r.spiking) {
    s.downSince = null;
    s.recoveredAt = fresh;
    return `${base} Recovered: with incoming traffic at ${fresh} per tick the queue finally drained and answers arrive in time again.`;
  }
  if (r.shed) return `${base} The bounded queue is full, so ${r.shed} arrivals get an immediate "no" instead of waiting to time out.`;
  if (r.dropped) return `${base} ${r.dropped} queued requests had already timed out and were dropped without doing the work.`;
  return base;
}

export default {
  title: "Overload and retry storms",
  size: [W, H],
  layout: "wide",
  legend: [
    ["path", "demand"],
    ["warn", "offered load (demand + retries)"],
    ["done", "goodput"],
  ],
  fields: [
    { name: "traffic", label: "Incoming traffic (per tick)", type: "range", min: 0, max: 120, step: 5, value: 80, keep: true },
    { name: "retries", label: "Retries", type: "select", value: "naive", options: [{ value: "naive", label: "Naive retries" }, { value: "budget", label: "Retry budget" }] },
    { name: "queue", label: "Queue", type: "select", value: "unbounded", options: [{ value: "unbounded", label: "Unbounded" }, { value: "bounded", label: "Bounded queue" }] },
    { name: "expired", label: "Expired requests", type: "select", value: "serve", options: [{ value: "serve", label: "Serve everything" }, { value: "drop", label: "Drop expired" }] },
  ],
  actions: [
    { id: "go", label: "Run 10 seconds", primary: true },
    { id: "spike", label: "Spike" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`One service that answers ${CAPACITY} requests per tick (a tick stands for a second). Clients give up after ${TIMEOUT} ticks and try up to ${MAX_ATTEMPTS} times. Press Run 10 seconds.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const rec = new Recorder(() => draw(s));
    const n = Number(params.traffic);
    const fresh = Math.max(0, Math.min(120, Math.round(Number.isFinite(n) ? n : 80)));
    if (s.tick > 600) throw inputError("That is a long run. Press Reset.");
    if (id === "spike") {
      if (s.spikeLeft) throw inputError("A spike is already under way.");
      s.spikeLeft = 5;
      for (let i = 0; i < 5; i++) {
        const r = step(s, fresh);
        rec.snap(caption(s, r, fresh), { panels: panels(s) });
      }
      return rec.frames;
    }
    if (id === "go") {
      for (let i = 0; i < 10; i++) {
        const r = step(s, fresh);
        rec.snap(caption(s, r, fresh), { panels: panels(s) });
      }
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
