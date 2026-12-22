// The gradient of one layer's weights. Four examples, two features, three
// classes, the same numbers as the page's program: blame on every score,
// then each weight's slope as a dot product of a column of X and a column of
// the blame, which is X.T @ E.
import { Recorder } from "./engine.js";
import { fmt, grid, matmul, softmax, transpose } from "./ml-common.js";

const X = [[1, 2], [2, 0], [-1, 1], [0, -2]];
const ANS = [0, 1, 0, 2];
const Y = ANS.map((a) => [0, 1, 2].map((k) => (k === a ? 1 : 0)));
const WEIGHTS = {
  zero: [[0, 0, 0], [0, 0, 0]],
  mid: [[0.2, 1, -0.5], [1, -0.5, -1]],
};

export default {
  title: "Where X.T @ E comes from",
  size: [700, 330],
  layout: "wide",
  legend: [["active", "input feature j"], ["compare", "blame on score k"], ["path", "the slope of W[j, k]"]],
  code: ["P = softmax(X @ W)", "E = (P - Y) / n", "slope of W[j,k] =", "  Σᵢ X[i,j] · E[i,k]", "all at once: X.T @ E"],
  fields: [{ name: "weights", label: "Weights", type: "select", value: "zero", options: [{ value: "zero", label: "All zero (first step)" }, { value: "mid", label: "Partly trained" }] }],
  runLabel: "Restart",
  setup(params) {
    const W = WEIGHTS[params.weights] || WEIGHTS.zero;
    const P = matmul(X, W).map((row) => softmax(row));
    const E = P.map((row, i) => row.map((p, k) => (p - Y[i][k]) / X.length));
    const G = matmul(transpose(X), E);
    const st = { stage: 0, j: -1, k: -1, done: 0 };
    const size = 48;
    const draw = () => {
      const scene = [...grid("X", X, { x: 20, y: 50, size, label: (_i, _j, v) => fmt(v, 0), title: "X (4, 2)", state: (_i, j) => (j === st.j ? "active" : undefined) })];
      if (st.stage === 0) scene.push(...grid("M", P, { x: 180, y: 50, size, label: (_i, _k, v) => fmt(v, 2), title: "P (4, 3)", state: () => "path" }), ...grid("Y", Y, { x: 390, y: 50, size, label: (_i, _k, v) => fmt(v, 0), title: "Y, the truth (4, 3)", state: (_i, _k, v) => (v ? "done" : undefined) }));
      if (st.stage >= 1) scene.push(...grid("M", E, { x: 180, y: 50, size, label: (_i, _k, v) => fmt(v, 2), title: "E = (P − Y) / 4", state: (_i, k) => (k === st.k ? "compare" : undefined) }));
      if (st.stage >= 2) {
        const shown = G.map((row, j) => row.map((v, k) => (j * 3 + k < st.done ? v : null)));
        scene.push(...grid("G", shown, { x: 420, y: 50, size: 60, label: (_j, _k, v) => (v == null ? "?" : fmt(v, 2)), title: "slope of W (2, 3)", state: (j, k, v) => (j === st.j && k === st.k ? "path" : v == null ? "muted" : "done") }));
      }
      if (st.j >= 0) {
        const terms = X.map((row, i) => `${fmt(row[st.j], 0)}×${E[i][st.k] < 0 ? `(${fmt(E[i][st.k], 2)})` : fmt(E[i][st.k], 2)}`).join(" + ");
        scene.push({ k: "text", id: "sum", x: 20, y: 294, text: `${terms} = ${fmt(G[st.j][st.k], 3)}`, size: 15, variant: "mono", anchor: "start", state: "path" });
      }
      return scene;
    };
    const rec = new Recorder(draw);
    rec.snap(`Forward pass done. Each row is one example: its two inputs, the three probabilities the layer gave, and the truth.${params.weights === "zero" ? " With all weights at zero every class gets a third." : ""}`, { line: 1 });
    st.stage = 1;
    rec.snap("Prediction minus truth, divided by the 4 examples, is the slope of the loss for every score. Negative means the score should have been higher. This is the blame each score carries.", { line: 2 });
    st.stage = 2;
    [0, 1].forEach((j) =>
      [0, 1, 2].forEach((k) => {
        Object.assign(st, { j, k, done: j * 3 + k + 1 });
        const v = G[j][k];
        rec.snap(`W[${j}, ${k}] connects feature ${j} to score ${k}, so it is responsible for column ${k} of the blame, in proportion to column ${j} of the inputs. Multiply the two columns pair by pair and add: ${fmt(v, 3)}. ${Math.abs(v) < 0.005 ? "It hardly matters right now." : v < 0 ? "Negative: raise this weight." : "Positive: lower this weight."}`, { line: 4, vars: { j, k } });
      }),
    );
    Object.assign(st, { j: -1, k: -1 });
    rec.snap("Every entry was a column of X dotted with a column of E. A table of dot products is a matrix product, and turning X's columns into rows makes it X.T @ E. The result has exactly the shape of W: one slope per weight.", { line: 5 });
    return { state: null, frames: rec.frames };
  },
};
