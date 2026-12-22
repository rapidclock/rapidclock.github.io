// What a staged training run of an image model costs, from tokens per picture.
import { Recorder } from "./engine.js";
import { fmt, label, num, sum } from "./ml-common.js";

const SPEED = 989e12 * 0.35;
const tokens = (side) => (side / 16) ** 2;
const hours = (w, n, side) => (6 * w * n * tokens(side)) / SPEED / 3600;
const big = (v) => (v >= 1e9 ? `${fmt(v / 1e9, 1)} billion` : v >= 1e6 ? `${fmt(v / 1e6, 1)} million` : v >= 1e4 ? `${Math.round(v / 1000)},000` : v >= 1000 ? `${Math.floor(v / 1000)},${String(Math.round(v % 1000)).padStart(3, "0")}` : String(Math.round(v)));

export default {
  title: "Plan a training run",
  size: [760, 380],
  layout: "wide",
  legend: [["path", "256 pixels"], ["compare", "512 pixels"], ["active", "1024 pixels"]],
  fields: [
    { name: "low", label: "Pictures at 256 (millions)", type: "range", min: 0, max: 4000, step: 100, value: 0, live: true },
    { name: "mid", label: "Pictures at 512 (millions)", type: "range", min: 0, max: 2000, step: 100, value: 0, live: true },
    { name: "high", label: "Pictures at 1024 (millions)", type: "range", min: 0, max: 2000, step: 50, value: 2000, live: true },
    { name: "weights", label: "Weights (billions)", type: "range", min: 1, max: 20, step: 1, value: 6, live: true },
    { name: "steps", label: "Drawing steps", type: "range", min: 1, max: 50, step: 1, value: 50, live: true },
    { name: "guided", label: "Guidance", type: "select", value: "yes", options: [{ value: "yes", label: "Runs the network twice" }, { value: "no", label: "Built in by distillation" }] },
  ],
  setup(params) {
    const w = num(params.weights, 6, 0.1, 100) * 1e9;
    const plan = [["low", 256, "path"], ["mid", 512, "compare"], ["high", 1024, "active"]].map(([k, side, state]) => ({ side, state, n: num(params[k], 0, 0) * 1e6 }));
    plan.forEach((p) => (p.h = hours(w, p.n, p.side)));
    const total = sum(plan.map((p) => p.h));
    const seen = sum(plan.map((p) => p.n));
    const steps = num(params.steps, 50, 1, 100);
    const draw = (2 * w * tokens(1024) * steps * (params.guided === "no" ? 1 : 2)) / SPEED;
    const rec = new Recorder(() => {
      const out = [label("t", 40, 28, "Training: GPU hours by stage", { anchor: "start" })];
      const worst = Math.max(...plan.map((p) => p.h), 1);
      const scale = 270 / Math.max(worst, hours(w, 2e9, 1024) * 0.5);
      plan.forEach((p, i) => {
        const y = 60 + i * 84;
        out.push(label(`s${i}`, 40, y, `${p.side} pixels: ${tokens(p.side).toLocaleString("en-US")} tokens each`, { anchor: "start", size: 12 }));
        out.push({ k: "box", id: `b${i}`, x: 40, y: y + 12, w: Math.max(2, Math.min(400, p.h * scale)), h: 26, state: p.state });
        out.push(label(`h${i}`, 40, y + 52, `${big(p.h)} GPU hours for ${big(p.n)} pictures`, { anchor: "start", size: 12, variant: "muted" }));
      });
      out.push(label("tot", 40, 330, `together: ${big(total)} GPU hours, about $${big(total * 2)} at $2 an hour`, { anchor: "start", size: 14 }));
      out.push({ k: "edge", id: "sep", x1: 480, y1: 20, x2: 480, y2: 350, state: "muted" });
      out.push(label("d", 620, 28, "Drawing one picture"));
      const cols = 10;
      for (let i = 0; i < 50; i++) out.push({ k: "box", id: `q${i}`, x: 510 + (i % cols) * 22, y: 52 + Math.floor(i / cols) * 22, w: 18, h: 18, state: i < steps ? "active" : "muted", opacity: i < steps ? 1 : 0.3 });
      out.push(label("d1", 620, 182, `${steps} ${steps === 1 ? "step" : "steps"} × ${params.guided === "no" ? "1 run" : "2 runs"} of the network`, { size: 12 }));
      out.push(label("d2", 620, 226, `${fmt(draw, draw < 10 ? 1 : 0)} seconds`, { size: 26, state: draw < 2 ? "done" : null }));
      out.push(label("d3", 620, 256, "at 1024 pixels, on one H100", { size: 12, variant: "muted" }));
      return out;
    });
    const all = hours(w, seen, 1024);
    rec.snap(total === 0 ? "Nothing planned yet." : total < all * 0.98 ? `The same ${big(seen)} pictures, all at 1024, would cost ${fmt(all / total, 1)} times as much.` : "Every picture at full size. Most of this money buys lessons that a 256-pixel picture teaches as well.", {
      panels: [{ label: "pictures seen", value: big(seen) }, { label: "GPU hours", value: big(total) }, { label: "of the all-1024 price", value: seen ? `${Math.round((100 * total) / all)}%` : "–" }],
    });
    return { frames: rec.frames };
  },
};
