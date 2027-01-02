// Rebuild a picture from its strongest layers. Each layer is one column times
// one row. Runs a real SVD (one-sided Jacobi) on a 12 x 12 grid.
import { Recorder, bars, rng } from "./engine.js";
import { dot, fmt, norm, num, transpose } from "./ml-common.js";

const N = 12;
const cells = (f) => Array.from({ length: N }, (_, i) => Array.from({ length: N }, (_, j) => f(i, j)));
const inside = (v, lo, hi) => v >= lo && v <= hi;
const PICTURES = {
  plaid: { label: "Checked cloth", make: () => cells((i, j) => (i % 4 < 2 ? 1 : 0.35) * (j % 4 < 2 ? 1 : 0.35)) },
  cross: { label: "A plus sign", make: () => cells((i, j) => ((inside(i, 5, 6) && inside(j, 1, 10)) || (inside(j, 5, 6) && inside(i, 1, 10)) ? 1 : 0)) },
  disc: { label: "A disc", make: () => cells((i, j) => (Math.hypot(i - 5.5, j - 5.5) < 4.6 ? 1 : 0)) },
  diagonal: { label: "A diagonal line", make: () => cells((i, j) => (i === j ? 1 : 0)) },
  noise: { label: "Pure noise", make: () => { const r = rng(3); return cells(() => r.uniform(0, 1)); } },
};

/** Singular values and vectors: rotate pairs of columns until all are at right angles. */
function svd(M) {
  const U = transpose(M).map((c) => [...c]); // columns of M
  const V = U.map((_, i) => U.map((__, j) => (i === j ? 1 : 0)));
  for (let sweep = 0; sweep < 40; sweep++) {
    let off = 0;
    for (let p = 0; p < N; p++) {
      for (let q = p + 1; q < N; q++) {
        const a = dot(U[p], U[p]);
        const b = dot(U[q], U[q]);
        const c = dot(U[p], U[q]);
        if (Math.abs(c) < 1e-12) continue;
        off += Math.abs(c);
        const z = (b - a) / (2 * c);
        const t = (z >= 0 ? 1 : -1) / (Math.abs(z) + Math.sqrt(1 + z * z));
        const cs = 1 / Math.sqrt(1 + t * t);
        const sn = cs * t;
        [U, V].forEach((A) => {
          const Ap = A[p];
          const Aq = A[q];
          A[p] = Ap.map((v, i) => cs * v - sn * Aq[i]);
          A[q] = Ap.map((v, i) => sn * v + cs * Aq[i]);
        });
      }
    }
    if (off < 1e-10) break;
  }
  return U.map((u, i) => ({ s: norm(u), u, v: V[i] })).sort((x, y) => y.s - x.s);
}

export default {
  title: "Rebuild a picture from its layers",
  size: [660, 320],
  layout: "wide",
  legend: false,
  code: ["U, s, Vt = svd(M)", "layer i = s[i] · u[i] × v[i]", "rebuilt = first k layers added"],
  fields: [
    { name: "picture", label: "Picture", type: "select", value: "cross", options: Object.entries(PICTURES).map(([value, p]) => ({ value, label: p.label })) },
    { name: "k", label: "layers kept", type: "range", min: 0, max: N, step: 1, value: 1, live: true },
  ],
  setup(params) {
    const M = (PICTURES[params.picture] || PICTURES.cross).make();
    const k = Math.round(num(params.k, 1, 0, N));
    const layers = svd(M);
    const R = cells((i, j) => layers.slice(0, k).reduce((t, l) => t + l.u[i] * l.v[j], 0)); // u already carries s
    const total = norm(layers.map((l) => l.s));
    const lost = norm(layers.slice(k).map((l) => l.s)) / total;
    const rank = layers.filter((l) => l.s > 1e-6 * layers[0].s).length;
    const size = 17;
    const pic = (id, A, x) => A.flatMap((row, i) => row.map((v, j) => ({ k: "cell", id: `${id}${i}-${j}`, x: x + j * size, y: 44 + i * size, w: size, h: size, value: Math.max(0, Math.min(1, v)) })));
    const rec = new Recorder(() => [
      { k: "text", id: "t1", x: 20, y: 24, text: "original: 144 numbers", size: 14, anchor: "start" },
      ...pic("m", M, 20),
      { k: "text", id: "t2", x: 246, y: 24, text: `${k} layer${k === 1 ? "" : "s"}: ${k * 2 * N} numbers`, size: 14, anchor: "start" },
      ...pic("r", R, 246),
      { k: "text", id: "t3", x: 474, y: 24, text: "strength of each layer", size: 14, anchor: "start" },
      ...bars({ id: "s", x: 474, y: 64, w: 170, h: 184, values: layers.map((l) => l.s), gap: 3, states: layers.map((_, i) => (i < k ? "done" : "muted")), format: () => "" }),
      { k: "text", id: "lost", x: 330, y: 284, text: `lost: ${fmt(lost * 100, 0)}%   rank: ${lost < 0.005 ? rank : "?"}`, size: 16, variant: "mono", state: lost < 0.005 ? "done" : undefined },
    ]);
    let say;
    if (k === 0) say = "No layers yet: nothing but zeros. Add one.";
    else if (lost < 0.005) say = `${k} layer${k === 1 ? " rebuilds" : "s rebuild"} the picture exactly. Its rank is ${rank}: that is how many column-times-row layers it is made of.${k > rank ? " The extra layers have strength 0." : ""}`;
    else say = `The ${k === 1 ? "strongest layer is one column pattern times one row pattern" : `${k} strongest layers, added up`}. ${fmt(lost * 100, 0)}% of the picture is still missing. ${rank === N && k * 2 * N >= N * N ? "Storing this many layers already takes as many numbers as the picture itself." : "Add layers and watch what each one repairs."}`;
    rec.snap(say, { line: 3, panels: [{ label: "layers kept", value: `${k} of ${N}` }, { label: "numbers stored", value: `${k * 2 * N}`, state: k * 2 * N < N * N ? "done" : "warn" }] });
    return { state: null, frames: rec.frames };
  },
};
