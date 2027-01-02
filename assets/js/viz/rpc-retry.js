// A client charges a card through an unreliable network. Choose where the
// fault strikes and whether the request carries an idempotency key. The
// server follows the program on "Timeouts, Retries and Idempotency": with a
// key it answers repeats from its table instead of charging again.
import { Recorder, inputError } from "./engine.js";

const W = 680;
const H = 340;
const CX = 90;
const NX = 330;
const SX = 560;
const LANE_Y = 120;
const TIMES = ["never", "once", "twice", "three times", "four times"];

const CODE = ["on charge(amount, key):", "  if key in completed:", "    return completed[key]", "  take the money", "  completed[key] = reply", "  return reply"];

function newState(params) {
  return {
    fault: ["none", "request", "reply", "crash"].includes(params.fault) ? params.fault : "reply",
    key: ["none", "key", "atomic"].includes(params.key) ? params.key : "none",
    charges: [],
    table: [],
    sent: 0,
    started: false,
    token: null,
    timer: 0,
    serverDown: false,
    reply: null,
    flash: null,
  };
}

function draw(s) {
  const scene = [];
  scene.push({ k: "node", id: "client", shape: "rect", x: CX, y: LANE_Y - 50, w: 120, h: 44, label: "client", state: s.reply ? "done" : s.timer >= 1 ? "warn" : "path" });
  scene.push({ k: "box", id: "net", x: NX - 80, y: LANE_Y - 72, w: 160, h: 150, label: "network", variant: "outline" });
  scene.push({ k: "node", id: "server", shape: "rect", x: SX, y: LANE_Y - 50, w: 140, h: 44, label: s.serverDown ? "server (down)" : "server", state: s.serverDown ? "ghost" : undefined });
  scene.push({ k: "edge", id: "wire", x1: CX + 60, y1: LANE_Y, x2: SX - 70, y2: LANE_Y, state: "muted", dashed: true });
  // Client timeout bar
  scene.push({ k: "box", id: "timer-bg", x: CX - 60, y: LANE_Y + 30, w: 120, h: 12, variant: "outline" });
  scene.push({ k: "box", id: "timer", x: CX - 60, y: LANE_Y + 30, w: 120 * s.timer, h: 12, state: s.timer >= 1 ? "warn" : "active" });
  scene.push({ k: "text", id: "timer-label", x: CX, y: LANE_Y + 58, text: s.timer >= 1 ? "timed out" : s.reply ? `got: ${s.reply}` : "waiting for a reply", size: 12, state: s.timer >= 1 ? "warn" : s.reply ? "done" : undefined });
  // Server state: charges and the idempotency table
  scene.push({ k: "text", id: "charges-title", x: SX - 70, y: 196, text: "card charges", anchor: "start", variant: "title", size: 13 });
  s.charges.forEach((c, i) => scene.push({ k: "node", id: `charge${c.id}`, shape: "rect", x: SX - 49 + i * 46, y: 222, w: 42, h: 28, label: "$50", state: c.rolledBack ? "ghost" : s.charges.slice(0, i).some((d) => !d.rolledBack) ? "warn" : "done" }));
  if (!s.charges.length) scene.push({ k: "text", id: "no-charges", x: SX - 70, y: 222, text: "none", anchor: "start", variant: "muted" });
  if (s.key !== "none") {
    scene.push({ k: "text", id: "table-title", x: SX - 70, y: 262, text: "idempotency table", anchor: "start", variant: "title", size: 13 });
    s.table.forEach((row, i) => scene.push({ k: "text", id: `row${i}`, x: SX - 70, y: 286 + i * 20, text: `k-7f3: ${row}`, anchor: "start", variant: "mono", size: 12, state: s.flash?.row ? "path" : "done" }));
    if (!s.table.length) scene.push({ k: "text", id: "no-rows", x: SX - 70, y: 286, text: "empty", anchor: "start", variant: "muted" });
  }
  if (s.token) scene.push({ k: "node", id: s.token.id, shape: "rect", x: s.token.x, y: LANE_Y, w: s.token.w || 108, h: 26, label: s.token.label, state: s.token.state });
  return scene;
}

function panels(s) {
  const real = s.charges.filter((c) => !c.rolledBack).length;
  return [
    { label: "Requests sent", value: s.sent },
    { label: "Charges made", value: real, state: real >= 2 ? "warn" : real === 1 ? "done" : undefined },
  ];
}

let tokenSeq = 0;

function deliver(s, rec, fault, isRetry) {
  const id = `req${tokenSeq++}`;
  const keyText = s.key === "none" ? "" : " k-7f3";
  s.sent++;
  s.reply = null;
  s.timer = 0;
  s.token = { id, x: CX + 60, label: `charge $50${keyText}`, state: "compare", w: 130 };
  rec.snap(`${isRetry ? "The client retries: it sends the same request again" : "The client sends the charge"}${s.key === "none" ? ", with no key." : ", carrying idempotency key k-7f3."}`, { panels: panels(s) });
  if (fault === "request") {
    s.token = { ...s.token, x: NX, state: "warn" };
    rec.snap("The request is lost in the network. The server never sees it.", { panels: panels(s) });
    s.token = null;
    s.timer = 1;
    rec.snap("The client's timer runs out. The client has heard nothing. It cannot tell which of these happened: the request was lost, the server is slow, or the reply was lost.", { panels: panels(s) });
    return;
  }
  s.token = { ...s.token, x: NX };
  rec.snap("The request crosses the network.", { panels: panels(s) });
  s.token = { ...s.token, x: SX - 70 };
  if (s.key !== "none" && s.table.length) {
    s.flash = { row: true };
    rec.snap("The server finds key k-7f3 in its table. This request has been done before, so it returns the stored receipt and charges nothing.", { line: 3, panels: panels(s) });
    s.flash = null;
  } else {
    s.charges.push({ id: tokenSeq++ });
    const paid = s.charges.filter((c) => !c.rolledBack).length;
    rec.snap(paid >= 2 ? `The server has no record of this request${s.key === "none" ? " (there is no key to look up)" : ""}, so it charges the card again. The customer has now paid ${TIMES[paid]}.` : "The server charges the card $50.", { line: 4, panels: panels(s) });
    if (fault === "crash") {
      s.serverDown = true;
      s.token = null;
      if (s.key === "atomic") {
        s.charges[s.charges.length - 1].rolledBack = true;
        rec.snap("The server crashes before it saves the key. The charge and the key were in one transaction, so the database rolls back the charge as well: nothing happened.", { panels: panels(s) });
      } else {
        rec.snap(`The server crashes after charging and before saving the key.${s.key === "key" ? " The charge is permanent but the key row was never written." : ""}`, { panels: panels(s) });
      }
      s.serverDown = false;
      s.timer = 1;
      rec.snap("The server restarts. The client's timer runs out: it has heard nothing and cannot tell what happened.", { panels: panels(s) });
      return;
    }
    if (s.key !== "none") s.table.push("receipt for 50");
    if (s.key !== "none") rec.snap("The server saves the reply under key k-7f3.", { line: 5, panels: panels(s) });
  }
  s.token = { id: `rep${tokenSeq++}`, x: SX - 70, label: "receipt", state: "done" };
  rec.snap("The server sends the receipt back.", { line: 6, panels: panels(s) });
  if (fault === "reply") {
    s.token = { ...s.token, x: NX, state: "warn" };
    rec.snap("The reply is lost on the way back. The card has been charged, but the client does not know.", { panels: panels(s) });
    s.token = null;
    s.timer = 1;
    rec.snap("The client's timer runs out. It has heard nothing. It cannot tell this from a lost request.", { panels: panels(s) });
    return;
  }
  s.token = { ...s.token, x: CX + 60 };
  rec.snap("The receipt arrives.", { panels: panels(s) });
  s.token = null;
  s.reply = "receipt";
  const real = s.charges.filter((c) => !c.rolledBack).length;
  rec.snap(real >= 2 ? `The client has its receipt, and the card was charged ${TIMES[real]}. Every retry of an operation that is not idempotent runs it once more.` : "The client has its receipt, and the card was charged exactly once.", { panels: panels(s) });
}

export default {
  title: "A retry after a timeout",
  size: [W, H],
  layout: "wide",
  legend: [
    ["compare", "request"],
    ["done", "reply / charge"],
    ["warn", "lost or charged twice"],
    ["ghost", "rolled back"],
  ],
  code: CODE,
  fields: [
    { name: "fault", label: "Fault", type: "select", value: "reply", options: [
      { value: "none", label: "None" },
      { value: "request", label: "Drop the request" },
      { value: "reply", label: "Drop the reply" },
      { value: "crash", label: "Crash after charging, before saving the key" },
    ] },
    { name: "key", label: "Key", type: "select", value: "none", options: [
      { value: "none", label: "No key" },
      { value: "key", label: "Idempotency key" },
      { value: "atomic", label: "Key saved atomically with the charge" },
    ] },
  ],
  actions: [
    { id: "send", label: "Send", primary: true },
    { id: "retry", label: "Retry" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap("The client wants to charge a card $50 once. Press Send: the fault you chose strikes on the first attempt.", { panels: panels(s) });
    return { state: s, frames: rec.frames, code: CODE };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "send") {
      if (s.started) throw inputError("The request has been sent. Press Retry to send it again, or Reset to start over.");
      s.started = true;
      deliver(s, rec, s.fault, false);
    } else {
      if (!s.started) throw inputError("Nothing has been sent yet. Press Send first.");
      if (s.sent >= 4) throw inputError("Enough retries to see the pattern. Press Reset to try another fault or key.");
      deliver(s, rec, "none", true);
    }
    return rec.frames;
  },
};
