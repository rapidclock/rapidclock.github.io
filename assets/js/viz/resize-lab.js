// Shrinking a picture two ways: keep every nth pixel, or average each block.
import { Recorder } from "./engine.js";
import { label, num } from "./ml-common.js";
import { inkAt, picture, pixelsToHref } from "./image-common.js";

const N = 96;
const SOURCES = {
  rings: (x, y) => 0.5 + 0.5 * Math.sin(((x - 47.5) ** 2 + (y - 47.5) ** 2) / 32),
  stripes: (x, y) => 0.5 + 0.5 * Math.sin(1.25 * x + 0.35 * y),
  text: (x, y) => (inkAt("TENT SALE", x, y, 22, 14) || inkAt("80% OFF", x, y, 6, 32, 2) || inkAt("ENDS MAY 4", x, y, 18, 58) || inkAt("CLOSED SUNDAY", x, y, 9, 76) ? 0.05 : 0.95),
};
const HINTS = {
  rings: { skip: "Look at the edges and corners. There are rings there that the original does not have.", mean: "Most of the fine rings have turned grey. Faint false ones are left at the four sides, because a plain block is a rough filter." },
  stripes: { skip: "Compare the direction and the width of the stripes with the original.", mean: "Where the stripes are finer than the new pixels, they turn pale. What is left of them can still run the wrong way, because a plain block is a rough filter." },
  text: { skip: "Strokes that fell between the kept pixels are gone, and letters turn into other letters.", mean: "The strokes are paler and blurred. No method can keep a letter that is smaller than a pixel or two." },
};

export default {
  title: "Shrink a picture",
  size: [760, 400],
  layout: "wide",
  legend: false,
  fields: [
    { name: "picture", label: "Picture", type: "select", value: "rings", options: [{ value: "rings", label: "Rings" }, { value: "stripes", label: "Fine stripes" }, { value: "text", label: "Small text" }] },
    { name: "method", label: "Method", type: "select", value: "skip", options: [{ value: "skip", label: "Keep every nth pixel" }, { value: "mean", label: "Average the block" }] },
    { name: "factor", label: "Shrink", type: "range", min: 1, max: 8, step: 1, value: 4, live: true, format: (v) => `${v} times` },
  ],
  setup(params) {
    const src = SOURCES[params.picture] || SOURCES.rings;
    const f = num(params.factor, 4, 1, 8);
    const n = Math.floor(N / f);
    const small = (x, y) => {
      if (params.method !== "mean") return src(x * f, y * f);
      let s = 0;
      for (let i = 0; i < f; i++) for (let j = 0; j < f; j++) s += src(x * f + i, y * f + j);
      return s / (f * f);
    };
    const rec = new Recorder(() => [
      label("lt", 195, 24, `original: ${N} × ${N} pixels`),
      label("rt", 565, 24, `what the model gets: ${n} × ${n} pixels`),
      picture("left", pixelsToHref(N, N, src), [N, N], 30, 44, 330),
      picture("right", pixelsToHref(n, n, small), [n, n], 400, 44, 330),
    ]);
    const how = params.method === "mean" ? "average" : "skip";
    rec.snap(f === 1 ? "Nothing removed yet. Raise the shrink factor." : `${how === "average" ? `Each new pixel is the average of a ${f} × ${f} block.` : `One pixel kept out of every ${f * f}, the rest thrown away unread.`} ${(HINTS[params.picture] || HINTS.rings)[how === "average" ? "mean" : "skip"]}`, {
      panels: [{ label: "pixels", value: `${N * N} → ${n * n}` }],
    });
    return { frames: rec.frames };
  },
};
