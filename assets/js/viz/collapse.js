// Self-supervised learning on a circle: real gradient descent on the angles of
// sixteen points (eight photos, two views each) under one of two losses.
import { Recorder, rng } from "./engine.js";
import { fmt, label, mean, num, softmax } from "./ml-common.js";

const PAIRS = 8;
const CX = 200;
const CY = 200;
const R = 150;

function gradient(a, loss, temp) {
  const n = a.length;
  const g = a.map(() => 0);
  if (loss === "agree") {
    // half of (1 - cosine) for each pair, plus the pull a network's shared weights
    // give: when one point moves, all its neighbours move with it
    const mx = mean(a.map(Math.cos));
    const my = mean(a.map(Math.sin));
    a.forEach((v, i) => {
      g[i] = Math.sin(v - a[i ^ 1]) + 0.35 * (Math.sin(v) * mx - Math.cos(v) * my);
    });
    return g;
  }
  for (let i = 0; i < n; i++) {
    const others = [...Array(n).keys()].filter((j) => j !== i);
    const p = softmax(others.map((j) => Math.cos(a[i] - a[j]) / temp));
    others.forEach((j, k) => {
      const c = ((j === (i ^ 1) ? 1 : 0) - p[k]) / temp / n; // minus this, times the slope of cos
      const slope = Math.sin(a[i] - a[j]);
      g[i] += c * slope;
      g[j] -= c * slope;
    });
  }
  return g;
}

export default {
  title: "Agree, without all becoming the same",
  size: [760, 400],
  layout: "wide",
  legend: [["path", "one view"], ["compare", "the other view of the same photo"]],
  fields: [
    { name: "loss", label: "Loss", type: "select", value: "agree", options: [{ value: "agree", label: "Views must agree" }, { value: "twin", label: "Pick out your twin" }] },
    { name: "temp", label: "Temperature", type: "range", min: 0.05, max: 1.5, step: 0.05, value: 0.2, live: true, when: { loss: "twin" }, format: (v) => fmt(Number(v)) },
  ],
  setup(params) {
    const r = rng(5);
    const temp = num(params.temp, 0.2, 0.05, 2);
    const twin = params.loss === "twin";
    let a = Array.from({ length: PAIRS * 2 }, () => r.uniform(0, 2 * Math.PI));
    const history = [];
    const stats = () => {
      const mx = mean(a.map(Math.cos));
      const my = mean(a.map(Math.sin));
      const gap = mean(Array.from({ length: PAIRS }, (_, i) => Math.abs(Math.atan2(Math.sin(a[2 * i] - a[2 * i + 1]), Math.cos(a[2 * i] - a[2 * i + 1])))));
      const mid = Array.from({ length: PAIRS }, (_, i) => Math.atan2(Math.sin(a[2 * i]) + Math.sin(a[2 * i + 1]), Math.cos(a[2 * i]) + Math.cos(a[2 * i + 1]))).sort((p, q) => p - q);
      const room = Math.min(...mid.map((v, i) => (i ? v - mid[i - 1] : v + 2 * Math.PI - mid[PAIRS - 1])));
      return { room: (room * 180) / Math.PI, spread: 1 - Math.hypot(mx, my), gap: (gap * 180) / Math.PI };
    };
    const rec = new Recorder(() => {
      const out = [{ k: "path", id: "ring", points: Array.from({ length: 73 }, (_, i) => [CX + R * Math.cos((i * Math.PI) / 36), CY + R * Math.sin((i * Math.PI) / 36)]), state: "muted", width: 1.5 }];
      const at = (v, rad = R) => [CX + rad * Math.cos(v), CY + rad * Math.sin(v)];
      for (let i = 0; i < PAIRS; i++) {
        const [p, q] = [at(a[2 * i]), at(a[2 * i + 1])];
        out.push({ k: "path", id: `e${i}`, points: [p, q], state: "muted", width: 1, dashed: true });
      }
      a.forEach((v, i) => {
        const [x, y] = at(v);
        out.push({ k: "node", id: `v${i}`, shape: "circle", x, y, r: 12, label: String((i >> 1) + 1), state: i % 2 ? "compare" : "path" });
      });
      out.push(label("h", 440, 40, "Spread of all the points", { anchor: "start" }));
      out.push(label("h1", 432, 70, "1", { anchor: "end", size: 11, variant: "muted" }), label("h0", 432, 190, "0", { anchor: "end", size: 11, variant: "muted" }));
      out.push({ k: "edge", id: "ax", x1: 440, y1: 190, x2: 730, y2: 190, state: "muted" }, { k: "edge", id: "ay", x1: 440, y1: 70, x2: 440, y2: 190, state: "muted" });
      out.push({ k: "path", id: "sp", points: history.map((h, i) => [440 + (i * 290) / 30, 190 - 120 * h.spread]), state: "active", width: 3 });
      out.push(label("g", 440, 240, "Average angle between twins", { anchor: "start" }));
      out.push(label("g1", 432, 262, "90°", { anchor: "end", size: 11, variant: "muted" }), label("g0", 432, 362, "0°", { anchor: "end", size: 11, variant: "muted" }));
      out.push({ k: "edge", id: "bx", x1: 440, y1: 362, x2: 730, y2: 362, state: "muted" }, { k: "edge", id: "by", x1: 440, y1: 262, x2: 440, y2: 362, state: "muted" });
      out.push({ k: "path", id: "gp", points: history.map((h, i) => [440 + (i * 290) / 30, 362 - Math.min(100, (100 * h.gap) / 90)]), state: "compare", width: 3 });
      return out;
    });
    const lr = twin ? 0.5 * Math.min(1, temp * 2) : 0.09;
    for (let f = 0; f <= 30; f++) {
      const s = stats();
      history.push(s);
      const panels = [{ label: "spread", value: fmt(s.spread), state: s.spread < 0.1 ? "warn" : undefined }, { label: "angle between twins", value: `${fmt(s.gap, 0)}°` }, { label: "closest two photos", value: `${fmt(s.room, 0)}°` }];
      const says = f === 0
        ? "Two views of each photo, scattered round the circle by an untrained network."
        : f < 30
          ? twin ? "Each point is pulled to its twin and pushed from everyone else, hardest from whoever is nearest." : "Each point is pulled to its twin, and a little towards all the others, because all photos share one network. Nothing pushes."
          : twin
            ? s.gap < 12 && s.room > 15 ? "Twins together, photos apart. That is a useful encoder." : "Twins are together, but some photos share almost the same place. At this temperature everyone pushes about equally hard, so neighbours are not pushed apart in particular."
            : "Every pair agrees perfectly, because every photo has the same vector. The loss is zero and the encoder has learned nothing.";
      rec.snap(says, { panels });
      for (let k = 0; k < 10; k++) {
        const g = gradient(a, params.loss, temp);
        a = a.map((v, i) => v - lr * g[i]);
      }
    }
    return { frames: rec.frames };
  },
};
