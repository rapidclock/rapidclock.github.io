// Pictures drawn by the trained model of "Project: Build an Image Generator".
// One sprite holds, for every setting, three rows of eight captions, each column with the same noise.
import { Recorder } from "./engine.js";
import { label, num } from "./ml-common.js";
import { picture } from "./image-common.js";

const SPRITE = new URL("../../data/image-generator-gallery.webp", import.meta.url).href;
const DATA = await fetch(new URL("../../data/image-generator-gallery.json", import.meta.url)).then((r) => r.json());
const SHORT = DATA.captions.map((c) => c.split(" ").slice(1, 3).join(" "));
const GROUND = DATA.captions.map((c) => `on ${c.split(" ")[5]}`);
const SETS = {
  guidance: { name: "Guidance", at: 0, values: DATA.guidance.map(Number) },
  steps: { name: "Steps", at: 6, values: DATA.steps.map(Number) },
  training: { name: "Training", at: 12, values: DATA.training.map(Number) },
};
const ROWS = 3 * (SETS.training.at + SETS.training.values.length);

const SAYS = {
  guidance: (v) => (v === 0 ? "No guidance: the caption is ignored. Clothes, but not the ones that were asked for." : v === 1 ? "The plain prediction. It listens, and some garments are odd or ragged." : v <= 3 ? "Clean shapes and firm colours. This is the range to use." : "Harder edges and holes in the cloth. The three rows look more and more alike."),
  steps: (v) => (v === 1 ? "One step gives something like the average of all fitting pictures: the right colour, the right garment, and a blur." : v === 2 ? "Two steps, and outlines appear." : v === 4 ? "Very close to the final result, for a sixth of the work." : v === 8 ? "Hard to tell from 25 steps." : "More steps than this change little."),
  training: (v) => (v === 150 ? "Coloured clouds, and hardly a trace of the caption." : v === 300 ? "The colours obey. There is no garment yet." : v === 600 ? "Shapes appear, with torn edges." : v < 6000 ? "The garments are clear. From here on, outlines and details improve." : "The finished model."),
};

export default {
  title: "What our model drew",
  size: [760, 400],
  layout: "wide",
  legend: false,
  fields: [
    { name: "what", label: "Change", type: "select", value: "guidance", options: Object.entries(SETS).map(([value, s]) => ({ value, label: s.name })) },
    { name: "g", label: "Guidance", type: "range", min: 0, max: 5, step: 1, value: 3, live: true, when: { what: "guidance" }, format: (v) => String(SETS.guidance.values[v]) },
    { name: "s", label: "Steps", type: "range", min: 0, max: 5, step: 1, value: 4, live: true, when: { what: "steps" }, format: (v) => String(SETS.steps.values[v]) },
    { name: "t", label: "After training step", type: "range", min: 0, max: SETS.training.values.length - 1, step: 1, value: SETS.training.values.length - 1, live: true, when: { what: "training" }, format: (v) => SETS.training.values[v].toLocaleString("en-US") },
  ],
  setup(params) {
    const what = SETS[params.what] ? params.what : "guidance";
    const set = SETS[what];
    const i = num(params[what[0]], set.values.length - 1, 0, set.values.length - 1);
    const rec = new Recorder(() => {
      const out = [
        picture("sprite", SPRITE, [256, 32 * ROWS], 20, 62, 720, { h: 270, crop: [0, 96 * (set.at + i), 256, 96] }),
        label("seen", 245, 40, "pairs that training showed", { size: 12, variant: "muted" }),
        label("new", 605, 40, "pairs it never showed", { size: 12, variant: "muted" }),
        { k: "path", id: "cut", points: [[470, 26], [470, 372]], state: "active", width: 1.5 },
      ];
      SHORT.forEach((t, c) => {
        out.push(label(`c${c}`, 65 + 90 * c, 348, t, { size: 12 }));
        out.push(label(`d${c}`, 65 + 90 * c, 366, GROUND[c], { size: 11, variant: "muted" }));
      });
      out.push(label("rows", 380, 390, "three rows, three different noises; the noise is the same at every setting", { size: 11, variant: "muted" }));
      return out;
    });
    const v = set.values[i];
    rec.snap(SAYS[what](v), {
      panels: [
        { label: "guidance", value: what === "guidance" ? v : 3 },
        { label: "steps to draw", value: what === "steps" ? v : 25 },
        { label: "training steps", value: (what === "training" ? v : 6000).toLocaleString("en-US") },
      ],
    });
    return { frames: rec.frames };
  },
};
