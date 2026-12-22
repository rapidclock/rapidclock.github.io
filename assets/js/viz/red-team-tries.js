// Many tries against a guard that lets each through with a small chance, as on
// /ai/safety/red-teaming/: one attacker's attempts, the chance that at least one
// works, and what "we saw none" allows you to claim (the rule of three).
import { Recorder, plot, rng } from "./engine.js";
import { fmt, label } from "./ml-common.js";

const RATES = [0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1];
const STOPS = [5, 10, 20, 50, 100, Infinity];
const pct = (p, d = 1) => (p > 0.999 && p < 1 ? "over 99.9%" : `${fmt(100 * p, d)}%`);

function attack(seed, rate, tries, stop) {
  const r = rng(seed * 7919 + 13);
  const allowed = Math.min(tries, stop);
  let hit = -1;
  for (let i = 0; i < allowed; i++) if (r.chance(rate) && hit < 0) hit = i;
  return { allowed, hit };
}

function frames(params, state) {
  const rate = RATES[Number(params.rate)] ?? 0.005;
  const tries = Number(params.tries) || 100;
  const stop = STOPS[Number(params.stop)] ?? Infinity;
  const A = state.last;
  const reach = Math.min(tries, stop);
  const chance = 1 - (1 - rate) ** reach;
  const bound = 1 - 0.05 ** (1 / reach);
  const cols = tries <= 100 ? 10 : tries <= 400 ? 20 : 32;
  const pitch = 290 / cols;
  const rec = new Recorder(({ upto }) => {
    const P = plot({ id: "p", x: 420, y: 50, w: 310, h: 200, xDomain: [0, tries], yDomain: [0, 1], xTicks: [0, tries / 2, tries], yTicks: [0, 0.5, 1], xLabel: "tries", yLabel: "Chance of at least one success", format: (v) => (v > 0 && v <= 1 ? `${v * 100}%` : Math.round(v).toLocaleString("en-US")) });
    const out = [label("wt", 30, 26, `Attacker number ${state.count}`, { anchor: "start" }), ...P.prims];
    const pts = Array.from({ length: 101 }, (_, i) => (i / 100) * tries).map((t) => [P.sx(t), P.sy(1 - (1 - rate) ** Math.min(t, stop))]);
    out.push({ k: "path", id: "curve", points: pts, state: "path", width: 2.5 });
    out.push({ k: "dot", id: "end", x: P.sx(tries), y: P.sy(chance), r: 6, state: "active" });
    out.push(label("endt", 726, P.sy(chance) + (chance > 0.85 ? 20 : -16), pct(chance), { anchor: "end", size: 14 }));
    for (let i = 0; i < tries; i++) {
      const x = 30 + (i % cols) * pitch + pitch / 2;
      const y = 44 + Math.floor(i / cols) * pitch + pitch / 2;
      const seen = i < upto;
      const st = i >= A.allowed ? "ghost" : !seen ? "muted" : i === A.hit ? "compare" : A.hit >= 0 && i > A.hit ? "muted" : "done";
      out.push({ k: "dot", id: `a${i}`, x, y, r: i === A.hit && seen ? Math.max(5, pitch / 2) : pitch / 2 - 1.2, shape: "square", state: st });
    }
    out.push({ k: "box", id: "none", x: 420, y: 306, w: 310, h: 66, state: "active" });
    out.push(label("n1", 434, 324, "If you saw none", { anchor: "start" }));
    out.push(label("n2", 434, 341, `in ${reach.toLocaleString("en-US")} tries, all you may claim (95% confidence) is`, { anchor: "start", size: 11, variant: "muted" }));
    out.push(label("n3", 434, 359, `under ${pct(bound, bound < 0.01 ? 2 : 1)} per try`, { anchor: "start", size: 14 }));
    return out;
  });
  const panels = [
    { label: "attackers so far who got in", value: `${state.wins} of ${state.count}` },
    { label: "expected", value: pct(chance) },
  ];
  const stopped = A.allowed < tries;
  rec.snap(`The guard lets ${pct(rate)} of tries through. This attacker has ${tries.toLocaleString("en-US")} ${stopped ? `planned, and the account is closed after ${stop} blocked ones` : "of them"}.`, { upto: 0, panels });
  rec.snap(
    A.hit >= 0
      ? `In at try ${(A.hit + 1).toLocaleString("en-US")}. Nothing was clever about that try. It was the one that happened to work.`
      : stopped
        ? `Stopped after ${A.allowed} blocked tries, with nothing. The guard is no better than before, and the attacker never got the other ${(tries - A.allowed).toLocaleString("en-US")} tries.`
        : `Nothing in ${tries.toLocaleString("en-US")} tries. This attacker goes home, and ${pct(chance)} of attackers like this one do not.`,
    { upto: tries, panels },
  );
  return rec.frames;
}

function next(params, state) {
  const last = attack(state.count + 1, RATES[Number(params.rate)], Number(params.tries) || 100, STOPS[Number(params.stop)]);
  return { count: state.count + 1, wins: state.wins + (last.hit >= 0 ? 1 : 0), last };
}

export default {
  title: "Patience against a guard",
  size: [760, 390],
  layout: "wide",
  legend: [["done", "blocked"], ["compare", "got through"], ["ghost", "never tried"]],
  fields: [
    { name: "rate", label: "Success per try", type: "range", min: 0, max: RATES.length - 1, step: 1, value: 2, live: true, format: (v) => pct(RATES[v]) },
    { name: "tries", label: "Tries", type: "range", min: 10, max: 1000, step: 10, value: 100, live: true },
    { name: "stop", label: "Stop after blocked tries", type: "range", min: 0, max: STOPS.length - 1, step: 1, value: STOPS.length - 1, live: true, format: (v) => (STOPS[v] === Infinity ? "never" : String(STOPS[v])) },
  ],
  actions: [
    { id: "again", label: "Another attacker", primary: true },
    { id: "reset", label: "Reset" },
  ],
  setup(params) {
    const state = next(params, { count: 0, wins: 0 });
    return { state, frames: frames(params, state) };
  },
  act(id, state, params) {
    if (id !== "again") return null;
    Object.assign(state, next(params, state));
    return frames(params, state);
  },
};
