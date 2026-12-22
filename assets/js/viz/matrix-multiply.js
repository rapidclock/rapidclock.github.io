// Matrix multiplication one cell at a time: each entry of the result is the
// dot product of a row of A and a column of B. Shapes that do not line up
// say why. The default is the page's films times two people.
import { Recorder } from "./engine.js";
import { dot, fmt, grid, matmul } from "./ml-common.js";

const FILMS = [[0.9, 0.1, 0.1], [1.0, 0.1, 0.0], [0.0, 0.9, 0.7]];
const PEOPLE_T = [[0.8, 0.1], [0.0, 0.9], [0.3, 0.6]];
const NUMS = [[2, 0, 1, 3], [1, 3, 0, 2], [0, 1, 2, 1]];
const make = (shape, shift) => {
  const [r, c] = shape.split("x").map(Number);
  return Array.from({ length: r }, (_, i) => Array.from({ length: c }, (_, j) => NUMS[(i + shift) % 3][(j + shift) % 4]));
};
const SHAPES = ["1x3", "2x3", "3x2", "3x3"].map((v) => ({ value: v, label: `(${v.replace("x", ", ")})` }));

export default {
  title: "Matrix multiplication, one cell at a time",
  size: [680, 300],
  layout: "wide",
  legend: [["active", "row of A"], ["compare", "column of B"], ["done", "finished entry"]],
  code: ["for each row i of A:", "  for each column j of B:", "    C[i][j] = row i · column j"],
  fields: [
    { name: "what", label: "Multiply", type: "select", value: "films", options: [{ value: "films", label: "Films @ people" }, { value: "own", label: "Pick the shapes" }] },
    { name: "a", label: "Shape of A", type: "select", value: "2x3", options: SHAPES, when: { what: "own" } },
    { name: "b", label: "Shape of B", type: "select", value: "3x2", options: SHAPES, when: { what: "own" } },
  ],
  setup(params) {
    const films = params.what !== "own";
    const A = films ? FILMS : make(params.a || "2x3", 0);
    const B = films ? PEOPLE_T : make(params.b || "3x2", 1);
    const ok = A[0].length === B.length;
    const C = ok ? matmul(A, B) : null;
    const digits = films ? 2 : 0;
    const size = 46;
    const st = { i: -1, j: -1, done: 0 };
    const cell = (_i, _j, v) => fmt(v, films ? 1 : 0);
    const xA = 24;
    const xB = xA + A[0].length * (size + 4) + 46;
    const xC = xB + B[0].length * (size + 4) + 46;
    const mid = 40 + (Math.max(A.length, B.length) * (size + 4)) / 2;
    const draw = () => {
      const scene = [
        ...grid("A", A, { x: xA, y: 46, size, label: cell, title: `A ${`(${A.length}, ${A[0].length})`}`, state: (i) => (i === st.i ? "active" : undefined) }),
        { k: "text", id: "at", x: xB - 24, y: mid, text: "@", size: 20, variant: "mono" },
        ...grid("B", B, { x: xB, y: 46, size, label: cell, title: `B ${`(${B.length}, ${B[0].length})`}`, state: (_i, j) => (j === st.j ? "compare" : undefined) }),
      ];
      if (!ok) return scene;
      scene.push({ k: "text", id: "eq", x: xC - 24, y: mid, text: "=", size: 20, variant: "mono" });
      const shown = C.map((row, i) => row.map((v, j) => (i * row.length + j < st.done ? v : null)));
      scene.push(...grid("C", shown, { x: xC, y: 46, size: 52, label: (_i, _j, v) => (v == null ? "?" : fmt(v, digits)), title: `C (${C.length}, ${C[0].length})`, state: (i, j, v) => (i === st.i && j === st.j ? "path" : v == null ? "muted" : "done") }));
      if (st.i >= 0) {
        const terms = A[st.i].map((a, k) => `${fmt(a, films ? 1 : 0)}×${fmt(B[k][st.j], films ? 1 : 0)}`).join(" + ");
        scene.push({ k: "text", id: "sum", x: 24, y: 262, text: `${terms} = ${fmt(C[st.i][st.j], digits)}`, size: 17, variant: "mono", anchor: "start", state: "path" });
      }
      return scene;
    };
    const rec = new Recorder(draw);
    if (!ok) {
      rec.snap(`A row of A has ${A[0].length} numbers and a column of B has ${B.length}. A dot product needs two lists of the same length, so there is nothing to compute. NumPy raises an error here. The two inner sizes, ${A[0].length} and ${B.length}, must match.`, { line: 3 });
      return { state: null, frames: rec.frames };
    }
    rec.snap(
      films
        ? "A has one row per film: action, romance, comedy. B has one column per person: you and a friend. Every entry of the answer will be one film scored for one person."
        : `The inner sizes match: ${A[0].length} and ${B.length}. The answer has A's rows and B's columns, (${A.length}, ${B[0].length}).`,
      { line: 1 },
    );
    A.forEach((row, i) =>
      B[0].forEach((_, j) => {
        Object.assign(st, { i, j, done: i * B[0].length + j + 1 });
        const col = B.map((r) => r[j]);
        rec.snap(`Entry (${i}, ${j}): slide along row ${i} of A and down column ${j} of B, multiply the pairs and add. The dot product is ${fmt(dot(row, col), digits)}.`, { line: 3, vars: { i, j } });
      }),
    );
    Object.assign(st, { i: -1, j: -1 });
    rec.snap(`${C.length * C[0].length} dot products, none of which needed any other. That independence is why a GPU can compute them all at once.`, { line: 3 });
    return { state: null, frames: rec.frames };
  },
};
