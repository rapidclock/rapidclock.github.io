// The drawings of the home page: one small scene per track, each a real
// example worked out in code (a real heap insert, a real breadth-first search,
// a real forward pass), not a recorded film.
//
// A scene is a function of the time t in seconds and the size of the picture
// (W, H, and u, the scale of small things such as dots and labels). It returns
//   nodes  exactly SHAPES shapes { x, y, w, h, r, state }, and optionally
//          text, solid (filled with the full colour), alpha, mix (how much of
//          the state's colour), glow, and z (drawn above the others)
//   edges  lines { a, b }, optionally with lw, alpha, dash, and a coloured line
//          laid over them: over (a state), p (how much of it, 0 to 1), w, oa
//   dots   small messages on their way { x, y, state }
//   under  draws behind the shapes, extra in front of them (see pen in home.js)
// Every scene has the same number of shapes, so that home.js can move the
// shapes of one drawing into the next. States are the site's visual colours.

export const SHAPES = 31;

const clamp = (v) => Math.max(0, Math.min(1, v));
const ease = (v) => {
  const x = clamp(v);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};
// How far the step from time a to time b has come, 0 to 1, with a soft start and end.
const during = (t, a, b) => ease((t - a) / (b - a));
const mix = (a, b, t) => a + (b - a) * t;
const between = (p, q, t) => ({ x: mix(p.x, q.x, t), y: mix(p.y, q.y, t) });

// Random numbers that come out the same on every visit.
function seeded(seed) {
  let s = seed;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

/* Data Structures: a min-heap takes in a 3. ---------------------------- */

const HEAP = [2, 5, 4, 9, 7, 11, 8, 14, 10, 12, 13, 15, 16, 17, 3];

function heap(t, W, H, u) {
  const margin = W * 0.03;
  const inner = W - 2 * margin;
  const R = Math.min(17 * u, inner / 16 - 3);
  const cell = Math.min(34 * u, inner / 15);
  const arrayY = H * 0.89;
  const inTree = (i) => {
    const level = Math.floor(Math.log2(i + 1));
    const width = 1 << level;
    return { x: margin + (inner * (i + 1 - width + 0.5)) / width, y: H * 0.13 + level * H * 0.185 };
  };
  const inArray = (i) => ({ x: W / 2 + (i - 7) * cell, y: arrayY });

  // The 3 starts in slot 14, swaps with its parent in slot 6, then with slot 2.
  const first = during(t, 0.9, 1.5);
  const second = during(t, 2.1, 2.7);
  const where = (i, slot) => {
    if (i === 14) return second > 0 ? between(slot(6), slot(2), second) : between(slot(14), slot(6), first);
    if (i === 6) return between(slot(6), slot(14), first);
    if (i === 2) return between(slot(2), slot(6), second);
    return slot(i);
  };
  const state = (i) => {
    if (i === 14) return t < 0.4 ? "new" : t < 3.2 ? "active" : "done";
    const compared = (i === 6 && t > 0.4 && t < 1.5) || (i === 2 && t > 1.6 && t < 2.7) || (i === 0 && t > 2.8 && t < 3.2);
    return compared ? "compare" : "idle";
  };

  const nodes = [];
  const edges = [];
  HEAP.forEach((text, i) => nodes.push({ ...where(i, inTree), w: 2 * R, h: 2 * R, r: R, state: state(i), text, z: i === 14 ? 1 : 0 }));
  HEAP.forEach((text, i) => nodes.push({ ...where(i, inArray), w: cell - 4, h: cell - 4, r: 5 * u, state: state(i), text, z: i === 14 ? 1 : 0 }));
  nodes.push({ ...inTree(0), w: 4, h: 4, r: 2, state: "idle", alpha: 0 });
  for (let i = 1; i < HEAP.length; i++) edges.push({ a: inTree((i - 1) >> 1), b: inTree(i) });
  return {
    nodes,
    edges,
    extra: (pen, alpha) => pen.label("the same heap, stored as an array", W / 2, arrayY - cell / 2 - 13 * u, 12, alpha),
  };
}

/* Algorithms: breadth-first search from A to B. ------------------------ */

const MESH = (() => {
  const random = seeded(11);
  const points = [];
  [6, 7, 6, 7, 5].forEach((n, y) => {
    for (let i = 0; i < n; i++) points.push([i + (7 - n) / 2 + (random() - 0.5) * 0.34, y + (random() - 0.5) * 0.3]);
  });
  const near = [];
  for (let i = 0; i < points.length; i++) {
    for (let j = i + 1; j < points.length; j++) {
      if (Math.hypot(points[i][0] - points[j][0], points[i][1] - points[j][1]) < 1.42) near.push([i, j]);
    }
  }
  const neighbours = points.map(() => []);
  const edges = near.filter(() => random() > 0.38);
  const join = ([i, j]) => {
    neighbours[i].push(j);
    neighbours[j].push(i);
  };
  edges.forEach(join);
  // No dead ends: a point with one line or none gets up to two more.
  points.forEach((_, i) => {
    if (neighbours[i].length >= 2) return;
    for (const e of near.filter((n) => n.includes(i)).slice(0, 2)) {
      if (neighbours[e[0]].includes(e[1])) continue;
      edges.push(e);
      join(e);
    }
  });

  const source = 6;
  const target = 25;
  const distance = points.map(() => Infinity);
  const parent = points.map(() => -1);
  const queue = [source];
  distance[source] = 0;
  while (queue.length) {
    const v = queue.shift();
    for (const w of neighbours[v]) {
      if (distance[w] !== Infinity) continue;
      distance[w] = distance[v] + 1;
      parent[w] = v;
      queue.push(w);
    }
  }
  const path = [];
  for (let v = target; v >= 0; v = parent[v]) path.unshift(v);
  return { points, edges, distance, parent, path, source, target };
})();
const WAVE = 0.3; // seconds for one step of the search
const HOP = 0.08; // seconds from one line of the finished path to the next

function search(t, W, H, u) {
  const { points, edges: lines, distance, parent, path, source, target } = MESH;
  const last = distance[target];
  const level = (t - 0.4) / WAVE;
  const found = 0.4 + last * WAVE + 0.5;
  const P = points.map(([x, y]) => ({ x: W * (0.07 + (0.86 * x) / 6), y: H * (0.13 + (0.74 * y) / 4) }));

  const nodes = P.map((point, i) => {
    const r = (i === source || i === target ? 15 : 10) * u;
    const step = path.indexOf(i);
    let state = "idle";
    if (distance[i] <= last && level >= distance[i]) state = level < distance[i] + 1 && t < found ? "active" : "done";
    if (step >= 0 && t > found + step * HOP) state = "path";
    return { ...point, w: 2 * r, h: 2 * r, r, state, text: i === source ? "A" : i === target ? "B" : null };
  });
  const edges = lines.map(([i, j]) => {
    const [from, to] = parent[i] === j ? [j, i] : [i, j];
    const line = { a: P[from], b: P[to] };
    if (parent[to] !== from || distance[to] > last) return line;
    const step = path.indexOf(from);
    const start = found + step * HOP;
    if (step >= 0 && path[step + 1] === to && t > start) return { ...line, over: "path", p: during(t, start, start + 0.2), w: 4 };
    return { ...line, over: "done", p: clamp(level - distance[from]), w: 2 };
  });
  return { nodes, edges };
}

/* Computer Networking: a request crosses the internet. ----------------- */

// r: router, s: switch, h: a computer, v: a server.
const SIZES = { r: [22, 22, 11], s: [18, 18, 5], h: [22, 15, 4], v: [30, 15, 3] };
const PLACES = [
  ["r", 0.31, 0.5], ["r", 0.41, 0.33], ["r", 0.41, 0.67], ["r", 0.52, 0.5], ["r", 0.63, 0.33], ["r", 0.63, 0.67], ["r", 0.73, 0.5],
  ["s", 0.2, 0.5],
  ...Array.from({ length: 7 }, (_, i) => ["h", 0.055, 0.09 + 0.1367 * i]),
  ["s", 0.84, 0.5],
  ...Array.from({ length: 6 }, (_, i) => ["v", 0.945, 0.11 + 0.156 * i]),
  ["s", 0.52, 0.2], ["h", 0.43, 0.07], ["h", 0.52, 0.07], ["h", 0.61, 0.07],
  ["s", 0.52, 0.8], ["h", 0.43, 0.93], ["h", 0.52, 0.93], ["h", 0.61, 0.93],
];
const CABLES = [
  [0, 1], [0, 2], [1, 3], [2, 3], [3, 4], [3, 5], [4, 6], [5, 6], [1, 4], [2, 5],
  [0, 7], [6, 15], [1, 22], [4, 22], [2, 26], [5, 26],
  ...[8, 9, 10, 11, 12, 13, 14].map((i) => [7, i]),
  ...[16, 17, 18, 19, 20, 21].map((i) => [15, i]),
  ...[23, 24, 25].map((i) => [22, i]),
  ...[27, 28, 29].map((i) => [26, i]),
];
const WAY = [9, 7, 0, 1, 3, 5, 6, 15, 20];

function network(t, W, H, u) {
  const P = PLACES.map(([, x, y]) => ({ x: x * W, y: y * H }));
  const steps = WAY.length - 1;
  const s = (t - 0.3) / 0.36;
  const hop = Math.min(steps - 1, Math.max(0, Math.floor(s)));
  const part = ease(s - hop);

  const nodes = P.map((point, i) => {
    const [w, h, r] = SIZES[PLACES[i][0]];
    const stop = WAY.indexOf(i);
    const reached = stop === 0 || (stop > 0 && s >= stop);
    return { ...point, w: w * u, h: h * u, r: r * u, state: !reached ? "idle" : stop === steps ? "done" : "path" };
  });
  const packet = between(P[WAY[hop]], P[WAY[hop + 1]], part);
  nodes.push({ ...packet, w: 17 * u, h: 12 * u, r: 3 * u, state: "active", solid: true, alpha: s >= steps ? 0 : 1, z: 2 });

  const edges = CABLES.map(([a, b]) => {
    const i = WAY.indexOf(a);
    const j = WAY.indexOf(b);
    if (i < 0 || j < 0 || Math.abs(i - j) !== 1) return { a: P[a], b: P[b] };
    const k = Math.min(i, j);
    return { a: P[WAY[k]], b: P[WAY[k + 1]], over: "path", p: k < hop ? 1 : k === hop ? part : 0, w: 3 };
  });
  return { nodes, edges };
}

/* Distributed Systems: Raft copies an entry while one machine is down. -- */

function raft(t, W, H, u) {
  const DOWN = 3;
  const boxW = Math.min(138 * u, W * 0.285);
  const boxH = 46 * u;
  const cell = (boxW - 22 * u) / 5 - 4 * u;
  const radius = Math.min(W * 0.35, 236 * u);
  const machines = [0, 1, 2, 3, 4].map((k) => {
    const angle = ((72 * k - 90) * Math.PI) / 180;
    return { x: W / 2 + Math.cos(angle) * radius, y: H * 0.53 + Math.sin(angle) * H * 0.35 };
  });
  const leader = machines[0];
  const client = { x: leader.x - boxW / 2 - Math.min(W * 0.14, 96 * u), y: leader.y };
  const ask = during(t, 0.15, 0.6);
  const send = during(t, 0.9, 1.5);
  const reply = during(t, 1.7, 2.3);
  const commit = during(t, 2.6, 3.1);

  const nodes = machines.map((m, k) => ({
    ...m,
    w: boxW,
    h: boxH,
    r: 10 * u,
    state: k === DOWN ? "off" : k > 0 ? "idle" : t > 2.3 ? "done" : "active",
  }));
  // The log of each machine: four old entries, and a fifth that arrives.
  const entry = (k, c) => {
    if (k === DOWN) return { state: c < 4 ? "off" : "empty", solid: false };
    if (c < 4) return { state: "done", solid: true };
    const [arrives, settled] = k === 0 ? [0.6, 2.3] : [1.5, 3.1];
    return { state: t < arrives ? "empty" : t < settled ? "active" : "done", solid: t >= arrives };
  };
  machines.forEach((m, k) => {
    for (let c = 0; c < 5; c++) nodes.push({ x: m.x + (c - 2) * (cell + 4 * u), y: m.y, w: cell, h: cell, r: 4 * u, ...entry(k, c), z: 1 });
  });
  nodes.push({ ...client, w: 24 * u, h: 24 * u, r: 12 * u, state: t < 2.3 ? "new" : "done" });

  const edges = [{ a: client, b: leader, over: "new", p: ask, w: 3 }];
  const dots = [];
  for (let i = 1; i < 5; i++) for (let j = i + 1; j < 5; j++) edges.push({ a: machines[i], b: machines[j], alpha: 0.35 });
  for (let k = 1; k < 5; k++) {
    const line = { a: leader, b: machines[k] };
    if (k === DOWN) {
      edges.push({ ...line, dash: true });
      if (send > 0 && send < 0.55) dots.push({ ...between(leader, machines[k], send), state: "compare" });
      continue;
    }
    edges.push({ ...line, over: t > 2.6 ? "done" : "active", p: t > 2.6 ? commit : send, w: 3 });
    if (reply > 0 && reply < 1) dots.push({ ...between(machines[k], leader, reply), state: "done" });
  }
  return {
    nodes,
    edges,
    dots,
    extra(pen, alpha) {
      pen.label("leader", leader.x, leader.y - boxH / 2 - 11 * u, 12, alpha);
      pen.label("client", client.x, client.y - 23 * u, 12, alpha);
      pen.label("down", machines[DOWN].x, machines[DOWN].y + boxH / 2 + 13 * u, 12, alpha, "compare");
    },
  };
}

/* AI and LLMs: one forward pass. --------------------------------------- */

const LAYERS = [6, 8, 8, 6, 3];
const OUT = LAYERS.length - 1;
// Random weights, and the activations they really give: ReLU layers, each
// scaled to a largest value of 1, then a softmax over the last one.
const NET = (() => {
  const random = seeded(17);
  const weights = [null];
  const values = [Array.from({ length: LAYERS[0] }, () => 0.15 + 0.85 * random())];
  for (let l = 1; l <= OUT; l++) {
    weights.push(Array.from({ length: LAYERS[l] }, () => Array.from({ length: LAYERS[l - 1] }, () => random() * 2 - 0.9)));
    const sums = weights[l].map((row) => row.reduce((sum, w, i) => sum + w * values[l - 1][i], 0));
    const raw = sums.map((v) => (l < OUT ? Math.max(0, v) : Math.exp(2.2 * v)));
    const scale = l < OUT ? Math.max(...raw, 0.001) : raw.reduce((a, b) => a + b);
    values.push(raw.map((v) => v / scale));
  }
  return { weights, values };
})();

function layers(t, W, H, u) {
  const { weights, values } = NET;
  const STEP = 0.72;
  const X = [0.09, 0.3, 0.51, 0.72, 0.91];
  const R = Math.min(13 * u, H / 16 - 4);
  const best = values[OUT].indexOf(Math.max(...values[OUT]));
  const starts = (l) => 0.3 + l * STEP;
  const place = (l, i) => ({ x: X[l] * W, y: H / 2 + (i - (LAYERS[l] - 1) / 2) * H * (l === OUT ? 0.2 : 0.112) });

  const nodes = [];
  LAYERS.forEach((n, l) => {
    const r = l === OUT ? R * 1.25 : R;
    for (let i = 0; i < n; i++) {
      const shape = { ...place(l, i), w: 2 * r, h: 2 * r, r };
      if (t < starts(l)) {
        nodes.push({ ...shape, state: "idle" });
        continue;
      }
      const winner = l === OUT && i === best;
      const state = l < OUT && t < starts(l + 1) ? "active" : winner ? "done" : "path";
      nodes.push({ ...shape, state, mix: winner ? 1 : 0.15 + 0.85 * values[l][i], glow: values[l][i] });
    }
  });
  // The strongest connections light up. In front of the last layer, those are
  // the ones that made the winner win.
  const share = (l, j, i) => weights[l][j][i] * values[l - 1][i];
  const lead = Math.max(...values[OUT - 1].map((_, i) => share(OUT, best, i)));
  const strong = (l, j, i) => (l === OUT ? j === best && share(l, j, i) > lead * 0.5 : share(l, j, i) > 0.45 && values[l][j] > 0.3);
  const edges = [];
  for (let l = 1; l <= OUT; l++) {
    const p = clamp((t - starts(l - 1)) / STEP);
    for (let j = 0; j < LAYERS[l]; j++) {
      for (let i = 0; i < LAYERS[l - 1]; i++) {
        const line = { a: place(l - 1, i), b: place(l, j), alpha: 0.16 + 0.34 * Math.abs(weights[l][j][i]), lw: 1 };
        edges.push(strong(l, j, i) ? { ...line, over: p < 1 ? "active" : "path", p, w: 2, oa: 0.75 } : line);
      }
    }
  }
  return {
    nodes,
    edges,
    extra(pen, alpha) {
      const shown = alpha * during(t, starts(OUT), starts(OUT) + 0.4);
      values[OUT].forEach((v, i) => {
        const { x, y } = place(OUT, i);
        pen.label(v.toFixed(2), x, y + R * 1.25 + 13 * u, 12, shown, i === best ? "done" : undefined);
      });
    },
  };
}

/* Mathematics: a secant settles into the tangent. ---------------------- */

function tangent(t, W, H, u) {
  const left = W * 0.08;
  const bottom = H * 0.88;
  const w = W * 0.86;
  const h = H * 0.76;
  const f = (x) => 0.12 + 0.74 * Math.exp(-Math.pow((x - 0.72) / 0.27, 2));
  const point = (x) => ({ x: left + w * x, y: bottom - h * f(x) });
  const px = 0.43;
  const qx = mix(0.97, px + 0.0005, during(t, 0.5, 2.9)); // never quite px, as in the definition
  const slope = (f(qx) - f(px)) / (qx - px);
  const settled = t > 2.9;
  const P = point(px);
  const Q = point(qx);

  const nodes = Array.from({ length: SHAPES - 2 }, (_, i) => ({ ...point(0.01 + (0.98 * i) / 28), w: 8 * u, h: 8 * u, r: 4 * u, state: "path", mix: 0.9 }));
  nodes.push({ ...Q, w: 19 * u, h: 19 * u, r: 9.5 * u, state: settled ? "active" : "compare", z: 1 });
  nodes.push({ ...P, w: 21 * u, h: 21 * u, r: 10.5 * u, state: "active", z: 2 });
  return {
    nodes,
    edges: [],
    under(pen, alpha) {
      const corner = { x: left, y: bottom };
      pen.line(corner, { x: left + w, y: bottom }, "stroke", 1.5, alpha);
      pen.line(corner, { x: left, y: bottom - h * 1.06 }, "stroke", 1.5, alpha);
      pen.curve(Array.from({ length: 121 }, (_, i) => point(i / 120)), "path", 2, alpha);
      const m = (-slope * h) / w; // the slope in pixels
      const reach = (w * 0.3) / Math.hypot(1, m);
      const on = (x) => ({ x, y: P.y + m * (x - P.x) });
      const end = settled ? P.x + reach * 1.25 : Math.max(P.x, Q.x) + reach * 0.4;
      pen.line(on(P.x - reach * 0.8), on(end), settled ? "done" : "compare", 3, alpha);
    },
    extra: (pen, alpha) => pen.label(`slope ${slope.toFixed(2)}`, left + 14 * u, bottom - h + 4 * u, 15, alpha, settled ? "done" : undefined, "left"),
  };
}

/* Languages: one program, written three times. ------------------------- */

// Only the shape of the lines is drawn: how far each is indented, and its length.
// same: for each line of the Python program, the line that does its work here.
const PROGRAMS = [
  {
    name: "Python",
    same: [0, 1, 2, 3, 4, 5, 6],
    code: `
def odd_sum(values):
    total = 0
    for v in values:
        if v % 2 == 1:
            total += v
    return total
print(odd_sum([7, 4, 35]))`,
  },
  {
    name: "Rust",
    same: [0, 1, 2, 3, 4, 7, 10],
    code: `
fn odd_sum(values: &[i32]) -> i32 {
    let mut total = 0;
    for &v in values {
        if v % 2 == 1 {
            total += v;
        }
    }
    total
}
fn main() {
    println!("{}", odd_sum(&[7, 4, 35]));
}`,
  },
  {
    name: "Go",
    same: [0, 1, 2, 3, 4, 7, 10],
    code: `
func oddSum(values []int) int {
    total := 0
    for _, v := range values {
        if v%2 == 1 {
            total += v
        }
    }
    return total
}
func main() {
    fmt.Println(oddSum([]int{7, 4, 35}))
}`,
  },
].map(({ name, same, code }) => {
  const shape = (line) => [line.length - line.trimStart().length, line.trim().length];
  return { name, same, lines: code.trim().split("\n").map(shape) };
});
const LONGEST = Math.max(...PROGRAMS.flatMap(({ lines }) => lines.map(([indent, length]) => indent + length)));

function languages(t, W, H, u) {
  const column = W / 3;
  const pad = Math.min(24 * u, column * 0.12);
  const letter = (column - 2 * pad) / LONGEST;
  const row = H * 0.0585;
  const thick = row * 0.46;
  const now = Math.floor((t - 0.4) / 0.46);
  const nodes = [];
  PROGRAMS.forEach(({ lines, same }, k) =>
    lines.forEach(([indent, length], i) => {
      const step = same.indexOf(i);
      const w = Math.max(letter * length, thick);
      const state = step < 0 || step > now ? "bar" : step === now ? "active" : "ran";
      nodes.push({ x: k * column + pad + letter * indent + w / 2, y: H * 0.17 + row * (i + 0.5), w, h: thick, r: thick / 2, state, solid: true });
    })
  );
  return {
    nodes,
    edges: [],
    under: (pen, alpha) => [1, 2].forEach((k) => pen.line({ x: k * column, y: H * 0.05 }, { x: k * column, y: H * 0.95 }, "rule", 1, alpha)),
    extra(pen, alpha) {
      PROGRAMS.forEach(({ name }, k) => {
        pen.label(name, k * column + pad, H * 0.095, 14, alpha, "ink", "left");
        pen.label("prints 42", k * column + pad, H * 0.935, 13, alpha * during(t, 3.7, 4), "done", "left");
      });
    },
  };
}

// Each drawing with the seconds it plays. The names are those in _data/home.yml.
export const DRAWINGS = {
  heap: { scene: heap, seconds: 3.6 },
  search: { scene: search, seconds: 1.3 + MESH.distance[MESH.target] * 0.38 },
  network: { scene: network, seconds: 3.5 },
  raft: { scene: raft, seconds: 3.5 },
  layers: { scene: layers, seconds: 3.8 },
  tangent: { scene: tangent, seconds: 3.3 },
  languages: { scene: languages, seconds: 4.2 },
};
