// Two replicas that work offline and sync now and then. A G-counter and an
// add-wins OR-set merge to the same answer whatever the order and however
// often sync runs. A naive counter shows what goes wrong without that care.
import { Recorder, inputError } from "./engine.js";
import { message, kvTable } from "./dist.js";

const W = 680;
const H = 340;
const CARD = { A: { x: 160, y: 95 }, B: { x: 520, y: 95 } };
const MAX_OPS = 30;

function newState(params) {
  return {
    mode: ["counter", "naive", "set"].includes(params.mode) ? params.mode : "counter",
    shown: params.internals === "shown",
    // G-counter: one count per replica. Naive: one integer. Set: tags and tombstones.
    g: { A: { A: 0, B: 0 }, B: { A: 0, B: 0 } },
    naive: { A: 0, B: 0 },
    set: { A: { tags: [], dead: [] }, B: { tags: [], dead: [] } },
    tagNo: { A: 0, B: 0 },
    truth: 0,
    ops: 0,
    marks: {},
    tokens: [],
  };
}

function setHas(st) {
  return st.tags.some((t) => !st.dead.includes(t));
}

function value(s, r) {
  if (s.mode === "counter") return s.g[r].A + s.g[r].B;
  if (s.mode === "naive") return s.naive[r];
  return setHas(s.set[r]) ? "{ milk }" : "{ }";
}

function internals(s, r) {
  if (s.mode === "counter") return [["count from A", s.g[r].A], ["count from B", s.g[r].B], ["value = sum", value(s, r)]];
  if (s.mode === "naive") return [["number", s.naive[r]]];
  const st = s.set[r];
  return [["add tags", st.tags.length ? st.tags.join(" ") : "none"], ["removed tags", st.dead.length ? st.dead.join(" ") : "none"]];
}

function draw(s) {
  const scene = [];
  scene.push({ k: "edge", id: "sync-ab", x1: CARD.A.x + 112, y1: CARD.A.y - 14, x2: CARD.B.x - 112, y2: CARD.B.y - 14, arrow: true, state: s.marks.ab ? "active" : "muted" });
  scene.push({ k: "edge", id: "sync-ba", x1: CARD.B.x - 112, y1: CARD.B.y + 14, x2: CARD.A.x + 112, y2: CARD.A.y + 14, arrow: true, state: s.marks.ba ? "active" : "muted" });
  scene.push({ k: "text", id: "sync-label", x: W / 2, y: CARD.A.y - 40, text: "sync", variant: "muted", size: 13 });
  for (const r of ["A", "B"]) {
    const { x, y } = CARD[r];
    scene.push({ k: "node", id: `card-${r}`, shape: "rect", x, y, w: 200, h: 92, label: "", sub: `replica ${r}`, state: s.marks[r] });
    scene.push({ k: "text", id: `val-${r}`, x, y, text: String(value(s, r)), size: 30, variant: "mono" });
    if (s.shown) scene.push(...kvTable(`int-${r}`, internals(s, r), { x: x - 120, y: y + 92, w: 240, title: "internal state" }));
  }
  for (const t of s.tokens) scene.push(...message(t.id, CARD[t.from], CARD[t.to], t.p, { label: t.label, state: t.state }));
  if (!s.shown) scene.push({ k: "text", id: "hint", x: W / 2, y: 250, text: "Choose Internal state: Shown to see what each replica stores.", variant: "muted", size: 12 });
  return scene;
}

function panels(s) {
  const out = [
    { label: "Value on A", value: String(value(s, "A")) },
    { label: "Value on B", value: String(value(s, "B")), state: String(value(s, "A")) === String(value(s, "B")) ? "done" : undefined },
  ];
  if (s.mode !== "set") {
    const off = [value(s, "A"), value(s, "B")].some((v) => v !== s.truth) && s.mode === "naive";
    out.push({ label: "True number of increments", value: s.truth, state: off ? "warn" : undefined });
  }
  return out;
}

function snapshotFor(s, r) {
  if (s.mode === "counter") return `{A:${s.g[r].A}, B:${s.g[r].B}}`;
  if (s.mode === "naive") return String(s.naive[r]);
  return `${s.set[r].tags.length} tags`;
}

// Merge `from` into `to`. Returns a sentence that explains what changed.
function merge(s, from, to) {
  if (s.mode === "counter") {
    const before = value(s, to);
    s.g[to] = { A: Math.max(s.g[to].A, s.g[from].A), B: Math.max(s.g[to].B, s.g[from].B) };
    return value(s, to) === before ? `${to} takes the larger count for each replica, which changes nothing: it already had them. Merging twice is the same as merging once.` : `${to} takes the larger count for each replica, so it now knows A did ${s.g[to].A} and B did ${s.g[to].B}. Value ${value(s, to)}.`;
  }
  if (s.mode === "naive") {
    const add = s.naive[from];
    s.naive[to] += add;
    return `${to} adds ${from}'s number, ${add}, giving ${s.naive[to]}. A plain number cannot tell new increments from ones ${to} has already counted.`;
  }
  const a = s.set[to];
  const b = s.set[from];
  const tags = [...new Set([...a.tags, ...b.tags])];
  const dead = [...new Set([...a.dead, ...b.dead])];
  const gained = tags.filter((t) => !a.tags.includes(t));
  s.set[to] = { tags, dead };
  return gained.length ? `${to} unions the tags and the removed tags. It learns ${gained.join(", ")}.` : `${to} unions the tags and the removed tags. Nothing new.`;
}

function sync(s, rec, both) {
  const sendA = snapshotFor(s, "A");
  const sendB = snapshotFor(s, "B");
  s.marks = { ab: true, ba: both };
  s.tokens = [{ id: "m-ab", from: "A", to: "B", p: 0.5, label: sendA, state: "compare" }];
  if (both) s.tokens.push({ id: "m-ba", from: "B", to: "A", p: 0.5, label: sendB, state: "compare" });
  rec.snap(both ? "Each replica sends its state to the other." : "A sends its state to B. B sends nothing back.", { panels: panels(s) });
  const naiveBefore = { ...s.naive };
  const tB = merge(s, "A", "B");
  let tA = "";
  if (both) {
    if (s.mode === "naive") {
      s.naive.A += naiveBefore.B;
      tA = `A adds B's number, ${naiveBefore.B}.`;
    } else tA = merge(s, "B", "A");
  }
  s.tokens = [];
  s.marks = { B: "done", ...(both ? { A: "done" } : {}) };
  let text = both ? `${tB} ${tA}` : tB;
  if (s.mode === "naive") {
    const v = [value(s, "A"), value(s, "B")];
    const larger = Math.max(naiveBefore.A, naiveBefore.B);
    if (v.some((x) => x > s.truth)) text += ` That is more than the ${s.truth} increments that happened: counts were added twice.`;
    else if (v.every((x) => x === s.truth)) text += ` Right this time, because neither side had synced before.`;
    if (larger < s.truth) text += ` Taking the larger number instead would give ${larger}, which loses increments.`;
  } else if (s.mode === "counter" && both && value(s, "A") === value(s, "B")) {
    text += ` Both show ${value(s, "A")}, the true total.`;
  } else if (s.mode === "set" && both) {
    const live = s.set.A.tags.filter((t) => !s.set.A.dead.includes(t));
    text += setHas(s.set.A) ? ` Milk is present on both: tag ${live.join(", ")} was never removed by anyone, so the add wins.` : " Milk is absent on both: every tag anyone added has been removed.";
  }
  rec.snap(text, { panels: panels(s) });
  s.marks = {};
  rec.snap(both && String(value(s, "A")) === String(value(s, "B")) ? "Both replicas agree. Run sync again: a correct merge changes nothing the second time." : "Sync finished.", { panels: panels(s) });
}

export default {
  title: "Merging without coordination",
  size: [W, H],
  layout: "wide",
  legend: [
    ["new", "changed locally"],
    ["done", "changed by a merge"],
    ["active", "sync in progress"],
  ],
  fields: [
    { name: "mode", label: "Data type", type: "select", value: "counter", options: [{ value: "counter", label: "Counter (G-counter)" }, { value: "naive", label: "Naive counter" }, { value: "set", label: "Set (add-wins OR-set)" }] },
    { name: "internals", label: "Internal state", type: "select", value: "hidden", options: [{ value: "hidden", label: "Hidden" }, { value: "shown", label: "Shown" }] },
  ],
  actions: [
    { id: "incA", label: "+1 on A", primary: true, when: { mode: ["counter", "naive"] } },
    { id: "incB", label: "+1 on B", when: { mode: ["counter", "naive"] } },
    { id: "addA", label: "Add milk on A", primary: true, when: { mode: "set" } },
    { id: "addB", label: "Add milk on B", when: { mode: "set" } },
    { id: "remA", label: "Remove milk on A", when: { mode: "set" } },
    { id: "remB", label: "Remove milk on B", when: { mode: "set" } },
    { id: "sync", label: "Sync" },
    { id: "syncAB", label: "Sync A to B only", when: { mode: ["counter", "naive"] } },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    const intro = {
      counter: "A G-counter: each replica keeps one count per replica and only ever raises its own. The value is the sum.",
      naive: "A naive counter: each replica keeps a single number. Watch what sync does to it.",
      set: "An add-wins set: every add gets a unique tag, and a remove deletes only the tags its replica has seen.",
    }[s.mode];
    rec.snap(`${intro} The replicas are offline from each other until you press Sync.`, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id !== "reset" && s.ops >= MAX_OPS) throw inputError("That is plenty for one run. Press Reset.");
    s.ops++;
    const r = id.at(-1);
    if (id === "incA" || id === "incB") {
      if (s.mode === "set") throw inputError("Choose a counter mode to increment.");
      s.truth++;
      if (s.mode === "counter") s.g[r][r]++;
      else s.naive[r]++;
      s.marks = { [r]: "new" };
      rec.snap(s.mode === "counter" ? `${r} raises its own entry to ${s.g[r][r]}. It never touches the other replica's entry, so no increment can be counted twice.` : `${r} adds one to its number, now ${s.naive[r]}.`, { panels: panels(s) });
      s.marks = {};
      return rec.frames;
    }
    if (id === "addA" || id === "addB") {
      if (s.mode !== "set") throw inputError("Choose Set mode to add milk.");
      const tag = `${r.toLowerCase()}${++s.tagNo[r]}`;
      s.set[r].tags.push(tag);
      s.marks = { [r]: "new" };
      rec.snap(`${r} adds milk with a fresh tag, ${tag}. The tag makes this add distinguishable from every other add of milk.`, { panels: panels(s) });
      s.marks = {};
      return rec.frames;
    }
    if (id === "remA" || id === "remB") {
      if (s.mode !== "set") throw inputError("Choose Set mode to remove milk.");
      const st = s.set[r];
      const seen = st.tags.filter((t) => !st.dead.includes(t));
      if (!seen.length) throw inputError(`Milk is not in ${r}'s set, so there is nothing to remove. Add it first.`);
      st.dead.push(...seen);
      s.marks = { [r]: "new" };
      rec.snap(`${r} removes milk by marking the tags it can see, ${seen.join(", ")}, as removed. A tag added elsewhere that ${r} has not seen yet is not touched.`, { panels: panels(s) });
      s.marks = {};
      return rec.frames;
    }
    if (id === "sync" || id === "syncAB") {
      sync(s, rec, id === "sync");
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
