// The paths of flow matching with the exact velocity, before and after
// straightening (reflow), walked with as many steps as the reader allows.
import { Recorder, plot } from "./engine.js";
import { fmt, label, num } from "./ml-common.js";
import { nearest, noiseCloud, ringOf, velocity } from "./mixture-core.js";

const CENTRES = ringOf(8, 2);
const DOTS = 48;
const START = noiseCloud(DOTS, 4);
const fly = (p, n) => {
  const path = [p];
  let x = p;
  for (let i = 0; i < n; i++) {
    const v = velocity(x, 1 - i / n, CENTRES, 0.1);
    x = [x[0] - v[0] / n, x[1] - v[1] / n];
    path.push(x);
  }
  return path;
};
const ENDS = START.map((p) => fly(p, 200)[200]);

export default {
  title: "Curved paths need many steps",
  size: [760, 420],
  layout: "wide",
  legend: [["compare", "samples"], ["path", "paths walked"], ["done", "real clusters"]],
  fields: [
    { name: "model", label: "Model", type: "select", value: "random", options: [{ value: "random", label: "Random pairs" }, { value: "straight", label: "Straightened" }] },
    { name: "steps", label: "Steps", type: "range", min: 1, max: 30, step: 1, value: 30, live: true },
  ],
  setup(params) {
    const steps = Math.round(num(params.steps, 30, 1, 30));
    const straight = params.model === "straight";
    const paths = straight ? START.map((p, i) => Array.from({ length: steps + 1 }, (_, k) => p.map((v, d) => v + ((ENDS[i][d] - v) * k) / steps))) : START.map((p) => fly(p, steps));
    const P = plot({ id: "p", x: 60, y: 10, w: 640, h: 390, xDomain: [-4.4, 4.4], yDomain: [-2.68, 2.68], xTicks: [], yTicks: [] });
    const at = ([x, y]) => [P.sx(x), P.sy(y)];
    const rec = new Recorder(({ k }) => {
      const out = CENTRES.map((c, i) => ({ k: "node", id: `c${i}`, shape: "circle", x: at(c)[0], y: at(c)[1], r: 22, state: "done", opacity: 0.35 }));
      paths.forEach((path, i) => {
        if (k) out.push({ k: "path", id: `p${i}`, points: path.slice(0, k + 1).map(at), state: "path", width: 1, opacity: 0.55 });
        out.push({ k: "dot", id: `d${i}`, x: at(path[k])[0], y: at(path[k])[1], r: 4.5, state: "compare" });
      });
      out.push(label("t", 20, 24, `t = ${fmt(1 - k / steps)}`, { anchor: "start", variant: "mono" }));
      return out;
    });
    const share = (k) => Math.round((100 * paths.filter((p) => nearest(p[k], CENTRES)[1] < 0.35).length) / DOTS);
    const panels = (k) => [{ label: "steps used", value: `${k} of ${steps}` }, { label: "inside a cluster", value: `${share(k)}%` }];
    rec.snap("Pure noise, at t = 1.", { k: 0, panels: panels(0) });
    for (let k = 1; k < steps; k++) {
      rec.snap(straight ? "Each dot already knows its own destination, so its direction never changes." : k < steps * 0.45 ? "The direction is an average over all the lines that cross here. Early on that points to the middle." : "Closer to the ring fewer clusters are possible, and the average turns towards one of them.", { k, panels: panels(k) });
    }
    const s = share(steps);
    rec.snap(
      straight
        ? steps === 1 ? "One step, and it arrives: a straight path needs no corrections. These are perfect answers. A trained network gets close, as the program below measures." : "Straight lines. One step would have done."
        : steps === 1 ? "One step sends everything to the average of the ring, where there are no pictures." : s > 90 ? "Many small steps follow the bend, and the dots arrive." : "The steps were too long for the bend. Each dot kept walking in a direction that was only right where it stood.",
      { k: steps, panels: panels(steps) },
    );
    return { frames: rec.frames };
  },
};
