// A lease, a client that pauses at the worst moment, and storage that may or
// may not check fencing tokens. Four lanes on one time axis.
import { Recorder, inputError } from "./engine.js";
import { lanes, span } from "./dist.js";

const W = 720;
const H = 360;
const LANES = ["lock service", "client 1", "client 2", "storage"];
const PAUSE = 6;

function newState(params) {
  return {
    fencing: params.fencing === "on",
    check: params.check === "check",
    lease: Math.max(2, Math.min(10, Number(params.lease) || 4)),
    t: 0,
    nextToken: 33,
    leases: [], // { who, token, start, end }
    held: { 1: null, 2: null }, // the lease each client believes it holds
    pause: null, // { start, end }
    waits: [],
    writes: [], // { who, t, token, ok, value, stale }
    checks: [],
    storage: { value: "empty", token: 0 },
    acc: 0,
    rej: 0,
    believe: { 1: null, 2: null }, // [start, end or null]
  };
}

function scale(s) {
  // Room for the lease, the pause and client 2's lease after it.
  const t1 = Math.max(16, s.lease + 13);
  return lanes(LANES, { x: 130, y: 55, w: 560, gap: 78, t0: 0, t1, id: "lane" });
}

function draw(s) {
  const sc = scale(s);
  const scene = [...sc.prims];
  s.leases.forEach((l, i) => scene.push(...span(`lease-${i}`, "lock service", l.start, l.end, { label: `token ${l.token}`, state: l.who === 1 ? "active" : "path", scale: sc })));
  if (s.pause) scene.push(...span("pause", "client 1", s.pause.start, Math.min(s.pause.end, Math.max(s.t, s.pause.start + 0.2)), { label: "paused", hatched: true, state: "muted", scale: sc }));
  s.waits.forEach((w, i) => scene.push(...span(`wait-${i}`, "client 2", w.start, w.end, { label: "waiting", state: "muted", scale: sc })));
  // What each client believes, as a thin bar under its lane.
  const overlap = overlapping(s);
  for (const who of [1, 2]) {
    const b = s.believe[who];
    if (!b) continue;
    const end = b[1] ?? s.t;
    if (end <= b[0]) continue;
    const y = sc.y(`client ${who}`) + 20;
    scene.push({ k: "box", id: `believe-${who}`, x: sc.x(b[0]), y: y - 4, w: Math.max(2, sc.x(end) - sc.x(b[0])), h: 8, state: overlap ? "warn" : who === 1 ? "active" : "path" });
  }
  s.checks.forEach((c, i) => {
    scene.push({ k: "text", id: `check-${i}`, x: sc.x(c.t), y: sc.y("client 1") - 20, text: "✓ lease valid", size: 11, state: "done" });
  });
  s.writes.forEach((w, i) => {
    const x = sc.x(w.t);
    scene.push({ k: "edge", id: `write-${i}`, x1: x, y1: sc.y(`client ${w.who}`), x2: x, y2: sc.y("storage") - 10, arrow: true, state: w.ok ? (w.stale ? "warn" : "done") : "warn" });
    scene.push({ k: "text", id: `write-${i}-label`, x: x + 6, y: sc.y("storage") - 20 - (i % 2) * 16, text: `${w.value}, token ${w.token}${w.ok ? "" : " ✗"}`, anchor: "start", size: 11, variant: "mono", state: w.ok && !w.stale ? "done" : "warn" });
  });
  scene.push({ k: "edge", id: "now", x1: sc.x(s.t), y1: 30, x2: sc.x(s.t), y2: sc.y("storage") + 14, state: "muted", dashed: true });
  scene.push({ k: "text", id: "now-label", x: sc.x(s.t), y: 22, text: `t = ${s.t.toFixed(1)} s`, size: 11, variant: "muted" });
  scene.push({ k: "text", id: "store", x: 130, y: sc.y("storage") + 30, text: `stored value: ${s.storage.value}${s.fencing ? ` · highest token seen: ${s.storage.token || "none"}` : " · tokens not checked"}`, anchor: "start", size: 12, variant: "mono" });
  scene.push({ k: "text", id: "axis", x: 690, y: sc.y("storage") + 30, text: "time →", anchor: "end", size: 11, variant: "muted" });
  return scene;
}

function overlapping(s) {
  const a = s.believe[1];
  const b = s.believe[2];
  if (!a || !b) return false;
  const aEnd = a[1] ?? s.t;
  const bEnd = b[1] ?? s.t;
  return a[0] < bEnd && b[0] < aEnd;
}

function panels(s) {
  return [
    { label: "Writers that believed they held the lock at the same time", value: overlapping(s) ? 2 : s.believe[1] || s.believe[2] ? 1 : 0, state: overlapping(s) ? "warn" : undefined },
    { label: "Stale writes accepted", value: s.acc, state: s.acc ? "warn" : undefined },
    { label: "Stale writes rejected", value: s.rej, state: s.rej ? "done" : undefined },
  ];
}

// A write reaches storage. Returns the sentence that explains the outcome.
function write(s, who, t) {
  const token = s.held[who].token;
  const value = `client ${who}`;
  const leaseNow = s.leases.find((l) => l.start <= t && t < l.end);
  const stale = !leaseNow || leaseNow.who !== who;
  let ok = true;
  let text;
  if (s.fencing && token < s.storage.token) {
    ok = false;
    s.rej++;
    text = `Storage compares token ${token} with the highest it has seen, ${s.storage.token}. ${token} is lower, so the write comes from an old lease holder and is rejected.`;
  } else {
    s.storage = { value, token: Math.max(s.storage.token, token) };
    if (stale) {
      s.acc++;
      text = `Client ${who}'s write lands at ${t.toFixed(1)} s, after its lease expired${leaseNow ? ` and while client ${leaseNow.who} holds the lock` : ""}. ${s.fencing ? "" : "Storage does not check tokens, so it accepts and overwrites the newer value. "}Client ${who} still believes it holds the lease. Nothing told it otherwise while it was paused.`;
      for (const w of s.writes) if (w.ok) w.stale = true;
    } else {
      text = `Client ${who} writes with token ${token} while its lease is valid. Storage accepts${s.fencing ? ` and remembers ${s.storage.token} as the highest token` : ""}.`;
    }
  }
  s.writes.push({ who, t, token, ok, value, stale: stale && ok });
  // Client 1 finishes its job with this write; client 2 keeps its lease.
  s.believe[who] = [s.believe[who][0], who === 1 ? t : s.held[who].end];
  s.held[who] = null;
  return text;
}

function grant(s, who, t) {
  const token = s.nextToken++;
  const l = { who, token, start: t, end: t + s.lease };
  s.leases.push(l);
  s.held[who] = l;
  s.believe[who] = [t, null];
  return l;
}

export default {
  title: "Leases and fencing tokens",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "client 1's lease"],
    ["path", "client 2's lease"],
    ["done", "accepted write"],
    ["warn", "two writers, or a stale write"],
  ],
  fields: [
    { name: "fencing", label: "Fencing", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
    { name: "lease", label: "Lease length (s)", type: "range", min: 2, max: 10, step: 1, value: 4 },
    { name: "check", label: "Client check", type: "select", value: "none", options: [{ value: "none", label: "No check" }, { value: "check", label: "Check lease before write" }] },
  ],
  actions: [
    { id: "take1", label: "Client 1 takes the lease", primary: true },
    { id: "pause", label: "Pause client 1" },
    { id: "take2", label: "Client 2 takes the lease and writes" },
    { id: "resume", label: "Resume client 1" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`A lock service hands out ${s.lease}-second leases, each with a token number that only ever grows. Fencing is ${s.fencing ? "on: storage rejects a write whose token is lower than one it has seen" : "off: storage accepts any write"}.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "take1") {
      if (s.leases.length) throw inputError("Client 1 already took a lease in this run. Press Reset to start again.");
      s.t = 1;
      const l = grant(s, 1, s.t);
      rec.snap(`Client 1 gets the lease until ${l.end} s, with token ${l.token}.`, { panels: panels(s) });
      if (s.check) {
        s.t += 0.5;
        s.checks.push({ t: s.t });
        rec.snap(`Client 1 is careful: just before writing it checks that its lease is still valid. It is, until ${l.end} s. Now press Pause client 1, as if the pause hit right after the check.`, { panels: panels(s) });
      } else {
        s.t += 0.5;
        rec.snap("Client 1 starts its work. Press Pause client 1 before it writes.", { panels: panels(s) });
      }
      return rec.frames;
    }
    if (id === "pause") {
      if (!s.held[1]) throw inputError("Client 1 must take the lease first.");
      if (s.pause) throw inputError("Client 1 has already been paused once in this run.");
      s.pause = { start: s.t, end: s.t + PAUSE };
      rec.snap(`Client 1 freezes for ${PAUSE} seconds: a long garbage-collection pause, a stalled virtual machine. It cannot notice time passing.`, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "take2") {
      if (!s.leases.length) throw inputError("Let client 1 take the lease first.");
      if (s.held[2] || s.writes.some((w) => w.who === 2)) throw inputError("Client 2 has already written. Resume client 1, or Reset.");
      const current = s.leases.at(-1);
      let at = Math.max(s.t, current.end);
      // If client 1 wakes up while its lease is still valid, it writes first, safely.
      if (s.pause && s.held[1] && s.pause.end < at) {
        const wake = Math.max(s.t, s.pause.end);
        s.t = wake;
        rec.snap(`Client 1's pause ends at ${wake.toFixed(1)} s, and its lease runs until ${current.end} s, so it is still the holder.`, { panels: panels(s) });
        s.t = wake + 0.5;
        rec.snap(write(s, 1, s.t), { panels: panels(s) });
        at = Math.max(s.t, current.end);
      }
      if (at > s.t) {
        s.waits.push({ start: s.t, end: at });
        s.t = at;
        rec.snap(`Client 2 asks for the lock, but the lease is still held, so it waits until ${at.toFixed(1)} s. ${s.lease >= PAUSE ? "A long lease is safer against pauses, but if the holder had crashed everyone would wait this long." : "A short lease expires quickly, even during a short pause."}`, { panels: panels(s) });
      }
      const l = grant(s, 2, s.t);
      rec.snap(`The lease has expired, so the lock service gives it to client 2 with token ${l.token}.`, { panels: panels(s) });
      s.t += 0.5;
      rec.snap(write(s, 2, s.t), { panels: panels(s) });
      return rec.frames;
    }
    if (id === "resume") {
      if (!s.pause) throw inputError("Client 1 is not paused.");
      if (!s.held[1]) throw inputError("Client 1 has already written. Press Reset to try another setting.");
      s.t = Math.max(s.t, s.pause.end);
      rec.snap(`Client 1 wakes up at ${s.t.toFixed(1)} s and carries on exactly where it stopped: it writes${s.check ? ". It checked its lease before the pause, and does not check again" : ""}.`, { panels: panels(s) });
      s.t += 0.5;
      rec.snap(write(s, 1, s.t), { panels: panels(s) });
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
