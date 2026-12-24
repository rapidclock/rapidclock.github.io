// A service with a waiting line, clients that give up and ask again, and a
// short rush. The model and its constants are the page's Python program, so the
// numbers match: 100 answers a second, 3 seconds of patience, 3 attempts, a
// line of at most 200, and a budget of one retry for ten new requests.
import { Recorder, inputError, plot } from "./engine.js";

const W = 720;
const H = 430;
const CAPACITY = 100;
const TIMEOUT = 3;
const MAX_ATTEMPTS = 3;
const QUEUE_LIMIT = 200;
const RUSH = 400;
const SHOW = 60;

function newState() {
  return {
    now: 0,
    queue: [], // [came in second, attempt, gave up]
    retries: [], // the attempt numbers to send in the next second
    rush: 0, // how many seconds of it are left
    history: [], // { fresh, offered, good, queue }
    served: 0,
    wasted: 0,
    downSince: null,
  };
}

/** One second. Settings are read each time, so a protection can be switched on during the outage. */
function step(s, params, normal) {
  const rushing = s.rush > 0;
  const fresh = rushing ? RUSH : normal;
  if (rushing) s.rush--;
  const arriving = [...Array(fresh).fill(1), ...s.retries];
  s.retries = [];
  let budget = Math.floor(fresh / 10);
  const again = (attempt) => {
    if (attempt >= MAX_ATTEMPTS) return;
    if (params.retries === "budget") {
      if (budget === 0) return;
      budget--;
    }
    s.retries.push(attempt + 1);
  };
  let refused = 0;
  for (const attempt of arriving) {
    if (params.queue === "bounded" && s.queue.length >= QUEUE_LIMIT) {
      refused++;
      again(attempt);
    } else s.queue.push([s.now, attempt, false]);
  }
  let served = 0;
  let good = 0;
  let skipped = 0;
  let i = 0;
  for (; i < s.queue.length && served < CAPACITY; i++) {
    if (s.queue[i][2] && params.expired === "drop") {
      skipped++;
      continue;
    }
    served++;
    if (s.queue[i][2]) s.wasted++;
    else good++;
  }
  s.queue.splice(0, i);
  s.served += served;
  for (const r of s.queue) {
    if (!r[2] && s.now - r[0] >= TIMEOUT - 1) {
      r[2] = true;
      again(r[1]);
    }
  }
  s.history.push({ fresh, offered: arriving.length, good, queue: s.queue.length });
  s.now++;
  return { fresh, offered: arriving.length, good, refused, skipped, rushing };
}

/** The line is thrown away. Whoever was still waiting sees an error, and asks again at once. */
function restart(s, params, normal) {
  const waiting = s.queue.filter((r) => !r[2]);
  const dead = s.queue.length - waiting.length;
  s.queue = [];
  let budget = params.retries === "budget" ? Math.floor(normal / 10) : Infinity;
  for (const r of waiting) if (r[1] < MAX_ATTEMPTS && budget-- > 0) s.retries.push(r[1] + 1);
  return { dead, waiting: waiting.length };
}

const gone = (s) => s.queue.reduce((n, r) => n + (r[2] ? 1 : 0), 0);

function draw(s, params) {
  const scene = [];
  const last = s.history.at(-1);
  const bounded = params.queue === "bounded";
  scene.push({ k: "node", id: "clients", shape: "rect", x: 82, y: 72, w: 116, h: 48, label: "customers", sub: last ? `${last.fresh} new + ${last.offered - last.fresh} again` : "", state: "path" });
  // The line. The server takes from the right end, so the oldest requests are there.
  const x = 182;
  const w = 300;
  const most = bounded ? QUEUE_LIMIT : Math.max(400, ...s.history.slice(-SHOW).map((h) => h.queue));
  const dead = gone(s);
  const alive = s.queue.length - dead;
  const wide = (n) => (w * Math.min(n, most)) / most;
  scene.push({ k: "box", id: "line-frame", x, y: 54, w, h: 36, variant: "outline", label: "" });
  if (alive) scene.push({ k: "box", id: "line-alive", x: x + w - wide(dead) - wide(alive), y: 54, w: wide(alive), h: 36, state: "path" });
  if (dead) scene.push({ k: "box", id: "line-dead", x: x + w - wide(dead), y: 54, w: wide(dead), h: 36, state: "warn" });
  const words = !s.queue.length ? "nobody in the line" : `${s.queue.length.toLocaleString("en-US")} in the line, ${dead.toLocaleString("en-US")} of them have left`;
  scene.push({ k: "text", id: "line-label", x: x + w / 2, y: 107, text: words + (bounded ? ` (limit ${QUEUE_LIMIT})` : ""), size: 12 });
  scene.push({ k: "edge", id: "in", x1: 141, y1: 72, x2: 180, y2: 72, arrow: true, state: "muted" });
  scene.push({ k: "edge", id: "out", x1: 484, y1: 72, x2: 550, y2: 72, arrow: true, state: "muted" });
  scene.push({ k: "node", id: "server", shape: "rect", x: 622, y: 72, w: 132, h: 48, label: "server", sub: `${CAPACITY} a second`, state: last && last.good < Math.min(last.fresh, CAPACITY) * 0.5 ? "warn" : "active" });

  const from = Math.max(0, s.history.length - SHOW);
  const pts = s.history.slice(from);
  const top = Math.max(450, ...pts.map((h) => h.offered));
  const p = plot({ id: "chart", x: 62, y: 156, w: 630, h: 216, xDomain: [from, from + SHOW], yDomain: [0, top], xLabel: "second", yLabel: "requests a second", ticks: 4, format: (v) => String(Math.round(v)) });
  scene.push(...p.prims);
  const line = (key, state) => {
    if (pts.length < 2) return;
    scene.push({ k: "path", id: `line-${key}`, points: pts.map((h, i) => [p.sx(from + i), p.sy(h[key])]), state, width: key === "good" ? 3 : 2, smooth: false });
  };
  line("offered", "warn");
  line("fresh", "path");
  line("good", "done");
  return scene;
}

function panels(s) {
  const last = s.history.at(-1);
  return [
    { label: "Requests coming in", value: last ? `${last.offered} a second` : "-" },
    { label: "Goodput", value: last ? `${last.good} a second` : "-", state: last && last.good === 0 ? "warn" : undefined },
    { label: "In the line", value: last ? s.queue.length : 0 },
    { label: "Work for nobody", value: s.served ? `${Math.round((100 * s.wasted) / s.served)}%` : "0%", state: s.wasted ? "warn" : undefined },
  ];
}

function caption(s, r, normal) {
  const t = s.now - 1;
  const base = `Second ${t}: ${r.fresh} new requests${r.rushing ? " (the rush)" : ""}, ${r.offered - r.fresh} that ask again, and ${r.good} answers that somebody was waiting for.`;
  if (!r.rushing && r.good === 0 && r.fresh > 0) {
    if (s.downSince == null) s.downSince = t;
    if (t - s.downSince >= 10) {
      const shorter = s.queue.length < s.history.at(-11).queue;
      return `${base} It has been like this for ${t - s.downSince} seconds. ${shorter ? "But the line is getting shorter, so it will end." : "Nothing is broken, and nothing gets better."}`;
    }
    return `${base} The server works at full speed, for people who have left. Everybody who gets no answer asks again.`;
  }
  if (s.downSince != null && !r.rushing && r.good >= Math.min(normal, CAPACITY) * 0.95 && r.good > 0) {
    s.downSince = null;
    return `${base} It is back. With ${normal} new requests a second, the line has become short enough.`;
  }
  if (r.refused) return `${base} The line is full, so ${r.refused} got a quick "no".`;
  if (r.skipped) return `${base} The server skipped ${r.skipped} requests whose clients had left.`;
  return base;
}

export default {
  title: "Five seconds of rush",
  size: [W, H],
  layout: "wide",
  legend: [
    ["path", "new requests, and people who are waiting"],
    ["warn", "all requests with the retries, and people who have left"],
    ["done", "answers in time (goodput)"],
  ],
  fields: [
    { name: "traffic", label: "New requests a second", type: "range", min: 0, max: 120, step: 5, value: 80, keep: true },
    { name: "queue", label: "The line", type: "select", value: "unbounded", keep: true, options: [{ value: "unbounded", label: "no limit" }, { value: "bounded", label: "at most 200" }] },
    { name: "expired", label: "Who has left", type: "select", value: "serve", keep: true, options: [{ value: "serve", label: "is served all the same" }, { value: "drop", label: "is skipped" }] },
    { name: "retries", label: "No answer?", type: "select", value: "naive", keep: true, options: [{ value: "naive", label: "everybody asks again" }, { value: "budget", label: "one retry for ten new ones" }] },
  ],
  actions: [
    { id: "go", label: "Run 10 seconds", primary: true },
    { id: "long", label: "Run 60 seconds" },
    { id: "rush", label: "Rush: 5 seconds of 400", primary: true },
    { id: "restart", label: "Restart the server" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState();
    const rec = new Recorder(() => draw(s, params));
    rec.snap(`This server gives ${CAPACITY} answers a second. Customers wait for ${TIMEOUT} seconds, and try up to ${MAX_ATTEMPTS} times. Let it run for 10 seconds, and then send the rush.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const rec = new Recorder(() => draw(s, params));
    const n = Number(params.traffic);
    const normal = Math.max(0, Math.min(120, Math.round(Number.isFinite(n) ? n : 80)));
    if (s.now > 1500) throw inputError("That was a long evening. Press Reset.");
    if (id === "restart") {
      const { dead, waiting } = restart(s, params, normal);
      rec.snap(`The server restarts, and the line is gone. ${dead.toLocaleString("en-US")} requests in it were from people who had left. The other ${waiting.toLocaleString("en-US")} see an error now, all at the same moment.`, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "rush") s.rush = 5;
    const seconds = { rush: 5, go: 10, long: 60 }[id];
    if (!seconds) throw inputError("Unknown action.");
    for (let i = 0; i < seconds; i++) {
      const r = step(s, params, normal);
      rec.snap(caption(s, r, normal), { panels: panels(s) });
    }
    return rec.frames;
  },
};
