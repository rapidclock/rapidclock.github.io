// A space-time diagram: three processes as lanes, events as dots, messages
// as arrows. The labels are computed by the real rules, Lamport counters or
// vector clocks, and any two events can be compared. Used on the Lamport
// clocks page (mode="lamport") and the vector clocks page (mode="vector").
import { Recorder, inputError, trimLine } from "./engine.js";
import { lanes } from "./dist.js";

const W = 700;
const H = 340;
const PROCS = ["P1", "P2", "P3"];

const CODE = {
  lamport: ["local event:", "  c = c + 1", "send(m):", "  c = c + 1; attach c", "receive(m, t):", "  c = max(c, t) + 1"],
  vector: ["local event:", "  V[me] += 1", "send(m):", "  V[me] += 1; attach V", "receive(m, W):", "  V = max(V, W) per entry", "  V[me] += 1"],
};

// The default run: ten events and three messages.
const BASE_EVENTS = [
  { id: "a1", p: "P1", t: 1.0 },
  { id: "a2", p: "P1", t: 2.0 },
  { id: "a3", p: "P1", t: 3.2 },
  { id: "a4", p: "P1", t: 4.2 },
  { id: "b1", p: "P2", t: 1.5 },
  { id: "b2", p: "P2", t: 3.0 },
  { id: "b3", p: "P2", t: 4.6 },
  { id: "c1", p: "P3", t: 2.2 },
  { id: "c2", p: "P3", t: 5.6 },
  { id: "c3", p: "P3", t: 6.8 },
];
const BASE_MSGS = [
  ["a2", "b2"],
  ["a4", "c2"],
  ["b3", "c3"],
];

// Messages the reader added, kept while switching mode; cleared by Reset.
let added = [];

function build(params) {
  const mode = params.mode === "vector" ? "vector" : "lamport";
  const events = BASE_EVENTS.map((e) => ({ ...e }));
  const msgs = [...BASE_MSGS, ...added];
  return { mode, total: mode === "lamport" && params.order === "total", events, msgs, sel: [], flash: new Set(), pathEdges: new Set(), cmp: null };
}

function byId(s, id) {
  return s.events.find((e) => e.id === id);
}

function order(s) {
  return s.events.slice().sort((a, b) => a.t - b.t);
}

/** Compute Lamport and vector labels for every event, in time order. */
function label(s) {
  const lam = { P1: 0, P2: 0, P3: 0 };
  const vec = { P1: [0, 0, 0], P2: [0, 0, 0], P3: [0, 0, 0] };
  for (const e of order(s)) {
    const recv = s.msgs.filter(([, to]) => to === e.id).map(([from]) => byId(s, from));
    const i = PROCS.indexOf(e.p);
    let L = lam[e.p];
    let V = vec[e.p].slice();
    for (const r of recv) {
      L = Math.max(L, r.L);
      V = V.map((x, k) => Math.max(x, r.V[k]));
    }
    e.prevL = lam[e.p];
    e.L = L + 1;
    V[i] += 1;
    e.V = V;
    e.kind = recv.length ? "receive" : s.msgs.some(([from]) => from === e.id) ? "send" : "local";
    e.carried = recv.length ? Math.max(...recv.map((r) => r.L)) : null;
    lam[e.p] = e.L;
    vec[e.p] = V;
  }
}

function happensBefore(s, a, b) {
  return pathBetween(s, a, b) != null;
}

/** A chain of lane steps and messages from event a to event b, or null. */
function pathBetween(s, a, b) {
  const next = (e) => {
    const out = [];
    const later = s.events.filter((x) => x.p === e.p && x.t > e.t).sort((x, y) => x.t - y.t)[0];
    if (later) out.push([later, `lane-${e.id}-${later.id}`]);
    for (const [from, to] of s.msgs) if (from === e.id) out.push([byId(s, to), `msg-${from}-${to}`]);
    return out;
  };
  const prev = new Map([[a.id, null]]);
  const queue = [a];
  while (queue.length) {
    const e = queue.shift();
    if (e.id === b.id && e !== a) break;
    for (const [n, edge] of next(e)) {
      if (!prev.has(n.id)) {
        prev.set(n.id, { from: e.id, edge });
        queue.push(n);
      }
    }
  }
  if (!prev.has(b.id) || a.id === b.id) return null;
  const edges = [];
  let cur = b.id;
  while (cur !== a.id) {
    const p = prev.get(cur);
    edges.push(p.edge);
    cur = p.from;
  }
  return edges;
}

function vecText(v) {
  return `[${v.join(",")}]`;
}

function draw(s, upto = Infinity) {
  const L = lanes(PROCS, { x: 90, y: 70, w: 580, gap: 100, t0: 0, t1: 7.5 });
  const scene = [...L.prims];
  const shown = new Set(order(s).slice(0, upto).map((e) => e.id));
  const pos = (e) => ({ x: L.x(e.t), y: L.y(e.p) });
  // Lane segments between consecutive events, so a chain can light up.
  for (const p of PROCS) {
    const evs = s.events.filter((e) => e.p === p).sort((a, b) => a.t - b.t);
    for (let i = 0; i + 1 < evs.length; i++) {
      const id = `lane-${evs[i].id}-${evs[i + 1].id}`;
      if (s.pathEdges.has(id)) scene.push({ k: "edge", id, x1: L.x(evs[i].t), y1: L.y(p), x2: L.x(evs[i + 1].t), y2: L.y(p), state: "path" });
    }
  }
  for (const [from, to] of s.msgs) {
    const a = byId(s, from);
    const b = byId(s, to);
    if (!shown.has(b.id) && !shown.has(a.id)) continue;
    const pa = pos(a);
    const pb = pos(b);
    const tl = trimLine(pa.x, pa.y, pb.x, pb.y, 15, 17);
    const id = `msg-${from}-${to}`;
    scene.push({ k: "edge", id, ...tl, arrow: true, state: s.pathEdges.has(id) ? "path" : shown.has(b.id) ? undefined : "muted", label: s.mode === "lamport" && shown.has(a.id) ? String(a.L) : "" });
  }
  const ranks = new Map();
  if (s.total) s.events.slice().sort((a, b) => a.L - b.L || PROCS.indexOf(a.p) - PROCS.indexOf(b.p)).forEach((e, i) => ranks.set(e.id, i + 1));
  for (const e of s.events) {
    const p = pos(e);
    const vis = shown.has(e.id);
    let state = vis ? undefined : "ghost";
    if (s.flash.has(e.id)) state = "new";
    if (s.sel.includes(e.id)) state = "compare";
    if (s.cmp?.concurrent && s.sel.includes(e.id)) state = "warn";
    const lab = !vis ? "" : s.mode === "lamport" ? String(e.L) : "";
    scene.push({ k: "node", id: `ev-${e.id}`, x: p.x, y: p.y, r: s.mode === "lamport" ? 15 : 9, label: lab, sub: e.id, note: vis && s.total ? `#${ranks.get(e.id)}` : "", state });
    if (vis && s.mode === "vector") {
      // Above the dot, and to the right of it where a message arrives from above, so that the arrow doesn't cover the numbers.
      const hit = s.msgs.some(([from, to]) => to === e.id && PROCS.indexOf(byId(s, from).p) < PROCS.indexOf(e.p));
      scene.push({ k: "text", id: `vec-${e.id}`, x: p.x + (hit ? 3 : 0), y: p.y - 20, text: vecText(e.V), anchor: hit ? "start" : "middle", size: 11, variant: "mono", state: "path" });
    }
  }
  if (s.total) {
    const list = s.events.slice().sort((a, b) => a.L - b.L || PROCS.indexOf(a.p) - PROCS.indexOf(b.p));
    scene.push({ k: "text", id: "total", x: 12, y: 326, text: `total order: ${list.map((e) => `${e.id}(${e.L},${e.p})`).join(" ")}`, anchor: "start", size: 11, variant: "mono" });
  }
  return scene;
}

function panels(s) {
  if (!s.cmp) return [{ label: "Selected", value: s.sel.length ? s.sel.join(", ") : "click an event, or choose two below" }];
  const [a, b] = s.cmp.pair;
  const out = [{ label: "Verdict", value: s.cmp.verdict, state: s.cmp.concurrent ? "warn" : "path" }];
  if (s.mode === "lamport") {
    out.push({ label: `${a.id} / ${b.id} Lamport`, value: `${a.L} / ${b.L}` });
  } else {
    out.push({ label: "Entry by entry", items: PROCS.map((p, i) => ({ text: `${p}: ${a.V[i]}${a.V[i] <= b.V[i] ? "≤" : ">"}${b.V[i]}`, state: a.V[i] <= b.V[i] ? "done" : "warn" })) });
  }
  return out;
}

function compare(s) {
  const [a, b] = s.sel.map((id) => byId(s, id));
  s.pathEdges = new Set();
  const ab = pathBetween(s, a, b);
  const ba = pathBetween(s, b, a);
  let verdict;
  let caption;
  if (ab || ba) {
    const [x, y, edges] = ab ? [a, b, ab] : [b, a, ba];
    edges.forEach((e) => s.pathEdges.add(e));
    verdict = `${x.id} happened before ${y.id}`;
    caption = s.mode === "lamport"
      ? `${x.id} happened before ${y.id}: the highlighted chain of steps and messages connects them. As promised, ${x.L} < ${y.L}.`
      : `${x.id} happened before ${y.id}: every entry of ${vecText(x.V)} is at most the matching entry of ${vecText(y.V)}. The highlighted chain is how the information travelled.`;
  } else {
    verdict = "Concurrent";
    caption = s.mode === "lamport"
      ? `${a.id} and ${b.id} are concurrent: no chain of messages connects them.${a.L !== b.L ? ` Their numbers are ${a.L} and ${b.L}. The numbers differ, but neither event could have influenced the other.` : ""}`
      : `${a.id} and ${b.id} are concurrent: ${vecText(a.V)} is ahead in one entry and ${vecText(b.V)} in another, so each knows something the other does not.`;
  }
  s.cmp = { pair: [a, b], verdict, concurrent: verdict === "Concurrent" };
  return caption;
}

function ruleLine(s, e) {
  if (s.mode === "lamport") return e.kind === "receive" ? 6 : e.kind === "send" ? 4 : 2;
  return e.kind === "receive" ? 6 : e.kind === "send" ? 4 : 2;
}

function eventCaption(s, e) {
  if (s.mode === "lamport") {
    if (e.kind === "receive") {
      const jump = e.L - e.prevL > 1;
      return `${e.p} was at ${e.prevL}. The message carries ${e.carried}. It takes the larger and adds one, so it ${jump ? "jumps" : "moves"} to ${e.L}.`;
    }
    return e.kind === "send" ? `${e.p} sends a message: it adds one (${e.L}) and attaches ${e.L} to the message.` : `A local event on ${e.p}: its counter goes to ${e.L}.`;
  }
  if (e.kind === "receive") return `${e.p} receives a message: it takes the larger value in each entry, then bumps its own entry. Now ${vecText(e.V)}.`;
  return e.kind === "send" ? `${e.p} sends: it bumps its own entry and attaches the whole vector ${vecText(e.V)}.` : `A local event on ${e.p}: it bumps its own entry, ${vecText(e.V)}.`;
}

function eventOptions() {
  return BASE_EVENTS.map((e) => ({ value: e.id, label: `${e.id} (${e.p})` }));
}

export default {
  title: "A space-time diagram",
  size: [W, H],
  layout: "wide",
  runLabel: "Replay",
  clickable: true,
  legend: [
    ["compare", "selected"],
    ["path", "happens-before chain"],
    ["warn", "concurrent"],
    ["new", "label changed"],
  ],
  code: CODE,
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "lamport", options: [{ value: "lamport", label: "Lamport" }, { value: "vector", label: "Vector" }] },
    { name: "order", label: "Order", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "total", label: "Total order (Lamport)" }] },
    { name: "a", label: "First event", type: "select", value: "a3", keep: true, options: eventOptions() },
    { name: "b", label: "Second event", type: "select", value: "b1", keep: true, options: eventOptions() },
  ],
  actions: [
    { id: "compare", label: "Compare", primary: true },
    { id: "add", label: "Add message" },
    { id: "clear", label: "Remove added messages" },
  ],

  setup(params) {
    const s = build(params);
    label(s);
    const rec = new Recorder((x) => draw(s, x.upto));
    const evs = order(s);
    rec.snap(`Three processes, time running left to right. Step through to see each ${s.mode === "lamport" ? "counter" : "vector"} computed. ${added.length ? `Your ${added.length} added message${added.length > 1 ? "s are" : " is"} included.` : ""}`, { code: s.mode, upto: 0, panels: panels(s) });
    evs.forEach((e, i) => rec.snap(eventCaption(s, e), { code: s.mode, line: ruleLine(s, e), upto: i + 1, panels: panels(s) }));
    if (s.total) rec.snap("Sorted by (counter, process): every process that sorts these events this way gets the same list, and no effect comes before its cause.", { code: s.mode, upto: evs.length, panels: panels(s) });
    return { state: s, frames: rec.frames, code: CODE };
  },

  act(id, s, params, opts) {
    s.flash = new Set();
    const rec = new Recorder(() => draw(s));
    if (id === "clear") {
      added = [];
      s.msgs = [...BASE_MSGS];
      label(s);
      s.sel = [];
      s.cmp = null;
      s.pathEdges = new Set();
      rec.snap("Back to the original run.", { code: s.mode, panels: panels(s) });
      return rec.frames;
    }
    if (id === "click") {
      const target = opts.target && opts.target.startsWith("ev-") ? opts.target.slice(3) : null;
      if (!target) throw inputError("Click on an event: one of the dots on the lanes.");
      if (s.sel.length >= 2 || s.sel.includes(target)) {
        s.sel = [];
        s.cmp = null;
        s.pathEdges = new Set();
      }
      s.sel.push(target);
      if (s.sel.length === 1) {
        rec.snap(`${target} selected. Click a second event to compare them.`, { code: s.mode, panels: panels(s) });
        return rec.frames;
      }
      rec.snap(compare(s), { code: s.mode, panels: panels(s) });
      return rec.frames;
    }
    const a = params.a;
    const b = params.b;
    if (a === b) throw inputError("Pick two different events.");
    s.sel = [a, b];
    if (id === "compare") {
      rec.snap(compare(s), { code: s.mode, panels: panels(s) });
      return rec.frames;
    }
    // Add a message from the earlier selected event to the later one.
    const [x, y] = [byId(s, a), byId(s, b)].sort((m, n) => m.t - n.t);
    if (x.p === y.p) throw inputError("A message goes between two different processes. Pick events on different lanes.");
    if (s.msgs.some(([f, t]) => f === x.id && t === y.id)) throw inputError("That message is already there.");
    const before = new Map(s.events.map((e) => [e.id, s.mode === "lamport" ? String(e.L) : vecText(e.V)]));
    const wasConcurrent = [];
    for (const e1 of s.events) for (const e2 of s.events) if (e1.id < e2.id && !happensBefore(s, e1, e2) && !happensBefore(s, e2, e1)) wasConcurrent.push([e1, e2]);
    added.push([x.id, y.id]);
    s.msgs.push([x.id, y.id]);
    label(s);
    for (const e of s.events) if ((s.mode === "lamport" ? String(e.L) : vecText(e.V)) !== before.get(e.id)) s.flash.add(e.id);
    const nowOrdered = wasConcurrent.filter(([e1, e2]) => happensBefore(s, e1, e2) || happensBefore(s, e2, e1)).map(([e1, e2]) => `${e1.id}–${e2.id}`);
    s.sel = [];
    s.cmp = null;
    s.pathEdges = new Set();
    rec.snap(`A message from ${x.id} to ${y.id}. ${s.flash.size ? `Labels recomputed: ${[...s.flash].join(", ")} changed.` : "No label changed."} ${nowOrdered.length ? `Pairs that were concurrent and are now ordered: ${nowOrdered.slice(0, 8).join(", ")}${nowOrdered.length > 8 ? " and more" : ""}.` : ""}`, { code: s.mode, panels: panels(s) });
    return rec.frames;
  },
};
