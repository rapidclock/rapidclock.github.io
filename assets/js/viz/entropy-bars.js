// Entropy, cross-entropy and the gap between them. Two distributions over
// three outcomes, the surprise of each outcome under the prediction, and a
// stacked bar showing cross-entropy = entropy + gap. Defaults match the
// weather example and program on the page. With a one-hot truth
// the cross-entropy is the training loss, -log p of the right answer.
import { Recorder, bars, plot } from "./engine.js";
import { fmt, linspace, num } from "./ml-common.js";

const OUT = ["sun", "cloud", "rain"];
const TRUTH = [0.7, 0.2, 0.1];
const PRED = [0.6, 0.3, 0.1];

function norm(raw) {
  const t = raw.reduce((a, b) => a + b, 0);
  return t > 0 ? raw.map((v) => v / t) : raw.map(() => 1 / raw.length);
}
const log2 = (x) => Math.log(x) / Math.LN2;

export default {
  title: "Entropy and cross-entropy",
  size: [620, 320],
  layout: "wide",
  legend: [["done", "truth"], ["active", "prediction"], ["compare", "surprise under the prediction"], ["warn", "the gap (KL)"]],
  code: ["surprise(q) = -log2 q", "entropy = Σ p · -log2 p", "cross = Σ p · -log2 q", "gap = cross - entropy"],
  fields: [
    { name: "truthMode", label: "Truth", type: "select", value: "spread", options: [{ value: "spread", label: "A spread of outcomes" }, { value: "onehot", label: "One-hot (training)" }] },
    { name: "answer", label: "Right answer", type: "select", value: "0", when: { truthMode: "onehot" }, options: OUT.map((o, i) => ({ value: String(i), label: o })) },
    ...OUT.map((o, i) => ({ name: `t${i}`, label: `truth ${o}`, type: "range", min: 0, max: 1, step: 0.01, value: TRUTH[i], live: true, when: { truthMode: "spread" } })),
    ...OUT.map((o, i) => ({ name: `q${i}`, label: `predict ${o}`, type: "range", min: 0.01, max: 1, step: 0.01, value: PRED[i], live: true })),
  ],
  setup(params) {
    const onehot = params.truthMode === "onehot";
    const ans = Number(params.answer) || 0;
    const p = onehot ? OUT.map((_, i) => (i === ans ? 1 : 0)) : norm(OUT.map((_, i) => num(params[`t${i}`], TRUTH[i], 0, 1)));
    const q = norm(OUT.map((_, i) => num(params[`q${i}`], PRED[i], 0.01, 1)));
    const surprise = q.map((v) => -log2(v));
    const H = -p.reduce((s, v) => s + (v > 0 ? v * log2(v) : 0), 0);
    const CE = p.reduce((s, v, i) => s + (v > 0 ? v * surprise[i] : 0), 0);
    const KL = CE - H;
    const lossNats = onehot ? -Math.log(q[ans]) : null;
    const draw = () => {
      const scene = [];
      scene.push({ k: "text", id: "lt", x: 10, y: 24, text: "truth p", anchor: "start", size: 13, variant: "muted" });
      scene.push(...bars({ id: "p", x: 90, y: 14, w: 290, h: 70, values: p, max: 1, states: p.map(() => "done"), format: (v) => fmt(v, 2) }));
      scene.push({ k: "text", id: "lq", x: 10, y: 134, text: "prediction q", anchor: "start", size: 13, variant: "muted" });
      scene.push(...bars({ id: "q", x: 90, y: 124, w: 290, h: 70, values: q, labels: OUT, max: 1, states: q.map((_, i) => (onehot && i === ans ? "active" : "path")), format: (v) => fmt(v, 2) }));
      scene.push({ k: "text", id: "ls", x: 10, y: 250, text: "surprise", anchor: "start", size: 13, variant: "muted" });
      scene.push(...bars({ id: "s", x: 90, y: 232, w: 290, h: 50, values: surprise, max: 7, states: surprise.map(() => "compare"), format: (v) => `${fmt(v, 1)} bits` }));
      if (!onehot) {
        // Stacked bar: entropy then the gap, on a scale of 0 to 4 bits.
        const x = 440;
        const base = 280;
        const scale = 230 / 4;
        const hH = Math.min(H, 4) * scale;
        const hK = Math.min(KL, 4 - Math.min(H, 4)) * scale;
        scene.push({ k: "box", id: "ent", x, y: base - hH, w: 60, h: Math.max(hH, 0.01), state: "done" });
        scene.push({ k: "box", id: "kl", x, y: base - hH - hK, w: 60, h: Math.max(hK, 0.01), state: "warn" });
        scene.push({ k: "text", id: "ent-l", x: x + 70, y: base - hH / 2, text: `entropy ${fmt(H, 3)}`, anchor: "start", size: 13, variant: "mono", state: "done" });
        scene.push({ k: "text", id: "kl-l", x: x + 70, y: Math.min(base - hH - hK / 2 - 4, base - hH / 2 - 16), text: `gap ${fmt(KL, 3)}`, anchor: "start", size: 13, variant: "mono", state: "warn" });
        scene.push({ k: "text", id: "ce-l", x: x - 10, y: Math.min(base - hH - hK - 18, base - hH / 2 - 32), text: `cross-entropy ${fmt(CE, 3)} bits`, anchor: "start", size: 13, variant: "mono" });
        scene.push({ k: "edge", id: "base", x1: x - 10, y1: base, x2: x + 70, y2: base, state: "muted" });
      } else {
        const P = plot({ id: "lp", x: 430, y: 40, w: 160, h: 200, xDomain: [0, 1], yDomain: [0, 5], xLabel: "p of the right answer", yLabel: "loss", ticks: 2 });
        scene.push(...P.prims);
        scene.push({ k: "path", id: "curve", points: linspace(0.007, 1, 60).map((t) => [P.sx(t), P.sy(Math.min(5, -Math.log(t)))]), smooth: true, state: "path" });
        scene.push({ k: "dot", id: "here", x: P.sx(q[ans]), y: P.sy(Math.min(5, lossNats)), r: 6, state: "active" });
        scene.push({ k: "text", id: "lossv", x: 510, y: 290, text: `loss = ${fmt(lossNats, 3)} nats`, size: 13, variant: "mono", state: "active" });
      }
      return scene;
    };
    const rec = new Recorder(draw);
    let cap;
    if (onehot) {
      cap = `The truth is certain: the right answer is "${OUT[ans]}". Cross-entropy then keeps one term: −log q("${OUT[ans]}") = ${fmt(lossNats, 3)} nats. That is the training loss. ${q[ans] < 0.05 ? "The model put almost nothing on the right answer, and the loss explodes." : q[ans] > 0.9 ? "The model is confident and right, so the loss is near 0." : "Raise the right answer's share and the loss falls along the curve."}`;
    } else if (KL < 0.0005) {
      cap = `The prediction equals the truth, so the gap is 0. Cross-entropy is not 0: it is the entropy, ${fmt(H, 3)} bits, the uncertainty that no model can remove.`;
    } else {
      cap = `Entropy, ${fmt(H, 3)} bits, is how uncertain the truth itself is. Cross-entropy, ${fmt(CE, 3)} bits, is the average surprise when the outcomes come from the truth but you expected the prediction. The difference, ${fmt(KL, 3)} bits, is the price of predicting wrongly.`;
    }
    rec.snap(cap, {
      line: onehot ? 3 : 4,
      panels: onehot
        ? [{ label: "loss (nats)", value: fmt(lossNats, 3), state: lossNats > 2 ? "warn" : undefined }]
        : [
            { label: "entropy", value: `${fmt(H, 3)} bits` },
            { label: "cross-entropy", value: `${fmt(CE, 3)} bits` },
            { label: "gap (KL)", value: `${fmt(KL, 3)} bits`, state: KL < 0.01 ? "done" : "warn" },
          ],
    });
    return { state: null, frames: rec.frames };
  },
};
