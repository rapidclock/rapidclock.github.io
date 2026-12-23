// The small network that four pages share: two inputs, two hidden neurons
// (ReLU), one output, squared error. Forward, backward, and its picture.
import { fmt } from "./ml-common.js";

export const START = { w11: 0.5, w21: 0.5, b1: -0.5, w12: -0.5, w22: 1, b2: -1, v1: 1, v2: -2, c: 1 };
export const WEIGHTS = Object.keys(START);
export const EVENINGS = {
  a: { x1: 1, x2: 2, t: 0, name: "Rain 1, head start 2, on time" },
  b: { x1: 2, x2: 0, t: 2, name: "Rain 2, head start 0, 20 min late" },
  c: { x1: 3, x2: 1, t: 2, name: "Rain 3, head start 1, 20 min late" },
};

export function forward(P, x1, x2, t) {
  const z1 = P.w11 * x1 + P.w21 * x2 + P.b1;
  const z2 = P.w12 * x1 + P.w22 * x2 + P.b2;
  const [h1, h2] = [Math.max(0, z1), Math.max(0, z2)];
  const y = P.v1 * h1 + P.v2 * h2 + P.c;
  return { x1, x2, t, z1, h1, z2, h2, y, loss: (y - t) ** 2 };
}

export function backward(P, f) {
  const d_y = 2 * (f.y - f.t);
  const [d_h1, d_h2] = [d_y * P.v1, d_y * P.v2];
  const [d_z1, d_z2] = [f.z1 > 0 ? d_h1 : 0, f.z2 > 0 ? d_h2 : 0];
  return {
    d_y, d_v1: d_y * f.h1, d_v2: d_y * f.h2, d_c: d_y, d_h1, d_h2, d_z1, d_z2,
    d_w11: d_z1 * f.x1, d_w21: d_z1 * f.x2, d_b1: d_z1, d_w12: d_z2 * f.x1, d_w22: d_z2 * f.x2, d_b2: d_z2,
  };
}

const trim = (v, digits) => fmt(v, digits).replace(/(\.\d*?)0+$/, "$1").replace(/\.$/, "");
/** Up to three decimals. A number that would round to 0 without being 0 says so. */
export const show = (v) => {
  if (Math.abs(v) >= 0.001 || Math.abs(v) < 1e-9) return trim(v, 3);
  return Math.abs(v) >= 0.00005 ? trim(v, 4) : "≈0";
};

export const SIZE = [730, 366];
const AT = { x1: [60, 120], x2: [60, 270], h1: [310, 120], h2: [310, 270], y: [530, 195], loss: [668, 195] };
// Each connection: weight, from, to, and where along it the numbers sit.
const WIRES = [["w11", "x1", "h1", 0.58], ["w21", "x2", "h1", 0.26], ["w12", "x1", "h2", 0.26], ["w22", "x2", "h2", 0.58], ["v1", "h1", "y", 0.58], ["v2", "h2", "y", 0.58]];

/**
 * The network as primitives. val and blame hold what is known so far, by name;
 * lit is the set of names being worked on.
 */
export function picture(P, val, blame, lit = new Set()) {
  const out = [];
  const colour = (name) => (blame[`d_${name}`] != null ? "compare" : lit.has(name) ? "active" : undefined);
  for (const [w, from, to, at] of WIRES) {
    const [ax, ay] = AT[from];
    const [bx, by] = AT[to];
    const len = Math.hypot(bx - ax, by - ay);
    const [ux, uy] = [(bx - ax) / len, (by - ay) / len];
    const state = lit.has(w) ? "active" : blame[`d_${w}`] != null ? "compare" : "muted";
    out.push({ k: "edge", id: `e-${w}`, x1: ax + ux * 30, y1: ay + uy * 30, x2: bx - ux * 34, y2: by - uy * 34, arrow: true, state });
    const [mx, my] = [ax + (bx - ax) * at, ay + (by - ay) * at];
    const lift = 13 + Math.abs(uy) * 18; // a slanted line needs more room beside its number
    out.push({ k: "text", id: `t-${w}`, x: mx + uy * lift, y: my - ux * lift + 3, text: show(P[w]), size: 14, variant: "mono", state: lit.has(w) ? "active" : undefined });
    if (blame[`d_${w}`] != null) out.push({ k: "text", id: `g-${w}`, x: mx - uy * (lift + 2), y: my + ux * (lift + 2) + 4, text: show(blame[`d_${w}`]), size: 14, variant: "mono", state: "compare" });
  }
  const node = (name, text, value, r, extra = {}) => {
    const [x, y] = AT[name];
    out.push({ k: "node", id: `n-${name}`, x, y, r, label: value == null ? "" : show(value), state: colour(name) || (value == null ? "muted" : undefined), ...extra });
    out.push({ k: "text", id: `l-${name}`, x, y: y - r - 11, text, size: 14, variant: "muted" });
  };
  node("x1", "rain", val.x1, 24);
  node("x2", "head start", val.x2, 24);
  node("h1", "h1", val.h1, 28);
  node("h2", "h2", val.h2, 28);
  node("y", "prediction", val.y, 28);
  node("loss", "loss", val.loss, 24, { state: val.loss == null ? "muted" : "warn" });
  out.push({ k: "edge", id: "e-loss", x1: AT.y[0] + 30, y1: AT.y[1], x2: AT.loss[0] - 26, y2: AT.loss[1], arrow: true, state: "muted" });
  if (val.t != null) out.push({ k: "text", id: "truth", x: AT.loss[0], y: AT.loss[1] + 51, text: `truth ${show(val.t)}`, size: 13, variant: "muted" });
  // Beside each neuron: its bias, its sum before the bend, and the blame on
  // both. Lines arrive at h1 from below and at h2 from above, so h1's notes
  // go over it and the others under it, where long numbers have room.
  for (const [n, bias, z] of [["h1", "b1", "z1"], ["h2", "b2", "z2"], ["y", "c", null]]) {
    const [x, y] = AT[n];
    const line = (i, text, state) => out.push({ k: "text", id: `u-${n}-${i}`, x, y: n === "h1" ? y - 57 - i * 18 : y + 44 + i * 18, text, size: 13, variant: "mono", state });
    line(0, `bias ${show(P[bias])}${z && val[z] != null ? `, z = ${show(val[z])}` : ""}`, "muted");
    if (blame[`d_${n}`] != null) line(1, `blame ${show(blame[`d_${n}`])}${z && blame[`d_${z}`] != null ? `, d_z ${show(blame[`d_${z}`])}` : ""}`, "compare");
    if (blame[`d_${bias}`] != null) line(2, `bias blame ${show(blame[`d_${bias}`])}`, "compare");
  }
  return out;
}
