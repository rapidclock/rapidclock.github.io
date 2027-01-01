// One neuron taken apart: multiply, add, bend. Every dial is a slider, and the
// plot on the right shows where this evening lands on the bend.
import { Recorder, plot } from "./engine.js";
import { arrow, fmt, label, linspace, num, sigmoid } from "./ml-common.js";

const BENDS = {
  sigmoid: { name: "Sigmoid", f: sigmoid, dom: [0, 1], ticks: [0, 0.5, 1] },
  relu: { name: "ReLU", f: (z) => Math.max(0, z), dom: [0, 6], ticks: [0, 3, 6] },
  step: { name: "Step (yes or no)", f: (z) => (z > 0 ? 1 : 0), dom: [0, 1], ticks: [0, 1] },
  none: { name: "None", f: (z) => z, dom: [-6, 6], ticks: [-6, 0, 6] },
};

const slider = (name, text, min, max, step, value) => ({ name, label: text, type: "range", min, max, step, value, live: true });

export default {
  title: "Inside one neuron",
  size: [720, 330],
  layout: "wide",
  legend: [["path", "what each input contributes"], ["active", "the sum"], ["done", "the output"]],
  fields: [
    slider("rain", "rain", 0, 3, 0.5, 2),
    slider("head", "head start", 0, 3, 0.5, 1),
    slider("w1", "weight on rain", -3, 3, 0.1, 1.5),
    slider("w2", "weight on head start", -3, 3, 0.1, -1),
    slider("b", "bias", -4, 4, 0.1, -1.5),
    { name: "bend", label: "Bend", type: "select", value: "sigmoid", options: Object.entries(BENDS).map(([value, x]) => ({ value, label: x.name })) },
  ],
  setup(params) {
    const B = BENDS[params.bend] || BENDS.sigmoid;
    const [r, h] = [num(params.rain, 2, 0, 3), num(params.head, 1, 0, 3)];
    const [w1, w2, b] = [num(params.w1, 1.5, -3, 3), num(params.w2, -1, -3, 3), num(params.b, -1.5, -4, 4)];
    const [p1, p2] = [w1 * r, w2 * h];
    const z = p1 + p2 + b;
    const a = B.f(z);
    const rec = new Recorder(() => {
      const box = (id, x, y, text, sub, state, w = 92) => ({ k: "node", id, shape: "rect", x, y, w, h: 38, label: text, sub, state });
      const out = [
        label("h1", 62, 26, "inputs", { variant: "muted" }),
        label("h2", 190, 26, "multiply", { variant: "muted" }),
        label("h3", 310, 26, "add", { variant: "muted" }),
        label("h4", 412, 26, "bend", { variant: "muted" }),
        box("r", 62, 80, fmt(r, 1), "rain"),
        box("h", 62, 180, fmt(h, 1), "head start"),
        box("m1", 190, 80, fmt(p1, 2), `× ${fmt(w1, 1)}`, "path", 80),
        box("m2", 190, 180, fmt(p2, 2), `× ${fmt(w2, 1)}`, "path", 80),
        box("bb", 190, 270, fmt(b, 1), "bias", "path", 80),
        { k: "node", id: "z", x: 310, y: 150, r: 28, label: fmt(z, 2), sub: "z", state: "active" },
        { k: "node", id: "a", x: 412, y: 150, r: 28, label: fmt(a, 2), sub: "output", state: "done" },
        arrow("e1", 108, 80, 150, 80),
        arrow("e2", 108, 180, 150, 180),
        arrow("e3", 230, 84, 288, 132),
        arrow("e4", 230, 178, 284, 160),
        arrow("e5", 230, 264, 294, 174),
        arrow("e6", 338, 150, 384, 150),
      ];
      const P = plot({ id: "p", x: 500, y: 60, w: 190, h: 190, xDomain: [-6, 6], yDomain: B.dom, xTicks: [-6, 0, 6], yTicks: B.ticks, xLabel: "the sum, z", yLabel: "the output" });
      out.push(...P.prims);
      const zs = params.bend === "step" ? [-6, -0.001, 0.001, 6] : linspace(-6, 6, 61);
      out.push({ k: "path", id: "curve", points: zs.map((v) => [P.sx(v), P.sy(B.f(v))]), width: 3, state: "muted" });
      const zz = Math.max(-6, Math.min(6, z));
      out.push({ k: "path", id: "drop", points: [[P.sx(zz), P.sy(B.dom[0])], [P.sx(zz), P.sy(B.f(zz))]], dashed: true, width: 1.5, state: "active" });
      out.push({ k: "dot", id: "pt", x: P.sx(zz), y: P.sy(B.f(zz)), r: 7, state: "done" });
      return out;
    });
    const tip = Math.abs(w1) > 0.05 ? -(b + p2) / w1 : null;
    const lean = tip == null
      ? "With no weight on rain, the rain makes no difference at all."
      : tip < -1e-9 || tip > 3 + 1e-9
        ? `With this head start, the sum is ${z > 0 ? "above" : "below"} 0 for every rain from 0 to 3. The neuron never tips.`
        : `With this head start, the sum crosses 0 at a rain of ${fmt(tip, 2)}. That is the neuron's tipping point.`;
    rec.snap(`${fmt(w1, 1)} × ${fmt(r, 1)} gives ${fmt(p1, 2)}, and ${fmt(w2, 1)} × ${fmt(h, 1)} gives ${fmt(p2, 2)}. With the bias of ${fmt(b, 1)} the sum is ${fmt(z, 2)}, and the bend turns that into ${fmt(a, 2)}. ${lean}`, {
      panels: [{ label: "z", value: fmt(z, 2) }, { label: "output", value: fmt(a, 3) }],
    });
    return { state: null, frames: rec.frames };
  },
};
