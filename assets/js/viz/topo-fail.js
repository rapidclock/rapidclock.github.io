// Shapes of networks. Click a box or a cable to break it, and see who can
// still reach whom.
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 330;

const row = (names, y, x1 = 90, x2 = 670) => Object.fromEntries(names.map((n, i) => [n, [names.length === 1 ? (x1 + x2) / 2 : x1 + ((x2 - x1) * i) / (names.length - 1), y]]));
const all = (as, bs) => as.flatMap((a) => bs.map((b) => [a, b]));
const PCS = ["a", "b", "c", "d", "e", "f"];
const circle = (names, cx, cy, rx, ry) => Object.fromEntries(names.map((n, i) => [n, [cx + rx * Math.sin((2 * Math.PI * i) / names.length), cy - ry * Math.cos((2 * Math.PI * i) / names.length)]]));

const SHAPES = {
  star: {
    label: "Star", at: { ...circle(PCS, 380, 165, 250, 120), switch: [380, 165] }, links: PCS.map((p) => ["switch", p]),
    say: "A star. Everybody has one cable to the middle.",
    note: "Cheap and easy to understand. A cable costs one person, and the middle costs everybody.",
  },
  ring: {
    label: "Ring", at: circle(PCS, 380, 165, 250, 120), links: PCS.map((p, i) => [p, PCS[(i + 1) % 6]]),
    say: "A ring. Everybody has two neighbours.",
    note: "One failure is always survived: there is the other way round. The second one cuts the ring into pieces.",
  },
  tree: {
    label: "Tree", at: { internet: [380, 34], core: [380, 106], ...row(["s1", "s2", "s3"], 188, 160, 600), ...row(PCS, 284, 100, 660) },
    links: [["internet", "core"], ["core", "s1"], ["core", "s2"], ["core", "s3"], ["s1", "a"], ["s1", "b"], ["s2", "c"], ["s2", "d"], ["s3", "e"], ["s3", "f"]],
    say: "A tree: a star of stars. This is how most small offices are built.",
    note: "The closer to the top, the more people depend on it.",
  },
  double: {
    label: "Tree with everything twice", at: { "isp 1": [250, 34], "isp 2": [510, 34], "core 1": [250, 106], "core 2": [510, 106], ...row(["s1", "s2", "s3"], 196, 160, 600), ...row(PCS, 288, 100, 660) },
    links: [["isp 1", "core 1"], ["isp 2", "core 2"], ["core 1", "core 2"], ...all(["core 1", "core 2"], ["s1", "s2", "s3"]), ["s1", "a"], ["s1", "b"], ["s2", "c"], ["s2", "d"], ["s3", "e"], ["s3", "f"]],
    say: "The same tree, but the upper part exists twice.",
    note: "One failure at the top is no longer noticed. Below, each switch still stands alone.",
  },
  spine: {
    label: "Leaf and spine", at: { ...row(["spine 1", "spine 2", "spine 3"], 60, 180, 580), ...row(["leaf 1", "leaf 2", "leaf 3", "leaf 4"], 180, 110, 650), ...row(["a", "b", "c", "d"], 284, 110, 650) },
    links: [...all(["leaf 1", "leaf 2", "leaf 3", "leaf 4"], ["spine 1", "spine 2", "spine 3"]), ["leaf 1", "a"], ["leaf 2", "b"], ["leaf 3", "c"], ["leaf 4", "d"]],
    say: "Leaf and spine, the shape of data centres. Every leaf switch has a cable to every spine switch. a to d are racks full of servers.",
    note: "From rack to rack it is always the same distance. A broken spine costs a third of the speed and nothing else.",
  },
  hub: {
    label: "Head office and branches", at: { "head office": [380, 165], ...circle(["north", "east", "south", "west"], 380, 165, 260, 120) }, links: ["north", "east", "south", "west"].map((b) => ["head office", b]),
    say: "Four branches, each with a tunnel to the head office. It is a star again, only with 500 km long cables.",
    note: "Traffic from north to east makes the detour through the head office, and shares its fate.",
  },
};

const key = (a, b) => `${a}|${b}`;

function groups(S, broken) {
  const left = Object.keys(S.at).filter((n) => !broken.has(n));
  const next = Object.fromEntries(left.map((n) => [n, []]));
  for (const [a, b] of S.links) if (next[a] && next[b] && !broken.has(key(a, b))) { next[a].push(b); next[b].push(a); }
  const seen = new Set();
  const out = [];
  for (const n of left) {
    if (seen.has(n)) continue;
    const g = [n];
    seen.add(n);
    for (let i = 0; i < g.length; i++) for (const m of next[g[i]]) if (!seen.has(m)) { seen.add(m); g.push(m); }
    out.push(g);
  }
  return out.sort((p, q) => q.length - p.length);
}

const ends = (S) => Object.keys(S.at).filter((n) => /^[a-f]$/.test(n) || ["north", "east", "south", "west"].includes(n));
const pairs = (S, broken) => {
  const e = ends(S);
  return groups(S, broken).reduce((sum, g) => { const n = g.filter((x) => e.includes(x)).length; return sum + (n * (n - 1)) / 2; }, 0);
};

// how many of them still have a way to the internet or to a provider (null: this shape has no such way)
const outside = (S, broken) => {
  const doors = Object.keys(S.at).filter((n) => /^(internet|isp)/.test(n));
  return doors.length ? groups(S, broken).filter((g) => g.some((n) => doors.includes(n))).flat().filter((n) => ends(S).includes(n)).length : null;
};

function draw(S, broken) {
  const gs = groups(S, broken);
  // the largest island first; whoever is alone stays grey
  const colour = {};
  gs.forEach((g, i) => { for (const n of g) colour[n] = i === 0 ? "done" : g.length > 1 ? (i === 1 ? "compare" : "path") : "muted"; });
  const out = [];
  for (const [a, b] of S.links) {
    const [x1, y1] = S.at[a];
    const [x2, y2] = S.at[b];
    const cut = broken.has(key(a, b));
    const dead = cut || broken.has(a) || broken.has(b);
    out.push({ k: "edge", id: `l-${key(a, b)}`, x1, y1, x2, y2, state: dead ? "muted" : colour[a], dashed: dead });
    if (cut) out.push({ k: "text", id: `x-${key(a, b)}`, x: (x1 + x2) / 2, y: (y1 + y2) / 2, text: "✕", size: 18, state: "warn" });
  }
  for (const [n, [x, y]] of Object.entries(S.at)) {
    const small = /^[a-f]$/.test(n);
    out.push({ k: "node", id: `n-${n}`, shape: small ? "circle" : "rect", x, y, r: 16, w: Math.max(54, n.length * 8 + 18), h: 32, label: broken.has(n) ? "✕" : n, state: broken.has(n) ? "warn" : colour[n] });
  }
  return out;
}

const shown = (id) => id.replace("|", " to ");

function frame(S, broken, say) {
  const rec = new Recorder(() => draw(S, broken));
  const total = pairs(S, new Set());
  const now = pairs(S, broken);
  const out = outside(S, broken);
  rec.snap(say, { panels: [
    { label: "Broken", value: broken.size ? [...broken].map(shown).join(", ") : "nothing" },
    { label: "Pairs that can still talk", value: `${now} of ${total}`, state: now === total ? "done" : "warn" },
    ...(out === null ? [] : [{ label: "Still get out to the internet", value: `${out} of ${ends(S).length}`, state: out === ends(S).length ? "done" : "warn" }]),
    { label: "Cables", value: S.links.length },
  ] });
  return rec.frames;
}

function verdict(S, broken, what) {
  const total = pairs(S, new Set());
  const now = pairs(S, broken);
  const all = now === total ? "Everybody can still reach everybody." : now === 0 ? "Nobody reaches anybody any more." : `${total - now} of the ${total} pairs are cut off from each other.`;
  const out = outside(S, broken);
  const n = ends(S).length;
  const way = out === null ? "" : out === n ? " All of them still get out to the internet." : out === 0 ? " Nobody gets out to the internet any more." : ` ${n - out} of the ${n} no longer get out to the internet.`;
  return `${what} ${all}${way}`;
}

const near = (S, x, y) => {
  let best = null;
  for (const [n, [nx, ny]] of Object.entries(S.at)) {
    const w = /^[a-f]$/.test(n) ? 20 : Math.max(54, n.length * 8 + 18) / 2 + 3;
    if (Math.abs(x - nx) <= w && Math.abs(y - ny) <= 20) return n;
  }
  for (const [a, b] of S.links) {
    const [[x1, y1], [x2, y2]] = [S.at[a], S.at[b]];
    const t = Math.max(0, Math.min(1, ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / ((x2 - x1) ** 2 + (y2 - y1) ** 2)));
    const d = Math.hypot(x - x1 - t * (x2 - x1), y - y1 - t * (y2 - y1));
    if (d < 14 && (!best || d < best[1])) best = [key(a, b), d];
  }
  return best && best[0];
};

export default {
  title: "What if this breaks?",
  size: [W, H],
  layout: "wide",
  clickable: true,
  legend: [["done", "still together"], ["compare", "another island"], ["path", "one more"], ["warn", "broken"], ["muted", "alone"]],
  fields: [{ name: "shape", label: "Shape", type: "select", value: "star", options: Object.entries(SHAPES).map(([value, s]) => ({ value, label: s.label })) }],
  actions: [
    { id: "worst", label: "Break the worst part", primary: true },
    { id: "random", label: "Break something" },
    { id: "repair", label: "Repair everything" },
  ],
  setup(p) {
    const S = SHAPES[p.shape] || SHAPES.star;
    const state = { S, broken: new Set() };
    return { state, frames: frame(S, state.broken, `${S.say} Click a box or a cable to break it.`) };
  },
  act(id, state, params, opts = {}) {
    const { S, broken } = state;
    if (id === "repair") {
      broken.clear();
      return frame(S, broken, `Everything works again. ${S.note}`);
    }
    if (id === "click") {
      const hit = near(S, opts.x, opts.y);
      if (!hit) throw inputError("Click a box or a cable.");
      if (broken.has(hit)) broken.delete(hit);
      else broken.add(hit);
      return frame(S, broken, verdict(S, broken, `${shown(hit)}: ${broken.has(hit) ? "broken" : "repaired"}.`));
    }
    const parts = [...Object.keys(S.at).filter((n) => !ends(S).includes(n)), ...S.links.map(([a, b]) => key(a, b))].filter((x) => !broken.has(x));
    if (!parts.length) throw inputError("There is nothing left to break. Repair everything first.");
    let pick = parts[Math.floor(Math.random() * parts.length)];
    if (id === "worst") pick = parts.map((x) => [pairs(S, new Set([...broken, x])), x]).sort((a, b) => a[0] - b[0])[0][1];
    broken.add(pick);
    return frame(S, broken, verdict(S, broken, `${shown(pick)}: broken.${id === "worst" ? " No other single part would have done more harm." : ""}`));
  },
};
