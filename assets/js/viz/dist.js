// Helpers for the Distributed Systems visuals: machines, messages,
// partitions, logs and timelines as scene primitives, plus a small
// deterministic discrete-event kernel for modules that run a protocol.
// No DOM access and no state of its own (see docs/authoring.md).
import { rng } from "./engine.js";

/**
 * A small, real 32-bit hash for keys and servers: FNV-1a over the
 * characters, then MurmurHash3's final mixing step, so that similar strings
 * ("server-1#0", "server-1#1") land far apart.
 */
export function hash32(str) {
  let h = 0x811c9dc5;
  for (let i = 0; i < str.length; i++) {
    h ^= str.charCodeAt(i);
    h = Math.imul(h, 0x01000193);
  }
  h ^= h >>> 16;
  h = Math.imul(h, 0x85ebca6b);
  h ^= h >>> 13;
  h = Math.imul(h, 0xc2b2ae35);
  h ^= h >>> 16;
  return h >>> 0;
}

/* ------------------------------------------------------------------ */
/* Layout                                                              */
/* ------------------------------------------------------------------ */

/** Positions for n machines on a circle. Index 0 is at the top. */
export function ring(n, { cx = 360, cy = 200, r = 140 } = {}) {
  return Array.from({ length: n }, (_, i) => {
    const angle = -Math.PI / 2 + (2 * Math.PI * i) / n;
    return { x: cx + r * Math.cos(angle), y: cy + r * Math.sin(angle), angle };
  });
}

/**
 * Horizontal lanes for a space-time or message-timeline diagram. Returns the
 * lane primitives and two scales: y(name) for a lane, x(t) for a moment.
 */
export function lanes(names, { x = 90, y = 50, w = 560, gap = 70, t0 = 0, t1 = 10, id = "lane", states = {} } = {}) {
  const prims = [];
  const ys = new Map(names.map((n, i) => [n, y + i * gap]));
  names.forEach((n) => {
    const ly = ys.get(n);
    prims.push({ k: "edge", id: `${id}-${n}`, x1: x, y1: ly, x2: x + w, y2: ly, state: states[n] || "muted" });
    prims.push({ k: "text", id: `${id}-${n}-label`, x: x - 12, y: ly, text: n, anchor: "end", variant: "title", state: states[n] });
  });
  return {
    prims,
    y: (name) => ys.get(name),
    x: (t) => x + ((t - t0) / (t1 - t0 || 1)) * w,
  };
}

/* ------------------------------------------------------------------ */
/* Things on the stage                                                 */
/* ------------------------------------------------------------------ */

const ROLE_STATE = { leader: "active", candidate: "compare", client: "path", store: undefined, follower: undefined };

/**
 * A machine. role: follower | candidate | leader | client | store.
 * down: true draws it as a ghost with a cross; cut: true draws it muted.
 * timer (0..1) draws the election-timeout arc around it.
 */
export function machine(id, { x, y, label, sub, note, role = "follower", state, down = false, cut = false, timer = null, r = 26, shape = "circle", w = 70, h = 44 } = {}) {
  const st = down ? "ghost" : cut ? "muted" : state ?? ROLE_STATE[role];
  const prims = [{ k: "node", id, x, y, r, shape, w, h, label: label ?? id, sub, note, state: st }];
  if (down) {
    const d = (shape === "rect" ? Math.min(w, h) / 2 : r) * 0.7;
    prims.push({ k: "path", id: `${id}-x`, points: [[x - d, y - d], [x + d, y + d], [x, y], [x + d, y - d], [x - d, y + d]], state: "warn" });
  }
  if (timer != null && !down) {
    const frac = Math.max(0, Math.min(1, timer));
    const pts = [];
    const rr = r + 7;
    const steps = Math.max(2, Math.round(24 * frac));
    for (let i = 0; i <= steps; i++) {
      const a = -Math.PI / 2 + (2 * Math.PI * frac * i) / steps;
      pts.push([x + rr * Math.cos(a), y + rr * Math.sin(a)]);
    }
    prims.push({ k: "path", id: `${id}-timer`, points: frac > 0.001 ? pts : [[x, y - rr], [x, y - rr]], state: frac < 0.25 ? "warn" : "active", width: 3 });
  }
  return prims;
}

/**
 * A message token on its way from one point to another. progress runs from
 * 0 (at the sender) to 1 (at the receiver). lost: true stops it half way
 * and colours it warn.
 */
export function message(id, from, to, progress, { label = "", state = "compare", lost = false, w } = {}) {
  const p = lost ? Math.min(progress, 0.5) : progress;
  const x = from.x + (to.x - from.x) * p;
  const y = from.y + (to.y - from.y) * p;
  const width = w ?? Math.max(26, String(label).length * 7.4 + 14);
  return [{ k: "node", id, shape: "rect", x, y, w: width, h: 20, label, state: lost ? "warn" : state }];
}

/** A dashed line between groups of machines (positions: Map or object id -> {x, y}). */
export function partition(id, groups, positions) {
  if (!groups || groups.length < 2) return [];
  const get = (n) => (positions instanceof Map ? positions.get(n) : positions[n]);
  const centre = (g) => {
    const pts = g.map(get).filter(Boolean);
    return { x: pts.reduce((a, p) => a + p.x, 0) / pts.length, y: pts.reduce((a, p) => a + p.y, 0) / pts.length };
  };
  const a = centre(groups[0]);
  const b = centre(groups.slice(1).flat());
  const mx = (a.x + b.x) / 2;
  const my = (a.y + b.y) / 2;
  const dx = b.x - a.x;
  const dy = b.y - a.y;
  const len = Math.hypot(dx, dy) || 1;
  const nx = -dy / len;
  const ny = dx / len;
  const L = 220;
  return [{ k: "path", id, points: [[mx - nx * L, my - ny * L], [mx + nx * L, my + ny * L]], state: "warn", dashed: true, width: 2.5 }];
}

/**
 * A replicated log: a row of cells with a term or key in each, a commit
 * marker and per-cell states. entries: [{ label, state }] or strings.
 */
export function logRow(id, entries, { x = 0, y = 0, cell = 26, gap = 3, commit = 0, applied = null, states = {}, label = null, slots = null } = {}) {
  const prims = [];
  const n = Math.max(slots ?? 0, entries.length);
  for (let i = 0; i < n; i++) {
    const e = entries[i];
    const text = e == null ? "" : typeof e === "object" ? e.label : String(e);
    const st = states[i] ?? (e && typeof e === "object" ? e.state : undefined) ?? (e == null ? "ghost" : i < commit ? "done" : "new");
    prims.push({ k: "node", id: `${id}-c${i}`, shape: "rect", x: x + i * (cell + gap) + cell / 2, y, w: cell, h: cell, label: text, state: st });
  }
  if (label) prims.push({ k: "text", id: `${id}-label`, x: x - 8, y, text: label, anchor: "end", size: 13, variant: "title" });
  if (commit > 0) {
    const cx = x + commit * (cell + gap) - gap / 2;
    prims.push({ k: "edge", id: `${id}-commit`, x1: cx, y1: y - cell / 2 - 5, x2: cx, y2: y + cell / 2 + 5, state: "done" });
  }
  if (applied != null && applied > 0) {
    const ax = x + (applied - 1) * (cell + gap) + cell / 2;
    prims.push({ k: "text", id: `${id}-applied`, x: ax, y: y + cell / 2 + 12, text: "▲", size: 11, state: "path" });
  }
  return prims;
}

/** A small key-value table, for state machines and databases. */
export function kvTable(id, rows, { x = 0, y = 0, w = 120, row = 22, title = null, states = {} } = {}) {
  const entries = Array.isArray(rows) ? rows : Object.entries(rows);
  const h = Math.max(1, entries.length) * row + 8;
  const prims = [{ k: "box", id: `${id}-box`, x, y, w, h, label: title ?? "", variant: "outline" }];
  entries.forEach(([k, v], i) => {
    prims.push({ k: "text", id: `${id}-r${i}`, x: x + 10, y: y + 4 + row * i + row / 2, text: `${k}: ${v}`, anchor: "start", variant: "mono", size: 13, state: states[k] });
  });
  if (!entries.length) prims.push({ k: "text", id: `${id}-empty`, x: x + w / 2, y: y + h / 2, text: "empty", variant: "muted", size: 12 });
  return prims;
}

/** A bar on a lane from t0 to t1: an operation, a lease, a pause. */
export function span(id, lane, t0, t1, { label = "", state, hatched = false, h = 22, scale } = {}) {
  const x1 = scale.x(t0);
  const x2 = scale.x(t1);
  const y = scale.y(lane);
  const prims = [{ k: "box", id, x: Math.min(x1, x2), y: y - h / 2, w: Math.max(2, Math.abs(x2 - x1)), h, state, hatched }];
  if (label) prims.push({ k: "text", id: `${id}-label`, x: (x1 + x2) / 2, y, text: label, size: 12, variant: "mono", state: state === "warn" ? "warn" : undefined });
  return prims;
}

/* ------------------------------------------------------------------ */
/* The simulation kernel                                               */
/* ------------------------------------------------------------------ */

/**
 * A small deterministic discrete-event simulator. One event per step: a
 * message delivery or a timer. Delays and drops come from the seeded
 * generator; ties are broken by a sequence number. A node's state.durable
 * survives crash and restart; everything else is rebuilt by init.
 */
export class Sim {
  constructor({ seed = 7, delay = [1, 3], loss = 0 } = {}) {
    this.r = rng(seed);
    this.delay = delay;
    this.loss = loss;
    this.now = 0;
    this.seq = 0;
    this.queue = [];
    this.nodes = new Map();
    this.groups = null;
    this.dropNextFlag = false;
    this.trace = [];
  }

  addNode(id, handlers) {
    const node = { id, handlers, state: { durable: {} }, up: true, sim: this };
    node.send = (to, msg) => this.send(id, to, msg);
    node.setTimer = (name, after) => this.setTimer(id, name, after);
    node.clearTimer = (name) => this.clearTimer(id, name);
    this.nodes.set(id, node);
    handlers.init?.(node);
    return node;
  }

  push(ev) {
    ev.seq = this.seq++;
    this.queue.push(ev);
    this.queue.sort((a, b) => a.at - b.at || a.seq - b.seq);
    return ev;
  }

  reachable(a, b) {
    if (!this.groups) return true;
    return this.groups.some((g) => g.includes(a) && g.includes(b));
  }

  send(from, to, msg) {
    const [lo, hi] = this.delay;
    const at = this.now + lo + this.r.uniform() * (hi - lo);
    const dropped = this.r.uniform() < this.loss;
    return this.push({ kind: "message", from, to, msg, sent: this.now, at, dropped });
  }

  setTimer(node, name, after) {
    this.clearTimer(node, name);
    return this.push({ kind: "timer", to: node, name, at: this.now + after });
  }

  clearTimer(node, name) {
    this.queue = this.queue.filter((e) => !(e.kind === "timer" && e.to === node && e.name === name));
  }

  crash(id) {
    const n = this.nodes.get(id);
    n.up = false;
    this.queue = this.queue.filter((e) => !(e.kind === "timer" && e.to === id));
  }

  restart(id) {
    const n = this.nodes.get(id);
    const durable = n.state.durable;
    n.state = { durable };
    n.up = true;
    n.handlers.init?.(n);
  }

  partition(groups) {
    this.groups = groups;
  }

  heal() {
    this.groups = null;
  }

  dropNext() {
    this.dropNextFlag = true;
  }

  inFlight() {
    return this.queue.filter((e) => e.kind === "message");
  }

  /** Deliver the next event and return a record of what happened, or null. */
  step() {
    const ev = this.queue.shift();
    if (!ev) return null;
    this.now = Math.max(this.now, ev.at);
    const target = this.nodes.get(ev.to);
    const rec = { kind: ev.kind, at: this.now, from: ev.from, to: ev.to, msg: ev.msg, name: ev.name, dropped: false };
    if (ev.kind === "message") {
      if (this.dropNextFlag || ev.dropped || !this.reachable(ev.from, ev.to) || !target?.up) {
        this.dropNextFlag = false;
        rec.dropped = true;
        rec.reason = !target?.up ? "down" : !this.reachable(ev.from, ev.to) ? "partition" : "lost";
      } else {
        target.handlers.onMessage?.(target, ev.msg, ev.from);
      }
    } else if (target?.up) {
      target.handlers.onTimer?.(target, ev.name);
    }
    this.trace.push(`${rec.kind}:${rec.from ?? ""}>${rec.to}:${rec.name ?? rec.msg?.type ?? ""}:${rec.dropped ? "x" : "ok"}@${rec.at.toFixed(3)}`);
    return rec;
  }
}
