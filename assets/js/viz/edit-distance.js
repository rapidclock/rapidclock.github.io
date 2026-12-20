// Levenshtein edit distance as a dynamic-programming table, filled cell by
// cell and then traced back into a list of edits. Also Hamming distance.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 470;

function drawGrid(s, t, v) {
  const rows = s.length + 1;
  const cols = t.length + 1;
  const STEP = Math.floor(Math.min(62, 620 / (cols + 1), (H - 100) / rows));
  const CELL = STEP - 4;
  const x0 = (W - cols * STEP) / 2 + STEP / 2 + 14;
  const y0 = 50 + STEP / 2;
  const scene = [];
  for (let j = 0; j < cols; j++) {
    scene.push({ k: "text", id: `ht${j}`, x: x0 + j * STEP, y: y0 - STEP / 2 - 14, text: j === 0 ? "ε" : t[j - 1], variant: v.colHi === j ? "pointer" : "title", size: 18 });
  }
  for (let i = 0; i < rows; i++) {
    scene.push({ k: "text", id: `hs${i}`, x: x0 - STEP / 2 - 18, y: y0 + i * STEP, text: i === 0 ? "ε" : s[i - 1], variant: v.rowHi === i ? "pointer" : "title", size: 18 });
  }
  for (let i = 0; i < rows; i++) {
    for (let j = 0; j < cols; j++) {
      const val = v.d[i]?.[j];
      const key = `${i},${j}`;
      scene.push({ k: "node", id: `c${key}`, shape: "rect", x: x0 + j * STEP, y: y0 + i * STEP, w: CELL, h: CELL, label: val == null ? "" : String(val), state: v.cells[key] ?? (val == null ? "ghost" : undefined) });
    }
  }
  scene.push({ k: "text", id: "axis", x: x0 + ((cols - 1) * STEP) / 2, y: y0 + rows * STEP - STEP / 2 + 18, text: `rows: "${s}"   columns: "${t}"`, variant: "muted", size: 14 });
  return scene;
}

function drawHamming(s, t, v) {
  const n = Math.max(s.length, t.length);
  const step = Math.min(52, 620 / n);
  const x0 = (W - (n - 1) * step) / 2;
  const scene = [];
  for (let i = 0; i < n; i++) {
    const st = v.cells[i];
    scene.push({ k: "node", id: `a${i}`, shape: "rect", x: x0 + i * step, y: 110, w: step - 8, h: 44, label: s[i] ?? "", state: s[i] == null ? "ghost" : st });
    scene.push({ k: "node", id: `b${i}`, shape: "rect", x: x0 + i * step, y: 190, w: step - 8, h: 44, label: t[i] ?? "", state: t[i] == null ? "ghost" : st, sub: String(i) });
  }
  return scene;
}

const CODE = {
  edit: [
    "edit(s, t):",
    "  d[i][0] = i, d[0][j] = j",
    "  for i in 1..|s|:",
    "    for j in 1..|t|:",
    "      c = s[i-1] != t[j-1]",
    "      d[i][j] = min(",
    "        up + 1,    # delete",
    "        left + 1,  # insert",
    "        diag + c)  # replace",
    "  return d[|s|][|t|]",
  ],
  hamming: ["hamming(s, t):  # equal lengths only", "  count = 0", "  for i in 0..len(s)-1:", "    if s[i] != t[i]: count += 1", "  return count"],
};

export default {
  title: "Edit distance",
  size: [W, H],
  legend: [
    ["active", "being filled"],
    ["compare", "cells it reads"],
    ["path", "chosen edits"],
    ["warn", "mismatch"],
  ],
  code: CODE,
  fields: [
    {
      name: "mode",
      label: "Measure",
      type: "select",
      value: "edit",
      options: [
        { value: "edit", label: "Levenshtein (insert, delete, replace)", sets: { a: "kitten", b: "sitting" } },
        { value: "hamming", label: "Hamming (replace only)", sets: { a: "karolin", b: "kathrin" } },
      ],
    },
    { name: "a", label: "From", value: "kitten", size: 10 },
    { name: "b", label: "To", value: "sitting", size: 10 },
  ],
  runLabel: "Run",

  setup(params) {
    const s = String(params.a ?? "").trim().slice(0, 7);
    const t = String(params.b ?? "").trim().slice(0, 7);

    if (params.mode === "hamming") {
      const v = { cells: {} };
      const rec = new Recorder(() => drawHamming(s, t, v));
      if (!s || !t) throw inputError("Type two words.");
      if (s.length !== t.length) {
        rec.snap(`"${s}" has ${s.length} characters and "${t}" has ${t.length}. Hamming distance only compares position by position, so it's not defined for different lengths. Use edit distance instead.`, { code: "hamming", line: 1 });
        return { frames: rec.frames };
      }
      let count = 0;
      const panel = () => [{ label: "Mismatches", value: count }];
      rec.snap(`Compare "${s}" and "${t}" one position at a time. No shifting, no inserting: only replacements count.`, { code: "hamming", line: 1, panels: panel() });
      for (let i = 0; i < s.length; i++) {
        const same = s[i] === t[i];
        if (!same) count++;
        v.cells[i] = same ? "done" : "warn";
        rec.snap(same ? `Position ${i}: ${s[i]} and ${t[i]} match.` : `Position ${i}: ${s[i]} vs ${t[i]}, different. Count ${count}.`, { code: "hamming", line: same ? 3 : 4, panels: panel() });
      }
      rec.snap(`Hamming distance ${count}: ${count} position${count === 1 ? "" : "s"} differ. One pass, O(n), and no table needed.`, { code: "hamming", line: 5, panels: panel() });
      return { frames: rec.frames };
    }

    if (!s && !t) throw inputError("Type at least one word.");
    const m = s.length;
    const n = t.length;
    const d = Array.from({ length: m + 1 }, () => []);
    const v = { d, cells: {}, rowHi: null, colHi: null };
    const rec = new Recorder(() => drawGrid(s, t, v));
    rec.snap(`Cell (i, j) will hold the fewest edits that turn the first i letters of "${s}" into the first j letters of "${t}". The answer ends up in the bottom-right corner.`, { code: "edit", line: 1 });
    for (let i = 0; i <= m; i++) d[i][0] = i;
    for (let j = 0; j <= n; j++) d[0][j] = j;
    rec.snap("The first row and column are free: turning a prefix into the empty string takes one delete per letter, and building a prefix from nothing takes one insert per letter.", { code: "edit", line: 2 });

    for (let i = 1; i <= m; i++) {
      for (let j = 1; j <= n; j++) {
        const same = s[i - 1] === t[j - 1];
        const del = d[i - 1][j] + 1;
        const ins = d[i][j - 1] + 1;
        const diag = d[i - 1][j - 1] + (same ? 0 : 1);
        d[i][j] = Math.min(del, ins, diag);
        v.cells = { [`${i},${j}`]: "active", [`${i - 1},${j}`]: "compare", [`${i},${j - 1}`]: "compare", [`${i - 1},${j - 1}`]: "compare" };
        v.rowHi = i;
        v.colHi = j;
        const pick = d[i][j] === diag ? (same ? `keep ${s[i - 1]} (diagonal, free)` : `replace ${s[i - 1]}→${t[j - 1]} (diagonal + 1)`) : d[i][j] === del ? `delete ${s[i - 1]} (above + 1)` : `insert ${t[j - 1]} (left + 1)`;
        rec.snap(`${s[i - 1]} vs ${t[j - 1]}: ${same ? "same letter" : "different"}. Above+1 = ${del}, left+1 = ${ins}, diagonal${same ? "" : "+1"} = ${diag}. Smallest is ${d[i][j]}: ${pick}.`, { code: "edit", line: pick.startsWith("del") ? 7 : pick.startsWith("ins") ? 8 : 9 });
      }
    }
    v.rowHi = null;
    v.colHi = null;

    // Trace back one optimal path.
    const ops = [];
    let i = m;
    let j = n;
    v.cells = {};
    const path = [];
    while (i > 0 || j > 0) {
      path.push(`${i},${j}`);
      if (i > 0 && j > 0 && d[i][j] === d[i - 1][j - 1] + (s[i - 1] === t[j - 1] ? 0 : 1)) {
        ops.unshift(s[i - 1] === t[j - 1] ? { text: s[i - 1], state: "done" } : { text: `${s[i - 1]}→${t[j - 1]}`, state: "warn" });
        i--;
        j--;
      } else if (i > 0 && d[i][j] === d[i - 1][j] + 1) {
        ops.unshift({ text: `−${s[i - 1]}`, state: "compare" });
        i--;
      } else {
        ops.unshift({ text: `+${t[j - 1]}`, state: "new" });
        j--;
      }
    }
    path.push("0,0");
    for (const p of path) v.cells[p] = "path";
    v.cells[`${m},${n}`] = "done";
    const changes = ops.filter((o) => o.state !== "done").length;
    rec.snap(
      `Distance ${d[m][n]}. Walking back from the corner along the cells that produced each value recovers the edits: diagonal steps keep or replace a letter, up deletes, left inserts.`,
      { code: "edit", line: 10, panels: [{ label: "Edits", items: ops, empty: "none" }, { label: "Changes", value: changes }] },
    );
    return { frames: rec.frames };
  },
};
