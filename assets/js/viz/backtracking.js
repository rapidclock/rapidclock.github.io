// Backtracking on the queens puzzle: the board on the left, and on the right
// the tree of everything that was tried.
import { Recorder, trimLine } from "./engine.js";

const W = 760;
const H = 400;
const BOARD = 300;

export default {
  title: "Queens that must not attack each other",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "just placed"],
    ["done", "placed"],
    ["warn", "taken back"],
    ["muted", "attacked, or dealt with"],
  ],
  code: ["place(row):", "  if row == size:", "    a solution!", "  for column in 0 .. size-1:", "    if nobody attacks it:", "      put a queen there", "      place(row + 1)", "      take it away again"],
  runLabel: "Run",
  fields: [
    {
      name: "size",
      label: "Board",
      type: "select",
      value: "4",
      options: [
        { value: "4", label: "4 by 4" },
        { value: "5", label: "5 by 5" },
        { value: "6", label: "6 by 6" },
      ],
    },
    {
      name: "until",
      label: "Look for",
      type: "select",
      value: "first",
      options: [
        { value: "first", label: "One solution" },
        { value: "all", label: "All solutions" },
      ],
    },
  ],

  setup(params) {
    const n = Math.min(6, Math.max(4, Number(params.size) || 4));
    const all = params.until === "all";
    // First run without drawing, to know the whole tree and where to draw it.
    const root = { id: "r", kids: [], row: -1, label: "" };
    const steps = [];
    let solutions = 0;
    const queens = [];
    const attacked = (row, col) => queens.some((c, r) => c === col || Math.abs(c - col) === row - r);
    const place = (row, node) => {
      if (row === n) {
        solutions++;
        steps.push({ kind: "found", node, queens: [...queens] });
        return !all;
      }
      let hit = [];
      let tried = 0;
      for (let col = 0; col < n; col++) {
        if (attacked(row, col)) {
          hit.push(col);
          continue;
        }
        const kid = { id: `${node.id}-${col}`, kids: [], row, label: String(col), parent: node };
        node.kids.push(kid);
        queens.push(col);
        tried++;
        steps.push({ kind: "put", node: kid, queens: [...queens], hit });
        hit = [];
        if (place(row + 1, kid)) return true;
        queens.pop();
        steps.push({ kind: "back", node: kid, queens: [...queens], gone: [row, col] });
      }
      if (!tried) steps.splice(steps.length, 0, { kind: "stuck", node, queens: [...queens], row });
      return false;
    };
    place(0, root);

    const leaves = (t) => (t.kids.length ? t.kids.reduce((s, k) => s + leaves(k), 0) : 1);
    const total = leaves(root);
    const slot = Math.min(44, (W - BOARD - 80) / total);
    const radius = Math.max(2.5, Math.min(13, slot * 0.42));
    let cursor = BOARD + 60 + (W - BOARD - 80 - slot * total) / 2;
    const pos = {};
    const put = (t) => {
      if (!t.kids.length) {
        pos[t.id] = [cursor + slot / 2, 50 + (t.row + 1) * (300 / n)];
        cursor += slot;
        return;
      }
      t.kids.forEach(put);
      pos[t.id] = [(pos[t.kids[0].id][0] + pos[t.kids.at(-1).id][0]) / 2, 50 + (t.row + 1) * (300 / n)];
    };
    put(root);

    const size = BOARD / n;
    const left = 30;
    const top = 50;
    const seen = new Set(["r"]);
    const over = new Set();
    const good = new Set();
    const rec = new Recorder(({ queens = [], now = null, gone = null, node = root, blocked = -1 } = {}) => {
      const scene = [];
      const hits = (r, c) => r >= queens.length && queens.some((q, i) => q === c || Math.abs(q - c) === r - i);
      for (let r = 0; r < n; r++) {
        for (let c = 0; c < n; c++) {
          const queen = queens[r] === c;
          const back = gone && gone[0] === r && gone[1] === c;
          const state = queen ? (now === r ? "active" : "done") : back ? "warn" : hits(r, c) ? (blocked === r ? "compare" : "muted") : undefined;
          scene.push({ k: "node", id: `b${r}-${c}`, shape: "rect", x: left + (c + 0.5) * size, y: top + (r + 0.5) * size, w: size - 4, h: size - 4, label: queen || back ? "Q" : hits(r, c) ? "×" : "", state });
        }
      }
      scene.push({ k: "text", id: "bt", x: left, y: 28, text: "board", anchor: "start", variant: "muted" });
      scene.push({ k: "text", id: "tt", x: BOARD + 60, y: 28, text: "everything that was tried", anchor: "start", variant: "muted" });
      const path = new Set();
      for (let t = node; t; t = t.parent) path.add(t.id);
      const walk = (t) => {
        if (!seen.has(t.id)) return;
        const [x, y] = pos[t.id];
        const r = t === root ? Math.max(4, radius / 2) : radius;
        if (t.parent) {
          const [px, py] = pos[t.parent.id];
          scene.unshift({ k: "edge", id: `e${t.id}`, ...edge(px, py, x, y, radius), state: path.has(t.id) ? "path" : "muted" });
        }
        const state = good.has(t.id) ? "done" : t === node && t !== root ? (gone ? "warn" : "active") : path.has(t.id) ? "path" : over.has(t.id) ? "muted" : undefined;
        scene.push({ k: "node", id: `t${t.id}`, x, y, r, label: r >= 9 ? t.label : "", state });
        t.kids.forEach(walk);
      };
      walk(root);
      return scene;
    });

    let placed = 0;
    let found = 0;
    const list = (cols) => (cols.length === 1 ? `Column ${cols[0]} is` : `Columns ${cols.slice(0, -1).join(", ")} and ${cols.at(-1)} are`);
    const snap = (text, line, o) => rec.snap(text, { line, panels: [{ label: "Queens placed", value: placed }, { label: "Solutions", value: found }], ...o });
    snap(`One queen in each of the ${n} rows. No two may share a column or a diagonal. Without checking, that would be ${n ** n} combinations.`, 1, {});
    for (const s of steps) {
      const row = s.node.row;
      if (s.kind === "put") {
        placed++;
        seen.add(s.node.id);
        snap(`Row ${row}: ${s.hit.length ? `${list(s.hit).replace("C", "c")} attacked. ` : ""}Put a queen on column ${s.node.label}.`, 6, { queens: s.queens, now: row, node: s.node });
      } else if (s.kind === "stuck") {
        snap(`Row ${s.row}: every column is attacked. A dead end, and nobody has to try the rows below.`, 5, { queens: s.queens, node: s.node, blocked: s.row });
      } else if (s.kind === "back") {
        over.add(s.node.id);
        snap(`Take the queen in row ${row} away again. Everything is as it was before. Look further right.`, 8, { queens: s.queens, gone: s.gone, node: s.node });
      } else {
        found++;
        good.add(s.node.id);
        snap(`All ${n} rows have a queen: ${s.queens.join(" ")}. A solution!`, 3, { queens: s.queens, node: s.node });
      }
    }
    const last = steps.at(-1);
    snap(`${found} solution${found === 1 ? "" : "s"}, with ${placed} queens placed and not ${n ** n} combinations.`, 1, { queens: all ? [] : last.queens, node: all ? root : last.node });
    return { state: { solutions, placed }, frames: rec.frames };
  },
};

function edge(x1, y1, x2, y2, r) {
  return trimLine(x1, y1, x2, y2, Math.max(3, r / 2), r);
}
