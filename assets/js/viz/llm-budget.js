// What a training budget buys, for /ai/capstone/the-plan/. Speeds, memory and weight
// counts are measurements written by scripts/make_capstone_data.py (command "budget").
import { Recorder } from "./engine.js";
import { label } from "./ml-common.js";

const DATA = (await fetch(new URL("../../data/capstone-runs.json", import.meta.url)).then((r) => r.json())).budget;
const SIZES = ["xs", "s", "m", "l"];
const PARTS = [["embedding", "embedding", "compare"], ["attention", "attention", "path"], ["mlp", "MLPs", "done"]];
const SIGN = 20; // tokens per weight found by Hoffmann et al. 2022 for large models
const n = (v) => Math.round(v).toLocaleString("en-US");
const millions = (v) => (v >= 1e9 ? `${(v / 1e9).toFixed(1)} billion` : `${Math.round(v / 1e6)} million`);

// The zoom buttons sit over the top right corner of the stage, so everything is drawn a little lower.
const down = (dy) => (e) => ({ ...e, ...(e.y != null && { y: e.y + dy }), ...(e.y1 != null && { y1: e.y1 + dy, y2: e.y2 + dy }), ...(e.points && { points: e.points.map(([x, y]) => [x, y + dy]) }) });

export default {
  title: "What does the evening buy?",
  size: [760, 410],
  layout: "wide",
  legend: [["compare", "embedding"], ["path", "attention"], ["done", "MLPs"], ["active", "the size you chose"]],
  fields: [
    { name: "size", label: "Size", type: "select", value: "m", options: SIZES.map((s) => ({ value: s, label: s })) },
    { name: "vocab", label: "Vocabulary", type: "select", value: "4096", options: [{ value: "4096", label: "4,096 (ours)" }, { value: "50257", label: "50,257 (GPT-2's)" }] },
    { name: "hours", label: "Hours", type: "select", value: "3", options: ["1", "3", "8"].map((h) => ({ value: h, label: h })) },
    { name: "machine", label: "Your machine", type: "select", value: "1", options: [{ value: "0.5", label: "half as fast as ours" }, { value: "1", label: "as fast as ours" }, { value: "3", label: "3 times as fast" }, { value: "10", label: "10 times as fast" }] },
  ],
  runLabel: "Plan",
  setup(params) {
    const vocab = Number(params.vocab) === 50257 ? 50257 : 4096;
    const hours = Number(params.hours) || 3;
    const factor = Number(params.machine) || 1;
    const pick = SIZES.includes(params.size) ? params.size : "m";
    const row = (size) => DATA.rows.find((r) => r.size === size && r.vocab === vocab && r.bits === 16);
    const all = SIZES.map((size) => {
      const r = row(size);
      const seen = r.speed * factor * hours * 3600;
      return { size, r, seen, per: seen / r.weights.total };
    });
    const me = all.find((a) => a.size === pick);
    const W = me.r.weights;
    const X0 = 40;
    const X1 = 720;
    const lx = (v) => X0 + ((Math.log10(Math.max(1, Math.min(3000, v))) - 0) / Math.log10(3000)) * (X1 - X0);
    const rec = new Recorder(({ show }) => {
      const out = [];
      out.push(label("w-t", X0, 30, `Size ${pick}: ${n(W.total)} weights`, { anchor: "start", size: 14 }));
      let x = X0;
      PARTS.forEach(([key, text, state]) => {
        const w = ((X1 - X0) * W[key]) / W.total;
        out.push({ k: "box", id: `w-${key}`, x, y: 42, w: Math.max(2, w - 2), h: 30, state });
        if (w > 70) out.push(label(`w-l${key}`, x + w / 2, 90, `${text} ${Math.round((100 * W[key]) / W.total)}%`, { size: 12 }));
        x += w;
      });
      if (show >= 1) {
        out.push(label("s-t", X0, 130, "One second of training", { anchor: "start", size: 12, variant: "muted" }));
        out.push(label("s-v", X0, 152, `${n(me.r.speed * factor)} tokens`, { anchor: "start", size: 16, variant: "mono" }));
        out.push(label("m-t", 250, 130, "Memory", { anchor: "start", size: 12, variant: "muted" }));
        out.push(label("m-v", 250, 152, me.r.memory, { anchor: "start", size: 16, variant: "mono" }));
      }
      if (show >= 2) {
        out.push(label("t-t", 400, 130, `Seen in ${hours} hour${hours === 1 ? "" : "s"}`, { anchor: "start", size: 12, variant: "muted" }));
        out.push(label("t-v", 400, 152, `${millions(me.seen)} tokens`, { anchor: "start", size: 16, variant: "mono" }));
        out.push(label("p-t", 590, 130, "Passes over the stories", { anchor: "start", size: 12, variant: "muted" }));
        out.push(label("p-v", 590, 152, (me.seen / DATA.corpus).toFixed(1), { anchor: "start", size: 16, variant: "mono", state: me.seen / DATA.corpus > 3 ? "warn" : null }));
      }
      if (show >= 3) {
        const y = 270;
        out.push(label("a-t", X0, 206, "Tokens seen per weight, for all four sizes", { anchor: "start", size: 13 }));
        out.push({ k: "edge", id: "axis", x1: X0, y1: y, x2: X1, y2: y, state: "muted" });
        [1, 10, 100, 1000].forEach((v) => {
          out.push({ k: "edge", id: `tk${v}`, x1: lx(v), y1: y - 4, x2: lx(v), y2: y + 4, state: "muted" });
          out.push(label(`tl${v}`, lx(v), y + 20, n(v), { size: 11, variant: "muted" }));
        });
        out.push({ k: "path", id: "sign", points: [[lx(SIGN), y - 44], [lx(SIGN), y + 8]], dashed: true, state: "muted", width: 1.5 });
        out.push(label("sign-t", lx(SIGN), y + 38, "20: the balance found for large models", { size: 11, variant: "muted" }));
        all.forEach((a) => {
          const mine = a.size === pick;
          out.push({ k: "dot", id: `d-${a.size}`, x: lx(a.per), y, r: mine ? 9 : 6, state: mine ? "active" : "ghost" });
          out.push(label(`dl-${a.size}`, lx(a.per), y - 16, `${a.size} ${a.per >= 10 ? Math.round(a.per) : a.per.toFixed(1)}`, { size: 12, state: mine ? "active" : null, variant: mine ? null : "muted" }));
        });
      }
      return out.map(down(30));
    });
    const share = (key) => Math.round((100 * W[key]) / W.total);
    rec.snap(`Count the weights with a pencil. Size ${pick} with a vocabulary of ${n(vocab)} has ${n(W.total)}: ${share("embedding")}% in the embedding, ${share("attention")}% in attention, ${share("mlp")}% in the MLPs.${share("embedding") > 50 ? " Most of this model is a table of words." : ""}`, { show: 0 });
    rec.snap(`Measure. On our four processor cores, with --half, this size trains on ${n(me.r.speed)} tokens a second${factor === 1 ? "" : `, so on your machine about ${n(me.r.speed * factor)}`}, and needs ${me.r.memory} of memory.`, { show: 1 });
    rec.snap(`Multiply. ${hours} hour${hours === 1 ? " is" : "s are"} ${n(hours * 3600)} seconds: ${millions(me.seen)} tokens pass through the model. The slice of stories has ${millions(DATA.corpus)}, so that is ${(me.seen / DATA.corpus).toFixed(1)} passes.${me.seen / DATA.corpus > 3 ? " After a few passes a model starts to learn the stories by heart." : ""}`, { show: 2 });
    const ratio = me.per / SIGN;
    const verdict = ratio < 0.4 ? `That is ${(1 / ratio).toFixed(1)} times less text than the signpost asks for. The model is larger than this budget can fill.` : ratio > 2.5 ? `That is ${ratio.toFixed(1)} times more than the signpost. A larger model would use the same time better.` : "That is close to the signpost.";
    rec.snap(`Divide. ${millions(me.seen)} tokens for ${n(W.total)} weights are ${me.per >= 10 ? Math.round(me.per) : me.per.toFixed(1)} tokens per weight. ${verdict}`, {
      show: 3,
      panels: all.map((a) => ({ label: `${a.size}: ${n(a.r.weights.total)} weights`, value: `${a.per >= 10 ? Math.round(a.per) : a.per.toFixed(1)} per weight`, state: a.size === pick ? "active" : undefined })),
    });
    return { frames: rec.frames };
  },
};
