import { Recorder } from "./engine.js";
import { arrow, dot, fmt, label, norm } from "./ml-common.js";

// Only the first two coordinates move. B is (1, tilt), A is (2, 0).
function transform(method, tilt) {
  const subtract = (h, d) => h.map((x, i) => x - d[i] * dot(h, d) / dot(d, d));
  const a = [2, 0], b = [1, tilt];
  // First right singular vector of G is the principal axis of G^T G.
  const angle = Math.atan2(2 * tilt, 5 - tilt * tilt) / 2;
  const best = [Math.cos(angle), Math.sin(angle)];
  const axes = { ab: [a, b], ba: [b, a], joint: tilt ? [a, [0, 1]] : [a], best: [best] };
  return h => axes[method].reduce(subtract, h);
}

export default {
  title: "Two marks, two costs",
  layout: "wide", size: [610, 300],
  legend: [["path", "original"], ["active", "A and B"], ["done", "remainder"]],
  fields: [
    { name: "method", label: "Method", type: "select", value: "ab", options: [
      { value: "ab", label: "A then B" }, { value: "ba", label: "B then A" },
      { value: "joint", label: "Joint" }, { value: "best", label: "Best single" },
    ] },
    { name: "tilt", label: "B tilt", type: "range", min: 0, max: 2, step: 0.1, value: 1, live: true },
  ],
  setup({ method, tilt }) {
    const edit = transform(method, +tilt);
    const a = [2, 0], b = [1, +tilt], start = [3, 1], out = edit(start);
    const tagLeft = Math.hypot(...edit(a), ...edit(b));
    const keep = [0, 1], usefulChange = norm(edit(keep).map((x, i) => x - keep[i]));
    const pt = ([x, y]) => [115 + 55 * x, 172 - 55 * y];
    const scene = [];
    for (let i = -1; i <= 3; i++) {
      scene.push({ k: "path", id: "v" + i, points: [pt([i, -1.65]), pt([i, 2.45])], state: "muted", opacity: i ? 0.2 : 1 });
      if (i < 3) scene.push({ k: "path", id: "h" + i, points: [pt([-1.65, i]), pt([3.4, i])], state: "muted", opacity: i ? 0.2 : 1 });
    }
    [a, b, start].forEach((v, i) => {
      const state = i === 2 ? "path" : "active";
      const [x, y] = pt(v);
      scene.push(arrow("dir" + i, ...pt([0, 0]), x, y, state),
        label("name" + i, i === 1 ? x - 12 : x, y + [18, -28, -18][i], ["A", "B", "Start"][i], { size: 15, state }));
    });
    if (norm(out) > 1e-8) scene.push(arrow("result", ...pt([0, 0]), ...pt(out), "done"));
    scene.push({ k: "dot", id: "tip", x: pt(out)[0], y: pt(out)[1], state: "done", r: 5 });
    const metrics = [["First", out[0]], ["Second", out[1]], ["Dot with A", dot(out, a)],
      ["Dot with B", dot(out, b)], ["Tag left", tagLeft], ["Useful change", usefulChange]];
    metrics.forEach(([name, value], i) => {
      const y = 41 + i * 43;
      scene.push(label("m" + i, 345, y, name, { size: 16, anchor: "start" }),
        label("n" + i, 576, y, fmt(value, 3), { size: 16, anchor: "end", variant: "mono" }));
    });
    const rec = new Recorder(() => scene);
    rec.snap(+tilt === 0 ? "A and B now share a line. One ruler removes both effects." :
      "Only the first two coordinates are shown. The third stays at 2. Check both dot products, then compare the two costs.");
    return { frames: rec.frames };
  },
};
