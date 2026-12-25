// A puzzle: change how a shop saves its prices while four servers take orders.
// After every step, each server saves one order and shows the others, so the
// reader sees at once which versions can't stand next to each other. The
// versions are those of the page's Python program, and so is the shortest way
// (14 steps).
import { Recorder, inputError } from "./engine.js";

const W = 560;
const H = 392;
const SERVERS = 4;
const SHORTEST = 14;
const VERSIONS = {
  V1: { reads: "price", writes: ["price"], color: "path", says: "writes price, shows price" },
  V2: { reads: "price", writes: ["price", "cents"], color: "active", says: "writes both, shows price" },
  V3: { reads: "cents", writes: ["price", "cents"], color: "new", says: "writes both, shows cents" },
  V4: { reads: "cents", writes: ["cents"], color: "done", says: "writes cents, shows cents" },
};
const PRICES = [1999, 500, 750, 1230, 99, 4200, 1650, 305, 890, 2475, 610, 1040];
const euros = (cents) => (cents / 100).toFixed(2);

function newState() {
  const s = { servers: Array(SERVERS).fill("V1"), columns: ["price"], orders: [], next: 1, steps: 0, noticed: 0, fresh: null, bad: null };
  for (let i = 0; i < 3; i++) save(s, "V1"); // orders from yesterday
  return s;
}

/** A server saves an order. It fills in the columns that its version knows. */
function save(s, version) {
  const cents = PRICES[(s.next - 1) % PRICES.length];
  const order = { n: s.next++, by: version };
  for (const column of VERSIONS[version].writes) order[column] = cents;
  s.orders.push(order);
}

/** One round of customers: every server saves an order, then shows all orders. */
function customers(s) {
  const seen = [];
  s.servers.forEach((version, i) => {
    const missing = VERSIONS[version].writes.find((c) => !s.columns.includes(c));
    if (missing) seen.push({ server: i, text: `Server ${i + 1} runs ${version} and wants to save an order. There is no column ${missing}, so the customer gets an error.` });
    else save(s, version);
  });
  s.servers.forEach((version, i) => {
    const { reads } = VERSIONS[version];
    if (!s.columns.includes(reads)) {
      seen.push({ server: i, text: `Server ${i + 1} runs ${version} and wants to show an order. There is no column ${reads}, so the customer gets an error.` });
      return;
    }
    const blank = s.orders.findLast((o) => o[reads] == null);
    if (blank) seen.push({ server: i, order: blank.n, column: reads, text: `Server ${i + 1} runs ${version} and shows order ${blank.n}, which ${blank.by} has saved. The field ${reads} is empty, so the customer sees no price.` });
  });
  s.noticed += seen.length;
  return seen;
}

const lost = (s) => s.orders.filter((o) => s.columns.every((c) => o[c] == null)).length;
const finished = (s) => s.servers.every((v) => v === "V4") && !s.columns.includes("price") && s.orders.every((o) => o.cents != null);

function draw(s) {
  const scene = [];
  s.servers.forEach((version, i) => {
    const v = VERSIONS[version];
    const x = 80 + i * 133;
    const bad = s.bad?.some((b) => b.server === i);
    scene.push({ k: "node", id: `server-${i}`, shape: "rect", x, y: 84, w: 118, h: 38, label: version, state: bad ? "warn" : v.color });
    scene.push({ k: "text", id: `server-name-${i}`, x, y: 52, text: `server ${i + 1}`, size: 12, variant: "muted" });
    scene.push({ k: "text", id: `server-says-${i}`, x, y: 118, text: v.says.split(", ")[0], size: 13, variant: "mono" });
    scene.push({ k: "text", id: `server-shows-${i}`, x, y: 135, text: v.says.split(", ")[1], size: 13, variant: "mono" });
  });

  const top = 184;
  const row = 27;
  const at = { price: 215, cents: 342 };
  scene.push({ k: "text", id: "table-name", x: 30, y: top - 14, text: "orders", variant: "title", size: 15, anchor: "start" });
  for (const column of s.columns) scene.push({ k: "text", id: `column-${column}`, x: at[column], y: top - 14, text: column, variant: "mono", size: 15, state: s.fresh === column ? "new" : undefined });
  scene.push({ k: "text", id: "column-by", x: 465, y: top - 14, text: "saved by", size: 13, variant: "muted" });

  // The oldest two orders, the newest four, and the one that somebody complains about.
  const first = s.orders.slice(0, 2);
  const newest = s.orders.slice(Math.max(2, s.orders.length - 4));
  const wrong = new Set((s.bad ?? []).map((b) => b.order).filter(Boolean));
  const shown = [...first, ...newest];
  const other = s.orders.find((o) => wrong.has(o.n) && !shown.includes(o));
  if (other) shown.splice(1, 1, other);
  const hidden = s.orders.length - shown.length;
  shown.forEach((o, i) => {
    const y = top + 13 + (i + (i >= 2 && hidden > 0 ? 1 : 0)) * row;
    scene.push({ k: "text", id: `n-${i}`, x: 30, y, text: `order ${o.n}`, size: 14, anchor: "start" });
    for (const column of s.columns) {
      const value = o[column];
      const isBad = s.bad?.some((b) => b.order === o.n && b.column === column);
      scene.push({ k: "node", id: `cell-${column}-${i}`, shape: "rect", x: at[column], y, w: 116, h: 23, label: value == null ? "empty" : column === "price" ? euros(value) : String(value), state: isBad ? "warn" : value == null ? "ghost" : s.fresh === column ? "new" : undefined });
    }
    scene.push({ k: "text", id: `by-${i}`, x: 465, y, text: o.by, size: 14, variant: "mono", state: VERSIONS[o.by].color });
  });
  if (hidden > 0) scene.push({ k: "text", id: "hidden", x: 30, y: top + 13 + 2 * row, text: `… ${hidden} more orders`, size: 13, variant: "muted", anchor: "start" });
  return scene;
}

function panels(s) {
  const gone = lost(s);
  return [
    { label: "Steps", value: s.steps },
    { label: "Customers who noticed it", value: s.noticed, state: s.noticed ? "warn" : undefined },
    { label: "Orders without any price", value: gone, state: gone ? "warn" : undefined },
  ];
}

export default {
  title: "Change it while it runs",
  size: [W, H],
  layout: "wide",
  legend: [
    ["path", "V1"],
    ["active", "V2"],
    ["new", "V3"],
    ["done", "V4"],
    ["warn", "a customer notices it"],
  ],
  fields: [
    { name: "version", label: "New version", type: "select", value: "V4", keep: true, options: Object.entries(VERSIONS).map(([value, v]) => ({ value, label: `${value}: ${v.says}` })) },
  ],
  actions: [
    { id: "one", label: "Update one server", primary: true },
    { id: "all", label: "Update all, one by one", primary: true },
    { id: "add", label: "Add the column cents" },
    { id: "copy", label: "Copy price to cents" },
    { id: "drop", label: "Drop the column price" },
    { id: "reset", label: "Reset" },
  ],

  setup() {
    const s = newState();
    const rec = new Recorder(() => draw(s));
    rec.snap("The shop saves its prices as 19.99. It shall save 1999 cents instead. Bring all four servers to V4 and get rid of the column price. The shop stays open, and no customer may notice anything.", { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params) {
    const rec = new Recorder(() => draw(s));
    const wasDone = finished(s);
    const step = (text) => {
      s.steps++;
      s.bad = null;
      rec.snap(`Step ${s.steps}: ${text}`, { panels: panels(s) });
      const before = s.orders.length;
      const seen = customers(s);
      s.fresh = null;
      s.bad = seen;
      let words;
      if (!seen.length) words = `Customers come. Orders ${before + 1} to ${s.orders.length} are saved, and every server can show every order. Nobody notices anything.`;
      else words = `${seen[0].text}${seen.length > 1 ? ` ${seen.length - 1} more ${seen.length === 2 ? "customer has" : "customers have"} trouble like this.` : ""}`;
      if (finished(s) && !wasDone && !seen.length) {
        if (!s.noticed) words = `Done in ${s.steps} steps, and nobody has noticed anything.${s.steps > SHORTEST ? ` There is a way with ${SHORTEST}.` : " There is no shorter way."}`;
        else words = `Done. But ${s.noticed} customers have noticed it on the way. Reset, and find a way on which nobody does.`;
      } else if (id === "drop" && lost(s)) {
        words += ` And ${lost(s)} orders have no price any more. No version can bring it back.`;
      }
      rec.snap(words, { panels: panels(s) });
    };
    if (s.steps > 200) throw inputError("That was a long way. Press Reset.");

    if (id === "add") {
      if (s.columns.includes("cents")) throw inputError("The column cents is there already.");
      s.columns = [...s.columns, "cents"];
      s.fresh = "cents";
      step("the table has a new column, cents. In all orders, it is empty.");
    } else if (id === "copy") {
      if (s.columns.length < 2) throw inputError(s.columns.includes("cents") ? "The column price is gone. There is nothing left to copy from." : "There is no column cents yet.");
      const empty = s.orders.filter((o) => o.cents == null && o.price != null);
      for (const o of empty) o.cents = o.price;
      s.fresh = "cents";
      step(empty.length ? `the price of ${empty.length} orders is copied into the column cents.` : "there was nothing to copy.");
    } else if (id === "drop") {
      if (!s.columns.includes("price")) throw inputError("The column price is gone already.");
      if (s.columns.length < 2) throw inputError("It is the only column with a price. Add the other one first.");
      s.columns = ["cents"];
      for (const o of s.orders) delete o.price;
      step("the column price is gone.");
    } else if (id === "one" || id === "all") {
      const version = VERSIONS[params.version] ? params.version : "V4";
      const todo = s.servers.map((v, i) => (v === version ? -1 : i)).filter((i) => i >= 0);
      if (!todo.length) throw inputError(`All four servers run ${version} already.`);
      for (const i of id === "one" ? todo.slice(0, 1) : todo) {
        const old = s.servers[i];
        s.servers[i] = version;
        step(`server ${i + 1} ran ${old}, and now it runs ${version}. It ${VERSIONS[version].says.replace(", shows", " and shows")}.`);
      }
    } else throw inputError("Unknown action.");
    return rec.frames;
  },
};
