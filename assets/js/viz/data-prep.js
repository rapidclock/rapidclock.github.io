// Preparing data. Two views of the same listings, which come from running
// the program on the page (scripts/export_d1_listings.py writes them):
// the cleaning pipeline applied to eight sample rows, and the loss surface
// gradient descent has to walk with raw or standardised features.
import { Recorder, plot } from "./engine.js";
import { contours, fmt, mean, num } from "./ml-common.js";

const DATA = await fetch(new URL("../../data/d1_listings.json", import.meta.url)).then((r) => r.json());

/* ---------------- The table ---------------- */

const COLS = {
  index: { head: "#", w: 40 },
  size: { head: "size m²", w: 78 },
  rooms: { head: "rooms", w: 62 },
  missing: { head: "size missing", w: 96 },
  district: { head: "district", w: 78 },
  centre: { head: "centre", w: 62 },
  north: { head: "north", w: 62 },
  south: { head: "south", w: 62 },
  rent: { head: "rent €", w: 78 },
};

function tableScene(rows, cols, cellOf) {
  const out = [];
  const gap = 4;
  const H = 28;
  let x = 10;
  const xs = {};
  for (const c of cols) {
    xs[c] = x;
    x += COLS[c].w + gap;
  }
  for (const c of cols) out.push({ k: "text", id: `h-${c}`, x: xs[c] + COLS[c].w / 2, y: 16, text: COLS[c].head, size: 12, variant: "muted" });
  rows.forEach((r, i) => {
    for (const c of cols) {
      const { label, state } = cellOf(r, c);
      out.push({ k: "node", shape: "rect", id: `c-${r.index}-${c}`, x: xs[c] + COLS[c].w / 2, y: 44 + i * (H + gap), w: COLS[c].w, h: H, label, state });
    }
  });
  return out;
}

function tableFrames() {
  const all = DATA.sample.map((r) => ({ ...r }));
  const fill = DATA.size_fill;
  const [mSize, mRooms] = DATA.mean;
  const [sSize, sRooms] = DATA.std;
  const raw = (r, c) => {
    if (c === "index") return { label: String(r.index), state: "muted" };
    if (c === "size") return { label: r.size == null ? "—" : fmt(r.size, 1) };
    if (c === "rent") return { label: fmt(r.rent, 0) };
    return { label: String(r[c]) };
  };
  const faults = (r, c) => {
    const base = raw(r, c);
    if (c === "size" && (r.size == null || r.size > 500)) return { ...base, state: "compare" };
    if (c === "rent" && r.rent <= 0) return { ...base, state: "compare" };
    if ((r.index === 20 || r.index === 200) && c !== "index") return { ...base, state: "warn" };
    return base;
  };
  const steps = [];
  let rows = all;
  let cols = ["index", "size", "rooms", "district", "rent"];
  let cell = raw;
  const snap = (caption, line) => steps.push({ rows: rows.slice(), cols: cols.slice(), cell, caption, line });

  snap(`Eight of the ${203} scraped listings, as they arrived. Each row is a flat: size, rooms, district, and the rent we want to predict.`, 0);
  cell = faults;
  snap("Look before you touch. Row 3 is 7,400 m² (someone typed 7400 for 74.00). Row 8 has a rent of −1, a form's code for \"unknown\". Row 17 has no size. Rows 20 and 200 are the same listing scraped twice.", 0);
  rows = rows.filter((r) => r.index !== 200);
  snap("An exact duplicate teaches nothing new, and could land in both the training and the test set. Keep one copy.", 1);
  rows = rows.filter((r) => r.rent > 0);
  snap("Row 8's label is impossible, so there is nothing to learn from it: drop the whole row.", 1);
  rows = rows.map((r) => (r.size != null && r.size > 500 ? { ...r, size: null, wasTypo: true } : r));
  cell = (r, c) => (c === "size" && r.size == null ? { label: "—", state: "compare" } : raw(r, c));
  snap("Row 3's size is impossible but its rent, rooms and district are fine. Keep the row and mark the size as missing. Different faults, different treatments.", 2);
  cols = ["index", "size", "rooms", "missing", "district", "rent"];
  cell = (r, c) => {
    if (c === "size" && r.size == null) return { label: fmt(fill, 1), state: "active" };
    if (c === "missing") return { label: r.size == null ? "1" : "0", state: r.size == null ? "active" : undefined };
    return raw(r, c);
  };
  snap(`Split first, then fill. The gaps get ${fmt(fill, 1)}, the median size of the training rows only, and a new column records which sizes were filled in.`, 4);
  cols = ["index", "size", "rooms", "missing", "centre", "north", "south", "rent"];
  const filled = cell;
  cell = (r, c) => {
    if (["centre", "north", "south"].includes(c)) return { label: r.district === c ? "1" : "0", state: r.district === c ? "done" : undefined };
    return filled(r, c);
  };
  snap("A model cannot multiply by \"north\". The district becomes three columns, with a 1 in the one that applies: one-hot encoding.", 5);
  const coded = cell;
  cell = (r, c) => {
    const size = r.size == null ? fill : r.size;
    if (c === "size") return { label: fmt((size - mSize) / sSize, 2), state: "new" };
    if (c === "rooms") return { label: fmt((r.rooms - mRooms) / sRooms, 2), state: "new" };
    return coded(r, c);
  };
  snap(`Standardise: size becomes (size − ${fmt(mSize, 1)}) ÷ ${fmt(sSize, 1)} and rooms becomes (rooms − ${fmt(mRooms, 2)}) ÷ ${fmt(sRooms, 2)}, using the training rows' mean and spread. Both columns now sit around 0 with a spread of 1.`, 6);
  cell = (r, c) => {
    const v = coded(r, c);
    const size = r.size == null ? fill : r.size;
    if (c === "size") return { label: fmt((size - mSize) / sSize, 2) };
    if (c === "rooms") return { label: fmt((r.rooms - mRooms) / sRooms, 2) };
    return { label: v.label, state: c === "index" ? "muted" : undefined };
  };
  snap("This is what the model sees: every column a number, on comparable scales. The fill value, the categories, the means and the spreads are the recipe, learned once from the training rows and replayed on every new listing.", 6);

  const rec = new Recorder(({ s }) => tableScene(s.rows, s.cols, s.cell));
  steps.forEach((s, i) => rec.snap(s.caption, { s, code: "table", line: s.line + 1, panels: [{ label: "rows", value: s.rows.length }, { label: "columns", value: s.cols.length - 1 }, { label: "step", value: `${i + 1} of ${steps.length}` }] }));
  return rec.frames;
}

/* ---------------- What gradient descent sees ---------------- */

// A model that uses size alone, rent = w × size + b, so the whole loss
// surface fits on a flat picture with two dials: w and b. Gradient descent
// is the page's fit_line: w starts at 0, b at the average rent.
const SIZE = DATA.train.x.map((r) => r[0]);
const RENT = DATA.train.y;
const TSIZE = DATA.test.x.map((r) => r[0]);
const TRENT = DATA.test.y;
const scaleSize = (xs, scaled) => (scaled ? xs.map((v) => (v - DATA.mean[0]) / DATA.std[0]) : xs);
const mseOf = (x, y, w, b) => mean(y.map((v, i) => (w * x[i] + b - v) ** 2));

function lineFit(x, y) {
  const mx = mean(x);
  const my = mean(y);
  let sxy = 0;
  let sxx = 0;
  x.forEach((v, i) => { sxy += (v - mx) * (y[i] - my); sxx += (v - mx) ** 2; });
  return [sxy / sxx, my - (sxy / sxx) * mx];
}

const VIEWS = {
  raw: { x: [-2, 18], y: [-100, 1400], grid: 110, xLabel: "w: euros per m²", yLabel: "b: euros" },
  scaled: { x: [-75, 425], y: [902, 1402], grid: 48, xLabel: "w: euros per spread of size", yLabel: "b: euros" },
};
const SHOW = [0, 1, 2, 3, 5, 8, 12, 20, 30, 50, 80, 120, 200, 300, 400, 500];

function descentFrames(params) {
  const scaled = params.features === "scaled";
  const lr = 10 ** num(params.lr, scaled ? -1 : -4, -5, 0);
  const x = scaleSize(SIZE, scaled);
  const xt = scaleSize(TSIZE, scaled);
  const y = RENT;
  const V = VIEWS[scaled ? "scaled" : "raw"];
  const best = lineFit(x, y);
  const lmin = mseOf(x, y, best[0], best[1]);
  const testErr = ([w, b]) => {
    const e = Math.sqrt(mseOf(xt, TRENT, w, b));
    return Number.isFinite(e) ? e : Infinity;
  };
  const start = [0, mean(y)];
  const baseline = testErr(start);
  const bestErr = testErr(best);
  let [w, b] = start;
  const hist = [[w, b]];
  for (let t = 0; t < 500; t++) {
    const err = x.map((v, i) => w * v + b - y[i]);
    const gw = 2 * mean(err.map((e, i) => e * x[i]));
    const gb = 2 * mean(err);
    w -= lr * gw;
    b -= lr * gb;
    if (!Number.isFinite(w + b) || Math.abs(w) + Math.abs(b) > 1e9) [w, b] = [NaN, NaN];
    hist.push([w, b]);
  }
  const P = plot({ x: 64, y: 16, w: 280, h: 260, xDomain: V.x, yDomain: V.y, xLabel: V.xLabel, yLabel: V.yLabel, ticks: 4 });
  const lines = contours((a, c) => mseOf(x, y, a, c), V.x, V.y, [1.03, 1.15, 1.4, 2, 3, 5, 8].map((k) => lmin * k), V.grid);
  const clampPt = ([a, c]) => (Number.isFinite(a) ? [P.sx(Math.max(V.x[0], Math.min(V.x[1], a))), P.sy(Math.max(V.y[0], Math.min(V.y[1], c)))] : null);
  const BX = 410;
  const barW = 200;
  const top = Math.max(baseline, 400);
  const bar = (id, label, v, yy, state) => {
    const wpx = Number.isFinite(v) ? Math.max(2, Math.min(1, v / top) * barW) : barW;
    return [
      { k: "text", id: `${id}-l`, x: BX, y: yy - 8, text: `${label}: ${Number.isFinite(v) ? `${fmt(v, 0)} €` : "blew up"}`, anchor: "start", size: 12, state },
      { k: "path", id: `${id}-b`, points: [[BX, yy], [BX + wpx, yy], [BX + wpx, yy + 14], [BX, yy + 14]], closed: true, fill: true, state },
    ];
  };
  const draw = ({ k }) => {
    const scene = [...P.prims];
    lines.forEach((l, i) => scene.push({ k: "path", id: `ct${i}`, points: l.points.map(([u, v]) => [P.sx(u), P.sy(v)]), state: "muted", width: 1.2 }));
    scene.push({ k: "dot", id: "opt", x: P.sx(best[0]), y: P.sy(best[1]), r: 6, shape: "cross", state: "done" });
    const trail = [];
    for (const s of SHOW) if (s <= k) { const pt = clampPt(hist[s]); if (pt) trail.push(pt); }
    while (trail.length < SHOW.length) trail.push(trail[trail.length - 1]);
    scene.push({ k: "path", id: "trail", points: trail, state: "path" });
    const here = clampPt(hist[k]) || trail[trail.length - 1];
    scene.push({ k: "dot", id: "here", x: here[0], y: here[1], r: 6, state: Number.isFinite(hist[k][0]) ? "active" : "warn" });
    scene.push({ k: "text", id: "et", x: BX, y: 24, text: "typical error on the 50 test flats", anchor: "start", size: 13, state: "muted" });
    scene.push(...bar("b0", "always guess the average", baseline, 60, "muted"));
    scene.push(...bar("b1", `after ${k} steps`, testErr(hist[k]), 110, "compare"));
    scene.push(...bar("b2", "best this model can do", bestErr, 160, "done"));
    scene.push({ k: "text", id: "note", x: BX, y: 216, text: "model: rent = w × size + b", anchor: "start", size: 12, variant: "mono", state: "muted" });
    return scene;
  };
  const rec = new Recorder(draw);
  const lrText = String(Number(lr.toPrecision(2)));
  SHOW.forEach((k, i) => {
    const hk = hist[k];
    const err = testErr(hk);
    let cap;
    if (k === 0) cap = scaled
      ? `Standardised size: centred on 0 with a spread of 1. The contours are circles, so downhill points straight at the minimum (the cross). Step size ${lrText}.`
      : `Raw size, 30 to 120 m². Nudge w by 1 and every prediction moves by about 77 euros; nudge b by 1 and they move by 1 euro. The loss is steep along w and gentle along b, and one step size has to serve both. Step size ${lrText}.`;
    else if (!Number.isFinite(hk[0])) cap = `Step ${k}: the dials have blown up. The step is too big for the steep direction, so every step overshoots further than the last.`;
    else if (i === SHOW.length - 1) cap = err - bestErr < 3
      ? `After 500 steps the error is ${fmt(err, 0)} euros, as good as this model gets.`
      : `After 500 steps the error is still ${fmt(err, 0)} euros against a possible ${fmt(bestErr, 0)}. ${scaled ? (lr > 0.5 ? "Every step jumps across the bowl and lands almost as far from the cross as before. Try a smaller step." : "Try a larger step.") : "Any step small enough not to blow up across the valley is far too small to travel along it. Switch to standardised features."}`;
    else if (!scaled && i < 4 && lr > 4e-5) cap = `Step ${k}: w settles almost at once at the bottom of the steep direction. Along b the slope is gentle and the step size is tiny, so from here the point barely moves.`;
    else cap = `Step ${k}: w = ${fmt(hk[0], 2)}, b = ${fmt(hk[1], 0)}, test error ${fmt(err, 0)} euros.`;
    rec.snap(cap, { k, code: "descent", line: k === 0 ? 1 : 4 + (k % 2), panels: [{ label: "step", value: k }, { label: "step size", value: lrText }, { label: "test error", value: Number.isFinite(err) ? `${fmt(err, 0)} €` : "blew up", state: Number.isFinite(err) ? undefined : "warn" }] });
  });
  return rec.frames;
}

export default {
  title: "Preparing data",
  size: [640, 320],
  layout: "wide",
  legend: [["compare", "fault"], ["active", "filled in"], ["done", "one-hot 1"], ["new", "standardised"], ["path", "descent path"]],
  code: {
    table: ["look at every column's range", "drop duplicates and impossible labels", "impossible feature → missing", "split into train and test", "fill gaps with the training median, add a flag", "one-hot encode the district", "standardise with the training mean and spread"],
    descent: ["w = 0, b = average rent", "repeat 500 times:", "  error = w × size + b − rent", "  w −= step × 2 × mean(error × size)", "  b −= step × 2 × mean(error)"],
  },
  fields: [
    { name: "view", label: "View", type: "select", value: "table", options: [{ value: "table", label: "The cleaning pipeline" }, { value: "descent", label: "What gradient descent sees" }] },
    { name: "features", label: "Features", type: "select", value: "raw", when: { view: "descent" }, options: [{ value: "raw", label: "Raw", sets: { lr: -4 } }, { value: "scaled", label: "Standardised", sets: { lr: -1 } }] },
    { name: "lr", label: "step size", type: "range", min: -5, max: 0, step: 0.25, value: -4, live: true, when: { view: "descent" }, format: (v) => { const x = 10 ** v; return String(Number(x.toPrecision(2))); } },
  ],
  setup(params) {
    return { state: null, frames: params.view === "descent" ? descentFrames(params) : tableFrames() };
  },
};
