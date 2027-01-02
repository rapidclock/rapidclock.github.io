// Two upgrades in every modern LLM. KV cache: each generation step needs only
// the new query against stored keys, instead of recomputing the whole prefix
// (counts match the page's program: t per step with a cache, t·t without).
// Rotary positions: query and key are rotated by their positions, so their
// dot product depends only on the gap between them.
import { Recorder } from "./engine.js";

const GRID = { x: 40, y: 46, size: 320 };
const fmt = (n) => n.toLocaleString("en-US");

function cacheFrames(params) {
  const n = Math.max(4, Math.min(24, Math.round(Number(params.length) || 12)));
  const cache = params.cache === "on";
  const shared = cache && params.shared === "on"; // a shared prompt is a cache
  const prefix = shared ? Math.floor(n / 3) : 0;
  const c = Math.min(22, GRID.size / n);
  let total = 0;

  const draw = ({ t }) => {
    const out = [];
    out.push({ k: "text", id: "kx", x: GRID.x + (n * c) / 2, y: GRID.y - 22, text: "keys: earlier tokens →", size: 11, variant: "muted" });
    out.push({ k: "text", id: "qy", x: GRID.x - 12, y: GRID.y + (n * c) / 2, text: "generation step ↓", size: 11, variant: "muted", rotate: -90 });
    for (let r = 1; r <= n; r++) {
      for (let k = 1; k <= n; k++) {
        let state = "ghost";
        if (cache) {
          if (r <= t && k <= r) {
            if (r <= prefix) state = "new"; // shared prompt, loaded from the cache
            else if (r === t) state = "active"; // computed this step
            else state = "done"; // computed earlier, keys and values stored
          }
        } else if (r <= t && k <= t && t > 0) {
          if (k <= r) state = "compare"; // recomputed this step
          else state = "ghost-mask"; // computed, then thrown away by the causal mask
        }
        if (state === "ghost-mask") out.push({ k: "dot", id: `c${r}-${k}`, shape: "square", x: GRID.x + (k - 0.5) * c, y: GRID.y + (r - 0.5) * c, r: c / 2 - 1.2, state: "muted" });
        else if (state !== "ghost") out.push({ k: "dot", id: `c${r}-${k}`, shape: "square", x: GRID.x + (k - 0.5) * c, y: GRID.y + (r - 0.5) * c, r: c / 2 - 1.2, state });
      }
    }
    // A bar of total work so far, against the no-cache total.
    const worst = (n * (n + 1) * (2 * n + 1)) / 6;
    const bx = 420;
    const bw = 280;
    out.push({ k: "text", id: "bar-t", x: bx, y: 60, text: "query-key comparisons so far", anchor: "start", size: 12 });
    out.push({ k: "box", id: "bar-bg", x: bx, y: 74, w: bw, h: 18 });
    out.push({ k: "box", id: "bar", x: bx, y: 74, w: Math.max(2, (bw * total) / worst), h: 18, state: cache ? "done" : "compare" });
    out.push({ k: "text", id: "bar-v", x: bx, y: 108, text: `${fmt(total)} of ${fmt(worst)} (the no-cache total)`, anchor: "start", size: 12, variant: "mono" });
    const stored = cache ? Math.max(t, prefix) : prefix;
    out.push({ k: "text", id: "mem-t", x: bx, y: 150, text: "kept in memory (per layer and head group)", anchor: "start", size: 12 });
    out.push({ k: "box", id: "mem-bg", x: bx, y: 164, w: bw, h: 18 });
    out.push({ k: "box", id: "mem", x: bx, y: 164, w: Math.max(2, (bw * stored) / n), h: 18, state: "active" });
    out.push({ k: "text", id: "mem-v", x: bx, y: 198, text: `${stored} keys + ${stored} values`, anchor: "start", size: 12, variant: "mono" });
    if (shared) out.push({ k: "text", id: "shared-n", x: bx, y: 240, text: `violet: a prompt of ${prefix} tokens shared with another request`, anchor: "start", size: 11, variant: "muted" });
    return out;
  };

  const rec = new Recorder(draw);
  const panels = (t, step) => [
    { label: "this step", value: `${fmt(step)} comparisons` },
    { label: "so far", value: fmt(total) },
    { label: "cache", value: cache ? `${Math.max(t, prefix)} tokens stored` : prefix ? `${prefix} prompt tokens` : "nothing stored" },
  ];
  const start = prefix;
  rec.snap(prefix
    ? `The first ${prefix} tokens are a prompt this request shares with an earlier one. The provider kept that prompt's keys and values, so they are loaded, not computed. Generation starts at step ${prefix + 1}.`
    : `Generating ${n} tokens, one per step. Each row is a step; each cell is one comparison of a query with a key. Cache ${cache ? "on" : "off"}.`, { t: start, line: 1, code: "cache", panels: panels(start, 0) });
  for (let t = start + 1; t <= n; t++) {
    const step = cache ? t : t * t;
    total += step;
    let cap;
    if (cache) cap = t === start + 1
      ? `Step ${t}: only the new token's query (amber) is compared with the ${t} stored keys. Earlier rows (teal) are never recomputed: thanks to the causal mask their keys and values cannot change.`
      : `Step ${t}: ${t} comparisons, one per stored key. The work per step grows by one.`;
    else cap = t === start + 1
      ? `Step ${t}: without a cache the model reruns the whole prefix: ${t} queries against ${t} keys. Grey cells are computed and then thrown away by the causal mask.`
      : `Step ${t}: everything again, ${fmt(t * t)} comparisons, though only the last row is new.`;
    rec.snap(cap, { t, line: cache ? 3 : 2, code: "cache", panels: panels(t, step) });
  }
  const other = (() => {
    let s = 0;
    for (let t = 1; t <= n; t++) s += cache ? t * t : t;
    return s;
  })();
  rec.snap(cache
    ? `Done: ${fmt(total)} comparisons with the cache, against ${fmt(other)} without it. The price is memory: the stored keys and values grow with every token, in every layer.`
    : `Done: ${fmt(total)} comparisons without a cache, against ${fmt(other)} with one. Without a cache the total grows with the cube of the length, with one only with its square: at 1,000 tokens that is 667 times more work.`, { t: n, line: 4, code: "cache", panels: panels(n, 0) });
  return rec.frames;
}

// ---- rotary positions ------------------------------------------------------
const C = { x: 250, y: 200, r: 130 };
const OMEGA = 0.35; // radians per position, for one pair of numbers
const Q0 = { len: 1, angle: 0.6 };
const K0 = { len: 0.85, angle: -0.5 };

function arrow(id, angle, len, state, label, dashed = false) {
  const x2 = C.x + Math.cos(angle) * C.r * len;
  const y2 = C.y - Math.sin(angle) * C.r * len;
  const ux = Math.cos(angle);
  const uy = -Math.sin(angle);
  const head = (s) => [x2 - 10 * ux + s * 5 * uy, y2 - 10 * uy - s * 5 * ux];
  const out = [
    { k: "path", id: `${id}-l`, points: [[C.x, C.y], [x2, y2]], state, width: dashed ? 1.5 : 3, dashed },
    { k: "path", id: `${id}-h`, points: [head(1), [x2, y2], head(-1)], state, width: dashed ? 1.5 : 3 },
  ];
  if (label) out.push({ k: "text", id: `${id}-t`, x: x2 + ux * 18, y: y2 + uy * 18, text: label, size: 12, state });
  return out;
}

function ropeFrames(params) {
  const m = Math.round(Number(params.qpos) || 0);
  const p = Math.round(Number(params.kpos) || 0);
  const aq = Q0.angle + m * OMEGA;
  const ak = K0.angle + p * OMEGA;
  const dot = Q0.len * K0.len * Math.cos(aq - ak);
  const out = [];
  const circle = Array.from({ length: 73 }, (_, i) => [C.x + C.r * Math.cos((i / 72) * 2 * Math.PI), C.y + C.r * Math.sin((i / 72) * 2 * Math.PI)]);
  out.push({ k: "path", id: "circle", points: circle, state: "muted" });
  out.push(...arrow("q0", Q0.angle, Q0.len, "muted", null, true));
  out.push(...arrow("k0", K0.angle, K0.len, "muted", null, true));
  out.push(...arrow("q", aq, Q0.len, "active", `query, position ${m}`));
  out.push(...arrow("k", ak, K0.len, "done", `key, position ${p}`));
  // The panel on the right: the gap and the score.
  const X = 470;
  out.push({ k: "text", id: "r1", x: X, y: 80, text: `query turned by ${m} × ${OMEGA} rad`, anchor: "start", size: 12 });
  out.push({ k: "text", id: "r2", x: X, y: 104, text: `key turned by ${p} × ${OMEGA} rad`, anchor: "start", size: 12 });
  out.push({ k: "text", id: "r3", x: X, y: 140, text: `gap: ${m - p} positions`, anchor: "start", size: 14 });
  out.push({ k: "text", id: "r4", x: X, y: 168, text: `score q · k = ${dot.toFixed(3)}`, anchor: "start", size: 14, variant: "mono" });
  out.push({ k: "text", id: "r5", x: X, y: 210, text: "dashed: the vectors before rotation", anchor: "start", size: 11, variant: "muted" });
  const rec = new Recorder(() => out);
  rec.snap(`The query sits at position ${m} and the key at ${p}. Each is turned by its own position; the angle between them is set by the gap, ${m - p}, alone, so the score is ${dot.toFixed(3)}. Shift both by the same amount and both arrows turn together: the score stays put.`, {
    line: 3,
    code: "rope",
    panels: [
      { label: "gap", value: String(m - p) },
      { label: "score", value: dot.toFixed(3) },
    ],
  });
  return rec.frames;
}

export default {
  title: "The KV cache and rotary positions",
  size: [720, 400],
  layout: "wide",
  legend: [["active", "computed now"], ["done", "stored"], ["compare", "recomputed"], ["new", "shared prompt"]],
  code: {
    cache: ["for each new token t:", "  no cache: rerun all t queries", "  cache: new query only", "  store the new key and value"],
    rope: ["angle = position × frequency", "q' = rotate(q, angle(m))", "k' = rotate(k, angle(n))", "score = q'·k' (uses m − n)"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "cache", options: [{ value: "cache", label: "KV cache" }, { value: "rope", label: "Rotary positions" }] },
    { name: "cache", label: "Cache", type: "select", value: "off", when: { mode: "cache" }, options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
    { name: "length", label: "Tokens to generate", type: "range", min: 4, max: 24, step: 1, value: 12, live: true, when: { mode: "cache" } },
    { name: "shared", label: "Shared prompt prefix", type: "select", value: "off", when: { mode: "cache", cache: "on" }, options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
    { name: "qpos", label: "Query position", type: "range", min: 0, max: 20, step: 1, value: 5, live: true, when: { mode: "rope" } },
    { name: "kpos", label: "Key position", type: "range", min: 0, max: 20, step: 1, value: 3, live: true, when: { mode: "rope" } },
  ],
  actions: [
    { id: "run", label: "Run", when: { mode: "cache" } },
    { id: "shift", label: "Shift both by 1", when: { mode: "rope" } },
  ],
  setup(params) {
    return { state: null, frames: params.mode === "rope" ? ropeFrames(params) : cacheFrames(params) };
  },
  act(id, state, params) {
    if (id !== "shift") return null;
    const top = 20;
    let m = Number(params.qpos) + 1;
    let p = Number(params.kpos) + 1;
    if (Math.max(m, p) > top) {
      const back = Math.min(m, p);
      m -= back;
      p -= back;
    }
    const f = ropeFrames({ ...params, qpos: m, kpos: p });
    f.set = { qpos: m, kpos: p };
    return f;
  },
};
