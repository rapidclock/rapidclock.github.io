// Frechet distance, precision and recall on two features, for five kinds of generator.
import { Recorder, plot, rng } from "./engine.js";
import { fmt, label, mean, num } from "./ml-common.js";

const CENTRES = [[-2, 1.4], [0.2, 2.1], [2.1, 1], [1.4, -1.5], [-1.4, -1.5]];
const S = 0.42;
const MODELS = {
  good: { label: "Good", make: (r, i) => [CENTRES[i % 5], S * 1.1] },
  narrow: { label: "Narrow", make: (r, i) => [CENTRES[i % 5], S * 0.25] },
  forgets: { label: "Forgets two subjects", make: (r, i) => [CENTRES[[0, 2, 3][i % 3]], S] },
  between: { label: "Between the subjects", make: null },
  rough: { label: "Rough", make: (r, i) => [CENTRES[i % 5], S * 2.6] },
};

function stats(a) {
  const mx = mean(a.map((p) => p[0]));
  const my = mean(a.map((p) => p[1]));
  const n = a.length - 1;
  let [xx, xy, yy] = [0, 0, 0];
  a.forEach(([x, y]) => {
    xx += (x - mx) ** 2 / n;
    xy += ((x - mx) * (y - my)) / n;
    yy += (y - my) ** 2 / n;
  });
  return { m: [mx, my], c: [xx, xy, yy] };
}
function frechet(p, q) {
  const [a, b, d] = p.c;
  const [e, f, h] = q.c;
  // product of the two covariance matrices; the trace of its root from trace and determinant
  const tr = a * e + b * f + b * f + d * h;
  const det = (a * d - b * b) * (e * h - f * f);
  const root = Math.sqrt(Math.max(0, tr + 2 * Math.sqrt(Math.max(0, det))));
  return (p.m[0] - q.m[0]) ** 2 + (p.m[1] - q.m[1]) ** 2 + a + d + e + h - 2 * root;
}
const oval = ({ m, c: [a, b, d] }) => {
  const mid = (a + d) / 2;
  const off = Math.hypot((a - d) / 2, b);
  const [r1, r2] = [Math.sqrt(mid + off), Math.sqrt(Math.max(0, mid - off))].map((v) => 1.8 * v);
  const turn = 0.5 * Math.atan2(2 * b, a - d);
  return Array.from({ length: 49 }, (_, i) => {
    const t = (i * Math.PI) / 24;
    const [u, v] = [r1 * Math.cos(t), r2 * Math.sin(t)];
    return [m[0] + u * Math.cos(turn) - v * Math.sin(turn), m[1] + u * Math.sin(turn) + v * Math.cos(turn)];
  });
};
const dist = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1]);
const inside = (points, cloud) => {
  const reach = cloud.map((c) => cloud.map((o) => dist(c, o)).sort((x, y) => x - y)[3]);
  return (100 * points.filter((p) => cloud.some((c, i) => dist(p, c) < reach[i])).length) / points.length;
};
const real = (n, seed) => {
  const r = rng(seed);
  return Array.from({ length: n }, (_, i) => CENTRES[i % 5].map((v) => r.normal(v, S)));
};
const TRUTH = real(4000, 1);
const TRUTH_STATS = stats(TRUTH);

export default {
  title: "One number for two crowds",
  size: [760, 420],
  layout: "wide",
  legend: [["done", "real"], ["compare", "generated"]],
  fields: [
    { name: "model", label: "Model", type: "select", value: "good", options: Object.entries(MODELS).map(([value, m]) => ({ value, label: m.label })) },
    { name: "n", label: "Pictures", type: "range", min: 10, max: 400, step: 10, value: 400, live: true },
  ],
  setup(params) {
    const key = MODELS[params.model] ? params.model : "good";
    const n = num(params.n, 400, 5, 1000);
    const make = (count, seed) => {
      const r = rng(seed);
      return Array.from({ length: count }, (_, i) => {
        if (key === "between") return [r.normal(TRUTH_STATS.m[0], Math.sqrt(TRUTH_STATS.c[0])), r.normal(TRUTH_STATS.m[1], Math.sqrt(TRUTH_STATS.c[2]))];
        const [c, s] = MODELS[key].make(r, i);
        return c.map((v) => r.normal(v, s));
      });
    };
    const made = make(n, 5);
    const repeats = Array.from({ length: 40 }, (_, k) => frechet(stats(make(n, 100 + k)), TRUTH_STATS));
    const typical = mean(repeats);
    const shown = real(200, 9);
    const p = inside(made, shown);
    const q = inside(shown, made);
    const st = stats(made);
    const P = plot({ id: "p", x: 40, y: 16, w: 480, h: 380, xDomain: [-4.2, 4.2], yDomain: [-3.3, 3.35], xTicks: [], yTicks: [] });
    const at = ([x, y]) => [P.sx(x), P.sy(y)];
    const rec = new Recorder(() => {
      const out = [];
      shown.forEach((v, i) => out.push({ k: "dot", id: `r${i}`, x: at(v)[0], y: at(v)[1], r: 3, state: "done", opacity: 0.45 }));
      made.slice(0, 200).forEach((v, i) => out.push({ k: "dot", id: `m${i}`, x: at(v)[0], y: at(v)[1], r: 3, state: "compare", opacity: 0.75 }));
      out.push({ k: "path", id: "ov-r", points: oval(TRUTH_STATS).map(at), closed: true, state: "done", width: 3 });
      out.push({ k: "path", id: "ov-m", points: oval(st).map(at), closed: true, state: "compare", width: 3 });
      const bar = (id, y, name, v, max, text) => [
        label(`${id}l`, 550, y, name, { anchor: "start", size: 12 }),
        { k: "box", id: `${id}o`, x: 550, y: y + 12, w: 180, h: 16, variant: "outline" },
        { k: "box", id: `${id}f`, x: 550, y: y + 12, w: Math.max(1, 180 * Math.min(1, v / max)), h: 16, state: "active" },
        label(`${id}v`, 730, y, text, { anchor: "end", size: 12, variant: "mono" }),
      ];
      out.push(...bar("fd", 90, "Fréchet distance", typical, 1, fmt(typical)));
      out.push(...bar("pr", 170, "Precision", p, 100, `${fmt(p, 0)}%`));
      out.push(...bar("re", 250, "Recall", q, 100, `${fmt(q, 0)}%`));
      return out;
    });
    const says = {
      good: n < 60 ? "The model has not changed. With this few pictures the oval is guessed badly, and a bad guess always adds distance." : "Right places, right spread. The ovals agree and so do the crowds.",
      narrow: "Every picture is a perfect example of its subject, and always the same one. The ovals shrink only a little, since most of their width is the distance between subjects.",
      forgets: "Two subjects are never drawn. The distance rises somewhat. Recall says plainly how much of the world is missing.",
      between: "The same middle and the same stretch as the real crowd, so the distance is close to zero. Many of these points lie where no real picture is.",
      rough: "All the subjects, drawn badly. Precision falls and recall stays high.",
    }[key];
    rec.snap(says, { panels: [{ label: "distance, average of 40 repeats", value: fmt(typical) }, { label: "in one repeat", value: `${fmt(Math.min(...repeats))} to ${fmt(Math.max(...repeats))}` }, { label: "pictures", value: n }] });
    return { frames: rec.frames };
  },
};
