// A made-up spoken word as a pressure curve and as a spectrogram, with the slice length to choose.
import { Recorder, rng } from "./engine.js";
import { label, num } from "./ml-common.js";
import { picture, pixelsToHref } from "./image-common.js";

const RATE = 8000;
const WORDS = {
  yes: [[300, 2300], [1500, 3200]],
  no: [[500, 1500], [450, 900]],
  stop: [[1800, 3300], [650, 1100]],
  go: [[350, 1900], [550, 950]],
};

function say(word, noise) {
  const r = rng(word.length * 17 + word.charCodeAt(0));
  const n = RATE / 4;
  const wave = new Float64Array(2 * n);
  WORDS[word].forEach((tones, part) => tones.forEach((f) => {
    const start = r.uniform() * 2 * Math.PI;
    for (let i = 0; i < n; i++) wave[part * n + i] += Math.sin((Math.PI * i) / n) * Math.sin((2 * Math.PI * f * i) / RATE + start);
  }));
  for (let i = 0; i < wave.length; i++) wave[i] += noise * r.normal();
  return wave;
}

// Strength of evenly spaced frequencies in one slice. A direct sum is quick enough here.
function spectrogram(wave, size, columns, rows) {
  const out = [];
  for (let c = 0; c < columns; c++) {
    const middle = ((c + 0.5) * wave.length) / columns;
    const from = Math.round(middle - size / 2);
    const col = [];
    for (let b = 0; b < rows; b++) {
      const w = (2 * Math.PI * ((b + 0.5) * 4000)) / rows / RATE;
      let [re, im] = [0, 0];
      for (let i = 0; i < size; i++) {
        const v = wave[from + i];
        if (v === undefined) continue;
        const a = v * (0.5 - 0.5 * Math.cos((2 * Math.PI * i) / size));
        re += a * Math.cos(w * i);
        im += a * Math.sin(w * i);
      }
      col.push(Math.log10((4 * (re * re + im * im)) / (size * size) + 1e-3));
    }
    out.push(col);
  }
  return out;
}

const SLICES = [16, 48, 200, 800, 2400];

export default {
  title: "Seeing a word",
  size: [760, 430],
  layout: "wide",
  legend: false,
  fields: [
    { name: "word", label: "Word", type: "select", value: "yes", options: Object.keys(WORDS).map((w) => ({ value: w, label: w })) },
    { name: "slice", label: "Slice", type: "range", min: 0, max: 4, step: 1, value: 2, live: true, format: (v) => `${SLICES[v] / 8} ms` },
    { name: "noise", label: "Noise", type: "range", min: 0, max: 3, step: 0.25, value: 0.1, live: true },
  ],
  setup(params) {
    const word = WORDS[params.word] ? params.word : "yes";
    const size = SLICES[num(params.slice, 2, 0, 4)];
    const noise = num(params.noise, 0.1, 0, 3);
    const wave = say(word, noise);
    const [columns, rows] = [60, 48];
    const spec = spectrogram(wave, size, columns, rows);
    const top = Math.max(...spec.flat());
    const X = 70;
    const WID = 660;
    const biggest = Math.max(...wave.map(Math.abs));
    const points = Array.from({ length: 500 }, (_, i) => [X + (i / 499) * WID, 66 - (44 * wave[Math.round((i / 499) * (wave.length - 1))]) / biggest]);
    const rec = new Recorder(() => [
      label("l1", 10, 66, "pressure", { anchor: "start", size: 11, variant: "muted" }),
      { k: "path", id: "wave", points, state: "active", width: 1 },
      picture("spec", pixelsToHref(columns, rows, (x, y) => 1 - 0.95 * Math.max(0, Math.min(1, (spec[x][rows - 1 - y] - (top - 2)) / 2))), [columns, rows], X, 130, WID, { h: 250 }),
      label("h1", 62, 138, "4,000 Hz", { anchor: "end", size: 11, variant: "muted" }),
      label("h2", 62, 256, "2,000 Hz", { anchor: "end", size: 11, variant: "muted" }),
      label("h3", 62, 376, "0 Hz", { anchor: "end", size: 11, variant: "muted" }),
      label("t1", X, 400, "0 s", { anchor: "start", size: 11, variant: "muted" }),
      label("t2", X + WID / 2, 400, "0.25 s", { size: 11, variant: "muted" }),
      label("t3", X + WID, 400, "0.5 s", { anchor: "end", size: 11, variant: "muted" }),
    ]);
    const says = size < 100
      ? "Short slices: the change of syllable is sharp, and each tone is smeared over many pitches."
      : size > 1000 ? "Long slices: thin, exact pitches, and the two syllables run into each other." : noise >= 1.5 ? "The curve looks like pure noise. The stripes can still be found." : "Two stripes for the first syllable, two others for the second.";
    rec.snap(says, { panels: [{ label: "numbers in the curve", value: "4,000" }, { label: "samples in each slice", value: size }] });
    return { frames: rec.frames };
  },
};
