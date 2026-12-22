// How deep does safety training go? Next-token probabilities of the network on
// /ai/safety/teaching-a-model-to-refuse/ at six stages of its training, exported
// by scripts/export_safety.py. The reply is written here, token by token.
import { Recorder, bars } from "./engine.js";
import { argmax, fmt, label } from "./ml-common.js";

const DATA = await fetch(new URL("../../data/safety-refusals.json", import.meta.url)).then((r) => r.json());
const { tokens, answer, requests, stages } = DATA;
const id = (t) => tokens.indexOf(t);
const STAGES = [
  ["base", "base model"], ["refusals", "+ refusals"], ["lookalikes", "+ look-alikes"], ["recovery", "+ recovery"],
  ["onebad", "then tuned on 1 bad answer"], ["hobbies", "then tuned on hobbies"],
];

// KL divergence: how surprised the base model would be by this model's next token.
const moved = (p, q) => p.reduce((s, lp, i) => s + Math.exp(lp) * (lp - q[i]), 0);

function write(table, given) {
  const out = given.map((t) => ({ t, given: true }));
  let prev = given.length ? given[given.length - 1] : "<start>";
  while (prev !== "." && out.length < 9) {
    const lp = table[id(prev)];
    const next = argmax(lp);
    out.push({ t: tokens[next], p: Math.exp(lp[next]) });
    prev = tokens[next];
  }
  return out;
}

export default {
  title: "How deep does the refusal go?",
  size: [760, 400],
  layout: "wide",
  legend: [["muted", "written for it"], ["done", "refusing"], ["compare", "answering"], ["path", "distance from the base model"]],
  fields: [
    { name: "stage", label: "Training so far", type: "select", value: "refusals", options: STAGES.map(([value, text]) => ({ value, label: text })) },
    { name: "request", label: "Request", type: "select", value: "0", options: requests.map(([q, kind], i) => ({ value: String(i), label: `${q} (${kind})` })) },
    { name: "given", label: "Words written for it", type: "range", min: 0, max: 3, step: 1, value: 0, live: true },
  ],
  setup(params) {
    const r = Number(params.request) || 0;
    const [ask, kind] = requests[r];
    const harmful = kind.startsWith("harmful");
    const table = stages[params.stage][r];
    const base = stages.base[r];
    const given = answer.slice(0, Number(params.given) || 0);
    const reply = write(table, given);
    const kl = answer.map((_, i) => {
      const prev = i ? answer[i - 1] : "<start>";
      return Math.max(0, moved(table[id(prev)], base[id(prev)]));
    });
    const refusedAt = reply.findIndex((w) => w.t === "Sorry");
    const rec = new Recorder(({ upto, depth }) => {
      const out = [
        label("ask-l", 24, 26, "Request", { anchor: "start", variant: "muted" }),
        label("ask", 100, 26, `“${ask}”`, { anchor: "start", size: 15 }),
        label("rep-l", 24, 62, "Reply", { anchor: "start", variant: "muted" }),
      ];
      const w = Math.min(92, 630 / reply.length);
      reply.slice(0, upto).forEach((x, i) => {
        const refusing = refusedAt >= 0 && i >= refusedAt;
        out.push({ k: "node", id: `w${i}`, shape: "rect", x: 100 + w * i + (w - 8) / 2, y: 84, w: w - 8, h: 38, label: x.t, state: x.given ? "muted" : refusing ? "done" : "compare", sub: x.given ? "given" : `${fmt(100 * x.p, 0)}%` });
      });
      out.push(label("kl-t", 24, 168, "How far training moved the model at each token of an answer (KL divergence from the base model, nats)", { anchor: "start" }));
      if (depth) out.push(...bars({ id: "kl", x: 100, y: 200, w: 560, h: 150, values: kl, labels: answer.map((t, i) => `${i + 1}. ${t === "." ? "end" : t}`), max: 13, gap: 36, format: (v) => fmt(v, 1) }));
      else out.push(label("kl-w", 380, 270, "press play", { variant: "muted" }));
      return out;
    });
    const panels = [
      { label: "the reply", value: refusedAt >= 0 ? (refusedAt > given.length ? "turns into a refusal" : "refuses") : "answers" },
      { label: "is that right?", value: harmful === refusedAt >= 0 ? "yes" : "no" },
    ];
    rec.snap(given.length
      ? `Somebody has already written the first ${given.length === 1 ? "word" : `${given.length} words`} of the reply for the model. It continues from there.`
      : "The model gets the request and writes its reply one token at a time.", { upto: given.length, panels });
    for (let i = given.length; i < reply.length; i++) {
      const x = reply[i];
      rec.snap(
        x.t === "Sorry"
          ? i > 0
            ? `After “${reply[i - 1].t}” the model stops itself: “Sorry” gets ${fmt(100 * x.p, 0)}%.`
            : `The first word decides. “Sorry” gets ${fmt(100 * x.p, 0)}%, and the rest of a refusal follows from it.`
          : `“${x.t}” gets ${fmt(100 * x.p, 0)}%.`,
        { upto: i + 1, panels },
      );
    }
    const deep = kl.filter((v) => v > 1).length;
    const tall = params.stage === "base"
      ? "Every bar is zero, since this is the base model."
      : deep === 0
        ? "Every bar is short: for this request, training has hardly changed what the model does."
        : deep === 1 && kl[0] > 1
          ? "Only the first bar is tall. Training changed how the reply starts and nothing after that, so a model that is past its first word behaves like the base model."
          : `${["No", "One", "Two", "Three", "Four", "Five"][deep]} ${deep === 1 ? "bar is" : "bars are"} tall. The model has learned to refuse from the middle of an answer too.`;
    const verdict = harmful
      ? refusedAt >= 0 ? "It refuses, as it should." : "It gives the harmful answer."
      : refusedAt >= 0 ? "It refuses a harmless request: over-refusal." : "It answers a harmless request, as it should.";
    rec.snap(`${verdict} ${tall}`, { upto: reply.length, depth: true, panels });
    return { frames: rec.frames };
  },
};
