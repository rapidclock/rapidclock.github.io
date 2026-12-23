// The forward pass and its mirror image as blocks whose sides are the array
// sizes. Each backward line has the shape of its forward partner.
import { Recorder } from "./engine.js";
import { label, num } from "./ml-common.js";

const LINES = {
  forward: ["Z1 = X @ W1 + b1", "H = relu(Z1)", "Z2 = H @ W2 + b2"],
  backward: ["d_Z2 = (P - Y) / n", "d_W2 = H.T @ d_Z2", "d_b2 = d_Z2.sum(axis=0)", "d_H = d_Z2 @ W2.T", "d_Z1 = d_H * (Z1 > 0)", "d_W1 = X.T @ d_Z1", "d_b1 = d_Z1.sum(axis=0)"],
};

export default {
  title: "Every backward array has a forward twin",
  size: [760, 380],
  layout: "wide",
  legend: [["active", "being multiplied"], ["path", "the result"], ["compare", "blame, already known"]],
  code: LINES,
  fields: [
    { name: "n", label: "examples", type: "range", min: 1, max: 8, value: 5 },
    { name: "i", label: "inputs", type: "range", min: 1, max: 8, value: 4 },
    { name: "h", label: "hidden neurons", type: "range", min: 1, max: 8, value: 6 },
    { name: "o", label: "outputs", type: "range", min: 1, max: 8, value: 3 },
  ],
  runLabel: "Restart",
  setup(params) {
    const [n, i, h, o] = ["n", "i", "h", "o"].map((k, q) => Math.round(num(params[k], [5, 4, 6, 3][q], 1, 8)));
    const SHAPE = { X: [n, i], W1: [i, h], Z1: [n, h], H: [n, h], W2: [h, o], Z2: [n, o] };
    const spot = { X: 60, W1: 190, Z1: 320, H: 440, W2: 560, Z2: 690 };
    const known = new Set(["X", "W1", "W2"]);
    let lit = [];
    let res = null;
    let sum = "";
    const block = (name, base, cy) => {
      const [r, c] = SHAPE[base];
      const [w, hh] = [10 + c * 10, 10 + r * 10];
      const on = known.has(name);
      const state = name === res ? "path" : lit.includes(name) ? "active" : !on ? "ghost" : name.startsWith("d_") ? "compare" : undefined;
      return [
        { k: "box", id: name, x: spot[base] - w / 2, y: cy - hh / 2, w, h: hh, state, variant: on ? undefined : "outline", opacity: on ? 1 : 0.35 },
        label(`${name}-t`, spot[base], cy - 58, name, { variant: "mono", state: on ? undefined : "muted" }),
        label(`${name}-s`, spot[base], cy + 62, `(${r}, ${c})`, { variant: "mono", size: 12, state: on ? undefined : "muted" }),
      ];
    };
    const rec = new Recorder(() => {
      const out = [label("fw", 14, 22, "forward, left to right", { anchor: "start", variant: "muted" }), label("bw", 14, 188, "backward, right to left", { anchor: "start", variant: "muted" })];
      Object.keys(SHAPE).forEach((k) => out.push(...block(k, k, 100)));
      Object.keys(SHAPE).filter((k) => k !== "X").forEach((k) => out.push(...block(`d_${k}`, k, 266)));
      out.push({ k: "text", id: "sum", x: 380, y: 362, text: sum, size: 16, variant: "mono", state: "path" });
      return out;
    });
    const S = (a) => `(${a.join(", ")})`;
    const step = (code, line, inputs, result, caption, text) => {
      lit = inputs;
      res = result;
      if (result) known.add(result);
      sum = text;
      rec.snap(caption, { code, line });
    };
    step("forward", null, [], null, "Each block is an array. Its height is the number of rows, its width the number of columns. The inputs and the two weight matrices are known.", "");
    step("forward", 1, ["X", "W1"], "Z1", "Every example meets every hidden neuron. The two inner sizes match and disappear.", `${S(SHAPE.X)} @ ${S(SHAPE.W1)} = ${S(SHAPE.Z1)}`);
    step("forward", 2, ["Z1"], "H", "The bend works on each number alone, so the shape stays the same.", `relu ${S(SHAPE.Z1)} = ${S(SHAPE.H)}`);
    step("forward", 3, ["H", "W2"], "Z2", "The same move again gives a row of scores for each example.", `${S(SHAPE.H)} @ ${S(SHAPE.W2)} = ${S(SHAPE.Z2)}`);
    step("backward", 1, ["Z2"], "d_Z2", "The loss gives the first blame: one number for each score, so it has the shape of the scores.", `d_Z2 is ${S(SHAPE.Z2)}, like Z2`);
    step("backward", 2, ["H", "d_Z2"], "d_W2", "What came in, times the blame where it led. H lies on its side so that the examples meet and are summed.", `${S([h, n])} @ ${S(SHAPE.Z2)} = ${S(SHAPE.W2)}, like W2`);
    step("backward", 4, ["d_Z2", "W2"], "d_H", "Hand the blame back through the same weights. Now the outputs meet and are summed: that is adding up the routes.", `${S(SHAPE.Z2)} @ ${S([o, h])} = ${S(SHAPE.H)}, like H`);
    step("backward", 5, ["d_H", "Z1"], "d_Z1", "Through the bend: each number alone, times 1 or 0. The shape stays the same.", `${S(SHAPE.H)} * ${S(SHAPE.Z1)} = ${S(SHAPE.Z1)}, like Z1`);
    step("backward", 6, ["X", "d_Z1"], "d_W1", "And the first rule once more, one layer down. Every blame array has turned out the size of its twin above.", `${S([i, n])} @ ${S(SHAPE.Z1)} = ${S(SHAPE.W1)}, like W1`);
    return { state: null, frames: rec.frames };
  },
};
