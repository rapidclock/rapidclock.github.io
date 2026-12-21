// Leaderless replication with quorums. A write waits for W replicas, a read
// asks R and keeps the newest answer. When R + W > N the two sets must
// share a replica, so the read sees the latest write.
import { Recorder, inputError, rng } from "./engine.js";
import { machine, message, ring } from "./dist.js";

const W = 640;
const H = 360;
const CENTRE = { x: 320, y: 190 };
const LETTERS = "abcdefghijklmnopqrstuvwxyz";

function clampInt(v, lo, hi) {
  return Math.max(lo, Math.min(hi, Math.round(Number(v) || lo)));
}

function settings(params) {
  const n = clampInt(params.n ?? 5, 3, 5);
  return { n, w: clampInt(params.w ?? 3, 1, n), r: clampInt(params.r ?? 3, 1, n), repair: params.repair === "on" };
}

function newState(params) {
  const { n } = settings(params);
  const pos = ring(n, { cx: CENTRE.x, cy: CENTRE.y, r: 125 });
  return {
    n,
    pos,
    reps: Array.from({ length: n }, (_, i) => ({ id: `R${i + 1}`, value: "a", ver: 1, down: false })),
    latest: 1,
    rand: rng(7),
    marks: {},
    rings: {},
    tokens: [],
    stale: 0,
    reads: 0,
    result: null,
  };
}

// A circle drawn as a path, used for the read-set and overlap outlines.
function outline(id, { x, y }, r, state) {
  const pts = [];
  for (let i = 0; i <= 28; i++) {
    const a = (2 * Math.PI * i) / 28;
    pts.push([x + r * Math.cos(a), y + r * Math.sin(a)]);
  }
  return { k: "path", id, points: pts, state, width: 2.5 };
}

function draw(s) {
  const scene = [];
  s.reps.forEach((rep, i) => {
    const p = s.pos[i];
    scene.push(...machine(rep.id, { x: p.x, y: p.y, label: `${rep.value}@${rep.ver}`, state: s.marks[rep.id], down: rep.down, r: 30 }));
    // The name sits outside the outlines, on the side away from the client.
    const dx = p.x - CENTRE.x;
    const dy = p.y - CENTRE.y;
    const len = Math.hypot(dx, dy) || 1;
    scene.push({ k: "text", id: `${rep.id}-name`, x: p.x + (dx / len) * 56, y: p.y + (dy / len) * 50, text: rep.down ? `${rep.id} (down)` : rep.id, variant: "title", size: 13, state: rep.down ? "warn" : undefined });
    for (const [j, st] of (s.rings[rep.id] || []).entries()) scene.push(outline(`${rep.id}-ring${j}`, p, 37 + j * 6, st));
  });
  scene.push(...machine("client", { ...CENTRE, label: s.result ?? "client", sub: s.result ? "read result" : "", role: "client", state: s.resultState, r: 26 }));
  for (const t of s.tokens) scene.push(...message(t.id, CENTRE, s.pos[t.i], t.p, { label: t.label, state: t.state }));
  return scene;
}

function panels(s, cfg) {
  const ok = cfg.r + cfg.w > cfg.n;
  return [
    { label: "R + W against N", value: `${cfg.r} + ${cfg.w} = ${cfg.r + cfg.w} ${ok ? ">" : "≤"} ${cfg.n}: overlap ${ok ? "guaranteed" : "not guaranteed"}`, state: ok ? "done" : "warn" },
    { label: "Stale reads so far", value: `${s.stale} of ${s.reads}`, state: s.stale ? "warn" : undefined },
  ];
}

function live(s) {
  return s.reps.map((r, i) => i).filter((i) => !s.reps[i].down);
}

function pick(s, k) {
  return s.rand.shuffle(live(s)).slice(0, k).sort((a, b) => a - b);
}

function names(s, idx) {
  return idx.map((i) => s.reps[i].id).join(", ");
}

function clearMarks(s) {
  s.marks = {};
  s.rings = {};
  s.tokens = [];
}

function write(s, rec, cfg) {
  const up = live(s);
  if (up.length < cfg.w) throw inputError(`A write needs W = ${cfg.w} replicas to answer, and only ${up.length} ${up.length === 1 ? "is" : "are"} up. Bring a replica back, or lower W.`);
  if (s.latest >= LETTERS.length) throw inputError("That is plenty of writes. Press Reset.");
  clearMarks(s);
  s.result = null;
  s.resultState = undefined;
  const value = LETTERS[s.latest];
  const ver = s.latest + 1;
  s.tokens = up.map((i) => ({ id: `t${i}`, i, p: 0.5, label: `${value}@${ver}`, state: "compare" }));
  rec.snap(`The client sends ${value}@${ver} to every live replica and waits for W = ${cfg.w} of them to answer.`, { panels: panels(s, cfg) });
  const set = pick(s, cfg.w);
  for (const i of set) s.reps[i] = { ...s.reps[i], value, ver };
  s.latest = ver;
  s.marks = Object.fromEntries(set.map((i) => [s.reps[i].id, "done"]));
  s.tokens = set.map((i) => ({ id: `t${i}`, i, p: 0.6, label: "ok", state: "done" }));
  const slow = up.filter((i) => !set.includes(i));
  rec.snap(`The first ${cfg.w} to answer were ${names(s, set)}. They store version ${ver}.${slow.length ? ` ${names(s, slow)} ${slow.length > 1 ? "are" : "is"} slow and never got it in this run.` : ""}`, { panels: panels(s, cfg) });
  s.tokens = [];
  rec.snap(`With ${cfg.w} acknowledgements the write counts as done. ${set.length} of ${s.n} replicas hold ${value}@${ver}.`, { panels: panels(s, cfg) });
}

function read(s, rec, cfg) {
  const up = live(s);
  if (up.length < cfg.r) throw inputError(`A read needs R = ${cfg.r} replicas to answer, and only ${up.length} ${up.length === 1 ? "is" : "are"} up. Bring a replica back, or lower R.`);
  clearMarks(s);
  s.result = null;
  s.resultState = undefined;
  const set = pick(s, cfg.r);
  for (const i of set) s.rings[s.reps[i].id] = ["path"];
  s.tokens = set.map((i) => ({ id: `t${i}`, i, p: 0.5, label: "read", state: "path" }));
  rec.snap(`The client asks R = ${cfg.r} live replicas: ${names(s, set)}.`, { panels: panels(s, cfg) });
  s.tokens = set.map((i) => ({ id: `t${i}`, i, p: 0.4, label: `${s.reps[i].value}@${s.reps[i].ver}`, state: s.reps[i].ver === s.latest ? "done" : "warn" })).map((t) => ({ ...t, p: 0.6 }));
  const holders = s.reps.map((r, i) => i).filter((i) => s.reps[i].ver === s.latest);
  const both = set.filter((i) => holders.includes(i));
  for (const i of both) s.rings[s.reps[i].id] = ["path", "done"];
  const best = set.map((i) => s.reps[i]).sort((a, b) => b.ver - a.ver)[0];
  s.reads++;
  const stale = best.ver < s.latest;
  if (stale) s.stale++;
  const latestName = `${LETTERS[s.latest - 1]}@${s.latest}`;
  let text;
  if (s.latest === 1) text = `Every replica still holds the first value, so the read returns ${best.value}@${best.ver}. Press Write first.`;
  else if (stale) text = `No replica in this read saw the write. The newest answer is ${best.value}@${best.ver}, but ${latestName} was acknowledged. This is a stale read.`;
  else if (cfg.r + cfg.w > cfg.n) text = `The write reached ${holders.length} and the read asked ${cfg.r}. With only ${s.n} replicas they must share at least one: here ${names(s, both)}. The client keeps the highest version, ${latestName}.`;
  else text = `The read happened to include ${names(s, both)}, which ${both.length > 1 ? "hold" : "holds"} ${latestName}. With R + W = ${cfg.r + cfg.w}, not more than ${cfg.n}, that was luck, not a guarantee.`;
  s.result = `${best.value}@${best.ver}`;
  s.resultState = stale ? "warn" : "done";
  rec.snap(text, { panels: panels(s, cfg) });
  s.tokens = [];
  if (cfg.repair) {
    const behind = set.filter((i) => s.reps[i].ver < best.ver);
    if (behind.length) {
      for (const i of behind) {
        s.reps[i] = { ...s.reps[i], value: best.value, ver: best.ver };
        s.marks[s.reps[i].id] = "new";
      }
      s.tokens = behind.map((i) => ({ id: `t${i}`, i, p: 0.85, label: `${best.value}@${best.ver}`, state: "new" }));
      rec.snap(`Read repair: ${names(s, behind)} answered with an older version, so the client sends them ${best.value}@${best.ver}. Every read now also heals the replicas it touched.`, { panels: panels(s, cfg) });
      s.tokens = [];
      rec.snap(`${names(s, behind)} ${behind.length > 1 ? "are" : "is"} up to date. Reads keep spreading the latest version.`, { panels: panels(s, cfg) });
    }
  }
}

function toggle(s, rec, cfg, i) {
  const rep = s.reps[i];
  clearMarks(s);
  rep.down = !rep.down;
  const up = live(s).length;
  const can = [up >= cfg.w ? "writes" : null, up >= cfg.r ? "reads" : null].filter(Boolean);
  rec.snap(`${rep.id} is ${rep.down ? "down" : "back up, with the data it had before"}. ${up} of ${s.n} replicas are up, so ${can.length ? `${can.join(" and ")} can still succeed` : "neither writes nor reads can succeed"} with W = ${cfg.w} and R = ${cfg.r}.`, { panels: panels(s, cfg) });
}

export default {
  title: "Quorum reads and writes",
  size: [W, H],
  layout: "wide",
  clickable: true,
  legend: [
    ["done", "holds the latest write"],
    ["path", "asked by the read"],
    ["new", "fixed by read repair"],
    ["warn", "stale answer"],
  ],
  fields: [
    { name: "n", label: "N replicas", type: "range", min: 3, max: 5, step: 1, value: 5 },
    { name: "w", label: "W (write waits for)", type: "range", min: 1, max: 5, step: 1, value: 3, keep: true },
    { name: "r", label: "R (read asks)", type: "range", min: 1, max: 5, step: 1, value: 3, keep: true },
    { name: "repair", label: "Read repair", type: "select", value: "off", keep: true, options: [{ value: "off", label: "Read repair off" }, { value: "on", label: "Read repair on" }] },
    { name: "who", label: "Replica", type: "select", value: "1", keep: true, options: [1, 2, 3, 4, 5].map((i) => ({ value: String(i), label: `R${i}` })) },
  ],
  actions: [
    { id: "write", label: "Write", primary: true },
    { id: "read", label: "Read" },
    { id: "toggle", label: "Take down or bring back" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const cfg = settings(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`${s.n} replicas all hold a@1. A write waits for W of them; a read asks R and keeps the highest version. Click a replica to take it down or bring it back.`, { panels: panels(s, cfg) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params, opts = {}) {
    const cfg = settings({ ...params, n: s.n });
    const rec = new Recorder(() => draw(s));
    if (id === "write") write(s, rec, cfg);
    else if (id === "read") read(s, rec, cfg);
    else if (id === "toggle") {
      const i = clampInt(params.who, 1, 5) - 1;
      if (i >= s.n) throw inputError(`There are only ${s.n} replicas. Pick R1 to R${s.n}.`);
      toggle(s, rec, cfg, i);
    } else if (id === "click") {
      const m = /^R(\d)/.exec(opts.target || "");
      const i = m ? Number(m[1]) - 1 : -1;
      if (i < 0 || i >= s.n) throw inputError("Click on a replica to take it down or bring it back.");
      toggle(s, rec, cfg, i);
    } else throw inputError("Unknown action.");
    return rec.frames;
  },
};
