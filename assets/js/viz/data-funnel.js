// The text-data pipeline of the "Data for Language Models" page, run on the
// program's twelve documents: extract, drop exact copies, drop near copies
// (3-word shingles, Jaccard overlap), filter for quality, split by each
// document's fingerprint. A second mode compares two texts the way the near
// duplicate step does, exactly and with a MinHash signature.
import { Recorder } from "./engine.js";

const RAW = [
  "<html><body><p>Tides are caused by the pull of the moon and the sun on the oceans.</p></body></html>",
  "<div>Tides are caused by the   pull of the moon\nand the sun on the oceans.</div>",
  "<div>Tides are caused by the pull of the moon and the sun on the oceans. Share this page!</div>",
  "<p>Bread rises because yeast eats sugar and releases carbon dioxide, which stretches the dough.</p>",
  "<p>Buy now!!! Buy now!!! Buy now!!! Buy now!!! Buy now!!! Buy now!!! Buy now!!! Buy now!!!</p>",
  "<p>404</p>",
  "<p>$$$ %%% 0x3f 0x9a 0x11 ### 77 91 03 @@@ 0xff 0x00 12 13 14 15 16 17 18 19 20 21 22</p>",
  "<p>A caf\u00e9 owner can write to ana.silva@example.com to book the room for a private dinner.</p>",
  "<p>Honey never spoils because it holds very little water and is acidic enough to stop microbes.</p>",
  "<p>The heart of a blue whale is about the size of a small car and beats only a few times a minute.</p>",
  "<p>Glass is made by melting sand with soda ash and limestone, then cooling it before crystals can form.</p>",
  "<p>A leap year adds one day to February so that the calendar keeps pace with the orbit of the earth.</p>",
];

// ---- the program's functions -------------------------------------------------
const extract = (html) => html.replace(/<[^>]+>/g, " ").normalize("NFKC").replace(/\s+/g, " ").trim();
const words = (t) => t.toLowerCase().match(/[\p{L}\p{N}_]+/gu) || []; // Python's \w+ (Unicode)
function shingles(text, n = 3) {
  const w = words(text);
  const out = new Set();
  for (let i = 0; i + n <= w.length; i++) out.add(w.slice(i, i + n).join(" "));
  return out;
}
function overlap(a, b) {
  const union = new Set([...a, ...b]);
  if (!union.size) return 0;
  let shared = 0;
  for (const x of a) if (b.has(x)) shared++;
  return shared / union.size;
}
function qualityProblem(text) {
  const w = text.split(" ").filter(Boolean);
  if (w.length < 8) return "too short";
  if (new Set(w).size / w.length < 0.5) return "repetitive";
  const ok = [...text].filter((c) => /[\p{L}\s]/u.test(c)).length;
  if (ok / [...text].length < 0.8) return "mostly not words";
  return null;
}

// SHA-256, so that the train/validation split is decided exactly as the program decides it.
function sha256Hex(str) {
  const K = [0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070, 0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2];
  const bytes = [...new TextEncoder().encode(str)];
  const bits = bytes.length * 8;
  bytes.push(0x80);
  while (bytes.length % 64 !== 56) bytes.push(0);
  for (let i = 7; i >= 0; i--) bytes.push(i >= 4 ? 0 : (bits >>> (i * 8)) & 0xff);
  const H = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19];
  const rot = (x, n) => (x >>> n) | (x << (32 - n));
  for (let o = 0; o < bytes.length; o += 64) {
    const w = new Array(64);
    for (let i = 0; i < 16; i++) w[i] = (bytes[o + 4 * i] << 24) | (bytes[o + 4 * i + 1] << 16) | (bytes[o + 4 * i + 2] << 8) | bytes[o + 4 * i + 3];
    for (let i = 16; i < 64; i++) {
      const s0 = rot(w[i - 15], 7) ^ rot(w[i - 15], 18) ^ (w[i - 15] >>> 3);
      const s1 = rot(w[i - 2], 17) ^ rot(w[i - 2], 19) ^ (w[i - 2] >>> 10);
      w[i] = (w[i - 16] + s0 + w[i - 7] + s1) | 0;
    }
    let [a, b, c, d, e, f, g, h] = H;
    for (let i = 0; i < 64; i++) {
      const t1 = (h + (rot(e, 6) ^ rot(e, 11) ^ rot(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i]) | 0;
      const t2 = ((rot(a, 2) ^ rot(a, 13) ^ rot(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) | 0;
      [h, g, f, e, d, c, b, a] = [g, f, e, (d + t1) | 0, c, b, a, (t1 + t2) | 0];
    }
    H.forEach((v, i) => (H[i] = (v + [a, b, c, d, e, f, g, h][i]) | 0));
  }
  return H.map((v) => (v >>> 0).toString(16).padStart(8, "0")).join("");
}
const fingerprint = (t) => sha256Hex(t.toLowerCase());
// int(hex, 16) % 100, done digit by digit
const mod100 = (hex) => [...hex].reduce((r, ch) => (r * 16 + parseInt(ch, 16)) % 100, 0);
const whichSplit = (t) => (mod100(fingerprint(t)) < 20 ? "validation" : "train");

// MinHash with 64 seeded FNV-1a hashes (the program uses MD5; any good hash works).
function minhash(frags, n = 64) {
  const sig = [];
  for (let s = 0; s < n; s++) {
    let best = Infinity;
    for (const f of frags) {
      let h = 0x811c9dc5 ^ Math.imul(s + 1, 0x9e3779b1);
      for (const ch of `${s}:${f}`) h = Math.imul(h ^ ch.charCodeAt(0), 0x01000193);
      best = Math.min(best, h >>> 0);
    }
    sig.push(best);
  }
  return sig;
}

// ---- funnel mode ---------------------------------------------------------------
const COLS = [
  { title: "collected", x: 20 },
  { title: "exact copies out", x: 158 },
  { title: "near copies out", x: 296 },
  { title: "quality filter", x: 434 },
  { title: "split", x: 572 },
];
const CW = 126;

function funnel() {
  const docs = RAW.map(extract);
  const fate = docs.map(() => ({ stage: 4, reason: null, split: null }));
  const seen = new Map();
  docs.forEach((d, i) => {
    const fp = fingerprint(d);
    if (seen.has(fp)) Object.assign(fate[i], { stage: 1, reason: `copy of ${seen.get(fp) + 1}` });
    else seen.set(fp, i);
  });
  const kept = [];
  docs.forEach((d, i) => {
    if (fate[i].stage < 4) return;
    const twin = kept.find((k) => overlap(shingles(d), shingles(docs[k])) >= 0.7);
    if (twin != null) Object.assign(fate[i], { stage: 2, reason: `near copy of ${twin + 1}` });
    else kept.push(i);
  });
  kept.forEach((i) => {
    const p = qualityProblem(docs[i]);
    if (p) Object.assign(fate[i], { stage: 3, reason: p === "mostly not words" ? "not words" : p });
  });
  docs.forEach((d, i) => {
    if (fate[i].stage === 4) fate[i].split = whichSplit(d.replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, "<EMAIL>"));
  });
  return { docs, fate };
}

function funnelFrames() {
  const { docs, fate } = funnel();
  const counts = [0, 1, 2, 3].map((s) => fate.filter((f) => f.stage > s).length); // left after each column
  const nTrain = fate.filter((f) => f.split === "train").length;
  const draw = ({ at }) => {
    const out = [];
    COLS.forEach((c, k) => {
      const n = k < 4 ? counts[k] : `${nTrain} + ${counts[3] - nTrain}`;
      out.push({ k: "text", id: `h-${k}`, x: c.x + CW / 2, y: 20, text: c.title, size: 11, state: k === at ? "active" : undefined });
      out.push({ k: "text", id: `n-${k}`, x: c.x + CW / 2, y: 38, text: k <= at ? (k < 4 ? `${n} left` : `${nTrain} train, ${counts[3] - nTrain} val.`) : "", size: 11, variant: "mono" });
    });
    docs.forEach((d, i) => {
      const f = fate[i];
      const col = Math.min(at, f.stage);
      const dropped = f.stage < 4 && f.stage <= at;
      let y = 62 + i * 26;
      if (col === 4) y = f.split === "validation" ? 384 : y;
      const label = dropped ? f.reason : col === 4 && f.split === "validation" ? `${i + 1}. (validation)` : `${i + 1}. ${d.slice(0, 10)}…`;
      out.push({ k: "node", id: `doc-${i}`, shape: "rect", x: COLS[col].x + CW / 2, y, w: CW, h: 21, label, state: dropped ? "compare" : col === 4 ? (f.split === "train" ? "done" : "new") : col === at && at > 0 ? "active" : undefined });
    });
    return out;
  };
  const rec = new Recorder(draw);
  const caps = [
    `Twelve raw web pages, with their markup already stripped and spaces tidied (the program's extract). Each card is one document.`,
    `Exact copies: two documents with the same fingerprint (a hash of the lower-cased text) are the same text. Document 2 was document 1 with different markup.`,
    `Near copies: split each text into overlapping 3-word fragments and compare. Document 3 shares 81% of its fragments with document 1, above the 0.7 threshold.`,
    `Quality filter: too short, too repetitive, or mostly symbols. Real pipelines use many more rules, and often a small model that scores how much a page reads like good text.`,
    `Split into training and validation by each document's own fingerprint, so a document always lands on the same side, run after run. ${nTrain} train, ${counts[3] - nTrain} validation, the same split as the program.`,
  ];
  caps.forEach((c, at) => rec.snap(c, { at, line: at + 1, panels: [{ label: "documents left", value: at < 4 ? counts[at] : counts[3] }] }));
  return rec.frames;
}

// ---- near-copy mode ------------------------------------------------------------
function wordScene(id, text, shared, y0) {
  const out = [];
  const toks = text.match(/\S+/g) || [];
  const flat = words(text);
  // a word is highlighted if it belongs to any shared 3-word fragment
  const mark = new Array(flat.length).fill(false);
  for (let i = 0; i + 3 <= flat.length; i++) if (shared.has(flat.slice(i, i + 3).join(" "))) mark[i] = mark[i + 1] = mark[i + 2] = true;
  let [x, y, wi] = [24, y0, 0];
  toks.forEach((t, k) => {
    const n = (t.toLowerCase().match(/[\p{L}\p{N}_]+/gu) || []).length;
    const on = n > 0 && mark.slice(wi, wi + n).some(Boolean);
    wi += n;
    const w = t.length * 7.6 + 8;
    if (x + w > 700) [x, y] = [24, y + 26];
    out.push({ k: "node", id: `${id}-${k}`, shape: "rect", x: x + w / 2, y, w, h: 22, label: t, state: on ? "active" : "muted" });
    x += w + 4;
  });
  return out;
}

function nearFrames(params) {
  const a = String(params.a ?? "");
  const b = String(params.b ?? "");
  const th = Number(params.threshold) || 0.7;
  const [A, B] = [shingles(a), shingles(b)];
  const shared = new Set([...A].filter((s) => B.has(s)));
  const exact = overlap(A, B);
  const sa = minhash(A);
  const sb = minhash(B);
  const est = A.size && B.size ? sa.filter((v, i) => v === sb[i]).length / 64 : 0;
  const drop = exact >= th;
  const rec = new Recorder(() => [
    { k: "text", id: "ta", x: 24, y: 30, text: "text A", size: 12, anchor: "start", variant: "muted" },
    ...wordScene("a", a, shared, 54),
    { k: "text", id: "tb", x: 24, y: 170, text: "text B", size: 12, anchor: "start", variant: "muted" },
    ...wordScene("b", b, shared, 194),
    { k: "node", id: "verdict", shape: "rect", x: 360, y: 330, w: 340, h: 40, label: drop ? `dropped as a near copy (${exact.toFixed(2)} ≥ ${th})` : `kept (${exact.toFixed(2)} < ${th})`, state: drop ? "compare" : "done" },
  ]);
  rec.snap(`Highlighted words belong to a 3-word fragment that both texts contain. ${shared.size} of the ${new Set([...A, ...B]).size} different fragments are shared: an overlap of ${exact.toFixed(2)}. The 64-number signatures agree in ${Math.round(est * 64)} places, an estimate of ${est.toFixed(2)}, computed without ever comparing the texts themselves. That is what makes near-duplicate search possible across billions of pages.`, {
    line: 2,
    panels: [{ label: "exact overlap", value: exact.toFixed(2) }, { label: "MinHash estimate", value: est.toFixed(2) }, { label: "verdict", value: drop ? "dropped" : "kept", state: drop ? "compare" : "done" }],
  });
  return rec.frames;
}

export default {
  title: "Cleaning text for a language model",
  size: [720, 400],
  layout: "wide",
  legend: [["compare", "dropped"], ["done", "training data"], ["new", "validation data"]],
  code: { funnel: ["extract the text", "drop exact copies", "drop near copies", "drop low quality", "split by fingerprint"], near: ["fragments = 3-word runs", "overlap = shared / all", "signature = 64 minimums", "near copy if ≥ threshold"] },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "funnel", options: [{ value: "funnel", label: "The pipeline" }, { value: "near", label: "Near copies" }] },
    { name: "a", label: "Text A", type: "text", value: extract(RAW[0]), size: 60, when: { mode: "near" } },
    { name: "b", label: "Text B", type: "text", value: extract(RAW[2]), size: 60, when: { mode: "near" } },
    { name: "threshold", label: "Threshold", type: "range", min: 0.3, max: 0.95, step: 0.05, value: 0.7, live: true, when: { mode: "near" }, format: (v) => Number(v).toFixed(2) },
  ],
  setup(params) {
    if (params.mode === "near") return { state: null, code: this.code.near, frames: nearFrames(params) };
    return { state: null, code: this.code.funnel, frames: funnelFrames() };
  },
};
