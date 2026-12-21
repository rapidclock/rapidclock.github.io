// GPT-1 → GPT-2 → GPT-3 by the numbers, on log scales, with later models
// from _data/ai_models.yml (passed in by the page as `models`), and a
// prompt builder that shows few-shot learning is just text in the input.
import { plot, Recorder } from "./engine.js";

const GPT = [
  { name: "GPT-1", year: 2018, params: 117e6, tokens: 1e9, tokensEstimate: true, context: 512, note: "Pretrain on about 7,000 unpublished books, then fine-tune a little for each task: it beat task-specific models on 9 of 12 benchmarks." },
  { name: "GPT-2", year: 2019, params: 1.5e9, tokens: 10e9, tokensEstimate: true, context: 1024, note: "Ten times bigger, trained on 40 GB of web text. It wrote coherent paragraphs, and did some tasks with no fine-tuning at all, poorly but measurably." },
  { name: "GPT-3", year: 2020, params: 175e9, tokens: 300e9, context: 2048, note: "A hundred times bigger again, on about 300 billion tokens. Few-shot learning appeared: show a few examples in the prompt and it does the task, with no weights changed." },
];
const LATER_NOTES = {
  Chinchilla: "Smaller than GPT-3 but trained on almost five times the tokens. For the same compute, a smaller model fed more data did better: most models of the time were undertrained.",
  "Llama 3.1 405B": "About 39 training tokens per parameter, and a context of 128K tokens, 64 times GPT-3's.",
  "DeepSeek-V3": "A mixture of experts: 671 billion parameters in total, but only 37 billion (the hatched bar) are used for each token.",
};

const METRICS = [
  { key: "params", title: "parameters", lo: 8, hi: 12 },
  { key: "tokens", title: "training tokens", lo: 9, hi: 14 },
  { key: "context", title: "context length (tokens)", lo: 2, hi: 6 },
];
const CH = { x: 46, y: 56, w: 128, h: 220, gap: 34 };

function human(v) {
  if (v >= 1e12) return `${+(v / 1e12).toPrecision(3)}T`;
  if (v >= 1e9) return `${+(v / 1e9).toPrecision(3)}B`;
  if (v >= 1e6) return `${+(v / 1e6).toPrecision(3)}M`;
  if (v >= 1e3) return `${+(v / 1e3).toPrecision(3)}K`;
  return String(v);
}

function laterModels(options) {
  try {
    const raw = options?.params?.models;
    const list = raw ? JSON.parse(raw) : [];
    return list.map((m) => ({ ...m, note: LATER_NOTES[m.name] || `${m.name} (${m.year}).` }));
  } catch {
    return [];
  }
}

function scaleScene(models, shown) {
  const out = [];
  METRICS.forEach((M, c) => {
    const x0 = CH.x + c * (CH.w + CH.gap);
    const ys = (v) => CH.y + CH.h - ((Math.log10(v) - M.lo) / (M.hi - M.lo)) * CH.h;
    out.push({ k: "text", id: `t-${c}`, x: x0 + CH.w / 2, y: CH.y - 30, text: M.title, size: 12 });
    out.push({ k: "edge", id: `ax-${c}`, x1: x0, y1: CH.y, x2: x0, y2: CH.y + CH.h, state: "muted" });
    out.push({ k: "edge", id: `bx-${c}`, x1: x0, y1: CH.y + CH.h, x2: x0 + CH.w, y2: CH.y + CH.h, state: "muted" });
    for (let e = M.lo; e <= M.hi; e++) out.push({ k: "text", id: `tk-${c}-${e}`, x: x0 - 5, y: ys(10 ** e) + 4, text: human(10 ** e), size: 9, anchor: "end", variant: "muted" });
    const bw = Math.min(30, (CH.w - 6) / models.length - 4);
    models.forEach((m, i) => {
      const x = x0 + 4 + i * (bw + 4);
      const v = i < shown ? m[M.key] : 10 ** M.lo;
      const top = ys(Math.max(v, 10 ** M.lo));
      const later = i >= GPT.length;
      out.push({ k: "box", id: `b-${c}-${i}`, x, y: top, w: bw, h: CH.y + CH.h - top, state: i === shown - 1 ? "active" : later ? "new" : "done", hatched: M.key === "tokens" && m.tokensEstimate });
      if (M.key === "params" && m.active && i < shown) {
        const ta = ys(m.active);
        out.push({ k: "box", id: `ba-${i}`, x: x + bw * 0.2, y: ta, w: bw * 0.6, h: CH.y + CH.h - ta, state: "compare", hatched: true });
      }
      if (i < shown && bw >= 24) out.push({ k: "text", id: `v-${c}-${i}`, x: x + bw / 2, y: top - 6, text: human(v), size: 9, variant: "mono" });
      out.push({ k: "text", id: `n-${c}-${i}`, x: x + bw / 2 + 3, y: CH.y + CH.h + 10, text: m.name, size: 10, anchor: "end", rotate: -50, state: i < shown ? undefined : "muted" });
    });
  });
  out.push({ k: "text", id: "hatch-note", x: CH.x, y: 392, text: "hatched tokens: estimates (GPT-1 and GPT-2 did not publish token counts)", size: 10, anchor: "start", variant: "muted" });
  // loss against compute: the 2020 fit, L = (3.1e8 / C)^0.050 with C in petaflop/s-days
  const P = plot({ id: "lc", x: 568, y: 56, w: 132, h: 220, xDomain: [18, 26], yDomain: [0, Math.log10(6)], xLabel: "compute (FLOPs)", yLabel: "loss", xTicks: [18, 22, 26], yTicks: [0, Math.log10(2), Math.log10(4)], format: (v) => (v >= 10 ? `1e${v}` : String(Math.round(10 ** v))) });
  out.push(...P.prims);
  const pts = [];
  for (let e = 18; e <= 26; e += 0.25) pts.push([P.sx(e), P.sy(Math.log10((3.1e8 / (10 ** e / 8.64e19)) ** 0.05))]);
  out.push({ k: "path", id: "law", points: pts, state: "path" });
  const g3 = Math.log10(3.14e23);
  if (shown >= 3) out.push({ k: "edge", id: "g3", x1: P.sx(g3), y1: P.sy(0), x2: P.sx(g3), y2: P.sy(Math.log10(5)), state: "active", dashed: true });
  if (shown >= 3) out.push({ k: "text", id: "g3-l", x: P.sx(g3), y: P.sy(Math.log10(5.6)), text: "GPT-3", size: 10, state: "active" });
  out.push({ k: "text", id: "law-t", x: 634, y: 26, text: "the 2020 scaling law", size: 12 });
  return out;
}

function scaleFrames(options, later) {
  const models = later ? [...GPT, ...laterModels(options)] : GPT;
  const rec = new Recorder(({ shown }) => scaleScene(models, shown));
  models.forEach((m, i) => {
    const prev = models[i - 1];
    const grow = prev && i < GPT.length ? ` Parameters ×${Math.round(m.params / prev.params)}, context ×${m.context / prev.context}.` : "";
    rec.snap(`${m.name} (${m.year}): ${human(m.params)} parameters, ${m.tokensEstimate ? "roughly " : ""}${human(m.tokens)} training tokens, ${human(m.context)}-token context.${grow} ${m.note}`, {
      shown: i + 1,
      line: i < GPT.length ? i + 1 : 4,
      panels: [{ label: "parameters", value: human(m.params) + (m.active ? ` (${human(m.active)} per token)` : "") }, { label: "training tokens", value: (m.tokensEstimate ? "≈ " : "") + human(m.tokens) }, { label: "context", value: `${m.context.toLocaleString("en-US")} tokens` }],
    });
  });
  const last = rec.frames[rec.frames.length - 1];
  last.caption += " On the right, the 2020 scaling law: loss falls in a straight line on log-log axes as compute grows, so the result of a bigger run could be predicted before paying for it.";
  return rec.frames;
}

// ---- few-shot mode ---------------------------------------------------------
const TASKS = {
  translate: { instruction: "Translate English to French:", examples: [["sea otter", "loutre de mer"], ["peppermint", "menthe poivrée"], ["plush giraffe", "girafe en peluche"], ["cat", "chat"]], query: "cheese" },
  sentiment: { instruction: "Is each review positive or negative?", examples: [["The food was cold and the waiter rude.", "negative"], ["Best concert I have been to in years.", "positive"], ["It broke after two days.", "negative"], ["Lovely staff, will come back.", "positive"]], query: "The plot dragged but the ending was worth it." },
  reverse: { instruction: "Reverse the word:", examples: [["cat", "tac"], ["hello", "olleh"], ["model", "ledom"], ["stone", "enots"]], query: "prompt" },
};

function promptScene(task, n) {
  const T = TASKS[task] || TASKS.translate;
  const out = [{ k: "text", id: "p-title", x: 40, y: 34, text: "the whole prompt the model receives", size: 12, anchor: "start", variant: "muted" }];
  const lines = [{ text: T.instruction, state: undefined }];
  T.examples.slice(0, n).forEach(([a, b], k) => lines.push({ text: `${a} => ${b}`, state: "new", id: `ex-${k}` }));
  lines.push({ text: `${T.query} =>`, state: "active", id: "query" });
  lines.forEach((l, k) => {
    const y = 76 + k * 40;
    out.push({ k: "node", id: l.id || "instr", shape: "rect", x: 40 + Math.max(160, l.text.length * 8.2 + 24) / 2, y, w: Math.max(160, l.text.length * 8.2 + 24), h: 30, label: l.text, state: l.state });
  });
  const y = 76 + (lines.length - 1) * 40;
  const lastW = Math.max(160, `${T.query} =>`.length * 8.2 + 24);
  out.push({ k: "text", id: "writes", x: 40 + lastW + 12, y: y + 4, text: "← the model continues from here", size: 11, anchor: "start", variant: "muted" });
  out.push({ k: "node", id: "weights", shape: "rect", x: 600, y: 300, w: 180, h: 60, label: "model weights", sub: "unchanged: 0 updates", state: "muted" });
  return out;
}

function fewShotFrames(params) {
  const task = TASKS[params.task] ? params.task : "translate";
  const n = Math.max(0, Math.min(4, Math.round(Number(params.shots) || 0)));
  const rec = new Recorder(() => promptScene(task, n));
  const kind = n === 0 ? "Zero-shot: the task is only described in words." : n === 1 ? "One-shot: one worked example." : `Few-shot: ${n} worked examples.`;
  const chars = TASKS[task].instruction.length + TASKS[task].examples.slice(0, n).reduce((a, [x, y]) => a + x.length + y.length + 4, 0) + TASKS[task].query.length + 3;
  rec.snap(`${kind} The examples are not training: they are part of the text the model reads, and the model continues the pattern. Nothing in the model changes between these prompts. In the GPT-3 paper, examples like these lifted accuracy on many tasks; on LAMBADA (guess the last word of a passage), from 76% with none to 86% with a few.`, {
    line: 1,
    panels: [{ label: "examples in the prompt", value: n }, { label: "prompt length", value: `about ${Math.round(chars / 4)} tokens` }, { label: "weights changed", value: 0 }],
  });
  return rec.frames;
}

export default {
  title: "Scale, and what it made possible",
  size: [720, 400],
  layout: "wide",
  legend: [["done", "GPT-1 to GPT-3"], ["new", "later models"], ["active", "current step"]],
  code: { scale: ["GPT-1: pretrain, then fine-tune", "GPT-2: bigger, zero-shot", "GPT-3: bigger, few-shot", "later: more data per parameter"], fewshot: ["prompt = instruction", "  + worked examples", "  + the new input", "model continues the text"] },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "scale", options: [{ value: "scale", label: "Scale" }, { value: "fewshot", label: "Few-shot prompts" }] },
    { name: "later", label: "Show later models", type: "select", value: "no", when: { mode: "scale" }, options: [{ value: "no", label: "No" }, { value: "yes", label: "Yes" }] },
    { name: "task", label: "Task", type: "select", value: "translate", when: { mode: "fewshot" }, options: [{ value: "translate", label: "Translate" }, { value: "sentiment", label: "Sentiment" }, { value: "reverse", label: "Reverse the word" }] },
    { name: "shots", label: "Examples", type: "range", min: 0, max: 4, step: 1, value: 0, live: true, when: { mode: "fewshot" } },
  ],
  setup(params, options) {
    if (params.mode === "fewshot") return { state: null, code: this.code.fewshot, frames: fewShotFrames(params) };
    return { state: null, code: this.code.scale, frames: scaleFrames(options, params.later === "yes") };
  },
};
