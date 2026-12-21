// Event time against processing time. Dots sit at (when it happened, when it
// arrived). One-minute windows are bands; the watermark (largest event time
// seen minus the allowed lateness) closes a window when it passes the
// window's right edge. Same rule as the page's windowed_counts program.
import { Recorder, inputError, plot } from "./engine.js";

const W = 720;
const H = 440;
const SIZE = 60;
const WINDOWS = 4;
const LATE_EVENT = 52;

// [event time, delay in seconds]. Most arrive within two seconds. Three
// arrive out of order by a few seconds; one (52) arrives 25 seconds late.
const EVENTS = [
  [5, 1], [14, 2], [26, 1], [37, 2], [48, 1], [57, 2], [LATE_EVENT, 25],
  [63, 1], [74, 1], [86, 2], [95, 1], [108, 2], [118, 7],
  [121, 1], [133, 2], [141, 6], [144, 1], [159, 2], [172, 1],
  [184, 2], [203, 1], [211, 8], [214, 1], [229, 2],
].map(([t, d], i) => ({ i, t, a: t + d }));

// An event is out of order if an event that happened later arrived before it.
for (const e of EVENTS) e.ooo = EVENTS.some((o) => o.t > e.t && o.a < e.a) && e.t !== LATE_EVENT;

const ORDER = [...EVENTS].sort((x, y) => x.a - y.a);
const TRUE_COUNTS = Array.from({ length: WINDOWS }, (_, w) => EVENTS.filter((e) => Math.floor(e.t / SIZE) === w).length);
const END = 250;

const clock = (s) => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, "0")}`;

function newState(params) {
  return {
    byEvent: params.time !== "processing",
    update: params.late === "update",
    lateness: Number(params.lateness ?? 5),
    now: 0,
    arrived: [],
    status: {}, // event index -> "ok" | "ooo" | "dropped" | "corrected" | "wrong"
    counts: Array(WINDOWS).fill(0),
    emitted: Array(WINDOWS).fill(null), // { count, at }
    flash: {},
    maxSeen: -Infinity,
    watermark: -Infinity,
    missed: 0,
    wrong: 0,
    done: false,
  };
}

const PX = 80;
const PY = 40;
const PW = 580;
const PH = 240;

function draw(s) {
  const { prims, sx, sy } = plot({
    id: "p",
    x: PX,
    y: PY,
    w: PW,
    h: PH,
    xDomain: [0, 240],
    yDomain: [0, END],
    xTicks: [0, 60, 120, 180, 240],
    yTicks: [0, 60, 120, 180, 240],
    xLabel: "event time: when it happened",
    yLabel: "arrival time: when the system heard of it",
    format: clock,
  });
  const scene = [];
  // Windows as bands: vertical by event time, horizontal by processing time.
  for (let w = 0; w < WINDOWS; w++) {
    const state = w % 2 ? "active" : "done";
    if (s.byEvent) scene.push({ k: "box", id: `band${w}`, x: sx(w * SIZE), y: PY, w: sx(SIZE) - sx(0), h: PH, state, opacity: 0.55 });
    else scene.push({ k: "box", id: `band${w}`, x: PX, y: sy((w + 1) * SIZE), w: PW, h: sy(0) - sy(SIZE), state, opacity: 0.55 });
  }
  scene.push(...prims);
  // The arrival clock: a horizontal line that rises as time passes.
  const ny = sy(Math.min(s.now, END));
  scene.push({ k: "edge", id: "now", x1: PX, y1: ny, x2: PX + PW, y2: ny, state: "muted", dashed: true });
  scene.push({ k: "text", id: "now-l", x: PX + PW + 6, y: ny, text: `now ${clock(s.now)}`, anchor: "start", size: 11, variant: "muted" });
  if (s.byEvent && s.watermark > 0) {
    const wx = sx(Math.min(240, s.watermark));
    scene.push({ k: "edge", id: "wm", x1: wx, y1: PY - 6, x2: wx, y2: PY + PH, state: "compare", width: 3 });
    scene.push({ k: "text", id: "wm-l", x: wx, y: PY - 14, text: `watermark ${clock(s.watermark)}`, size: 11, state: "compare" });
  }
  for (const e of s.arrived) {
    const st = s.status[e.i];
    const state = st === "dropped" || st === "wrong" ? "warn" : st === "corrected" ? "new" : st === "ooo" ? "compare" : "path";
    if (st === "ooo" || st === "dropped" || st === "corrected" || st === "wrong") {
      scene.push({ k: "dot", id: `ring${e.i}`, x: sx(e.t), y: sy(e.a), r: 10, state: "ghost" });
    }
    scene.push({ k: "dot", id: `e${e.i}`, x: sx(e.t), y: sy(e.a), r: 5, state, shape: st === "dropped" ? "cross" : "circle" });
  }
  // One result box per window.
  const bw = (PW - 3 * 12) / WINDOWS;
  for (let w = 0; w < WINDOWS; w++) {
    const em = s.emitted[w];
    const x = PX + w * (bw + 12) + bw / 2;
    const label = em ? `${em.count} events` : `open: ${s.counts[w]} so far`;
    const sub = em ? `${s.byEvent ? "" : "by arrival · "}emitted at ${clock(em.at)}` : `${clock(w * SIZE)} to ${clock((w + 1) * SIZE)}`;
    const wrong = em && em.count !== TRUE_COUNTS[w];
    const state = s.flash[`w${w}`] ?? (em ? (wrong ? "warn" : "done") : "ghost");
    scene.push({ k: "node", id: `res${w}`, shape: "rect", x, y: 380, w: bw, h: 44, label, sub, state });
  }
  scene.push({ k: "text", id: "res-title", x: PX, y: 340, text: `${s.byEvent ? "Event-time" : "Processing-time"} windows, results (true counts ${TRUE_COUNTS.join(", ")})`, anchor: "start", size: 12, variant: "muted" });
  return scene;
}

function panels(s) {
  const out = s.emitted.map((em, w) => (em ? Math.round(em.at - (w + 1) * SIZE) : null)).filter((v) => v != null);
  return [
    { label: "Results emitted", value: `${s.emitted.filter(Boolean).length} of ${WINDOWS}` },
    s.byEvent
      ? { label: "Events missed", value: s.missed, state: s.missed ? "warn" : undefined }
      : { label: "Events in the wrong window", value: s.wrong, state: s.wrong ? "warn" : undefined },
    { label: "Delay from window end to result", value: out.length ? `${out[out.length - 1]} s (last)` : "none yet" },
  ];
}

function emitClosed(s, rec) {
  for (let w = 0; w < WINDOWS; w++) {
    if (s.emitted[w] || (w + 1) * SIZE > s.watermark) continue;
    s.emitted[w] = { count: s.counts[w], at: s.now };
    s.flash = { [`w${w}`]: "new" };
    rec.snap(`The watermark passed ${clock((w + 1) * SIZE)}, the end of window ${w + 1}. The system now believes it has seen every event in it, so it emits ${s.counts[w]} and frees the window's memory. That came ${Math.round(s.now - (w + 1) * SIZE)} seconds after the window ended.`, { panels: panels(s) });
  }
}

function arriveByEvent(s, e, rec) {
  s.now = e.a;
  s.arrived.push(e);
  s.flash = {};
  s.maxSeen = Math.max(s.maxSeen, e.t);
  const w = Math.floor(e.t / SIZE);
  if (s.emitted[w]) {
    if (s.update) {
      s.counts[w]++;
      s.emitted[w] = { count: s.counts[w], at: s.now };
      s.status[e.i] = "corrected";
      s.flash = { [`w${w}`]: "new" };
      rec.snap(`An event from ${clock(e.t)} arrives at ${clock(e.a)}, ${e.a - e.t} seconds late, after window ${w + 1} closed. With Update result the window's result is reissued: ${s.counts[w] - 1} becomes ${s.counts[w]}. Whoever consumes the results must accept corrections.`, { panels: panels(s) });
    } else {
      s.missed++;
      s.status[e.i] = "dropped";
      rec.snap(`An event from ${clock(e.t)} arrives at ${clock(e.a)}, ${e.a - e.t} seconds late. Window ${w + 1} already closed with ${s.emitted[w].count}, so with Drop it is thrown away. That result is now wrong by one, for good.`, { panels: panels(s) });
    }
  } else {
    s.counts[w]++;
    s.status[e.i] = e.ooo ? "ooo" : "ok";
    if (e.ooo) rec.snap(`An event from ${clock(e.t)} arrives at ${clock(e.a)}, after a later event. It is out of order, but the watermark (${clock(Math.max(0, s.watermark))}) has not passed the end of its window, so it is counted in window ${w + 1}.`, { panels: panels(s) });
    else rec.snap(`An event from ${clock(e.t)} arrives at ${clock(e.a)} and is counted in window ${w + 1}.`, { panels: panels(s) });
  }
  const before = s.watermark;
  s.watermark = Math.max(s.watermark, s.maxSeen - s.lateness);
  if (s.watermark !== before) emitClosed(s, rec);
}

function arriveByProcessing(s, e, rec) {
  // Close every window whose end the clock has passed.
  for (let w = 0; w < WINDOWS; w++) {
    if (!s.emitted[w] && (w + 1) * SIZE <= e.a) {
      s.now = (w + 1) * SIZE;
      s.emitted[w] = { count: s.counts[w], at: s.now };
      s.flash = { [`w${w}`]: "new" };
      rec.snap(`The clock reaches ${clock(s.now)}. Processing-time window ${w + 1} closes on time and emits ${s.counts[w]}, ${s.counts[w] === TRUE_COUNTS[w] ? "which happens to be right" : `but ${TRUE_COUNTS[w]} events really happened in that minute`}.`, { panels: panels(s) });
    }
  }
  s.now = e.a;
  s.arrived.push(e);
  s.flash = {};
  const w = Math.min(WINDOWS - 1, Math.floor(e.a / SIZE));
  s.counts[w]++;
  const right = Math.floor(e.t / SIZE);
  if (w !== right) {
    s.wrong++;
    s.status[e.i] = "wrong";
    rec.snap(`An event from ${clock(e.t)} arrives at ${clock(e.a)}. Processing time only looks at the arrival, so it is counted in window ${w + 1}, not window ${right + 1} where it happened.`, { panels: panels(s) });
  } else {
    s.status[e.i] = "ok";
    rec.snap(`An event from ${clock(e.t)} arrives at ${clock(e.a)} and is counted in window ${w + 1} by its arrival time.`, { panels: panels(s) });
  }
}

export default {
  title: "Windows, event time and the watermark",
  size: [W, H],
  layout: "wide",
  legend: [
    ["path", "event, counted"],
    ["compare", "arrived out of order"],
    ["warn", "missed or in the wrong window"],
    ["new", "result just emitted or corrected"],
  ],
  fields: [
    { name: "time", label: "Windows by", type: "select", value: "event", options: [{ value: "event", label: "Event time" }, { value: "processing", label: "Processing time" }] },
    { name: "late", label: "Late events", type: "select", value: "drop", when: { time: "event" }, options: [{ value: "drop", label: "Drop" }, { value: "update", label: "Update result" }] },
    { name: "lateness", label: "Allowed lateness (s)", type: "range", min: 0, max: 30, step: 1, value: 5, when: { time: "event" } },
  ],
  actions: [
    { id: "play", label: "Play", primary: true },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(
      s.byEvent
        ? `24 events over four minutes. A window closes when the watermark (newest event time seen, minus ${s.lateness} s of allowed lateness) passes its right edge. Press Play.`
        : "24 events over four minutes, counted by when they arrive. A window closes when the clock reaches its end, without waiting for anything. Press Play.",
      { panels: panels(s) },
    );
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    if (id !== "play") throw inputError("Unknown action.");
    if (s.done) throw inputError("All events have arrived. Press Reset to run again.");
    const rec = new Recorder(() => draw(s));
    for (const e of ORDER) (s.byEvent ? arriveByEvent : arriveByProcessing)(s, e, rec);
    s.now = END;
    s.flash = {};
    for (let w = 0; w < WINDOWS; w++) {
      if (!s.emitted[w]) s.emitted[w] = { count: s.counts[w], at: s.byEvent ? END : (w + 1) * SIZE };
    }
    if (s.byEvent) s.watermark = 240;
    s.done = true;
    const wrongWindows = s.emitted.filter((em, w) => em.count !== TRUE_COUNTS[w]).length;
    let end;
    if (!s.byEvent) end = `The input ends. ${s.wrong} events were counted in the wrong minute, so ${wrongWindows} of 4 ${wrongWindows === 1 ? "result is" : "results are"} wrong, and a slower network would have made them more wrong.`;
    else if (s.missed) end = `The input ends and the last window is flushed. ${s.missed === 1 ? "One event was" : `${s.missed} events were`} missed, so ${wrongWindows} of 4 ${wrongWindows === 1 ? "result is" : "results are"} wrong (true counts ${TRUE_COUNTS.join(", ")}). Raise the allowed lateness, or choose Update result.`;
    else end = `The input ends and the last window is flushed. Every result is correct. The price: results came later, or one was corrected after it was first emitted.`;
    rec.snap(end, { panels: panels(s) });
    return rec.frames;
  },
};
