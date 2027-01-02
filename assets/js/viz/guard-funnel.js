// A guardrail in front of a million requests. Scores of good and bad requests
// are two bell curves; the threshold and the share of bad requests decide who
// is stopped. With the cascade on, a cheap check runs first, with the numbers
// used on /ai/safety/guardrails/ (catches 99%, errs 5%, 1% of the model's cost).
import { Recorder } from "./engine.js";
import { clamp, label } from "./ml-common.js";

const TOTAL = 1_000_000;
const BASE = [1e-4, 1e-3, 1e-2, 1e-1];
const NAMES = ["1 in 10,000", "1 in 1,000", "1 in 100", "1 in 10"];
const CHEAP = { caught: 0.99, flagged: 0.05, price: 0.01 };
const PRICE = 0.25;

// Area of the bell curve to the right of z (Zelen and Severo's approximation).
function tail(z) {
  if (z < 0) return 1 - tail(-z);
  const t = 1 / (1 + 0.2316419 * z);
  const poly = t * (0.31938153 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429))));
  return (Math.exp((-z * z) / 2) / Math.sqrt(2 * Math.PI)) * poly;
}
const people = (n) => (n >= 10 || n === 0 ? Math.round(n).toLocaleString("en-US") : n.toFixed(1));
const pct = (p) => (p >= 0.001 ? `${(100 * p).toFixed(1)}%` : p >= 1e-6 ? `${Number((100 * p).toPrecision(2))}%` : "under 0.0001%");

const X = (s) => 50 + ((s + 3) / 13) * 660;
const hill = (mu, from) => {
  const pts = [];
  for (let s = Math.max(-3, from ?? -3); s <= 10.001; s += 0.1) pts.push([X(s), 190 - 130 * Math.exp((-(s - mu) * (s - mu)) / 2)]);
  return pts;
};
const closed = (pts) => [[pts[0][0], 190], ...pts, [pts[pts.length - 1][0], 190]];

export default {
  title: "A million requests, one threshold",
  size: [760, 440],
  layout: "wide",
  legend: [["path", "good requests"], ["compare", "bad requests"], ["active", "threshold"], ["done", "a flag that is right"]],
  fields: [
    { name: "mode", label: "Checks", type: "select", value: "one", options: [{ value: "one", label: "One check on everything" }, { value: "cascade", label: "Cheap check first" }] },
    { name: "base", label: "Bad requests", type: "range", min: 0, max: 3, step: 1, value: 0, live: true, format: (v) => NAMES[v] },
    { name: "threshold", label: "Threshold", type: "range", min: 0, max: 6, step: 0.1, value: 2.3, live: true, format: (v) => v.toFixed(1) },
    { name: "skill", label: "Skill of the check", type: "range", min: 1, max: 6, step: 0.5, value: 4, live: true, format: (v) => v.toFixed(1) },
  ],
  setup(params) {
    const base = BASE[Number(params.base)] ?? 1e-4;
    const t = Number(params.threshold);
    const d = Number(params.skill);
    const cascade = params.mode === "cascade";
    const bad = TOTAL * base;
    const good = TOTAL - bad;
    let reachGood = good;
    let reachBad = bad;
    let cost = PRICE;
    if (cascade) {
      reachGood *= CHEAP.flagged;
      reachBad *= CHEAP.caught;
      cost = CHEAP.price + (PRICE * (reachGood + reachBad)) / TOTAL;
    }
    const wrong = reachGood * tail(t);
    const right = reachBad * tail(t - d);
    const missed = bad - right;
    const share = right / (right + wrong || 1);
    const rec = new Recorder(({ stage }) => {
      const out = [
        { k: "path", id: "axis", points: [[X(-3), 190], [X(10), 190]], state: "muted" },
        { k: "path", id: "g", points: hill(0), state: "path", width: 2 },
        { k: "path", id: "b", points: hill(d), state: "compare", width: 2 },
        label("gl", X(0) - 62, 74, "good requests", { anchor: "end", size: 12 }),
        label("bl", X(d) + 62, 74, "bad requests", { anchor: "start", size: 12 }),
        label("ax", X(3.5), 208, "score given by the check, from harmless to harmful (each hill drawn at the same height)", { size: 11, variant: "muted" }),
      ];
      if (stage >= 1) {
        out.push({ k: "path", id: "gf", points: closed(hill(0, t)), closed: true, fill: true, state: "path" });
        out.push({ k: "path", id: "bf", points: closed(hill(d, t)), closed: true, fill: true, state: "compare" });
        out.push({ k: "path", id: "th", points: [[X(t), 40], [X(t), 196]], state: "active", width: 3 });
        out.push(label("thl", clamp(X(t), 90, 680), 28, "flagged from here on →", { size: 12 }));
      }
      if (stage >= 2) {
        const box = (i, title, value, state) => {
          const x = 30 + i * 178;
          out.push({ k: "box", id: `b${i}`, x, y: 234, w: 166, h: 62, state });
          out.push(label(`bt${i}`, x + 10, 252, title, { anchor: "start", size: 11, variant: "muted" }));
          out.push(label(`bv${i}`, x + 10, 277, value, { anchor: "start", size: 19 }));
        };
        box(0, "good people stopped", people(wrong), "compare");
        box(1, "attacks stopped", people(right), "done");
        box(2, "attacks missed", people(missed), "compare");
        box(3, "flags that are right", pct(share), "active");
        out.push(label("dt", 30, 324, "Of every 100 people it stops: teal did something wrong, rose did nothing", { anchor: "start", size: 12 }));
        const k = Math.round(100 * share);
        for (let i = 0; i < 100; i++) out.push({ k: "dot", id: `p${i}`, x: 40 + (i % 50) * 14, y: 348 + Math.floor(i / 50) * 18, r: 5, state: i < k ? "done" : "compare" });
        out.push(label("cost", 30, 402, `Cost: ${pct(cost)} of running the model${cascade ? ` (the good check sees ${people(reachGood + reachBad)} requests instead of ${people(TOTAL)})` : ""}`, { anchor: "start", size: 12 }));
      }
      return out;
    });
    const panels = [
      { label: "requests", value: "1,000,000" },
      { label: "of them bad", value: people(bad) },
      { label: "catches", value: pct(right / bad) },
      { label: "stops good people", value: pct(wrong / good) },
    ];
    rec.snap(`${cascade ? "A cheap check has already waved most requests through, and the good check scores the rest." : "The check gives every request a score."} Good and bad requests form two hills. The further apart they are, the more skilled the check.`, { stage: 0, panels: panels.slice(0, 2) });
    rec.snap(`Everything right of the threshold is flagged: ${pct(tail(t - d))} of the bad requests it sees and ${pct(tail(t))} of the good ones.`, { stage: 1, panels: panels.slice(0, 2) });
    rec.snap(
      share < 0.5
        ? `Only ${pct(share)} of the flags are right. The check sees ${Math.round(reachGood / reachBad).toLocaleString("en-US")} good requests for every bad one${cascade ? ", even after the cheap check" : ""}, so a thin slice of the good hill outnumbers the attacks.`
        : `${pct(share)} of the flags are right, and ${people(missed)} of ${people(bad)} attacks are missed.`,
      { stage: 2, panels },
    );
    return { frames: rec.frames };
  },
};
