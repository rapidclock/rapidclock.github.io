// The exact answer a diffusion or flow model tries to learn, for data made of
// round clusters. A noisy point is x = keep * clean + noise * (random). Given x,
// the best guess of the clean point is a weighted average over the clusters.
import { rng } from "./engine.js";
import { softmax } from "./ml-common.js";

export function bestGuess([x, y], centres, spread, keep, noise) {
  const v = keep * keep * spread * spread + noise * noise;
  const w = softmax(centres.map(([cx, cy]) => -((x - keep * cx) ** 2 + (y - keep * cy) ** 2) / (2 * v)));
  const pull = (keep * spread * spread) / v;
  return centres.reduce(([gx, gy], [cx, cy], i) => [gx + w[i] * (cx + pull * (x - keep * cx)), gy + w[i] * (cy + pull * (y - keep * cy))], [0, 0]);
}

/** Flow matching's velocity (noise minus clean) at time t: 1 is noise, 0 is data. */
export function velocity(p, t, centres, spread) {
  const g = bestGuess(p, centres, spread, 1 - t, t);
  return [(p[0] - g[0]) / t, (p[1] - g[1]) / t];
}

export const ringOf = (n, r, [mx, my] = [0, 0]) => Array.from({ length: n }, (_, k) => [mx + r * Math.cos((k * 2 * Math.PI) / n), my + r * Math.sin((k * 2 * Math.PI) / n)]);
export const noiseCloud = (n, seed) => {
  const r = rng(seed);
  return Array.from({ length: n }, () => [r.normal(), r.normal()]);
};
export const nearest = (p, centres) => {
  let best = 0;
  let d = Infinity;
  centres.forEach(([cx, cy], i) => {
    const e = Math.hypot(p[0] - cx, p[1] - cy);
    if (e < d) [best, d] = [i, e];
  });
  return [best, d];
};
