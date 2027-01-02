// Compare-and-swap: a shared counter, then a lock-free stack (a Treiber
// stack), and the ABA problem. Every operation is two steps, look then
// commit, so the reader can always step the other thread in between. The
// rules are the ones in the program on "Atomics and Compare-and-Swap".
import { Recorder, inputError } from "./engine.js";

const W = 680;
const H = 360;

const CODE = {
  counter: ["loop:", "  seen = counter", "  if CAS(counter, seen, seen+1):", "    return", "  # someone else won: retry"],
  pop: ["loop:", "  top = head", "  below = top.next", "  if CAS(head, top, below):", "    return top", "  # head moved: retry"],
  push: ["loop:", "  old = head", "  node.next = old", "  if CAS(head, old, node):", "    return", "  # head moved: retry"],
};

function newThread(op) {
  return { op, pc: 0, seen: null, below: null, ver: null, node: null };
}

function newState(params) {
  const mode = params.mode === "counter" ? "counter" : "stack";
  const preset = mode === "stack" && params.preset === "aba" ? "aba" : "free";
  const s = {
    mode,
    preset,
    stamps: params.stamps === "on",
    counter: 0,
    nodes: { A: { next: "B", freed: false }, B: { next: "C", freed: false }, C: { next: null, freed: false } },
    head: "A",
    version: 0,
    tried: 0,
    failed: 0,
    t: { 1: newThread(params.op1 || "pop"), 2: newThread(params.op2 || "pop") },
    queue2: preset === "aba" ? ["pop", "pop", "push A"] : null,
    broken: false,
    flash: null,
  };
  if (preset === "aba") {
    // Thread 1 has already looked and is paused before its compare-and-swap.
    Object.assign(s.t[1], { op: "pop", pc: 1, seen: "A", below: "B", ver: 0 });
  }
  return s;
}

function stackList(s) {
  const out = [];
  let n = s.head;
  const guard = new Set();
  while (n && !guard.has(n)) {
    guard.add(n);
    out.push(n);
    n = s.nodes[n].next;
  }
  return out;
}

function draw(s) {
  const scene = [];
  if (s.mode === "counter") {
    scene.push({ k: "node", id: "counter", shape: "rect", x: 340, y: 100, w: 120, h: 70, label: String(s.counter), sub: "counter", state: s.flash?.cell });
  } else {
    const list = stackList(s);
    const headState = s.broken ? "warn" : s.flash?.head;
    scene.push({ k: "node", id: "head", shape: "rect", x: 70, y: 100, w: 80, h: 46, label: "head", sub: s.stamps ? `version ${s.version}` : "", state: headState });
    const pos = {};
    list.forEach((n, i) => (pos[n] = { x: 200 + i * 110, y: 100 }));
    const freed = Object.keys(s.nodes).filter((n) => !list.includes(n) && s.nodes[n].freed);
    freed.forEach((n, i) => (pos[n] = { x: 200 + i * 110, y: 190 }));
    const spare = Object.keys(s.nodes).filter((n) => !pos[n]);
    spare.forEach((n, i) => (pos[n] = { x: 610 - i * 80, y: 190 }));
    if (s.head) {
      const p = pos[s.head];
      scene.push({ k: "edge", id: "head-arrow", x1: 110, y1: 100, x2: p.x - 34, y2: p.y + (p.y === 100 ? 0 : -18), arrow: true, state: s.broken ? "warn" : "active" });
    }
    for (const [n, p] of Object.entries(pos)) {
      const node = s.nodes[n];
      const inStack = list.includes(n);
      scene.push({ k: "node", id: `n-${n}`, shape: "rect", x: p.x, y: p.y, w: 64, h: 46, label: n, sub: node.freed ? "freed" : inStack ? "" : "not on stack", state: node.freed ? "ghost" : s.flash?.node === n ? "new" : undefined });
      if (node.next && pos[node.next] && (inStack || node.freed)) {
        const q = pos[node.next];
        scene.push({ k: "edge", id: `next-${n}`, x1: p.x + 32, y1: p.y, x2: q.x - 32, y2: q.y, arrow: true, state: node.freed ? "muted" : undefined, dashed: node.freed });
      }
    }
    scene.push({ k: "text", id: "freed-label", x: 150, y: 190, text: freed.length ? "freed:" : "", variant: "muted", anchor: "end" });
  }
  // Thread panels
  for (const id of [1, 2]) {
    const t = s.t[id];
    const x0 = id === 1 ? 24 : 352;
    const state = s.flash?.thread === id ? s.flash.state : undefined;
    scene.push({ k: "box", id: `th${id}`, x: x0, y: 268, w: 304, h: 80, label: `thread ${id}${s.queue2 && id === 2 ? " (runs one whole operation per step)" : ""}`, state, variant: "outline" });
    scene.push({ k: "text", id: `saw${id}`, x: x0 + 14, y: 292, text: sawText(s, t), anchor: "start", variant: "mono", size: 13 });
    scene.push({ k: "text", id: `nxt${id}`, x: x0 + 14, y: 322, text: `next: ${nextText(s, id)}`, anchor: "start", size: 13, variant: "muted" });
  }
  return scene;
}

function sawText(s, t) {
  if (t.pc === 0) return "has not looked yet";
  if (s.mode === "counter") return `saw counter = ${t.seen}`;
  const v = s.stamps ? `, version ${t.ver}` : "";
  return t.op === "pop" ? `saw head = ${t.seen ?? "empty"}, below = ${t.below ?? "none"}${v}` : `saw head = ${t.seen ?? "empty"}${v}`;
}

function nextText(s, id) {
  const t = s.t[id];
  if (s.queue2 && id === 2) return s.queue2.length ? s.queue2.join(", then ") : "nothing left";
  const what = s.mode === "counter" ? "increment" : t.op;
  return t.pc === 0 ? `look (${what})` : "compare-and-swap";
}

function panels(s) {
  const p = [
    { label: "Swaps tried", value: s.tried },
    { label: "Swaps that failed", value: s.failed, state: s.failed ? "warn" : undefined },
  ];
  if (s.mode === "stack") p.push({ label: "Current version", value: s.stamps ? s.version : "not used" });
  else p.push({ label: "Counter", value: s.counter });
  return p;
}

function look(s, id, t) {
  if (s.mode === "counter") {
    t.seen = s.counter;
    t.pc = 1;
    return [`Thread ${id} reads the counter: ${t.seen}. It will try to swap it for ${t.seen + 1}.`, "counter", 2];
  }
  if (t.op === "pop") {
    if (!s.head) throw inputError("The stack is empty, so there is nothing to pop. Choose a push for this thread.");
    t.seen = s.head;
    t.below = s.nodes[s.head].next;
    t.ver = s.version;
    t.pc = 1;
    return [`Thread ${id} reads head = ${t.seen} and the node below it, ${t.below ?? "none"}. It plans to swing head to ${t.below ?? "empty"}.`, "pop", 3];
  }
  const name = t.op.split(" ")[1];
  const list = stackList(s);
  if (list.includes(name)) throw inputError(`${name} is already on the stack. Pop it first${name === "D" ? "" : ", or push D"}.`);
  t.node = name;
  t.seen = s.head;
  t.ver = s.version;
  t.pc = 1;
  return [`Thread ${id} reads head = ${t.seen ?? "empty"} and prepares node ${name} with next = ${t.seen ?? "none"}.`, "push", 3];
}

function commit(s, id, t) {
  s.tried++;
  if (s.mode === "counter") {
    if (s.counter === t.seen) {
      s.counter = t.seen + 1;
      t.pc = 0;
      s.flash = { cell: "done", thread: id, state: "done" };
      return [`The counter still holds ${t.seen}, so thread ${id}'s compare-and-swap succeeds and writes ${s.counter}.`, "counter", 3];
    }
    s.failed++;
    t.pc = 0;
    s.flash = { cell: "warn", thread: id, state: "warn" };
    return [`The counter is no longer the ${t.seen} this thread saw. It throws its ${t.seen + 1} away and reads again.`, "counter", 5];
  }
  const sameHead = s.head === t.seen;
  const sameVer = !s.stamps || s.version === t.ver;
  if (sameHead && sameVer) {
    const freedTarget = t.op === "pop" && t.below && s.nodes[t.below].freed;
    if (t.op === "pop") {
      s.head = t.below;
      s.nodes[t.seen].freed = true;
      s.nodes[t.seen].next = s.nodes[t.seen].next;
    } else {
      s.nodes[t.node].next = t.seen;
      s.nodes[t.node].freed = false;
      s.head = t.node;
      s.flash = { node: t.node };
    }
    if (s.stamps) s.version++;
    t.pc = 0;
    if (freedTarget) {
      s.broken = true;
      s.flash = { thread: id, state: "warn", head: "warn" };
      return [`The compare-and-swap succeeds: head is ${t.seen} again, just as thread ${id} saw. But it cannot see the three changes in between. head now points at ${t.below}, a node that has been freed.`, "pop", 4];
    }
    s.flash = { ...(s.flash || {}), thread: id, state: "done", head: "done" };
    const what = t.op === "pop" ? `pops ${t.seen}` : `pushes ${t.node}`;
    return [`head still matches what thread ${id} saw${s.stamps ? `, version ${t.ver} included` : ""}, so the swap succeeds and thread ${id} ${what}.`, t.op === "pop" ? "pop" : "push", 4];
  }
  s.failed++;
  t.pc = 0;
  s.flash = { thread: id, state: "warn", head: "warn" };
  const why = !sameHead ? `head is now ${s.head ?? "empty"}, not the ${t.seen ?? "empty"} it saw` : `head is ${t.seen} again, but the version is ${s.version} and thread ${id} expected ${t.ver}`;
  return [`Thread ${id}'s compare-and-swap fails: ${why}. Nothing was changed, so it simply looks again.`, t.op === "pop" ? "pop" : "push", 6];
}

function runWhole(s, op) {
  // Thread 2 in the ABA preset: one complete operation per press.
  const t = newThread(op);
  look(s, 2, t);
  return commit(s, 2, t);
}

export default {
  title: "Compare-and-swap, a lock-free stack, and ABA",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "head"],
    ["done", "swap succeeded"],
    ["warn", "swap failed / dangling"],
    ["ghost", "freed memory"],
  ],
  code: CODE,
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "stack", options: [{ value: "counter", label: "Counter" }, { value: "stack", label: "Stack" }] },
    { name: "stamps", label: "Stamps", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "on", label: "Version stamps" }] },
    { name: "preset", label: "Preset", type: "select", value: "free", options: [{ value: "free", label: "Free play" }, { value: "aba", label: "ABA" }] },
    { name: "op1", label: "Thread 1 does", type: "select", value: "pop", keep: true, options: [{ value: "pop", label: "Pop" }, { value: "push A", label: "Push A" }, { value: "push D", label: "Push D" }] },
    { name: "op2", label: "Thread 2 does", type: "select", value: "pop", keep: true, options: [{ value: "pop", label: "Pop" }, { value: "push A", label: "Push A" }, { value: "push D", label: "Push D" }] },
  ],
  actions: [
    { id: "t1", label: "Step thread 1", primary: true },
    { id: "t2", label: "Step thread 2" },
    { id: "reset", label: "Reset" },
  ],
  runLabel: "Reset",

  setup(params) {
    const s = newState(params);
    s.nodes.D = { next: null, freed: false };
    const rec = new Recorder(() => draw(s));
    let intro;
    if (s.mode === "counter") intro = "Two threads each add 1 to a shared counter with compare-and-swap. Step both threads to look before either commits, then commit both.";
    else if (s.preset === "aba") intro = `Thread 1 has read head = A and below = B, and is paused before its swap. Step thread 2 three times: pop A, pop B, push A. Then step thread 1.${s.stamps ? " Version stamps are on." : ""}`;
    else intro = "A stack of linked nodes with head pointing at the top. Each operation looks at head, then commits with compare-and-swap. Choose what each thread does and step them in any order.";
    rec.snap(intro, { code: s.mode === "counter" ? "counter" : s.preset === "aba" ? "pop" : s.t[1].op === "pop" ? "pop" : "push", panels: panels(s) });
    return { state: s, frames: rec.frames, code: CODE };
  },

  act(id, s, params) {
    if (s.broken) throw inputError("head points at freed memory, so the stack is corrupt. Press Reset, and try again with version stamps on.");
    s.flash = null;
    const n = id === "t1" ? 1 : 2;
    const t = s.t[n];
    let res;
    if (n === 2 && s.queue2) {
      if (!s.queue2.length) throw inputError("Thread 2 has done its three operations. Step thread 1 now.");
      res = runWhole(s, s.queue2.shift());
    } else {
      if (t.pc === 0 && s.mode === "stack") t.op = (n === 1 ? params.op1 : params.op2) || "pop";
      res = t.pc === 0 ? look(s, n, t) : commit(s, n, t);
    }
    const [caption, code, line] = res;
    const rec = new Recorder(() => draw(s));
    rec.snap(caption, { code, line, panels: panels(s) });
    return rec.frames;
  },
};
