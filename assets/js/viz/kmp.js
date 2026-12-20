// Substring search: the naive sliding check, Knuth-Morris-Pratt, and how
// KMP builds its fallback (lps) table by matching the pattern against itself.
import { Recorder, cellRow, pointer, inputError } from "./engine.js";

const W = 720;
const H = 390;
const Y1 = 120; // text (or the pattern itself, when building the table)
const Y2 = 210; // the sliding pattern
const Y3 = 330; // the lps table
const GAP = 4;

function geometry(span) {
  const size = Math.max(24, Math.min(40, Math.floor((W - 60) / span) - GAP));
  const x0 = (W - (span * (size + GAP) - GAP)) / 2;
  return { size, x0, cx: (i) => x0 + i * (size + GAP) + size / 2 };
}

// v: { top, topStates, shift, rowStates, i, j, jLabel, lps, lpsStates, lpsAligned, matches }
function draw(pattern, v) {
  const g = geometry(v.span);
  const scene = [];
  const top = cellRow([...v.top], { id: "t", x: g.x0, y: Y1, size: g.size, gap: GAP, states: v.topStates });
  for (const [k, s] of v.matches.entries()) {
    const x = g.cx(s) - g.size / 2 - 3;
    const w = g.cx(s + pattern.length - 1) - g.cx(s) + g.size + 6;
    scene.push({ k: "box", id: `m${k}`, x, y: Y1 - g.size / 2 - 62, w, h: 6, state: "done", label: `match at ${s}` });
  }
  scene.push(...top.prims);
  if (v.i != null && v.i < v.top.length) scene.push(...pointer("pi", `i=${v.i}`, g.cx(v.i), Y1 - g.size / 2, { state: "active" }));

  if (v.shift != null) {
    pattern.split("").forEach((ch, k) => {
      const col = v.shift + k;
      if (col >= v.span) return; // past the end of the text
      scene.push({ k: "node", id: `p${k}`, shape: "rect", x: g.cx(col), y: Y2, w: g.size, h: g.size, label: ch, state: v.rowStates[k], sub: String(k) });
    });
    if (v.j != null) scene.push(...pointer("pj", `${v.jLabel}=${v.j}`, g.cx(v.shift + v.j), Y2 + g.size / 2, { below: true, state: "compare" }));
  }

  if (v.lps) {
    const lx = v.lpsAligned ? g.x0 : (W - (pattern.length * (g.size + GAP) - GAP)) / 2;
    const row = cellRow(
      v.lps.map((x) => (x == null ? "" : x)),
      { id: "l", x: lx, y: Y3, size: g.size, gap: GAP, states: v.lpsStates },
    );
    scene.push({ k: "text", id: "lpsTitle", x: lx, y: Y3 - g.size / 2 - 12, text: "lps: longest border of p[0..i]", variant: "muted", anchor: "start" });
    scene.push(...row.prims);
  }
  return scene;
}

function buildLps(p) {
  const lps = new Array(p.length).fill(0);
  let k = 0;
  for (let i = 1; i < p.length; i++) {
    while (k > 0 && p[i] !== p[k]) k = lps[k - 1];
    if (p[i] === p[k]) k++;
    lps[i] = k;
  }
  return lps;
}

const CODE = {
  kmp: [
    "kmp_search(text, p):",
    "  lps = build_table(p)",
    "  i = j = 0",
    "  while i < len(text):",
    "    if text[i] == p[j]:",
    "      i += 1; j += 1",
    "      if j == len(p):",
    "        report(i - j)",
    "        j = lps[j - 1]",
    "    elif j > 0: j = lps[j-1]",
    "    else: i += 1",
  ],
  naive: [
    "naive_search(text, p):",
    "  for s in 0 .. n - m:",
    "    j = 0",
    "    while j < m:",
    "      if text[s+j] != p[j]:",
    "        break",
    "      j += 1",
    "    if j == m: report(s)",
  ],
  table: [
    "build_table(p):",
    "  lps = [0] * len(p)",
    "  k = 0   # current border",
    "  for i in 1 .. len(p)-1:",
    "    while k > 0 and",
    "          p[i] != p[k]:",
    "      k = lps[k - 1]",
    "    if p[i] == p[k]: k += 1",
    "    lps[i] = k",
    "  return lps",
  ],
};

function quote(s) {
  return `"${s}"`;
}

export default {
  title: "Substring search",
  size: [W, H],
  legend: [
    ["active", "text pointer"],
    ["done", "matched"],
    ["warn", "mismatch"],
    ["path", "table entry used"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Show",
      type: "select",
      value: "kmp",
      options: [
        { value: "kmp", label: "KMP search" },
        { value: "naive", label: "Naive search (for comparison)" },
        { value: "table", label: "Building the lps table", sets: { pattern: "aabaaab" } },
      ],
    },
    { name: "text", label: "Text", value: "ababcabcabababd", size: 18 },
    { name: "pattern", label: "Pattern", value: "ababd", size: 9 },
  ],
  runLabel: "Run",

  setup(params) {
    const mode = params.mode || "kmp";
    const p = String(params.pattern ?? "").replace(/\s+/g, "");
    if (!p) throw inputError("Type a pattern.");

    if (mode === "table") {
      const pat = p.slice(0, 10);
      const m = pat.length;
      const lps = new Array(m).fill(null);
      lps[0] = 0;
      const v = { top: pat, topStates: {}, span: Math.max(m, 2 * m - 1), shift: null, rowStates: {}, i: null, j: null, jLabel: "k", lps, lpsStates: {}, lpsAligned: true, matches: [] };
      const rec = new Recorder(() => draw(pat, v));
      const panels = (k) => [{ label: "Border", value: k ? `${quote(pat.slice(0, k))} (length ${k})` : "none" }];
      rec.snap(`lps[i] answers one question: how long is the longest proper prefix of ${quote(pat)} that is also a suffix of p[0..i]? Call such a string a border. lps[0] is always 0, since a single letter has no proper border.`, { code: "table", line: 2, panels: panels(0) });

      let k = 0;
      const show = (i, cmpState) => {
        v.i = i;
        v.j = k;
        v.shift = i - k;
        v.topStates = {};
        v.rowStates = {};
        for (let x = 0; x < k; x++) {
          v.topStates[i - k + x] = "done";
          v.rowStates[x] = "done";
        }
        if (cmpState) {
          v.topStates[i] = cmpState;
          v.rowStates[k] = cmpState;
        }
      };
      for (let i = 1; i < m; i++) {
        while (k > 0 && pat[i] !== pat[k]) {
          show(i, "warn");
          rec.snap(`The current border ${quote(pat.slice(0, k))} would grow if p[${i}] matched p[${k}], but ${pat[i]} and ${pat[k]} differ.`, { code: "table", line: 6, panels: panels(k) });
          const old = k;
          k = lps[k - 1];
          v.lpsStates = { [old - 1]: "path" };
          show(i, null);
          rec.snap(`Fall back to the next shorter border: lps[${old - 1}] = ${k}. A border of a border is still a border, so nothing in between can work.`, { code: "table", line: 7, panels: panels(k) });
          v.lpsStates = {};
        }
        const same = pat[i] === pat[k];
        show(i, same ? "done" : "warn");
        rec.snap(
          same
            ? `p[${i}] = ${pat[i]} matches p[${k}] = ${pat[k]}, so the border grows to length ${k + 1}.`
            : `p[${i}] = ${pat[i]} vs p[${k}] = ${pat[k]}: different, and k is already 0. No border.`,
          { code: "table", line: 8, panels: panels(same ? k + 1 : k) },
        );
        if (same) k++;
        lps[i] = k;
        show(i, null);
        for (let x = 0; x < k; x++) v.topStates[i - k + 1 + x] = "done";
        v.lpsStates = { [i]: "active" };
        rec.snap(`lps[${i}] = ${k}${k ? `: ${quote(pat.slice(0, k))} is both a prefix and a suffix of ${quote(pat.slice(0, i + 1))}` : ""}.`, { code: "table", line: 9, panels: panels(k) });
        v.lpsStates = {};
      }
      v.i = null;
      v.j = null;
      v.shift = null;
      v.topStates = {};
      rec.snap(`Done in O(m): i only moves forward, and k can only fall back as many times as it grew. Table: [${lps.join(", ")}].`, { code: "table", line: 10, panels: panels(0) });
      return { frames: rec.frames };
    }

    const text = String(params.text ?? "").replace(/\s+/g, "").slice(0, 20);
    const pat = p.slice(0, 8);
    if (!text) throw inputError("Type some text to search.");
    if (pat.length > text.length) throw inputError("The pattern is longer than the text, so it can't occur.");
    const n = text.length;
    const m = pat.length;
    const lps = buildLps(pat);
    const v = { top: text, topStates: {}, span: n, shift: 0, rowStates: {}, i: 0, j: 0, jLabel: "j", lps: mode === "kmp" ? lps : null, lpsStates: {}, lpsAligned: false, matches: [] };
    const rec = new Recorder(() => draw(pat, v));
    let comparisons = 0;
    const panels = () => [
      { label: "Comparisons", value: comparisons },
      { label: "Matches", items: v.matches.map((s) => ({ text: String(s), state: "done" })), empty: "none yet" },
    ];
    const paint = (shift, j, cmpState) => {
      v.shift = shift;
      v.j = j;
      v.i = shift + j;
      v.topStates = {};
      v.rowStates = {};
      for (let x = 0; x < j; x++) {
        v.topStates[shift + x] = "done";
        v.rowStates[x] = "done";
      }
      if (cmpState && j < m) {
        v.topStates[shift + j] = cmpState;
        v.rowStates[j] = cmpState;
      }
    };

    if (mode === "naive") {
      rec.snap(`Line the pattern up at every position of the text and compare letter by letter. On a mismatch, slide one step right and start the pattern over from its first letter.`, { code: "naive", line: 2, panels: panels() });
      for (let s = 0; s <= n - m; s++) {
        let j = 0;
        while (j < m) {
          comparisons++;
          const same = text[s + j] === pat[j];
          paint(s, j, same ? "done" : "warn");
          if (!same) {
            rec.snap(`Shift ${s}: text[${s + j}] = ${text[s + j]} vs p[${j}] = ${pat[j]}, mismatch.${j > 0 ? ` The ${j} letter${j > 1 ? "s" : ""} already matched get${j > 1 ? "" : "s"} thrown away; the next shift re-reads them.` : ""}`, { code: "naive", line: 6, panels: panels() });
            break;
          }
          rec.snap(`Shift ${s}: text[${s + j}] = ${text[s + j]} matches p[${j}].`, { code: "naive", line: 7, panels: panels() });
          j++;
        }
        if (j === m) {
          v.matches.push(s);
          paint(s, m, null);
          rec.snap(`All ${m} letters match: found at ${s}.`, { code: "naive", line: 8, panels: panels() });
        }
      }
      v.i = null;
      v.j = null;
      v.topStates = {};
      v.rowStates = {};
      rec.snap(`Done: ${comparisons} comparisons for ${n} letters of text. The text pointer kept moving backwards to re-read letters, which is what costs O(n · m) on repetitive input.`, { code: "naive", line: 8, panels: panels() });
      return { frames: rec.frames };
    }

    v.lpsStates = {};
    rec.snap(`First build the fallback table for ${quote(pat)}: [${lps.join(", ")}]. Entry j says how many letters of the pattern are still matched if we have matched p[0..j] and then hit a mismatch.`, { code: "kmp", line: 2, panels: panels() });
    let i = 0;
    let j = 0;
    while (i < n) {
      if (i - j > n - m) {
        paint(i - j, j, null);
        rec.snap(`Only ${n - (i - j)} letters of text are left from the pattern's start, fewer than its ${m}. No match can fit, so stop.`, { code: "kmp", line: 4, panels: panels() });
        break;
      }
      comparisons++;
      const same = text[i] === pat[j];
      paint(i - j, j, same ? "done" : "warn");
      if (same) {
        rec.snap(`text[${i}] = ${text[i]} matches p[${j}]. Both pointers step right.`, { code: "kmp", line: 6, panels: panels() });
        i++;
        j++;
        if (j === m) {
          v.matches.push(i - m);
          paint(i - m, m, null);
          v.i = i;
          j = lps[m - 1];
          v.lpsStates = { [m - 1]: "path" };
          if (!j) {
            rec.snap(`All ${m} letters match: found at ${i - m}. lps[${m - 1}] = 0, so no part of this match can begin the next one. Carry on from p[0] without moving i.`, { code: "kmp", line: 9, panels: panels() });
          } else {
            rec.snap(`All ${m} letters match: found at ${i - m}. lps[${m - 1}] = ${j}: the match ends with ${quote(pat.slice(0, j))}, which could start another one. That is how overlapping matches are found.`, { code: "kmp", line: 8, panels: panels() });
            paint(i - j, j, null);
            rec.snap(`Slide the pattern so ${quote(pat.slice(0, j))} sits under the last ${j} letters of text. They are not re-read.`, { code: "kmp", line: 9, panels: panels() });
          }
          v.lpsStates = {};
        }
      } else if (j > 0) {
        rec.snap(`text[${i}] = ${text[i]} vs p[${j}] = ${pat[j]}: mismatch after ${j} matched letter${j > 1 ? "s" : ""}. Unlike the naive search, i stays where it is.`, { code: "kmp", line: 10, panels: panels() });
        const old = j;
        j = lps[j - 1];
        v.lpsStates = { [old - 1]: "path" };
        paint(i - j, j, null);
        v.i = i;
        rec.snap(
          j
            ? `lps[${old - 1}] = ${j}: the matched ${quote(pat.slice(0, old))} ends with ${quote(pat.slice(0, j))}, which is also how the pattern starts. Slide the pattern so that prefix lines up and carry on from p[${j}].`
            : `lps[${old - 1}] = 0: no ending of ${quote(pat.slice(0, old))} is also how the pattern starts. Slide the pattern past it and restart at p[0], still at i = ${i}.`,
          { code: "kmp", line: 10, panels: panels() },
        );
        v.lpsStates = {};
      } else {
        rec.snap(`text[${i}] = ${text[i]} vs p[0] = ${pat[0]}: mismatch with nothing matched. Move to the next letter of text.`, { code: "kmp", line: 11, panels: panels() });
        i++;
      }
    }
    v.i = null;
    v.j = null;
    v.topStates = {};
    v.rowStates = {};
    rec.snap(`Done: ${comparisons} comparisons for ${n} letters of text. The text pointer i never moved backwards, which is why KMP is O(n + m).`, { code: "kmp", line: 4, panels: panels() });
    return { frames: rec.frames };
  },
};
