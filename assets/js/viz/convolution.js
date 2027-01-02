// Convolution. A 3×3 filter slides over an 8×8 image; at each position the
// nine pixels are multiplied by the nine weights and added, filling one cell
// of the 6×6 feature map. Optional 2×2 max pooling shrinks the map.
import { Recorder, rng } from "./engine.js";
import { fmt } from "./ml-common.js";

const IMAGES = {
  vertical: { name: "Vertical edge", px: (r, c) => (c >= 4 ? 1 : 0) },
  horizontal: { name: "Horizontal edge", px: (r) => (r >= 4 ? 1 : 0) },
  diagonal: { name: "Diagonal", px: (r, c) => (c > r ? 1 : 0) },
  square: { name: "Small square", px: (r, c) => (r >= 2 && r <= 4 && c >= 3 && c <= 5 ? 1 : 0) },
  noise: { name: "Noise", px: null },
};
const FILTERS = {
  vertical: { name: "Vertical edge", w: "-1 0 1  -1 0 1  -1 0 1" },
  horizontal: { name: "Horizontal edge", w: "-1 -1 -1  0 0 0  1 1 1" },
  blur: { name: "Blur", w: "0.11 0.11 0.11  0.11 0.11 0.11  0.11 0.11 0.11" },
  sharpen: { name: "Sharpen", w: "0 -1 0  -1 5 -1  0 -1 0" },
};

function presetImage(name) {
  if (name === "noise") {
    const r = rng(9);
    return Array.from({ length: 8 }, () => Array.from({ length: 8 }, () => (r.chance(0.5) ? 1 : 0)));
  }
  const f = (IMAGES[name] || IMAGES.vertical).px;
  return Array.from({ length: 8 }, (_, r) => Array.from({ length: 8 }, (_, c) => f(r, c)));
}

let world = { preset: null, img: null };
function image(preset) {
  if (world.preset !== preset) world = { preset, img: presetImage(preset) };
  return world.img;
}

function parseFilter(text) {
  const nums = String(text || "").replace(/−/g, "-").split(/[\s,]+/).filter(Boolean).map(Number);
  if (nums.length !== 9 || nums.some((v) => !Number.isFinite(v))) return null;
  return [nums.slice(0, 3), nums.slice(3, 6), nums.slice(6, 9)];
}

const conv = (img, w) => Array.from({ length: 6 }, (_, r) => Array.from({ length: 6 }, (_, c) => {
  let s = 0;
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) s += img[r + i][c + j] * w[i][j];
  return Math.round(s * 1000) / 1000;
}));
const pool = (m) => Array.from({ length: 3 }, (_, r) => Array.from({ length: 3 }, (_, c) => Math.max(m[2 * r][2 * c], m[2 * r][2 * c + 1], m[2 * r + 1][2 * c], m[2 * r + 1][2 * c + 1])));

const IMG = { x: 16, y: 34, cell: 30 };
const FIL = { x: 280, y: 34, cell: 34 };
const MAP = { x: 430, y: 34, cell: 32 };
const POOL = { x: 280, y: 196, cell: 30 };

// A frame is only a line: a filled box would hide the pixels and the numbers that the caption adds up.
const frame = (id, x, y, side, state) => ({ k: "path", id, points: [[x, y], [x + side, y], [x + side, y + side], [x, y + side]], closed: true, state });

function scene(img, w, out, filled, win, pooled, poolWin) {
  const s = [];
  const big = Math.max(1e-9, ...out.flat().map(Math.abs));
  s.push({ k: "text", id: "t-img", x: IMG.x, y: 20, text: "image (click to paint)", anchor: "start", size: 12, state: "muted" });
  s.push({ k: "text", id: "t-fil", x: FIL.x, y: 20, text: "3×3 filter", anchor: "start", size: 12, state: "muted" });
  s.push({ k: "text", id: "t-map", x: MAP.x, y: 20, text: "feature map", anchor: "start", size: 12, state: "muted" });
  img.forEach((row, r) => row.forEach((v, c) => s.push({ k: "cell", id: `i${r}-${c}`, x: IMG.x + c * IMG.cell, y: IMG.y + r * IMG.cell, w: IMG.cell, h: IMG.cell, value: 0.07 + v * 0.8, scale: "seq" })));
  w.forEach((row, r) => row.forEach((v, c) => s.push({ k: "cell", id: `f${r}-${c}`, x: FIL.x + c * FIL.cell, y: FIL.y + r * FIL.cell, w: FIL.cell, h: FIL.cell, value: Math.max(-1, Math.min(1, v / Math.max(1, ...w.flat().map(Math.abs)))) * 0.7, scale: "div", label: fmt(v, Number.isInteger(v) ? 0 : 2) })));
  out.forEach((row, r) => row.forEach((v, c) => {
    const on = filled(r, c);
    s.push({ k: "cell", id: `m${r}-${c}`, x: MAP.x + c * MAP.cell, y: MAP.y + r * MAP.cell, w: MAP.cell, h: MAP.cell, value: on ? (v / big) * 0.8 : 0, scale: "div", label: on ? fmt(v, Number.isInteger(v) ? 0 : 1) : "" });
  }));
  if (win) {
    const [r, c] = win;
    s.push(frame("win", IMG.x + c * IMG.cell, IMG.y + r * IMG.cell, 3 * IMG.cell, "active"));
    s.push(frame("wout", MAP.x + c * MAP.cell, MAP.y + r * MAP.cell, MAP.cell, "active"));
  }
  if (pooled) {
    s.push({ k: "text", id: "t-pool", x: POOL.x, y: POOL.y - 10, text: "after 2×2 max pooling", anchor: "start", size: 12, state: "muted" });
    pooled.forEach((row, r) => row.forEach((v, c) => {
      const on = poolWin == null || r * 3 + c <= poolWin;
      s.push({ k: "cell", id: `pl${r}-${c}`, x: POOL.x + c * POOL.cell, y: POOL.y + r * POOL.cell, w: POOL.cell, h: POOL.cell, value: on ? (v / big) * 0.8 : 0, scale: "div", label: on ? fmt(v, Number.isInteger(v) ? 0 : 1) : "" });
    }));
    if (poolWin != null) {
      const [r, c] = [Math.floor(poolWin / 3), poolWin % 3];
      s.push(frame("pwin", MAP.x + 2 * c * MAP.cell, MAP.y + 2 * r * MAP.cell, 2 * MAP.cell, "new"));
    }
  }
  return s;
}

const PANELS = [{ label: "weights in this layer", value: "9 (one 3×3 filter)" }, { label: "a dense layer, 64 pixels to 36 outputs", value: "2,304" }];

export default {
  title: "Convolution",
  size: [640, 300],
  layout: "wide",
  legend: [["active", "window"], ["done", "positive response"], ["compare", "negative response"]],
  code: ["for each position of the 3×3 window:", "  multiply the 9 pixels by the 9 weights", "  add them up: one cell of the feature map", "max pool: keep the largest of each 2×2 block"],
  clickable: true,
  fields: [
    { name: "img", label: "Image", type: "select", value: "vertical", options: Object.entries(IMAGES).map(([value, v]) => ({ value, label: v.name })) },
    { name: "filter", label: "Filter", type: "select", value: "vertical", options: Object.entries(FILTERS).map(([value, f]) => ({ value, label: f.name, sets: { weights: f.w } })) },
    { name: "weights", label: "Filter weights (9 numbers, row by row)", type: "text", value: FILTERS.vertical.w, size: 30 },
  ],
  actions: [{ id: "shift", label: "Shift image one pixel" }, { id: "pool", label: "Then max-pool 2×2" }],
  setup(params, options, note) {
    const img = image(params.img || "vertical");
    const w = parseFilter(params.weights) || parseFilter(FILTERS.vertical.w);
    const out = conv(img, w);
    const rec = new Recorder(({ upto, win }) => scene(img, w, out, (r, c) => r * 6 + c <= upto, win));
    if (note === "last") {
      rec.snap("The whole feature map.", { upto: 35, win: null, line: 3, panels: PANELS });
      return { state: { out }, frames: rec.frames };
    }
    rec.snap("Slide the 3×3 window over every position of the 8×8 image: 6 × 6 = 36 positions, so the feature map is 6 × 6.", { upto: -1, win: null, line: 1, panels: PANELS });
    for (let r = 0; r < 6; r++) {
      for (let c = 0; c < 6; c++) {
        const terms = [];
        for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) if (img[r + i][c + j] && w[i][j]) terms.push(fmt(w[i][j], Number.isInteger(w[i][j]) ? 0 : 2));
        const sum = terms.length ? `${terms.join(" + ").replace(/\+ −/g, "− ")} = ${fmt(out[r][c], Number.isInteger(out[r][c]) ? 0 : 2)}` : "0";
        rec.snap(`Row ${r + 1}, column ${c + 1}: add the weights that sit on lit pixels: ${sum}.`, { upto: r * 6 + c, win: [r, c], line: 3, panels: PANELS });
      }
    }
    const big = Math.max(...out.flat().map(Math.abs));
    rec.snap(big < 1e-9 ? "The filter found nothing anywhere: this image has no pattern this filter responds to." : `Done. Strong responses (deep colour) mark where the image matches the filter's pattern; the same nine weights were used at all 36 positions.`, { upto: 35, win: null, line: 3, panels: PANELS });
    return { state: { out }, frames: rec.frames };
  },
  act(id, state, params, opts) {
    const img = image(params.img || "vertical");
    if (id === "click") {
      const c = Math.floor((opts.x - IMG.x) / IMG.cell);
      const r = Math.floor((opts.y - IMG.y) / IMG.cell);
      if (r < 0 || r > 7 || c < 0 || c > 7) return null;
      img[r][c] = img[r][c] ? 0 : 1;
      return this.setup(params, opts, "last").frames;
    }
    if (id === "shift") {
      for (const row of img) {
        row.pop();
        row.unshift(0);
      }
      const f = this.setup(params, opts, "last").frames;
      f[0].caption = "The image moved one pixel to the right, and the response moved with it: the same filter, applied everywhere, finds the pattern wherever it is.";
      return f;
    }
    if (id === "pool") {
      const w = parseFilter(params.weights) || parseFilter(FILTERS.vertical.w);
      const out = conv(img, w);
      const pooled = pool(out);
      const rec = new Recorder(({ pw }) => scene(img, w, out, () => true, null, pooled, pw));
      for (let k = 0; k < 9; k++) {
        const [r, c] = [Math.floor(k / 3), k % 3];
        rec.snap(`Pooling block ${k + 1} of 9: keep the largest of the four values, ${fmt(pooled[r][c], Number.isInteger(pooled[r][c]) ? 0 : 1)}.`, { pw: k, line: 4, panels: PANELS });
      }
      rec.snap("The 6 × 6 map became 3 × 3. Each cell now says \"the pattern appeared somewhere in this patch\". A shift that leaves the strongest response in its patch changes nothing. One that carries it into the next patch does.", { pw: null, line: 4, panels: PANELS });
      return rec.frames;
    }
    return null;
  },
};
