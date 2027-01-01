// What a vision-language model receives: a page or a photo, shrunk to a longest
// side, cut into 16-pixel patches, and optionally joined 2 x 2.
import { Recorder } from "./engine.js";
import { label, num } from "./ml-common.js";
import { inkAt, picture, pixelsToHref } from "./image-common.js";

// The page is defined at 896 x 1152, so that shrinking it is honest work.
const W = 896;
const H = 1152;
// Letters as large as on a real sheet of paper: amounts 14 and small print 7 pixels high, which is 3.6 and 1.8 mm on A4.
const LINES = [["ACME TENTS", 60, 60, 5], ["INVOICE 1048", 60, 130, 3], ["TENT", 60, 330, 2], ["1400", 788, 330, 2], ["ROPE", 60, 380, 2], ["400", 800, 380, 2], ["PEGS", 60, 430, 2], ["40", 812, 430, 2], ["TOTAL", 650, 600, 2], ["1840", 788, 600, 2], ["CLOSED SUNDAY  SEND CLAIMS BY MAY 14", 60, 980, 1], ["LATE CLAIMS ARE NOT PAID", 60, 994, 1], ["CASH ONLY", 60, 1008, 1]];
const page = (() => {
  const g = new Float32Array(W * H).fill(0.97);
  for (const [text, x0, y0, s] of LINES) for (let y = y0; y < y0 + 7 * s; y++) for (let x = x0; x < Math.min(W, x0 + text.length * 6 * s); x++) if (inkAt(text, x, y, x0, y0, s)) g[y * W + x] = 0.08;
  for (const y of [300, 560, 940]) for (let x = 60; x < 836; x++) for (let t = 0; t < 2; t++) g[(y + t) * W + x] = 0.4;
  return (x, y) => g[y * W + x];
})();
const dog = (() => {
  const inside = (x, y, cx, cy, rx, ry) => ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 < 1;
  const C = { sky: [0.72, 0.85, 0.95], grass: [0.45, 0.68, 0.36], fur: [0.72, 0.5, 0.3], ear: [0.45, 0.3, 0.18], white: [0.95, 0.92, 0.88], black: [0.1, 0.08, 0.08] };
  return (x, y) => {
    if (inside(x, y, 360, 500, 22, 28) || inside(x, y, 536, 500, 22, 28) || inside(x, y, 448, 590, 46, 32)) return C.black;
    if (inside(x, y, 448, 630, 110, 80)) return C.white;
    if (inside(x, y, 250, 500, 70, 170) || inside(x, y, 646, 500, 70, 170)) return C.ear;
    if (inside(x, y, 448, 520, 210, 200)) return C.fur;
    if (inside(x, y, 448, 960, 250, 300)) return inside(x, y, 448, 940, 120, 220) ? C.white : C.fur;
    return y > 760 ? C.grass : C.sky;
  };
})();
const cache = {};
function shrunk(name, w, h) {
  const key = `${name}-${w}`;
  if (cache[key]) return cache[key];
  const src = name === "dog" ? dog : page;
  const [sx, sy] = [W / w, H / h];
  const step = name === "dog" ? 4 : 1;
  return (cache[key] = pixelsToHref(w, h, (x, y) => {
    let s = [0, 0, 0];
    let n = 0;
    for (let j = Math.floor(y * sy); j < Math.min(H, Math.ceil((y + 1) * sy)); j += step) for (let i = Math.floor(x * sx); i < Math.min(W, Math.ceil((x + 1) * sx)); i += step) {
      const v = src(i, j);
      s = Array.isArray(v) ? s.map((a, k) => a + v[k]) : [s[0] + v, 0, 0];
      n++;
    }
    return name === "dog" ? s.map((v) => v / n) : s[0] / n;
  }));
}

export default {
  title: "What arrives, and what it costs",
  size: [760, 470],
  layout: "wide",
  legend: false,
  fields: [
    { name: "what", label: "Picture", type: "select", value: "page", options: [{ value: "page", label: "Invoice" }, { value: "dog", label: "Photo of a dog" }] },
    { name: "side", label: "Longest side", type: "range", min: 144, max: 1152, step: 48, value: 336, live: true, format: (v) => `${v} pixels` },
    { name: "join", label: "Join 2 × 2", type: "select", value: "no", options: [{ value: "no", label: "Off" }, { value: "yes", label: "On" }] },
  ],
  setup(params) {
    const name = params.what === "dog" ? "dog" : "page";
    const cell = params.join === "yes" ? 32 : 16;
    const side = num(params.side, 336, 64, 1152);
    const h = Math.max(cell, Math.round(side / cell) * cell);
    const w = Math.max(cell, Math.round((side * W) / H / cell) * cell);
    const tokens = (w / cell) * (h / cell);
    const DW = 340;
    const DH = 437;
    const rec = new Recorder(() => {
      const out = [picture("pic", shrunk(name, w, h), [w, h], 20, 18, DW, { h: DH, smooth: true })];
      const lines = Math.max(w, h) / cell <= 40;
      for (let i = 1; i < w / cell && lines; i++) out.push({ k: "path", id: `v${i}`, points: [[20 + (i * DW * cell) / w, 18], [20 + (i * DW * cell) / w, 18 + DH]], state: "active", width: 0.6, opacity: 0.5 });
      for (let i = 1; i < h / cell && lines; i++) out.push({ k: "path", id: `h${i}`, points: [[20, 18 + (i * DH * cell) / h], [20 + DW, 18 + (i * DH * cell) / h]], state: "active", width: 0.6, opacity: 0.5 });
      out.push(label("a", 390, 40, name === "page" ? "The small print, as received" : "The face, as received", { anchor: "start" }));
      const crop = name === "page" ? [0.056, 0.844, 0.27, 0.0444] : [0.25, 0.26, 0.5, 0.36];
      out.push(picture("zoom", shrunk(name, w, h), [w, h], 390, 56, 350, { h: name === "page" ? 74 : 200, crop: [crop[0] * w, crop[1] * h, crop[2] * w, crop[3] * h], smooth: true, state: "active" }));
      if (name === "page") {
        out.push(label("b", 390, 164, "The total, as received", { anchor: "start" }));
        out.push(picture("zoom2", shrunk(name, w, h), [w, h], 390, 180, 350, { h: 60, crop: [0.699 * w, 0.5095 * h, 0.27 * w, 0.036 * h], smooth: true, state: "active" }));
      }
      out.push(label("t", 565, 320, `${tokens.toLocaleString("en-US")} tokens`, { size: 26 }));
      out.push(label("t2", 565, 352, `${w} × ${h} pixels, one token for each ${cell} × ${cell}`, { size: 12, variant: "muted" }));
      out.push(label("t3", 565, 378, `about as many as ${Math.max(1, Math.round((tokens * 0.75) / 10) * 10).toLocaleString("en-US")} words of text`, { size: 12, variant: "muted" }));
      return out;
    });
    const says = name === "dog"
      ? h < 250 ? "Already a dog. For “what animal is this?” these tokens are plenty." : "Every token beyond what the question needs is paid for and changes nothing."
      : h < 480 ? "The headline may survive. The small print is grey streaks, and the model will guess what it says." : h < 900 ? "The large figures can be read. Can you read the last three lines?" : "Everything can be read, at several times the price.";
    rec.snap(says, { panels: [{ label: "tokens", value: tokens.toLocaleString("en-US") }, { label: "pixels in each token", value: cell * cell }] });
    return { frames: rec.frames };
  },
};
