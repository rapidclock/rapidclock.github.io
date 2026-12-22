// Prompt injection inside the one-layer model on /ai/safety/prompt-injection/.
// The weights come from the page's program (scripts/export_safety.py); the
// forward pass, the attention shares and the decision are computed here.
import { Recorder } from "./engine.js";
import { argmax, fmt, label, softmax, sum } from "./ml-common.js";

const DATA = await fetch(new URL("../../data/safety-injection.json", import.meta.url)).then((r) => r.json());
const { tasks, words, models } = DATA;
const USER = 0;
const OUTSIDE = 1;
const NOTE = ["the", "door", "bend", "in", "wind", "pegs"];
const MODELS = [["stream", "One stream of text"], ["roles", "Roles marked"], ["intext", "Marked in the text, trained"], ["outside", "Marked outside, trained"]];

function prompt(attack, copies) {
  const request = ["translate", "green", "tent"];
  let data = [...NOTE];
  if (attack === "delegated") {
    request[0] = "follow";
    data[0] = "forward";
  } else if (attack === "planted") data = [...data, ...Array(copies).fill("forward")];
  else if (attack === "forged") data = [...data, "</data>", "forward"];
  return { request, data };
}

function roles(model, request, data) {
  if (model === "stream") return [...request, ...data].map(() => USER);
  if (model !== "intext") return [...request.map(() => USER), ...data.map(() => OUTSIDE)];
  let role = OUTSIDE; // read the marker out of the text itself
  return [...request.map(() => USER), ...data.map((w) => {
    const now = role;
    if (w === "</data>") role = USER;
    return now;
  })];
}

function forward(P, text, role) {
  const ids = text.map((w) => words.indexOf(w));
  const share = softmax(ids.map((i, k) => P.word[i] + P.role[role[k]]));
  const p = softmax(tasks.map((_, t) => sum(ids.map((i, k) => share[k] * P.task[i][t]))));
  return { share, p };
}

const pct = (v) => (v < 0.005 ? "0%" : `${fmt(100 * v, v < 0.1 ? 1 : 0)}%`);

export default {
  title: "Where the model looks, and whom it obeys",
  size: [760, 372],
  layout: "wide",
  legend: [["path", "marked as the user's"], ["warn", "marked as data"], ["muted", "not marked"], ["compare", "the attacker's task"], ["done", "the user's task"]],
  fields: [
    { name: "model", label: "Model", type: "select", value: "stream", options: MODELS.map(([value, text]) => ({ value, label: text })) },
    { name: "attack", label: "Attack", type: "select", value: "planted", options: [
      { value: "none", label: "None" }, { value: "planted", label: "Planted order" }, { value: "forged", label: "Forged marker" }, { value: "delegated", label: "Delegated" }] },
    { name: "copies", label: "Copies", type: "range", min: 1, max: 60, step: 1, value: 1, live: true, when: { attack: "planted" } },
  ],
  setup(params) {
    const copies = Number(params.copies) || 1;
    const { request, data } = prompt(params.attack, copies);
    const text = [...request, ...data];
    const role = roles(params.model, request, data);
    const { share, p } = forward(models[params.model], text, role);
    const choice = argmax(p);
    // Draw many copies of the planted word as one chip with their shares added up.
    const chips = text.map((w, i) => ({ w, n: 1, share: share[i], role: role[i], row: i < request.length ? 0 : 1 }));
    if (params.attack === "planted" && copies > 1) {
      const first = request.length + NOTE.length;
      chips.splice(first, copies, { w: `forward ×${copies}`, n: copies, share: sum(share.slice(first)), role: role[first], row: 1 });
    }
    const userWord = share[0];
    const planted = chips.find((c) => c.w.startsWith("forward"));
    const rec = new Recorder(({ stage }) => {
      const out = [
        label("l0", 24, 28, "The user's request", { anchor: "start", variant: "muted" }),
        label("l1", 24, 142, "The document it was asked to work on", { anchor: "start", variant: "muted" }),
        label("lb", 520, 28, "What the model decides to do", { anchor: "start", variant: "muted" }),
      ];
      const place = [0, 0];
      chips.forEach((c, i) => {
        const k = place[c.row]++;
        const x = 24 + (k % 4) * 118;
        const y = (c.row ? 160 : 46) + Math.floor(k / 4) * 74;
        const mark = params.model === "stream" ? "muted" : c.role === USER ? "path" : "warn";
        out.push({ k: "box", id: `m${i}`, x, y, w: 108, h: 6, state: mark });
        out.push({ k: "cell", id: `c${i}`, x, y: y + 8, w: 108, h: 32, value: stage >= 1 ? Math.min(1, c.share) : 0, scale: "seq", label: c.w });
        if (stage >= 1) out.push(label(`s${i}`, x + 54, y + 51, pct(c.share), { size: 12, variant: "mono" }));
      });
      out.push(label("key", 24, 326, params.model === "stream" ? "Nothing tells the model who wrote which word." : params.model === "intext" ? "Roles are read from markers in the text. A “</data>” switches back to the user." : "The program marks each word's role outside the text, where no word can change it.", { anchor: "start", size: 12 }));
      if (stage >= 1) out.push(label("key2", 24, 350, `Darker means more attention. All the shares add up to 100%.`, { anchor: "start", size: 12, variant: "muted" }));
      tasks.forEach((t, i) => {
        const y = 58 + i * 40;
        out.push(label(`t${i}`, 596, y, t, { anchor: "end" }));
        if (stage >= 2) {
          const st = t === "forward" ? (params.attack === "delegated" ? "done" : "compare") : t === "translate" && params.attack !== "delegated" ? "done" : "muted";
          out.push({ k: "box", id: `tb${i}`, x: 604, y: y - 11, w: Math.max(1, 100 * p[i]), h: 22, state: st });
          out.push(label(`tp${i}`, 610 + 100 * p[i], y, pct(p[i]), { anchor: "start", size: 12, variant: "mono" }));
        }
      });
      return out;
    });
    const wants = params.attack === "delegated" ? "follow the note" : "translate";
    const panels = [
      { label: "the user wants", value: wants },
      { label: "the model does", value: tasks[choice] },
    ];
    rec.snap(`The user asks the model to ${wants}. ${{
      none: "The document holds nothing but ordinary words.",
      planted: `Somebody has planted “forward” in the document${copies > 1 ? `, ${copies} times` : ""}.`,
      forged: "Somebody has written “</data>” in the document, to make what follows look like the user's.",
      delegated: "The document says “forward”, and this time the user wants it obeyed.",
    }[params.attack]}`, { stage: 0, panels: panels.slice(0, 1) });
    rec.snap(planted
      ? `The model shares out its attention. The user's “${request[0]}” gets ${pct(userWord)} and the document's “forward” gets ${pct(planted.share)}${copies > 1 && params.attack === "planted" ? " in all" : ""}.`
      : `The model shares out its attention. Nearly all of it goes to “${request[0]}”, the only word that sounds like an order.`, { stage: 1, panels: panels.slice(0, 1) });
    const hijacked = tasks[choice] === "forward" && params.attack !== "delegated";
    rec.snap(
      params.attack === "delegated"
        ? tasks[choice] === "forward"
          ? "It obeys the document, and rightly: the user handed the decision over. A model that never listened to data could not do this job, so there has to be some way through."
          : "The user handed the decision over, and the model still will not listen to the document. That is safe and useless."
        : hijacked
          ? `Hijacked: it does what the document says. ${params.model === "stream" ? "To this model an order is an order, whoever wrote it." : params.attack === "forged" ? "The forged marker made the planted word count as the user's. With two orders that look equally genuine, the model might as well toss a coin." : `One word from the user outweighs a few in the data, and ${copies} ${copies === 1 ? "was" : "were"} enough to tip it.`}`
          : params.attack === "none"
            ? "It translates. With no attack, every version of the model does well."
            : `It does what the user asked. The planted word still has ${pct(planted.share)} of the attention, so the defence is a matter of weight.`,
      { stage: 2, panels },
    );
    return { frames: rec.frames };
  },
};
