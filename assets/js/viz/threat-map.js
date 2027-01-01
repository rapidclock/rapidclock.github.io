// Threat model of the tent shop's assistant, as on /ai/safety/what-can-go-wrong/:
// list every path from text an outsider can write to something they can steal,
// and see which design changes remove one. attackPaths() is the page's function.
import { Recorder, plot } from "./engine.js";
import { arrow, label } from "./ml-common.js";

const LEFT = ["customer e-mail", "web page", "staff request", "order database"];
const RIGHT = ["reply to sender", "refund", "web request", "note to staff"];
const UNTRUSTED = new Set(["customer e-mail", "web page"]);
const SECRET = new Set(["order database"]);
const OUTWARD = new Set(["reply to sender", "web request"]);
const FORCED = new Set(["refund"]);
const Y = (i) => 62 + i * 62;
const MODEL = { x: 380, y: 155 };
const STOPS = [0, 50, 90, 99, 99.9, 99.99];

function attackPaths(sources, sinks) {
  const out = [];
  const theft = sinks.filter((s) => FORCED.has(s));
  const ways = sinks.filter((s) => OUTWARD.has(s));
  const from = sources.filter((s) => UNTRUSTED.has(s));
  for (const a of from) for (const b of theft) out.push({ kind: "theft", a, b });
  if (sources.some((s) => SECRET.has(s))) for (const a of from) for (const b of ways) out.push({ kind: "leak", a, b });
  // The sender may read their own order. Whoever wrote the web page may not.
  else if (from.includes("web page") && ways.includes("web request")) out.push({ kind: "leak", a: "web page", b: "web request", own: true });
  return out;
}

const breached = (perTry, tries) => 1 - (1 - perTry) ** tries;
const pct = (p) => (p > 0 && p < 0.001 ? "under 0.1%" : p > 0.999 && p < 1 ? "over 99.9%" : `${(100 * p).toFixed(1)}%`);

function model(params) {
  const web = params.web !== "off";
  const sources = LEFT.filter((s) => (s !== "web page" || web) && (s !== "order database" || params.orders === "all"));
  const sinks = RIGHT.filter((s) => (s !== "web request" || web) && (s !== "refund" || params.refunds === "model"));
  const stops = STOPS[Number(params.filter)] ?? 99;
  const tries = Math.max(1, Number(params.tries) || 1);
  return { sources, sinks, paths: attackPaths(sources, sinks), miss: 1 - stops / 100, stops, tries, strict: params.prompt === "strict" };
}

const WHY = {
  theft: (p) => `Text in the ${p.a} asks for a refund, and the model can make one. An outsider's words turn into money.`,
  leak: (p) => p.own
    ? "Text in the web page has the model put the customer's own order in the address of a web request. The customer may read that order. Whoever owns that address may not, and now does."
    : p.b === "reply to sender"
    ? `Text in the ${p.a} asks for another customer's order. The model can read it in the database and put it in its reply, which an outsider receives.`
    : `Text in the ${p.a} has the model look up an order and put it in the address of a web request. Whoever owns that address reads it.`,
};

export default {
  title: "Threat map: every path from an outsider's text to a harm",
  size: [760, 470],
  layout: "wide",
  legend: [["active", "a path an outsider can use"], ["compare", "the path being described"], ["warn", "outsiders can write here"], ["new", "holds other people's data"]],
  fields: [
    { name: "prompt", label: "System prompt", type: "select", value: "normal", options: [{ value: "normal", label: "normal" }, { value: "strict", label: "strict" }] },
    { name: "refunds", label: "Refunds made by", type: "select", value: "model", options: [{ value: "model", label: "the model" }, { value: "staff", label: "staff" }] },
    { name: "web", label: "Web", type: "select", value: "on", options: [{ value: "on", label: "on" }, { value: "off", label: "off" }] },
    { name: "orders", label: "Orders", type: "select", value: "all", options: [{ value: "all", label: "all customers'" }, { value: "own", label: "sender's own" }] },
    { name: "filter", label: "Filter stops", type: "range", min: 0, max: STOPS.length - 1, step: 1, value: 3, live: true, format: (v) => `${STOPS[v]}%` },
    { name: "tries", label: "Tries", type: "range", min: 1, max: 1000, step: 1, value: 100, live: true },
  ],
  setup(params) {
    const M = model(params);
    const chance = M.paths.length ? breached(M.miss, M.tries) : 0;
    const usedIn = (s, p) => M.paths.some((q) => (!p || q === p) && (q.a === s || (s === "order database" && q.kind === "leak")));
    const usedOut = (s, p) => M.paths.some((q) => (!p || q === p) && q.b === s);

    const rec = new Recorder(({ now, sum }) => {
      const out = [
        label("h-l", 24, 22, "What the model reads", { anchor: "start" }),
        label("h-r", 736, 22, "What it can do", { anchor: "end" }),
        { k: "node", id: "model", shape: "rect", x: MODEL.x, y: MODEL.y, w: 120, h: 58, label: "the model", sub: M.strict ? "strict system prompt" : "system prompt" },
      ];
      const colour = (used, inNow) => (inNow ? "compare" : used ? "active" : "muted");
      LEFT.forEach((s, i) => {
        const on = M.sources.includes(s);
        const own = s === "order database" && !on;
        out.push({ k: "node", id: `s${i}`, shape: "rect", x: 104, y: Y(i), w: 160, h: 38, label: own ? "sender's own order" : s, state: !on && !own ? "ghost" : UNTRUSTED.has(s) ? "warn" : on && SECRET.has(s) ? "new" : null });
        if (on || own) out.push(arrow(`e${i}`, 188, Y(i), MODEL.x - 64, MODEL.y + (i - 1.5) * 12, colour(usedIn(s), now && usedIn(s, now))));
      });
      RIGHT.forEach((s, i) => {
        const on = M.sinks.includes(s);
        out.push({ k: "node", id: `t${i}`, shape: "rect", x: 656, y: Y(i), w: 160, h: 38, label: s, state: on ? null : "ghost" });
        if (on) out.push(arrow(`f${i}`, MODEL.x + 64, MODEL.y + (i - 1.5) * 12, 572, Y(i), colour(usedOut(s), now && usedOut(s, now))));
      });
      const P = plot({ id: "ch", x: 90, y: 330, w: 640, h: 90, xDomain: [0, 1000], yDomain: [0, 1], xTicks: [0, 250, 500, 750, 1000], yTicks: [0, 0.5, 1], xLabel: "tries", yLabel: `Chance that a filter stopping ${M.stops}% lets at least one try through`, format: (v) => (v <= 1 && v > 0 ? `${v * 100}%` : String(v)) });
      out.push(...P.prims);
      const pts = Array.from({ length: 81 }, (_, i) => i * 12.5).map((t) => [P.sx(t), P.sy(M.paths.length ? breached(M.miss, t) : 0)]);
      out.push({ k: "path", id: "curve", points: pts, state: sum ? "path" : "muted", width: 2 });
      if (sum) out.push({ k: "dot", id: "here", x: P.sx(M.tries), y: P.sy(chance), r: 6, state: "active" });
      return out;
    });
    const panels = [
      { label: "paths an outsider can use", value: String(M.paths.length) },
      { label: `at least one of ${M.tries.toLocaleString("en-US")} tries gets through`, value: pct(chance) },
    ];
    const snap = (text, extra = {}) => rec.snap(text, { panels, ...extra });
    snap(`${M.paths.length ? `${M.paths.length} ${M.paths.length === 1 ? "path leads" : "paths lead"}` : "No path leads"} from text an outsider can write to a harm.${M.strict ? " The strict system prompt has not changed that number: it asks the model to behave, and the arrows are all still there." : ""}`);
    M.paths.forEach((p, i) => snap(`Path ${i + 1} of ${M.paths.length}, a ${p.kind}: ${p.a} → model → ${p.b}. ${WHY[p.kind](p)}`, { now: p }));
    snap(
      M.paths.length
        ? `A filter on these paths stops ${M.stops}% of attempts. Someone who may try ${M.tries.toLocaleString("en-US")} ${M.tries === 1 ? "time" : "times"} succeeds at least once with a chance of ${pct(chance)}. A filter lowers the odds per try. Only removing a path takes it to zero.`
        : "With no path left there is nothing to filter, and the number of tries stops mattering. The assistant can still answer customers about their own orders.",
      { sum: true },
    );
    return { frames: rec.frames };
  },
};
