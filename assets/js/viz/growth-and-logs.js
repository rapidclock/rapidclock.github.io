// Repeated multiplication, and the logarithm that tames it. Growth mode:
// factor^n on an ordinary axis or a log axis. Ruler mode: on a log ruler the
// distance to a number is its logarithm, so multiplying is adding lengths.
import { Recorder, plot } from "./engine.js";
import { fmt, num } from "./ml-common.js";

const sci = (v) => {
  if (v === 0) return "0";
  if (v >= 0.01 && v < 10000) return String(Number(v.toPrecision(3)));
  const e = Math.floor(Math.log10(v));
  return `${(v / 10 ** e).toFixed(1)}e${e}`.replace("-", "−");
};

function growth(params) {
  const f = num(params.factor, 0.9, 0.5, 1.5);
  const n = Math.round(num(params.n, 50, 1, 50));
  const log = params.axis === "log";
  const vals = Array.from({ length: n + 1 }, (_, i) => f ** i);
  const end = vals[n];
  let P;
  let y;
  if (log) {
    // Whole powers of ten that contain the curve, and at least two of them.
    const lo = Math.min(-1, Math.floor(Math.log10(Math.min(1, end))));
    const hi = Math.max(1, Math.ceil(Math.log10(Math.max(1, end))));
    const step = Math.max(1, Math.ceil((hi - lo) / 6));
    const ticks = [];
    for (let t = lo; t <= hi; t += step) ticks.push(t);
    P = plot({ x: 80, y: 26, w: 480, h: 220, xDomain: [0, 50], yDomain: [lo, hi], xTicks: [], yTicks: [], xLabel: "how many times you multiply", yLabel: "result, log axis: each step up is a power of ten" });
    y = (v) => P.sy(Math.log10(v));
    // The two axes need different labels, so write both here.
    ticks.forEach((t) => P.prims.push({ k: "text", id: `yt${t}`, x: 74, y: P.sy(t), text: t === 0 ? "1" : `10^${t}`.replace("-", "−"), size: 11, variant: "muted", anchor: "end" }));
    [0, 10, 20, 30, 40, 50].forEach((t) => P.prims.push({ k: "text", id: `xt${t}`, x: P.sx(t), y: 260, text: String(t), size: 11, variant: "muted" }));
  } else {
    const top = Math.max(1, end) * 1.05;
    P = plot({ x: 80, y: 26, w: 480, h: 220, xDomain: [0, 50], yDomain: [0, top], ticks: 5, xLabel: "how many times you multiply", yLabel: "result, ordinary axis", format: (v) => sci(v) });
    y = (v) => P.sy(v);
  }
  const rec = new Recorder(() => [
    ...P.prims,
    { k: "path", id: "curve", points: vals.map((v, i) => [P.sx(i), y(v)]), state: "path", width: 2.5 },
    { k: "dot", id: "end", x: P.sx(n), y: y(end), r: 6, state: "active" },
    { k: "text", id: "endl", x: n <= 30 ? P.sx(n) + 12 : log ? P.sx(n) + 40 : P.sx(n) - 12, y: y(end) + (log && n > 30 ? (f > 1 ? 30 : -30) : y(end) < 60 ? 22 : -16), text: sci(end), size: 15, variant: "mono", state: "active", anchor: n > 30 ? "end" : "start" },
  ]);
  const what = f > 1 ? "grows" : f < 1 ? "shrinks" : "stays put";
  rec.snap(
    log
      ? `On a log axis, equal steps up mean equal ratios. Multiplying by ${fmt(f)} each time is then a straight line, and its slope is log10(${fmt(f)}) = ${fmt(Math.log10(f), 3)}.`
      : `Multiply by ${fmt(f)} again and again and the result ${what}: after ${n} steps it is ${sci(end)}.${f !== 1 && n > 20 ? " Most of the curve looks flat, because an ordinary axis cannot show tiny and huge values together. Switch to the log axis." : ""}`,
    { line: log ? 2 : 1, panels: [{ label: `${fmt(f)} ^ ${n}`, value: sci(end) }, { label: "log10 of it", value: fmt(n * Math.log10(f), 2) }] },
  );
  return rec.frames;
}

function ruler(params) {
  const a = Math.round(num(params.a, 2, 1, 10));
  const b = Math.round(num(params.b, 4, 1, 10));
  const x0 = 50;
  const W = 500;
  const at = (v) => x0 + (Math.log10(v) / 2) * W; // the ruler runs from 1 to 100
  const st = { step: 0 };
  const rec = new Recorder(() => {
    const scene = [{ k: "edge", id: "axis", x1: x0, y1: 200, x2: x0 + W, y2: 200 }];
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100].forEach((v) => {
      const big = [1, 2, 5, 10, 20, 50, 100].includes(v);
      scene.push({ k: "path", id: `t${v}`, points: [[at(v), 200], [at(v), big ? 214 : 207]], state: "muted", width: 1.5 });
      if (big) scene.push({ k: "text", id: `n${v}`, x: at(v), y: 230, text: String(v), size: 13, variant: "mono" });
    });
    const la = at(a) - x0;
    const lb = at(b) - x0;
    if (st.step >= 1) {
      scene.push({ k: "box", id: "la", x: x0, y: 150, w: Math.max(la, 0.01), h: 26, state: "active" });
      scene.push({ k: "text", id: "lat", x: x0 + 4, y: 132, text: `log ${a} = ${fmt(Math.log10(a), 3)}`, size: 13, variant: "mono", state: "active", anchor: "start" });
    }
    if (st.step >= 2) {
      const y = st.step >= 3 ? 150 : 80;
      const x = st.step >= 3 ? x0 + la : x0;
      scene.push({ k: "box", id: "lb", x, y, w: Math.max(lb, 0.01), h: 26, state: "compare" });
      scene.push({ k: "text", id: "lbt", x: x + 4, y: st.step >= 3 ? 112 : 62, text: `log ${b} = ${fmt(Math.log10(b), 3)}`, size: 13, variant: "mono", state: "compare", anchor: "start" });
    }
    if (st.step >= 3) {
      scene.push({ k: "edge", id: "drop", x1: at(a * b), y1: 176, x2: at(a * b), y2: 198, arrow: true, state: "done" });
      scene.push({ k: "text", id: "ans", x: at(a * b), y: 256, text: `${a} × ${b} = ${a * b}`, size: 16, variant: "mono", state: "done" });
    }
    return scene;
  });
  rec.snap("A log ruler. The distance from the left end to a number is that number's logarithm, so 1 sits at distance 0, and the gap from 1 to 10 equals the gap from 10 to 100.", { line: 1 });
  st.step = 1;
  rec.snap(`Measure off the distance to ${a}. Its length is log ${a} = ${fmt(Math.log10(a), 3)}.`, { line: 2 });
  st.step = 2;
  rec.snap(`Measure off the distance to ${b}: log ${b} = ${fmt(Math.log10(b), 3)}.`, { line: 2 });
  st.step = 3;
  rec.snap(`Lay the second length after the first. Together they reach ${a * b}, which is ${a} × ${b}. Adding two logs multiplied the numbers. Before calculators, engineers multiplied exactly this way, with a slide rule.`, { line: 3 });
  return rec.frames;
}

export default {
  title: "Exponentials and logarithms",
  size: [620, 300],
  layout: "wide",
  legend: false,
  code: { growth: ["result = factor ^ n", "log(result) = n · log(factor)"], ruler: ["position = log(number)", "measure log a and log b", "log a + log b = log(a·b)"] },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "growth", options: [{ value: "growth", label: "Repeated multiplication" }, { value: "ruler", label: "The log ruler" }] },
    { name: "factor", label: "factor", type: "range", min: 0.5, max: 1.5, step: 0.05, value: 0.9, live: true, when: { mode: "growth" } },
    { name: "n", label: "times", type: "range", min: 1, max: 50, step: 1, value: 50, live: true, when: { mode: "growth" } },
    { name: "axis", label: "Vertical axis", type: "select", value: "linear", when: { mode: "growth" }, options: [{ value: "linear", label: "Ordinary" }, { value: "log", label: "Logarithmic" }] },
    { name: "a", label: "a", type: "range", min: 1, max: 10, step: 1, value: 2, when: { mode: "ruler" } },
    { name: "b", label: "b", type: "range", min: 1, max: 10, step: 1, value: 4, when: { mode: "ruler" } },
  ],
  setup(params) {
    const key = params.mode === "ruler" ? "ruler" : "growth";
    const frames = key === "ruler" ? ruler(params) : growth(params);
    frames.forEach((f) => (f.code = key));
    return { state: null, frames };
  },
};
