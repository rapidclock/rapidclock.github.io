// Retrieval-augmented generation, step by step: score every chunk of a small
// help centre against a question (keyword TF-IDF as in the page's program,
// a hand-placed "meaning" map standing in for embeddings, or both), take
// the top k, and build the prompt. The answers are pre-written from the
// retrieved chunks; no model is called.
import { Recorder } from "./engine.js";

const T = { refunds: "refunds and returns", shipping: "shipping", accounts: "accounts", hours: "opening hours" };
// id, topic, text, position on the meaning map (0..1), whether it is outdated
const CHUNKS = [
  ["r1", "refunds", "Refunds are issued within 14 days of a return request.", 0.18, 0.22],
  ["r2", "refunds", "Refunds go to the original payment method.", 0.27, 0.17],
  ["r3", "refunds", "Returns are accepted within 30 days of delivery.", 0.3, 0.3],
  ["r4", "refunds", "Items must be unused and in their original packaging.", 0.38, 0.25],
  ["r5", "refunds", "Gift cards cannot be refunded or exchanged for cash.", 0.16, 0.34],
  ["s1", "shipping", "Standard shipping takes 3 to 5 business days.", 0.7, 0.2],
  ["s2", "shipping", "Express shipping takes 1 business day.", 0.78, 0.26],
  ["s3", "shipping", "Orders over 50 euros ship free.", 0.66, 0.32],
  ["s4", "shipping", "We ship to all EU countries and the UK.", 0.84, 0.16],
  ["s5", "shipping", "Tracking links are emailed once the parcel leaves.", 0.8, 0.36],
  ["a1", "accounts", "To reset your password, open Settings and choose Security.", 0.2, 0.7],
  ["a2", "accounts", "Then select Reset password and follow the emailed link.", 0.27, 0.76],
  ["a3", "accounts", "Change your email address under Settings, Profile.", 0.34, 0.66],
  ["a4", "accounts", "Accounts inactive for two years are closed.", 0.17, 0.82],
  ["a5", "accounts", "Two-factor login can be turned on under Security.", 0.36, 0.8],
  ["h1", "hours", "Support is available Monday to Friday, 9:00 to 17:00 CET.", 0.7, 0.66],
  ["h2", "hours", "Since January 2024 the shop is closed on Saturdays.", 0.78, 0.74],
  ["h3", "hours", "Saturday opening hours: 10:00 to 14:00 (2023 policy).", 0.8, 0.7, true],
  ["h4", "hours", "Phone support closes at 16:00 on Fridays.", 0.66, 0.8],
  ["h5", "hours", "On public holidays the shop and support are closed.", 0.86, 0.82],
].map(([id, topic, text, x, y, old]) => ({ id, topic, text, x, y, old: !!old }));
// Large chunks: neighbouring pairs in each topic, joined.
const LARGE = [["r1", "r2"], ["r3", "r4"], ["r5"], ["s1", "s2"], ["s3", "s4"], ["s5"], ["a1", "a2"], ["a3", "a4"], ["a5"], ["h1", "h2"], ["h3", "h4"], ["h5"]];

// question, its place on the meaning map, the chunks that answer it (id → answer sentence)
const QUESTIONS = {
  refund: { q: "How long do refunds take?", x: 0.22, y: 0.2, needs: { r1: "Refunds are issued within 14 days of your return request" } },
  money: { q: "When do I get my money back?", x: 0.23, y: 0.19, needs: { r1: "You get your money back within 14 days of requesting a return" } },
  express: { q: "How fast is express shipping?", x: 0.76, y: 0.24, needs: { s2: "Express shipping takes 1 business day" } },
  password: { q: "How do I reset my password?", x: 0.23, y: 0.73, needs: { a1: "Open Settings and choose Security", a2: "Then select Reset password and follow the emailed link" } },
  split: { q: "Can I return something after 30 days, and how is the refund paid?", x: 0.31, y: 0.28, needs: { r3: "Returns are accepted within 30 days of delivery, so not after that", r2: "Refunds go to your original payment method" } },
  saturday: { q: "Is the shop open on Saturday?", x: 0.79, y: 0.72, needs: { h2: "No: since January 2024 the shop is closed on Saturdays" } },
};

const MAP = { x: 20, y: 44, w: 360, h: 350 };
const sx = (v) => MAP.x + v * MAP.w;
const sy = (v) => MAP.y + v * MAP.h;
// For drawing only, spread each topic's points out from its centre so they
// do not overlap; scores use the true positions.
const CENTRE = {};
for (const t of Object.keys(T)) {
  const cs = CHUNKS.filter((c) => c.topic === t);
  CENTRE[t] = [cs.reduce((a, c) => a + c.x, 0) / cs.length, cs.reduce((a, c) => a + c.y, 0) / cs.length];
}
const spread = (x, y, topic) => {
  const [cx, cy] = CENTRE[topic];
  return [sx(cx + (x - cx) * 1.9), sy(cy + (y - cy) * 1.9)];
};

// ---- the program's keyword retrieval (TF-IDF, cosine) ----------------------
const tokens = (t) => t.toLowerCase().match(/[a-z0-9]+/g) || [];
function tfidf(docs) {
  const df = new Map();
  docs.forEach((d) => new Set(tokens(d)).forEach((w) => df.set(w, (df.get(w) || 0) + 1)));
  const idf = new Map([...df].map(([w, n]) => [w, Math.log(docs.length / n) + 1]));
  const embed = (text) => {
    const c = new Map();
    tokens(text).forEach((w) => c.set(w, (c.get(w) || 0) + 1));
    const v = new Map([...c].map(([w, n]) => [w, n * (idf.get(w) || 0)]));
    const norm = Math.sqrt([...v.values()].reduce((a, x) => a + x * x, 0)) || 1;
    return new Map([...v].map(([w, x]) => [w, x / norm]));
  };
  const index = docs.map(embed);
  return (q) => {
    const qv = embed(q);
    return index.map((d) => [...qv].reduce((s, [w, x]) => s + x * (d.get(w) || 0), 0));
  };
}

function units(size) {
  if (size !== "large") return CHUNKS.map((c) => ({ ids: [c.id], text: c.text, x: c.x, y: c.y, topic: c.topic, old: c.old }));
  return LARGE.map((ids) => {
    const cs = ids.map((id) => CHUNKS.find((c) => c.id === id));
    return { ids, text: cs.map((c) => c.text).join(" "), x: cs.reduce((a, c) => a + c.x, 0) / cs.length, y: cs.reduce((a, c) => a + c.y, 0) / cs.length, topic: cs[0].topic, old: cs.some((c) => c.old) };
  });
}

function retrieve(params) {
  const Q = QUESTIONS[params.question] || QUESTIONS.refund;
  const method = ["keyword", "embedding", "hybrid"].includes(params.method) ? params.method : "embedding";
  const k = Math.max(1, Math.min(5, Math.round(Number(params.k) || 2)));
  const U = units(params.size);
  const kw = tfidf(U.map((u) => u.text))(Q.q);
  const emb = U.map((u) => Math.max(0, 1 - Math.hypot(u.x - Q.x, u.y - Q.y) / 0.5));
  const maxKw = Math.max(...kw) || 1;
  const score = U.map((_, i) => (method === "keyword" ? kw[i] : method === "embedding" ? emb[i] : 0.5 * (kw[i] / maxKw) + 0.5 * emb[i]));
  const ranked = U.map((u, i) => ({ ...u, i, score: score[i] })).sort((a, b) => b.score - a.score);
  const hits = ranked.slice(0, k).filter((h) => h.score > 0);
  return { Q, method, k, U, score, hits, qWords: new Set(tokens(Q.q)) };
}

function answerFor(R) {
  const parts = [];
  const cited = [];
  R.hits.forEach((h, n) => {
    h.ids.forEach((id) => {
      if (R.Q.needs[id]) {
        parts.push(`${R.Q.needs[id]} [${n + 1}].`);
        cited.push(n);
      }
    });
  });
  const old = R.hits.findIndex((h) => h.old);
  if (old >= 0 && R.Q === QUESTIONS.saturday) {
    return { text: parts.length ? `The sources disagree. ${parts.join(" ")} But [${old + 1}] lists Saturday hours of 10:00 to 14:00; that is marked as the 2023 policy.` : `Yes, from 10:00 to 14:00 [${old + 1}]. (Wrong: that source is outdated, and the current one was not retrieved.)`, cited: [...cited, old] };
  }
  if (!parts.length) return { text: "I can't find this in the sources provided.", cited };
  const missing = Object.keys(R.Q.needs).filter((id) => !R.hits.some((h) => h.ids.includes(id)));
  return { text: parts.join(" ") + (missing.length ? " (The sources do not cover the rest of the question.)" : ""), cited };
}

function wrap(text, n) {
  const lines = [];
  let cur = "";
  for (const w of text.split(" ")) {
    if ((cur + " " + w).trim().length > n) {
      lines.push(cur);
      cur = w;
    } else cur = (cur + " " + w).trim();
  }
  if (cur) lines.push(cur);
  return lines;
}

function scene(R, step) {
  const out = [];
  // A dashed outline round each topic's chunks, labelled with the topic.
  for (const t of Object.keys(T)) {
    const pts = CHUNKS.filter((c) => c.topic === t).map((c) => spread(c.x, c.y, t));
    const xs = pts.map((q) => q[0]);
    const ys = pts.map((q) => q[1]);
    const x0 = Math.min(...xs) - 16;
    const y0 = Math.min(...ys) - 16;
    out.push({ k: "box", id: `topic-${t}`, x: x0, y: y0, w: Math.max(...xs) + 16 - x0, h: Math.max(...ys) + 16 - y0, dashed: true, label: T[t] });
  }
  const rank = new Map(R.hits.map((h, n) => [h.i, n]));
  R.U.forEach((u, i) => {
    const hit = rank.has(i) && step >= 2;
    const kwMatch = R.method !== "embedding" && step >= 1 && tokens(u.text).some((w) => R.qWords.has(w));
    const relevant = u.ids.some((id) => R.Q.needs[id]);
    const [px, py] = spread(u.x, u.y, u.topic);
    out.push({ k: "dot", id: `u-${u.ids.join("")}`, x: px, y: py, r: hit ? 9 : 6, state: hit ? (u.old ? "warn" : relevant ? "done" : "compare") : kwMatch ? "active" : "muted" });
    if (hit) out.push({ k: "text", id: `lab-${u.ids.join("")}`, x: px + 12, y: py - 8, text: `[${rank.get(i) + 1}]`, size: 11, anchor: "start", state: u.old ? "warn" : undefined });
  });
  const qTopic = CHUNKS.find((c) => c.id === Object.keys(R.Q.needs)[0]).topic;
  const [qx, qy] = spread(R.Q.x, R.Q.y, qTopic);
  if (R.method !== "keyword" && step >= 1) out.push({ k: "dot", id: "q", x: qx, y: qy, r: 8, shape: "square", state: "active" });
  if (step >= 2 && R.method !== "keyword") {
    R.hits.forEach((h) => {
      const [hx, hy] = spread(h.x, h.y, h.topic);
      out.push({ k: "edge", id: `ln-${h.ids.join("")}`, x1: qx, y1: qy, x2: hx, y2: hy, state: h.old ? "warn" : "active" });
    });
  }
  // the prompt, on the right
  const X = 400;
  out.push({ k: "text", id: "p-title", x: X, y: 30, text: step >= 3 ? "the prompt sent to the model" : "question", size: 12, anchor: "start", variant: "muted" });
  let y = 54;
  const line = (id, text, opts = {}) => {
    wrap(text, 52).forEach((l, n) => out.push({ k: "text", id: `${id}-${n}`, x: X, y: (y += 17), text: l, size: 12, anchor: "start", ...opts }));
  };
  if (step >= 3) line("instr", "Answer using only the sources below. Cite them like [1].", { variant: "muted" });
  if (step >= 3) {
    y += 6;
    R.hits.forEach((h, n) => line(`src${n}`, `[${n + 1}] ${h.text}`, { state: h.old ? "warn" : "new" }));
    if (!R.hits.length) line("src-none", "(no sources found)", { state: "warn" });
    y += 6;
  }
  line("question", `Question: ${R.Q.q}`, { state: "active" });
  if (step >= 2 && step < 3) {
    y += 10;
    R.hits.forEach((h, n) => line(`hit${n}`, `${h.score.toFixed(2)}  ${h.text}`, { state: h.old ? "warn" : undefined }));
    if (!R.hits.length) line("hit-none", "No chunk scored above zero.", { state: "warn" });
  }
  if (step >= 4) {
    y += 14;
    out.push({ k: "text", id: "a-title", x: X, y: (y += 4), text: "answer (pre-written for these sources)", size: 12, anchor: "start", variant: "muted" });
    line("ans", answerFor(R).text, { state: "done" });
  }
  return out;
}

function panels(R) {
  const rel = R.hits.filter((h) => h.ids.some((id) => R.Q.needs[id])).length;
  const chars = 60 + R.hits.reduce((a, h) => a + h.text.length + 4, 0) + R.Q.q.length;
  return [
    { label: "relevant passages retrieved", value: `${rel} of ${R.hits.length}` },
    { label: "prompt length", value: `about ${Math.round(chars / 4)} tokens` },
  ];
}

export default {
  title: "Retrieval-augmented generation",
  size: [760, 420],
  layout: "wide",
  legend: [["active", "question / keyword match"], ["done", "retrieved, relevant"], ["compare", "retrieved, not relevant"], ["warn", "retrieved, outdated"]],
  code: ["score every chunk", "  against the question", "take the top k", "prompt = instructions", "  + sources + question", "model answers, citing"],
  fields: [
    { name: "question", label: "Question", type: "select", value: "refund", options: Object.entries(QUESTIONS).map(([value, q]) => ({ value, label: q.q })) },
    { name: "method", label: "Retrieval", type: "select", value: "embedding", options: [{ value: "keyword", label: "Keyword (TF-IDF)" }, { value: "embedding", label: "Embedding" }, { value: "hybrid", label: "Hybrid" }] },
    { name: "k", label: "k (passages)", type: "range", min: 1, max: 5, step: 1, value: 2 },
    { name: "size", label: "Chunk size", type: "select", value: "small", options: [{ value: "small", label: "Small (one sentence)" }, { value: "large", label: "Large (two sentences)" }] },
  ],
  setup(params) {
    const R = retrieve(params);
    const rec = new Recorder(({ step }) => scene(R, step));
    const caps = [
      `${R.U.length} chunks of a help centre, placed on a map of meaning: chunks about the same topic sit together. In a real system each is a vector of hundreds of numbers from an embedding model; this map stands in for that.`,
      R.method === "keyword"
        ? `Keyword search scores each chunk by the words it shares with the question, rare words counting more (TF-IDF, as in the program). Chunks sharing any word light up.${R.hits.length ? "" : " None share a word that matters: the question uses different words for the same idea."}`
        : `The question is embedded too (the square) and lands near chunks with similar meaning, whatever words they use.`,
      R.hits.length
        ? `Take the top ${R.k}, by ${R.method === "keyword" ? "keyword score" : R.method === "embedding" ? "similarity on the map" : "the average of both scores"}.${R.hits.some((h) => h.old) ? " One of them is an outdated policy (rose-orange): retrieval found it because it is about the right thing." : ""}`
        : `Nothing scored above zero, so there is nothing to retrieve. Keyword search fails when the question and the documents use different words; this is why embeddings, or a mix of both, are used.`,
      `The retrieved chunks go into the prompt, numbered so the answer can cite them, with an instruction to use only these sources.`,
      `The model answers from the sources and cites them. ${Object.keys(R.Q.needs).every((id) => R.hits.some((h) => h.ids.includes(id))) && !R.hits.some((h) => h.old) ? "Everything it needs was retrieved." : "What it can say is limited by what was retrieved."}`,
    ];
    caps.forEach((c, step) => rec.snap(c, { step, line: [1, 1, 3, 4, 6][step], panels: panels(R) }));
    return { state: null, frames: rec.frames };
  },
};
