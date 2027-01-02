// Underfitting and overfitting. Fit a polynomial of any degree to noisy
// samples of sin(3x), then measure the error on fresh test points. A small
// chart shows both errors for every degree on the current sample.
import { Recorder, plot, rng } from "./engine.js";
import { fmt, linspace, mean, num, polyfit, polyval } from "./ml-common.js";

let sampleNo = 0;

function makeData(n, noise, seed) {
  const r = rng(seed);
  const x = Array.from({ length: n }, () => r.uniform(-1, 1));
  return { x, y: x.map((v) => Math.sin(3 * v) + r.normal(0, noise)) };
}

const err = (c, d) => mean(d.x.map((x, i) => (polyval(c, x) - d.y[i]) ** 2));

export default {
  title: "Underfitting and overfitting",
  size: [640, 320],
  layout: "wide",
  legend: [["active", "training points"], ["muted", "test points"], ["ghost", "hidden rule"], ["path", "fitted curve"], ["compare", "test error"]],
  code: ["fit on the training points", "error on training points", "error on test points", "compare the two errors"],
  fields: [
    { name: "degree", label: "degree", type: "range", min: 1, max: 12, step: 1, value: 3, live: true },
    { name: "n", label: "training points", type: "range", min: 8, max: 100, step: 1, value: 15, live: true },
    { name: "noise", label: "noise", type: "range", min: 0, max: 0.5, step: 0.05, value: 0.2, live: true },
  ],
  actions: [{ id: "sample", label: "New sample" }],
  setup(params) {
    const degree = num(params.degree, 3, 1, 12);
    const n = num(params.n, 15, 8, 100);
    const noise = num(params.noise, 0.2, 0, 0.5);
    const train = makeData(n, noise, 11 + sampleNo * 97);
    const test = makeData(200, noise, 5);
    const fits = Array.from({ length: 12 }, (_, k) => polyfit(train.x, train.y, k + 1));
    const errs = fits.map((c) => [err(c, train), err(c, test)]);
    const c = fits[degree - 1];
    const [tr, te] = errs[degree - 1];
    const P = plot({ x: 36, y: 16, w: 330, h: 260, xDomain: [-1, 1], yDomain: [-2, 2], xLabel: "x", yLabel: "y", ticks: 4 });
    const E = plot({ id: "e", x: 430, y: 16, w: 190, h: 200, xDomain: [1, 12], yDomain: [-3, 1], xLabel: "degree", yLabel: "log10 error", xTicks: [1, 3, 6, 9, 12], yTicks: [-3, -2, -1, 0, 1], format: (v) => String(Math.round(v)) });
    const big = (v) => (v >= 100 ? Math.round(v).toLocaleString("en") : fmt(v, 3));
    const lg = (v) => Math.max(-3, Math.min(1, Math.log10(Math.max(v, 1e-6))));
    const draw = () => {
      const scene = [...P.prims, ...E.prims];
      scene.push({ k: "path", id: "truth", points: linspace(-1, 1, 80).map((x) => [P.sx(x), P.sy(Math.sin(3 * x))]), state: "ghost", width: 1.5 });
      test.x.forEach((x, i) => scene.push({ k: "dot", id: `t${i}`, x: P.sx(x), y: P.sy(Math.max(-2, Math.min(2, test.y[i]))), r: 2.2, state: "muted" }));
      train.x.forEach((x, i) => scene.push({ k: "dot", id: `p${i}`, x: P.sx(x), y: P.sy(Math.max(-2, Math.min(2, train.y[i]))), r: 4.5, state: "active" }));
      // Draw the fitted curve only where it stays on the plot; break it where it leaves.
      let seg = [], segs = [];
      for (const x of linspace(-1, 1, 240)) {
        const y = polyval(c, x);
        if (Math.abs(y) <= 2.2) seg.push([P.sx(x), P.sy(y)]);
        else if (seg.length) { segs.push(seg); seg = []; }
      }
      if (seg.length) segs.push(seg);
      segs.filter((g) => g.length > 1).forEach((g, k) => scene.push({ k: "path", id: `fit${k}`, points: g, state: "path", width: 2.5 }));
      scene.push({ k: "path", id: "etr", points: errs.map(([a], k) => [E.sx(k + 1), E.sy(lg(a))]), state: "active" });
      scene.push({ k: "path", id: "ete", points: errs.map(([, b], k) => [E.sx(k + 1), E.sy(lg(b))]), state: "compare" });
      scene.push({ k: "edge", id: "mark", x1: E.sx(degree), y1: E.sy(1), x2: E.sx(degree), y2: E.sy(-3), state: "muted", dashed: true });
      scene.push({ k: "text", id: "l1", x: 430, y: 262, text: `train error ${big(tr)}`, anchor: "start", size: 13, variant: "mono", state: "active" });
      scene.push({ k: "text", id: "l2", x: 430, y: 284, text: `test error  ${big(te)}`, anchor: "start", size: 13, variant: "mono", state: "compare" });
      return scene;
    };
    const best = errs.reduce((b, e, k) => (e[1] < errs[b][1] ? k : b), 0) + 1;
    let cap;
    if (degree <= 2 && te > 0.08) cap = `Degree ${degree} cannot bend enough to follow the curve: both errors are high. This is underfitting.`;
    else if (te > 2 * tr + 0.05 && degree > best) cap = `Degree ${degree} threads through the training points (train error ${big(tr)}) but swings wildly where there are none, so the test error is ${big(te)}. This is overfitting: ${noise > 0 ? "it memorised the noise" : `${n} points do not settle ${degree + 1} numbers`}.`;
    else cap = `Degree ${degree} follows the pattern without chasing the noise: train ${big(tr)}, test ${big(te)}. On this sample the lowest test error is at degree ${best}.`;
    const rec = new Recorder(draw);
    rec.snap(cap, { line: degree === best ? 4 : 3, panels: [{ label: "train error", value: big(tr) }, { label: "test error", value: big(te), state: te > 3 * tr + 0.05 ? "warn" : undefined }, { label: "best degree here", value: best }] });
    return { state: null, frames: rec.frames };
  },
  act(id, state, params) {
    if (id !== "sample") return null;
    sampleNo += 1;
    return this.setup(params).frames;
  },
};
