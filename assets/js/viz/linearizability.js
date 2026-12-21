// Check a history the way a linearizability checker does: put one point
// inside each operation's bar so that the points, read left to right, make
// sense for a single register. A depth-first search with backtracking,
// recorded one decision per frame.
import { Recorder, inputError } from "./engine.js";
import { lanes } from "./dist.js";

const W = 700;
const H = 320;
const CLIENTS = ["A", "B", "C"];
const T1 = 12;

const EXAMPLES = {
  stale: [
    { c: "A", op: "w", v: 1, s: 0, e: 4 },
    { c: "B", op: "r", v: 0, s: 5, e: 8 },
  ],
  ryw: [
    { c: "A", op: "w", v: 1, s: 0, e: 3 },
    { c: "A", op: "r", v: 0, s: 4, e: 7 },
  ],
  overlap: [
    { c: "A", op: "w", v: 1, s: 0, e: 7 },
    { c: "B", op: "r", v: 0, s: 1, e: 4 },
    { c: "C", op: "r", v: 1, s: 5, e: 9 },
  ],
  concurrent: [
    { c: "A", op: "w", v: 1, s: 0, e: 4 },
    { c: "B", op: "w", v: 2, s: 1, e: 5 },
    { c: "C", op: "r", v: 1, s: 6, e: 9 },
  ],
};

const CODE = ["search(placed, register):", "  if all placed: success", "  for op that may go next:", "    if read and value wrong:", "      skip it", "    place a point in op", "    search(...)", "  back up"];

function opText(o) {
  return o.op === "w" ? `write(${o.v})` : `read -> ${o.v}`;
}

function newState(params) {
  const example = EXAMPLES[params.example] ? params.example : "stale";
  return { example, ops: EXAMPLES[example].map((o, i) => ({ ...o, id: i })), sel: null, points: new Map(), bad: null, result: null, tried: 0, register: 0 };
}

function draw(s) {
  const L = lanes(CLIENTS, { x: 90, y: 100, w: 580, gap: 80, t0: 0, t1: T1 });
  const scene = [...L.prims];
  scene.push({ k: "node", id: "reg", shape: "rect", x: 380, y: 36, w: 170, h: 40, label: `register = ${s.register}`, state: s.result === "ok" ? "done" : s.bad != null ? "warn" : "active" });
  for (const o of s.ops) {
    const y = L.y(o.c);
    let state = o.op === "w" ? "path" : undefined;
    if (s.bad === o.id) state = "warn";
    else if (s.points.has(o.id)) state = s.result === "ok" ? "done" : "compare";
    scene.push({ k: "box", id: `op${o.id}`, x: L.x(o.s), y: y - 16, w: L.x(o.e) - L.x(o.s), h: 32, state, dashed: s.sel === o.id });
    scene.push({ k: "text", id: `opl${o.id}`, x: (L.x(o.s) + L.x(o.e)) / 2, y: y - 26, text: opText(o), size: 13, variant: "mono", state: s.bad === o.id ? "warn" : undefined });
    if (s.sel === o.id) scene.push({ k: "text", id: "sel", x: L.x(o.s), y: y + 26, text: "selected", anchor: "start", size: 11, state: "active" });
  }
  const pts = [...s.points.entries()].map(([id, t]) => ({ o: s.ops[id], t }));
  pts.forEach(({ o, t }) => scene.push({ k: "dot", id: `pt${o.id}`, x: L.x(t), y: L.y(o.c), r: 6, state: s.result === "ok" ? "done" : s.bad === o.id ? "warn" : "active" }));
  if (s.result === "ok" && pts.length > 1) {
    const ordered = pts.sort((a, b) => a.t - b.t);
    scene.push({ k: "path", id: "order", points: ordered.map(({ o, t }) => [L.x(t), L.y(o.c)]), state: "done", width: 2.5 });
  }
  return scene;
}

function panels(s) {
  return [
    { label: "Orders tried", value: s.tried },
    { label: "Verdict", value: s.result === "ok" ? "linearizable" : s.result === "fail" ? "not linearizable" : "not checked", state: s.result === "ok" ? "done" : s.result === "fail" ? "warn" : undefined },
  ];
}

function check(s, rec) {
  s.points = new Map();
  s.bad = null;
  s.result = null;
  s.tried = 0;
  s.register = 0;
  let worst = null;
  let frames = 0;
  const snap = (cap, line) => {
    if (frames++ < 60) rec.snap(cap, { line, panels: panels(s) });
  };
  snap("Start with the register at 0. Pick an operation that may go first: one that starts before every other unplaced operation has ended.", 1);
  const search = (lastT) => {
    if (s.points.size === s.ops.length) return true;
    const unplaced = s.ops.filter((o) => !s.points.has(o.id));
    const minEnd = Math.min(...unplaced.map((o) => o.e));
    const cands = unplaced.filter((o) => o.s < minEnd).sort((a, b) => a.s - b.s || a.id - b.id);
    for (const o of cands) {
      s.tried++;
      if (o.op === "r" && o.v !== s.register) {
        s.bad = o.id;
        if (!worst || s.points.size >= worst.depth) worst = { depth: s.points.size, op: o, reg: s.register };
        snap(`${opText(o)} cannot go here: the register holds ${s.register}, not ${o.v}. Back up.`, 4);
        s.bad = null;
        continue;
      }
      const t = Math.min(o.e - 0.25, Math.max(o.s + 0.35, lastT + 0.35));
      const before = s.register;
      s.points.set(o.id, t);
      if (o.op === "w") s.register = o.v;
      snap(`Place a point inside ${opText(o)}${o.op === "w" ? `: the register becomes ${o.v}` : `: it matches the register, ${o.v}`}.`, 6);
      if (search(t)) return true;
      s.points.delete(o.id);
      s.register = before;
      snap(`No way to finish after placing ${opText(o)} there. Take it back and try another order.`, 8);
    }
    return false;
  };
  const ok = search(-1);
  if (ok) {
    s.result = "ok";
    rec.snap("This order explains every result. The history is linearizable: it looks as if each operation happened at one instant inside its bar.", { line: 2, panels: panels(s) });
  } else {
    s.result = "fail";
    s.points = new Map();
    s.register = 0;
    const o = worst?.op ?? s.ops.find((x) => x.op === "r");
    s.bad = o?.id ?? null;
    let reason = "No order of the points explains every result.";
    if (o) {
      const before = s.ops.filter((w) => w.op === "w" && w.e <= o.s);
      if (before.length) {
        const w = before.sort((a, b) => b.e - a.e)[0];
        reason = `This read began after write(${w.v}) had returned, so it must see ${w.v}${s.ops.some((x) => x.op === "w" && x.v !== w.v && x.e > w.s) ? " or a write that came after it" : ""}. It returned ${o.v}.`;
      } else {
        reason = `No point inside this read sees the value ${o.v}.`;
      }
    }
    rec.snap(`Not linearizable. ${reason}`, { panels: panels(s) });
  }
}

export default {
  title: "Is this history linearizable?",
  size: [W, H],
  layout: "wide",
  clickable: true,
  legend: [
    ["path", "write"],
    ["compare", "point placed"],
    ["done", "explained"],
    ["warn", "no order explains it"],
  ],
  code: CODE,
  fields: [
    { name: "example", label: "Example", type: "select", value: "stale", options: [
      { value: "stale", label: "Stale read" },
      { value: "ryw", label: "Read your writes violated" },
      { value: "overlap", label: "Legal overlap" },
      { value: "concurrent", label: "Concurrent writes" },
    ] },
  ],
  actions: [
    { id: "check", label: "Check", primary: true },
    { id: "fix", label: "Fix the last read" },
    { id: "pick", label: "Select next bar" },
    { id: "earlier", label: "Start earlier" },
    { id: "later", label: "End later" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap("Each bar runs from the moment a client called the operation to the moment it got the answer. Press Check, or change the history first: click a bar to select it, then move its ends.", { panels: panels(s) });
    return { state: s, frames: rec.frames, code: CODE };
  },

  act(id, s, params, opts) {
    const rec = new Recorder(() => draw(s));
    const clear = () => {
      s.points = new Map();
      s.result = null;
      s.bad = null;
      s.register = 0;
    };
    if (id === "check") {
      check(s, rec);
      return rec.frames;
    }
    if (id === "fix") {
      const reads = s.ops.filter((o) => o.op === "r");
      const last = reads.sort((a, b) => b.s - a.s)[0];
      const values = [0, ...new Set(s.ops.filter((o) => o.op === "w").map((o) => o.v))];
      last.v = values[(values.indexOf(last.v) + 1) % values.length];
      clear();
      rec.snap(`The last read now returns ${last.v}. Press Check.`, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "click" || id === "pick") {
      let target = null;
      if (id === "click") {
        const m = /^op(\d+)/.exec(opts.target || "");
        if (!m) throw inputError("Click on an operation's bar to select it.");
        target = Number(m[1]);
      } else {
        target = s.sel == null ? 0 : (s.sel + 1) % s.ops.length;
      }
      s.sel = target;
      rec.snap(`${opText(s.ops[target])} on client ${s.ops[target].c} is selected. Use Start earlier or End later to move its ends.`, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "earlier" || id === "later") {
      if (s.sel == null) throw inputError("Select a bar first: click it, or press Select next bar.");
      const o = s.ops[s.sel];
      const same = s.ops.filter((x) => x.c === o.c && x.id !== o.id);
      if (id === "earlier") {
        const floor = Math.max(0, ...same.filter((x) => x.e <= o.s).map((x) => x.e + 0.5));
        if (o.s - 1 < floor) throw inputError("This bar cannot start any earlier: it would cross the start of the time axis or the previous operation on its lane.");
        o.s -= 1;
      } else {
        const ceil = Math.min(T1, ...same.filter((x) => x.s >= o.e).map((x) => x.s - 0.5));
        if (o.e + 1 > ceil) throw inputError("This bar cannot end any later: it would cross the end of the time axis or the next operation on its lane.");
        o.e += 1;
      }
      clear();
      const overl = s.ops.filter((x) => x.id !== o.id && x.s < o.e && o.s < x.e).map(opText);
      rec.snap(`${opText(o)} now runs from ${o.s} to ${o.e}.${overl.length ? ` It overlaps ${overl.join(" and ")}, so they may take effect in either order.` : ""} Press Check.`, { panels: panels(s) });
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
