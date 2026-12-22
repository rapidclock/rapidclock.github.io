// Aspect-ratio buckets: photos of many shapes, the training shape each one is
// sent to, and how much of it is cut away.
import { Recorder, rng } from "./engine.js";
import { fmt, label, mean, num } from "./ml-common.js";

const SHAPES = [["portrait phone photo", 3, 4], ["landscape phone photo", 4, 3], ["camera photo", 3, 2], ["video still", 16, 9], ["story", 9, 16], ["square", 1, 1], ["banner", 3, 1], ["camera, upright", 2, 3]];
const AREA = 1024 ** 2;

function buckets(longest) {
  const out = [];
  for (let w = 64; w < 4096; w += 64) {
    const h = Math.round(AREA / w / 64) * 64;
    if (h && Math.max(w / h, h / w) <= longest) out.push([w, h]);
  }
  return out;
}
const PILE = (() => {
  const r = rng(3);
  const weights = [22, 22, 16, 12, 12, 6, 2, 8];
  return Array.from({ length: 2000 }, () => {
    let v = r.uniform(0, 100);
    let k = 0;
    while (v > weights[k] && k < 7) v -= weights[k++];
    return k;
  });
})();

export default {
  title: "What the crop throws away",
  size: [760, 430],
  layout: "wide",
  legend: [["warn", "cut away"], ["done", "kept"]],
  fields: [
    { name: "shapes", label: "Training shapes", type: "select", value: "square", options: [{ value: "square", label: "One square" }, { value: "buckets", label: "Buckets" }] },
    { name: "longest", label: "Longest shape", type: "range", min: 1.1, max: 3.2, step: 0.1, value: 2, live: true, when: { shapes: "buckets" }, format: (v) => `${fmt(Number(v), 1)} to 1` },
  ],
  setup(params) {
    const list = params.shapes === "buckets" ? buckets(num(params.longest, 2, 1.05, 4)) : [[1024, 1024]];
    const best = SHAPES.map(([, w, h]) => {
      const r = Math.log(w / h);
      return list.reduce((b, s, i) => (Math.abs(Math.log(s[0] / s[1]) - r) < Math.abs(Math.log(list[b][0] / list[b][1]) - r) ? i : b), 0);
    });
    const keep = SHAPES.map(([, w, h], i) => {
      const r = w / h;
      const b = list[best[i]][0] / list[best[i]][1];
      return Math.min(r / b, b / r);
    });
    const counts = list.map((_, i) => PILE.filter((k) => best[k] === i).length);
    const rec = new Recorder(({ cut }) => {
      const out = [];
      SHAPES.forEach(([name, w, h], i) => {
        const cx = 100 + (i % 4) * 187;
        const cy = 92 + Math.floor(i / 4) * 205;
        const s = Math.sqrt(9500 / (w * h));
        const [W, H] = [w * s, h * s];
        const b = list[best[i]][0] / list[best[i]][1];
        const [kw, kh] = w / h > b ? [H * b, H] : [W, W / b];
        const box = (id, ww, hh, extra) => ({ k: "box", id: `${id}${i}`, x: cx - ww / 2, y: cy - hh / 2, w: ww, h: hh, ...extra });
        out.push(box("f", W, H, cut ? { state: "warn", hatched: true, opacity: 0.7 } : {}));
        if (cut) out.push(box("k", kw, kh, { state: "done" }));
        // a figure: standing in tall pictures, a row of three in wide ones
        const people = w >= h ? (w / h > 2.5 ? 7 : w > h ? 3 : 1) : 1;
        const tall = w >= h ? H * 0.62 : H * 0.88;
        for (let p = 0; p < people; p++) {
          const px = cx + (p - (people - 1) / 2) * (W / people) * 0.92;
          const top = cy - tall / 2;
          out.push({ k: "dot", id: `h${i}-${p}`, x: px, y: top + tall * 0.09, r: tall * 0.08 });
          out.push({ k: "path", id: `b${i}-${p}`, points: [[px, top + tall * 0.17], [px, top + tall * 0.6], [px - tall * 0.1, top + tall], [px, top + tall * 0.6], [px + tall * 0.1, top + tall]], width: 3 });
          out.push({ k: "path", id: `a${i}-${p}`, points: [[px - tall * 0.13, top + tall * 0.42], [px, top + tall * 0.24], [px + tall * 0.13, top + tall * 0.42]], width: 3 });
        }
        out.push(label(`n${i}`, cx, cy + 86, name, { size: 12 }));
        out.push(label(`s${i}`, cx, cy + 102, cut ? `${list[best[i]].join(" × ")}, loses ${Math.round(100 * (1 - keep[i]))}%` : `${w} : ${h}`, { size: 11, variant: "muted", state: cut && keep[i] < 0.8 ? "warn" : null }));
      });
      return out;
    });
    const loss = 100 * mean(PILE.map((k) => 1 - keep[k]));
    const rare = Math.min(...counts.filter((c) => c));
    const panels = [
      { label: "shapes in use", value: `${counts.filter((c) => c).length} of ${list.length}` },
      { label: "cut from the average picture", value: `${fmt(loss, 0)}%`, state: loss > 15 ? "warn" : undefined },
      { label: "pictures in the emptiest shape, of 2,000", value: String(rare) },
    ];
    rec.snap("Eight common shapes. A batch needs pictures of one size, so each has to be fitted to a training shape.", { cut: false, panels });
    rec.snap(params.shapes === "buckets" ? `Each picture goes to the nearest of ${list.length} shapes and is trimmed to fit. ${loss < 6 ? "Little is lost." : "The long shapes have no bucket near them."}` : "Everything becomes a square. Tall pictures lose heads and feet, wide ones lose whoever stands at the side.", { cut: true, panels });
    rec.frames.startAt = 1;
    return { frames: rec.frames };
  },
};
