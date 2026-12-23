// An IPv4 address as 32 bits, with the line between "network" and "machine"
// where the reader puts it. Answers the question a machine asks for every
// packet: is that one my neighbour?
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 330;
const X0 = 96;
const CELL = 19.4;

export function parse(text) {
  const m = String(text).trim().match(/^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$/);
  if (!m || m.slice(1).some((n) => Number(n) > 255)) throw inputError(`"${text}" is not an IPv4 address. Write four numbers from 0 to 255, such as 192.168.10.20.`);
  return m.slice(1).reduce((a, n) => a * 256 + Number(n), 0);
}
const show = (n) => [24, 16, 8, 0].map((s) => Math.floor(n / 2 ** s) % 256).join(".");
const bits = (n) => n.toString(2).padStart(32, "0").split("");
const maskOf = (len) => (len === 0 ? 0 : 2 ** 32 - 2 ** (32 - len));
const and = (a, len) => a - (a % 2 ** (32 - len));

const bx = (i) => X0 + i * CELL + Math.floor(i / 8) * 9;

function row(id, label, sub, n, y, len, states) {
  const out = [
    { k: "text", id: `${id}-l`, x: 10, y: y + 6, text: label, anchor: "start", size: 13, variant: "title" },
    { k: "text", id: `${id}-s`, x: 10, y: y + 22, text: sub, anchor: "start", size: 11, variant: "mono" },
  ];
  bits(n).forEach((b, i) => out.push({ k: "node", id: `${id}-${i}`, shape: "rect", x: bx(i) + CELL / 2, y: y + 12, w: CELL - 2, h: 22, label: b, state: states(i, b) }));
  return out;
}

function draw(v) {
  const { a, b, len, show: s } = v;
  const net = (i) => i < len;
  const edge = len === 0 ? X0 - 4 : bx(len - 1) + CELL + (len % 8 === 0 && len < 32 ? 4.5 : 0);
  const out = [];
  out.push(...row("a", "me", show(a), a, 40, len, (i) => (net(i) ? "path" : undefined)));
  if (s >= 1) out.push(...row("m", "mask", show(maskOf(len)), maskOf(len), 88, len, (i, x) => (x === "1" ? "path" : "muted")));
  if (s >= 2) out.push(...row("n", "network", show(and(a, len)), and(a, len), 136, len, (i) => (net(i) ? "path" : "muted")));
  if (s >= 3) out.push(...row("b", "the other", show(b), b, 196, len, (i) => (net(i) ? (bits(a)[i] === bits(b)[i] ? "done" : "warn") : "muted")));
  out.push({ k: "edge", id: "cut", x1: edge, y1: 26, x2: edge, y2: s >= 3 ? 232 : s >= 2 ? 170 : s >= 1 ? 124 : 76, state: "active" });
  out.push({ k: "text", id: "tn", x: (X0 + edge) / 2, y: 18, text: len > 3 ? `network, ${len} bits` : "", size: 12, state: "path" });
  out.push({ k: "text", id: "th", x: (edge + bx(31) + CELL) / 2, y: 18, text: len < 28 ? `machine, ${32 - len} bits` : "", size: 12, variant: "muted" });
  if (s >= 2) {
    const n = and(a, len);
    const last = n + 2 ** (32 - len) - 1;
    const count = 2 ** (32 - len);
    const usable = len >= 31 ? count : count - 2;
    const facts = [["first address (the network)", show(n)], ["last address (broadcast)", len >= 31 ? "none" : show(last)], ["for machines", len >= 31 ? `${show(n)} to ${show(last)}` : `${show(n + 1)} to ${show(last - 1)}`], ["how many machines", usable.toLocaleString("en-US")]];
    const y = s >= 3 ? 262 : 200;
    facts.forEach(([k, t], i) => out.push(
      { k: "text", id: `fk${i}`, x: 10 + (i % 2) * 440, y: y + Math.floor(i / 2) * 26, text: k, anchor: "start", size: 12, variant: "muted" },
      { k: "text", id: `fv${i}`, x: (i % 2 ? 610 : 180), y: y + Math.floor(i / 2) * 26, text: t, anchor: "start", size: 13, variant: "mono" }));
  }
  return out;
}

export default {
  title: "Where the network ends",
  size: [W, H],
  layout: "wide",
  legend: [["path", "network part"], ["done", "matches"], ["warn", "different"]],
  fields: [
    { name: "me", label: "My address", value: "192.168.10.20", size: 15 },
    { name: "len", label: "Prefix length", type: "range", min: 8, max: 30, value: 24, live: true },
    { name: "other", label: "The other address", value: "192.168.10.30", size: 15 },
  ],
  runLabel: "Work it out",
  setup(p) {
    const v = { a: parse(p.me), b: parse(p.other), len: Math.round(Number(p.len)), show: 0 };
    const rec = new Recorder(() => draw(v));
    const { len } = v;
    rec.snap(`My address is 32 bits. /${len} says that the first ${len} are the network, and the other ${32 - len} are the machine.`);
    v.show = 1;
    rec.snap(`The mask says the same thing in another way: ${len} ones and then zeros. Written as four numbers it is ${show(maskOf(len))}.`);
    v.show = 2;
    rec.snap(`Set the machine part to zeros and you have the name of the network: ${show(and(v.a, len))}/${len}.`);
    v.show = 3;
    const same = and(v.a, len) === and(v.b, len);
    const diff = bits(v.a).findIndex((x, i) => x !== bits(v.b)[i]);
    rec.snap(same
      ? `Compare the network part of the other address, bit by bit. All ${len} are the same, so ${show(v.b)} is my neighbour. I ask for its hardware address and send to it directly.`
      : `Compare the network part, bit by bit. They already differ at bit ${diff + 1}, so ${show(v.b)} is in another network. I send the packet to my router.`, { panels: [{ label: "Neighbour?", value: same ? "yes, directly" : "no, through the router", state: same ? "done" : "warn" }] });
    rec.frames.startAt = 3;
    return { state: {}, frames: rec.frames };
  },
};
