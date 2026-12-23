// How step counts grow: pick two growth rates, move n, and watch which one
// wins. Drawn on ordinary axes, so a large gap looks large.
import { Recorder, plot } from "./engine.js";

const FNS = {
  log: { label: "log n", f: (n) => Math.log2(n) },
  n: { label: "n", f: (n) => n },
  "100n": { label: "100·n", f: (n) => 100 * n },
  nlogn: { label: "n log n", f: (n) => n * Math.log2(n) },
  n2: { label: "n²", f: (n) => n * n },
  exp: { label: "2ⁿ", f: (n) => 2 ** n },
};
const opts = Object.entries(FNS).map(([value, { label }]) => ({ value, label }));

const nice = (v) => {
  if (v < 1000) return String(Math.round(v * 10) / 10);
  if (v < 1e15) return Math.round(v).toLocaleString("en-US");
  const e = Math.floor(Math.log10(v));
  return `${(v / 10 ** e).toFixed(1)} × 10^${e}`;
};
const duration = (steps) => {
  const s = steps / 1e8;
  if (s < 1e-6) return `${Math.max(1, Math.round(s * 1e9))} ns`;
  if (s < 1e-3) return `${(s * 1e6).toFixed(1)} µs`;
  if (s < 1) return `${(s * 1e3).toFixed(1)} ms`;
  if (s < 120) return `${s.toFixed(1)} s`;
  if (s < 7200) return `${(s / 60).toFixed(0)} min`;
  if (s < 172800) return `${(s / 3600).toFixed(0)} hours`;
  if (s < 3.15e7) return `${(s / 86400).toFixed(0)} days`;
  return `${nice(s / 3.15e7)} years`;
};

export default {
  title: "How the step count grows",
  size: [640, 330],
  legend: [
    ["path", "first"],
    ["active", "second"],
  ],
  runLabel: "Draw",
  fields: [
    { name: "a", label: "First", type: "select", value: "n2", options: opts },
    { name: "b", label: "Second", type: "select", value: "100n", options: opts },
    { name: "n", label: "n", type: "range", min: 2, max: 200, value: 40, live: true, keep: true },
  ],

  setup(params) {
    const A = FNS[params.a] || FNS.n2;
    const B = FNS[params.b] || FNS.nlogn;
    const n = Math.max(2, Math.min(200, Number(params.n) || 40));
    const top = Math.max(A.f(n), B.f(n)) * 1.08;
    const P = plot({ x: 110, y: 40, w: 480, h: 220, xDomain: [1, n], yDomain: [0, top], ticks: 4, xLabel: "n, the size of the input", yLabel: "steps", format: (v) => (v > 1e6 ? v.toExponential(0).replace("e+", "e") : String(Math.round(v))) });
    const curve = (id, F, state) => {
      const pts = Array.from({ length: 81 }, (_, i) => 1 + ((n - 1) * i) / 80).map((x) => [P.sx(x), P.sy(F.f(x))]);
      return [
        { k: "path", id, points: pts, state, width: 3 },
        { k: "dot", id: `${id}-end`, x: P.sx(n), y: P.sy(F.f(n)), r: 5, state },
      ];
    };
    const rec = new Recorder(() => [...P.prims, ...curve("ca", A, "path"), ...curve("cb", B, "active")]);
    const a = A.f(n);
    const b = B.f(n);
    const [hi, lo, big, small] = a >= b ? [A, B, a, b] : [B, A, b, a];
    const ratio = big / Math.max(small, 1e-9);
    const caption =
      A === B
        ? "Both curves are the same. Choose two different growth rates to compare them."
        : ratio < 1.02
          ? `At n = ${n} the two are level. This is the crossing point: below it one wins, above it the other does.`
          : `At n = ${n}, ${hi.label} takes ${ratio < 1000 ? ratio.toFixed(1) : nice(ratio)} times as many steps as ${lo.label}. Double n: ${A.label} grows by a factor of ${nice(A.f(2 * n) / a)}, ${B.label} by ${nice(B.f(2 * n) / b)}.`;
    rec.snap(caption, {
      panels: [
        { label: A.label, value: nice(a) },
        { label: "at 100 million steps a second", value: duration(a) },
        { label: B.label, value: nice(b) },
        { label: "at the same speed", value: duration(b) },
      ],
    });
    return { state: {}, frames: rec.frames };
  },
};
