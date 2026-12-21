// A bounded buffer guarded by a monitor: one lock and two condition
// variables. The reader is the scheduler: nothing moves until a thread's Step
// button is pressed. Runs the same rules as the program on "Waiting for a
// Condition": wait() releases the lock and sleeps in one step (except in the
// Lost wake-up preset), notify() wakes one sleeper, and a woken thread must
// win the lock back before it continues.
import { Recorder, inputError } from "./engine.js";

const W = 680;
const H = 360;
const CAP = 2;

const PRODUCER = ["acquire(lock)", "while buffer full:", "  wait(not_full)", "put(item)", "notify(not_empty)", "release(lock)"];
const CONSUMER = {
  while: ["acquire(lock)", "while buffer empty:", "  wait(not_empty)", "item = take()", "notify(not_full)", "release(lock)"],
  if: ["acquire(lock)", "if buffer empty:", "  wait(not_empty)", "item = take()", "notify(not_full)", "release(lock)"],
  lost: ["acquire(lock)", "while buffer empty:", "  release(lock)", "  sleep(not_empty)", "item = take()", "notify(not_full)", "release(lock)"],
};
const CODE = { producer: PRODUCER, consumer_while: CONSUMER.while, consumer_if: CONSUMER.if, consumer_lost: CONSUMER.lost };

const NAMES = { p: "Producer", c1: "Consumer 1", c2: "Consumer 2" };
const HOME = { p: { x: 105, y: 150 }, c1: { x: 580, y: 95 }, c2: { x: 580, y: 235 } };

function consumerKind(s) {
  return s.preset === "lost" ? "lost" : s.recheck;
}

function lines(s, id) {
  return id === "p" ? PRODUCER : CONSUMER[consumerKind(s)];
}

function codeKey(s, id) {
  return id === "p" ? "producer" : `consumer_${consumerKind(s)}`;
}

function newState(params) {
  return {
    recheck: params.recheck === "if" ? "if" : "while",
    preset: params.preset === "lost" ? "lost" : "free",
    buffer: [],
    owner: null,
    notEmpty: [],
    notFull: [],
    next: 1,
    produced: 0,
    consumed: 0,
    wakeups: 0,
    wasted: 0,
    broken: false,
    t: { p: thread(), c1: thread(), c2: thread() },
    flash: null,
  };
}

function thread() {
  // pc is a 0-based index into the thread's lines. status: run, sleeping,
  // woken (notified, needs the lock), or released (lost wake-up preset,
  // between releasing the lock and going to sleep).
  return { pc: 0, status: "run", item: null };
}

function tokenPos(s, id) {
  const t = s.t[id];
  if (t.status === "sleeping") {
    const q = id === "p" ? s.notFull : s.notEmpty;
    const i = q.indexOf(id);
    return id === "p" ? { x: 432, y: 268 } : { x: 245 + i * 50, y: 268 };
  }
  if (t.status === "woken") {
    const order = ["p", "c1", "c2"].filter((k) => s.t[k].status === "woken");
    return { x: 260 + order.indexOf(id) * 70, y: 333 };
  }
  return HOME[id];
}

function draw(s) {
  const scene = [];
  // Lock
  const holder = s.owner ? NAMES[s.owner] : "free";
  scene.push({ k: "node", id: "lock", shape: "rect", x: 340, y: 44, w: 150, h: 42, label: s.owner ? "locked" : "open", sub: `held by: ${holder}`, state: s.owner ? "active" : "done" });
  // Buffer slots
  for (let i = 0; i < CAP; i++) {
    const v = s.buffer[i];
    let state = v != null ? "new" : undefined;
    if (s.flash?.slot === i) state = s.flash.state;
    scene.push({ k: "node", id: `slot${i}`, shape: "rect", x: 310 + i * 60, y: 150, w: 52, h: 52, label: v != null ? String(v) : "", state });
  }
  scene.push({ k: "text", id: "buf-label", x: 340, y: 112, text: `buffer (${s.buffer.length} of ${CAP})`, variant: "muted" });
  // Waiting areas and the woken strip
  scene.push({ k: "box", id: "wait-item", x: 220, y: 240, w: 170, h: 56, label: "waiting for an item", state: s.notEmpty.length ? "compare" : undefined });
  scene.push({ k: "box", id: "wait-room", x: 400, y: 240, w: 70, h: 56, label: "for room", state: s.notFull.length ? "compare" : undefined });
  scene.push({ k: "box", id: "woken", x: 220, y: 312, w: 250, h: 42, label: "woken, needs the lock", variant: "outline" });
  // Thread home boxes with their current line
  for (const id of ["p", "c1", "c2"]) {
    const t = s.t[id];
    const h = HOME[id];
    const ln = lines(s, id)[t.pc].trim();
    const where = { run: `next: ${ln}`, sleeping: "asleep", woken: "woken: re-acquire lock", released: `next: ${ln}` }[t.status];
    scene.push({ k: "box", id: `home-${id}`, x: h.x - 85, y: h.y - 46, w: 170, h: 92, label: NAMES[id], state: s.flash?.thread === id ? s.flash.state : undefined, variant: "outline" });
    scene.push({ k: "text", id: `line-${id}`, x: h.x, y: h.y + 30, text: where, size: 12, variant: "mono" });
    const pos = tokenPos(s, id);
    const state = t.status === "sleeping" ? "muted" : t.status === "woken" ? "compare" : s.owner === id ? "active" : undefined;
    scene.push({ k: "node", id: `tok-${id}`, x: pos.x, y: pos.y - (pos === h ? 8 : 0), r: 19, label: id === "p" ? "P" : id.toUpperCase(), state });
  }
  if (s.flash?.lostToken) scene.push({ k: "node", id: "lost-wake", x: 300, y: 205, r: 14, label: "!", state: "warn" });
  return scene;
}

function panels(s) {
  return [
    { label: "Items produced", value: s.produced },
    { label: "Items consumed", value: s.consumed },
    { label: "Wake-ups sent", value: s.wakeups },
    { label: "Wake-ups that found nobody", value: s.wasted, state: s.wasted ? "warn" : undefined },
  ];
}

function waitingFor(s, id) {
  const t = s.t[id];
  if (t.status === "sleeping") return id === "p" ? "room in the buffer (a notify on not_full)" : "an item (a notify on not_empty)";
  return null;
}

function stuckMessage(s) {
  const runnable = ["p", "c1", "c2"].filter((id) => s.t[id].status !== "sleeping");
  if (runnable.length) return null;
  const who = ["p", "c1", "c2"].map((id) => `${NAMES[id]} waits for ${waitingFor(s, id)}`).join("; ");
  return `Every thread is asleep, so nobody is left to send the notify they are waiting for. ${who}. Press Reset.`;
}

function step(s, id) {
  if (s.broken) throw inputError("The consumer took from an empty buffer and the program has crashed. Press Reset.");
  const stuck = stuckMessage(s);
  if (stuck) throw inputError(stuck);
  const t = s.t[id];
  const name = NAMES[id];
  const ls = lines(s, id);
  if (t.status === "sleeping") throw inputError(`${name} is asleep, waiting for ${waitingFor(s, id)}. Another thread has to notify it.`);
  if (t.status === "woken") {
    if (s.owner) throw inputError(`${name} has been woken but must re-acquire the lock first, and ${NAMES[s.owner]} holds it.`);
    s.owner = id;
    t.status = "run";
    if (id !== "p" && consumerKind(s) === "if") {
      t.pc = 3;
      return [`${name} wins the lock back. With if, it does not test the buffer again: it goes straight to take().`, 3];
    }
    t.pc = 1;
    return [`${name} wins the lock back and goes round the while loop, so it will test the buffer again before taking anything.`, 2];
  }
  const line = ls[t.pc].trim();
  const at = t.pc + 1;
  if (line === "acquire(lock)") {
    if (s.owner) throw inputError(`${name} is waiting for the lock, which ${NAMES[s.owner]} holds.`);
    s.owner = id;
    t.pc++;
    return [`${name} takes the lock. No other thread can touch the buffer until it is released.`, at];
  }
  if (line.startsWith("while buffer full")) {
    if (s.buffer.length >= CAP) {
      t.pc++;
      return [`The buffer is full, so the producer must wait for room. A slow consumer makes the producer slow down instead of piling up work: that is backpressure.`, at];
    }
    t.pc = 3;
    return [`There is room in the buffer, so the producer skips the wait.`, at];
  }
  if (line.startsWith("while buffer empty") || line.startsWith("if buffer empty")) {
    if (!s.buffer.length) {
      t.pc++;
      return [`The buffer is empty, so ${name} must wait for an item.`, at];
    }
    t.pc = ls.findIndex((l) => l.startsWith("item"));
    return [`There is an item in the buffer, so ${name} skips the wait.`, at];
  }
  if (line.startsWith("wait(")) {
    s.owner = null;
    t.status = "sleeping";
    (id === "p" ? s.notFull : s.notEmpty).push(id);
    // After waking, the thread re-acquires the lock (handled above).
    return [`${name} releases the lock and goes to sleep in one indivisible step, so no notify can slip in between. The lock is open again.`, at];
  }
  if (line === "release(lock)" && id !== "p" && s.preset === "lost" && t.pc === 2) {
    s.owner = null;
    t.status = "released";
    t.pc++;
    return [`${name} releases the lock but has not gone to sleep yet. Releasing and sleeping are two separate steps here. Try stepping the producer now.`, at];
  }
  if (line.startsWith("sleep(")) {
    t.status = "sleeping";
    s.notEmpty.push(id);
    t.pc = 0; // after a wake-up it starts again from acquire
    const lost = s.buffer.length > 0;
    return [lost ? `${name} goes to sleep, but the item it is waiting for has already arrived and its notify found nobody. Nothing will ever wake it for that item.` : `${name} goes to sleep waiting for an item.`, at];
  }
  if (line === "put(item)") {
    const item = s.next++;
    s.buffer.push(item);
    s.produced++;
    s.flash = { slot: s.buffer.length - 1, state: "new" };
    t.pc++;
    return [`The producer puts item ${item} in the buffer.`, at];
  }
  if (line === "item = take()") {
    if (!s.buffer.length) {
      s.broken = true;
      s.flash = { slot: 0, state: "warn", thread: id };
      return [`${name} takes from an empty buffer and crashes. Being woken only meant "something changed", and the other consumer got there first. With while it would have checked again.`, at];
    }
    t.item = s.buffer.shift();
    s.consumed++;
    s.flash = { thread: id, state: "done" };
    t.pc++;
    return [`${name} takes item ${t.item}.`, at];
  }
  if (line.startsWith("notify(")) {
    const q = line.includes("not_empty") ? s.notEmpty : s.notFull;
    s.wakeups++;
    t.pc++;
    if (!q.length) {
      s.wasted++;
      s.flash = { lostToken: true };
      return [`${name} notifies, but nobody is asleep on ${line.includes("not_empty") ? "not_empty" : "not_full"}. A notify is not remembered: this wake-up is gone.`, at];
    }
    const woken = q.shift();
    s.t[woken].status = "woken";
    return [`${name} notifies, and ${NAMES[woken]} moves to the woken strip. It is only eligible to run: it still needs the lock, and another thread may get there first.`, at];
  }
  if (line === "release(lock)") {
    s.owner = null;
    t.pc = 0;
    return [`${name} releases the lock and starts its loop again.`, at];
  }
  throw inputError("Nothing to do.");
}

export default {
  title: "A bounded buffer with a lock and two condition variables",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "holds the lock"],
    ["compare", "woken, needs the lock"],
    ["new", "item in the buffer"],
    ["warn", "broken"],
  ],
  code: CODE,
  fields: [
    { name: "recheck", label: "Recheck", type: "select", value: "while", options: [{ value: "while", label: "while" }, { value: "if", label: "if" }] },
    { name: "preset", label: "Preset", type: "select", value: "free", options: [{ value: "free", label: "Free play" }, { value: "lost", label: "Lost wake-up" }] },
  ],
  actions: [
    { id: "p", label: "Step producer", primary: true },
    { id: "c1", label: "Step consumer 1" },
    { id: "c2", label: "Step consumer 2" },
    { id: "reset", label: "Reset" },
  ],
  runLabel: "Reset",

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    const intro = s.preset === "lost"
      ? "Lost wake-up: here a consumer releases the lock and goes to sleep as two separate steps. Step a consumer until it has released the lock, then run the producer all the way through put and notify."
      : "One producer, two consumers, a buffer with two slots. You are the scheduler: press a Step button to run one line of that thread. Start by stepping a consumer while the buffer is empty.";
    rec.snap(intro, { code: codeKey(s, "c1"), panels: panels(s) });
    return { state: s, frames: rec.frames, code: CODE };
  },

  act(id, s) {
    s.flash = null;
    const [caption, line] = step(s, id);
    const rec = new Recorder(() => draw(s));
    const stuck = stuckMessage(s);
    rec.snap(stuck ? `${caption} ${stuck}` : caption, { code: codeKey(s, id), line, panels: panels(s) });
    return rec.frames;
  },
};
