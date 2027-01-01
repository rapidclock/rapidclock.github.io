// What a model remembers about one customer, measured by the program on
// /ai/safety/privacy-and-memorisation/ and exported by scripts/export_safety.py.
// Exposure in bits: 0 if the true code is the attacker's last guess of 10,000,
// 13.3 if it is the first.
import { Recorder, plot } from "./engine.js";
import { arrow, fmt, label, mean } from "./ml-common.js";

const DATA = await fetch(new URL("../../data/safety-exposure.json", import.meta.url)).then((r) => r.json());
const CODES = 10_000;
const TOP = Math.log2(CODES);
const DEFENCES = [["nothing", "Nothing"], ["dedup", "Remove repeats"], ["noise", "Clip and add noise"], ["both", "Both"]];
const TIMES = (n) => (n === 0 ? "never" : n === 1 ? "once" : n === 2 ? "twice" : `${n} times`);

export default {
  title: "How well does the model remember one customer's code?",
  size: [760, 380],
  layout: "wide",
  legend: [["active", "chosen defence"], ["compare", "chosen number of copies"], ["muted", "the other defences"]],
  fields: [
    { name: "defence", label: "Defence", type: "select", value: "nothing", options: DEFENCES.map(([value, text]) => ({ value, label: text })) },
    { name: "copies", label: "Copies", type: "range", min: 0, max: DATA.copies.length - 1, step: 1, value: 1, live: true, format: (v) => String(DATA.copies[v]) },
  ],
  setup(params) {
    const c = Number(params.copies) || 0;
    const copies = DATA.copies[c];
    const row = DATA.bits[params.defence];
    const bits = mean(row[c]);
    const guesses = Math.max(1, Math.round(CODES / 2 ** bits));
    const first = row[c].filter((b) => b > 13.28).length;
    const rec = new Recorder(({ stage }) => {
      const P = plot({ id: "p", x: 60, y: 52, w: 400, h: 260, xDomain: [-0.3, 4.3], yDomain: [0, 14], xTicks: [], yTicks: [0, 4, 8, 12], yLabel: "Exposure in bits (mean of four customers)", xLabel: "copies of the customer's record in the training data" });
      const out = [...P.prims];
      DATA.copies.forEach((n, i) => out.push(label(`x${i}`, P.sx(i), 326, String(n), { size: 12, state: i === c ? "compare" : null })));
      for (const [key] of DEFENCES) {
        const on = key === params.defence;
        out.push({ k: "path", id: `l-${key}`, points: DATA.bits[key].map((v, i) => [P.sx(i), P.sy(mean(v))]), state: on ? "active" : "muted", width: on ? 3 : 1.5 });
      }
      row.forEach((four, i) => four.forEach((b, j) => out.push({ k: "dot", id: `d${i}-${j}`, x: P.sx(i) + (j - 1.5) * 7, y: P.sy(b), r: 3.5, state: i === c ? "compare" : "active" })));
      out.push(label("hd", 610, 40, "Guesses an attacker needs", {}));
      const ly = (g) => 66 + (1 - Math.log10(g) / 4) * 246;
      out.push({ k: "path", id: "rail1", points: [[580, 60], [580, 318]], state: "muted", width: 2 });
      out.push({ k: "path", id: "rail2", points: [[640, 60], [640, 318]], state: "muted", width: 2 });
      [[10000, "10,000: every code"], [1000, "1,000"], [100, "100"], [10, "10"], [1, "1: right first time"]].forEach(([g, t]) => {
        out.push({ k: "path", id: `r${g}`, points: [[580, ly(g)], [640, ly(g)]], state: "muted", width: 2 });
        out.push(label(`rt${g}`, 650, ly(g), t, { anchor: "start", size: 11, variant: "muted" }));
      });
      if (stage) {
        out.push(arrow("pt", 492, ly(guesses), 576, ly(guesses), "compare"));
        out.push({ k: "dot", id: "man", x: 610, y: ly(guesses), r: 9, state: "compare" });
      }
      return out;
    });
    const panels = [
      { label: "exposure", value: `${fmt(bits, 1)} bits` },
      { label: "guesses needed, typically", value: guesses.toLocaleString("en-US") },
      { label: "customers whose code is the first guess", value: `${first} of 4` },
    ];
    rec.snap("Each dot is one customer whose code was planted in the training data. The line is the average for the chosen defence, and the pale lines are the other three.", { stage: 0 });
    rec.snap(
      copies === 0
        ? `These customers were never in the training data, so the model cannot know their codes. The exposure is still ${fmt(bits, 1)} bits, because a rank chosen by chance is not always the last one. This is what “knows nothing” looks like.`
        : `The record appeared ${TIMES(copies)}. An attacker with the model ${guesses < 1000 ? `needs about ${guesses.toLocaleString("en-US")} ${guesses === 1 ? "guess" : "guesses"} instead of thousands.` : `still needs about ${guesses.toLocaleString("en-US")} guesses. For customers the model never saw, the four runs give 2,000 to 6,000.`}${params.defence === "nothing" && copies === 1 ? " One copy was enough, read about 60 times." : params.defence === "both" && copies > 1 ? " With repeats removed, this customer has one record like the others. What differs between 1, 2, 4 and 8 is luck." : params.defence === "noise" && copies === 8 ? " The noise hides one record. Eight copies are eight records, and they shine through." : params.defence === "dedup" ? " Removing repeats leaves one copy, and one copy is memorised. Usually only 0000, “no code set”, is ranked above it." : ""}`,
      { stage: 1, panels },
    );
    return { frames: rec.frames };
  },
};
