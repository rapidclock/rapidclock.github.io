// A line of jobs and three workers. A job is either deleted when a worker takes
// it, or only lent out for a while. The reader crashes workers, puts in broken
// jobs and makes the loan too short. The queue and the worker are the ones of
// the page's Python program.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 430;
const NAMES = ["A", "B", "C"];
const REST = 5; // ticks that a crashed worker needs to come back
const TAKES = [4, 3, 5, 4, 3, 5, 4, 5, 3];

function newState() {
  const s = { now: 0, count: 0, jobs: [], all: new Map(), workers: NAMES.map((name) => ({ name, has: null, receipt: 0, left: 0, down: 0 })), said: [] };
  for (let i = 0; i < 5; i++) put(s);
  return s;
}

function settings(s, params) {
  s.lend = params.how !== "delete";
  s.loan = Math.max(2, Math.min(20, Math.round(Number(params.loan) || 8)));
  s.maxTries = params.tries === "3" ? 3 : Infinity;
}

function put(s, broken = false) {
  const n = ++s.count;
  const job = { n, takes: broken ? 3 : TAKES[(n - 1) % TAKES.length], broken, hiddenUntil: 0, tries: 0, done: 0, where: "line" };
  s.jobs.push(job);
  s.all.set(n, job);
}

function take(s) {
  if (!s.lend) {
    const job = s.jobs.shift();
    if (job) job.where = "hand";
    return job;
  }
  for (const job of [...s.jobs]) {
    if (job.hiddenUntil > s.now) continue;
    if (job.tries >= s.maxTries) {
      s.jobs.splice(s.jobs.indexOf(job), 1);
      job.where = "aside";
      s.said.push(`Job ${job.n} has been tried ${job.tries} times. It is set aside, where a person can look at it.`);
      continue;
    }
    job.tries++;
    job.hiddenUntil = s.now + s.loan;
    return job;
  }
  return null;
}

function tick(s) {
  s.said = [];
  for (const job of s.jobs) {
    if (job.hiddenUntil && job.hiddenUntil === s.now) s.said.push(`Nobody has confirmed job ${job.n} in time. It is back in the line.`);
  }
  for (const w of s.workers) {
    if (w.down) {
      if (--w.down === 0) s.said.push(`${w.name} is back, and remembers nothing.`);
      continue;
    }
    const job = w.has;
    if (!job) {
      const next = take(s);
      if (!next) continue;
      Object.assign(w, { has: next, receipt: next.tries, left: next.takes });
      s.said.push(s.lend ? `${w.name} borrows job ${next.n} for ${s.loan} ticks${next.tries > 1 ? `. It is try number ${next.tries}` : ""}.` : `${w.name} takes job ${next.n}, and it is deleted from the line.`);
    } else if (w.left) {
      if (--w.left) continue;
      if (job.broken) s.said.push(`Job ${job.n} goes wrong, as always.`);
      else {
        job.done++;
        s.said.push(job.done > 1 ? `${w.name} has finished job ${job.n}. That is done for the ${job.done === 2 ? "second" : job.done === 3 ? "third" : `${job.done}th`} time now.` : `${w.name} has finished job ${job.n}. The mail is out.`);
      }
    } else {
      w.has = null;
      if (!s.lend) {
        if (job.broken) job.where = "lost";
        else job.where = "done";
        continue;
      }
      if (job.broken) continue;
      const at = s.jobs.indexOf(job);
      if (at < 0 || job.tries !== w.receipt) s.said.push(`${w.name} wants to confirm job ${job.n}, but the loan has run out and somebody else has it. This does not count.`);
      else {
        s.jobs.splice(at, 1);
        job.where = "done";
        s.said.push(`${w.name} confirms job ${job.n}, and it is deleted.`);
      }
    }
  }
  s.now++;
}

function draw(s) {
  const scene = [];
  const label = (id, x, y, text) => scene.push({ k: "text", id, x, y, text, size: 15, variant: "title", anchor: "start" });
  const cell = (job, x, y, extra = {}) => scene.push({ k: "node", id: `job${job.n}`, shape: "rect", x, y, w: 42, h: 32, label: String(job.n), state: job.broken ? "warn" : "path", ...extra });

  const free = s.jobs.filter((j) => j.hiddenUntil <= s.now);
  const lent = s.jobs.filter((j) => j.hiddenUntil > s.now);
  label("t-line", 20, 24, "in the line");
  free.slice(0, 9).forEach((job, i) => cell(job, 42 + (i % 3) * 50, 60 + Math.floor(i / 3) * 40));
  if (free.length > 9) scene.push({ k: "text", id: "more", x: 20, y: 172, text: `and ${free.length - 9} more`, size: 13, variant: "muted", anchor: "start" });

  if (s.lend || lent.length) {
    label("t-lent", 204, 24, "lent out, time left");
    lent.slice(0, 5).forEach((job, i) => {
      const y = 60 + i * 38;
      const left = job.hiddenUntil - s.now;
      const held = s.workers.some((w) => w.has === job && w.receipt === job.tries);
      cell(job, 226, y);
      scene.push({ k: "box", id: `bar${job.n}`, x: 256, y: y - 7, w: Math.max(2, (104 * left) / s.loan), h: 14, state: held ? "done" : "warn" });
      scene.push({ k: "text", id: `left${job.n}`, x: 366, y, text: String(left), size: 13, variant: "mono", anchor: "start" });
    });
  }

  label("t-work", 440, 24, "workers");
  s.workers.forEach((w, i) => {
    const y = 64 + i * 58;
    scene.push({ k: "node", id: `w${w.name}`, shape: "circle", r: 20, x: 462, y, label: w.name, state: w.down ? "ghost" : w.has ? "active" : undefined });
    if (w.down) scene.push({ k: "text", id: `say${w.name}`, x: 494, y, text: "crashed", size: 14, state: "warn", anchor: "start" });
    else if (!w.has) scene.push({ k: "text", id: `say${w.name}`, x: 494, y, text: "free", size: 14, variant: "muted", anchor: "start" });
    else {
      const late = s.lend && w.has.tries !== w.receipt;
      const share = 1 - w.left / w.has.takes;
      if (!s.lend) cell(w.has, 516, y);
      else scene.push({ k: "text", id: `say${w.name}`, x: 494, y: y - 12, text: `job ${w.has.n}${late ? ", too late" : ""}`, size: 14, anchor: "start", state: late ? "warn" : undefined });
      const bx = s.lend ? 494 : 546;
      scene.push({ k: "box", id: `frame${w.name}`, x: bx, y: y + (s.lend ? 2 : -7), w: 130, h: 14, variant: "outline" });
      if (share > 0) scene.push({ k: "box", id: `work${w.name}`, x: bx, y: y + (s.lend ? 2 : -7), w: 130 * share, h: 14, state: "active" });
    }
  });

  scene.push({ k: "edge", id: "rule", x1: 16, y1: 256, x2: W - 16, y2: 256, state: "muted" });
  const row = (id, y, title, list, state) => {
    label(id, 20, y, title);
    list.slice(-10).forEach((job, i) => {
      cell(job, 164 + i * 52, y, { state });
      if (job.done > 1) scene.push({ k: "text", id: `times${job.n}`, x: 164 + i * 52, y: y + 26, text: `${job.done} times`, size: 12, state: "warn" });
    });
    if (!list.length) scene.push({ k: "text", id: `${id}-none`, x: 146, y, text: "none", size: 13, variant: "muted", anchor: "start" });
  };
  const all = [...s.all.values()];
  row("t-done", 288, "done", all.filter((j) => j.where === "done"), "done");
  row("t-lost", 344, "lost", all.filter((j) => j.where === "lost"), "warn");
  row("t-aside", 394, "set aside", all.filter((j) => j.where === "aside"), "compare");
  return scene;
}

function panels(s) {
  const all = [...s.all.values()];
  const twice = all.filter((j) => j.done > 1).length;
  const lost = all.filter((j) => j.where === "lost").length;
  return [
    { label: "Tick", value: s.now },
    { label: "Finished", value: `${all.filter((j) => j.where === "done").length} of ${all.length}` },
    { label: "Done more than once", value: twice, state: twice ? "warn" : undefined },
    { label: "Lost", value: lost, state: lost ? "warn" : undefined },
  ];
}

export default {
  title: "Jobs and workers",
  size: [W, H],
  layout: "wide",
  legend: [
    ["path", "a job"],
    ["warn", "a broken job, or something lost"],
    ["done", "done"],
  ],
  fields: [
    { name: "how", label: "When a worker takes a job", type: "select", value: "delete", options: [{ value: "delete", label: "it is deleted" }, { value: "lend", label: "it is lent out" }] },
    { name: "loan", label: "Lent out for", type: "range", min: 2, max: 20, value: 8, keep: true, format: (v) => `${v} ticks`, when: { how: "lend" } },
    { name: "tries", label: "Tries", type: "select", value: "all", keep: true, when: { how: "lend" }, options: [{ value: "all", label: "no limit" }, { value: "3", label: "3, then set aside" }] },
  ],
  actions: [
    { id: "one", label: "One tick", primary: true },
    { id: "ten", label: "Ten ticks", primary: true },
    { id: "crash", label: "Crash worker A" },
    { id: "put", label: "3 more jobs" },
    { id: "broken", label: "A broken job" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState();
    settings(s, params);
    const rec = new Recorder(() => draw(s));
    rec.snap(
      s.lend
        ? "Five jobs are waiting. Each needs 3 to 5 ticks of work. A worker only borrows a job, and has to confirm it when the work is done. If the confirmation does not come in time, the job is back in the line."
        : "Five jobs are waiting. Each needs 3 to 5 ticks of work. When a worker takes one, it is deleted from the line. Press One tick a few times, and then crash worker A while it is busy.",
      { panels: panels(s) },
    );
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    settings(s, params);
    const rec = new Recorder(() => draw(s));
    const snap = (text) => rec.snap(text, { panels: panels(s) });
    if (id === "one" || id === "ten") {
      if (s.now > 400) throw inputError("400 ticks are over. Press Reset.");
      for (let i = 0; i < (id === "one" ? 1 : 10); i++) {
        tick(s);
        snap(s.said.length ? s.said.join(" ") : s.workers.some((w) => w.has) ? "The workers are at it." : s.jobs.length ? "Nobody has anything to do. The queue is still waiting for a confirmation." : "The line is empty, and all workers are free.");
        if (!s.jobs.length && s.workers.every((w) => !w.has && !w.down)) break;
      }
      return rec.frames;
    }
    if (id === "crash") {
      const w = s.workers[0];
      const job = w.has;
      if (w.down) snap("A is down already.");
      else {
        Object.assign(w, { has: null, down: REST });
        if (!job) snap("A had nothing to do when it crashed. Nothing is lost.");
        else if (!s.lend) {
          if (!job.done) job.where = "lost";
          else job.where = "done";
          snap(job.done ? `A crashes, but job ${job.n} was already done.` : `A crashes in the middle of job ${job.n}. The job is not in the line any more, and nobody else has it. It is lost, and nothing on this picture will ever tell you.`);
        } else snap(job.done ? `A has finished job ${job.n}, and crashes before it can say so. The queue only sees that nobody confirms.` : `A crashes in the middle of job ${job.n}. The queue does not know that. It only waits for the time to run out.`);
      }
      return rec.frames;
    }
    if (s.count >= 30) throw inputError("Thirty jobs are enough. Press Reset.");
    if (id === "broken") {
      put(s, true);
      snap(`Job ${s.count} joins the line. Something is wrong with it: whoever tries it will fail.`);
      return rec.frames;
    }
    for (let i = 0; i < 3; i++) put(s);
    snap("Three more jobs join the line.");
    return rec.frames;
  },
};
