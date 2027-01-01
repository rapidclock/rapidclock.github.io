// Precision, recall and the threshold. Ten thousand payments get a fraud
// score; everything above the threshold is flagged. The four outcomes,
// precision-recall and ROC curves all follow from where the line sits,
// how rare fraud is, and how well the scores separate the two groups.
import { Recorder, plot } from "./engine.js";
import { fmt, num } from "./ml-common.js";

const TOTAL = 10000;
const SD = 0.1;
const HONEST_MEAN = 0.35;

// The normal distribution's cumulative probability, via a standard erf approximation.
function erf(x) {
  const t = 1 / (1 + 0.3275911 * Math.abs(x));
  const y = 1 - ((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
  return x >= 0 ? y : -y;
}
const above = (thr, mu) => 0.5 * (1 - erf((thr - mu) / (SD * Math.SQRT2)));
const density = (x, mu) => Math.exp(-(((x - mu) / SD) ** 2) / 2);

function outcomes(thr, rate, sep) {
  const fraud = TOTAL * rate;
  const honest = TOTAL - fraud;
  const tp = fraud * above(thr, HONEST_MEAN + sep);
  const fp = honest * above(thr, HONEST_MEAN);
  const fn = fraud - tp;
  const tn = honest - fp;
  const precision = tp + fp > 1e-9 ? tp / (tp + fp) : 0;
  const recall = fraud ? tp / fraud : 0;
  const f1 = precision + recall > 0 ? (2 * precision * recall) / (precision + recall) : 0;
  return { tp, fp, fn, tn, precision, recall, f1, accuracy: (tp + tn) / TOTAL, fpr: honest ? fp / honest : 0 };
}

const pct = (v) => `${Math.round(v * 100)}%`;
const pct1 = (v) => `${(v * 100).toFixed(1)}%`; // for accuracy: 99.8% must not read as 100%
const rateText = (r) => `${Number((r * 100).toPrecision(2))}%`;

export default {
  title: "Choosing a threshold",
  size: [640, 320],
  layout: "wide",
  legend: [["muted", "honest payments"], ["compare", "fraud"], ["active", "threshold"]],
  code: ["flag if score > threshold", "precision = caught ÷ flagged", "recall = caught ÷ all fraud", "F1 = 2PR ÷ (P + R)"],
  fields: [
    { name: "thr", label: "threshold", type: "range", min: 0, max: 1, step: 0.01, value: 0.65, live: true },
    { name: "rate", label: "share that is fraud", type: "range", min: -3, max: -0.3, step: 0.1, value: -2, live: true, format: (v) => rateText(10 ** v) },
    { name: "sep", label: "separation", type: "range", min: 0, max: 0.5, step: 0.05, value: 0.3, live: true },
  ],
  setup(params) {
    const thr = num(params.thr, 0.65, 0, 1);
    const rate = 10 ** num(params.rate, -2, -3, -0.3);
    const sep = num(params.sep, 0.3, 0, 0.5);
    const o = outcomes(thr, rate, sep);
    const fraudMean = HONEST_MEAN + sep;
    // Top left: the two score distributions. Each hill is scaled to its own
    // height (fraud can be a thousand times rarer); the labels give the counts.
    const H = plot({ id: "h", x: 40, y: 22, w: 330, h: 110, xDomain: [0, 1], yDomain: [0, 1], xLabel: "", yLabel: "how scores are spread (each hill to its own height)", xTicks: [0, 0.25, 0.5, 0.75, 1], yTicks: [] });
    const curve = (mu) => {
      const pts = [[H.sx(0), H.sy(0)]];
      for (let i = 0; i <= 100; i++) pts.push([H.sx(i / 100), H.sy(0.82 * density(i / 100, mu))]);
      pts.push([H.sx(1), H.sy(0)]);
      return pts;
    };
    const scene = [...H.prims];
    scene.push({ k: "text", id: "h-x", x: 205, y: 160, text: "fraud score from the model", size: 12, variant: "muted" });
    scene.push({ k: "path", id: "honest", points: curve(HONEST_MEAN), closed: true, fill: true, state: "muted", width: 1.5 });
    scene.push({ k: "path", id: "fraud", points: curve(fraudMean), closed: true, fill: true, state: "compare", width: 2 });
    const nF = Math.round(TOTAL * rate).toLocaleString("en");
    const nH = Math.round(TOTAL * (1 - rate)).toLocaleString("en");
    scene.push({ k: "text", id: "lab-h", x: H.sx(HONEST_MEAN), y: H.sy(0.82) - 6, text: `honest: ${nH}`, size: 11, variant: "muted" });
    scene.push({ k: "text", id: "lab-f", x: H.sx(Math.min(0.92, fraudMean)), y: H.sy(0.82) + (sep < 0.25 ? 14 : -6), text: `fraud: ${nF}`, size: 11, state: "compare" });
    scene.push({ k: "edge", id: "thr", x1: H.sx(thr), y1: H.sy(0) + 4, x2: H.sx(thr), y2: H.sy(1) - 6, state: "active" });
    scene.push({ k: "text", id: "thr-l", x: H.sx(thr) + (thr > 0.85 ? -6 : 6), y: H.sy(0) - 8, text: thr > 0.85 ? "← not flagged" : "flagged →", anchor: thr > 0.85 ? "end" : "start", size: 12, state: "active" });
    // Bottom left: the four outcomes.
    const cells = [
      ["fraud, flagged", o.tp, "caught", 40, 196, "done"],
      ["fraud, not flagged", o.fn, "missed", 210, 196, "compare"],
      ["honest, flagged", o.fp, "false alarms", 40, 256, "compare"],
      ["honest, not flagged", o.tn, "left alone", 210, 256, "done"],
    ];
    cells.forEach(([what, n, name, x, y, tone], i) => {
      scene.push({ k: "cell", id: `cm${i}`, x, y, w: 160, h: 52, value: (tone === "done" ? 1 : -1) * Math.min(0.6, 0.12 + Math.log10(1 + n) / 7), scale: "div" });
      scene.push({ k: "text", id: `cmn${i}`, x: x + 80, y: y + 22, text: `${name}: ${Math.round(n).toLocaleString("en")}`, size: 13, variant: "mono" });
      scene.push({ k: "text", id: `cmw${i}`, x: x + 80, y: y + 40, text: what, size: 11, variant: "muted" });
    });
    // Right: the precision-recall and ROC curves, with the current threshold marked.
    const PR = plot({ id: "pr", x: 450, y: 22, w: 160, h: 100, xDomain: [0, 1], yDomain: [0, 1], xLabel: "recall", yLabel: "precision", ticks: 2 });
    const ROC = plot({ id: "roc", x: 450, y: 182, w: 160, h: 94, xDomain: [0, 1], yDomain: [0, 1], xLabel: "false alarm rate", yLabel: "recall (ROC curve)", ticks: 2 });
    scene.push(...PR.prims, ...ROC.prims);
    const pr = [];
    const roc = [];
    for (let i = 0; i <= 100; i++) {
      const q = outcomes(i / 100, rate, sep);
      if (q.tp + q.fp > 0.5) pr.push([PR.sx(q.recall), PR.sy(q.precision)]);
      roc.push([ROC.sx(q.fpr), ROC.sy(q.recall)]);
    }
    scene.push({ k: "path", id: "prc", points: pr, state: "path" });
    scene.push({ k: "path", id: "rocc", points: roc, state: "path" });
    scene.push({ k: "edge", id: "diag", x1: ROC.sx(0), y1: ROC.sy(0), x2: ROC.sx(1), y2: ROC.sy(1), state: "muted", dashed: true });
    scene.push({ k: "dot", id: "prd", x: PR.sx(o.recall), y: PR.sy(o.precision), r: 6, state: "active" });
    scene.push({ k: "dot", id: "rocd", x: ROC.sx(o.fpr), y: ROC.sy(o.recall), r: 6, state: "active" });

    const caught = Math.round(o.tp);
    const fraud = Math.round(TOTAL * rate);
    const flagged = Math.round(o.tp + o.fp);
    let cap = `Of ${TOTAL.toLocaleString("en")} payments, ${fraud.toLocaleString("en")} are fraud (${rateText(rate)}). Flagging scores above ${fmt(thr, 2)} catches ${caught.toLocaleString("en")} of them (recall ${pct(o.recall)}), and ${pct(o.precision)} of the ${flagged.toLocaleString("en")} flags are real fraud (precision).`;
    if (sep < 0.01) cap = `The two kinds of payment get the same scores, so the model knows nothing. Precision equals the share of fraud at every threshold, and the ROC curve lies on the diagonal.`;
    else if (flagged < 1) cap = `Nothing is flagged, so not one fraud is caught. Accuracy is still ${pct1(o.accuracy)}, the share of honest payments.${rate < 0.1 ? " With rare positives, accuracy is the wrong score." : ""}`;
    else if (rate < 0.03 && o.precision < 0.2 && o.recall > 0.5) cap += ` Most flags are false alarms: with fraud this rare, even a small slice of honest payments outnumbers all the fraud.`;
    const rec = new Recorder(() => scene);
    rec.snap(cap, { line: 2, panels: [{ label: "accuracy", value: pct1(o.accuracy) }, { label: "precision", value: pct(o.precision) }, { label: "recall", value: pct(o.recall) }, { label: "F1", value: fmt(o.f1, 2) }] });
    return { state: null, frames: rec.frames };
  },
};
