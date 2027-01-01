// Scores to probabilities to loss to gradient, for three classes. The third
// row is p - truth, the slope of the loss for each score, and Step downhill
// moves the scores against it.
import { Recorder, bars } from "./engine.js";
import { fmt, num, softmax } from "./ml-common.js";

const NAMES = ["cat", "dog", "bird"];
const START = [2, 1, -1];

function frame(z, t, ans, note) {
  const p = softmax(z, t);
  const g = p.map((v, i) => (v - (i === ans ? 1 : 0)) / t);
  const loss = -Math.log(p[ans]);
  const cx = (i) => 190 + i * 150;
  const rec = new Recorder(() => {
    const scene = [];
    ["score z", "softmax p", "slope"].forEach((s, i) => scene.push({ k: "text", id: `row${i}`, x: 14, y: [36, 140, 262][i], text: s, size: 14, variant: "muted", anchor: "start" }));
    NAMES.forEach((n, i) => {
      const right = i === ans;
      scene.push({ k: "text", id: `z${i}`, x: cx(i), y: 36, text: fmt(z[i]), size: 18, variant: "mono" });
      scene.push({ k: "edge", id: `ar${i}`, x1: cx(i), y1: 50, x2: cx(i), y2: 74, arrow: true, state: "muted" });
      // The slope as a bar around a centre line: left is negative, right positive.
      const w = Math.max(-1, Math.min(1, g[i])) * 60;
      scene.push({ k: "path", id: `gx${i}`, points: [[cx(i), 248], [cx(i), 276]], state: "muted", width: 1.5 });
      scene.push({ k: "box", id: `g${i}`, x: Math.min(cx(i), cx(i) + w), y: 254, w: Math.max(Math.abs(w), 0.01), h: 16, state: g[i] < 0 ? "done" : "compare" });
      scene.push({ k: "text", id: `gt${i}`, x: cx(i), y: 292, text: g[i] >= 0 ? `+${fmt(g[i], 3)}` : fmt(g[i], 3), size: 13, variant: "mono", state: g[i] < 0 ? "done" : "compare" });
      if (right) scene.push({ k: "text", id: "tick", x: cx(i), y: 226, text: "right answer", size: 12, state: "done" });
    });
    scene.push(...bars({ id: "p", x: 150, y: 96, w: 380, h: 88, values: p, labels: NAMES, max: 1, gap: 70, states: p.map((_, i) => (i === ans ? "done" : "path")), format: (v) => fmt(v, 3) }));
    return scene;
  });
  const say =
    note ||
    `The scores become shares that add up to 1. The right answer, ${NAMES[ans]}, has ${fmt(p[ans], 3)}, so the loss is −ln ${fmt(p[ans], 3)} = ${fmt(loss, 3)}. The slope for each score is its probability minus the truth${t === 1 ? "" : `, divided by the temperature ${fmt(t, 1)}`}: negative for ${NAMES[ans]} (raise it), positive for the others (lower them).`;
  rec.snap(say, { line: 3, panels: [{ label: "loss", value: fmt(loss, 3), state: loss < 0.1 ? "done" : loss > 2 ? "warn" : undefined }, { label: "P(right)", value: fmt(p[ans], 3) }] });
  return { frames: rec.frames, g, loss };
}

const read = (params) => ({ z: START.map((d, i) => num(params[`z${i}`], d, -6, 6)), t: num(params.t, 1, 0.2, 4), ans: Number(params.ans) || 0 });

export default {
  title: "Softmax, loss and slope",
  size: [620, 310],
  layout: "wide",
  legend: [["done", "right answer; slope says raise"], ["compare", "slope says lower"], ["path", "wrong answers"]],
  code: ["p = e^(z/T) / total", "loss = -ln p[right]", "slope = (p - truth) / T", "z = z - slope"],
  fields: [
    ...NAMES.map((n, i) => ({ name: `z${i}`, label: `score ${n}`, type: "range", min: -6, max: 6, step: 0.05, value: START[i], live: true })),
    { name: "t", label: "temperature T", type: "range", min: 0.2, max: 4, step: 0.1, value: 1, live: true },
    { name: "ans", label: "Right answer", type: "select", value: "0", options: NAMES.map((n, i) => ({ value: String(i), label: n })) },
  ],
  actions: [{ id: "step", label: "Step downhill", primary: true }],
  setup(params) {
    const { z, t, ans } = read(params);
    return { state: null, frames: frame(z, t, ans).frames };
  },
  act(id, _state, params) {
    if (id !== "step") return null;
    const { z, t, ans } = read(params);
    const before = frame(z, t, ans);
    // Sliders move in steps of 0.05, so round to what they can show.
    const next = z.map((v, i) => Math.max(-6, Math.min(6, Math.round((v - before.g[i]) * 20) / 20)));
    const after = frame(next, t, ans);
    const stuck = next.every((v, i) => v === z[i]);
    const note = stuck ? "Every move is now smaller than half a step of the sliders (0.025), so nothing moves here. On paper the scores would creep on for ever: the slopes get smaller and smaller, but never exactly 0." : `Each score moved against its slope: ${NAMES[ans]} up, the others down. The loss went from ${fmt(before.loss, 3)} to ${fmt(after.loss, 3)}. The slopes shrink as the prediction improves, so later steps are smaller.`;
    const out = frame(next, t, ans, note).frames;
    out.set = Object.fromEntries(next.map((v, i) => [`z${i}`, v]));
    return out;
  },
};
