// One minute of a shop camera: which events does a set of sampled frames catch, and at what cost?
import { Recorder } from "./engine.js";
import { label, num } from "./ml-common.js";

const EVENTS = [
  { name: "customer looks around", from: 4, to: 19 },
  { name: "bag is put down", from: 23.2, to: 28 },
  { name: "door slams", from: 33.3, to: 34.2 },
  { name: "bag is collected", from: 41, to: 44.6 },
  { name: "card taken from the desk", from: 53.35, to: 53.65 },
];
const RATES = [0.25, 0.5, 1, 2, 4, 8];
const X = (t) => 30 + (t / 60) * 700;

export default {
  title: "What the model gets to see",
  size: [760, 390],
  layout: "wide",
  legend: [["done", "seen"], ["warn", "missed"]],
  fields: [
    { name: "way", label: "Frames", type: "select", value: "even", options: [{ value: "even", label: "Evenly spaced" }, { value: "zoom", label: "Skim, then look closely" }] },
    { name: "rate", label: "Frames per second", type: "range", min: 0, max: 5, step: 1, value: 0, live: true, when: { way: "even" }, format: (v) => String(RATES[v]) },
    { name: "shift", label: "Shift", type: "range", min: 0, max: 3, step: 0.25, value: 0, live: true, format: (v) => `${v} s` },
  ],
  setup(params) {
    const shift = num(params.shift, 0, 0, 3);
    const zoom = params.way === "zoom";
    const rate = zoom ? 1 : RATES[num(params.rate, 0, 0, 5)];
    const frames = [];
    for (let t = shift % (1 / rate); t < 60; t += 1 / rate) frames.push({ t, big: !zoom });
    if (zoom) {
      // The skim's small frames show that something moves around the desk or the door. Look closely there.
      for (const [from, to] of [[32, 35], [52, 55]]) for (let t = from; t <= to; t += 0.125) frames.push({ t, big: true });
    }
    // 448-pixel frames give 196 tokens, 224-pixel ones 49; frames are joined by twos.
    const tokens = Math.round(frames.reduce((s, f) => s + (f.big ? 98 : 24.5), 0));
    const seen = EVENTS.map((e) => frames.filter((f) => f.t >= e.from && f.t <= e.to).length);
    const rec = new Recorder(() => {
      const out = [{ k: "path", id: "axis", points: [[30, 300], [730, 300]], state: "active", width: 1.5 }];
      for (let t = 0; t <= 60; t += 10) out.push(label(`t${t}`, X(t), 366, `${t} s`, { size: 11, variant: "muted" }));
      EVENTS.forEach((e, i) => {
        const y = 24 + i * 46;
        const state = seen[i] ? "done" : "warn";
        out.push({ k: "box", id: `e${i}`, x: X(e.from), y, w: Math.max(4, X(e.to) - X(e.from)), h: 24, state });
        const left = e.from > 30;
        out.push(label(`n${i}`, left ? X(e.from) - 10 : X(e.to) + 10, y + 13, `${e.name}: ${seen[i] ? `${seen[i]} frame${seen[i] > 1 ? "s" : ""}` : "missed"}`, { anchor: left ? "end" : "start", size: 13 }));
      });
      frames.forEach((f, i) => out.push({ k: "path", id: `f${i}`, points: [[X(f.t), f.big ? 280 : 290], [X(f.t), f.big ? 320 : 310]], state: f.big ? "active" : undefined, width: frames.length > 200 ? 0.6 : 1.4 }));
      out.push(label("cap", 380, 340, zoom ? "short ticks: small frames, once a second. Long ticks: full-size frames where somebody stood by the door or the desk." : "each tick is one full-size frame", { size: 12, variant: "muted" }));
      return out;
    });
    const missed = seen.filter((n) => !n).length;
    rec.snap(
      zoom
        ? "The skim is cheap because its frames are small. Full size is spent on six seconds only, where somebody stood by the door or the desk."
        : missed ? `${missed} of 5 events fell between the frames. The model can't know that it missed them.` : rate >= 4 ? "Everything was seen, mostly in frames that show nothing." : "All five were seen. Now move Shift.",
      { panels: [{ label: "frames", value: frames.length }, { label: "tokens", value: tokens.toLocaleString("en-US") }, { label: "events seen", value: `${5 - missed} of 5` }] },
    );
    return { frames: rec.frames };
  },
};
