// People who come at random moments, and workers who serve them. The reader
// chooses how busy the workers are on average, how many there are, and whether
// there is one line for all or one for each. On the right, the average wait is
// put on the curve that theory predicts. Time is counted in "works": the time
// that one customer needs on average.
import { Recorder, inputError, plot, rng } from "./engine.js";

const W = 720;
const H = 400;
const TOP = 10; // the chart ends at ten works

function newState(params) {
  const s = { random: rng(7), now: 0, workers: [], lines: [], sum: 0, served: 0, longest: 0, dots: [], next: 0, came: 0, seen: 0 };
  settings(s, params);
  return s;
}

function settings(s, params) {
  const count = Number(params.workers) || 4;
  const own = params.line === "own";
  const even = params.chance === "clock";
  const busy = Math.max(0.1, Math.min(0.99, (Number(params.busy) || 80) / 100));
  const changed = s.count !== count || s.own !== own || s.even !== even;
  if (changed) {
    // Another shop: everybody starts from zero, and the dots belong to the old curve.
    s.workers = Array.from({ length: count }, () => ({ until: 0, who: null }));
    s.lines = Array.from({ length: own ? count : 1 }, () => []);
    s.dots = [];
    s.next = s.now;
  }
  if (changed || s.busy !== busy) Object.assign(s, { sum: 0, served: 0, longest: 0 });
  Object.assign(s, { count, own, even, busy });
}

const gap = (s) => (s.even ? 1 : -Math.log(1 - s.random.next())) / (s.count * s.busy);
const work = (s) => (s.even ? 1 : 0.5 + s.random.next());

function start(s, w, line, at) {
  const who = line.shift();
  Object.assign(w, { who, from: at, until: at + who.takes });
  const waited = at - who.came;
  s.sum += waited;
  s.served++;
  s.longest = Math.max(s.longest, waited);
}

/** Lets time pass, one arrival or one departure after the other. */
function advance(s, until) {
  for (;;) {
    const done = s.workers.reduce((best, w) => (w.who && (!best || w.until < best.until) ? w : best), null);
    const t = Math.min(done ? done.until : Infinity, s.next);
    if (t > until) break;
    if (done && done.until === t) {
      done.who = null;
      const line = s.lines[s.own ? s.workers.indexOf(done) : 0];
      if (line.length) start(s, done, line, t);
    } else {
      const n = ++s.came;
      const mine = s.own ? Math.floor(s.random.next() * s.count) : 0;
      s.lines[mine].push({ n, came: t, takes: work(s) });
      const free = s.own ? (s.workers[mine].who ? null : s.workers[mine]) : s.workers.find((w) => !w.who);
      if (free) start(s, free, s.lines[mine], t);
      s.next = t + gap(s);
    }
  }
  s.now = until;
}

/** The average wait that theory predicts, in works. */
function theory(busy, count, own, even) {
  // Like clockwork: only the choice of a line is left to chance.
  if (even) return own ? Math.max(0, (((1 - 1 / count) * busy) / (1 - busy) - 1 / count) / 2) : 0;
  const n = own ? 1 : count;
  const load = n * busy;
  let term = 1;
  let sum = 1;
  for (let k = 1; k < n; k++) sum += term *= load / k;
  const last = ((term * load) / n) / (1 - busy);
  const waits = last / (sum + last); // the share of people who have to wait
  // The work itself varies only between a half and one and a half: 1/12 is its variance.
  return ((waits / (n * (1 - busy))) * (1 + 1 / 12)) / 2;
}

const waiting = (s) => s.lines.reduce((n, line) => n + line.length, 0);
const idle = (s) => s.workers.filter((w) => !w.who).length;

function draw(s) {
  const scene = [];
  const text = (id, x, y, words, extra = {}) => scene.push({ k: "text", id, x, y, text: words, size: 13, anchor: "start", ...extra });
  text("t-line", 16, 22, s.own ? "a line for each worker" : "one line for all", { variant: "title", size: 14 });
  text("t-work", 300, 22, "workers", { variant: "title", size: 14 });
  const step = Math.min(64, 330 / s.count);
  const wy = (i) => 48 + step / 2 + i * step;
  const person = (who, x, y, state) => scene.push({ k: "node", id: `p${who.n}`, shape: "circle", r: 7, x, y, label: "", state });
  s.workers.forEach((w, i) => {
    scene.push({ k: "node", id: `w${i}`, shape: "rect", x: 330, y: wy(i), w: 52, h: Math.min(34, step - 8), label: w.who ? "" : "free", state: w.who ? "active" : undefined });
    if (w.who) {
      person(w.who, 330, wy(i), "done");
      const share = Math.min(1, (s.now - w.from) / w.who.takes);
      if (share > 0) scene.push({ k: "box", id: `b${i}`, x: 362, y: wy(i) - 5, w: 44 * share, h: 10, state: "active" });
    }
  });
  if (s.own) {
    s.lines.forEach((line, i) => {
      line.slice(0, 14).forEach((who, j) => person(who, 284 - j * 19, wy(i), "path"));
      if (line.length > 14) text(`more${i}`, 12, wy(i), `+${line.length - 14}`, { size: 12, state: "warn" });
    });
  } else {
    const line = s.lines[0];
    line.slice(0, 98).forEach((who, j) => person(who, 284 - (j % 14) * 19, 70 + Math.floor(j / 14) * 40, "path"));
    if (line.length > 98) text("more", 16, 348, `and ${line.length - 98} more`, { size: 12, state: "warn" });
  }

  const p = plot({ id: "wait", x: 470, y: 76, w: 230, h: 254, xDomain: [0, 100], yDomain: [0, TOP], xTicks: [0, 25, 50, 75, 100], yTicks: [0, 2, 4, 6, 8, 10], xLabel: "how busy, in percent", yLabel: "average wait, in works", format: (v) => String(Math.round(v)) });
  scene.push(...p.prims);
  const points = [];
  for (let b = 0; b <= 99.5; b += 0.5) {
    const y = theory(b / 100, s.count, s.own, s.even);
    if (y > TOP) break;
    points.push([p.sx(b), p.sy(y)]);
  }
  scene.push({ k: "path", id: "curve", points, state: "path", width: 2 });
  s.dots.forEach((d, i) => scene.push({ k: "dot", id: `dot${i}`, x: p.sx(d.busy * 100), y: p.sy(Math.min(TOP, d.wait)), r: 5, state: d.wait > TOP ? "warn" : "done" }));
  scene.push({ k: "edge", id: "here", x1: p.sx(s.busy * 100), y1: 76, x2: p.sx(s.busy * 100), y2: 330, state: "active", dashed: true });
  return scene;
}

const mean = (s) => (s.served ? s.sum / s.served : 0);

function panels(s) {
  return [
    { label: "Waiting now", value: waiting(s) },
    { label: "Workers busy", value: `${s.count - idle(s)} of ${s.count}` },
    { label: "Average wait", value: `${mean(s).toFixed(2)} works` },
    { label: "Longest wait", value: `${s.longest.toFixed(1)} works` },
  ];
}

function say(s) {
  const n = waiting(s);
  const free = idle(s);
  const people = n === 1 ? "One person is waiting" : `${n} people are waiting`;
  if (n && free) return `${people}, and at the same time ${free === 1 ? "one worker has" : `${free} workers have`} nothing to do. They are in the wrong line.`;
  if (n) return `${people}. All workers are busy.`;
  if (free === s.count) return "Nobody is there. This free time can't be saved up for later.";
  if (free) return `Nobody has to wait. ${free === 1 ? "One worker is" : `${free} workers are`} free.`;
  return "All workers are busy, and nobody is waiting.";
}

export default {
  title: "How busy is too busy?",
  size: [W, H],
  layout: "wide",
  legend: [
    ["path", "somebody waiting"],
    ["active", "a busy worker"],
    ["done", "being served, and measured averages"],
  ],
  fields: [
    { name: "busy", label: "How busy on average", type: "range", min: 10, max: 99, step: 1, value: 80, keep: true, format: (v) => `${v}%` },
    { name: "workers", label: "Workers", type: "select", value: "4", options: ["1", "2", "4", "8"].map((v) => ({ value: v, label: v })) },
    { name: "line", label: "Lines", type: "select", value: "one", options: [{ value: "one", label: "one for all" }, { value: "own", label: "one for each worker" }] },
    { name: "chance", label: "People come", type: "select", value: "random", options: [{ value: "random", label: "at random" }, { value: "clock", label: "like clockwork" }] },
  ],
  actions: [
    { id: "watch", label: "Watch 5 works", primary: true },
    { id: "long", label: "Let 2,000 works go by", primary: true },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(
      `${s.count === 1 ? "One worker" : `${s.count} workers`}, and so many people that they have to work ${Math.round(s.busy * 100)}% of the time. One person needs one "work" on average. The curve shows how long people have to wait, depending on how busy the workers are.`,
      { panels: panels(s) },
    );
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    settings(s, params);
    const rec = new Recorder(() => draw(s));
    if (id === "watch") {
      for (let i = 0; i < 20; i++) {
        advance(s, s.now + 0.25);
        rec.snap(say(s), { panels: panels(s) });
      }
      return rec.frames;
    }
    if (id === "long") {
      Object.assign(s, { sum: 0, served: 0, longest: 0 });
      advance(s, s.now + 2000);
      if (s.dots.length > 30) s.dots.shift();
      s.dots.push({ busy: s.busy, wait: mean(s) });
      const w = mean(s);
      rec.snap(
        `${s.served.toLocaleString("en-US")} people have been served. On average, they have waited ${w.toFixed(2)} works${w > TOP ? ", more than the picture can show" : ""}, and the unluckiest one ${s.longest.toFixed(1)}. The dot on the right shows this average.${waiting(s) > 20 ? ` ${waiting(s)} people are in the line at the moment.` : ""}`,
        { panels: panels(s) },
      );
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
