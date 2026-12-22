// The whole map of a two-number latent, for three weights of the KL rent.
// Exported from the page's program by scripts/export_images.py.
import { Recorder } from "./engine.js";
import { clamp, fmt, label, num } from "./ml-common.js";
import { picture, pixelsToHref } from "./image-common.js";

const DATA = await fetch(new URL("../../data/images-latent-map.json", import.meta.url)).then((r) => r.json());
const { side, size, maps } = DATA;
const HREF = {};
const href = (key) => {
  if (!HREF[key]) {
    const s = maps[key].pictures;
    HREF[key] = pixelsToHref(side * size, side * size, (x, y) => {
      const cell = Math.floor(y / size) * side + Math.floor(x / size);
      return parseInt(s[cell * size * size + (y % size) * size + (x % size)], 16) / 15;
    });
  }
  return HREF[key];
};
const X = 20;
const Y = 16;
const W = 420;
const STEP = W / side;

const SAYS = {
  none: "Without rent the encoder spreads out as it likes, and leaves holes between and beyond the real pictures.",
  some: "The rent has packed the real pictures into one crowd around the centre. Points inside it decode to discs.",
  much: "The rent costs more than remembering is worth. The encoder sends everything to one spot, and the decoder always draws the average picture.",
};

function build(params) {
  const key = maps[params.rent] ? params.rent : "none";
  const m = maps[key];
  const cx = num(params.across, 1, 0, side - 1);
  const cy = num(params.down, 1, 0, side - 1);
  const cell = cy * side + cx;
  const natural = [side * size, side * size];
  const odd = m.oddness[cell];
  const near = Math.min(...m.dots.map(([a, b]) => Math.hypot(((a + 1) / 2) * (side - 1) - cx, ((b + 1) / 2) * (side - 1) - cy)));
  const rec = new Recorder(() => {
    const out = [picture("map", href(key), natural, X, Y, W)];
    m.dots.forEach(([a, b], i) => out.push({ k: "dot", id: `d${i}`, x: X + STEP / 2 + ((a + 1) / 2) * (W - STEP), y: Y + STEP / 2 + ((b + 1) / 2) * (W - STEP), r: 3, state: "compare" }));
    out.push({ k: "path", id: "pick", points: [[0, 0], [1, 0], [1, 1], [0, 1]].map(([a, b]) => [X + (cx + a) * STEP, Y + (cy + b) * STEP]), closed: true, state: "active", width: 3 });
    out.push(label("bt", 610, 40, "Decoded from the chosen point"));
    out.push(picture("big", href(key), natural, 500, 60, 220, { h: 220, crop: [cx * size, cy * size, size, size], state: "active" }));
    out.push(label("o1", 610, 312, `${fmt(odd, 1)}% away from the nearest real disc`, { state: odd > 1.5 ? "warn" : null }));
    out.push(label("o2", 610, 336, near < 1.2 ? "real pictures were encoded here" : "no real picture was encoded near here", { size: 12, variant: "muted" }));
    return out;
  });
  const span = m.dots.flat();
  const used = (Math.max(...span) - Math.min(...span)) / 2;
  rec.snap(`${SAYS[key]} The map reaches ${fmt(m.half, 1)} from its centre in each direction.`, {
    panels: [
      { label: "chosen picture: distance from a real one", value: `${fmt(odd, 1)}%` },
      { label: "whole map, on average", value: `${fmt(m.oddness.reduce((a, b) => a + b, 0) / m.oddness.length, 1)}%` },
      { label: "width used by real pictures", value: `${Math.round(clamp(used, 0, 1) * 100)}%` },
    ],
  });
  return rec.frames;
}

export default {
  title: "Every picture the decoder can draw",
  size: [760, 456],
  layout: "wide",
  clickable: true,
  legend: [["compare", "real pictures, encoded"], ["active", "chosen point"]],
  fields: [
    { name: "rent", label: "KL rent", type: "select", value: "none", options: [{ value: "none", label: "No rent" }, { value: "some", label: "Some rent" }, { value: "much", label: "Too much rent" }] },
    { name: "across", label: "Across", type: "range", min: 0, max: side - 1, step: 1, value: 1, live: true, format: (v) => String(Number(v) + 1) },
    { name: "down", label: "Down", type: "range", min: 0, max: side - 1, step: 1, value: 1, live: true, format: (v) => String(Number(v) + 1) },
  ],
  runLabel: "Show",
  setup: (params) => ({ state: {}, frames: build(params) }),
  act(id, state, params, { x, y } = {}) {
    if (id !== "click" || !(x >= X && x < X + W && y >= Y && y < Y + W)) return null;
    const set = { across: String(Math.floor((x - X) / STEP)), down: String(Math.floor((y - Y) / STEP)) };
    const frames = build({ ...params, ...set });
    frames.startAt = 0;
    frames.set = set;
    return frames;
  },
};
