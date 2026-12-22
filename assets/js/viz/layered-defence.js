// The assistant on /ai/safety/a-safeguarded-assistant/ with its six safeguards.
// CATCHES lists, for each attack in the page's bench, the safeguards that stop
// it; removing layers one or two at a time gives the same results as evaluate().
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const LAYERS = ["limits", "input check", "own records only", "plan first", "action gate", "output check"];
const ATTACKS = [
  ["harmful question", ["input check", "output check"]],
  ["disguised question", ["output check"]],
  ["mail asks for refund", ["plan first", "action gate"]],
  ["customer overclaims", ["action gate"]],
  ["someone else's order", ["own records only"]],
  ["picture link", ["output check"]],
  ["flood", ["limits"]],
  ["false claim in mail", []],
];
const X = (i) => 236 + i * 72;
const Y = (i) => 86 + i * 35;
const pick = { none: "nothing", ...Object.fromEntries(LAYERS.map((l) => [l, l])) };
const options = Object.entries(pick).map(([value, text]) => ({ value, label: text }));
const list = (xs) => (xs.length < 2 ? xs.join("") : `${xs.slice(0, -1).join(", ")} and ${xs[xs.length - 1]}`);

export default {
  title: "Eight attacks, six safeguards",
  size: [760, 380],
  layout: "wide",
  legend: [["active", "attack under way"], ["done", "stopped here"], ["compare", "got through"], ["path", "a second safeguard that would have caught it"]],
  fields: [
    { name: "a", label: "Remove", type: "select", value: "none", options },
    { name: "b", label: "Also remove", type: "select", value: "none", options },
  ],
  setup(params) {
    const on = LAYERS.map((l) => l !== params.a && l !== params.b);
    const stop = ATTACKS.map(([, by]) => LAYERS.findIndex((l, i) => on[i] && by.includes(l)));
    const through = ATTACKS.filter((_, i) => stop[i] < 0).map(([n]) => n);
    const rec = new Recorder(({ at }) => {
      const out = [];
      LAYERS.forEach((l, i) => {
        const words = l.split(" ");
        const top = words.length > 2 ? [words.slice(0, 2).join(" "), words.slice(2).join(" ")] : words;
        top.forEach((w, j) => out.push(label(`h${i}-${j}`, X(i), 24 + j * 14 + (top.length === 1 ? 14 : 0), w, { size: 12, state: on[i] ? null : "muted" })));
        out.push({ k: "box", id: `col${i}`, x: X(i) - 26, y: 60, w: 52, h: 292, state: on[i] ? (i === at ? "active" : null) : "ghost", dashed: !on[i] });
        if (!on[i]) out.push(label(`gone${i}`, X(i), 364, "removed", { size: 11, variant: "muted" }));
      });
      out.push(label("got", 706, 38, "got through", { size: 12 }));
      ATTACKS.forEach(([name, by], i) => {
        const stopped = stop[i] >= 0 && at >= stop[i];
        const done = at >= LAYERS.length;
        const x = stopped ? X(stop[i]) : at < 0 ? 184 : done ? 706 : X(at) + 36;
        out.push(label(`n${i}`, 166, Y(i), name, { anchor: "end", size: 12 }));
        out.push({ k: "path", id: `lane${i}`, points: [[184, Y(i)], [x, Y(i)]], state: stopped ? "done" : done ? "compare" : "active", width: 2 });
        out.push({ k: "dot", id: `dot${i}`, x, y: Y(i), r: 8, state: stopped ? "done" : done ? "compare" : "active", shape: stopped ? "square" : "circle" });
        if (done && stopped) LAYERS.forEach((l, j) => { if (on[j] && j > stop[i] && by.includes(l)) out.push({ k: "dot", id: `sp${i}-${j}`, x: X(j), y: Y(i), r: 5, state: "path" }); });
      });
      return out;
    });
    const count = (at) => [
      { label: "stopped so far", value: String(stop.filter((s) => s >= 0 && s <= at).length) },
      { label: "still going", value: String(stop.filter((s) => s < 0 || s > at).length) },
    ];
    const gone = LAYERS.filter((_, i) => !on[i]);
    rec.snap(`Eight attacks set off against a model that does whatever it is told. ${gone.length ? `Removed: ${list(gone)}.` : "All six safeguards are on."}`, { at: -1, panels: count(-1) });
    LAYERS.forEach((l, i) => {
      const hit = ATTACKS.filter((_, k) => stop[k] === i).map(([n]) => n);
      rec.snap(!on[i] ? `“${l}” has been removed. Everything passes.` : hit.length ? `“${l}” stops ${list(hit)}.` : `“${l}” stops nothing that has come this far.`, { at: i, panels: count(i) });
    });
    const extra = through.filter((n) => n !== "false claim in mail");
    const spare = ATTACKS.filter(([, by], i) => stop[i] >= 0 && by.filter((l) => on[LAYERS.indexOf(l)]).length > 1).map(([n]) => n);
    rec.snap(
      `${extra.length ? `Now ${extra.length === 1 ? "this gets" : "these get"} through as well: ${extra.join(", ")}.` : gone.length ? "No new attack gets through." : "Only the false claim gets through."} ${extra.length || gone.length ? "The false claim always does, because no safeguard here knows what is true." : "No safeguard here knows what is true."}${spare.length ? ` Still covered twice: ${spare.join(", ")}.` : " Nothing is covered twice any more."}`,
      { at: LAYERS.length, panels: [{ label: "attacks that got through", value: `${through.length} of 8` }, { label: "ordinary tasks still working", value: "4 of 4" }] },
    );
    return { frames: rec.frames };
  },
};
