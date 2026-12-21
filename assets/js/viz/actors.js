// Actors: an account with a private balance and a mailbox, and two senders.
// The reader decides which message is delivered next and when the account
// handles one. A real mailbox queue, as in the program on "Message Passing":
// the handler runs one message to completion before taking the next.
import { Recorder, inputError } from "./engine.js";

const W = 680;
const H = 340;
const SHOW = 8; // envelopes drawn before the row is cut off

const CODE = ["loop:", "  msg = mailbox.take_oldest()", "  if deposit: balance += n", "  if withdraw:", "    if balance >= n: balance -= n", "    else: refuse", "  if ask: reply(balance)"];

const PRESETS = {
  deposits: { balance: 0, left: [["deposit", 30], ["deposit", 20]], right: [["deposit", 50], ["deposit", 10]] },
  withdraw: { balance: 100, left: [["deposit", 50]], right: [["withdraw", 120]] },
  ask: { balance: 50, left: [["ask", 0]], right: [["withdraw", 30]] },
  waiting: { balance: 0, left: [], right: [] },
};

let uid = 0;

function msgLabel(m) {
  if (m.kind === "ask") return "balance?";
  if (m.kind === "request") return "request";
  return `${m.kind === "deposit" ? "+" : "-"}${m.n}`;
}

function newState(params) {
  const preset = PRESETS[params.preset] ? params.preset : "deposits";
  const p = PRESETS[preset];
  const mk = (side) => ([kind, n]) => ({ id: `m${uid++}`, kind, n, from: side });
  return {
    preset,
    limit: params.mailbox === "4" ? 4 : Infinity,
    speed: Math.max(1, Math.min(4, Number(params.speed) || 1)),
    balance: p.balance,
    mailbox: [],
    pending: { left: p.left.map(mk("left")), right: p.right.map(mk("right")) },
    refused: 0,
    handled: [],
    total: p.balance + [...p.left, ...p.right].filter(([k]) => k === "deposit").reduce((a, [, n]) => a + n, 0),
    reply: null,
    knows: null,
    flying: null,
    current: null,
    stream: 0,
    flash: null,
  };
}

function senderPos(side) {
  return side === "left" ? { x: 80, y: 120 } : { x: 600, y: 120 };
}

function boxPos(i) {
  return { x: 196 + Math.min(i, SHOW - 1) * 41, y: 236 };
}

function draw(s) {
  const scene = [];
  if (s.preset === "waiting") return drawWaiting(s, scene);
  scene.push({ k: "node", id: "account", shape: "rect", x: 340, y: 118, w: 150, h: 76, label: `balance ${s.balance}`, sub: "account actor", state: s.flash?.account });
  scene.push({ k: "box", id: "mailbox", x: 170, y: 208, w: 340, h: 56, label: `mailbox${s.limit === Infinity ? "" : " (limit 4)"}`, variant: "outline", state: s.mailbox.length >= s.limit ? "warn" : undefined });
  for (const side of ["left", "right"]) {
    const p = senderPos(side);
    scene.push({ k: "box", id: `sender-${side}`, x: p.x - 66, y: p.y - 50, w: 132, h: 100, label: side === "left" ? "left sender" : "right sender", variant: "outline" });
    const list = s.pending[side];
    const waiting = list.length && s.mailbox.length >= s.limit;
    scene.push({ k: "text", id: `todo-${side}`, x: p.x, y: p.y + 30, text: list.length ? `to send: ${list.map(msgLabel).join(", ")}` : s.speed > 1 && s.preset === "deposits" ? "keeps sending" : "nothing to send", size: 11, variant: "muted" });
    if (waiting) scene.push({ k: "text", id: `wait-${side}`, x: p.x, y: p.y + 64, text: "waiting: mailbox full", size: 12, state: "warn" });
    if (side === "left" && s.knows != null) scene.push({ k: "text", id: "knows", x: p.x, y: p.y + 64, text: `believes balance = ${s.knows}`, size: 12, state: "path" });
  }
  s.mailbox.forEach((m, i) => {
    if (i >= SHOW) return;
    const b = boxPos(i);
    scene.push({ k: "node", id: m.id, shape: "rect", x: b.x, y: b.y, w: 36, h: 28, label: msgLabel(m), state: m.from === "left" ? "compare" : "path" });
  });
  if (s.mailbox.length > SHOW) scene.push({ k: "text", id: "more", x: 520, y: 236, text: `+${s.mailbox.length - SHOW} more`, anchor: "start", state: "warn" });
  if (s.flying) {
    const f = s.flying;
    scene.push({ k: "node", id: f.m.id, shape: "rect", x: f.x, y: f.y, w: 36, h: 28, label: f.label || msgLabel(f.m), state: f.state || (f.m.from === "left" ? "compare" : "path") });
  }
  scene.push({ k: "text", id: "order", x: 340, y: 300, text: s.handled.length ? `handled: ${s.handled.join(", ")}` : "", size: 12, variant: "mono" });
  return scene;
}

function drawWaiting(s, scene) {
  for (const [id, x, other] of [["A", 200, "B"], ["B", 480, "A"]]) {
    scene.push({ k: "node", id: `actor-${id}`, shape: "rect", x, y: 110, w: 150, h: 70, label: `actor ${id}`, sub: s.flash?.stuck ? `waiting for reply from ${other}` : "", state: s.flash?.stuck ? "warn" : "active" });
    scene.push({ k: "box", id: `mb-${id}`, x: x - 75, y: 196, w: 150, h: 50, label: "mailbox", variant: "outline" });
  }
  for (const m of s.mailbox) scene.push({ k: "node", id: m.id, shape: "rect", x: m.x, y: m.y, w: 70, h: 28, label: `from ${m.from}`, state: "compare" });
  return scene;
}

function panels(s) {
  return [
    { label: "Balance", value: s.balance },
    { label: "Messages waiting", value: s.mailbox.length, state: s.mailbox.length > 4 ? "warn" : undefined },
    { label: "Withdrawals refused", value: s.refused, state: s.refused ? "warn" : undefined },
  ];
}

function deliver(s, side, rec, quiet = false) {
  const list = s.pending[side];
  if (!list.length) {
    if (s.speed > 1 && s.preset === "deposits") list.push({ id: `m${uid++}`, kind: "deposit", n: 10, from: side, streamed: true });
    else throw inputError(`The ${side} sender has nothing left to send.`);
  }
  if (s.mailbox.length >= s.limit) throw inputError("The mailbox is full (limit 4), so the sender must wait until the account handles a message.");
  const m = list.shift();
  if (m.streamed) s.total += m.n;
  const from = senderPos(side);
  s.flying = { m, x: from.x, y: from.y };
  if (!quiet) rec.snap(`The ${side} sender sends ${msgLabel(m)}.`, { panels: panels(s) });
  s.flying = null;
  s.mailbox.push(m);
  if (!quiet) rec.snap(`${msgLabel(m)} joins the back of the mailbox. Messages wait there in arrival order; nothing has touched the balance yet.`, { line: 2, panels: panels(s) });
}

function handle(s, rec) {
  if (!s.mailbox.length) throw inputError("The mailbox is empty, so the account has nothing to handle. Deliver a message first.");
  const m = s.mailbox.shift();
  s.flying = { m, x: 340, y: 160 };
  rec.snap(`The account takes the oldest message, ${msgLabel(m)}, and runs its handler to the end before looking at the next one.`, { line: 2, panels: panels(s) });
  s.flying = null;
  let cap;
  let line;
  if (m.kind === "deposit") {
    s.balance += m.n;
    s.flash = { account: "done" };
    line = 3;
    cap = `Deposit of ${m.n}: the balance is now ${s.balance}. Only the account ever touches its balance, so no update can be lost.`;
    if (s.preset === "deposits" && !s.mailbox.length && !s.pending.left.length && !s.pending.right.length) cap += ` Every deposit is in. The balance is the total, ${s.total}, whatever order you chose, because the mailbox turned concurrent requests into one line.`;
  } else if (m.kind === "withdraw") {
    line = 5;
    if (s.balance >= m.n) {
      s.balance -= m.n;
      s.flash = { account: "done" };
      cap = `Withdrawal of ${m.n} succeeds: the balance is now ${s.balance}.`;
    } else {
      s.refused++;
      s.flash = { account: "warn" };
      line = 6;
      cap = `Withdrawal of ${m.n} is refused: the balance is only ${s.balance}. No data was damaged, but the result still depended on which message arrived first.`;
      if (s.preset === "ask" && m.from === "left") cap = `The left sender's withdrawal of ${m.n} arrives too late: the balance it was told about has changed. Asking and then acting is two messages, and other messages can run in between. Refused.`;
    }
  } else if (m.kind === "ask") {
    line = 7;
    s.flying = { m, x: 340, y: 160, label: `balance ${s.balance}`, state: "done" };
    rec.snap(`The account replies with its balance, ${s.balance}.`, { line, panels: panels(s) });
    const from = senderPos("left");
    s.flying = { m, x: from.x, y: from.y, label: `balance ${s.balance}`, state: "done" };
    s.knows = s.balance;
    rec.snap(`The reply reaches the left sender: "balance is ${s.balance}". It decides to withdraw all ${s.balance}, and queues that message.`, { line, panels: panels(s) });
    s.flying = null;
    s.pending.left.push({ id: `m${uid++}`, kind: "withdraw", n: s.balance, from: "left" });
    cap = "The left sender's withdrawal is ready to send. Deliver the right sender's withdrawal first and see what the left sender's knowledge is worth.";
  }
  s.handled.push(`${msgLabel(m)}${s.flash?.account === "warn" ? " (refused)" : ""}`);
  rec.snap(cap, { line, panels: panels(s) });
}

export default {
  title: "Actors: a mailbox turns concurrent requests into a line",
  size: [W, H],
  layout: "wide",
  legend: [
    ["compare", "from the left sender"],
    ["path", "from the right sender"],
    ["done", "handled"],
    ["warn", "refused or stuck"],
  ],
  code: CODE,
  fields: [
    { name: "preset", label: "Preset", type: "select", value: "deposits", options: [
      { value: "deposits", label: "Deposits" },
      { value: "withdraw", label: "Deposit and withdraw" },
      { value: "ask", label: "Ask then act" },
      { value: "waiting", label: "Waiting on each other" },
    ] },
    { name: "mailbox", label: "Mailbox", type: "select", value: "unbounded", options: [{ value: "unbounded", label: "Unbounded" }, { value: "4", label: "Limit of 4" }] },
    { name: "speed", label: "Sender speed", type: "range", min: 1, max: 4, step: 1, value: 1 },
  ],
  actions: [
    { id: "left", label: "Deliver from left", primary: true },
    { id: "right", label: "Deliver from right" },
    { id: "handle", label: "Handle next message" },
    { id: "reset", label: "Reset" },
  ],
  runLabel: "Reset",

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    if (s.preset === "waiting") {
      s.mailbox = [];
      rec.snap("Two actors, A and B. Each needs something from the other before it can carry on.", { panels: [] });
      s.mailbox.push({ id: "ra", from: "A", x: 200, y: 150 }, { id: "rb", from: "B", x: 480, y: 150 });
      rec.snap("Each sends a request to the other.", { panels: [] });
      s.mailbox[0].x = 480;
      s.mailbox[0].y = 221;
      s.mailbox[1].x = 200;
      s.mailbox[1].y = 221;
      s.flash = { stuck: true };
      rec.snap("Each request sits unread in a mailbox, because each actor is waiting for a reply before it reads its mailbox. A waits for B and B waits for A: a deadlock with no locks at all.", { panels: [{ label: "Unread requests", value: 2, state: "warn" }] });
      return { state: s, frames: rec.frames };
    }
    const intros = {
      deposits: "Both senders have deposits for the account. Deliver them in any order, and handle them whenever you like.",
      withdraw: "The account holds 100. The left sender deposits 50 and the right sender withdraws 120. Try delivering them in each order.",
      ask: "The account holds 50. The left sender asks for the balance, then withdraws whatever it was told. The right sender withdraws 30.",
    };
    let intro = intros[s.preset];
    if (s.speed > 1 && s.preset === "deposits") intro += ` Each time the account handles a message, the senders deliver ${s.speed} more.`;
    rec.snap(intro, { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    if (s.preset === "waiting") throw inputError("A is waiting for B's reply and B is waiting for A's, so neither reads its mailbox. Nothing can move. Press Reset.");
    s.flash = null;
    const rec = new Recorder(() => draw(s));
    if (id === "handle") {
      handle(s, rec);
      if (s.speed > 1 && s.preset === "deposits") {
        let sent = 0;
        for (let i = 0; i < s.speed; i++) {
          if (s.mailbox.length >= s.limit) break;
          deliver(s, i % 2 ? "right" : "left", rec, true);
          sent++;
        }
        const msg = sent < s.speed ? ` The mailbox is full, so the senders wait: the limit pushes back on them.` : ` The senders deliver ${sent} more while the account handled one, so the mailbox grows: ${s.mailbox.length} waiting.`;
        rec.snap(`Meanwhile the senders keep going.${msg}`, { panels: panels(s) });
      }
    } else {
      deliver(s, id, rec);
    }
    return rec.frames;
  },
};
