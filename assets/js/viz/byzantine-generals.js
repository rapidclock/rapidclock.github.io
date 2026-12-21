// The Byzantine Generals with oral messages (Lamport, Shostak and Pease,
// 1982). A loyal commander orders "attack". Traitors may tell each
// recipient something different, set per recipient by the reader. Each
// loyal lieutenant takes the majority of what it heard.
import { Recorder, inputError } from "./engine.js";

const W = 680;
const H = 380;
const A = "attack";
const R = "retreat";

function names(n) {
  return ["C", ...Array.from({ length: n - 1 }, (_, i) => `L${i + 1}`)];
}

function newState(params) {
  const n = [3, 4, 7].includes(Number(params.generals)) ? Number(params.generals) : 3;
  return { n, traitors: new Set(), lies: {}, phase: 0, result: null, worlds: {} };
}

function label(g) {
  return g === "C" ? "commander" : `lieutenant ${g.slice(1)}`;
}

// Default lie: alternate attack and retreat by recipient.
function lieFor(s, from, to) {
  const key = `${from}>${to}`;
  if (!(key in s.lies)) {
    const others = names(s.n).filter((x) => x !== from && x !== "C");
    s.lies[key] = others.indexOf(to) % 2 === 0 ? R : A;
  }
  return s.lies[key];
}

function majority(values) {
  const a = values.filter((v) => v === A).length;
  return a * 2 > values.length ? A : R;
}

/**
 * OM(m): the commander c sends v to each lieutenant in ls; with m > 0 each
 * lieutenant then acts as commander for the value it received. Returns, for
 * each lieutenant, the value it uses and (for display) its inbox.
 */
function om(s, m, c, ls, v) {
  const send = (from, to, val) => (s.traitors.has(from) ? lieFor(s, from, to) : val);
  const got = Object.fromEntries(ls.map((l) => [l, send(c, l, v)]));
  if (m === 0) return { use: got, inbox: Object.fromEntries(ls.map((l) => [l, [[c, got[l]]]])) };
  const heard = Object.fromEntries(ls.map((l) => [l, [[c, got[l]]]]));
  for (const l of ls) {
    const sub = om(s, m - 1, l, ls.filter((x) => x !== l), got[l]);
    for (const j of ls) if (j !== l) heard[j].push([l, sub.use[j]]);
  }
  const use = Object.fromEntries(ls.map((j) => [j, majority(heard[j].map(([, x]) => x))]));
  return { use, inbox: heard };
}

function run(s) {
  const all = names(s.n);
  const ls = all.slice(1);
  const m = s.n === 7 ? 2 : 1;
  const out = om(s, m, "C", ls, A);
  const loyal = ls.filter((l) => !s.traitors.has(l));
  const decisions = loyal.map((l) => out.use[l]);
  const agree = new Set(decisions).size <= 1;
  const valid = s.traitors.has("C") || decisions.every((d) => d === A);
  return { ...out, loyal, agree: agree && valid, m };
}

function layout(s) {
  const ls = names(s.n).slice(1);
  const pos = { C: { x: W / 2, y: 55 } };
  const left = s.n === 7 ? 70 : 130;
  const right = W - left;
  ls.forEach((l, i) => (pos[l] = { x: ls.length === 1 ? W / 2 : left + (i * (right - left)) / (ls.length - 1), y: 205 }));
  return pos;
}

function draw(s) {
  const pos = layout(s);
  const all = names(s.n);
  const ls = all.slice(1);
  const res = s.phase ? s.result : null;
  const scene = [];
  // Orders from the commander.
  if (s.phase >= 1) {
    for (const l of ls) {
      const v = s.traitors.has("C") ? lieFor(s, "C", l) : A;
      scene.push({ k: "edge", id: `ord-${l}`, x1: pos.C.x, y1: pos.C.y + 26, x2: pos[l].x, y2: pos[l].y - 26, arrow: true, label: v === A ? "attack" : "retreat", state: s.traitors.has("C") ? "warn" : "muted" });
    }
  }
  for (const g of all) {
    const p = pos[g];
    const traitor = s.traitors.has(g);
    let state = traitor ? "warn" : g === "C" ? "active" : undefined;
    let sub = traitor ? "traitor" : g === "C" ? "orders attack" : "loyal";
    if (res && g !== "C" && !traitor) {
      state = res.agree ? "done" : "warn";
      sub = `decides ${res.use[g]}`;
    }
    scene.push({ k: "node", id: g, x: p.x, y: p.y, r: s.n === 7 ? 22 : 26, label: g, sub, state });
    // A traitor's table of lies, one cell per recipient; click a cell to flip it.
    if (traitor) {
      const to = g === "C" ? ls : ls.filter((x) => x !== g);
      const small = s.n === 7;
      const cw = small ? 30 : 58;
      const perRow = small ? 3 : to.length;
      to.forEach((t, i) => {
        const row = Math.floor(i / perRow);
        const col = i % perRow;
        const inRow = Math.min(perRow, to.length - row * perRow);
        const x = p.x + (col - (inRow - 1) / 2) * (cw + 3);
        // The commander's table sits under it; a lieutenant's under its inbox.
        const y = g === "C" ? p.y + 52 + row * 21 : p.y + (small ? 92 : 64 + 17 * (s.n - 1)) + row * 21;
        const v = lieFor(s, g, t);
        scene.push({ k: "node", id: `lie-${g}-${t}`, shape: "rect", x, y, w: cw, h: 18, label: small ? `${t.slice(1)}${v === A ? "A" : "R"}` : `${t}: ${v === A ? "A" : "R"}`, state: v === A ? "path" : "compare" });
      });
    }
  }
  // Inboxes.
  if (s.phase >= 1) {
    for (const l of ls) {
      const p = pos[l];
      const box = s.phase >= 2 && res ? res.inbox[l] : [["C", s.traitors.has("C") ? lieFor(s, "C", l) : A]];
      if (s.n === 7) {
        const a = box.filter(([, v]) => v === A).length;
        const lines = s.phase >= 2 ? [`attack ${a}`, `retreat ${box.length - a}`] : [`C: ${box[0][1]}`];
        lines.forEach((t, i) => scene.push({ k: "text", id: `inbox-${l}-${i}`, x: p.x, y: p.y + 48 + i * 16, text: t, size: 11, variant: "mono" }));
      } else {
        box.forEach(([from, v], i) => scene.push({ k: "text", id: `inbox-${l}-${i}`, x: p.x, y: p.y + 50 + i * 17, text: from === "C" ? `commander: ${v}` : `${from} says: ${v}`, size: 12, variant: "mono", state: s.traitors.has(from) ? "warn" : undefined }));
      }
    }
  }
  scene.push({ k: "text", id: "hint", x: 12, y: H - 12, text: "Click a general to make it a traitor. Click a cell of a traitor's table to flip what it tells that general (A attack, R retreat).", anchor: "start", size: 11, variant: "muted" });
  return scene;
}

function panels(s) {
  const out = [
    { label: "Traitors", value: s.traitors.size ? [...s.traitors].join(", ") : "none" },
    { label: "Tolerated with this many generals", value: Math.floor((s.n - 1) / 3) },
  ];
  if (s.phase >= 3 && s.result) out.push({ label: "Loyal lieutenants agree", value: s.result.agree ? "yes" : "no", state: s.result.agree ? "done" : "warn" });
  if (s.n === 3 && (s.worlds.L2 || s.worlds.C)) {
    out.push({ label: "L1's inbox when L2 lies", value: s.worlds.L2 ?? "not tried yet" });
    out.push({ label: "L1's inbox when the commander lies", value: s.worlds.C ?? "not tried yet" });
  }
  return out;
}

function toggle(s, rec, g) {
  if (!names(s.n).includes(g)) throw inputError(`There is no ${g} with ${s.n} generals.`);
  if (s.traitors.has(g)) s.traitors.delete(g);
  else s.traitors.add(g);
  s.phase = 0;
  s.result = null;
  rec.snap(`${label(g)[0].toUpperCase()}${label(g).slice(1)} is now ${s.traitors.has(g) ? "a traitor. Its table shows what it will tell each general; click a cell to flip it" : "loyal"}. Press Run.`, { panels: panels(s) });
}

function flip(s, rec, from, to) {
  if (!s.traitors.has(from)) throw inputError(`${from} is loyal and tells everyone the truth. Make it a traitor first.`);
  if (to === from || to === "C" || !names(s.n).includes(to)) throw inputError(`Pick a lieutenant other than ${from} to receive the message.`);
  const key = `${from}>${to}`;
  lieFor(s, from, to);
  s.lies[key] = s.lies[key] === A ? R : A;
  s.phase = 0;
  s.result = null;
  rec.snap(`${from} will now tell ${to} "${s.lies[key]}". Press Run.`, { panels: panels(s) });
}

export default {
  title: "The Byzantine Generals",
  size: [W, H],
  layout: "wide",
  clickable: true,
  legend: [
    ["active", "loyal commander"],
    ["warn", "traitor, or disagreement"],
    ["done", "loyal lieutenants agree"],
  ],
  fields: [
    { name: "generals", label: "Generals", type: "select", value: "3", options: [{ value: "3", label: "3" }, { value: "4", label: "4" }, { value: "7", label: "7" }] },
    { name: "who", label: "General", type: "select", value: "L2", keep: true, options: names(7).map((g) => ({ value: g, label: g })) },
    { name: "to", label: "Tells", type: "select", value: "L1", keep: true, options: names(7).slice(1).map((g) => ({ value: g, label: g })) },
  ],
  actions: [
    { id: "play", label: "Run", primary: true },
    { id: "traitor", label: "Toggle traitor" },
    { id: "flip", label: "Flip what it tells" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(`${s.n} generals. The commander orders attack; each lieutenant then tells the others what it heard${s.n === 7 ? " (two rounds of relaying, since up to two traitors must be handled)" : ""}. Make some generals traitors, then press Run.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params, opts = {}) {
    const rec = new Recorder(() => draw(s));
    if (id === "click") {
      const t = opts.target || "";
      const lie = /^lie-(C|L\d)-(L\d)/.exec(t);
      if (lie) flip(s, rec, lie[1], lie[2]);
      else if (/^(C|L\d)$/.test(t)) toggle(s, rec, t);
      else throw inputError("Click a general, or a cell of a traitor's table.");
      return rec.frames;
    }
    if (id === "traitor") {
      toggle(s, rec, params.who);
      return rec.frames;
    }
    if (id === "flip") {
      flip(s, rec, params.who, params.to);
      return rec.frames;
    }
    if (id === "play") {
      s.result = run(s);
      const res = s.result;
      s.phase = 1;
      rec.snap(s.traitors.has("C") ? "Round 1: the traitorous commander sends each lieutenant whatever its table says." : "Round 1: the commander sends attack to every lieutenant.", { panels: panels(s) });
      s.phase = 2;
      rec.snap(s.n === 7 ? "Rounds 2 and 3: every lieutenant relays what it heard, and then relays what it heard about the others' reports. Each inbox shows the final tally." : "Round 2: each lieutenant tells every other lieutenant what the commander said to it. Traitors lie according to their tables.", { panels: panels(s) });
      s.phase = 3;
      let text;
      const loyal = res.loyal;
      if (!loyal.length) text = "There are no loyal lieutenants left to agree.";
      else if (res.agree) text = `Every loyal lieutenant takes the majority of its inbox and decides ${res.use[loyal[0]]}.${s.traitors.size <= Math.floor((s.n - 1) / 3) && s.traitors.size ? ` With ${s.n} generals, ${Math.floor((s.n - 1) / 3) > 1 ? `${Math.floor((s.n - 1) / 3)} traitors can be outvoted, whatever they say` : "one traitor can be outvoted, whatever it says"}.` : ""}`;
      else {
        const split = new Set(loyal.map((l) => res.use[l])).size > 1;
        const decided = loyal.map((l) => `${l} decides ${res.use[l]}`).join(", ");
        text = split
          ? `The loyal lieutenants disagree: ${decided}.`
          : `${decided}, against the loyal commander's order to attack. A tie counts as retreat.`;
        text += ` With ${s.traitors.size} traitor${s.traitors.size > 1 ? "s" : ""} among ${s.n} generals, the lies can outvote the truth.`;
      }
      if (s.n === 3 && s.traitors.size === 1 && !s.traitors.has("L1") && res.inbox.L1) {
        const t = [...s.traitors][0];
        s.worlds[t] = res.inbox.L1.map(([from, v]) => (from === "C" ? `commander: ${v}` : `${from}: ${v}`)).join(", ");
        if (s.worlds.L2 && s.worlds.C && s.worlds.L2 === s.worlds.C) text = "Lieutenant 1 sees the same thing in both worlds, so it cannot know whom to trust. Three generals cannot tolerate one traitor.";
        else if (t === "L2") text += " Now make the commander the traitor instead and arrange the same inbox for L1.";
      }
      rec.snap(text, { panels: panels(s) });
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
