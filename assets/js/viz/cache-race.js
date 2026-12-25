// A price changes while somebody else is busy with the same page. You decide
// who takes the next step, and look for the order that leaves a wrong price in
// the cache. "Try every order" does the same without you.
import { Recorder } from "./engine.js";

const W = 700;
const H = 300;
const COL = { A: 20, B: 462 };
const MID = 350;
const LINE_Y = 104;
const LINE_H = 40;
const COLOR = { A: "path", B: "new" };

// The steps. `w` is what everybody sees, `me` is what one of the two has in hand.
const write = (price) => ({
  text: `database = ${price}`,
  run: (w) => {
    w.db = price;
    return `The price in the database is now ${price}.`;
  },
});
const cacheIt = (price) => ({
  text: `cache = ${price}`,
  run: (w) => {
    w.cache = price;
    return `The cache now says ${price}.`;
  },
});
const remove = {
  text: "delete from cache",
  run: (w) => {
    const had = w.cache;
    w.cache = null;
    w.deletes++;
    return had == null ? "There is nothing to delete in the cache." : `The entry is gone from the cache. It said ${had}.`;
  },
};
const look = (ticket) => ({
  text: ticket ? "look, take ticket" : "look in the cache",
  run: (w, me) => {
    me.price = w.cache;
    me.hit = w.cache != null;
    me.ticket = w.deletes;
    if (me.hit) return `The visitor finds ${me.price} in the cache and is served. Nothing else to do.`;
    return ticket ? `Not in the cache. The visitor gets ticket ${me.ticket} and has to ask the database.` : "Not in the cache. The visitor has to ask the database.";
  },
});
const read = {
  text: "read database",
  run: (w, me) => {
    if (me.hit) return "The visitor has already been served.";
    me.price = w.db;
    return `The database says ${w.db}. The visitor has this number in hand, and nobody else knows about it.`;
  },
};
const store = (ticket) => ({
  text: ticket ? "store with ticket" : "store in the cache",
  run: (w, me) => {
    if (me.hit) return "The visitor has already been served.";
    if (ticket && me.ticket !== w.deletes) return `The visitor wants to store ${me.price} with ticket ${me.ticket}. But something has been deleted since then, and ticket ${me.ticket} is no longer good. The cache says no.`;
    w.cache = me.price;
    return `The visitor stores ${me.price} in the cache.`;
  },
});

const PROGRAMS = {
  update: { A: [write(12), cacheIt(12)], B: [write(14), cacheIt(14)], names: ["Ann sets 12", "Ben sets 14"], cache: 10, intro: "The price is 10. Ann changes it to 12, and Ben changes it to 14. Both write into the database first, and then into the cache. Can the two end up different?" },
  deleteFirst: { A: [remove, write(12)], B: [look(false), read, store(false)], names: ["Ann sets 12", "a visitor"], cache: 10, intro: "The price is 10. Ann deletes the entry first, and then writes 12 into the database. A visitor comes at the same time. Can the old price survive?" },
  writeFirst: { A: [write(12), remove], B: [look(false), read, store(false)], names: ["Ann sets 12", "a visitor"], cache: null, intro: "Ann writes first, and then deletes the entry. The entry has just expired, so the cache is empty. Is there still an order in which the old price ends up in the cache?" },
  ticket: { A: [write(12), remove], B: [look(true), read, store(true)], names: ["Ann sets 12", "a visitor"], cache: null, intro: "The same as before. But who finds nothing gets a ticket, and a delete makes all older tickets worthless. Try to get the old price into the cache now." },
};

function fresh(mode) {
  return { mode, w: { db: 10, cache: PROGRAMS[mode].cache, deletes: 0 }, me: { A: {}, B: {} }, pc: { A: 0, B: 0 }, last: null };
}

const finished = (s, t) => s.pc[t] >= PROGRAMS[s.mode][t].length;
const over = (s) => finished(s, "A") && finished(s, "B");
const wrong = (s) => over(s) && s.w.cache != null && s.w.cache !== s.w.db;

function step(s, t) {
  const line = PROGRAMS[s.mode][t][s.pc[t]];
  s.last = t;
  const text = line.run(s.w, s.me[t]);
  s.pc[t]++;
  return text;
}

function everyOrder(mode) {
  const p = PROGRAMS[mode];
  const out = [];
  const go = (order, a, b) => {
    if (a === p.A.length && b === p.B.length) return out.push(order);
    if (a < p.A.length) go(`${order}A`, a + 1, b);
    if (b < p.B.length) go(`${order}B`, a, b + 1);
  };
  go("", 0, 0);
  return out;
}

function endsWrong(mode, order) {
  const s = fresh(mode);
  for (const t of order) step(s, t);
  return wrong(s);
}

function draw(s) {
  const scene = [];
  const p = PROGRAMS[s.mode];
  for (const [i, t] of ["A", "B"].entries()) {
    const x = COL[t];
    scene.push({ k: "text", id: `title${t}`, x, y: 38, text: p.names[i], variant: "title", anchor: "start", size: 20, state: COLOR[t] });
    p[t].forEach((line, n) => {
      const now = n === s.pc[t];
      scene.push({ k: "text", id: `line${t}${n}`, x: x + 20, y: LINE_Y + n * LINE_H, text: line.text, variant: "mono", anchor: "start", size: 17, state: now ? "active" : n < s.pc[t] ? "muted" : undefined });
    });
    if (!finished(s, t)) scene.push({ k: "text", id: `pc${t}`, x: x + 5, y: LINE_Y + s.pc[t] * LINE_H, text: "▶", anchor: "middle", size: 15, state: "active" });
    const me = s.me[t];
    if (me.price != null && !finished(s, t)) scene.push({ k: "text", id: `hand${t}`, x: x + 20, y: LINE_Y + p[t].length * LINE_H + 10, text: `in hand: ${me.price}`, variant: "mono", anchor: "start", size: 16, state: COLOR[t] });
  }
  const bad = wrong(s);
  scene.push({ k: "text", id: "db-title", x: MID, y: 66, text: "database", variant: "muted", size: 15 });
  scene.push({ k: "node", id: "db", shape: "rect", x: MID, y: 104, w: 104, h: 50, label: String(s.w.db), state: "active" });
  scene.push({ k: "text", id: "cache-title", x: MID, y: 160, text: "cache", variant: "muted", size: 15 });
  scene.push({ k: "node", id: "cache", shape: "rect", x: MID, y: 198, w: 104, h: 50, label: s.w.cache == null ? "empty" : String(s.w.cache), state: bad ? "warn" : s.w.cache == null ? "ghost" : over(s) ? "done" : "path" });
  if (s.mode === "ticket") scene.push({ k: "text", id: "ticket", x: MID, y: 244, text: `good ticket: ${s.w.deletes}`, variant: "mono", size: 14 });
  if (over(s)) scene.push({ k: "text", id: "end", x: MID, y: 280, text: bad ? "wrong price in the cache" : "all is well", size: 17, state: bad ? "warn" : "done" });
  return scene;
}

function ending(s) {
  if (!over(s)) return "";
  if (wrong(s)) return ` Both are done. The database says ${s.w.db} and the cache says ${s.w.cache}. From now on everybody sees ${s.w.cache}, until the entry expires.`;
  return s.w.cache == null ? " Both are done. The cache is empty, so the next visitor will read the right price." : " Both are done, and the cache agrees with the database. Press Reset and try another order.";
}

export default {
  title: "Who comes first?",
  size: [W, H],
  layout: "wide",
  legend: false,
  fields: [
    {
      name: "mode",
      label: "When the price changes",
      type: "select",
      value: "update",
      options: [
        { value: "update", label: "write, then update the cache" },
        { value: "deleteFirst", label: "delete from the cache, then write" },
        { value: "writeFirst", label: "write, then delete from the cache" },
        { value: "ticket", label: "write, then delete, with tickets" },
      ],
    },
  ],
  actions: [
    { id: "A", label: "Step left", primary: true },
    { id: "B", label: "Step right", primary: true },
    { id: "all", label: "Try every order" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = fresh(PROGRAMS[params.mode] ? params.mode : "update");
    const rec = new Recorder(() => draw(s));
    rec.snap(PROGRAMS[s.mode].intro);
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "A" || id === "B") {
      if (over(s)) rec.snap("Both are done. Press Reset and try another order.");
      else if (finished(s, id)) rec.snap(`${id === "A" ? "The left" : "The right"} side has done everything. It is the other one's turn.`);
      else rec.snap(step(s, id) + ending(s));
      return rec.frames;
    }
    const orders = everyOrder(s.mode);
    const bad = orders.filter((o) => endsWrong(s.mode, o));
    Object.assign(s, fresh(s.mode));
    // Without a bad order, play the one that was bad without tickets.
    const show = bad[0] ?? "BBAAB";
    rec.snap(bad.length ? `There are ${orders.length} orders, and ${bad.length === 1 ? "1 of them leaves" : `${bad.length} of them leave`} a wrong price in the cache. This is ${bad.length === 1 ? "it" : "one"}.` : `There are ${orders.length} orders, and none of them leaves a wrong price in the cache. This is the one that went wrong without tickets.`);
    for (const t of show) rec.snap(step(s, t) + ending(s));
    return rec.frames;
  },
};
