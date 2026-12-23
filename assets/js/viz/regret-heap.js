// Accept orders by deadline, and give up the longest one when a deadline would
// be missed. A greedy choice that may be taken back.
import { Recorder, inputError } from "./engine.js";

const W = 760;
const H = 330;
const L = 30;
const R = 740;

export default {
  title: "Accept now, regret later",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "just accepted"],
    ["warn", "too late"],
    ["ghost", "given up"],
    ["done", "kept"],
  ],
  code: ["sort by deadline", "for each order:", "  accept it (into the heap)", "  clock += its days", "  if clock > its deadline:", "    give up the LONGEST one", "    clock -= its days", "return how many are left"],
  runLabel: "Run",
  fields: [{ name: "orders", label: "Orders (days:deadline)", value: "3:4, 4:8, 2:9, 2:10, 5:13", size: 28 }],

  setup(params) {
    const orders = String(params.orders ?? "")
      .split(/[,;]+/)
      .map((s) => s.match(/(\d+)\s*[:x/]\s*(\d+)/))
      .filter(Boolean)
      .map((m) => ({ d: Number(m[1]), due: Number(m[2]) }))
      .filter((o) => o.d >= 1 && o.d <= 15 && o.due <= 30)
      .slice(0, 8)
      .sort((a, b) => a.due - b.due || a.d - b.d)
      .map((o, i) => ({ ...o, id: i }));
    if (!orders.length) throw inputError("Type orders such as 3:4, 4:8. First the days of work, then the deadline (up to 30).");
    const far = Math.max(...orders.map((o) => o.due), 10) + 3;
    const X = (t) => L + (t * (R - L)) / far;
    const kept = [];
    const gone = [];
    let states = {};
    let due = null;
    let clock = 0;
    let marked = null;
    const rec = new Recorder(() => {
      const scene = [];
      for (let t = 0; t <= far; t += far > 20 ? 5 : 1) scene.push({ k: "text", id: `t${t}`, x: X(t), y: 150, text: String(t), anchor: "middle", variant: "muted", size: 12 });
      scene.push({ k: "text", id: "lab", x: L, y: 46, text: "days of work, one order after the other", anchor: "start", variant: "muted", size: 13 });
      let t = 0;
      kept.forEach((o) => {
        const w = X(t + o.d) - X(t);
        scene.push({ k: "node", id: `o${o.id}`, shape: "rect", x: X(t) + w / 2, y: 96, w: w - 3, h: 50, label: `${o.d}`, state: states[o.id] || "done" });
        t += o.d;
      });
      if (due !== null) {
        scene.push({ k: "edge", id: "due", x1: X(due), y1: 56, x2: X(due), y2: 138, dashed: true, state: "compare" });
        scene.push({ k: "text", id: "duet", x: X(due), y: 28, text: `due on ${due}`, anchor: "middle", state: "compare", size: 14 });
      }
      scene.push({ k: "text", id: "heapt", x: L, y: 196, text: "heap, longest first", anchor: "start", variant: "muted", size: 13 });
      [...kept].sort((a, b) => b.d - a.d).forEach((o, i) => scene.push({ k: "node", id: `h${o.id}`, x: L + 24 + i * 52, y: 230, r: 19, label: String(o.d), state: o === marked ? "warn" : i === 0 ? "path" : undefined }));
      scene.push({ k: "text", id: "gonet", x: 480, y: 196, text: "given up", anchor: "start", variant: "muted", size: 13 });
      gone.forEach((o, i) => scene.push({ k: "node", id: `o${o.id}`, shape: "rect", x: 504 + i * 46, y: 230, w: 40, h: 34, label: String(o.d), state: "ghost" }));
      return scene;
    });
    const snap = (text, line) => rec.snap(text, { line, panels: [{ label: "Accepted", value: kept.length }, { label: "Busy until", value: clock }] });
    snap("The orders are sorted by deadline. Accept each one for now. If that turns out to be too much, one of them has to go.", 1);
    for (const o of orders) {
      kept.push(o);
      clock += o.d;
      due = o.due;
      states = { [o.id]: clock > o.due ? "warn" : "active" };
      if (clock <= o.due) {
        snap(`${o.d} days of work, due on day ${o.due}. We would be ready on day ${clock}. That is in time.`, 4);
        continue;
      }
      const longest = kept.reduce((a, b) => (b.d >= a.d ? b : a));
      marked = longest;
      snap(`${o.d} days of work, due on day ${o.due}. But we would be ready on day ${clock}. One order has to go. All of them count the same, so give up the one that costs the most time: ${longest.d} days.`, 6);
      kept.splice(kept.indexOf(longest), 1);
      gone.push(longest);
      clock -= longest.d;
      marked = null;
      states = {};
      snap(longest === o ? `That was the new one itself. Everything is as it was before.` : `The number of orders is the same as before this one came. But now we are ready on day ${clock}, earlier than before. More room for whatever comes next.`, 7);
    }
    due = null;
    states = {};
    snap(`${kept.length} ${kept.length === 1 ? "order" : "orders"} in time, and nobody can do more. At every moment we held the largest possible number of orders, in the shortest possible time.`, 8);
    return { state: {}, frames: rec.frames };
  },
};
