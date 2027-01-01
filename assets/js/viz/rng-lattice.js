// Successive outputs of a random number generator, plotted against each other.
// Pairs go on a square; triples go in a cube that you can turn. A weak
// generator's points fall on a few lines or planes.
import { plot } from "./engine.js";
import { big } from "./mc-common.js";

const M64 = (1n << 64n) - 1n;
const GENERATORS = {
  toy: {
    label: "Toy: x ← (5x + 1) mod 1024",
    period: "1,024",
    make() {
      let x = 7;
      return () => (x = (5 * x + 1) % 1024) / 1024;
    },
  },
  randu: {
    label: "RANDU: x ← 65539x mod 2³¹",
    period: "about 537 million",
    make() {
      let x = 1;
      return () => (x = (65539 * x) % 2147483648) / 2147483648;
    },
  },
  pcg: {
    label: "PCG32",
    period: "about 18 billion billion",
    make() {
      const inc = 109n;
      let s = (inc + 42n) & M64;
      s = (s * 6364136223846793005n + inc) & M64;
      return () => {
        const old = s;
        s = (old * 6364136223846793005n + inc) & M64;
        const mixed = Number((((old >> 18n) ^ old) >> 27n) & 0xffffffffn);
        const turn = Number(old >> 59n);
        return (((mixed >>> turn) | (mixed << (-turn & 31))) >>> 0) / 4294967296;
      };
    },
  },
};
const POINTS = 1800;

// A camera whose horizontal axis, at angle 0, runs along (9, -6, 1): the direction RANDU's planes are stacked in.
const H = [9, -6, 1].map((v) => v / Math.sqrt(118));
const dot3 = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const zProj = dot3([0, 0, 1], H);
const Vraw = [0 - zProj * H[0], 0 - zProj * H[1], 1 - zProj * H[2]];
const V = Vraw.map((v) => v / Math.hypot(...Vraw));
const W = [H[1] * V[2] - H[2] * V[1], H[2] * V[0] - H[0] * V[2], H[0] * V[1] - H[1] * V[0]];

function sample(kind) {
  const next = GENERATORS[kind].make();
  const u = Array.from({ length: POINTS + 2 }, next);
  return u;
}

function distinct(u) {
  const seen = new Set();
  for (let i = 0; i + 2 < u.length; i++) seen.add(Math.round((9 * u[i] - 6 * u[i + 1] + u[i + 2]) * 1e6));
  return seen.size;
}

function scene(state, view, angle) {
  const { u } = state;
  const out = [];
  if (view === "pairs") {
    const P = plot({ id: "sq", x: 180, y: 24, w: 260, h: 260, xDomain: [0, 1], yDomain: [0, 1], xTicks: [0, 1], yTicks: [0, 1], xLabel: "one output", yLabel: "the next output" });
    out.push(...P.prims, { k: "box", id: "frame", x: 180, y: 24, w: 260, h: 260, variant: "outline" });
    for (let i = 0; i < POINTS; i++) out.push({ k: "dot", id: `p${i}`, x: P.sx(u[i]), y: P.sy(u[i + 1]), r: 1.7, state: "path", opacity: 0.8 });
    return out;
  }
  const t = (angle * Math.PI) / 180;
  const cx = 310;
  const cy = 156;
  const k = 190;
  const project = (p) => {
    const q = [p[0] - 0.5, p[1] - 0.5, p[2] - 0.5];
    return [cx + k * (Math.cos(t) * dot3(q, H) + Math.sin(t) * dot3(q, W)), cy - k * dot3(q, V)];
  };
  // The cube's twelve edges.
  const corners = [];
  for (let i = 0; i < 8; i++) corners.push([i & 1, (i >> 1) & 1, (i >> 2) & 1]);
  let e = 0;
  for (let i = 0; i < 8; i++) {
    for (const bit of [1, 2, 4]) {
      if (i & bit) continue;
      const [x1, y1] = project(corners[i]);
      const [x2, y2] = project(corners[i | bit]);
      out.push({ k: "edge", id: `cube${e++}`, x1, y1, x2, y2, state: "muted" });
    }
  }
  for (let i = 0; i < POINTS; i++) {
    const [x, y] = project([u[i], u[i + 1], u[i + 2]]);
    out.push({ k: "dot", id: `p${i}`, x, y, r: 1.7, state: "path", opacity: 0.8 });
  }
  return out;
}

function panels(state, kind) {
  return [
    { label: "points drawn", value: big(POINTS) },
    { label: "repeats after", value: GENERATORS[kind].period },
    { label: "distinct values of 9a − 6b + c", value: big(state.planes), state: state.planes < 100 ? "warn" : "done" },
  ];
}

function caption(kind, view, angle, state) {
  if (view === "pairs") {
    if (kind === "toy") return "Each point is one output (across) and the output after it (up). A real random source would scatter them over the square. This toy generator puts every pair on one of five slanted lines, because the next number is 5 times the last, wrapped around.";
    if (kind === "randu") return "Each point is one output (across) and the output after it (up). In pairs, RANDU looks fine: an even scatter with no pattern you can see. Switch the view to triples.";
    return "Each point is one output (across) and the output after it (up). An even scatter, as it should be.";
  }
  if (kind === "randu") {
    if (angle <= 1) return `Seen from this one direction, every point sits on one of 15 flat sheets. Three successive RANDU outputs a, b, c always satisfy 9a − 6b + c = a whole number, and there are only ${state.planes} such numbers in reach. Most of the cube can never be hit.`;
    if (angle <= 10) return `Each point is three successive outputs. From ${angle}° the cloud breaks up into stripes, first at the two sides. Keep turning towards 0°.`;
    return `Each point is three successive outputs. From ${angle}° the cloud still looks like an even fill of the cube. Keep turning towards 0°.`;
  }
  if (kind === "toy") return `Each point is three successive outputs. The toy generator's 1,024 values fall on 25 lines in the cube, and you see them whichever way you turn it.`;
  return `Each point is three successive outputs. Turn the cube to any angle: no sheets, no lines. (That you cannot see structure is not proof there is none. Test batteries look in thousands of ways a picture cannot.)`;
}

export default {
  title: "Do successive random numbers avoid each other?",
  size: [620, 328],
  layout: "wide",
  legend: [["path", "successive outputs"], ["muted", "the unit cube"]],
  code: ["x = (a × x + c) mod m", "output u = x / m", "plot (u₁, u₂), (u₂, u₃), ...", "or (u₁, u₂, u₃) in a cube"],
  fields: [
    { name: "kind", label: "Generator", type: "select", value: "randu", options: Object.entries(GENERATORS).map(([value, g]) => ({ value, label: g.label })) },
    { name: "view", label: "Plot", type: "select", value: "triples", options: [{ value: "pairs", label: "Pairs, on a square" }, { value: "triples", label: "Triples, in a cube" }] },
    { name: "angle", label: "Turn the cube", type: "range", min: 0, max: 90, step: 1, value: 40, live: true, when: { view: "triples" }, format: (v) => `${v}°` },
  ],
  actions: [{ id: "sweep", label: "Turn to 0°", primary: true, when: { view: "triples" } }],
  runLabel: "Redraw",
  setup(params) {
    const kind = GENERATORS[params.kind] ? params.kind : "randu";
    const view = params.view === "pairs" ? "pairs" : "triples";
    const angle = Math.max(0, Math.min(90, Number(params.angle) || 0));
    const u = sample(kind);
    const state = { u, kind, view, angle, planes: distinct(u) };
    return { state, frames: [{ scene: scene(state, view, angle), caption: caption(kind, view, angle, state), line: view === "pairs" ? 3 : 4, panels: panels(state, kind) }] };
  },
  act(id, state) {
    if (id !== "sweep" || state.view !== "triples") return null;
    const frames = [];
    const steps = 8;
    for (let i = 1; i <= steps; i++) {
      const angle = Math.round(state.angle * (1 - i / steps));
      frames.push({ scene: scene(state, "triples", angle), caption: caption(state.kind, "triples", angle, state), line: 4, panels: panels(state, state.kind) });
    }
    const result = frames;
    result.set = { angle: 0 };
    state.angle = 0;
    return result;
  },
};
