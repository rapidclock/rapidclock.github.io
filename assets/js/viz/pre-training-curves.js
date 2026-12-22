// A common scale keeps the two experiments comparable across restarts.
import { Recorder, plot } from "./engine.js";

export function curves(samples, labels) {
  const last = samples.length - 1;
  const { prims, sx, sy } = plot({
    x: 48, y: 36, w: 530, h: 186, xDomain: [0, last], yDomain: [0, 2.2],
    yTicks: [0, 0.5, 1, 1.5, 2], xLabel: "Updates", yLabel: "Loss per token (nats)",
  });
  const traces = labels.map((_, i) => samples.map((s, t) => [sx(t), sy(s.loss[i])]));
  let step = 0;
  const recorder = new Recorder(() => {
    const scene = [...prims];
    labels.forEach((label, i) => {
      const state = i ? "compare" : "active";
      // Leave the complete curve visible as a guide while the reader scrubs.
      scene.push({ k: "path", id: "guide" + i, points: traces[i], state, opacity: 0.22, width: 2 });
      const points = traces[i].slice(0, step + 1);
      if (step) scene.push({ k: "path", id: label, points, state, width: 3, dashed: !!i });
      const [x, y] = points[step];
      scene.push({ k: "dot", id: "end" + i, x, y, r: i ? 4 : 6, state });
      scene.push({ k: "node", shape: "rect", id: "loss" + i, x: 161 + 295 * i, y: 293,
        w: 266, h: 36, state, label: label + "   " + samples[step].loss[i].toFixed(3) });
    });
    return scene;
  });
  for (; step <= last; step++) {
    const { caption, panels } = samples[step];
    recorder.snap(caption, { line: step ? 3 : 1, panels: [{ label: "Update", value: step }, ...panels] });
  }
  return { state: {}, frames: recorder.frames };
}
