// Consistent hashing: servers and keys hashed onto one ring. A key belongs
// to the first server point clockwise from it. Virtual nodes even out the
// shares; a preference list walks on to the next distinct servers.
import { Recorder, inputError, bars } from "./engine.js";
import { hash32 } from "./dist.js";

const W = 680;
const H = 400;
const CX = 200;
const CY = 205;
const R = 150;
const NKEYS = 200;
const SERVERS = ["S1", "S2", "S3", "S4"];
const COLOUR = { S1: "path", S2: "done", S3: "active", S4: "compare" };
const REMOVE_ORDER = ["S3", "S1", "S4"];
const FULL = 2 ** 32;

const angle = (h) => (2 * Math.PI * h) / FULL - Math.PI / 2;
const at = (h, r = R) => ({ x: CX + r * Math.cos(angle(h)), y: CY + r * Math.sin(angle(h)) });

const KEYS = Array.from({ length: NKEYS }, (_, i) => ({ name: `key-${i}`, h: hash32(`key-${i}`) }));

function points(s) {
  const out = [];
  for (const sv of s.live) for (let j = 0; j < s.vnodes; j++) out.push({ server: sv, h: hash32(`server-${sv.slice(1)}#${j}`), j });
  return out.sort((a, b) => a.h - b.h);
}

// Index of the first point clockwise from hash h.
function firstFrom(pts, h) {
  const i = pts.findIndex((p) => p.h >= h);
  return i === -1 ? 0 : i;
}

function owners(s) {
  const pts = points(s);
  return KEYS.map((k) => pts[firstFrom(pts, k.h)].server);
}

function prefList(s, key, n) {
  const pts = points(s);
  const start = firstFrom(pts, key.h);
  const chosen = [];
  const skipped = [];
  for (let k = 0; k < pts.length && chosen.length < n; k++) {
    const p = pts[(start + k) % pts.length];
    if (chosen.some((c) => c.server === p.server)) skipped.push(p);
    else chosen.push(p);
  }
  return { chosen, skipped };
}

function newState(params) {
  return {
    vnodes: [1, 8, 64].includes(Number(params.vnodes)) ? Number(params.vnodes) : 1,
    replicas: Number(params.replicas) === 3 ? 3 : 1,
    live: [...SERVERS],
    removed: [],
    owner: null,
    flash: new Set(),
    lastMoved: null,
    key: null,
    pick: 0,
  };
}

function draw(s) {
  const scene = [];
  const ringPts = [];
  for (let i = 0; i <= 72; i++) {
    const a = (2 * Math.PI * i) / 72;
    ringPts.push([CX + R * Math.cos(a), CY + R * Math.sin(a)]);
  }
  scene.push({ k: "path", id: "ring", points: ringPts, state: "muted", width: 2 });
  const own = s.owner;
  KEYS.forEach((k, i) => {
    const p = at(k.h, R - 14);
    scene.push({ k: "dot", id: `key-${i}`, x: p.x, y: p.y, r: s.key === i ? 6 : 3.5, state: s.flash.has(i) ? "warn" : COLOUR[own[i]] });
  });
  const pts = points(s);
  const small = s.vnodes > 8;
  for (const p of pts) {
    const q = at(p.h, R + 8);
    scene.push({ k: "dot", id: `pt-${p.server}-${p.j}`, x: q.x, y: q.y, r: small ? 3.5 : s.vnodes > 1 ? 5.5 : 9, state: COLOUR[p.server], shape: "square" });
    if (s.vnodes === 1) scene.push({ k: "text", id: `pt-${p.server}-label`, x: CX + (R + 30) * Math.cos(angle(p.h)), y: CY + (R + 30) * Math.sin(angle(p.h)), text: p.server, size: 13, variant: "title", state: COLOUR[p.server] });
  }
  // Preference list for the selected key.
  if (s.key != null) {
    const key = KEYS[s.key];
    const { chosen, skipped } = prefList(s, key, s.replicas);
    const last = chosen.at(-1);
    let end = last.h >= key.h ? last.h : last.h + FULL;
    const arc = [];
    for (let i = 0; i <= 40; i++) {
      const h = key.h + ((end - key.h) * i) / 40;
      const q = at(h % FULL, R + 20);
      arc.push([q.x, q.y]);
    }
    scene.push({ k: "path", id: "pref-arc", points: arc, state: "active", width: 3 });
    chosen.forEach((p, i) => {
      const q = at(p.h, R + 36);
      scene.push({ k: "text", id: `pref-${i}`, x: q.x, y: q.y, text: `${i + 1}: ${p.server}`, size: 12, variant: "mono", state: "done" });
    });
    skipped.slice(0, 4).forEach((p, i) => {
      const q = at(p.h, R + 36);
      scene.push({ k: "text", id: `skip-${i}`, x: q.x, y: q.y, text: "same server, skipped", size: 10, variant: "muted" });
    });
  }
  // Share of keys per server.
  const counts = SERVERS.map((sv) => own.filter((o) => o === sv).length);
  scene.push(...bars({ id: "share", x: 430, y: 110, w: 220, h: 200, values: counts.map((c) => Math.round((100 * c) / NKEYS)), labels: SERVERS, states: SERVERS.map((sv) => (s.live.includes(sv) ? COLOUR[sv] : "muted")), max: 100, format: (v) => `${v}%` }));
  scene.push({ k: "text", id: "share-title", x: 540, y: 86, text: "share of the 200 keys", size: 12, variant: "muted" });
  return scene;
}

function panels(s) {
  const counts = s.live.map((sv) => s.owner.filter((o) => o === sv).length);
  return [
    { label: "Largest share", value: `${Math.round((100 * Math.max(...counts)) / NKEYS)}%` },
    { label: "Smallest share", value: `${Math.round((100 * Math.min(...counts)) / NKEYS)}%` },
    { label: "Keys moved by the last change", value: s.lastMoved ?? "-" },
  ];
}

function change(s, rec, text) {
  const before = s.owner;
  s.owner = owners(s);
  const moved = before.map((o, i) => (o !== s.owner[i] ? i : -1)).filter((i) => i >= 0);
  s.lastMoved = moved.length;
  const dest = new Set(moved.map((i) => s.owner[i]));
  s.flash = new Set(moved);
  rec.snap(`${text} ${moved.length} keys change owner${moved.length ? `, and they go to ${[...dest].sort().join(", ")}` : ""}. Every other key stays where it was.`, { panels: panels(s) });
  s.flash = new Set();
  rec.snap(dest.size === 1 && s.vnodes === 1 ? `With one point per server, all of them go to a single neighbour, which suddenly carries a much bigger share.` : dest.size > 1 ? `With ${s.vnodes} points per server, the moved keys scatter among ${[...dest].length} servers, so no single server is overloaded.` : "Done.", { panels: panels(s) });
}

export default {
  title: "The hash ring",
  size: [W, H],
  layout: "wide",
  clickable: true,
  legend: [
    ["path", "S1"],
    ["done", "S2"],
    ["active", "S3"],
    ["compare", "S4"],
    ["warn", "key that just moved"],
  ],
  fields: [
    { name: "vnodes", label: "Virtual nodes", type: "select", value: "1", options: [{ value: "1", label: "1 per server" }, { value: "8", label: "8 per server" }, { value: "64", label: "64 per server" }] },
    { name: "replicas", label: "Replicas", type: "select", value: "1", keep: true, options: [{ value: "1", label: "1" }, { value: "3", label: "3" }] },
  ],
  actions: [
    { id: "remove", label: "Remove server", primary: true },
    { id: "add", label: "Add server" },
    { id: "show", label: "Show a key" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    s.owner = owners(s);
    const rec = new Recorder(() => draw(s));
    rec.snap(`Four servers with ${s.vnodes} point${s.vnodes > 1 ? "s" : ""} each on the ring (squares) and 200 keys (dots), each coloured by its owner: the first server point clockwise. ${s.vnodes === 1 ? "Look how uneven the arcs are." : ""} Click a key to see where it is stored.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params, opts = {}) {
    const rec = new Recorder(() => draw(s));
    s.replicas = Number(params.replicas) === 3 ? 3 : 1;
    if (id === "remove") {
      const sv = REMOVE_ORDER.find((x) => s.live.includes(x));
      if (!sv) throw inputError("Only one server is left. Add one back, or Reset.");
      s.live = s.live.filter((x) => x !== sv);
      s.removed.push(sv);
      s.key = null;
      change(s, rec, `${sv} leaves the ring.`);
      return rec.frames;
    }
    if (id === "add") {
      const sv = s.removed.pop();
      if (!sv) throw inputError("All four servers are on the ring.");
      s.live = SERVERS.filter((x) => s.live.includes(x) || x === sv);
      s.key = null;
      change(s, rec, `${sv} joins again, at the same points as before.`);
      return rec.frames;
    }
    if (id === "show" || id === "click") {
      let i;
      if (id === "click") {
        const m = /^key-(\d+)/.exec(opts.target || "");
        if (!m) throw inputError("Click one of the small key dots.");
        i = Number(m[1]);
      } else {
        s.pick = (s.pick + 37) % NKEYS;
        i = s.pick;
      }
      if (s.replicas > s.live.length) throw inputError(`Three replicas need three servers, and only ${s.live.length} ${s.live.length === 1 ? "is" : "are"} on the ring.`);
      s.key = i;
      const { chosen, skipped } = prefList(s, KEYS[i], s.replicas);
      const list = chosen.map((p) => p.server).join(", ");
      rec.snap(s.replicas === 1 ? `${KEYS[i].name} belongs to ${list}, the first server point clockwise from it.` : `${KEYS[i].name} is stored on ${list}: walk clockwise from the key and take the first ${s.replicas} points that belong to different servers.${skipped.length ? ` ${skipped.length} point${skipped.length > 1 ? "s were" : " was"} skipped because ${skipped.length > 1 ? "their server was" : "its server was"} already on the list.` : ""}`, { panels: panels(s) });
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
