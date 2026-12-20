// Rabin-Karp: a window slides over the text carrying a rolling hash. Only
// windows whose hash equals the pattern's are checked letter by letter.
import { Recorder, cellRow, inputError } from "./engine.js";

const W = 720;
const H = 340;
const YP = 64; // pattern
const YT = 172; // text
const YF = 270; // formula
const GAP = 4;

const MODES = {
  digits: { base: 10, value: (ch) => Number(ch), show: (ch) => ch },
  letters: { base: 256, value: (ch) => ch.charCodeAt(0), show: (ch) => `${ch}(${ch.charCodeAt(0)})` },
  sum: { base: 1, value: (ch) => ch.charCodeAt(0), show: (ch) => `${ch}(${ch.charCodeAt(0)})` },
};

function mod(a, q) {
  return ((a % q) + q) % q;
}

function powMod(b, e, q) {
  let r = 1 % q;
  for (let i = 0; i < e; i++) r = (r * b) % q;
  return r;
}

// v: { s, hw, hp, boxState, textStates, patStates, formula, formula2 }
function draw(text, pat, v) {
  const n = text.length;
  const size = Math.max(26, Math.min(40, Math.floor((W - 60) / n) - GAP));
  const x0 = (W - (n * (size + GAP) - GAP)) / 2;
  const row = cellRow([...text], { id: "t", x: x0, y: YT, size, gap: GAP, states: v.textStates });
  const px = (W - (pat.length * (size + GAP) - GAP)) / 2;
  const prow = cellRow([...pat], { id: "p", x: px, y: YP, size, gap: GAP, states: v.patStates, showIndex: false });
  const scene = [];
  scene.push({ k: "text", id: "plabel", x: px - 14, y: YP, text: "pattern", variant: "muted", anchor: "end" });
  scene.push({ k: "text", id: "phash", x: px + pat.length * (size + GAP) + 10, y: YP, text: `hash ${v.hp}`, variant: "pointer", anchor: "start", state: "done" });
  if (v.s != null) {
    const left = row.cellX(v.s) - size / 2 - 6;
    const right = row.cellX(v.s + pat.length - 1) + size / 2 + 6;
    scene.push({ k: "box", id: "win", x: left, y: YT - size / 2 - 8, w: right - left, h: size + 16, state: v.boxState, label: `window hash ${v.hw}` });
  }
  scene.push(...prow.prims, ...row.prims);
  if (v.formula) scene.push({ k: "text", id: "f1", x: W / 2, y: YF, text: v.formula, variant: "mono", size: 15 });
  if (v.formula2) scene.push({ k: "text", id: "f2", x: W / 2, y: YF + 28, text: v.formula2, variant: "muted", size: 14 });
  return scene;
}

const CODE = {
  poly: [
    "rabin_karp(text, p):",
    "  high = B^(m-1) mod q",
    "  hp = hash(p)",
    "  hw = hash(text[0:m])",
    "  for s in 0 .. n-m:",
    "    if hw == hp:",
    "      if text[s:s+m] == p:",
    "        report(s)",
    "    if s + m < n:   # roll",
    "      hw -= text[s] * high",
    "      hw = hw*B + text[s+m]",
    "      hw = hw mod q",
  ],
  sum: [
    "weak_search(text, p):",
    "  # hash = sum of codes",
    "  hp = sum(p)",
    "  hw = sum(text[0:m])",
    "  for s in 0 .. n-m:",
    "    if hw == hp:",
    "      if text[s:s+m] == p:",
    "        report(s)",
    "    if s + m < n:   # roll",
    "      hw -= text[s]",
    "      hw += text[s+m]",
  ],
};

export default {
  title: "Rabin-Karp",
  size: [W, H],
  legend: [
    ["active", "window"],
    ["compare", "leaving"],
    ["new", "entering"],
    ["done", "match"],
    ["warn", "spurious hit"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Hash",
      type: "select",
      value: "digits",
      options: [
        { value: "digits", label: "Digits as a number, mod q", sets: { text: "2359023141526739921", pattern: "31415", q: "13" } },
        { value: "letters", label: "Letters, base 256, mod q", sets: { text: "abracadabra", pattern: "abra", q: "101" } },
        { value: "sum", label: "Weak: sum of letter codes", sets: { text: "stopspotpotstop", pattern: "stop" } },
      ],
    },
    { name: "text", label: "Text", value: "2359023141526739921", size: 18 },
    { name: "pattern", label: "Pattern", value: "31415", size: 8 },
    { name: "q", label: "Modulus q", type: "number", value: "13", size: 5 },
  ],
  runLabel: "Run",

  setup(params) {
    const mode = MODES[params.mode] ? params.mode : "digits";
    const cfg = MODES[mode];
    const text = String(params.text ?? "").replace(/\s+/g, "").slice(0, 20);
    const pat = String(params.pattern ?? "").replace(/\s+/g, "").slice(0, 8);
    if (!pat || !text) throw inputError("Type a text and a pattern.");
    if (pat.length > text.length) throw inputError("The pattern is longer than the text, so it can't occur.");
    if (mode === "digits" && /\D/.test(text + pat)) throw inputError("In digits mode, use only the digits 0 to 9.");
    const q = mode === "sum" ? Infinity : Math.max(2, Math.min(997, Math.round(Number(params.q) || 13)));
    const B = cfg.base;
    const n = text.length;
    const m = pat.length;
    const val = (ch) => cfg.value(ch);
    const code = mode === "sum" ? "sum" : "poly";
    const reduce = (x) => (mode === "sum" ? x : mod(x, q));
    const high = mode === "sum" ? 1 : powMod(B, m - 1, q);

    let hp = 0;
    let hw = 0;
    for (let i = 0; i < m; i++) {
      hp = reduce(hp * B + val(pat[i]));
      hw = reduce(hw * B + val(text[i]));
    }
    const v = { s: null, hw, hp, boxState: "active", textStates: {}, patStates: {}, formula: "", formula2: "" };
    const rec = new Recorder(() => draw(text, pat, v));
    const found = [];
    let hits = 0;
    let spurious = 0;
    let letters = 0;
    const panels = () => [
      { label: "Hash hits", value: `${hits} (${spurious} spurious)` },
      { label: "Letters checked", value: letters },
      { label: "Matches", items: found.map((s) => ({ text: String(s), state: "done" })), empty: "none yet" },
    ];

    if (mode === "digits") {
      v.formula = `hash("${pat}") = ${pat} mod ${q} = ${hp}`;
      rec.snap(`Read the pattern as an ordinary number, ${pat}, and keep only its remainder mod ${q}: ${hp}. Every window of ${m} digits gets the same treatment, so equal windows always get equal hashes.`, { code, line: 3, panels: panels() });
    } else if (mode === "letters") {
      v.formula = `hash("${pat}") = (${[...pat].map((ch) => ch.charCodeAt(0)).join(", ")} in base 256) mod ${q} = ${hp}`;
      rec.snap(`Same idea with letters: treat each letter's code as a digit in base 256 and keep the remainder mod ${q}. The pattern's hash is ${hp}.`, { code, line: 3, panels: panels() });
    } else {
      v.formula = `hash("${pat}") = ${[...pat].map((ch) => ch.charCodeAt(0)).join(" + ")} = ${hp}`;
      rec.snap(`A tempting shortcut: hash a window by adding up its letter codes. It rolls trivially, but watch what happens to words with the same letters.`, { code, line: 3, panels: panels() });
    }

    for (let s = 0; s <= n - m; s++) {
      v.s = s;
      v.hw = hw;
      v.textStates = {};
      v.patStates = {};
      v.boxState = "active";
      if (s === 0) {
        v.formula = `hash("${text.slice(0, m)}") = ${hw}`;
        v.formula2 = "";
        rec.snap(`Hash the first window, "${text.slice(0, m)}", the same way: ${hw}.`, { code, line: 4, panels: panels() });
      }
      if (hw !== hp) {
        rec.snap(`Window at ${s}: hash ${hw}, pattern hash ${hp}. Different hashes mean different strings, so skip it without looking at a single letter.`, { code, line: 6, panels: panels() });
      } else {
        hits++;
        rec.snap(`Window at ${s}: hash ${hw} equals the pattern's. That only means "maybe". Check the letters.`, { code, line: 6, panels: panels() });
        let ok = true;
        for (let j = 0; j < m; j++) {
          letters++;
          const same = text[s + j] === pat[j];
          v.textStates[s + j] = same ? "done" : "warn";
          v.patStates[j] = same ? "done" : "warn";
          if (!same) {
            ok = false;
            break;
          }
        }
        if (ok) {
          found.push(s);
          v.boxState = "done";
          rec.snap(`All ${m} letters agree: a real match at ${s}.`, { code, line: 8, panels: panels() });
        } else {
          spurious++;
          v.boxState = "warn";
          rec.snap(`"${text.slice(s, s + m)}" is not "${pat}". Same hash, different strings: a spurious hit. This is why the check can never be skipped.`, { code, line: 7, panels: panels() });
        }
      }
      if (s + m < n) {
        const lead = text[s];
        const next = text[s + m];
        const dropped = mode === "sum" ? hw - val(lead) : mod(hw - val(lead) * high, q);
        const rolled = reduce(dropped * B + val(next));
        v.textStates = { [s]: "compare", [s + m]: "new" };
        v.patStates = {};
        v.boxState = "active";
        if (mode === "sum") {
          v.formula = `${hw} − ${val(lead)} + ${val(next)} = ${rolled}`;
          v.formula2 = `drop ${cfg.show(lead)}, add ${cfg.show(next)}`;
          rec.snap(`Roll the window one step: subtract the letter leaving (${lead}) and add the one entering (${next}). New hash ${rolled}.`, { code, line: 11, panels: panels() });
        } else {
          v.formula = `(${hw} − ${val(lead)}·${high}) · ${B} + ${val(next)}  mod ${q}  =  ${rolled}`;
          v.formula2 =
            mode === "digits"
              ? `check: ${text.slice(s + 1, s + m + 1)} mod ${q} = ${Number(text.slice(s + 1, s + m + 1)) % q}`
              : `drop ${cfg.show(lead)}, add ${cfg.show(next)}`;
          rec.snap(
            mode === "digits"
              ? `Roll the window one step without re-reading it: remove the leading ${lead}, worth ${lead}·10^${m - 1} (and 10^${m - 1} is ${high} mod ${q}), shift left by multiplying by 10, add the new digit ${next}. New hash ${rolled}.`
              : `Roll the window: remove ${lead}'s share, its code times 256^${m - 1} (and 256^${m - 1} is ${high} mod ${q}), multiply by 256, add ${next}. A constant amount of work, however long the pattern. New hash ${rolled}.`,
            { code, line: 11, panels: panels() },
          );
        }
        hw = rolled;
      }
    }
    v.textStates = {};
    for (const f of found) for (let j = 0; j < m; j++) v.textStates[f + j] = "done";
    v.patStates = {};
    v.s = null;
    v.formula = "";
    v.formula2 = "";
    const windows = n - m + 1;
    rec.snap(
      `Done. ${windows} windows, ${hits} hash hit${hits === 1 ? "" : "s"}, ${spurious} spurious. Letters were only compared at hash hits: ${letters} comparisons in total.${spurious && mode !== "sum" ? ` Try a bigger modulus and the spurious hits go away.` : ""}${mode === "sum" ? " Every anagram of the pattern collides, which is why real implementations use a polynomial hash." : ""}`,
      { code, line: 5, panels: panels() },
    );
    return { frames: rec.frames };
  },
};
