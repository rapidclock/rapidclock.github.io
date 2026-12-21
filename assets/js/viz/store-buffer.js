// Two cores with store buffers. The reader steps each core and drains each
// buffer, and the grid underneath records every result produced so far. The
// model is the one in the program on "Memory Models": a write goes into the
// core's own buffer, a read uses the newest matching entry in its own buffer
// or else memory, and a drain moves a buffer's oldest write to memory.
import { Recorder, inputError } from "./engine.js";

const W = 680;
const H = 340;

const FLAGS = [
  [{ op: "write", v: "x", text: "x = 1" }, { op: "read", v: "y", reg: "r0", text: "r0 = y" }],
  [{ op: "write", v: "y", text: "y = 1" }, { op: "read", v: "x", reg: "r1", text: "r1 = x" }],
];
const CODE = {
  flags: ["core 0:  x = 1", "core 0:  r0 = y", "core 1:  y = 1", "core 1:  r1 = x"],
  spin: ["core 0: while not done:", "core 0:   pass", "core 1: done = 1"],
};

// Results seen so far, kept across Reset so the grid fills as the reader
// tries orders. Keyed by the settings that decide which results are possible.
const seenResults = new Map();

function config(params) {
  return {
    buffers: params.mode !== "none",
    fence: params.fence === "on",
    preset: params.preset === "spin" ? "spin" : "flags",
    hoist: params.hoist === "on",
  };
}

function seenKey(c) {
  return `${c.buffers}|${c.fence}`;
}

function possible(c) {
  return c.buffers && !c.fence ? 4 : 3;
}

function newState(c) {
  if (!seenResults.has(seenKey(c))) seenResults.set(seenKey(c), new Set());
  return {
    ...c,
    mem: c.preset === "spin" ? { done: 0 } : { x: 0, y: 0 },
    buf: [[], []],
    pc: [0, 0],
    reg: [null, null],
    hoisted: null,
    spins: 0,
    exited: false,
    flash: null,
  };
}

function seen(s) {
  return seenResults.get(seenKey(s));
}

function readValue(s, core, v) {
  const mine = s.buf[core].filter((e) => e.v === v);
  if (mine.length) return { value: mine[mine.length - 1].value, from: "buffer" };
  return { value: s.mem[v], from: "memory" };
}

function draw(s) {
  const scene = [];
  const vars = Object.keys(s.mem);
  // Memory in the middle
  scene.push({ k: "box", id: "mem", x: 270, y: 40, w: 140, h: 40 + vars.length * 56, label: "shared memory", variant: "outline" });
  vars.forEach((v, i) => {
    const st = s.flash?.mem === v ? "done" : undefined;
    scene.push({ k: "node", id: `mem-${v}`, shape: "rect", x: 340, y: 92 + i * 56, w: 96, h: 42, label: `${v} = ${s.mem[v]}`, state: st });
  });
  // Cores
  for (const core of [0, 1]) {
    const x0 = core === 0 ? 24 : 436;
    scene.push({ k: "box", id: `core${core}`, x: x0, y: 30, w: 220, h: 190, label: `core ${core}`, state: s.flash?.core === core ? "active" : undefined, variant: "outline" });
    const prog = programText(s, core);
    prog.forEach((line, i) => {
      const isNext = i === s.pc[core] && !(s.preset === "spin" && core === 0 && s.exited);
      scene.push({ k: "text", id: `p${core}-${i}`, x: x0 + 34, y: 58 + i * 22, text: `${isNext ? "▶ " : "  "}${line}`, anchor: "start", variant: "mono", size: 13, state: isNext ? "active" : i < s.pc[core] ? "muted" : undefined });
    });
    // Store buffer
    if (s.buffers) {
      scene.push({ k: "text", id: `bl${core}`, x: x0 + 12, y: 118, text: "store buffer", anchor: "start", variant: "muted" });
      for (let i = 0; i < 2; i++) {
        const e = s.buf[core][i];
        scene.push({ k: "node", id: `b${core}-${i}`, shape: "rect", x: x0 + 40 + i * 70, y: 150, w: 62, h: 36, label: e ? `${e.v}=${e.value}` : "", state: e ? "new" : "ghost" });
      }
    }
    // Register
    const reg = s.preset === "spin" ? (core === 0 ? "r" : null) : core === 0 ? "r0" : "r1";
    if (reg) {
      const val = s.preset === "spin" ? s.hoisted : s.reg[core];
      scene.push({ k: "node", id: `reg${core}`, shape: "rect", x: x0 + 180, y: 150, w: 56, h: 36, label: val == null ? "?" : String(val), sub: reg, state: s.flash?.reg === core ? "path" : undefined });
    }
  }
  if (s.flash?.travel) {
    const t = s.flash.travel;
    scene.push({ k: "edge", id: "travel", x1: t.x1, y1: t.y1, x2: t.x2, y2: t.y2, arrow: true, state: "path", dashed: true });
  }
  // Results grid
  if (s.preset === "flags") {
    scene.push({ k: "text", id: "grid-title", x: 340, y: 236, text: "results produced so far (r0, r1)", variant: "muted" });
    const got = seen(s);
    [[0, 0], [0, 1], [1, 0], [1, 1]].forEach(([a, b], i) => {
      const key = `${a},${b}`;
      const lit = got.has(key);
      const state = lit ? (key === "0,0" ? "warn" : "done") : "ghost";
      scene.push({ k: "node", id: `g${key}`, shape: "rect", x: 205 + i * 90, y: 280, w: 80, h: 40, label: key, state, sub: lit ? "seen" : "" });
    });
  } else {
    const msg = s.exited ? "core 0 saw done = 1 and left the loop" : `core 0 has looped ${s.spins} time${s.spins === 1 ? "" : "s"}`;
    scene.push({ k: "text", id: "spin-status", x: 340, y: 280, text: msg, state: s.exited ? "done" : s.spins > 3 ? "warn" : undefined });
  }
  return scene;
}

function programText(s, core) {
  if (s.preset === "flags") return FLAGS[core].map((i) => i.text);
  if (core === 1) return ["done = 1"];
  return s.hoist ? ["r = done  (hoisted)", "while not r: pass"] : ["while not done:", "  pass"];
}

function panels(s) {
  if (s.preset === "spin") return [{ label: "Loop iterations", value: s.spins }, { label: "done in memory", value: s.mem.done }];
  return [{ label: "Results seen", value: `${seen(s).size} of ${possible(s)} possible` }];
}

function finished(s, core) {
  return s.pc[core] >= FLAGS[core].length;
}

function stepFlags(s, core) {
  if (finished(s, core)) throw inputError(`Core ${core} has run both of its instructions. Drain the buffers or press Reset to try another order.`);
  const ins = FLAGS[core][s.pc[core]];
  const x0 = core === 0 ? 24 : 436;
  if (ins.op === "write") {
    s.pc[core]++;
    if (!s.buffers) {
      s.mem[ins.v] = 1;
      s.flash = { core, mem: ins.v };
      return [`Core ${core} writes ${ins.v} = 1 straight to memory. Everyone can see it at once.`, core * 2 + 1];
    }
    s.buf[core].push({ v: ins.v, value: 1 });
    s.flash = { core };
    return [`Core ${core} writes ${ins.v} = 1 into its own store buffer. Core ${core} believes ${ins.v} is 1. Nobody else can see that yet: memory still says ${ins.v} = ${s.mem[ins.v]}.`, core * 2 + 1];
  }
  if (s.fence && s.buf[core].length) throw inputError(`Core ${core} may not read until its own write has reached memory. That is what the fence does. Drain core ${core} first.`);
  const r = readValue(s, core, ins.v);
  s.reg[core] = r.value;
  s.pc[core]++;
  const memIdx = Object.keys(s.mem).indexOf(ins.v);
  s.flash = { core, reg: core, travel: r.from === "memory" ? { x1: core === 0 ? 292 : 388, y1: 92 + memIdx * 56, x2: x0 + (core === 0 ? 180 : 180), y2: 132 } : null };
  let cap = `Core ${core} reads ${ins.v} from ${r.from} and gets ${r.value}, so ${ins.reg} = ${r.value}.`;
  if (r.value === 0 && s.buffers) {
    const other = 1 - core;
    if (s.buf[other].some((e) => e.v === ins.v)) cap += ` Core ${other}'s write of ${ins.v} is still sitting in core ${other}'s buffer.`;
  }
  record(s);
  if (finished(s, 0) && finished(s, 1)) cap += resultText(s);
  return [cap, core * 2 + 2];
}

function record(s) {
  if (finished(s, 0) && finished(s, 1)) seen(s).add(`${s.reg[0]},${s.reg[1]}`);
}

function resultText(s) {
  const key = `${s.reg[0]},${s.reg[1]}`;
  if (key === "0,0") return " Both registers hold 0: each core acted on the belief that the other's flag was still 0. No interleaving of the four lines allows that.";
  return ` Result: r0 = ${s.reg[0]}, r1 = ${s.reg[1]}.`;
}

function stepSpin(s, core) {
  if (core === 1) {
    if (s.pc[1] >= 1) throw inputError("Core 1 has already set done. Drain its buffer, then step core 0.");
    s.pc[1] = 1;
    if (!s.buffers) {
      s.mem.done = 1;
      s.flash = { core, mem: "done" };
      return ["Core 1 sets done = 1 in memory.", 3];
    }
    s.buf[1].push({ v: "done", value: 1 });
    s.flash = { core };
    return ["Core 1 writes done = 1 into its store buffer. Memory still says 0 until the buffer drains.", 3];
  }
  if (s.exited) throw inputError("Core 0 has left the loop. Press Reset to try again.");
  if (s.hoist) {
    if (s.hoisted == null) {
      s.hoisted = readValue(s, 0, "done").value;
      s.pc[0] = 1;
      s.flash = { core, reg: 0 };
      return [`The compiler moved the read of done out of the loop, because the loop body never changes it. Core 0 loads it once: r = ${s.hoisted}.`, 1];
    }
    s.spins++;
    if (s.hoisted) {
      s.exited = true;
      return ["r is 1, so core 0 leaves the loop.", 1];
    }
    const cure = s.mem.done ? " Memory says done = 1, and core 0 will never look. Make the flag an atomic variable or guard it with a lock, which forbids this optimisation." : "";
    return [`Core 0 tests its old copy r = 0 and loops again.${cure}`, 2];
  }
  const r = readValue(s, 0, "done");
  s.spins++;
  s.flash = { core, travel: { x1: 292, y1: 92, x2: 204, y2: 132 } };
  if (r.value) {
    s.exited = true;
    return ["Core 0 reads done from memory and gets 1, so it leaves the loop. Without the hoist, the next read always sees the write once it has drained.", 1];
  }
  return [`Core 0 reads done from memory, gets 0, and loops.${s.buf[1].length ? " Core 1's write is still in its buffer." : ""}`, 2];
}

export default {
  title: "Store buffers: what another core can see",
  size: [W, H],
  layout: "wide",
  legend: [
    ["new", "in a store buffer"],
    ["done", "in memory / result seen"],
    ["path", "a read"],
    ["warn", "impossible without buffers"],
  ],
  code: CODE,
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "buffers", options: [{ value: "none", label: "No buffers" }, { value: "buffers", label: "Store buffers" }] },
    { name: "fence", label: "Fence", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "on", label: "Fence after write" }] },
    { name: "preset", label: "Preset", type: "select", value: "flags", options: [{ value: "flags", label: "Two flags" }, { value: "spin", label: "Spin on a flag" }] },
    { name: "hoist", label: "Hoist the read", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
  ],
  actions: [
    { id: "c0", label: "Step core 0", primary: true },
    { id: "c1", label: "Step core 1" },
    { id: "d0", label: "Drain core 0" },
    { id: "d1", label: "Drain core 1" },
    { id: "reset", label: "Reset" },
  ],
  runLabel: "Reset",

  setup(params) {
    const s = newState(config(params));
    const rec = new Recorder(() => draw(s));
    const intro = s.preset === "spin"
      ? `Core 0 spins until done is 1. Core 1 sets it. ${s.hoist ? "The hoist is on: the compiler reads done once, before the loop." : "Turn on the hoist to see what an optimising compiler may do to this loop."}`
      : s.buffers
        ? "Each core writes its own flag, then reads the other's. With store buffers, a write waits in the core's buffer until you drain it. Try both writes, then both reads, then drain."
        : "With no buffers, every write reaches memory at once. Try every order of the four lines: you can get three of the four results.";
    rec.snap(intro, { code: s.preset, panels: panels(s) });
    return { state: s, frames: rec.frames, code: CODE };
  },

  act(id, s) {
    s.flash = null;
    let caption;
    let line = null;
    if (id === "c0" || id === "c1") {
      const core = id === "c0" ? 0 : 1;
      [caption, line] = s.preset === "spin" ? stepSpin(s, core) : stepFlags(s, core);
    } else {
      const core = id === "d0" ? 0 : 1;
      if (!s.buffers) throw inputError("There are no store buffers in this mode. Writes go straight to memory.");
      if (!s.buf[core].length) throw inputError(`Core ${core}'s store buffer is empty. There is nothing to drain.`);
      const e = s.buf[core].shift();
      s.mem[e.v] = e.value;
      s.flash = { mem: e.v };
      caption = `Core ${core}'s buffer drains: ${e.v} = ${e.value} reaches memory, and from now on every core can see it.`;
      if (s.preset === "flags" && finished(s, 0) && finished(s, 1) && !s.buf[0].length && !s.buf[1].length) {
        caption += ` Memory now says ${Object.entries(s.mem).map(([k, v]) => `${k} = ${v}`).join(", ")}, but the registers hold r0 = ${s.reg[0]}, r1 = ${s.reg[1]}.`;
      }
    }
    const rec = new Recorder(() => draw(s));
    rec.snap(caption, { code: s.preset, line, panels: panels(s) });
    return rec.frames;
  },
};
