// Shared maths and drawing helpers for the AI and LLMs track's visuals.
// Every visual runs the real computation in JavaScript; these are the small
// pieces many of them need.

export const sum = (xs) => xs.reduce((a, b) => a + b, 0);
export const mean = (xs) => (xs.length ? sum(xs) / xs.length : 0);
export const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
export const norm = (a) => Math.sqrt(dot(a, a));
export const argmax = (xs) => xs.reduce((best, v, i) => (v > xs[best] ? i : best), 0);
export const argmin = (xs) => xs.reduce((best, v, i) => (v < xs[best] ? i : best), 0);
export const sigmoid = (z) => 1 / (1 + Math.exp(-z));
export const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
export const linspace = (a, b, n) => Array.from({ length: n }, (_, i) => a + ((b - a) * i) / Math.max(1, n - 1));
export const mse = (pred, y) => mean(pred.map((p, i) => (p - y[i]) ** 2));
export const transpose = (m) => m[0].map((_, j) => m.map((row) => row[j]));
export const matmul = (A, B) => A.map((row) => B[0].map((_, j) => row.reduce((s, v, k) => s + v * B[k][j], 0)));
export const matvec = (M, v) => M.map((row) => dot(row, v));

/** Softmax with an optional temperature, computed the stable way. */
export function softmax(xs, temperature = 1) {
  const t = Math.max(temperature, 1e-6);
  const m = Math.max(...xs);
  const e = xs.map((x) => Math.exp((x - m) / t));
  const s = sum(e);
  return e.map((v) => v / s);
}

/** Round for display: fmt(0.12345) is "0.12", fmt(3, 0) is "3". */
export function fmt(v, digits = 2) {
  if (!Number.isFinite(v)) return v > 0 ? "∞" : v < 0 ? "−∞" : "NaN";
  const s = Number(v).toFixed(digits);
  return (s.startsWith("-") && Number(s) === 0 ? s.slice(1) : s).replace("-", "−");
}

/** Read a number field, falling back to d when it is not a number. */
export function num(v, d = 0, lo = -Infinity, hi = Infinity) {
  const n = Number(v);
  return Number.isFinite(n) ? clamp(n, lo, hi) : d;
}

/**
 * A matrix drawn as labelled rectangles (node primitives). values is an
 * array of rows. Returns primitives; cell ids are `${id}-${i}-${j}`.
 * state(i, j) and label(i, j, v) customise each cell.
 */
export function grid(id, values, { x, y, size = 38, gap = 4, state, label, title, titleState } = {}) {
  const prims = [];
  values.forEach((row, i) =>
    row.forEach((v, j) => {
      prims.push({
        k: "node",
        id: `${id}-${i}-${j}`,
        shape: "rect",
        x: x + j * (size + gap) + size / 2,
        y: y + i * (size + gap) + size / 2,
        w: size,
        h: size,
        label: label ? label(i, j, v) : typeof v === "number" ? fmt(v, Number.isInteger(v) ? 0 : 1) : String(v),
        state: state ? state(i, j, v) : undefined,
      });
    }),
  );
  if (title) prims.push({ k: "text", id: `${id}-title`, x, y: y - 14, text: title, anchor: "start", size: 13, variant: "mono", state: titleState });
  return prims;
}

/** An arrow from (x1, y1) to (x2, y2), as an edge primitive. */
export const arrow = (id, x1, y1, x2, y2, state, extra = {}) => ({ k: "edge", id, x1, y1, x2, y2, arrow: true, state, ...extra });

/** Text, with the common defaults. */
export const label = (id, x, y, text, extra = {}) => ({ k: "text", id, x, y, text, size: 13, ...extra });

/**
 * Contour lines of f(x, y) by marching squares. Returns a list of
 * { level, points } polylines in data coordinates. n is the grid resolution.
 */
export function contours(f, [x0, x1], [y0, y1], levels, n = 48) {
  const xs = linspace(x0, x1, n + 1);
  const ys = linspace(y0, y1, n + 1);
  const v = ys.map((y) => xs.map((x) => f(x, y)));
  const out = [];
  for (const level of levels) {
    const segs = [];
    const lerp = (xa, ya, va, xb, yb, vb) => {
      const t = (level - va) / (vb - va || 1e-12);
      return [xa + t * (xb - xa), ya + t * (yb - ya)];
    };
    for (let i = 0; i < n; i++) {
      for (let j = 0; j < n; j++) {
        const a = v[i][j];
        const b = v[i][j + 1];
        const c = v[i + 1][j + 1];
        const d = v[i + 1][j];
        const pts = [];
        const X0 = xs[j];
        const X1 = xs[j + 1];
        const Y0 = ys[i];
        const Y1 = ys[i + 1];
        if (a < level !== b < level) pts.push(lerp(X0, Y0, a, X1, Y0, b));
        if (b < level !== c < level) pts.push(lerp(X1, Y0, b, X1, Y1, c));
        if (c < level !== d < level) pts.push(lerp(X1, Y1, c, X0, Y1, d));
        if (d < level !== a < level) pts.push(lerp(X0, Y1, d, X0, Y0, a));
        if (pts.length === 2) segs.push(pts);
        else if (pts.length === 4) segs.push([pts[0], pts[1]], [pts[2], pts[3]]);
      }
    }
    // Join segments that share end points into polylines.
    const key = ([x, y]) => `${x.toFixed(6)},${y.toFixed(6)}`;
    const ends = new Map();
    segs.forEach((s, i) => s.forEach((p) => {
      const k = key(p);
      if (!ends.has(k)) ends.set(k, []);
      ends.get(k).push(i);
    }));
    const used = new Set();
    for (let i = 0; i < segs.length; i++) {
      if (used.has(i)) continue;
      used.add(i);
      const line = [...segs[i]];
      for (const dir of [1, -1]) {
        for (;;) {
          const tip = dir === 1 ? line[line.length - 1] : line[0];
          const next = (ends.get(key(tip)) || []).find((k) => !used.has(k));
          if (next == null) break;
          used.add(next);
          const [p, q] = segs[next];
          const other = key(p) === key(tip) ? q : p;
          if (dir === 1) line.push(other);
          else line.unshift(other);
        }
      }
      if (line.length > 2) out.push({ level, points: line });
    }
  }
  return out;
}

/** Solve A x = b by Gaussian elimination with partial pivoting. */
export function solve(A, b) {
  const n = b.length;
  const M = A.map((row, i) => [...row, b[i]]);
  for (let c = 0; c < n; c++) {
    let p = c;
    for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
    [M[c], M[p]] = [M[p], M[c]];
    const piv = M[c][c] || 1e-12;
    for (let r = 0; r < n; r++) {
      if (r === c) continue;
      const f = M[r][c] / piv;
      for (let k = c; k <= n; k++) M[r][k] -= f * M[c][k];
    }
  }
  return M.map((row, i) => row[n] / (row[i] || 1e-12));
}

/** Least-squares polynomial fit; returns coefficients c0 + c1 x + ... (lowest power first). */
export function polyfit(xs, ys, degree, ridge = 1e-10) {
  const d = degree + 1;
  const A = Array.from({ length: d }, () => Array(d).fill(0));
  const b = Array(d).fill(0);
  xs.forEach((x, i) => {
    const pw = Array.from({ length: d }, (_, k) => x ** k);
    for (let r = 0; r < d; r++) {
      b[r] += pw[r] * ys[i];
      for (let c = 0; c < d; c++) A[r][c] += pw[r] * pw[c];
    }
  });
  for (let r = 0; r < d; r++) A[r][r] += ridge;
  return solve(A, b);
}
export const polyval = (c, x) => c.reduce((s, ck, k) => s + ck * x ** k, 0);
