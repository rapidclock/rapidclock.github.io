// Shared helpers for the Monte Carlo and probability visuals: curves on a
// plot, histograms, the bell curve and summaries of a list of samples.
import { fmt } from "./ml-common.js";

export const bellPdf = (x, m = 0, s = 1) => Math.exp(-((x - m) ** 2) / (2 * s * s)) / (s * Math.sqrt(2 * Math.PI));

/** Standard normal cumulative share below z (Abramowitz and Stegun 7.1.26, error under 1e-7). */
export function bellCdf(z) {
  const t = 1 / (1 + 0.3275911 * Math.abs(z) / Math.SQRT2);
  const poly = t * (0.254829592 + t * (-0.284496736 + t * (1.421413741 + t * (-1.453152027 + t * 1.061405429))));
  const erf = 1 - poly * Math.exp(-(z * z) / 2);
  return z >= 0 ? 0.5 * (1 + erf) : 0.5 * (1 - erf);
}

export const variance = (xs) => {
  const m = xs.reduce((a, b) => a + b, 0) / Math.max(1, xs.length);
  return xs.reduce((a, b) => a + (b - m) ** 2, 0) / Math.max(1, xs.length - 1);
};
export const sd = (xs) => Math.sqrt(variance(xs));

/** Value below which a share q of the list lies. */
export function quantile(xs, q) {
  const s = [...xs].sort((a, b) => a - b);
  if (!s.length) return NaN;
  const pos = q * (s.length - 1);
  const lo = Math.floor(pos);
  const hi = Math.min(s.length - 1, lo + 1);
  return s[lo] + (s[hi] - s[lo]) * (pos - lo);
}

/** A curve through data points, mapped by a plot's scales. Points outside the y range are clipped. */
export function curve(id, pts, P, state, extra = {}) {
  return { k: "path", id, points: pts.map(([x, y]) => [P.sx(x), P.sy(y)]), state, width: 2.5, ...extra };
}

/** The filled area under a curve between two x values. */
export function areaUnder(id, pts, P, state, base = 0, extra = {}) {
  if (pts.length < 2) return [];
  const mapped = pts.map(([x, y]) => [P.sx(x), P.sy(y)]);
  return [{ k: "path", id, points: [[P.sx(pts[0][0]), P.sy(base)], ...mapped, [P.sx(pts[pts.length - 1][0]), P.sy(base)]], closed: true, fill: true, state, width: 1, ...extra }];
}

/**
 * Histogram boxes for a list of values on a plot. Returns { prims, top }.
 * With density: true the bar areas add up to 1, so a density curve can sit on top.
 */
export function histogram(id, values, P, { lo, hi, bins = 30, state = "path", density = true, top, opacity } = {}) {
  const width = (hi - lo) / bins;
  const counts = Array(bins).fill(0);
  let inside = 0;
  for (const v of values) {
    const k = Math.floor((v - lo) / width);
    if (k >= 0 && k < bins) {
      counts[k]++;
      inside++;
    }
  }
  const scale = density ? 1 / (Math.max(1, values.length) * width) : 1;
  const heights = counts.map((c) => c * scale);
  const prims = [];
  const bw = P.sx(lo + width) - P.sx(lo);
  heights.forEach((h, i) => {
    const shown = top ? Math.min(h, top) : h;
    if (shown > 0) prims.push({ k: "box", id: `${id}-${i}`, x: P.sx(lo + i * width) + bw * 0.06, y: P.sy(shown), w: bw * 0.88, h: P.sy(0) - P.sy(shown), state, opacity });
  });
  return { prims, heights, inside, max: Math.max(0, ...heights) };
}

/** A vertical marker line with a short label above it. */
export function marker(id, x, P, yTop, yBottom, text, state = "active") {
  return [
    { k: "edge", id: `${id}-l`, x1: P.sx(x), y1: yTop, x2: P.sx(x), y2: yBottom, dashed: true, state },
    { k: "text", id: `${id}-t`, x: P.sx(x), y: yTop - 9, text, size: 12, variant: "mono", state },
  ];
}

/** Percent with a sensible number of digits: 0.3412 -> "34.1%". */
export const pct = (v, digits = 1) => `${fmt(v * 100, digits)}%`;

/** A number with thousands separators. */
export const big = (v) => Math.round(v).toLocaleString("en-US");
