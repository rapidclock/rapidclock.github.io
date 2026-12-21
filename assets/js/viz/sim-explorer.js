// Deterministic simulation testing, at toy scale: one purchase over a lossy
// network, every fault decided by a seeded generator. The same system as the
// page's Python program; JavaScript's generator differs from Python's, so the
// failing seed numbers differ too.
import { Recorder, inputError, rng } from "./engine.js";

const W = 720;
const H = 400;
const PRICE = 50;
const SEARCH_LIMIT = 200;

/** One simulated purchase. Returns the amount charged and the event trace. */
export function runSeed(seed, { faultRate = 0.2, idempotent = false } = {}) {
  const r = rng(seed);
  let charged = 0;
  const seen = new Set();
  const trace = [];
  let t = 0;
  for (let attempt = 1; attempt <= 5; attempt++) {
    t += 10;
    if (r.uniform() < faultRate) {
      trace.push({ t, text: `attempt ${attempt}: request lost`, kind: "lost" });
      t += 30;
      continue;
    }
    if (idempotent && seen.has("order-42")) {
      trace.push({ t: t + 5, text: `attempt ${attempt}: server recognises the key, no charge`, kind: "dedup" });
    } else {
      charged += PRICE;
      seen.add("order-42");
      trace.push({ t: t + 5, text: `attempt ${attempt}: server charges ${PRICE}`, kind: "charge", count: charged / PRICE });
    }
    if (r.uniform() < faultRate) {
      trace.push({ t: t + 10, text: `attempt ${attempt}: reply lost, client times out`, kind: "replylost" });
      t += 30;
      continue;
    }
    trace.push({ t: t + 10, text: `attempt ${attempt}: client gets the reply`, kind: "ok" });
    break;
  }
  return { charged, trace };
}

function opts(params) {
  const f = Number(params.fault_rate);
  return { faultRate: Math.max(0, Math.min(50, Number.isFinite(f) ? f : 20)) / 100, idempotent: params.fix === "key" };
}

function newState() {
  return { seed: null, result: null, shown: 0, tried: [], firstFail: null, lastKey: null, same: null };
}

function draw(s) {
  const scene = [];
  const tr = s.result ? s.result.trace.slice(0, s.shown) : [];
  const cur = tr.at(-1);
  scene.push({ k: "node", id: "client", shape: "rect", x: 100, y: 60, w: 110, h: 44, label: "client", sub: "buys order-42", state: "path" });
  scene.push({ k: "node", id: "net", shape: "rect", x: 360, y: 60, w: 150, h: 44, label: "network", sub: "seeded faults", state: cur && (cur.kind === "lost" || cur.kind === "replylost") ? "warn" : undefined });
  scene.push({ k: "node", id: "server", shape: "rect", x: 620, y: 60, w: 130, h: 44, label: "payments", sub: s.result ? `charged ${tr.filter((e) => e.kind === "charge").length * PRICE}` : "charged 0", state: cur && cur.kind === "charge" && cur.count > 1 ? "warn" : "active" });
  scene.push({ k: "edge", id: "e1", x1: 156, y1: 60, x2: 284, y2: 60, state: "muted" });
  scene.push({ k: "edge", id: "e2", x1: 436, y1: 60, x2: 554, y2: 60, state: "muted" });
  // Trace panel.
  scene.push({ k: "text", id: "trace-title", x: 40, y: 118, text: s.result ? `trace for seed ${s.seed}${s.same ? " · identical to the previous run" : ""}` : "trace", anchor: "start", size: 12, variant: "muted", state: s.same ? "done" : undefined });
  const all = s.result ? s.result.trace : [];
  // The lost reply that caused a second charge, if any.
  const second = all.findIndex((e) => e.kind === "charge" && e.count > 1);
  const cause = second > 0 ? all.slice(0, second).map((e, i) => [e, i]).filter(([e]) => e.kind === "replylost").at(-1)?.[1] : null;
  all.forEach((e, i) => {
    const visible = i < s.shown;
    const state = !visible ? "muted" : e.kind === "charge" && e.count > 1 ? "warn" : i === cause ? "warn" : e.kind === "ok" ? "done" : undefined;
    scene.push({ k: "text", id: `tr-${i}`, x: 40, y: 140 + i * 19, text: visible ? `t=${String(e.t).padStart(3)} ms  ${e.text}${i === cause && i < s.shown && s.shown > second ? "   ← the cause" : ""}` : "", anchor: "start", size: 12, variant: "mono", state });
  });
  // One square per seed tried.
  s.tried.slice(-60).forEach((t, i) => {
    scene.push({ k: "node", id: `seed-${i}`, shape: "rect", x: 46 + (i % 30) * 21, y: 342 + Math.floor(i / 30) * 21, w: 17, h: 17, label: "", state: t.ok ? "done" : "warn" });
  });
  if (s.tried.length) scene.push({ k: "text", id: "seeds-title", x: 40, y: 326, text: `seeds tried${s.tried.length > 60 ? " (last 60)" : ""}: teal passed, red broke the invariant`, anchor: "start", size: 11, variant: "muted" });
  return scene;
}

function panels(s) {
  return [
    { label: "Seeds tried", value: s.tried.length },
    { label: "First failing seed", value: s.firstFail ?? "none yet", state: s.firstFail != null ? "warn" : undefined },
    { label: "Charged against the price", value: s.result ? `${s.result.charged} for a ${PRICE} order` : "-", state: s.result && s.result.charged > PRICE ? "warn" : undefined },
  ];
}

function play(s, rec, seed, o, intro) {
  const key = JSON.stringify([seed, o]);
  const result = runSeed(seed, o);
  s.same = s.lastKey === key && JSON.stringify(result) === JSON.stringify(s.result);
  s.seed = seed;
  s.result = result;
  s.lastKey = key;
  s.shown = 0;
  rec.snap(intro, { panels: panels(s) });
  const second = result.trace.findIndex((e) => e.kind === "charge" && e.count > 1);
  result.trace.forEach((e, i) => {
    s.shown = i + 1;
    let text = e.text[0].toUpperCase() + e.text.slice(1) + ".";
    if (e.kind === "replylost") text += " The server has already charged; the client cannot know that.";
    if (i === second) text = `${e.text.split(":")[0][0].toUpperCase()}${e.text.split(":")[0].slice(1)}: the server charges ${PRICE} again. The lost reply marked above is the cause. The client retried a request that had already succeeded.`;
    if (e.kind === "dedup") text += " The idempotency key makes the retry harmless.";
    rec.snap(text, { panels: panels(s) });
  });
  const verdict = result.charged > PRICE ? `The invariant "never charge more than the price" is broken: ${result.charged} charged for a ${PRICE} order.` : `The invariant holds: charged ${result.charged}.`;
  rec.snap(`${verdict}${s.same ? " Same seed, same settings: the trace is identical to the previous run." : " Run the same seed again: the trace will be identical."}`, { panels: panels(s) });
}

export default {
  title: "Deterministic simulation testing",
  size: [W, H],
  layout: "wide",
  legend: [
    ["done", "passed"],
    ["warn", "broke the invariant, or its cause"],
  ],
  fields: [
    { name: "seed", label: "Seed", type: "number", value: 1, keep: true, action: "go" },
    { name: "fault_rate", label: "Fault rate (%)", type: "range", min: 0, max: 50, step: 5, value: 20, keep: true },
    { name: "fix", label: "Fix", type: "select", value: "none", keep: true, options: [{ value: "none", label: "No idempotency key" }, { value: "key", label: "Idempotency key" }] },
  ],
  actions: [
    { id: "go", label: "Run", primary: true },
    { id: "search", label: "Search seeds" },
    { id: "reset", label: "Reset" },
  ],

  setup() {
    const s = newState();
    const rec = new Recorder(() => draw(s));
    rec.snap("A client buys one order for 50 through a network that loses requests and replies. One number, the seed, decides every loss. Pick a seed and press Run, or press Search seeds.", { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const rec = new Recorder(() => draw(s));
    const o = opts(params);
    if (id === "go") {
      const seed = Math.round(Number(params.seed));
      if (!Number.isFinite(seed) || seed < 0 || seed > 1e9) throw inputError("Type a whole number for the seed, such as 7.");
      const r = runSeed(seed, o);
      s.tried.push({ seed, ok: r.charged <= PRICE });
      play(s, rec, seed, o, `Seed ${seed}, fault rate ${Math.round(o.faultRate * 100)}%, ${o.idempotent ? "with" : "without"} an idempotency key.`);
      return rec.frames;
    }
    if (id === "search") {
      let found = null;
      for (let seed = 1; seed <= SEARCH_LIMIT; seed++) {
        const r = runSeed(seed, o);
        s.tried.push({ seed, ok: r.charged <= PRICE });
        if (r.charged > PRICE) {
          found = seed;
          break;
        }
      }
      if (found == null) {
        s.result = null;
        rec.snap(`${SEARCH_LIMIT} seeds passed. ${o.idempotent ? "With the idempotency key, no schedule of losses causes a double charge." : "No failure at this fault rate; raise it and search again."}`, { panels: panels(s) });
        return rec.frames;
      }
      s.firstFail = found;
      play(s, rec, found, o, `${found > 1 ? `Seeds 1 to ${found - 1} passed. ` : ""}Seed ${found} breaks the invariant. Here is its trace, step by step.`);
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
