// One thread, many tasks: how an async event loop interleaves work while
// requests are in flight, why gather beats awaiting in turn, what a blocking
// call does to everyone else, and how a semaphore caps concurrency.
import { Recorder, parseNumbers, inputError } from "./engine.js";

const W = 700;
const H = 356;
const X0 = 104;
const X1 = W - 20;
const TOP = 64;
const ROW = 52;
const CPU = 20; // ms of CPU work before and after each request
const LIMIT = 2;
const BLOCK = 400; // the blocking call in task 2

const ms = (n) => `${Math.round(n)} ms`;

const CODE = {
  sequential: ["async def fetch(url):", "  r = await send(url)", "  return parse(r)", "for url in urls:", "  await fetch(url)"],
  gather: ["async def fetch(url):", "  r = await send(url)", "  return parse(r)", "await gather(", "  *map(fetch, urls))"],
  blocking: ["async def fetch(url):", "  r = await send(url)", "  return parse(r)", "# task 2 instead calls", "time.sleep(0.4)  # blocks!"],
  limit: ["sem = Semaphore(2)", "async def fetch(url):", "  async with sem:", "    r = await send(url)", "    return parse(r)"],
};
const LINES = {
  sequential: { send: 2, parse: 3 },
  gather: { send: 2, parse: 3 },
  blocking: { send: 2, parse: 3, block: 5 },
  limit: { send: 4, parse: 5, wait: 3 },
};

function simulate(mode, ios) {
  const n = ios.length;
  const tasks = ios.map((io, i) => ({
    id: i,
    phases: mode === "blocking" && i === 1 ? [{ kind: "block", d: BLOCK }] : [{ kind: "cpu", d: CPU }, { kind: "io", d: io }, { kind: "cpu", d: CPU }],
    phase: 0,
    segs: [],
    readyAt: null,
    doneAt: null,
    created: mode === "sequential" ? null : 0,
  }));
  const loopSegs = [];
  const events = []; // { t, caption, line }
  let now = 0;
  let ready = [];
  let pending = []; // { task, until }
  let permits = LIMIT;
  const waitingForPermit = [];

  const makeReady = (task, at) => {
    task.readyAt = at;
    ready.push(task);
  };
  const start = (task, at) => {
    task.created = at;
    if (mode === "limit") {
      if (permits === 0) {
        task.permitWaitFrom = at;
        waitingForPermit.push(task);
        return false;
      }
      permits--;
    }
    makeReady(task, at);
    return true;
  };

  if (mode === "sequential") start(tasks[0], 0);
  else tasks.forEach((t) => start(t, 0));
  events.push({
    t: 0,
    caption:
      mode === "sequential"
        ? `Fetch ${n} URLs, awaiting each one before starting the next. One thread runs everything.`
        : mode === "limit"
          ? `Start all ${n} fetches at once, but a semaphore lets only ${LIMIT} run at a time. ${n - LIMIT} must wait for a free slot.`
          : `Start all ${n} fetches at once with gather. They're tasks on one event loop, one thread.`,
    line: mode === "sequential" ? 4 : mode === "limit" ? 1 : 4,
  });

  let guard = 0;
  while (tasks.some((t) => t.doneAt == null) && guard++ < 200) {
    if (!ready.length) {
      // Idle until the next I/O completes.
      pending.sort((a, b) => a.until - b.until);
      const next = pending.shift();
      if (!next) break;
      loopSegs.push({ t0: now, t1: next.until, kind: "idle" });
      now = next.until;
      makeReady(next.task, now);
      events.push({ t: now, caption: `Nothing is ready to run, so the loop sleeps until the next response arrives: task ${next.task.id + 1}'s, at ${ms(now)}. Waiting costs no CPU.`, line: null });
      continue;
    }
    const task = ready.shift();
    if (task.readyAt < now) task.segs.push({ t0: task.readyAt, t1: now, kind: "queued" });
    const ph = task.phases[task.phase];
    const first = task.phase === 0;
    task.segs.push({ t0: now, t1: now + ph.d, kind: ph.kind === "block" ? "block" : "run" });
    loopSegs.push({ t0: now, t1: now + ph.d, kind: ph.kind === "block" ? "block" : "run", task: task.id });
    const lines = LINES[mode];
    let caption;
    let line;
    if (ph.kind === "block") {
      const victims = pending.filter((p) => p.until < now + ph.d).map((p) => p.task.id + 1);
      const waiting = ready.map((t) => t.id + 1);
      caption = `Task ${task.id + 1} calls time.sleep(), which blocks the whole thread for ${ms(ph.d)}. The loop can't switch to anything else${victims.length ? `: task ${victims.join(" and ")} can't handle ${victims.length > 1 ? "their responses" : "its response"} when ${victims.length > 1 ? "they arrive" : "it arrives"}` : ""}${waiting.length ? `, and task ${waiting.join(" and ")} can't even start` : ""}.`;
      line = lines.block;
    } else if (first) {
      caption = `The loop runs task ${task.id + 1} until it reaches await send(). The request goes out, and task ${task.id + 1} hands control back to the loop.`;
      line = lines.send;
    } else {
      caption = `The loop resumes task ${task.id + 1} with its response${task.readyAt < now ? ` (it arrived at ${ms(task.readyAt)} but the loop was busy)` : ""}. It parses it and finishes.`;
      line = lines.parse;
    }
    now += ph.d;
    task.phase++;
    // Responses that arrived while this slice ran are now ready, in arrival order.
    pending.sort((a, b) => a.until - b.until);
    while (pending.length && pending[0].until <= now) {
      const p = pending.shift();
      makeReady(p.task, p.until);
    }
    const nextPh = task.phases[task.phase];
    if (nextPh && nextPh.kind === "io") {
      task.segs.push({ t0: now, t1: now + nextPh.d, kind: "io" });
      pending.push({ task, until: now + nextPh.d });
      task.phase++;
    } else if (!nextPh) {
      task.doneAt = now;
      if (mode === "limit") {
        permits++;
        const waiter = waitingForPermit.shift();
        if (waiter) {
          permits--;
          waiter.segs.push({ t0: waiter.permitWaitFrom, t1: now, kind: "slot" });
          makeReady(waiter, now);
          caption += ` Its slot goes to task ${waiter.id + 1}, which has been waiting since ${ms(waiter.permitWaitFrom)}.`;
        }
      }
      if (mode === "sequential" && task.id + 1 < n) {
        start(tasks[task.id + 1], now);
        caption += ` Only now does the loop start task ${task.id + 2}.`;
      }
    }
    events.push({ t: now, caption, line });
  }
  const total = now;
  const serial = ios.reduce((a, b) => a + b + 2 * CPU, 0);
  events.push({
    t: total,
    caption:
      mode === "sequential"
        ? `All done at ${ms(total)}: the sum of every request's time. The loop spent most of it idle. Switch to gather to overlap the waiting.`
        : mode === "blocking"
          ? `All done at ${ms(total)}. One blocking call delayed every other task. In async code, use await asyncio.sleep(), or move blocking work to a thread with asyncio.to_thread().`
          : mode === "limit"
            ? `All done at ${ms(total)}, never more than ${LIMIT} requests in flight. Slower than unlimited, but kind to the server and to your own memory.`
            : `All done at ${ms(total)}, close to the slowest single request, instead of ${ms(serial)} one after another. One thread, no locks: the tasks only switch at await.`,
    line: null,
  });
  return { tasks, loopSegs, events, total };
}

function draw(sim, now, mode) {
  const scale = (X1 - X0) / Math.max(sim.total, 1);
  const X = (t) => X0 + t * scale;
  const scene = [];
  const rows = [{ label: "event loop", segs: sim.loopSegs }, ...sim.tasks.map((t) => ({ label: `task ${t.id + 1}`, segs: t.segs, task: t }))];
  rows.forEach((row, r) => {
    const y = TOP + r * ROW;
    scene.push({ k: "text", id: `rl${r}`, x: X0 - 12, y, text: row.label, variant: r === 0 ? "title" : "muted", anchor: "end", size: 16 });
    if (r === 0) scene.push({ k: "edge", id: "sep", x1: 16, y1: y + ROW / 2, x2: X1, y2: y + ROW / 2, state: "muted" });
    row.segs.forEach((seg, i) => {
      if (seg.t0 >= now && !(seg.t0 === now && seg.t1 === now)) return;
      if (seg.kind === "idle") return;
      const t1 = Math.min(seg.t1, now);
      const w = Math.max(3, (t1 - seg.t0) * scale);
      const state = { run: "active", io: "path", queued: "compare", block: "warn", slot: "ghost" }[seg.kind];
      const label = r === 0 && seg.kind !== "idle" ? `${seg.task + 1}` : seg.kind === "io" && w > 70 ? "waiting" : "";
      scene.push({ k: "node", id: `seg${r}-${i}`, shape: "rect", x: X(seg.t0) + w / 2, y, w, h: r === 0 ? 32 : 28, label: w > 14 ? label : "", state });
    });
    if (row.task && row.task.doneAt != null && row.task.doneAt <= now) {
      scene.push({ k: "text", id: `done${r}`, x: X(row.task.doneAt) + 8, y, text: "✓", anchor: "start", size: 16, state: "done" });
    }
  });
  // Clock line.
  const cx = X(now);
  scene.push({ k: "edge", id: "clock", x1: cx, y1: TOP - 24, x2: cx, y2: TOP + (rows.length - 1) * ROW + 20, dashed: true, state: "muted" });
  scene.push({ k: "text", id: "clockl", x: cx, y: TOP - 34, text: ms(now), variant: "muted", size: 14, anchor: cx > X1 - 30 ? "end" : "middle" });
  return scene;
}

export default {
  title: "One thread, many tasks: the event loop",
  size: [W, H],
  legend: [
    ["active", "running on the loop"],
    ["path", "waiting for I/O"],
    ["compare", "ready, loop busy"],
    ["warn", "blocking the loop"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Program",
      type: "select",
      value: "gather",
      options: [
        { value: "sequential", label: "await one at a time" },
        { value: "gather", label: "gather: all at once" },
        { value: "blocking", label: "gather, one blocking call" },
        { value: "limit", label: "gather with a limit of 2", sets: { ios: "300, 200, 400, 150" } },
      ],
    },
    { name: "ios", label: "Request times (ms)", value: "300, 200, 400", size: 16, keep: true },
  ],
  runLabel: "Run",

  setup(params) {
    const mode = Object.keys(CODE).includes(params.mode) ? params.mode : "gather";
    const ios = parseNumbers(params.ios, { min: 50, max: 800, limit: 5 });
    if (ios.length < 2) throw inputError("Give at least two request times, from 50 to 800 ms.");
    const sim = simulate(mode, ios);
    let now = 0;
    const rec = new Recorder(() => draw(sim, now, mode));
    const panels = () => {
      const done = sim.tasks.filter((t) => t.doneAt != null && t.doneAt <= now).length;
      const inflight = sim.tasks.filter((t) => t.segs.some((s) => s.kind === "io" && s.t0 <= now && s.t1 > now)).length;
      return [
        { label: "Time", value: ms(now) },
        { label: "Requests in flight", value: inflight },
        { label: "Finished", value: `${done} of ${sim.tasks.length}` },
      ];
    };
    for (const ev of sim.events) {
      now = ev.t;
      rec.snap(ev.caption, { code: mode, line: ev.line, panels: panels() });
    }
    return { state: sim, frames: rec.frames, code: CODE };
  },
};
