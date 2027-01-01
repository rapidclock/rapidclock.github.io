// Point sets in the unit square: random, a grid, and the Halton sequence.
// Left: the first n points. Right: integration error against n for random
// and Halton points, on axes where each tick is a factor of ten.
import { plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { big, curve } from "./mc-common.js";

function radicalInverse(i, base) {
  let f = 1 / base;
  let r = 0;
  let n = i;
  while (n > 0) {
    r += (n % base) * f;
    n = Math.floor(n / base);
    f /= base;
  }
  return r;
}

const KINDS = {
  random: { label: "Random", make: (n, seed) => { const r = rng(seed); return Array.from({ length: n }, () => [r.next(), r.next()]); } },
  grid: { label: "Grid", make: (n) => { const m = Math.max(1, Math.floor(Math.sqrt(n))); const out = []; for (let i = 0; i < m; i++) for (let j = 0; j < m; j++) out.push([(i + 0.5) / m, (j + 0.5) / m]); return out; } },
  halton: { label: "Halton (bases 2 and 3)", make: (n) => Array.from({ length: n }, (_, i) => [radicalInverse(i + 1, 2), radicalInverse(i + 1, 3)]) },
  late: { label: "Halton, coordinates 21 and 22 (bases 73, 79)", make: (n) => Array.from({ length: n }, (_, i) => [radicalInverse(i + 1, 73), radicalInverse(i + 1, 79)]) },
};

const BOXES = (() => { const r = rng(99); return Array.from({ length: 500 }, () => [r.next(), r.next()]); })();
function unevenness(pts) {
  let worst = 0;
  let at = BOXES[0];
  for (const [a, b] of BOXES) {
    let inside = 0;
    for (const [x, y] of pts) if (x < a && y < b) inside++;
    const gap = Math.abs(inside / pts.length - a * b);
    if (gap > worst) {
      worst = gap;
      at = [a, b, inside];
    }
  }
  return { worst, at };
}

const f = (x, y) => (Math.PI / 2) ** 2 * Math.sin(Math.PI * x) * Math.sin(Math.PI * y); // averages exactly 1
let cache = null;
function errorCurves() {
  if (cache) return cache;
  const r = rng(7);
  const sizes = [8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096];
  const base = KINDS.halton.make(4096);
  const random = [];
  const quasi = [];
  for (const n of sizes) {
    let sr = 0;
    let sq = 0;
    for (let t = 0; t < 30; t++) {
      let a = 0;
      for (let i = 0; i < n; i++) a += f(r.next(), r.next());
      sr += (a / n - 1) ** 2;
      const dx = r.next();
      const dy = r.next();
      let b = 0;
      for (let i = 0; i < n; i++) b += f((base[i][0] + dx) % 1, (base[i][1] + dy) % 1);
      sq += (b / n - 1) ** 2;
    }
    random.push([Math.log10(n), Math.log10(Math.sqrt(sr / 30))]);
    quasi.push([Math.log10(n), Math.log10(Math.sqrt(sq / 30))]);
  }
  cache = { random, quasi };
  return cache;
}

export default {
  title: "More even than random",
  size: [620, 334],
  layout: "wide",
  legend: [["path", "points"], ["active", "the newest point"], ["warn", "the worst box found"], ["compare", "random: error"], ["done", "Halton: error"]],
  code: ["i = 1, 2, 3, ...", "write i in base b", "mirror the digits: 110 → 0.011", "x from one prime base, y from the next"],
  fields: [
    { name: "kind", label: "Points", type: "select", value: "halton", options: Object.entries(KINDS).map(([value, k]) => ({ value, label: k.label })) },
    { name: "n", label: "How many", type: "range", min: 1, max: 400, step: 1, value: 64, live: true, format: (v) => String(v) },
    { name: "seed", label: "Seed (random only)", type: "number", value: 1, when: { kind: "random" } },
  ],
  setup(params) {
    const kindKey = KINDS[params.kind] ? params.kind : "halton";
    const n = Math.max(1, Math.min(400, Math.round(Number(params.n) || 64)));
    const pts = KINDS[kindKey].make(n, Number(params.seed) || 1);
    const u = unevenness(pts);
    const scene = [];
    const S = plot({ id: "sq", x: 44, y: 26, w: 260, h: 260, xDomain: [0, 1], yDomain: [0, 1], xTicks: [0, 1], yTicks: [0, 1] });
    scene.push(...S.prims, { k: "box", id: "frame", x: 44, y: 26, w: 260, h: 260, variant: "outline" });
    scene.push({ k: "box", id: "worst", x: S.sx(0), y: S.sy(u.at[1]), w: S.sx(u.at[0]) - S.sx(0), h: S.sy(0) - S.sy(u.at[1]), state: "warn", opacity: 0.35 });
    pts.forEach(([x, y], i) => {
      const hot = i === pts.length - 1 && kindKey !== "grid";
      scene.push({ k: "dot", id: `p${i}`, x: S.sx(x), y: S.sy(y), r: hot ? 5 : 2.6, state: hot ? "active" : "path", opacity: hot ? 1 : 0.85 });
    });
    const E = plot({ id: "err", x: 372, y: 26, w: 220, h: 260, xDomain: [0.9, 3.7], yDomain: [-5, -0.5], xTicks: [1, 2, 3], yTicks: [-5, -4, -3, -2, -1], xLabel: "points (10, 100, 1,000)", format: (v) => (v < 0 ? `1e${v}` : String(10 ** v)) });
    const c = errorCurves();
    scene.push(...E.prims, { k: "text", id: "el", x: 372, y: 16, text: "error in the average of a smooth function", size: 11, variant: "muted", anchor: "start" });
    scene.push(curve("er", c.random, E, "compare", { width: 2 }), curve("eq", c.quasi, E, "done", { width: 2 }));
    scene.push({ k: "edge", id: "now", x1: E.sx(Math.max(0.9, Math.log10(pts.length))), y1: 26, x2: E.sx(Math.max(0.9, Math.log10(pts.length))), y2: 286, dashed: true, state: "muted" });
    const share = u.at[2] / pts.length;
    const area = u.at[0] * u.at[1];
    const about = {
      random: "Random points clump and leave holes. Nothing stops two from landing side by side while a patch elsewhere stays empty.",
      grid: `A grid looks perfectly even. But along each axis there ${pts.length === 1 ? "is only 1 distinct value" : `are only ${Math.round(Math.sqrt(pts.length))} distinct values`}, so a box gains or loses a whole column of points when its edge moves by a hair. And a square grid needs a perfect square (${pts.length} point${pts.length === 1 ? "" : "s"} here): it cannot be extended by a few points.`,
      halton: "Each new Halton point (amber) falls in one of the larger gaps left by the earlier ones. Drag the slider slowly and watch the square fill in evenly at every size.",
      late: "The same construction with the large bases that a 22-dimensional problem would use for its last two coordinates. The points march along diagonal lines and leave most of the square empty until there are thousands of them.",
    }[kindKey];
    return {
      state: {},
      frames: [{
        scene,
        caption: `${about} The shaded box is the worst one found: it covers ${fmt(area * 100, 1)}% of the square and holds ${fmt(share * 100, 1)}% of the points.`,
        line: kindKey === "halton" || kindKey === "late" ? 3 : 1,
        panels: [
          { label: "points", value: big(pts.length) },
          { label: "unevenness (worst gap between share and area)", value: fmt(u.worst, 3), state: u.worst > 0.08 ? "warn" : "done" },
        ],
      }],
    };
  },
};
