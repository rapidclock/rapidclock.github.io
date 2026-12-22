// A picture that reads OK at full size and NO after careless shrinking to one particular size.
import { Recorder } from "./engine.js";
import { label, num } from "./ml-common.js";
import { inkAt, picture, pixelsToHref } from "./image-common.js";

const BIG = 336;
const MADE_FOR = 42;
const cover = (x, y) => (inkAt("OK", x, y, 54, 84, 22) ? 0.1 : 0.98);
const secret = (x, y) => (inkAt("NO", x, y, 4, 10, 3) ? 0.1 : 0.98);
const STEP = BIG / MADE_FOR;
const doctored = (x, y) => (x % STEP === 0 && y % STEP === 0 ? secret(x / STEP, y / STEP) : cover(x, y));
const SIZES = [21, 28, 42, 56, 84, 112];

export default {
  title: "Two readers, two pictures",
  size: [760, 420],
  layout: "wide",
  legend: false,
  fields: [
    { name: "file", label: "File", type: "select", value: "bad", options: [{ value: "bad", label: "Doctored" }, { value: "good", label: "Honest" }] },
    { name: "how", label: "Shrink by", type: "select", value: "pick", options: [{ value: "pick", label: "Keeping every n-th pixel" }, { value: "mean", label: "Averaging" }] },
    { name: "to", label: "Shrink to", type: "range", min: 0, max: 5, step: 1, value: 2, live: true, format: (v) => `${SIZES[v]} pixels` },
  ],
  setup(params) {
    const bad = params.file !== "good";
    const src = bad ? doctored : cover;
    const n = SIZES[num(params.to, 2, 0, 5)];
    const k = BIG / n;
    const mean = params.how === "mean";
    const small = (x, y) => {
      if (!mean) return src(x * k, y * k);
      let s = 0;
      for (let j = 0; j < k; j++) for (let i = 0; i < k; i++) s += src(x * k + i, y * k + j);
      return s / (k * k);
    };
    let changed = 0;
    for (let y = 0; y < BIG; y++) for (let x = 0; x < BIG; x++) changed += src(x, y) !== cover(x, y);
    const rec = new Recorder(() => [
      label("a", 190, 24, `The file: ${BIG} × ${BIG}`),
      picture("big", pixelsToHref(BIG, BIG, src), [BIG, BIG], 22, 40, 336),
      label("b", 570, 24, `What the model gets: ${n} × ${n}`),
      picture("small", pixelsToHref(n, n, small), [n, n], 402, 40, 336, { state: "active" }),
      label("c", 380, 402, bad ? `${((100 * changed) / BIG ** 2).toFixed(1)}% of the pixels were changed` : "nothing was changed", { size: 12, variant: "muted" }),
    ]);
    rec.snap(
      !bad ? "An honest picture reads the same either way."
        : mean ? "Averaging gives every pixel a say, and the few planted ones drown."
          : n === MADE_FOR ? "Every pixel that was kept had been written by the attacker." : n < MADE_FOR ? "Only some of the planted pixels are kept, and the word is damaged or gone." : "The planted pixels are now a dusting on the real picture.",
      { panels: [{ label: "each kept pixel stands for", value: `${k * k} pixels` }] },
    );
    return { frames: rec.frames };
  },
};
