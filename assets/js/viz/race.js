// Two threads, one shared counter (or two locks). You are the scheduler:
// step each thread yourself and find the interleavings that lose updates
// or deadlock, then see how a mutex, an atomic or lock ordering prevents them.
import { Recorder, inputError } from "./engine.js";

const W = 690;
const H = 320;
const COL = { A: 18, B: 436 };
const MID = 340;
const LINE_Y = 92;
const LINE_H = 34;
const COLOR = { A: "path", B: "new" };

const PROGRAMS = {
  unsafe: [
    { op: "load", text: "tmp = counter" },
    { op: "add", text: "tmp = tmp + 1" },
    { op: "store", text: "counter = tmp" },
  ],
  mutex: [
    { op: "lock", lock: "m", text: "lock(m)" },
    { op: "load", text: "tmp = counter" },
    { op: "add", text: "tmp = tmp + 1" },
    { op: "store", text: "counter = tmp" },
    { op: "unlock", lock: "m", text: "unlock(m)" },
  ],
  atomic: [{ op: "fetchadd", text: "counter.fetch_add(1)" }],
};

const LOCK_PROGRAMS = {
  deadlock: {
    A: [
      { op: "lock", lock: "a", text: "lock(a)" },
      { op: "lock", lock: "b", text: "lock(b)" },
      { op: "work", text: "move money a → b" },
      { op: "unlock", lock: "b", text: "unlock(b)" },
      { op: "unlock", lock: "a", text: "unlock(a)" },
    ],
    B: [
      { op: "lock", lock: "b", text: "lock(b)" },
      { op: "lock", lock: "a", text: "lock(a)" },
      { op: "work", text: "move money b → a" },
      { op: "unlock", lock: "a", text: "unlock(a)" },
      { op: "unlock", lock: "b", text: "unlock(b)" },
    ],
  },
  ordered: {
    A: [
      { op: "lock", lock: "a", text: "lock(a)" },
      { op: "lock", lock: "b", text: "lock(b)" },
      { op: "work", text: "move money a → b" },
      { op: "unlock", lock: "b", text: "unlock(b)" },
      { op: "unlock", lock: "a", text: "unlock(a)" },
    ],
    B: [
      { op: "lock", lock: "a", text: "lock(a)" },
      { op: "lock", lock: "b", text: "lock(b)" },
      { op: "work", text: "move money b → a" },
      { op: "unlock", lock: "b", text: "unlock(b)" },
      { op: "unlock", lock: "a", text: "unlock(a)" },
    ],
  },
};

const other = (t) => (t === "A" ? "B" : "A");

function program(s, t) {
  return s.counterMode ? PROGRAMS[s.mode] : LOCK_PROGRAMS[s.mode][t];
}

function draw(s) {
  const scene = [];
  for (const t of ["A", "B"]) {
    const th = s.threads[t];
    const x = COL[t];
    const prog = program(s, t);
    const status = th.done ? "finished" : th.waiting ? `waiting for lock ${th.waiting}` : s.counterMode && s.rounds > 1 ? `round ${th.round + 1} of ${s.rounds}` : "ready";
    scene.push({ k: "text", id: `title${t}`, x, y: 40, text: `Thread ${t}`, variant: "title", anchor: "start", size: 20, state: COLOR[t] });
    scene.push({ k: "text", id: `status${t}`, x, y: 64, text: status, variant: "muted", anchor: "start", size: 15, state: th.waiting ? "compare" : undefined });
    prog.forEach((line, i) => {
      const current = !th.done && i === th.pc;
      scene.push({
        k: "text",
        id: `line${t}${i}`,
        x: x + 22,
        y: LINE_Y + i * LINE_H,
        text: line.text,
        variant: "mono",
        anchor: "start",
        size: 17,
        state: current ? (th.waiting ? "compare" : "active") : th.done ? "muted" : undefined,
      });
    });
    if (!th.done) scene.push({ k: "text", id: `pc${t}`, x: x + 6, y: LINE_Y + th.pc * LINE_H, text: "▶", anchor: "middle", size: 16, state: th.waiting ? "compare" : "active" });
    if (s.counterMode && s.mode !== "atomic") {
      scene.push({ k: "text", id: `tmp${t}`, x: x + 22, y: LINE_Y + prog.length * LINE_H + 14, text: `tmp = ${th.tmp ?? "?"}`, variant: "mono", anchor: "start", size: 18, state: th.tmp == null ? "muted" : COLOR[t] });
    }
  }
  if (s.counterMode) {
    scene.push({ k: "text", id: "clabel", x: MID, y: 70, text: "shared counter", variant: "muted", size: 15 });
    scene.push({ k: "node", id: "counter", shape: "rect", x: MID, y: 112, w: 96, h: 56, label: String(s.counter), state: s.flash });
    if (s.mode === "mutex") lockNode(scene, s, "m", 222);
  } else {
    lockNode(scene, s, "a", 112);
    lockNode(scene, s, "b", 222);
  }
  return scene;
}

function lockNode(scene, s, name, y) {
  const owner = s.locks[name];
  scene.push({ k: "text", id: `l${name}label`, x: MID, y: y - 42, text: `lock ${name}`, variant: "muted", size: 15 });
  scene.push({ k: "node", id: `lock${name}`, shape: "rect", x: MID, y, w: 112, h: 50, label: owner ? `held by ${owner}` : "free", state: owner ? COLOR[owner] : "ghost" });
}

function panels(s) {
  if (!s.counterMode) {
    const done = s.threads.A.done && s.threads.B.done;
    return [{ label: "Transfers done", value: (s.threads.A.done ? 1 : 0) + (s.threads.B.done ? 1 : 0) }, { label: "Status", value: s.deadlock ? "deadlock" : done ? "finished" : "running", state: s.deadlock ? "warn" : done ? "done" : undefined }];
  }
  return [
    { label: "Counter", value: s.counter },
    { label: "Increments that ran", value: s.incs },
    { label: "Lost updates", value: s.lost, state: s.lost ? "warn" : undefined },
  ];
}

function runnable(s, t) {
  const th = s.threads[t];
  if (th.done) return false;
  const line = program(s, t)[th.pc];
  return !(line.op === "lock" && s.locks[line.lock] && s.locks[line.lock] !== t);
}

function checkDeadlock(s) {
  const { A, B } = s.threads;
  s.deadlock = !A.done && !B.done && !runnable(s, "A") && !runnable(s, "B");
  if (s.deadlock) for (const t of ["A", "B"]) s.threads[t].waiting = program(s, t)[s.threads[t].pc].lock;
  return s.deadlock;
}

function step(s, t, rec) {
  const th = s.threads[t];
  const code = s.mode;
  s.flash = undefined;
  if (th.done) {
    rec.snap(s.threads[other(t)].done ? "Both threads have finished. Press Reset to try another schedule." : `Thread ${t} has finished. Step thread ${other(t)}.`, { code, panels: panels(s) });
    return;
  }
  if (s.deadlock) {
    rec.snap(`Neither thread can move: each holds the lock the other is waiting for. This is a deadlock, and real programs stay stuck forever. Press Reset to start again.`, { code, panels: panels(s) });
    return;
  }
  const prog = program(s, t);
  const line = prog[th.pc];
  let caption = "";
  switch (line.op) {
    case "lock": {
      const owner = s.locks[line.lock];
      if (owner && owner !== t) {
        th.waiting = line.lock;
        if (checkDeadlock(s)) {
          caption = `Thread ${t} needs lock ${line.lock}, but ${owner} holds it. And ${owner} is waiting for the lock ${t} holds. Deadlock: neither can ever continue. The fix is a single rule: every thread takes the locks in the same order.`;
        } else {
          caption = `Thread ${t} tries to take lock ${line.lock}, but ${owner} holds it, so ${t} blocks until it's released. ${t} can't do anything else meanwhile.`;
        }
        rec.snap(caption, { code, panels: panels(s) });
        return;
      }
      s.locks[line.lock] = t;
      caption = th.waiting ? `Lock ${line.lock} is free now, so thread ${t} finally takes it and carries on.` : `Thread ${t} takes lock ${line.lock}. Until it lets go, any other thread that asks for ${line.lock} has to wait.`;
      th.waiting = null;
      break;
    }
    case "unlock":
      s.locks[line.lock] = null;
      caption = `Thread ${t} releases lock ${line.lock}.${s.threads[other(t)].waiting === line.lock ? ` Thread ${other(t)} was waiting for it and can now take it.` : ""}`;
      break;
    case "load":
      th.tmp = s.counter;
      th.loadedVersion = s.version;
      caption = `Thread ${t} reads the counter (${s.counter}) into its own local variable tmp.`;
      break;
    case "add":
      th.tmp += 1;
      caption = `Thread ${t} adds 1 to its local copy: tmp is now ${th.tmp}. The shared counter is still ${s.counter}.`;
      break;
    case "store": {
      const stale = s.version !== th.loadedVersion;
      s.counter = th.tmp;
      s.version++;
      s.incs++;
      s.lost = s.incs - s.counter; // one late write can wipe out two increments, or none that still counted
      if (stale) {
        s.flash = "warn";
        caption = `Thread ${t} writes ${th.tmp} to the counter. But ${other(t)} changed the counter after ${t} read it, and ${t} just overwrote that change. Lost so far: ${s.lost}.`;
      } else {
        s.flash = "done";
        caption = `Thread ${t} writes ${th.tmp} back to the counter.`;
      }
      th.tmp = null;
      break;
    }
    case "fetchadd":
      s.counter += 1;
      s.version++;
      s.incs++;
      s.flash = "done";
      caption =
        s.incs === 1
          ? `Thread ${t} adds 1 to the counter in a single, indivisible step: the hardware makes sure no other thread can get in between the read and the write. Counter is ${s.counter}.`
          : `Thread ${t} atomically adds 1. Counter is ${s.counter}.`;
      break;
    case "work":
      caption = `Thread ${t} holds both locks and does its work safely.`;
      break;
  }
  th.pc++;
  if (th.pc >= prog.length) {
    th.pc = 0;
    th.round++;
    if (th.round >= s.rounds) th.done = true;
  }
  if (s.threads.A.done && s.threads.B.done) {
    if (s.counterMode) {
      const expected = 2 * s.rounds;
      caption +=
        s.counter === expected
          ? ` Both threads are done and the counter is ${s.counter}, as expected.`
          : ` Both threads are done. The counter is ${s.counter}, but ${expected} increments ran: ${expected - s.counter} lost.${s.mode === "unsafe" ? " Try the mutex or the atomic version." : ""}`;
    } else {
      caption += " Both transfers completed.";
    }
  } else if (!s.counterMode && checkDeadlock(s)) {
    const need = (t) => program(s, t)[s.threads[t].pc].lock;
    caption += ` Now A needs lock ${need("A")}, which B holds, and B needs lock ${need("B")}, which A holds. Neither can ever move: deadlock.`;
  }
  rec.snap(caption, { code, panels: panels(s) });
}

const CODE = {
  unsafe: ["for _ in range(n):", "  counter += 1", "# += is three steps:", "# read, add, write"],
  mutex: ["for _ in range(n):", "  with m:", "    counter += 1"],
  atomic: ["for _ in range(n):", "  counter.fetch_add(1)"],
  deadlock: ["# A: transfer(a, b)", "# B: transfer(b, a)", "def transfer(x, y):", "  with x:", "    with y:", "      move money"],
  ordered: ["def transfer(x, y):", "  first, second =", "    sorted([x, y])", "  with first:", "    with second:", "      move money"],
};

export default {
  title: "Two threads, one shared value",
  size: [W, H],
  legend: [
    ["path", "thread A"],
    ["new", "thread B"],
    ["compare", "blocked"],
    ["warn", "lost update"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Program",
      type: "select",
      value: "unsafe",
      options: [
        { value: "unsafe", label: "counter += 1, no lock" },
        { value: "mutex", label: "counter += 1, with a mutex" },
        { value: "atomic", label: "Atomic increment" },
        { value: "deadlock", label: "Two locks, opposite order" },
        { value: "ordered", label: "Two locks, same order" },
      ],
    },
    { name: "rounds", label: "Increments per thread", type: "number", value: 2 },
  ],
  actions: [
    { id: "A", label: "Step thread A", primary: true },
    { id: "B", label: "Step thread B", primary: true },
    { id: "auto", label: "Random schedule" },
  ],
  runLabel: "Reset",

  setup(params) {
    const mode = Object.keys(CODE).includes(params.mode) ? params.mode : "unsafe";
    const counterMode = mode in PROGRAMS;
    const rounds = counterMode ? Number(params.rounds) : 1;
    if (counterMode && (!Number.isInteger(rounds) || rounds < 1 || rounds > 3)) throw inputError("Increments per thread must be 1, 2 or 3.");
    const thread = () => ({ pc: 0, round: 0, tmp: null, loadedVersion: 0, waiting: null, done: false });
    const s = { mode, counterMode, rounds, counter: 0, version: 0, incs: 0, lost: 0, locks: { m: null, a: null, b: null }, threads: { A: thread(), B: thread() }, deadlock: false, flash: undefined };
    const rec = new Recorder(() => draw(s));
    const intro = {
      unsafe: `Both threads add 1 to a shared counter, ${rounds} time${rounds === 1 ? "" : "s"} each, so it should end at ${2 * rounds}. You're the scheduler: step the threads in any order. Try reading in both threads before either writes.`,
      mutex: "Same counter, but each increment happens while holding lock m. Try to make the threads interfere now.",
      atomic: "Same counter, but the increment is a single atomic instruction. There's nothing to interleave.",
      deadlock: "Two bank transfers. A moves money from account a to b, B from b to a. Each locks both accounts, but in opposite orders. Try taking one lock in each thread.",
      ordered: "The same transfers, but both threads take the locks in the same order: a, then b. Try to make them deadlock now.",
    }[mode];
    rec.snap(intro, { code: mode, panels: panels(s) });
    return { state: s, frames: rec.frames, code: CODE };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "A" || id === "B") {
      step(s, id, rec);
      return rec.frames;
    }
    // Random schedule: keep picking a runnable thread until both finish or they deadlock.
    let guard = 0;
    while (!(s.threads.A.done && s.threads.B.done) && guard++ < 60) {
      const choices = ["A", "B"].filter((t) => runnable(s, t));
      if (!choices.length) {
        checkDeadlock(s);
        // Let the blocked thread try, so the deadlock is explained.
        step(s, ["A", "B"].find((t) => !s.threads[t].done), rec);
        break;
      }
      step(s, choices[Math.floor(Math.random() * choices.length)], rec);
    }
    if (!rec.frames.length) rec.snap("Both threads have finished. Press Reset to try another schedule.", { code: s.mode, panels: panels(s) });
    return rec.frames;
  },
};
