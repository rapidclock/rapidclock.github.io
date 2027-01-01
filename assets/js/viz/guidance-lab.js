// Classifier-free guidance on two overlapping clouds, with exact velocities.
import { Recorder, plot } from "./engine.js";
import { fmt, label, mean, num } from "./ml-common.js";
import { noiseCloud, velocity } from "./mixture-core.js";

const RED = [-0.9, 0];
const BLUE = [0.9, 0];
const SPREAD = 0.75;
const DOTS = 110;
const STEPS = 24;
const std = (v) => Math.sqrt(mean(v.map((x) => (x - mean(v)) ** 2)));
const TRUE_BLUE = noiseCloud(DOTS, 77).map(([x, y]) => [BLUE[0] + SPREAD * x, SPREAD * y]);

export default {
  title: "Exaggerate what the caption changes",
  size: [760, 430],
  layout: "wide",
  legend: [["compare", "samples for “blue”"], ["path", "told"], ["muted", "untold"], ["active", "exaggerated"]],
  fields: [
    { name: "guidance", label: "Guidance", type: "range", min: 1, max: 10, step: 0.5, value: 1, live: true, format: (v) => fmt(Number(v), 1) },
  ],
  setup(params) {
    const w = num(params.guidance, 1, 1, 10);
    let xs = noiseCloud(DOTS, 8);
    const P = plot({ id: "p", x: 50, y: 20, w: 660, h: 380, xDomain: [-3.6, 5.4], yDomain: [-2.6, 2.6], xTicks: [], yTicks: [] });
    const at = ([x, y]) => [P.sx(x), P.sy(y)];
    const cloud = (id, c, text, state) => [
      { k: "path", id, points: Array.from({ length: 49 }, (_, i) => at([c[0] + 2 * SPREAD * Math.cos((i * Math.PI) / 24), c[1] + 2 * SPREAD * Math.sin((i * Math.PI) / 24)])), state, width: 2 },
      label(`${id}-t`, at([c[0], 0])[0] + (c[0] < 0 ? -60 : 60), 32, text, { size: 12, variant: "muted" }),
    ];
    let arrows = null;
    const rec = new Recorder(() => {
      const out = [...cloud("red", RED, "86 in 100 “red” pictures are inside", "warn"), ...cloud("blue", BLUE, "the same for “blue”", "new")];
      out[1].y = 32;
      out[1].x = 180;
      out[3].x = 560;
      xs.forEach((p, i) => out.push({ k: "dot", id: `d${i}`, x: at(p)[0], y: at(p)[1], r: i === 0 ? 7 : 4, state: i === 0 ? "active" : "compare" }));
      if (arrows) arrows.forEach(([id, d, state]) => {
        const len = Math.hypot(...d) || 1;
        const cap = Math.min(len, 2.6) / len;
        const [x1, y1] = at(xs[0]);
        const [x2, y2] = at([xs[0][0] - d[0] * cap, xs[0][1] - d[1] * cap]);
        out.push({ k: "edge", id, x1, y1, x2, y2, arrow: true, state });
      });
      return out;
    });
    const inBlue = () => Math.round((100 * xs.filter((p) => p[0] > 0).length) / DOTS);
    const spread = () => std(xs.map((p) => p[0]));
    const real = std(TRUE_BLUE.map((p) => p[0]));
    const panels = (done) => [{ label: "on the blue side", value: done ? `${inBlue()}%` : "…" }, { label: "spread, left to right", value: done ? fmt(spread()) : "…" }, { label: "spread of real blue pictures", value: fmt(real) }];
    rec.snap("Noise. The larger dot is the one whose directions we follow.", { panels: panels() });
    for (let i = 0; i < STEPS; i++) {
      const t = 1 - i / STEPS;
      const next = [];
      xs.forEach((p, j) => {
        const told = velocity(p, t, [BLUE], SPREAD);
        const untold = velocity(p, t, [RED, BLUE], SPREAD);
        const v = told.map((a, d) => untold[d] + w * (a - untold[d]));
        if (j === 0) arrows = [["a-un", untold, "muted"], ["a-told", told, "path"], ["a-ex", v, "active"]];
        next.push([p[0] - v[0] / STEPS, p[1] - v[1] / STEPS]);
      });
      if (i % 2 === 0) rec.snap(w === 1 ? "At guidance 1 the exaggerated direction is simply the told one." : `Untold, told, and ${fmt(w, 1)} times the difference between them.`, { panels: panels() });
      xs = next;
    }
    arrows = null;
    const s = spread();
    rec.snap(
      w === 1 ? `These match the blue cloud. ${100 - inBlue()}% are on the red side, as with real blue pictures: some are hard to tell.` : s < 0.6 * real ? "Obedient, and from left to right only half as varied. They sit where a picture is most unlike red, which is not where most blue pictures are." : "The doubtful middle has emptied. A little of the variety has gone with it.",
      { panels: panels(true) },
    );
    return { frames: rec.frames };
  },
};
