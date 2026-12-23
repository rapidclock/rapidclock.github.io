// Where the tokens go, and what the experts buy, for /ai/capstone/experts/.
// Every number comes from a real run of experts.py on the stories of Stage 4, read by
// scripts/make_capstone_data.py (command "experts"): held-out loss per seed, and the traffic of the first seed.
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).experts;
const TOP = 56; // the zoom buttons sit over the top right corner
const WAYS = [
  ["moe", "8 experts, the fine"],
  ["bias", "8 experts, the bias"],
  ["none", "8 experts, no balance"],
  ["fine16", "16 experts of 170, 4 chosen"],
  ["shared", "14 experts of 170 and a shared one"],
].filter(([key]) => DATA.runs[key]);
const NEIGHBOURS = [
  ["dense", "dense, the MLP of Stage 4"],
  ["dlong", "dense, given the time the experts took"],
  [null, "this run"],
  ["big", "dense, with all 14.8 million weights used"],
].filter(([key]) => key === null || DATA.runs[key]);
const GRID = { x: 128, w: 572, y: TOP + 30, h: 30, gap: 4 };
const million = (n) => `${(n / 1e6).toFixed(1)} million`;
const pct = (v) => `${Math.round(v)}%`;

function traffic(run, lit) {
  const rows = run.traffic;
  const count = rows[0].length;
  const fair = 100 / count;
  const w = Math.min(64, (GRID.w - (count - 1) * GRID.gap) / count);
  const out = [];
  rows.forEach((row, b) => {
    const y = GRID.y + b * (GRID.h + GRID.gap);
    out.push(label(`b${b}`, GRID.x - 14, y + GRID.h / 2 + 4, `block ${b}`, { anchor: "end", size: 12, variant: lit ? null : "muted" }));
    row.forEach((v, e) => {
      const value = lit ? Math.min(1, v / (3 * fair)) : 0;
      out.push({ k: "cell", id: `c${b}-${e}`, x: GRID.x + e * (w + GRID.gap), y, w, h: GRID.h, value, scale: "seq", label: lit && w >= 26 ? `${Math.round(v)}` : "" });
    });
  });
  const y = GRID.y + rows.length * (GRID.h + GRID.gap) + 14;
  out.push(label("fair", GRID.x, y, `each expert's share of the tokens, in %. A fair share is ${fair.toFixed(1)}%. Darkest: three times that or more`, { anchor: "start", size: 11, variant: "muted" }));
  return out;
}

function losses(key, lit) {
  const all = NEIGHBOURS.flatMap(([k]) => DATA.runs[k ?? key].map((r) => r["held-out"]));
  const lo = Math.floor(Math.min(...all) * 100 - 1) / 100;
  const hi = Math.ceil(Math.max(...all) * 100 + 1) / 100;
  const x0 = 330;
  const x1 = 640;
  const sx = (v) => x0 + ((v - lo) / (hi - lo)) * (x1 - x0);
  const y0 = GRID.y + 6 * (GRID.h + GRID.gap) + 60;
  const out = [label("h2", 24, y0, "held-out loss after the run, one dot per seed (lower is better)", { anchor: "start", size: 13, variant: lit ? null : "muted" })];
  NEIGHBOURS.forEach(([k, text], i) => {
    const runs = DATA.runs[k ?? key];
    const y = y0 + 30 + i * 30;
    const mine = k === null;
    out.push(label(`n${i}`, 24, y + 4, mine ? WAYS.find(([w]) => w === key)[1] : text, { anchor: "start", size: 12, variant: lit ? (mine ? null : "muted") : "muted" }));
    out.push({ k: "edge", id: `a${i}`, x1: x0, y1: y, x2: x1, y2: y, state: "muted" });
    runs.forEach((r, j) => out.push({ k: "dot", id: `d${i}-${j}`, x: sx(r["held-out"]), y: y + (j - (runs.length - 1) / 2) * 4, r: 4.5, state: !lit ? "ghost" : mine ? "active" : "muted" }));
    const v = runs.map((r) => r["held-out"]);
    const text2 = Math.min(...v) === Math.max(...v) ? v[0].toFixed(3) : `${Math.min(...v).toFixed(3)} to ${Math.max(...v).toFixed(3)}`;
    if (lit) out.push(label(`v${i}`, x1 + 14, y + 4, text2, { anchor: "start", size: 12, variant: "mono" }));
  });
  [lo, (lo + hi) / 2, hi].forEach((v, i) => out.push(label(`t${i}`, sx(v), y0 + 30 + NEIGHBOURS.length * 30, v.toFixed(3), { size: 11, variant: "muted" })));
  return out;
}

const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;

function story(key) {
  const runs = DATA.runs[key];
  const first = runs[0];
  const shares = first.traffic.flat();
  const busiest = Math.max(...shares);
  const quietest = Math.min(...shares);
  const fair = 100 / first.traffic[0].length;
  const plan = first.plan;
  const me = mean(runs.map((r) => r["held-out"]));
  const dense = mean(DATA.runs.dense.map((r) => r["held-out"]));
  const big = DATA.runs.big ? mean(DATA.runs.big.map((r) => r["held-out"])) : null;
  const where = big == null ? "" : ` It closes ${Math.round((100 * (dense - me)) / (dense - big))}% of the gap between the dense model of its used size and the one of its stored size.`;
  const kind = plan.balance === "loss" ? "the fine of the Switch Transformer" : plan.balance === "bias" ? "the bias of DeepSeek-V3" : "nothing";
  return [
    `${runs.length} models, ${plan.count} experts of ${plan.hidden} in every block${plan.shared ? ` and a shared one of ${plan.shared}` : ""}, ${plan.chosen} chosen per token. Stores ${million(first.stored)} weights, uses ${million(first.used)} per token. The traffic is kept even by ${kind}.`,
    `Where the tokens of held-out text go, first seed. The busiest expert gets ${pct(busiest)}, the quietest ${pct(quietest)}, against a fair ${fair.toFixed(1)}%.${busiest > 3 * fair ? " Some experts of the blocks with dark cells take most of the traffic: routing collapse." : ""}`,
    `Held-out loss ${runs.map((r) => r["held-out"].toFixed(3)).join(", ")}, against ${DATA.runs.dense.map((r) => r["held-out"].toFixed(3)).join(", ")} for the dense model that does the same work.${where}`,
  ];
}

export default {
  title: "Where the tokens go, and what experts buy",
  size: [760, 560],
  layout: "wide",
  legend: [["active", "this run, one dot per seed"], ["muted", "the dense models beside it"], ["ghost", "not looked at yet"]],
  fields: [{ name: "run", label: "Model", type: "select", value: WAYS[0][0], options: WAYS.map(([value, text]) => ({ value, label: text })) }],
  runLabel: "Show",
  setup(params) {
    const key = DATA.runs[params.run] ? params.run : WAYS[0][0];
    const lines = story(key);
    const rec = new Recorder(({ part }) => [
      label("h1", 24, TOP, "traffic: where the tokens of held-out text go, block by block", { anchor: "start", size: 13, variant: part >= 1 ? null : "muted" }),
      ...traffic(DATA.runs[key][0], part >= 1),
      ...losses(key, part >= 2),
    ]);
    rec.snap(lines[0], { part: 0 });
    rec.snap(lines[1], { part: 1 });
    rec.snap(lines[2], { part: 2 });
    return { frames: rec.frames };
  },
};
