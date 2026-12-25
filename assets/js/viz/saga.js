// An orchestrated saga over three services (the page's example: reserve
// stock, charge the card, book a courier), with compensations run in
// reverse. The reply of the charge can get lost, and the reader chooses what
// the orchestrator makes of the silence. A second scenario shows the
// dual-write problem and the outbox.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 420;
const SX = [140, 360, 580];

const STEPS = [
  { svc: 0, name: "reserve stock", undo: "release stock" },
  { svc: 1, name: "charge card", undo: "refund card" },
  { svc: 2, name: "book courier", undo: "cancel booking" },
];
const SERVICES = ["the warehouse", "the payment company", "the courier service"];
const NAMES = ["warehouse", "payment company", "courier service"];

function newState(params) {
  return {
    scenario: params.scenario === "outbox" ? "outbox" : "order",
    fail: params.fail === "step3",
    lost: params.fail === "lost", // the reply of the charge gets lost, once
    silence: ["same", "new", "no"].includes(params.silence) ? params.silence : "same",
    unsure: false,
    refundFails: params.refund === "fails" ? 2 : 0,
    // Order saga.
    order: "none",
    rows: ["stock 5, reserved 0", "charged 0, refunded 0", "no booking"],
    flash: {},
    pc: 0, // next forward step
    undo: null, // index of the next compensation, counting down
    done: [],
    finished: false,
    committed: 0,
    compensations: 0,
    published: 0,
    journal: [],
    attempt: 0,
    call: null, // { svc, label, state, back }
    // Outbox.
    outbox: params.outbox === "on",
    ob: { pc: 0, down: false, orders: [], outRows: [], broker: [], seen: [], dropped: 0, missing: false },
  };
}

function drawOrder(s) {
  const scene = [];
  scene.push({ k: "node", id: "orch", shape: "rect", x: 360, y: 55, w: 170, h: 46, label: "orchestrator", sub: `order: ${s.order}`, state: s.order === "CANCELLED" ? "warn" : s.order === "CONFIRMED" ? "done" : "active" });
  const list = STEPS.map((st, i) => {
    let mark = "  ";
    if (s.done.includes(i)) mark = "✓ ";
    if (s.journal.includes(`failed ${i}`)) mark = "✗ ";
    if (s.journal.includes(`undone ${i}`)) mark = "↺ ";
    if (s.undo == null && i === s.pc && !s.finished) mark = "▶ ";
    if (s.undo === i) mark = "◀ ";
    return `${mark}${i + 1}. ${st.name}`;
  });
  list.forEach((t, i) => scene.push({ k: "text", id: `step${i}`, x: 24, y: 36 + i * 20, text: t, anchor: "start", size: 12, variant: "mono", state: t.startsWith("▶") || t.startsWith("◀") ? "active" : t.startsWith("✗") ? "warn" : t.startsWith("↺") ? "path" : t.startsWith("✓") ? "done" : "muted" }));
  SERVICES.forEach((_, i) => {
    scene.push({ k: "node", id: `svc${i}`, shape: "rect", x: SX[i], y: 200, w: 130, h: 44, label: NAMES[i], state: s.call && s.call.svc === i ? s.call.state : undefined });
    scene.push({ k: "node", id: `db${i}`, shape: "rect", x: SX[i], y: 300, w: 196, h: 40, label: s.rows[i], sub: "local database", state: s.flash[i] ?? "done" });
    scene.push({ k: "edge", id: `dbl${i}`, x1: SX[i], y1: 222, x2: SX[i], y2: 280, state: "muted" });
  });
  if (s.call) {
    scene.push({ k: "edge", id: "call", x1: 360, y1: 92, x2: SX[s.call.svc], y2: 178, arrow: true, label: s.call.label, state: s.call.state });
  }
  return scene;
}

function drawOutbox(s) {
  const o = s.ob;
  const scene = [];
  scene.push({ k: "node", id: "o-svc", shape: "rect", x: 150, y: 90, w: 140, h: 46, label: "order service", sub: o.down ? "crashed" : "up", state: o.down ? "ghost" : "active" });
  scene.push({ k: "node", id: "o-db", shape: "rect", x: 150, y: 250, w: 200, h: 56, label: `orders: ${o.orders.join(", ") || "none"}`, sub: s.outbox ? `outbox: ${o.outRows.map((r) => `${r.id}${r.sent ? " (sent)" : ""}`).join(", ") || "empty"}` : "no outbox table", state: "done" });
  scene.push({ k: "edge", id: "o-dbl", x1: 150, y1: 113, x2: 150, y2: 222, state: "muted" });
  if (s.outbox) {
    scene.push({ k: "node", id: "o-relay", shape: "rect", x: 360, y: 250, w: 110, h: 40, label: "relay", sub: "reads the outbox", state: o.down ? "ghost" : undefined });
    scene.push({ k: "edge", id: "o-rl", x1: 250, y1: 250, x2: 305, y2: 250, state: "muted" });
  }
  scene.push({ k: "node", id: "o-broker", shape: "rect", x: 360, y: 90, w: 150, h: 46, label: "message broker", sub: o.broker.length ? o.broker.join(", ") : "no events", state: o.missing ? "warn" : o.broker.length ? "done" : undefined });
  scene.push({ k: "node", id: "o-cons", shape: "rect", x: 570, y: 90, w: 150, h: 46, label: "consumer", sub: o.seen.length ? `processed ${o.seen.join(", ")}` : "nothing yet", state: o.missing ? "warn" : undefined });
  if (o.dropped) scene.push({ k: "text", id: "o-dup", x: 570, y: 140, text: `dropped ${o.dropped} duplicate${o.dropped > 1 ? "s" : ""} by id`, size: 12, state: "path" });
  if (o.missing) scene.push({ k: "text", id: "o-miss", x: 360, y: 140, text: "event OrderCreated never sent", size: 12, state: "warn" });
  if (o.arrow) scene.push({ k: "edge", id: "o-arrow", ...o.arrow, arrow: true });
  return scene;
}

function draw(s) {
  return s.scenario === "outbox" ? drawOutbox(s) : drawOrder(s);
}

function panels(s) {
  if (s.scenario === "outbox") {
    return [
      { label: "Orders written", value: s.ob.orders.length },
      { label: "Events published", value: s.ob.broker.length },
      { label: "Events lost", value: s.ob.missing ? 1 : 0, state: s.ob.missing ? "warn" : undefined },
    ];
  }
  return [
    { label: "Steps committed", value: s.committed },
    { label: "Compensations run", value: s.compensations },
    { label: "Order status", value: s.order },
  ];
}

const KEY = "order-17";

function apply(s, i, forward) {
  const r = s.rows;
  if (i === 0) r[0] = forward ? "stock 4, reserved 1" : "stock 5, reserved 0";
  if (i === 1) r[1] = forward ? "charged 50, refunded 0" : "charged 50, refunded 50";
  if (i === 2) r[2] = "booked";
}

function stepOrder(s, rec) {
  s.flash = {};
  if (s.finished) throw inputError("The saga has finished. Press Reset to run it again.");
  if (s.order === "none") {
    s.order = "PENDING";
    s.call = null;
    rec.snap(`The orchestrator records order 17 as PENDING. Each of the next steps is a separate local transaction in another service, committed at once.`, { panels: panels(s) });
    return;
  }
  if (s.undo == null) {
    const i = s.pc;
    const st = STEPS[i];
    if (i === 1 && s.lost) {
      s.lost = false;
      s.unsure = true;
      s.call = { svc: i, label: `${st.name}: timeout`, state: "warn" };
      apply(s, i, true);
      s.flash[i] = "new";
      rec.snap("Step 2: the payment company charges the card and commits. But the reply gets lost. All that the orchestrator sees is a timeout. Was the card charged? It does not know. Three programmers would write three different things here.", { panels: panels(s) });
      return;
    }
    if (s.unsure) {
      s.unsure = false;
      if (s.silence === "no") {
        s.call = { svc: i, label: "timeout = no?", state: "warn" };
        s.journal.push(`failed ${i}`);
        s.undo = 0;
        rec.snap("The orchestrator takes the silence for a no. So step 2 has \"failed\", and there is nothing to refund. It begins to undo step 1.", { panels: panels(s) });
        return;
      }
      const twice = s.silence === "new";
      if (twice) s.rows[1] = "charged 100, refunded 0";
      s.call = { svc: i, label: twice ? "charge, new key" : "charge, same key", state: twice ? "warn" : "active" };
      s.flash[i] = twice ? "warn" : undefined;
      s.done.push(i);
      s.committed++;
      s.pc++;
      rec.snap(
        twice
          ? "The orchestrator asks again, and makes up a new key for the new attempt. For the payment company, this is another charge. The customer has paid twice."
          : `The orchestrator asks again with the same key, ${KEY}/charge. The payment company has seen this key. It changes nothing and sends the old answer: "charged". Now the orchestrator knows.`,
        { panels: panels(s) },
      );
      return;
    }
    if (i === 2 && s.fail) {
      s.call = { svc: i, label: st.name, state: "warn" };
      s.journal.push(`failed ${i}`);
      s.undo = 1;
      rec.snap(`Step 3: the courier service has nobody free. It says no and changes nothing. There is no rollback across services: the two finished steps must be taken back by compensating actions, the last one first.`, { panels: panels(s) });
      return;
    }
    s.call = { svc: i, label: st.name, state: "active" };
    apply(s, i, true);
    s.flash[i] = "new";
    s.done.push(i);
    s.committed++;
    s.pc++;
    if (s.pc === STEPS.length) {
      s.order = "CONFIRMED";
      s.finished = true;
      const paidTwice = s.rows[1].startsWith("charged 100");
      rec.snap(`Step 3: ${SERVICES[i]} commits "${st.name}". Every step succeeded, so the orchestrator marks the order CONFIRMED. ${paidTwice ? "Everything looks fine from here. Only the customer sees that they have paid twice." : "No locks were held across services at any point."}`, { panels: panels(s) });
    } else {
      rec.snap(`Step ${i + 1}: ${SERVICES[i]} commits "${st.name}" in its own database. Other clients can already see this change.`, { panels: panels(s) });
    }
    return;
  }
  // Compensating, newest first.
  const i = s.undo;
  const st = STEPS[i];
  if (i === 1 && s.attempt < s.refundFails) {
    s.attempt++;
    s.call = { svc: i, label: `${st.undo} (try ${s.attempt})`, state: "warn" };
    rec.snap(`The orchestrator asks for the refund, with the key ${KEY}/refund. The payment company is silent (attempt ${s.attempt}). There is no way back from the way back, so the orchestrator will ask again until it has worked. The key makes sure that nobody is refunded twice.`, { panels: panels(s) });
    return;
  }
  s.call = { svc: i, label: s.attempt ? `${st.undo} (try ${s.attempt + 1})` : st.undo, state: "path" };
  apply(s, i, false);
  s.flash[i] = "path";
  s.compensations++;
  s.journal.push(`undone ${i}`);
  s.undo = i - 1;
  if (i === 1) {
    rec.snap(`${s.attempt ? `Attempt ${s.attempt + 1} succeeds. ` : ""}The payment company commits the refund. The charge has still happened, and the statement shows both. A compensating action adds something new, it does not erase anything.`, { panels: panels(s) });
  } else {
    s.order = "CANCELLED";
    s.finished = true;
    s.undo = null;
    const stolen = s.rows[1] === "charged 50, refunded 0";
    if (stolen) s.flash[1] = "warn";
    rec.snap(
      stolen
        ? "The warehouse releases the guitar, and the orchestrator marks the order CANCELLED. Look at the payment company: 50 charged, nothing refunded. The customer has paid for an order that does not exist, and no program knows about it."
        : "The warehouse releases the guitar, and the orchestrator marks the order CANCELLED. The way back was taken in reverse order, each step as its own local commit. Everything is back, apart from a refund on the customer's statement.",
      { panels: panels(s) },
    );
  }
}

function stepOutbox(s, rec) {
  const o = s.ob;
  o.arrow = null;
  if (o.down) {
    o.down = false;
    if (!s.outbox) {
      if (o.pc === 1) {
        o.missing = true;
        o.pc = 3;
        rec.snap("The service restarts. Nothing remembers that an event was owed: the order is in the database, and OrderCreated will never be published. Downstream services never hear of this order. This is the dual-write problem.", { panels: panels(s) });
        return;
      }
      rec.snap("The service restarts. Nothing had been written yet, so the client gets an error and can retry the whole request.", { panels: panels(s) });
      return;
    }
    if (o.pc === 2) o.pc = 1;
    rec.snap(o.pc === 0 ? "The service restarts. Nothing was committed, so the client gets an error and retries." : "The service and its relay restart. The relay scans the outbox for rows not yet marked sent, and carries on from there.", { panels: panels(s) });
    return;
  }
  if (o.pc >= 3) throw inputError("This run is finished. Press Reset to try again.");
  if (o.pc === 0) {
    o.orders.push("#17");
    if (s.outbox) o.outRows.push({ id: "e17", sent: false });
    o.arrow = { x1: 150, y1: 113, x2: 150, y2: 222, state: "active", label: s.outbox ? "one transaction" : "write" };
    o.pc = 1;
    rec.snap(s.outbox ? "The service writes order #17 and an outbox row, event e17, in one local transaction. They commit together or not at all." : "The service writes order #17 to its database and commits. Next it must publish OrderCreated to the broker: a second, separate system.", { panels: panels(s) });
    return;
  }
  if (o.pc === 1) {
    o.broker.push("e17");
    publishTo(s, o);
    o.arrow = s.outbox ? { x1: 360, y1: 230, x2: 360, y2: 113, state: "active", label: "publish e17" } : { x1: 220, y1: 90, x2: 285, y2: 90, state: "active", label: "publish" };
    o.pc = s.outbox ? 2 : 3;
    rec.snap(s.outbox ? `The relay publishes e17 to the broker${o.republished ? " again: it had not marked the row sent before the crash. The consumer has seen e17 already and drops the duplicate by its id" : ""}.` : "The service publishes OrderCreated. The consumer processes it. This time both writes happened.", { panels: panels(s) });
    return;
  }
  // pc 2: mark sent.
  o.outRows[0].sent = true;
  o.arrow = { x1: 305, y1: 250, x2: 250, y2: 250, state: "done", label: "mark sent" };
  o.pc = 3;
  rec.snap("The relay marks e17 as sent. The order and its event are both out, and no crash point could have lost the event. A crash between publishing and marking can only cause a duplicate, which the consumer drops by id: at-least-once delivery.", { panels: panels(s) });
}

function publishTo(s, o) {
  if (o.seen.includes("e17")) {
    o.dropped++;
    o.republished = true;
  } else o.seen.push("e17");
}

export default {
  title: "A saga with compensations, and the outbox",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "step running"],
    ["new", "local commit"],
    ["path", "compensation"],
    ["warn", "failure or lost event"],
  ],
  fields: [
    { name: "scenario", label: "Scenario", type: "select", value: "order", options: [{ value: "order", label: "Order saga" }, { value: "outbox", label: "Outbox" }] },
    { name: "fail", label: "Failure", type: "select", value: "none", when: { scenario: "order" }, options: [{ value: "none", label: "Nothing fails" }, { value: "step3", label: "Fail at step 3" }, { value: "lost", label: "Reply of step 2 gets lost" }] },
    { name: "silence", label: "After a timeout", type: "select", value: "no", when: { scenario: "order", fail: "lost" }, options: [{ value: "no", label: "Take it for a no" }, { value: "new", label: "Ask again with a new key" }, { value: "same", label: "Ask again with the same key" }] },
    { name: "refund", label: "Refund", type: "select", value: "works", when: { scenario: "order", fail: "step3" }, options: [{ value: "works", label: "Refund works" }, { value: "fails", label: "Refund fails twice" }] },
    { name: "outbox", label: "Outbox", type: "select", value: "off", when: { scenario: "outbox" }, options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
  ],
  actions: [
    { id: "step", label: "Step", primary: true },
    { id: "read", label: "Read order status", when: { scenario: "order" } },
    { id: "crash", label: "Crash service", when: { scenario: "outbox" } },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap(
      s.scenario === "outbox"
        ? `One service must save an order and publish an event about it. Outbox ${s.outbox ? "on" : "off"}. Press Step, and Crash service at the moment you choose.`
        : "An order touches three services, each with its own database. The orchestrator runs one local transaction per step. Press Step.",
      { panels: panels(s) },
    );
    return { state: s, frames: rec.frames };
  },

  act(id, s) {
    const rec = new Recorder(() => draw(s));
    if (id === "step") {
      if (s.scenario === "outbox") stepOutbox(s, rec);
      else stepOrder(s, rec);
      return rec.frames;
    }
    if (id === "read") {
      s.flash = {};
      const st = s.order;
      if (st === "none") rec.snap("Another client asks for order 17's status: it does not exist yet.", { panels: panels(s) });
      else if (st === "PENDING") rec.snap(`Another client reads the order: PENDING, while the warehouse shows "${s.rows[0]}" and the payment company shows "${s.rows[1]}". A saga has no isolation, so its in-between states are visible. They must be safe to see: PENDING, not CONFIRMED.`, { panels: panels(s) });
      else rec.snap(`Another client reads the order: ${st}. The saga has finished.`, { panels: panels(s) });
      return rec.frames;
    }
    if (id === "crash") {
      const o = s.ob;
      if (o.down) throw inputError("The service is already down. Press Step to restart it.");
      if (o.pc >= 3) throw inputError("This run is finished. Press Reset to try again.");
      o.down = true;
      o.arrow = null;
      const where = o.pc === 0 ? "before writing anything" : o.pc === 1 ? (s.outbox ? "after the commit, before the relay publishes" : "after writing the order, before publishing") : "after publishing, before marking the outbox row sent";
      rec.snap(`The service crashes ${where}. Press Step to restart it.`, { panels: panels(s) });
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
