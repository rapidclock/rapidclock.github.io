// A line with two dials and the loss it earns. Dials mode: drag w and b and
// watch the errors and their squares. Loop mode: step through the sum that
// the big sigma stands for, one flat at a time. Same three flats as the page.
import { Recorder, plot } from "./engine.js";
import { fmt, num, sum } from "./ml-common.js";

const X = [30, 50, 80];
const Y = [600, 1000, 1400];
const COLS = [
  { key: "i", label: "i", x: 372 },
  { key: "yhat", label: "ŷᵢ", x: 424 },
  { key: "y", label: "yᵢ", x: 484 },
  { key: "e", label: "ŷᵢ − yᵢ", x: 548 },
  { key: "sq", label: "squared", x: 624 },
];

export default {
  title: "A sum is a loop",
  size: [680, 330],
  layout: "wide",
  legend: [["path", "the line, w x + b"], ["done", "true rent"], ["compare", "error"], ["active", "the flat being added"]],
  code: ["total = 0", "for i in 1 .. n:", "  error = w*x[i] + b - y[i]", "  total += error ** 2", "loss = total / n"],
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "loop", options: [{ value: "loop", label: "Step through the sum" }, { value: "dials", label: "Turn the dials" }] },
    { name: "w", label: "w (slope)", type: "range", min: 0, max: 30, step: 0.5, value: 15, live: true },
    { name: "b", label: "b (start)", type: "range", min: -200, max: 600, step: 10, value: 200, live: true },
  ],
  setup(params) {
    const w = num(params.w, 15);
    const b = num(params.b, 200);
    const yhat = X.map((x) => w * x + b);
    const err = yhat.map((p, i) => p - Y[i]);
    const sq = err.map((e) => e * e);
    const loss = sum(sq) / X.length;
    const P = plot({ x: 56, y: 26, w: 270, h: 240, xDomain: [0, 100], yDomain: [0, 2400], xLabel: "x: size in m²", yLabel: "rent in €" });
    const clip = (v) => Math.max(0, Math.min(2400, v));
    const st = { shown: 0, now: -1, done: false };
    const draw = () => {
      const scene = [...P.prims];
      // Clip the line itself, not its end points, so its slope stays true.
      const lineAt = (y) => (w ? (y - b) / w : 0);
      const lo = b < 0 ? lineAt(0) : 0;
      const hi = w * 100 + b > 2400 ? lineAt(2400) : 100;
      scene.push({ k: "path", id: "line", points: [[P.sx(lo), P.sy(clip(w * lo + b))], [P.sx(hi), P.sy(clip(w * hi + b))]], state: "path", width: 2.5 });
      X.forEach((x, i) => {
        scene.push({ k: "path", id: `err${i}`, points: [[P.sx(x), P.sy(clip(yhat[i]))], [P.sx(x), P.sy(Y[i])]], state: "compare", width: i === st.now ? 5 : 2.5 });
        scene.push({ k: "dot", id: `y${i}`, x: P.sx(x), y: P.sy(Y[i]), r: i === st.now ? 8 : 6, state: i === st.now ? "active" : "done" });
      });
      COLS.forEach((c) => scene.push({ k: "text", id: `h-${c.key}`, x: c.x, y: 48, text: c.label, size: 14, variant: "muted" }));
      X.forEach((_, i) => {
        if (i >= st.shown) return;
        const row = { i: String(i + 1), yhat: fmt(yhat[i], 0), y: fmt(Y[i], 0), e: fmt(err[i], 0), sq: fmt(sq[i], 0) };
        COLS.forEach((c) => scene.push({ k: "text", id: `r${i}-${c.key}`, x: c.x, y: 82 + i * 32, text: row[c.key], size: 14, variant: "mono", state: i === st.now ? "active" : undefined }));
      });
      const total = sum(sq.slice(0, st.shown));
      scene.push({ k: "edge", id: "rule", x1: 356, y1: 172, x2: 660, y2: 172, state: "muted" });
      scene.push({ k: "text", id: "tot-l", x: 548, y: 194, text: "total", size: 14, variant: "muted" });
      scene.push({ k: "text", id: "tot", x: 624, y: 194, text: fmt(total, 0), size: 14, variant: "mono" });
      if (st.done) scene.push({ k: "text", id: "loss", x: 508, y: 244, text: `loss = ${fmt(total, 0)} / 3 = ${fmt(loss, 0)}`, size: 17, variant: "mono", state: "done" });
      return scene;
    };
    const rec = new Recorder(draw);
    if (params.mode === "dials") {
      st.shown = 3;
      st.done = true;
      rec.snap(
        loss < 1200
          ? `With w = ${fmt(w, 1)} and b = ${fmt(b, 0)} the loss is ${fmt(loss, 0)}: close to the best any straight line can do here. It is not 0, because the three flats do not lie exactly on a line.`
          : `With w = ${fmt(w, 1)} and b = ${fmt(b, 0)} the loss is ${fmt(loss, 0)}. The data has not changed; only the dials have. Turn them until the rose error bars are as short as you can make them.`,
        { line: 5, panels: [{ label: "loss", value: fmt(loss, 0), state: loss < 1200 ? "done" : undefined }] },
      );
      return { state: null, frames: rec.frames };
    }
    rec.snap("Start the total at 0. The letter i will count through the three flats, exactly like the variable of a for loop.", { line: 1 });
    X.forEach((x, i) => {
      st.shown = i + 1;
      st.now = i;
      rec.snap(`i = ${i + 1}: the line predicts ${fmt(w, 1)} × ${x} ${b < 0 ? "−" : "+"} ${fmt(Math.abs(b), 0)} = ${fmt(yhat[i], 0)}, and the true rent is ${Y[i]}. The error is ${fmt(err[i], 0)}. Squared, it adds ${fmt(sq[i], 0)} to the total.`, { line: 4, vars: { i: i + 1, error: fmt(err[i], 0), total: fmt(sum(sq.slice(0, i + 1)), 0) } });
    });
    st.now = -1;
    st.done = true;
    rec.snap(`The loop is over. Divide by n = 3, the 1/n in front of the sigma, and the average squared error is ${fmt(loss, 0)}. That one number is what training makes small.`, { line: 5 });
    return { state: null, frames: rec.frames };
  },
};
