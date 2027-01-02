// Three ideas behind multimodal models, on pixel art.
// Patches: an image cut into squares becomes a row of tokens (ViT).
// Contrastive: two tiny linear encoders trained with CLIP's loss so each
// image lands next to its caption; then a new image is classified by caption.
// Denoise: an illustration of diffusion's reverse process (interpolation with
// fixed noise, not a trained model).
import { Recorder, rng } from "./engine.js";

const ART = {
  cat: [
    "............",
    ".#........#.",
    ".##......##.",
    ".###....###.",
    ".##########.",
    ".#..####..#.",
    ".#.o####o.#.",
    ".##########.",
    ".####vv####.",
    "..########..",
    "...######...",
    "............",
  ],
  house: [
    ".....##.....",
    "....####....",
    "...######...",
    "..########..",
    ".##########.",
    "############",
    "..########..",
    "..#oo##oo#..",
    "..#oo##oo#..",
    "..########..",
    "..####..##..",
    "..####..##..",
  ],
  seven: [
    "............",
    ".##########.",
    ".##########.",
    ".........##.",
    "........##..",
    ".......##...",
    "......##....",
    ".....##.....",
    "....##......",
    "....##......",
    "....##......",
    "............",
  ],
  tree: [
    ".....##.....",
    "....####....",
    "...######...",
    "..########..",
    "...######...",
    "..########..",
    ".##########.",
    "..########..",
    ".....vv.....",
    ".....vv.....",
    ".....vv.....",
    "....vvvv....",
  ],
  // an unseen cat: different ears and face, for zero-shot classification
  cat2: [
    "............",
    "............",
    ".##......##.",
    ".###....###.",
    ".##########.",
    ".##########.",
    ".#.o.##.o.#.",
    ".##########.",
    ".##########.",
    ".####vv####.",
    "..########..",
    "....####....",
  ],
};
const SHADE = { ".": 0, "#": 0.7, o: 1, v: 0.35 };
const pixels = (name) => ART[name].map((row) => [...row].map((ch) => SHADE[ch]));

// ---- patches ---------------------------------------------------------------
function patchFrames(params) {
  const img = pixels(ART[params.image] ? params.image : "cat");
  const s = Number(params.patch) || 3;
  const per = 12 / s;
  const count = per * per;
  const C = 20;
  const X = 30;
  const Y = 40;
  // where each patch goes in the token row
  const gap = count > 16 ? 6 : 14;
  const tc = Math.min(14, Math.floor((720 - gap * (count - 1)) / count / s));
  const rowW = count * (s * tc + gap) - gap;
  const rx = Math.max(10, (760 - rowW) / 2);
  const ry = 250;
  const draw = ({ stage }) => {
    const out = [];
    img.forEach((row, i) => row.forEach((v, j) => {
      const p = Math.floor(i / s) * per + Math.floor(j / s);
      const lifted = stage >= 2;
      const x = lifted ? rx + p * (s * tc + gap) + (j % s) * tc : X + j * C;
      const y = lifted ? ry - (s * tc) / 2 + (i % s) * tc : Y + i * C;
      out.push({ k: "cell", id: `px${i}-${j}`, x, y, w: (lifted ? tc : C) - 1, h: (lifted ? tc : C) - 1, value: Math.max(v, 0.07), scale: "seq" });
    }));
    if (stage >= 1 && stage < 2) {
      for (let g = 0; g <= per; g++) {
        out.push({ k: "path", id: `gv${g}`, points: [[X + g * s * C - 0.5, Y - 4], [X + g * s * C - 0.5, Y + 12 * C + 4]], state: "active", width: 2 });
        out.push({ k: "path", id: `gh${g}`, points: [[X - 4, Y + g * s * C - 0.5], [X + 12 * C + 4, Y + g * s * C - 0.5]], state: "active", width: 2 });
      }
    }
    if (stage >= 1) {
      for (let p = 0; p < count; p++) {
        const x = stage >= 2 ? rx + p * (s * tc + gap) + (s * tc) / 2 : X + ((p % per) + 0.5) * s * C;
        const y = stage >= 2 ? ry + (s * tc) / 2 + 12 : Y + (Math.floor(p / per) + 0.5) * s * C;
        if (stage >= 2 || count <= 16) out.push({ k: "text", id: `pn${p}`, x, y, text: String(p + 1), size: count > 16 ? 9 : 11, state: stage >= 2 ? null : "active", variant: "mono" });
      }
    }
    if (stage >= 2) out.push({ k: "text", id: "row-t", x: 380, y: ry - (s * tc) / 2 - 18, text: `${count} tokens, each ${s}×${s} = ${s * s} numbers, numbered by position`, size: 12, variant: "muted" });
    if (stage >= 3) out.push({ k: "text", id: "next", x: 380, y: 340, text: "→ one linear layer each, plus position, then a transformer", size: 12, anchor: "middle" });
    return out;
  };
  const rec = new Recorder(draw);
  const panels = [
    { label: "tokens", value: String(count) },
    { label: "numbers per token", value: `${s * s} (×3 for colour)` },
  ];
  rec.snap("A 12×12 image: 144 pixels. A transformer reads sequences of vectors, so the image has to become one.", { stage: 0, line: 1, code: "patches", panels });
  rec.snap(`Cut it into ${s}×${s} squares: ${per} across and ${per} down.`, { stage: 1, line: 1, code: "patches", panels });
  rec.snap(`Lift the squares out in reading order. Each one, flattened, is one token: ${count} tokens of ${s * s} numbers.`, { stage: 2, line: 2, code: "patches", panels });
  rec.snap(`Each patch goes through one linear layer and gets a position added, exactly like a word token. A real Vision Transformer cuts a 224×224 colour image into 16×16 patches: (224 / 16)² = 196 tokens of 16 × 16 × 3 = 768 numbers.`, { stage: 3, line: 3, code: "patches", panels });
  return rec.frames;
}

// ---- contrastive -------------------------------------------------------------
const NAMES = ["cat", "house", "seven", "tree"];
const CAPTIONS = ["a cat", "a house", "the digit 7", "a tree"];
const VOCAB = ["a", "the", "cat", "house", "digit", "7", "tree"];
const TEMP = 0.25;
// 4×4 block averages of the 12×12 image: the image encoder's input
const features = (name) => {
  const p = pixels(name);
  const f = [];
  for (let bi = 0; bi < 4; bi++) for (let bj = 0; bj < 4; bj++) {
    let s = 0;
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) s += p[bi * 3 + i][bj * 3 + j];
    f.push(s / 9 - 0.35);
  }
  return f;
};
const words = (cap) => VOCAB.map((w) => (cap.split(" ").includes(w) ? 1 : 0));
const IMG_F = NAMES.map(features);
const TXT_F = CAPTIONS.map(words);
const DIM = 3;

const embed = (W, f) => {
  const v = W.map((row) => row.reduce((s, w, i) => s + w * f[i], 0));
  const n = Math.hypot(...v) || 1;
  return v.map((x) => x / n);
};
function lossOf(Wi, Wt, pair) {
  const I = IMG_F.map((f) => embed(Wi, f));
  const T = TXT_F.map((f) => embed(Wt, f));
  const S = I.map((a) => T.map((b) => a.reduce((s, v, k) => s + v * b[k], 0) / TEMP));
  const ce = (rows, target) => rows.reduce((acc, z, r) => {
    const m = Math.max(...z);
    const lse = m + Math.log(z.reduce((s, v) => s + Math.exp(v - m), 0));
    return acc - (z[target(r)] - lse);
  }, 0) / rows.length;
  const cols = T.map((_, c) => S.map((row) => row[c]));
  const inv = pair.map((_, c) => pair.indexOf(c));
  return { loss: (ce(S, (r) => pair[r]) + ce(cols, (c) => inv[c])) / 2, S, I, T };
}

function train(pairing) {
  const r = rng(4);
  const Wi = Array.from({ length: DIM }, () => Array.from({ length: 16 }, () => r.normal(0, 0.5)));
  const Wt = Array.from({ length: DIM }, () => Array.from({ length: VOCAB.length }, () => r.normal(0, 0.5)));
  const pair = pairing === "shuffled" ? [2, 3, 1, 0] : [0, 1, 2, 3];
  const snaps = [];
  const LR = 0.06;
  for (let step = 0; step <= 120; step++) {
    const cur = lossOf(Wi, Wt, pair);
    if (step % 10 === 0) snaps.push({ step, ...cur, Wi: Wi.map((x) => x.slice()), Wt: Wt.map((x) => x.slice()) });
    // finite-difference gradient: 69 numbers, cheap enough
    const grads = [];
    for (const W of [Wi, Wt]) for (const row of W) for (let k = 0; k < row.length; k++) {
      const keep = row[k];
      row[k] = keep + 1e-4;
      const up = lossOf(Wi, Wt, pair).loss;
      row[k] = keep - 1e-4;
      const down = lossOf(Wi, Wt, pair).loss;
      row[k] = keep;
      grads.push((up - down) / 2e-4);
    }
    let g = 0;
    for (const W of [Wi, Wt]) for (const row of W) for (let k = 0; k < row.length; k++) row[k] -= LR * grads[g++];
  }
  return { pair, snaps };
}

function softmaxRow(z) {
  const m = Math.max(...z);
  const e = z.map((v) => Math.exp(v - m));
  const s = e.reduce((a, b) => a + b, 0);
  return e.map((v) => v / s);
}

function icon(id, name, x, y, c, state) {
  return pixels(name).flatMap((row, i) => row.map((v, j) => ({ k: "cell", id: `${id}-${i}-${j}`, x: x + j * c, y: y + i * c, w: c, h: c, value: v, scale: "seq", state })));
}

function clipScene(sn, { classify = false, pair } = {}) {
  const out = [];
  const X = 150;
  const Y = 70;
  const CS = 58;
  CAPTIONS.forEach((cap, c) => out.push({ k: "text", id: `cap${c}`, x: X + c * CS + CS / 2, y: Y - 14, text: cap, size: 11 }));
  const rows = classify ? [...NAMES, "cat2"] : NAMES;
  rows.forEach((name, r) => {
    const y = Y + r * CS + (r === 4 ? 16 : 0);
    out.push(...icon(`im${r}`, name, 70, y + 5, 4));
    const f = features(name);
    const v = embed(sn.Wi, f);
    const sims = sn.T.map((t) => t.reduce((s, x, k) => s + x * v[k], 0) / TEMP);
    const p = softmaxRow(sims);
    const best = p.indexOf(Math.max(...p));
    p.forEach((pv, c) => out.push({ k: "cell", id: `m${r}-${c}`, x: X + c * CS, y, w: CS - 4, h: CS - 4, value: pv, scale: "seq", label: pv.toFixed(2), state: (r < 4 && pair[r] === c) || (r === 4 && c === best) ? "active" : undefined }));
  });
  if (classify) out.push({ k: "text", id: "new-t", x: 30, y: Y + 4 * CS + 16 + 27, text: "new", size: 11, variant: "muted", anchor: "start" });
  // the shared embedding space, flattened to its first two numbers
  const PX = 560;
  const PY = 200;
  const R = 120;
  out.push({ k: "path", id: "ring", points: Array.from({ length: 61 }, (_, i) => [PX + R * Math.cos((i / 60) * 2 * Math.PI), PY + R * Math.sin((i / 60) * 2 * Math.PI)]), state: "muted" });
  out.push({ k: "text", id: "ring-t", x: PX, y: PY + R + 26, text: "shared space (first two of three numbers)", size: 11, variant: "muted" });
  // a caption's label stands to the right of its square, an image's label on the side with more room
  const taken = sn.T.map((t, c) => ({ x: PX + R * t[0], y: PY - R * t[1], w: 20 + 6 * CAPTIONS[c].length }));
  const covered = (x, y, w) => taken.reduce((s, q) => s + (Math.abs(q.y - y) < 12 ? Math.max(0, Math.min(x + w, q.x + q.w) - Math.max(x, q.x)) : 0), 0);
  sn.I.forEach((v, i) => {
    const x = PX + R * v[0], y = PY - R * v[1], name = NAMES[i] === "seven" ? "image of 7" : `image of ${NAMES[i]}`, w = 10 + 6 * name.length;
    const right = covered(x, y, w) < covered(x - w, y, w);
    taken.push({ x: right ? x : x - w, y, w });
    out.push({ k: "dot", id: `pi${i}`, x, y, r: 6, state: "path" });
    out.push({ k: "text", id: `pil${i}`, x: x + (right ? 10 : -10), y, text: name, size: 10, anchor: right ? "start" : "end" });
  });
  sn.T.forEach((v, c) => {
    out.push({ k: "dot", id: `pt${c}`, x: PX + R * v[0], y: PY - R * v[1], r: 6, shape: "square", state: "done" });
    out.push({ k: "text", id: `ptl${c}`, x: PX + R * v[0] + 10, y: PY - R * v[1], text: `"${CAPTIONS[c]}"`, size: 10, anchor: "start", state: "done" });
  });
  if (classify) {
    const v = embed(sn.Wi, features("cat2"));
    out.push({ k: "dot", id: "pnew", x: PX + R * v[0], y: PY - R * v[1], r: 7, shape: "cross", state: "active" });
  }
  return out;
}

function clipFrames(params, classify = false) {
  const T = train(params.pairing);
  const rec = new Recorder(({ sn, cls }) => clipScene(sn, { classify: cls, pair: T.pair }));
  const shuffled = params.pairing === "shuffled";
  const panels = (sn) => [
    { label: "training step", value: String(sn.step) },
    { label: "contrastive loss", value: sn.loss.toFixed(2) },
  ];
  T.snaps.forEach((sn, n) => {
    let cap;
    if (n === 0) cap = `Two untrained encoders: one turns each image into a vector, the other each caption. Each cell is how strongly a row's image picks a column's caption (a softmax over the row). The target pairs are outlined${shuffled ? ", and they are deliberately wrong" : ""}.`;
    else if (n === T.snaps.length - 1) cap = shuffled
      ? `Loss ${sn.loss.toFixed(2)}. The encoders learned exactly the pairing they were given, wrong as it is: the cat now matches "${CAPTIONS[T.pair[0]]}". Contrastive training learns whatever the data pairs together, which is why caption quality matters.`
      : `Loss ${sn.loss.toFixed(2)}. Each image now sits next to its own caption in the shared space, and far from the others. Press "Classify a new image".`;
    else cap = `Step ${sn.step}: gradient descent on CLIP's loss pulls each image towards its own caption and pushes it from the others. Loss ${sn.loss.toFixed(2)}.`;
    rec.snap(cap, { sn, cls: false, line: n === 0 ? 1 : 3, code: "clip", panels: panels(sn) });
  });
  if (classify) {
    const sn = T.snaps[T.snaps.length - 1];
    const v = embed(sn.Wi, features("cat2"));
    const p = softmaxRow(sn.T.map((t) => t.reduce((s, x, k) => s + x * v[k], 0) / TEMP));
    const best = p.indexOf(Math.max(...p));
    rec.snap(`A cat drawing the encoders never saw. Compare its vector with the four captions: the closest is "${CAPTIONS[best]}" (${Math.round(p[best] * 100)}%). Classification with no classifier trained for it, which is how CLIP does zero-shot classification.${shuffled ? " With the shuffled training, the answer inherits the wrong pairing." : ""}`, { sn, cls: true, line: 4, code: "clip", panels: panels(sn) });
    rec.frames.startAt = rec.frames.length - 1;
  }
  return rec.frames;
}

// ---- denoise -----------------------------------------------------------------
const SMILE = [
  "..####..",
  ".#....#.",
  "#.#..#.#",
  "#......#",
  "#.#..#.#",
  "#..##..#",
  ".#....#.",
  "..####..",
].map((row) => [...row].map((ch) => (ch === "#" ? 1 : 0)));
const NOISE = (() => {
  const r = rng(21);
  return SMILE.map((row) => row.map(() => r.normal(0.5, 0.35)));
})();
const mix = (k) => {
  const a = (k / 10) ** 1.5; // how much of the clean image is left at step k
  return SMILE.map((row, i) => row.map((v, j) => Math.max(0, Math.min(1, a * v + (1 - a) * NOISE[i][j]))));
};

function denoiseFrames(params) {
  const k = Math.round(Number(params.step) || 0);
  const out = [];
  const C = 30;
  mix(k).forEach((row, i) => row.forEach((v, j) => out.push({ k: "cell", id: `d${i}-${j}`, x: 40 + j * C, y: 40 + i * C, w: C - 2, h: C - 2, value: v, scale: "seq" })));
  for (let s = 0; s <= 10; s++) {
    mix(s).forEach((row, i) => row.forEach((v, j) => out.push({ k: "cell", id: `t${s}-${i}-${j}`, x: 330 + (s % 6) * 70 + j * 7, y: 60 + Math.floor(s / 6) * 100 + i * 7, w: 7, h: 7, value: v, scale: "seq", state: s === k ? "active" : undefined })));
    out.push({ k: "text", id: `tl${s}`, x: 330 + (s % 6) * 70 + 28, y: 60 + Math.floor(s / 6) * 100 + 70, text: s === 0 ? "noise" : s === 10 ? "image" : `step ${s}`, size: 10, variant: s === k ? null : "muted" });
  }
  out.push({ k: "text", id: "note", x: 330, y: 300, text: "an illustration: noise blended away on a fixed schedule, not a trained model", size: 11, variant: "muted", anchor: "start" });
  const rec = new Recorder(() => out);
  const cap = k === 0
    ? "Step 0: pure noise. A diffusion model starts here and, at each step, predicts the noise in the picture and removes a little of it."
    : k === 10
      ? "Step 10: the clean image. A trained network gets here by predicting noise at each step, steered by a text embedding; this blend only shows the shape of the process."
      : `Step ${k} of 10: ${Math.round((k / 10) ** 1.5 * 100)}% image, the rest noise. The coarse shape appears before the details, as it does in real diffusion.`;
  rec.snap(cap, { line: k === 10 ? 4 : 3, code: "denoise", panels: [{ label: "step", value: `${k} of 10` }] });
  return rec.frames;
}

export default {
  title: "Images as tokens, images next to words",
  size: [760, 420],
  layout: "wide",
  legend: [["active", "highlighted"], ["path", "image vector"], ["done", "caption vector"]],
  code: {
    patches: ["cut image into s×s squares", "flatten each: one token", "linear layer + position"],
    clip: ["I = image_encoder(images)", "T = text_encoder(captions)", "loss = cross-entropy on I·Tᵀ", "classify: nearest caption"],
    denoise: ["x = pure noise", "repeat for each step:", "  remove predicted noise", "return x"],
  },
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "patches", options: [{ value: "patches", label: "Patches" }, { value: "clip", label: "Contrastive" }, { value: "denoise", label: "Denoise" }] },
    { name: "image", label: "Image", type: "select", value: "cat", when: { mode: "patches" }, options: [{ value: "cat", label: "Cat" }, { value: "house", label: "House" }, { value: "seven", label: "Digit 7" }] },
    { name: "patch", label: "Patch size", type: "select", value: "3", when: { mode: "patches" }, options: ["2", "3", "4", "6"].map((v) => ({ value: v, label: `${v} × ${v}` })) },
    { name: "pairing", label: "Captions", type: "select", value: "correct", when: { mode: "clip" }, options: [{ value: "correct", label: "Correct pairs" }, { value: "shuffled", label: "Shuffled" }] },
    { name: "step", label: "Denoising step", type: "range", min: 0, max: 10, step: 1, value: 0, live: true, when: { mode: "denoise" } },
  ],
  actions: [
    { id: "run", label: "Run", when: { mode: ["patches", "clip"] } },
    { id: "classify", label: "Classify a new image", when: { mode: "clip" } },
  ],
  setup(params) {
    if (params.mode === "clip") return { state: null, frames: clipFrames(params) };
    if (params.mode === "denoise") return { state: null, frames: denoiseFrames(params) };
    return { state: null, frames: patchFrames(params) };
  },
  act(id, state, params) {
    if (id !== "classify") return null;
    return clipFrames(params, true);
  },
};
