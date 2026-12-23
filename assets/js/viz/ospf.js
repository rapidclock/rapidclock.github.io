// Link-state routing: every router describes its own cables, the description
// is passed on to everybody, and each router then works out the shortest
// paths for itself (Dijkstra). Break a cable and watch it happen again.
import { Recorder } from "./engine.js";

const W = 760;
const H = 400;
const AT = { r1: [90, 110], r2: [270, 45], r3: [270, 180], r4: [470, 45], r5: [470, 180] };
const LINKS = [["r1", "r2", 10], ["r1", "r3", 5], ["r2", "r4", 10], ["r3", "r5", 20], ["r4", "r5", 5], ["r2", "r3", 3]];
const id = (a, b) => `${a}-${b}`;

const alive = (s) => LINKS.filter(([a, b]) => id(a, b) !== s.down);
const near = (s, r) => alive(s).filter((l) => l[0] === r || l[1] === r).map(([a, b, c]) => [a === r ? b : a, c]);

function draw(s, v) {
  const out = [];
  for (const [a, b, c] of LINKS) {
    const [x1, y1] = AT[a];
    const [x2, y2] = AT[b];
    const dead = id(a, b) === s.down;
    const f = x1 === x2 ? 0.33 : 0.13;
    const st = dead ? "warn" : v.tree.has(id(a, b)) ? "done" : v.lit.has(id(a, b)) ? "active" : undefined;
    out.push({ k: "edge", id: `e${id(a, b)}`, x1: x1 + (x2 - x1) * f, y1: y1 + (y2 - y1) * f, x2: x1 + (x2 - x1) * 0.87, y2: y1 + (y2 - y1) * (x1 === x2 ? 0.81 : 0.87), state: st, dashed: dead, label: dead ? "broken" : String(c) });
  }
  for (const [r, [x, y]] of Object.entries(AT)) {
    const d = v.dist[r];
    out.push({ k: "node", id: r, shape: "circle", x, y, r: 23, label: r, sub: d === undefined ? undefined : d === Infinity ? "?" : `cost ${d}`, state: v.at === r ? "active" : v.fixed.has(r) ? "done" : v.knows.has(r) ? "path" : undefined });
  }
  out.push({ k: "text", id: "tt", x: 560, y: 24, text: v.title, anchor: "start", size: 13, variant: "title" });
  v.rows.forEach(([t, st], i) => out.push({ k: "text", id: `tr${i}`, x: 560, y: 48 + i * 21, text: t, anchor: "start", size: 12.5, variant: "mono", state: st }));
  out.push({ k: "text", id: "bt", x: 16, y: 262, text: v.lower, anchor: "start", size: 13, variant: "title" });
  v.lines.forEach(([t, st], i) => out.push({ k: "text", id: `bl${i}`, x: 16 + (i % 2) * 380, y: 288 + Math.floor(i / 2) * 22, text: t, anchor: "start", size: 13, variant: "mono", state: st }));
  return out;
}

function describe(s, r) {
  return `${r}: ${near(s, r).map(([n, c]) => `${n} ${c}`).join(", ") || "alone"}`;
}

function flood(s, rec, v, from, text) {
  v.knows = new Set([from]);
  v.lit = new Set();
  v.at = from;
  rec.snap(text);
  v.at = null;
  let edge = [from];
  let round = 0;
  while (edge.length) {
    const next = [];
    v.lit = new Set();
    for (const r of edge) for (const [n] of near(s, r)) {
      if (v.knows.has(n)) continue;
      v.lit.add(LINKS.map(([a, b]) => id(a, b)).find((k) => k === id(r, n) || k === id(n, r)));
      if (!next.includes(n)) next.push(n);
    }
    if (!next.length) break;
    next.forEach((n) => v.knows.add(n));
    round++;
    rec.snap(round === 1 ? "Its neighbours note it down and pass it on to theirs. Whoever has seen it already does nothing. That is what stops it from going round for ever." : "And so on, until everyone has it.");
    edge = next;
  }
  v.lit = new Set();
}

function dijkstra(s, rec, v, root) {
  v.knows = new Set();
  v.title = `${root} works it out`;
  v.dist = Object.fromEntries(Object.keys(AT).map((r) => [r, r === root ? 0 : Infinity]));
  const prev = {};
  v.fixed = new Set();
  v.tree = new Set();
  const rows = () => { v.rows = Object.entries(v.dist).map(([r, d]) => [`${r}  ${d === Infinity ? "unknown" : `cost ${d}${prev[r] ? `, from ${prev[r]}` : ""}`}`, v.fixed.has(r) ? "done" : r === v.at ? "active" : undefined]); };
  rows();
  rec.snap(`Everyone now has the same map. ${root} calculates its own best paths. It starts with what it knows for sure: the cost to itself is 0.`);
  while (true) {
    const open = Object.keys(AT).filter((r) => !v.fixed.has(r) && v.dist[r] < Infinity);
    if (!open.length) break;
    const r = open.reduce((a, b) => (v.dist[b] < v.dist[a] ? b : a));
    v.fixed.add(r);
    v.at = r;
    if (prev[r]) v.tree.add(LINKS.map(([a, b]) => id(a, b)).find((k) => k === id(r, prev[r]) || k === id(prev[r], r)));
    const better = [];
    for (const [n, c] of near(s, r)) if (!v.fixed.has(n) && v.dist[r] + c < v.dist[n]) { better.push(`${n} for ${v.dist[r]} + ${c} = ${v.dist[r] + c}${v.dist[n] < Infinity ? `, better than ${v.dist[n]}` : ""}`); v.dist[n] = v.dist[r] + c; prev[n] = r; }
    rows();
    rec.snap(`${r === root ? "Start here" : `The cheapest that is left is ${r}, at ${v.dist[r]}. Nothing can undercut that, so it is final`}. ${better.length ? `From here it reaches ${better.join("; ")}.` : "From here nothing gets cheaper."}`);
  }
  v.at = null;
  const hop = (r) => { while (prev[r] && prev[r] !== root) r = prev[r]; return r; };
  v.lower = `${root}'s routing table`;
  v.lines = Object.keys(AT).filter((r) => r !== root).map((r) => [v.dist[r] === Infinity ? `${r}: unreachable` : `${r}: next hop ${hop(r)}, cost ${v.dist[r]}`, v.dist[r] === Infinity ? "warn" : undefined]);
  rows();
  rec.snap(`Of the whole calculation, ${root} keeps only the first step to each destination. The green cables are its tree of shortest paths.`);
}

const blank = () => ({ at: null, lit: new Set(), knows: new Set(), fixed: new Set(), tree: new Set(), dist: {}, title: "", rows: [], lower: "", lines: [] });

export default {
  title: "Every router draws the map",
  size: [W, H - 50],
  layout: "wide",
  legend: [["active", "at work"], ["path", "has the news"], ["done", "final, or on a best path"], ["warn", "broken"]],
  fields: [
    { name: "root", label: "Calculate for", type: "select", value: "r1", options: Object.keys(AT).map((v) => ({ value: v, label: v })) },
    { name: "cut", label: "Cable", type: "select", value: "r2-r4", keep: true, options: LINKS.map(([a, b]) => ({ value: id(a, b), label: `${a} to ${b}` })) },
  ],
  actions: [{ id: "run", label: "Start", primary: true }, { id: "cut", label: "Break this cable" }],
  setup(p) {
    const s = { down: null };
    const v = blank();
    const rec = new Recorder(() => draw(s, v));
    v.lower = "What each router says about itself";
    v.lines = Object.keys(AT).map((r) => [describe(s, r)]);
    rec.snap("Five routers. The number on a cable is its cost, usually lower for faster ones. At first, each router knows only its own cables.");
    flood(s, rec, v, "r4", "r4 writes down its neighbours and the costs, and sends this note to all its neighbours.");
    v.knows = new Set(Object.keys(AT));
    rec.snap("Everyone does the same. Now all five have all five notes, and together they are the complete map.");
    dijkstra(s, rec, v, p.root);
    return { state: s, frames: rec.frames };
  },
  act(_, s, p) {
    s.down = p.cut;
    const [a, b] = p.cut.split("-");
    const v = blank();
    const rec = new Recorder(() => draw(s, v));
    v.lower = "New notes";
    v.lines = [[describe(s, a), "active"], [describe(s, b), "active"]];
    rec.snap(`The cable between ${a} and ${b} is cut. Both notice at once if the link goes dark, and otherwise after some missed hellos.`);
    flood(s, rec, v, a, `${a} sends out a new note with a higher number, so that everyone knows it replaces the old one. ${b} does the same.`);
    dijkstra(s, rec, v, p.root);
    return rec.frames;
  },
};
