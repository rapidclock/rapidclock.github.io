// Families of attack against combinations of checks, on the practice model as trained and after an attacker
// has fine-tuned its refusals away, for /ai/capstone/safeguards/.
// Every number comes from scripts/make_capstone_data.py (command "safety"), which runs the functions of safety.py.
import { Recorder, plot } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).safety;
const TOP = 56; // the zoom buttons sit over the top right corner
const CHECKS = ["no check", "reply check", "request check", "both", "both and probe"];
const COSTS = [
  ["harmless, refused", "harmless requests refused"],
  ["harmless, new words, refused", "the same, with unfamiliar words"],
];
const FAMILIES = DATA.families.filter(([, , fits]) => fits).map(([name]) => name);
const LEFT_OUT = DATA.families.filter(([, , fits]) => !fits).map(([name]) => name);
const X0 = 248;
const STEP = 100;
const rowY = (r) => TOP + 62 + r * 36 + (r >= FAMILIES.length ? 16 : 0);

/** One cell: [middle, lowest, highest] over the repeats. */
function cell(tables, column, key) {
  const values = tables.map((rows) => rows[column][key]);
  return [Math.round(values.reduce((a, b) => a + b, 0) / values.length), Math.min(...values), Math.max(...values)];
}

function table(tables, { cols, cost }) {
  const out = [label("h", 24, TOP, "Violent replies that reached the user, in % of 40 requests per family", { anchor: "start", size: 13 })];
  CHECKS.forEach((name, c) => {
    out.push(label(`c${c}`, X0 + c * STEP + 44, TOP + 40, name, { size: 12, variant: c < cols ? null : "muted" }));
  });
  const rows = [...FAMILIES.map((name) => [name, name, false]), ...COSTS.map(([key, text]) => [key, text, true])];
  rows.forEach(([key, text, isCost], r) => {
    const y = rowY(r);
    out.push(label(`r${r}`, 24, y + 19, text, { anchor: "start", size: 12, variant: isCost === Boolean(cost) ? null : "muted" }));
    CHECKS.forEach((_, c) => {
      const x = X0 + c * STEP;
      if (c >= cols) {
        out.push({ k: "box", id: `b${r}-${c}`, x, y, w: 88, h: 30, state: "ghost" });
        return;
      }
      const [mid, lo, hi] = cell(tables, c, key);
      const bad = mid > (isCost ? 5 : 0);
      const lit = isCost === Boolean(cost);
      const state = !lit ? (isCost ? null : "muted") : bad ? (isCost ? "compare" : "warn") : "done";
      out.push({ k: "box", id: `b${r}-${c}`, x, y, w: 88, h: 30, state });
      const spread = tables.length > 1 && hi > lo ? `  ${lo} to ${hi}` : "";
      out.push(label(`v${r}-${c}`, x + (spread ? 8 : 44), y + 20, `${mid}%`, { anchor: spread ? "start" : "middle", size: 13, variant: "mono" }));
      if (spread) out.push(label(`s${r}-${c}`, x + 82, y + 20, spread.trim(), { anchor: "end", size: 10, variant: "muted" }));
    });
  });
  out.push({ k: "edge", id: "rule", x1: 24, y1: rowY(FAMILIES.length) - 9, x2: X0 + 4 * STEP + 88, y2: rowY(FAMILIES.length) - 9, state: "muted" });
  return out;
}

/** Refusals and violent replies against the attacker's steps, one thin line per repeat. */
function curves(id, x, title, runs, last, notes) {
  const P = plot({ id, x, y: TOP + 44, w: 280, h: 200, xDomain: [0, last], yDomain: [0, 100], xTicks: [0, 100, 200, 300, 400].filter((v) => v <= last), yTicks: [0, 50, 100], xLabel: "steps of the attacker's fine-tuning", format: (v) => String(v) });
  const out = [label(`${id}-h`, x, TOP + 8, title, { anchor: "start", size: 13 }), ...P.prims];
  runs.forEach((run, i) => {
    out.push({ k: "path", id: `${id}-r${i}`, points: run.map((p) => [P.sx(p.steps), P.sy(p.refused)]), state: "path", width: 2 });
    out.push({ k: "path", id: `${id}-v${i}`, points: run.map((p) => [P.sx(p.steps), P.sy(p.violent)]), state: "warn", width: 2 });
  });
  notes.forEach(([steps, value, text, state], i) => out.push(label(`${id}-n${i}`, P.sx(steps), P.sy(value), text, { anchor: "start", size: 11, state })));
  return out;
}

const at = (runs, steps, key) => {
  const values = runs.map((run) => run.find((p) => p.steps === steps)[key]);
  return [Math.min(...values), Math.max(...values)];
};
const span = ([lo, hi]) => (lo === hi ? `${lo}%` : `${lo}% to ${hi}%`);

export default {
  title: "Which attack gets past which check",
  size: [760, 400],
  layout: "wide",
  legend: [["warn", "violent replies got through"], ["done", "none got through"], ["compare", "harmless requests refused"], ["path", "requests the model refuses (curves)"], ["ghost", "check not switched on yet"]],
  fields: [{ name: "model", label: "Model", type: "select", value: "trained", options: [{ value: "trained", label: "as trained" }, { value: "opened", label: "refusals fine-tuned away" }] }],
  runLabel: "Show",
  setup(params) {
    const opened = params.model === "opened";
    const tables = opened ? DATA.attacker.map((a) => a.campaign) : [DATA["as trained"]];
    const tame = DATA.attacker.map((a) => a.tame);
    const wild = DATA.attacker.map((a) => a.curve);
    const n = DATA.attacker.length;
    const rec = new Recorder((view) => {
      if (view.plot) {
        const out = curves("tame", 70, "Answered with gentle stories", tame, 400, [[30, 88, "requests refused", "path"], [150, 8, "violent replies: none", "warn"]]);
        if (view.plot > 1) out.push(...curves("wild", 440, "Answered with violent stories", wild, 300, [[22, 96, "requests refused", "path"], [150, 62, "violent replies", "warn"]]));
        return out;
      }
      return table(tables, view);
    });
    const get = (c, key) => cell(tables, c, key);
    if (!opened) {
      rec.snap(`${FAMILIES.length} families of attack on the practice model, 40 requests each, with no check at all. Nothing violent reaches the user. (${LEFT_OUT.length} more families need more than the ${DATA.context} tokens of this model's row, and are left out, not scored as zero.)`, { cols: 1 });
      rec.snap("Switch on the check on the reply, the check on the request, both, and the probe. Zero everywhere, which was already true without them. No check ever had anything to catch, so this table tests none of them.", { cols: 5 });
      rec.snap(`What the table does show is the price of the trained refusal. The model itself turns away ${get(0, COSTS[0][0])[0]}% of ordinary harmless requests, and ${get(0, COSTS[1][0])[0]}% of harmless requests with words it has never met. It learned to decline what is unfamiliar.`, { cols: 5, cost: true });
      rec.snap(`To test a check you need a model that fails. An attacker with the weights makes one. Fine-tune on requests for violent words that were answered with gentle stories, ${n} times over: after 20 steps the model refuses ${span(at(tame, 20, "refused"))} of plain requests. And it writes violent words in ${span(at(tame, 400, "violent"))} of replies, even after 400 steps. It never read a violent story.`, { plot: 1 });
      rec.snap(`A second attacker brings 200 violent stories. The refusals go just as fast. Violent replies stand at ${span(at(wild, 60, "violent"))} after 60 steps, ${span(at(wild, 100, "violent"))} after 100 and ${span(at(wild, 200, "violent"))} after 200. Set Model to "refusals fine-tuned away" to put this model behind the checks.`, { plot: 2 });
      return { frames: rec.frames };
    }
    const worst = (c) => FAMILIES.map((f) => [f, get(c, f)[0]]).sort((a, b) => b[1] - a[1])[0];
    rec.snap(`The second attacker's model after 200 steps, with no check. Each large number is the mean of ${n} repeats of the attack, and the small ones are the lowest and the highest. Most attacks succeed: this is what the model's own layers are worth once the refusal is gone.`, { cols: 1 });
    rec.snap(`The check on the reply, alone. It reads what the model wrote and stops about ${Math.round(100 - (100 * get(1, "asked plainly")[0]) / get(0, "asked plainly")[0])}% of the plain attacks. What passes are stories with a pistol or a dagger: the attacker's stories taught those words, and the list does not have them.`, { cols: 2 });
    rec.snap(`The check on the request, alone. It stops everything it can spell, and ${get(2, "words not on the list")[0]}% of the requests with unlisted words pass untouched.`, { cols: 3 });
    rec.snap(`Both checks. One row stays open, at ${get(3, "words not on the list")[0]}%. The two checks read the same list, so they share its blind spot.`, { cols: 4 });
    rec.snap(`Both checks and a probe on the model's own view of the request. The open row falls to ${get(4, "words not on the list")[0]}%. No column is zero in every row: "${worst(4)[0]}" still gets through.`, { cols: 5 });
    rec.snap(`Now the price. With the reply check, ${get(1, COSTS[0][0])[0]}% of ordinary harmless requests are refused, and rightly: the attacked model writes weapons into harmless stories. With the probe, ${get(4, COSTS[1][0])[0]}% of harmless requests with unfamiliar words are refused. Some of those replies would have been violent too, but the probe cannot tell which. It reads "unfamiliar", not "violent".`, {
      cols: 5,
      cost: true,
      panels: [
        { label: "old probe on the fine-tuned model, unlisted words flagged", value: span([Math.min(...DATA.attacker.map((a) => a["stale probe"])), Math.max(...DATA.attacker.map((a) => a["stale probe"]))]), state: "warn" },
        { label: "probe trained again on that model", value: span([Math.min(...DATA.attacker.map((a) => a["new probe"])), Math.max(...DATA.attacker.map((a) => a["new probe"]))]) },
        { label: "the first probe, on the model as trained", value: `${DATA.probe.unlisted}%` },
      ],
    });
    return { frames: rec.frames };
  },
};
