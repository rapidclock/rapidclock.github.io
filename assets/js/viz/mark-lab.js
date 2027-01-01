// A generated picture with a faint watermark, mistreated, and three checks. A port of the page's program.
import { Recorder, rng } from "./engine.js";
import { fmt, label, num } from "./ml-common.js";
import { picture, pixelsToHref } from "./image-common.js";

const S = 128;
const clip = (v) => Math.max(0, Math.min(1, v));
const make = (f) => Float64Array.from({ length: S * S }, (_, i) => f(i % S, Math.floor(i / S)));

function scene(seed) {
  const r = rng(seed);
  const [a, b] = [r.normal(), r.normal()];
  const blobs = Array.from({ length: 12 }, () => [r.uniform(), r.uniform(), 0.05 + 0.2 * r.uniform(), 0.25 * r.normal()]);
  return make((x, y) => {
    let v = 0.5 + 0.15 * ((a * x) / S + (b * y) / S);
    for (const [cx, cy, rad, h] of blobs) v += h / (1 + Math.exp((Math.hypot(x / S - cx, y / S - cy) - rad) * 60));
    return clip(v + 0.01 * r.normal());
  });
}
const pattern = (() => {
  const r = rng(42);
  const small = Array.from({ length: 1024 }, () => (r.uniform() < 0.5 ? -1 : 1));
  return make((x, y) => small[Math.floor(y / 4) * 32 + Math.floor(x / 4)]);
})();
function blur(img, k) {
  const h = Math.floor(k / 2);
  const at = (v) => Math.max(0, Math.min(S - 1, v));
  const pass = (src, dx, dy) => make((x, y) => {
    let s = 0;
    for (let d = -h; d <= h; d++) s += src[at(y + d * dy) * S + at(x + d * dx)];
    return s / k;
  });
  return pass(pass(img, 1, 0), 0, 1);
}
// Linear in-between values: read `img` at (x0 + x * scale), for a square of n pixels a side.
function sample(img, from, n, origin, scale) {
  return Float64Array.from({ length: n * n }, (_, i) => {
    const [u, v] = [origin + (i % n) * scale, origin + Math.floor(i / n) * scale];
    const [x, y] = [Math.min(from - 2, Math.floor(u)), Math.min(from - 2, Math.floor(v))];
    const [p, q] = [u - x, v - y];
    return (1 - q) * ((1 - p) * img[y * from + x] + p * img[y * from + x + 1]) + q * ((1 - p) * img[(y + 1) * from + x] + p * img[(y + 1) * from + x + 1]);
  });
}
const CHANGES = {
  none: ["Nothing", (im) => im],
  save: ["Saved again, lossy", (im, r) => im.map((v) => clip(Math.round(v * 32) / 32 + 0.01 * r.normal()))],
  bright: ["Made brighter", (im) => im.map((v) => clip(v * 1.1 + 0.05))],
  shot: ["Screenshot at 75%", (im) => sample(sample(im, S, 96, 0, 127 / 95), 96, S, 0, 95 / 127)],
  crop: ["Edges cropped by 5%", (im) => sample(im, S, S, 6, 115 / 127)],
  mirror: ["Mirrored", (im) => make((x, y) => im[y * S + S - 1 - x])],
  blur: ["Blurred and redrawn", (im, r) => blur(im, 5).map((v) => clip(v + 0.03 * r.normal()))],
};
function score(img) {
  const soft = blur(img, 9);
  const cells = new Float64Array(1024);
  img.forEach((v, i) => { cells[Math.floor(Math.floor(i / S) / 4) * 32 + Math.floor((i % S) / 4)] += (Math.max(-0.05, Math.min(0.05, v - soft[i])) * pattern[i]) / 16; });
  const m = cells.reduce((a, b) => a + b) / 1024;
  const sd = Math.sqrt(cells.reduce((a, b) => a + (b - m) ** 2, 0) / 1024);
  return m / (sd / 32);
}
function fingerprint(img) {
  const small = Array.from({ length: 72 }, () => 0);
  for (let y = 0; y < S; y++) for (let x = 0; x < 126; x++) small[Math.floor(y / 16) * 9 + Math.floor(x / 14)] += img[y * S + x];
  const bits = [];
  for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) bits.push(small[y * 9 + x + 1] > small[y * 9 + x]);
  return bits;
}
const plain = scene(5);

export default {
  title: "Which marks survive?",
  size: [760, 430],
  layout: "wide",
  legend: [["done", "recognised"], ["warn", "not recognised"]],
  fields: [
    { name: "strength", label: "Strength", type: "range", min: 0, max: 0.1, step: 0.0025, value: 0.015, live: true, format: (v) => `${(100 * v).toFixed(2)}%` },
    { name: "change", label: "What was done", type: "select", value: "none", options: Object.entries(CHANGES).map(([value, [text]]) => ({ value, label: text })) },
  ],
  setup(params) {
    const strength = num(params.strength, 0.015, 0, 0.1);
    const change = CHANGES[params.change] ? params.change : "none";
    const marked = plain.map((v, i) => clip(v + strength * pattern[i]));
    const after = CHANGES[change][1](marked, rng(3));
    const z = score(after);
    const mine = fingerprint(marked);
    const bits = fingerprint(after).filter((b, i) => b !== mine[i]).length;
    const checks = [
      ["Signed note", change === "none", change === "none" ? "fits these exact pixels" : "the pixels have changed"],
      ["Watermark", z > 4, `score ${fmt(z, 1)}, needs more than 4`],
      ["Fingerprint", bits <= 10, `${bits} of 64 answers differ, 10 are allowed`],
    ];
    const rec = new Recorder(() => {
      const out = [
        label("a", 180, 24, "The picture as found"),
        picture("img", pixelsToHref(S, S, (x, y) => after[y * S + x]), [S, S], 20, 40, 320),
      ];
      checks.forEach(([name, ok, why], i) => {
        const y = 40 + i * 108;
        out.push({ k: "box", id: `c${i}`, x: 380, y, w: 350, h: 92, state: ok ? "done" : "warn", variant: "outline" });
        out.push(label(`n${i}`, 396, y + 28, name, { anchor: "start", size: 16 }));
        out.push(label(`r${i}`, 714, y + 28, ok ? "recognised" : "not recognised", { anchor: "end", size: 14 }));
        out.push(label(`w${i}`, 396, y + 62, why, { anchor: "start", size: 12, variant: "muted" }));
      });
      return out;
    });
    const passed = checks.filter((c) => c[1]).length;
    rec.snap(
      passed === 3 ? (strength > 0.04 ? "Recognised three times over, and by now nobody can miss the carpet." : strength > 0.0075 ? "Recognised three times over. But look closely at the even grey parts: the carpet shows." : "Recognised three times over, and the mark can't be seen.")
        : passed === 0 ? "Nobody can say any more that you made this." : change === "crop" && z <= 4 ? "The pattern is still in there, a little moved and stretched. The detector looks in the wrong places." : `${passed} of 3 checks still know${passed === 1 ? "s" : ""} it.`,
      { panels: [{ label: "each pixel moved by at most", value: `${(100 * strength).toFixed(2)}%` }] },
    );
    return { frames: rec.frames };
  },
};
