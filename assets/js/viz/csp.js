// Constraint satisfaction by backtracking: colour the map of Australia or
// place queens on a board. Forward checking strikes values out of
// neighbours' domains; MRV picks the variable with the fewest values left.
import { Recorder } from "./engine.js";

const REGIONS = {
  WA: { x: 110, y: 170, n: ["NT", "SA"] },
  NT: { x: 250, y: 90, n: ["WA", "SA", "Q"] },
  SA: { x: 270, y: 210, n: ["WA", "NT", "Q", "NSW", "V"] },
  Q: { x: 400, y: 100, n: ["NT", "SA", "NSW"] },
  NSW: { x: 430, y: 210, n: ["Q", "SA", "V"] },
  V: { x: 380, y: 290, n: ["SA", "NSW"] },
  T: { x: 500, y: 340, n: [] },
};
const COLOURS = ["red", "green", "blue"];
const COLOUR_STATE = { red: "compare", green: "done", blue: "path" };
const MAX_FRAMES = 420;

// The generic solver. vars, domains, conflict(a, va, b, vb). It calls
// `see(event)` at every step so the visual can record it.
function solve(vars, domains, neighbours, conflict, strategy, see) {
  const assign = {};
  const dom = Object.fromEntries(vars.map((v) => [v, domains[v].slice()]));
  const stats = { tried: 0, backtracks: 0 };
  const pick = () => {
    const open = vars.filter((v) => !(v in assign));
    if (strategy !== "mrv") return open[0];
    return open.reduce((best, v) => (dom[v].length < dom[best].length ? v : best), open[0]);
  };
  const rec = (depth) => {
    if (Object.keys(assign).length === vars.length) return true;
    const v = pick();
    see({ type: "choose", v, assign, dom, stats });
    for (const val of dom[v].slice()) {
      if (Object.entries(assign).some(([u, uv]) => neighbours(v).includes(u) && conflict(v, val, u, uv))) {
        stats.tried += 1;
        see({ type: "clash", v, val, assign, dom, stats });
        continue;
      }
      stats.tried += 1;
      assign[v] = val;
      const removed = [];
      let wiped = null;
      if (strategy !== "plain") {
        for (const u of neighbours(v)) {
          if (u in assign) continue;
          for (const uv of dom[u].slice()) {
            if (conflict(v, val, u, uv)) {
              dom[u].splice(dom[u].indexOf(uv), 1);
              removed.push([u, uv]);
            }
          }
          if (!dom[u].length && !wiped) wiped = u;
        }
      }
      see({ type: "assign", v, val, assign, dom, stats, removed, wiped });
      if (!wiped && rec(depth + 1)) return true;
      for (const [u, uv] of removed) dom[u].push(uv);
      for (const u of neighbours(v)) dom[u].sort((a, b) => domains[u].indexOf(a) - domains[u].indexOf(b));
      delete assign[v];
      stats.backtracks += 1;
      see({ type: "undo", v, val, assign, dom, stats, wiped });
    }
    return false;
  };
  const ok = rec(0);
  see({ type: ok ? "done" : "fail", assign, dom, stats });
  return { ok, stats };
}

function snapshot(e) {
  return { ...e, assign: { ...e.assign }, dom: Object.fromEntries(Object.entries(e.dom).map(([k, v]) => [k, v.slice()])), stats: { ...e.stats } };
}

function mapFrames(params) {
  const k = Number(params.colours) || 3;
  const order = params.order === "tasmania" ? ["T", "WA", "NT", "SA", "Q", "NSW", "V"] : ["WA", "NT", "SA", "Q", "NSW", "V", "T"];
  const domains = Object.fromEntries(order.map((v) => [v, COLOURS.slice(0, k)]));
  const events = [];
  solve(order, domains, (v) => REGIONS[v].n, (a, va, b, vb) => va === vb, params.strategy, (e) => events.push(snapshot(e)));
  const draw = (e) => {
    const scene = [];
    for (const [v, r] of Object.entries(REGIONS)) for (const u of r.n) if (v < u) scene.push({ k: "edge", id: `e-${v}-${u}`, x1: r.x, y1: r.y, x2: REGIONS[u].x, y2: REGIONS[u].y, state: e.type === "clash" && ((e.v === v && e.assign[u] === e.val) || (e.v === u && e.assign[v] === e.val)) ? "warn" : "muted" });
    for (const [v, r] of Object.entries(REGIONS)) {
      const val = e.assign[v];
      let state = val ? COLOUR_STATE[val] : undefined;
      if (e.v === v && (e.type === "choose" || e.type === "clash")) state = "active";
      if (e.wiped === v) state = "warn";
      scene.push({ k: "node", id: `n-${v}`, x: r.x, y: r.y, r: 24, label: v, sub: val || "", state });
      COLOURS.slice(0, k).forEach((c, i) => {
        const has = e.dom[v].includes(c);
        const struck = e.removed && e.removed.some(([u, uv]) => u === v && uv === c);
        scene.push({ k: "node", id: `chip-${v}-${c}`, shape: "rect", x: r.x - 22 + i * 22, y: r.y + 50, w: 18, h: 16, label: c[0].toUpperCase(), state: struck ? "warn" : has ? COLOUR_STATE[c] : "ghost" });
      });
    }
    return scene;
  };
  return { events, draw, names: (v) => v, valName: (v) => v };
}

function queensFrames(params) {
  const n = Number(params.n) || 6;
  const vars = Array.from({ length: n }, (_, i) => `c${i}`);
  const domains = Object.fromEntries(vars.map((v) => [v, Array.from({ length: n }, (_, r) => r)]));
  const col = (v) => Number(v.slice(1));
  const conflict = (a, ra, b, rb) => ra === rb || Math.abs(ra - rb) === Math.abs(col(a) - col(b));
  const events = [];
  solve(vars, domains, (v) => vars.filter((u) => u !== v), conflict, params.strategy, (e) => events.push(snapshot(e)));
  const size = Math.min(40, Math.floor(330 / n));
  const ox = 40;
  const oy = 20;
  const draw = (e) => {
    const scene = [];
    const queens = Object.entries(e.assign).map(([v, r]) => [col(v), r]);
    for (let c = 0; c < n; c++) {
      for (let r = 0; r < n; r++) {
        const isQ = e.assign[`c${c}`] === r;
        const attacked = !isQ && queens.some(([qc, qr]) => qc !== c && (qr === r || Math.abs(qr - r) === Math.abs(qc - c)));
        let state = isQ ? "done" : attacked ? "muted" : undefined;
        if (e.v === `c${c}` && e.val === r && e.type === "clash") state = "warn";
        if (isQ && e.v === `c${c}` && e.type === "assign") state = "active";
        scene.push({ k: "node", id: `sq-${c}-${r}`, shape: "rect", x: ox + c * size + size / 2, y: oy + r * size + size / 2, w: size - 2, h: size - 2, label: isQ ? "Q" : "", state });
      }
      if (params.strategy !== "plain") {
        const left = e.dom[`c${c}`].length;
        const st = `c${c}` in e.assign ? "done" : left === 0 ? "warn" : undefined;
        scene.push({ k: "text", id: `free-${c}`, x: ox + c * size + size / 2, y: oy + n * size + 16, text: String(left), size: 13, variant: "mono", state: st });
      }
    }
    if (params.strategy !== "plain") scene.push({ k: "text", id: "free-l", x: ox + n * size + 12, y: oy + n * size + 16, text: "rows still free per column", anchor: "start", size: 12, variant: "muted" });
    return scene;
  };
  return { events, draw, names: (v) => `column ${col(v)}`, valName: (r) => `row ${r}` };
}

export default {
  title: "Constraint satisfaction",
  size: [560, 380],
  layout: "wide",
  legend: [["active", "being decided"], ["warn", "conflict or empty domain"], ["ghost", "value struck out"], ["done", "placed"]],
  code: ["pick an unassigned variable", "for each value in its domain:", "  if it conflicts: skip", "  assign it", "  forward check neighbours", "  if no domain is empty:", "    recurse; if solved, stop", "  undo (backtrack)"],
  fields: [
    { name: "scenario", label: "Problem", type: "select", value: "map", options: [{ value: "map", label: "Colour the map" }, { value: "queens", label: "Queens" }] },
    { name: "strategy", label: "Strategy", type: "select", value: "fc", options: [{ value: "plain", label: "Plain backtracking" }, { value: "fc", label: "+ Forward checking" }, { value: "mrv", label: "+ MRV ordering" }] },
    { name: "colours", label: "Colours", type: "select", value: "3", when: { scenario: "map" }, options: [{ value: "3", label: "3" }, { value: "2", label: "2" }] },
    { name: "order", label: "Start at", type: "select", value: "wa", when: { scenario: "map" }, options: [{ value: "wa", label: "Western Australia" }, { value: "tasmania", label: "Tasmania" }] },
    { name: "n", label: "Board", type: "select", value: "6", when: { scenario: "queens" }, options: [{ value: "6", label: "6 × 6" }, { value: "8", label: "8 × 8" }] },
  ],
  setup(params) {
    const S = params.scenario === "queens" ? queensFrames(params) : mapFrames(params);
    let shown = S.events;
    if (shown.length > MAX_FRAMES) {
      const every = Math.ceil(shown.length / MAX_FRAMES);
      shown = shown.filter((e, i) => i % every === 0 || i === shown.length - 1);
    }
    const rec = new Recorder(S.draw);
    const panels = (e) => [
      { label: "values tried", value: e.stats.tried },
      { label: "backtracks", value: e.stats.backtracks },
    ];
    const line = { choose: 1, clash: 3, assign: 5, undo: 8, done: 7, fail: 8 };
    shown.forEach((e) => {
      let cap;
      const who = e.v ? S.names(e.v) : "";
      if (e.type === "choose") cap = `Choose ${who}${params.strategy === "mrv" ? `: it has the fewest values left (${e.dom[e.v].length})` : ", the next in order"}.`;
      else if (e.type === "clash") cap = `${S.valName(e.val)} for ${who} clashes with a neighbour already decided, so skip it.`;
      else if (e.type === "assign") cap = e.wiped ? `Try ${S.valName(e.val)} for ${who}. Forward checking empties ${S.names(e.wiped)}'s domain, so this cannot work: give it up now instead of discovering it later.` : `Try ${S.valName(e.val)} for ${who}.${e.removed && e.removed.length ? ` Forward checking strikes ${e.removed.length} value${e.removed.length > 1 ? "s" : ""} from the neighbours' domains.` : ""}`;
      else if (e.type === "undo") cap = `Nothing below worked, so undo ${S.valName(e.val)} for ${who} and try its next value. That is a backtrack.`;
      else if (e.type === "done") cap = `Solved after trying ${e.stats.tried} values with ${e.stats.backtracks} backtracks.`;
      else cap = `Every option has been tried: there is no solution. Backtracking has proved it, after ${e.stats.tried} values.`;
      rec.snap(cap, { ...e, line: line[e.type], panels: panels(e) });
    });
    return { state: null, frames: rec.frames };
  },
};
