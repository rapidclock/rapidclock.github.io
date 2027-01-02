// Choosing a network's shape: pick depth, width and activation, and watch a
// real network train on two spirals. The left half shows what it has
// learned; the right half shows how much gradient reaches each layer.
import { Recorder, rng } from "./engine.js";
import { fmt } from "./ml-common.js";
import { forwardOne, lossOn, makeMLP, predict, stepBatch } from "./mlp-core.js";

const EPOCHS = 160;
const EVERY = 10;
const G = 24;
const AREA = { x: 20, y: 34, size: 264 };
const DOM = [-1.25, 1.25];
const BARS = { x: 350, y: 62, w: 270, h: 190 };
const FLOOR = -8; // the bars show powers of ten from 1e-8 up to 1

function spirals(n, r) {
  const X = [];
  const y = [];
  for (let i = 0; i < n; i++) {
    const t = r.uniform(0.5, 3.5);
    const arm = i % 2;
    const a = t * 2 + arm * Math.PI;
    X.push([(t * Math.cos(a)) / 3.5 + r.normal(0, 0.03), (t * Math.sin(a)) / 3.5 + r.normal(0, 0.03)]);
    y.push(arm);
  }
  return { X, y };
}

const sx = (v) => AREA.x + ((v - DOM[0]) / (DOM[1] - DOM[0])) * AREA.size;
const sy = (v) => AREA.y + AREA.size - ((v - DOM[0]) / (DOM[1] - DOM[0])) * AREA.size;
const select = (name, label, value, options) => ({ name, label, type: "select", value, options: options.map(([v, text]) => ({ value: v, label: text })) });

// Share of hidden ReLU neurons that output 0 for every training point.
function deadShare(net, X) {
  const hidden = net.sizes.slice(1, -1);
  const alive = hidden.map((n) => new Uint8Array(n));
  for (const x of X) {
    const acts = forwardOne(net, x);
    hidden.forEach((n, l) => {
      for (let j = 0; j < n; j++) if (acts[l + 1][j] > 0) alive[l][j] = 1;
    });
  }
  const total = hidden.reduce((s, n) => s + n, 0);
  return 1 - alive.reduce((s, layer) => s + layer.reduce((t, v) => t + v, 0), 0) / total;
}

export default {
  title: "Choose the layers",
  size: [640, 320],
  layout: "wide",
  legend: [["path", "gradient reaching a hidden layer"], ["done", "gradient at the output layer"], ["warn", "below 0.00001"]],
  fields: [
    select("depth", "Hidden layers", "2", [["1", "1"], ["2", "2"], ["4", "4"], ["8", "8"]]),
    select("width", "Neurons per layer", "16", [["2", "2"], ["4", "4"], ["8", "8"], ["16", "16"], ["32", "32"]]),
    select("act", "Activation", "relu", [["relu", "ReLU"], ["tanh", "tanh"], ["sigmoid", "Sigmoid"], ["none", "None"]]),
    select("lr", "Learning rate", "0.01", [["0.001", "0.001"], ["0.003", "0.003"], ["0.01", "0.01"], ["0.1", "0.1"]]),
  ],
  runLabel: "Train",
  setup(params) {
    const depth = Number(params.depth) || 2;
    const width = Number(params.width) || 16;
    const act = ["relu", "tanh", "sigmoid", "none"].includes(params.act) ? params.act : "relu";
    const lr = Number(params.lr) || 0.01;
    const r = rng(5);
    const train = spirals(160, r);
    const val = spirals(200, r);
    const sizes = [2, ...Array(depth).fill(width), 1];
    const count = sizes.slice(1).reduce((s, n, i) => s + (sizes[i] + 1) * n, 0);
    const net = makeMLP(sizes, r, "scaled", act);
    const step = (DOM[1] - DOM[0]) / G;
    const cell = AREA.size / G;
    const shots = [];
    let grads = null;
    const shoot = (epoch) => {
      const g = new Float64Array(G * G);
      for (let i = 0; i < G; i++) for (let j = 0; j < G; j++) g[i * G + j] = predict(net, [DOM[0] + (i + 0.5) * step, DOM[0] + (j + 0.5) * step]);
      shots.push({ epoch, g, grads, loss: lossOn(net, train.X, train.y).loss, acc: lossOn(net, val.X, val.y).acc, dead: act === "relu" ? deadShare(net, train.X) : null });
    };
    for (let e = 0; e <= EPOCHS; e++) {
      const order = r.shuffle([...Array(train.X.length).keys()]);
      const sums = new Array(sizes.length - 1).fill(0);
      let batches = 0;
      // Epoch 0 is a rehearsal at rate 0, to measure the first gradients.
      for (let s = 0; s < order.length; s += 32) {
        stepBatch(net, train.X, train.y, order.slice(s, s + 32), e ? lr : 0).forEach((v, l) => (sums[l] += v));
        batches++;
      }
      if (e === 0) {
        for (const store of [net.m, net.v]) for (const part of [store.W, store.b]) part.forEach((v) => v.fill(0));
        net.t = 0;
      }
      grads = sums.map((v) => v / batches);
      if (e % EVERY === 0) shoot(e);
    }
    const layers = sizes.length - 1;
    const gap = 6;
    const bw = (BARS.w - gap * (layers - 1)) / layers;
    const draw = ({ k }) => {
      const shot = shots[k];
      const out = [];
      for (let i = 0; i < G; i++) {
        for (let j = 0; j < G; j++) out.push({ k: "cell", id: `g${i}-${j}`, x: AREA.x + i * cell, y: AREA.y + AREA.size - (j + 1) * cell, w: cell, h: cell, value: (2 * shot.g[i * G + j] - 1) * 0.5, scale: "div" });
      }
      train.X.forEach(([a, b], i) => out.push({ k: "dot", id: `p${i}`, x: sx(a), y: sy(b), r: 3, shape: train.y[i] ? "circle" : "cross", state: train.y[i] ? "done" : "compare" }));
      out.push({ k: "text", id: "lt", x: AREA.x, y: 18, text: "What the network says", anchor: "start", size: 13 });
      out.push({ k: "text", id: "rt", x: BARS.x, y: 18, text: "Gradient per layer", anchor: "start", size: 13 });
      for (const p of [0, -2, -4, -6, -8]) {
        const y = BARS.y + BARS.h * (p / FLOOR);
        out.push({ k: "edge", id: `t${p}`, x1: BARS.x, y1: y, x2: BARS.x + BARS.w, y2: y, state: "ghost" });
        out.push({ k: "text", id: `tl${p}`, x: BARS.x - 6, y, text: p === 0 ? "1" : `10${{ "-2": "⁻²", "-4": "⁻⁴", "-6": "⁻⁶", "-8": "⁻⁸" }[p]}`, size: 11, variant: "muted", anchor: "end" });
      }
      shot.grads.forEach((v, l) => {
        const log = Math.max(FLOOR, Math.min(0, Math.log10(Math.max(v, 1e-12))));
        const h = Math.max(2, BARS.h * (1 - log / FLOOR));
        const last = l === layers - 1;
        out.push({ k: "box", id: `b${l}`, x: BARS.x + l * (bw + gap), y: BARS.y + BARS.h - h, w: bw, h, state: last ? "done" : v < 1e-5 ? "warn" : "path" });
        out.push({ k: "text", id: `bl${l}`, x: BARS.x + l * (bw + gap) + bw / 2, y: BARS.y + BARS.h + 14, text: last ? "out" : String(l + 1), size: 12, variant: "muted" });
      });
      out.push({ k: "text", id: "ax", x: BARS.x + BARS.w / 2, y: BARS.y + BARS.h + 36, text: "layer", size: 12, variant: "muted" });
      return out;
    };
    const rec = new Recorder(draw);
    shots.forEach((shot, k) => {
      const first = shot.grads[0];
      const last = shot.grads[layers - 1];
      const pct = Math.round(shot.acc * 100);
      let cap;
      if (k === 0) {
        cap = `Before training: ${depth} hidden layer${depth > 1 ? "s" : ""} of ${width}, ${count.toLocaleString("en-GB")} parameters. ${last / first > 1000 ? "Look at the bars: almost no gradient reaches the first layers." : "Every layer gets a usable gradient."}`;
      } else if (k < shots.length - 1) {
        cap = `Epoch ${shot.epoch}: training loss ${fmt(shot.loss, 3)}, ${pct}% of the validation points right.`;
      } else if (act === "none") {
        cap = `Done at ${pct}%. With no activation, ${depth} layer${depth > 1 ? "s" : ""} of weighted sums make one weighted sum, so the border is a straight line at any depth and width.`;
      } else if (shot.acc >= 0.97) {
        cap = `Done: ${pct}% of the validation points right with ${count.toLocaleString("en-GB")} parameters. Try to get there with fewer, or change the learning rate and see whether this shape still wins.`;
      } else if (act === "sigmoid" && depth >= 4) {
        cap = `Done at ${pct}%. The sigmoid's slope is never above 0.25, and one such factor is multiplied in at every layer, on the way forward and on the way back. Compare ReLU or tanh.`;
      } else if (shot.dead > 0.5) {
        cap = `Done at ${pct}%. ${Math.round(shot.dead * 100)}% of the ReLU neurons output 0 for every training point and pass back no gradient. ${width <= 2 ? "With so few neurons per layer, a whole layer can easily fall silent." : "The learning rate is too high."}`;
      } else if (width <= 4) {
        cap = `Done at ${pct}%. ${width} neurons make only ${width} bends per layer, and this network underfits. Try another learning rate first. If that does not help, add neurons.`;
      } else if (lr <= 0.003) {
        cap = `Done at ${pct}%, and still improving slowly. Do not blame the shape yet: raise the learning rate first.`;
      } else {
        cap = `Done at ${pct}%, training loss ${fmt(shot.loss, 2)}. Before you change the shape, try another learning rate.`;
      }
      const panels = [{ label: "parameters", value: count.toLocaleString("en-GB") }, { label: "epoch", value: shot.epoch }, { label: "training loss", value: fmt(shot.loss, 3) }, { label: "validation accuracy", value: `${pct}%` }];
      if (shot.dead !== null) panels.push({ label: "dead neurons", value: `${Math.round(shot.dead * 100)}%`, state: shot.dead > 0.5 ? "warn" : undefined });
      rec.snap(cap, { k, panels });
    });
    return { state: null, frames: rec.frames };
  },
};
