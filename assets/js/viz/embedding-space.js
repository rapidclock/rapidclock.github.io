// Word vectors. Twenty-five words from the page's corpus, each stored as
// five numbers (assets/data/toy-embeddings.json, written by
// scripts/export_embeddings.py from the program on the page). The map is a
// flat view of those vectors; similarities are computed from all five.
import { Recorder } from "./engine.js";
import { fmt } from "./ml-common.js";

const DATA = await fetch(new URL("../../data/toy-embeddings.json", import.meta.url)).then((r) => r.json());
const WORDS = DATA.words;
const V = DATA.vectors;
const idx = (w) => WORDS.indexOf(w);
const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
const norm = (a) => Math.sqrt(dot(a, a));
const cos = (a, b) => dot(a, b) / (norm(a) * norm(b) || 1);

const MAP = { x: 46, y: 30, w: 330, h: 250 };
// Many words share almost the same vector in a corpus this small, so the
// flat view piles them on one spot. Nudge the dots apart (a few rounds of
// pairwise repulsion, each dot tied to its true spot) so every label reads.
const FLAT = DATA.xy.map(([a, b]) => [MAP.x + ((a + 1.05) / 2.1) * MAP.w, MAP.y + MAP.h - ((b + 1.05) / 2.1) * MAP.h]);
const LAYOUT = (() => {
  const home = FLAT;
  const pts = home.map((p) => p.slice());
  pts.forEach((p, i) => { p[0] += Math.cos(i * 2.4) * 2; p[1] += Math.sin(i * 2.4) * 2; });
  for (let it = 0; it < 300; it++) {
    for (let i = 0; i < pts.length; i++) {
      for (let j = i + 1; j < pts.length; j++) {
        const dx = (pts[j][0] - pts[i][0]) / 64;
        const dy = (pts[j][1] - pts[i][1]) / 26;
        const d = Math.hypot(dx, dy);
        if (d >= 1) continue;
        const push = (1 - d) * 0.5;
        const ux = d > 1e-6 ? dx / d : Math.cos(i + j);
        const uy = d > 1e-6 ? dy / d : Math.sin(i + j);
        pts[i][0] -= ux * push * 32; pts[i][1] -= uy * push * 13;
        pts[j][0] += ux * push * 32; pts[j][1] += uy * push * 13;
      }
      pts[i][0] += (home[i][0] - pts[i][0]) * 0.02;
      pts[i][1] += (home[i][1] - pts[i][1]) * 0.02;
      pts[i][0] = Math.max(MAP.x, Math.min(MAP.x + MAP.w, pts[i][0]));
      pts[i][1] = Math.max(MAP.y, Math.min(MAP.y + MAP.h, pts[i][1]));
    }
  }
  return pts;
})();
const px = (i) => LAYOUT[i];
const circle = (i) => {
  const t = (2 * Math.PI * i) / WORDS.length - Math.PI / 2;
  return [MAP.x + MAP.w / 2 + 125 * Math.cos(t), MAP.y + MAP.h / 2 + 125 * Math.sin(t)];
};

function vectorBars(word, out) {
  const v = V[idx(word)];
  const X = 450;
  const Y0 = 150;
  const H = 70;
  out.push({ k: "text", id: "vb-t", x: X, y: 52, text: `"${word}": its five numbers`, anchor: "start", size: 12, state: "muted" });
  out.push({ k: "edge", id: "vb-0", x1: X - 6, y1: Y0, x2: X + 170, y2: Y0, state: "muted" });
  v.forEach((x, i) => {
    const h = Math.abs(x) * H;
    const top = x >= 0 ? Y0 - h : Y0;
    const bx = X + i * 34;
    out.push({ k: "path", id: `vb${i}`, points: [[bx, top], [bx + 24, top], [bx + 24, top + h], [bx, top + h]], closed: true, fill: true, state: x >= 0 ? "done" : "compare" });
    out.push({ k: "text", id: `vbv${i}`, x: bx + 12, y: x >= 0 ? top - 6 : top + h + 14, text: fmt(x, 2), size: 10, variant: "mono" });
  });
}

function wordsLayer(out, place, stateOf) {
  WORDS.forEach((w, i) => {
    const [x, y] = place(i);
    const st = stateOf(w);
    out.push({ k: "dot", id: `d-${w}`, x, y, r: st === "muted" ? 3 : 5, state: st });
    out.push({ k: "text", id: `w-${w}`, x: x + 7, y: y - 6, text: w, anchor: "start", size: 12, state: st === "muted" ? "muted" : st === "plain" ? undefined : st });
  });
}

const PRESETS = {
  young: { label: "king → prince, from queen", sets: { a: "king", b: "prince", c: "queen" } },
  royal: { label: "man → woman, from king", sets: { a: "man", b: "woman", c: "king" } },
  own: { label: "Your own", sets: {} },
};
const wordOptions = WORDS.map((w) => ({ value: w, label: w }));

export default {
  title: "Word embeddings",
  size: [640, 310],
  layout: "wide",
  legend: [["active", "chosen word"], ["done", "nearest neighbours"], ["path", "analogy arrow"]],
  code: {
    near: ["similarity(a, b) = cosine of the angle between their vectors", "rank every other word by similarity", "keep the top three"],
    analogy: ["target = vector(C) + vector(B) − vector(A)", "find the word whose vector is closest to target", "(skipping A, B and C themselves)"],
    onehot: ["one column per word: a single 1, the rest 0", "every pair of different words: similarity 0"],
  },
  clickable: true,
  fields: [
    { name: "mode", label: "Mode", type: "select", value: "near", options: [{ value: "near", label: "Nearest neighbours" }, { value: "analogy", label: "Analogy" }, { value: "onehot", label: "One-hot (the starting problem)" }] },
    { name: "word", label: "Word", type: "select", value: "king", options: wordOptions, when: { mode: ["near", "onehot"] } },
    { name: "preset", label: "Analogy", type: "select", value: "young", when: { mode: "analogy" }, options: Object.entries(PRESETS).map(([value, p]) => ({ value, label: p.label, sets: p.sets })) },
    { name: "a", label: "A", type: "select", value: "king", options: wordOptions, when: { mode: "analogy" } },
    { name: "b", label: "B", type: "select", value: "prince", options: wordOptions, when: { mode: "analogy" } },
    { name: "c", label: "C", type: "select", value: "queen", options: wordOptions, when: { mode: "analogy" } },
  ],
  setup(params, options, clicked) {
    const mode = params.mode || "near";
    const out = [];
    let cap;
    let panels;
    if (mode === "analogy") {
      const [A, B, C] = [params.a, params.b, params.c].map((w) => (idx(w) >= 0 ? w : "man"));
      const target = V[idx(C)].map((v, i) => v + V[idx(B)][i] - V[idx(A)][i]);
      const ranked = WORDS.filter((w) => ![A, B, C].includes(w)).sort((p, q) => cos(V[idx(q)], target) - cos(V[idx(p)], target));
      const found = ranked[0];
      wordsLayer(out, (i) => px(i), (w) => (w === found ? "done" : [A, B, C].includes(w) ? "active" : "muted"));
      const [pa, pb, pc] = [A, B, C].map((w) => px(idx(w)));
      // The landing spot from the true flat view: the nudged dots would put it beside another word.
      const [fa, fb, fc] = [A, B, C].map((w) => FLAT[idx(w)]);
      const tip = [fc[0] + fb[0] - fa[0], fc[1] + fb[1] - fa[1]];
      out.push({ k: "edge", id: "arrow1", x1: pa[0], y1: pa[1], x2: pb[0], y2: pb[1], arrow: true, state: "path" });
      out.push({ k: "edge", id: "arrow2", x1: pc[0], y1: pc[1], x2: tip[0], y2: tip[1], arrow: true, state: "path", dashed: true });
      vectorBars(found, out);
      const score = cos(V[idx(found)], target);
      const len = norm(V[idx(B)].map((v, i) => v - V[idx(A)][i]));
      const apart = norm(V[idx(C)].map((v, i) => v - V[idx(A)][i]));
      cap = `${A} → ${B} is one arrow (length ${fmt(len, 2)} in five dimensions). Start the same arrow at ${C}. Leave out the three words themselves, and the nearest word to where it lands is "${found}" (similarity ${fmt(score, 2)}).`;
      if (len < 0.15) cap += ` Be suspicious: ${A} and ${B} appear in exactly the same company in this corpus, so their vectors are the same and the arrow has no length. The answer is just the word nearest ${C}. Real embeddings, trained on billions of words, learn a rough common direction for such pairs.`;
      else if (apart < 0.15) cap += ` Be suspicious: ${A} and ${C} have the same vector in this corpus, so the arrow lands on ${B} again. The answer is just the word nearest ${B}.`;
      else if (score < 0.6) cap += " That is a weak match: with 22 sentences of text, most relationships are simply not there to learn.";
      else cap += " Do not read much into it: with 25 words in five dimensions, nine questions in ten find a match of 0.6 or more, sensible or not.";
      panels = [{ label: "answer", value: found }, { label: "runner-up", value: ranked[1] }, { label: "similarity", value: fmt(score, 2) }];
    } else if (mode === "onehot") {
      const word = clicked || (idx(params.word) >= 0 ? params.word : "king");
      wordsLayer(out, circle, (w) => (w === word ? "active" : "plain"));
      cap = `One-hot: "${word}" is a column of 25 numbers with a single 1. Every word is the same distance from every other, so "${word}" is no closer to "queen" than to "bread". The model starts knowing nothing about which words are alike.`;
      panels = [{ label: "numbers per word", value: WORDS.length }, { label: "similarity between any two words", value: "0" }];
    } else {
      const word = clicked || (idx(params.word) >= 0 ? params.word : "king");
      const sims = WORDS.filter((w) => w !== word).map((w) => [w, cos(V[idx(word)], V[idx(w)])]).sort((p, q) => q[1] - p[1]);
      const top = sims.slice(0, 3);
      wordsLayer(out, (i) => px(i), (w) => (w === word ? "active" : top.some(([t]) => t === w) ? "done" : "muted"));
      const p0 = px(idx(word));
      top.forEach(([w, s], k) => {
        const p1 = px(idx(w));
        out.push({ k: "edge", id: `nb${k}`, x1: p0[0], y1: p0[1], x2: p1[0], y2: p1[1], state: "done" });
      });
      vectorBars(word, out);
      const far = sims[sims.length - 1];
      cap = `The three words most similar to "${word}": ${top.map(([w, s]) => `${w} (${fmt(s, 2)})`).join(", ")}. Least similar: ${far[0]} (${fmt(far[1], 2)}). Click any word.`;
      panels = [{ label: "nearest", value: top[0][0] }, { label: "similarity", value: fmt(top[0][1], 2) }];
    }
    if (mode !== "onehot") out.push({ k: "text", id: "map-n", x: MAP.x, y: MAP.y + MAP.h + 12, text: "a flat view of five-number vectors, nudged apart so labels read: distances are approximate", anchor: "start", size: 11, state: "muted" });
    const rec = new Recorder(() => out);
    rec.snap(cap, { code: mode === "analogy" ? "analogy" : mode === "onehot" ? "onehot" : "near", line: mode === "analogy" ? 2 : 1, panels });
    return { state: null, frames: rec.frames };
  },
  act(id, state, params, opts) {
    if (id !== "click" || !opts.target) return null;
    const m = /^[dw]-(.+)$/.exec(opts.target);
    if (!m || idx(m[1]) < 0 || params.mode === "analogy") return null;
    return this.setup(params, opts, m[1]).frames;
  },
};
