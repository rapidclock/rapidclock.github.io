// A shop with a cache in front of its database, second by second. The model and
// the constants are the ones of the page's Python program: 2,000 pages, page n
// is asked for in proportion to 1/n, 1,000 visitors a second, a database that
// answers 100 questions a second, and visitors who leave after 3 seconds.
import { Recorder, inputError, plot, rng } from "./engine.js";

const W = 720;
const H = 430;
const PAGES = 2000;
const VISITORS = 100; // per tick of 0.1 s
const ANSWERS = 10; // per tick
const PATIENCE = 30; // ticks
const TICKS = 10; // per second
const SHOW = 120; // seconds on the chart

const POPULAR = [];
for (let n = 0, sum = 0; n < PAGES; n++) POPULAR.push((sum += 1 / (n + 1)));

function pick(r) {
  const x = r.next() * POPULAR[PAGES - 1];
  let lo = 0;
  let hi = PAGES - 1;
  while (lo < hi) {
    const mid = (lo + hi) >> 1;
    if (POPULAR[mid] > x) hi = mid;
    else lo = mid + 1;
  }
  return lo;
}

const lifetime = (s) => Math.round(s.keep * TICKS * s.r.uniform(0.8, 1.2));

function newState(params) {
  const s = {
    r: rng(4),
    now: 0,
    cache: new Map(), // page -> good until; the order of the map is the order of use
    queue: [], // questions at the database: { page, came: [ticks] }
    underWay: new Map(), // page -> the question that has been asked for it
    history: [], // per second: { ok, asked, queue, hits }
    emptied: null, // the second in which the cache was emptied
    best: 0,
    fell: false,
  };
  settings(s, params);
  // A normal day: the most popular pages are there, some fetched long ago and some just now.
  for (let page = Math.min(PAGES, s.room) - 1; page >= 0; page--) s.cache.set(page, Math.round(s.keep * TICKS * s.r.next()));
  return s;
}

function settings(s, params) {
  const number = (v, lo, hi, or) => Math.max(lo, Math.min(hi, Math.round(Number.isFinite(Number(v)) ? Number(v) : or)));
  s.keep = number(params.keep, 2, 300, 60);
  s.room = number(params.room, 50, PAGES, PAGES);
  s.oneAsks = params.ask === "one";
  s.limit = params.limit === "100" ? 100 : Infinity;
}

function oneSecond(s) {
  let ok = 0;
  let hits = 0;
  let asked = 0;
  let refused = 0;
  for (let t = 0; t < TICKS; t++, s.now++) {
    for (let v = 0; v < VISITORS; v++) {
      const page = pick(s.r);
      const until = s.cache.get(page) ?? 0;
      if (until > s.now) {
        ok++;
        hits++;
        s.cache.delete(page);
        s.cache.set(page, until); // used just now: moves to the end
      } else if (s.oneAsks && s.underWay.has(page)) {
        s.underWay.get(page).came.push(s.now);
      } else if (s.queue.length < s.limit) {
        const question = { page, came: [s.now] };
        s.queue.push(question);
        s.underWay.set(page, question);
        asked++;
      } else refused++;
    }
    for (const { page, came } of s.queue.splice(0, ANSWERS)) {
      s.underWay.delete(page);
      s.cache.delete(page);
      s.cache.set(page, s.now + lifetime(s));
      while (s.cache.size > s.room) s.cache.delete(s.cache.keys().next().value);
      ok += came.filter((c) => s.now - c < PATIENCE).length;
    }
  }
  const seen = new Set();
  let again = 0;
  for (const { page } of s.queue) {
    if (seen.has(page) || (s.cache.get(page) ?? 0) > s.now) again++;
    seen.add(page);
  }
  const h = { ok: Math.min(1000, ok), hits, asked, refused, queue: s.queue.length, again };
  s.history.push(h);
  return h;
}

function draw(s) {
  const last = s.history.at(-1);
  const scene = [];
  const n = (v) => v.toLocaleString("en-US");
  scene.push({ k: "node", id: "visitors", shape: "rect", x: 74, y: 62, w: 124, h: 52, label: "visitors", sub: "1,000 a second", state: "path" });
  scene.push({ k: "edge", id: "e1", x1: 137, y1: 62, x2: 180, y2: 62, arrow: true, state: "muted" });
  const fresh = [...s.cache.values()].filter((until) => until > s.now).length;
  scene.push({ k: "text", id: "cache-title", x: 250, y: 22, text: "cache", size: 15, variant: "title" });
  scene.push({ k: "box", id: "cache-frame", x: 182, y: 36, w: 136, h: 52, variant: "outline", label: "" });
  const full = fresh / PAGES;
  if (full > 0) scene.push({ k: "box", id: "cache-fill", x: 182, y: 88 - 52 * full, w: 136, h: 52 * full, state: "done" });
  scene.push({ k: "text", id: "cache-n", x: 250, y: 106, text: `${n(fresh)} good pages`, size: 13, variant: "mono" });
  scene.push({ k: "edge", id: "e2", x1: 320, y1: 62, x2: 364, y2: 62, arrow: true, state: last && last.asked > 100 ? "warn" : "muted" });
  scene.push({ k: "text", id: "misses", x: 342, y: 44, text: last ? n(last.asked) : "", size: 13, variant: "mono", state: last && last.asked > 100 ? "warn" : undefined });
  const wait = last ? last.queue / 100 : 0;
  scene.push({ k: "text", id: "queue-title", x: 446, y: 22, text: "waiting questions", size: 15, variant: "title" });
  scene.push({ k: "box", id: "queue-frame", x: 366, y: 36, w: 160, h: 52, variant: "outline", label: "" });
  if (wait) scene.push({ k: "box", id: "queue-fill", x: 366 + 160 * (1 - Math.min(1, wait / 60)), y: 36, w: Math.max(3, 160 * Math.min(1, wait / 60)), h: 52, state: wait > 3 ? "warn" : "compare" });
  scene.push({ k: "text", id: "queue-n", x: 446, y: 106, text: last && last.queue ? `${n(last.queue)}: ${wait < 1 ? "under 1" : Math.round(wait)} s wait` : "none", size: 13, variant: "mono", state: wait > 3 ? "warn" : undefined });
  scene.push({ k: "edge", id: "e3", x1: 528, y1: 62, x2: 572, y2: 62, arrow: true, state: "muted" });
  scene.push({ k: "node", id: "db", shape: "rect", x: 640, y: 62, w: 132, h: 52, label: "database", sub: "100 a second", state: wait > 3 ? "warn" : "active" });

  const from = Math.max(0, s.history.length - SHOW);
  const pts = s.history.slice(from);
  const p = plot({ id: "chart", x: 62, y: 158, w: 634, h: 214, xDomain: [from, from + SHOW], yDomain: [0, 1000], xLabel: "seconds", xTicks: [0, 1, 2, 3, 4].map((i) => from + (i * SHOW) / 4), yTicks: [0, 250, 500, 750, 1000] });
  scene.push(...p.prims);
  scene.push({ k: "edge", id: "limit", x1: p.sx(from), y1: p.sy(100), x2: p.sx(from + SHOW), y2: p.sy(100), dashed: true, state: "active" });
  scene.push({ k: "text", id: "limit-text", x: 694, y: p.sy(100) - 10, text: "the database can do 100", size: 12, variant: "muted", anchor: "end" });
  if (s.emptied != null && s.emptied >= from) {
    const x = p.sx(s.emptied);
    scene.push({ k: "edge", id: "emptied", x1: x, y1: 158, x2: x, y2: 372, dashed: true, state: "muted" });
    scene.push({ k: "text", id: "emptied-text", x: x + 5, y: 168, text: "emptied", size: 12, variant: "muted", anchor: "start" });
  }
  const line = (key, state, width) => {
    if (pts.length > 1) scene.push({ k: "path", id: `line-${key}`, points: pts.map((h, i) => [p.sx(from + i), p.sy(h[key])]), state, width });
  };
  line("asked", "warn", 2);
  line("ok", "done", 3);
  return scene;
}

function panels(s) {
  const last = s.history.at(-1);
  if (!last) return [{ label: "Hit rate", value: "-" }, { label: "Questions to the database", value: "-" }, { label: "Got their page in time", value: "-" }];
  return [
    { label: "Hit rate", value: `${(last.hits / 10).toFixed(1)}%` },
    { label: "Questions to the database", value: `${last.asked} a second`, state: last.asked > 100 ? "warn" : undefined },
    { label: "Got their page in time", value: `${Math.round(last.ok / 10)}%`, state: last.ok < 950 ? "warn" : "done" },
    { label: "Waiting for nothing", value: last.queue ? `${last.again} of ${last.queue}` : "0" },
  ];
}

function caption(s, h) {
  const second = s.history.length;
  const since = s.emptied == null ? null : second - s.emptied;
  const base = `Second ${second}: ${h.hits} of 1,000 visitors find their page in the cache.`;
  const wait = Math.round(h.queue / 100);
  if (h.ok < 950 && s.best >= 950 && since != null && since > 20 && h.queue > 300) s.fell = true;
  if (since != null) s.best = Math.max(s.best, h.ok);
  if (since === 1) {
    return s.oneAsks
      ? `${base} The cache is empty, but nobody asks for a page that somebody else has already asked for. ${h.asked} questions go to the database.`
      : `${base} The cache is empty, and everybody asks for themselves. ${h.asked} questions reach a database that answers 100 a second.`;
  }
  if (s.fell && h.ok < 950) {
    return `${base} The pages that were fetched after the restart have expired, and the database is still working on old questions. ${h.again} of the ${h.queue} waiting ones ask for something that is already there, or that stands in the line before them. The traffic is the same as before the restart.`;
  }
  if (h.queue > 300) {
    return `${base} ${h.queue} questions are waiting, so a new one needs ${wait} seconds. Visitors leave after 3. ${h.again > h.queue / 4 ? `${h.again} of these answers bring nothing new.` : "Their answers will still fill the cache."}`;
  }
  if (h.refused) return `${base} The line is full, so ${h.refused} hear "try again later" at once. Each answer that comes back fills the cache.`;
  if (h.asked > 100) return `${base} The others ask the database, ${h.asked} in this second. It can do 100, so a line forms.`;
  if (since != null && h.ok >= 950 && since < 60) return `${base} ${h.asked} questions for the database, and it can do 100. The visitors have their pages again.`;
  return `${base} That leaves ${h.asked} questions for the database, which can do 100.`;
}

export default {
  title: "A cache in front of a database",
  size: [W, H],
  layout: "wide",
  legend: [
    ["done", "visitors who get their page in time"],
    ["warn", "questions to the database"],
  ],
  fields: [
    { name: "ask", label: "When a page is missing", type: "select", value: "all", keep: true, options: [{ value: "all", label: "everybody asks" }, { value: "one", label: "one asks, the others wait" }] },
    { name: "limit", label: "Waiting at the database", type: "select", value: "none", keep: true, options: [{ value: "none", label: "no limit" }, { value: "100", label: "at most 100" }] },
    { name: "keep", label: "A page is good for", type: "range", min: 2, max: 300, step: 1, value: 60, keep: true, format: (v) => `${v} s` },
    { name: "room", label: "Room for", type: "range", min: 50, max: PAGES, step: 50, value: PAGES, keep: true, format: (v) => `${Number(v).toLocaleString("en-US")} pages` },
  ],
  actions: [
    { id: "go", label: "Run 10 seconds", primary: true },
    { id: "empty", label: "Empty the cache" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap("A normal day. The shop has 2,000 pages, and a few of them get most of the visits. 1,000 visitors come in a second. The database could never serve them all, because it answers 100 questions a second. Press Run 10 seconds.", { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    settings(s, params);
    while (s.cache.size > s.room) s.cache.delete(s.cache.keys().next().value);
    const rec = new Recorder(() => draw(s));
    if (id === "empty") {
      s.cache.clear();
      s.emptied = s.history.length;
      s.best = 0;
      s.fell = false;
      rec.snap("The cache has been restarted, and everything in it is gone. No page of the shop is lost, the database has them all. Now run it.", { panels: panels(s) });
      return rec.frames;
    }
    if (id !== "go") throw inputError("Unknown action.");
    if (s.history.length >= 1200) throw inputError("Twenty minutes are over. Press Reset.");
    for (let i = 0; i < 10; i++) {
      const h = oneSecond(s);
      rec.snap(caption(s, h), { panels: panels(s) });
    }
    return rec.frames;
  },
};
