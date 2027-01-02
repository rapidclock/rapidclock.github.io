// Training a small network for real, in the browser: two interleaved
// spirals, a 2-h-h-1 ReLU network trained with Adam on mini-batches, and
// the two curves every practitioner watches, training and validation loss.
import { Recorder, plot, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { forwardOne, lossOn, makeMLP, predict, stepBatch } from "./mlp-core.js";

const EPOCHS = 200;
const EVERY = 10;
const AREA = { x: 24, y: 16, size: 270 };
const DOM = [-1.25, 1.25];
const G = 24;

function spirals(n, r) {
  const X = [];
  const y = [];
  for (let i = 0; i < n; i++) {
    const t = r.uniform(0.5, 3.5);
    const arm = r.int(0, 1);
    const a = t * 2 + arm * Math.PI;
    X.push([(t * Math.cos(a)) / 3.5 + r.normal(0, 0.06), (t * Math.sin(a)) / 3.5 + r.normal(0, 0.06)]);
    y.push(arm);
  }
  return { X, y };
}

const sx = (v) => AREA.x + ((v - DOM[0]) / (DOM[1] - DOM[0])) * AREA.size;
const sy = (v) => AREA.y + AREA.size - ((v - DOM[0]) / (DOM[1] - DOM[0])) * AREA.size;

export default {
  title: "Training a network",
  size: [640, 320],
  layout: "wide",
  legend: [["active", "training loss"], ["compare", "validation loss"], ["done", "best validation epoch"]],
  code: ["for each epoch:", "  shuffle; for each mini-batch of 32:", "    forward, backward, Adam step", "  measure loss on training and validation data", "  remember the epoch with the best validation loss"],
  fields: [
    { name: "lr", label: "Learning rate", type: "select", value: "0.01", options: [{ value: "0.001", label: "Too low (0.001)" }, { value: "0.01", label: "Good (0.01)" }, { value: "1", label: "Too high (1.0)" }] },
    { name: "width", label: "Hidden width", type: "select", value: "16", options: [{ value: "4", label: "4" }, { value: "16", label: "16" }, { value: "64", label: "64" }] },
    { name: "noise", label: "Label noise", type: "select", value: "0.15", options: [{ value: "0", label: "0%" }, { value: "0.15", label: "15%" }, { value: "0.3", label: "30%" }] },
    { name: "decay", label: "Weight decay", type: "select", value: "0", options: [{ value: "0", label: "Off" }, { value: "0.2", label: "On" }] },
    { name: "init", label: "Initialisation", type: "select", value: "scaled", options: [{ value: "scaled", label: "Scaled (He)" }, { value: "zeros", label: "All zeros" }, { value: "large", label: "Too large" }] },
  ],
  setup(params) {
    const lr = Number(params.lr) || 0.01;
    const width = Number(params.width) || 16;
    const noise = Number(params.noise) || 0;
    const decay = Number(params.decay) || 0;
    const init = ["scaled", "zeros", "large"].includes(params.init) ? params.init : "scaled";
    const r = rng(3);
    const train = spirals(100, r);
    train.y = train.y.map((v) => (r.chance(noise) ? 1 - v : v));
    const val = spirals(200, r);
    const net = makeMLP([2, width, width, 1], r, init);
    const hist = [];
    const grids = [];
    const cell = AREA.size / G;
    const step = (DOM[1] - DOM[0]) / G;
    const snapGrid = () => {
      const g = new Float64Array(G * G);
      for (let i = 0; i < G; i++) for (let j = 0; j < G; j++) g[i * G + j] = predict(net, [DOM[0] + (i + 0.5) * step, DOM[0] + (j + 0.5) * step]);
      return g;
    };
    const record = (e) => {
      const tr = lossOn(net, train.X, train.y);
      const va = lossOn(net, val.X, val.y);
      const alive = new Set();
      for (const x of train.X) forwardOne(net, x).slice(1, 3).forEach((a, l) => a.forEach((v, j) => { if (v > 0) alive.add(l * width + j); }));
      hist.push({ e, tr: tr.loss, va: va.loss, acc: va.acc, silent: 2 * width - alive.size });
    };
    record(0);
    grids.push(snapGrid());
    for (let e = 1; e <= EPOCHS; e++) {
      const order = r.shuffle([...Array(train.X.length).keys()]);
      for (let s = 0; s < order.length; s += 32) stepBatch(net, train.X, train.y, order.slice(s, s + 32), lr, decay);
      if (e % 2 === 0) record(e);
      if (e % EVERY === 0) grids.push(snapGrid());
    }
    const top = 1.2;
    const P = plot({ id: "lc", x: 370, y: 16, w: 250, h: 240, xDomain: [0, EPOCHS], yDomain: [0, top], xLabel: "epoch", yLabel: "loss", xTicks: [0, 50, 100, 150, 200], yTicks: [0, 0.4, 0.8, 1.2] });
    const clampL = (v) => Math.min(top, Number.isFinite(v) ? v : top);
    const draw = ({ k }) => {
      const out = [];
      const g = grids[k];
      for (let i = 0; i < G; i++) {
        for (let j = 0; j < G; j++) {
          out.push({ k: "cell", id: `g${i}-${j}`, x: AREA.x + i * cell, y: AREA.y + AREA.size - (j + 1) * cell, w: cell, h: cell, value: (2 * g[i * G + j] - 1) * 0.5, scale: "div" });
        }
      }
      train.X.forEach(([a, b], i) => out.push({ k: "dot", id: `p${i}`, x: sx(a), y: sy(b), r: 3.5, shape: train.y[i] ? "circle" : "cross", state: train.y[i] ? "done" : "compare" }));
      out.push(...P.prims);
      const upto = hist.filter((h) => h.e <= k * EVERY);
      const line = (key) => {
        const pts = upto.map((h) => [P.sx(h.e), P.sy(clampL(h[key]))]);
        while (pts.length < hist.length) pts.push(pts[pts.length - 1]);
        return pts;
      };
      out.push({ k: "path", id: "tr", points: line("tr"), state: "active" });
      out.push({ k: "path", id: "va", points: line("va"), state: "compare" });
      const best = upto.reduce((a, h) => (h.va < a.va ? h : a), upto[0]);
      out.push({ k: "dot", id: "best", x: P.sx(best.e), y: P.sy(clampL(best.va)), r: 6, state: "done" });
      return out;
    };
    const rec = new Recorder(draw);
    for (let k = 0; k < grids.length; k++) {
      const e = k * EVERY;
      const upto = hist.filter((h) => h.e <= e);
      const now = upto[upto.length - 1];
      const best = upto.reduce((a, h) => (h.va < a.va ? h : a), upto[0]);
      const numbers = `Epoch ${e}: training loss ${fmt(now.tr, 3)}, validation loss ${fmt(now.va, 3)}, ${Math.round(now.acc * 100)}% of validation points right.`;
      let cap;
      if (k === 0) cap = init === "zeros"
        ? "Every weight starts at exactly 0. Every hidden neuron computes the same thing (nothing), so they all get the same gradient, which here is 0. Press Play and watch nothing happen."
        : `Epoch 0: random weights, so the shading (the network's guess at each spot) is meaningless. ${train.X.length} training points${noise ? `, about ${Math.round(noise * 100)}% of them with the wrong label` : ""}; 200 clean validation points are held back.`;
      else if (init === "zeros") cap = `${numbers} With zero weights no gradient comes back to the hidden layers. Only the last bias can move, so the network gives the same answer for every point. This is why weights start random.`;
      else if (lr >= 1) cap = `${numbers} The steps are far too large: ${now.silent} of the ${2 * width} hidden neurons now output 0 for every training point, and a dead ReLU passes back no gradient.`;
      else if (init === "large" && k < 5) cap = `Epoch ${e}: the starting weights were too large, so the outputs are huge and confidently wrong; the loss starts far above 1 and jumps around.`;
      else if (now.e - best.e >= 40 && now.tr < best.tr - 0.03) cap = `Epoch ${e}: validation loss has risen for ${now.e - best.e} epochs while training loss keeps falling. The network is fitting ${noise ? "the wrong labels" : "single points and not the pattern"}. Early stopping would keep the weights from epoch ${best.e}.`;
      else if (k === grids.length - 1 && now.tr > 0.3) cap = `Epoch ${e}: training loss is still ${fmt(now.tr, 2)}. ${init === "large" ? "The starting weights were too large, and 200 epochs have not repaired that." : lr <= 0.001 ? "The steps are small, and the loss is still on its way down." : width <= 4 ? "Four neurons per layer cannot bend the boundary round the spirals: the network underfits." : `It can get much lower only by memorising, because about ${Math.round(noise * 100)}% of the labels are wrong.${decay ? " Weight decay holds the network back from that. Compare the validation loss without it." : ""}`}`;
      else cap = `${numbers} ${now.acc >= 0.9 ? "The boundary curls round the spirals." : now.acc >= 0.65 ? "The boundary follows part of the spirals." : "That is little better than guessing."}`;
      rec.snap(cap, { k, line: k === 0 ? 1 : now.e - best.e >= 40 ? 5 : 4, panels: [{ label: "epoch", value: e }, { label: "training loss", value: fmt(now.tr, 3) }, { label: "validation loss", value: fmt(now.va, 3) }, { label: "best epoch so far", value: best.e }] });
    }
    return { state: null, frames: rec.frames };
  },
};
