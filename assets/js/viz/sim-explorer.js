// One order, a clock and a network that do exactly what a plan says. The
// reader decides which message gets lost or slow, and looks for a plan with
// which the customer is charged twice. The model is the one of the page's
// Python program: "Try all plans" gives the same numbers there and here. Only
// the plans made by chance differ, because the generators differ.
import { Recorder, inputError, rng } from "./engine.js";

const W = 560;
const H = 480;
const LANES = { shop: 134, payments: 310, bank: 482 };
const HEAD = 82;
const TOP = 112;
const FIRST = 12; // a plan is about the first 12 messages

/** One evening. The same events in the same order as in the Python program. */
export function evening(plan, version) {
  const s = { story: [], charges: 0, told: false, ignored: [] };
  const todo = [];
  const paid = new Set();
  let now = 0;
  let number = 0;
  let busy = false;
  let written = false;

  const after = (seconds, what) => todo.push({ at: now + seconds, n: ++number, what });
  const send = (from, to, text, why, what) => {
    const n = s.story.length + 1;
    const luck = plan[n];
    const message = { n, at: now, from, to, text, why, luck, lands: null };
    s.story.push(message);
    if (luck !== "lost") {
      after(luck === "slow" ? 2.5 : 0.1, () => {
        message.lands = s.story.length; // the row of the message that this one sets off
        what();
      });
    }
  };

  const askTheBank = (why) => send("payments", "bank", "charge", why, () => {
    const again = version === "pass" && s.charges > 0;
    if (!again) s.charges++;
    const said = again ? "The bank knows order 42 already. It takes nothing, and says: charged." : s.charges > 1 ? "The bank takes 50 from the card. Again." : "The bank takes 50 from the card.";
    send("bank", "payments", "charged", said, () => {
      paid.add(42);
      written = true;
      send("payments", "shop", "paid", version === "pass" ? "Payments tells the shop." : version === "note" ? "The bank has answered, and payments tells the shop." : "Now payments writes down order 42, and tells the shop.", () => { s.told = true; });
    });
    s.story.at(-1).took = again ? 0 : s.charges;
  });

  const pay = () => {
    const known = paid.has(42) && version !== "pass";
    if (known) {
      send("payments", "shop", "paid already", written ? "Order 42 is in the notes. No need to ask the bank." : "Order 42 is in the notes, so it must be paid. Nobody has asked whether the bank ever knew.", () => { s.told = true; });
      return;
    }
    if (version === "busy" && busy) {
      s.ignored.push(s.story.length);
      return;
    }
    busy = true;
    const second = s.story.some((m) => m.to === "bank");
    if (version === "note") {
      paid.add(42);
      askTheBank("Payments writes down order 42 first, and then asks the bank.");
    } else if (version === "pass") askTheBank(second ? "Payments asks the bank again. It's always the same order 42." : "Payments asks the bank, and names the order: 42.");
    else askTheBank(second ? "Nothing about order 42 is in the notes, because no answer has come from the bank. So payments asks the bank once more." : "Nothing about order 42 is in the notes. So payments asks the bank.");
  };

  const ask = (attempt) => {
    if (s.told || attempt > 4) return;
    send("shop", "payments", "pay 42", attempt === 1 ? "The shop wants the money for order 42." : "A second has passed without an answer. The shop asks again.", pay);
    after(1, () => ask(attempt + 1));
  };

  ask(1);
  while (todo.length) {
    let next = 0;
    for (let i = 1; i < todo.length; i++) if (todo[i].at < todo[next].at || (todo[i].at === todo[next].at && todo[i].n < todo[next].n)) next = i;
    const [event] = todo.splice(next, 1);
    now = event.at;
    event.what();
  }
  s.complaint = s.charges > 1 ? "twice" : s.told && !s.charges ? "never" : !s.told ? "silent" : null;
  return s;
}

/** All plans with at most so many faults, the ones with few faults first. */
export function* everyPlan(most) {
  function* pick(many, from, plan) {
    if (!many) {
      yield plan;
      return;
    }
    for (let n = from; n <= FIRST - many + 1; n++) for (const luck of ["lost", "slow"]) yield* pick(many - 1, n + 1, { ...plan, [n]: luck });
  }
  for (let many = 0; many <= most; many++) yield* pick(many, 1, {});
}

const COMPLAINTS = {
  twice: "The customer has paid more than once.",
  never: "The shop was told \"paid\", but nobody has charged the card. The shop sends the goods for nothing.",
  silent: "The shop never gets an answer. It doesn't know whether the customer has paid.",
};
const words = (plan) => {
  const list = Object.entries(plan).map(([n, luck]) => `${n} ${luck}`);
  return list.length ? list.join(", ") : "none";
};
function draw(view) {
  const { run, plan, shown } = view;
  const scene = [];
  const rows = run.story.length;
  const high = Math.min(38, (H - TOP - 14) / rows);
  const y = (row) => TOP + row * high;
  for (const [lane, x] of Object.entries(LANES)) {
    scene.push({ k: "node", id: `lane-${lane}`, shape: "rect", x, y: HEAD, w: 100, h: 28, label: lane });
    scene.push({ k: "edge", id: `line-${lane}`, x1: x, y1: HEAD + 15, x2: x, y2: y(rows) + 8, state: "muted", dashed: true });
  }
  scene.push({ k: "text", id: "head-n", x: 22, y: HEAD, text: "no.", size: 13, variant: "muted" });
  scene.push({ k: "text", id: "head-t", x: 60, y: HEAD, text: "sec.", size: 13, variant: "muted" });
  run.story.slice(0, shown).forEach((m, i) => {
    const luck = plan[m.n];
    const state = luck === "lost" ? "warn" : luck === "slow" ? "active" : "path";
    const x0 = LANES[m.from];
    const x1 = LANES[m.to];
    const dir = Math.sign(x1 - x0);
    const y0 = y(i);
    scene.push({ k: "node", id: `n-${m.n}`, x: 22, y: y0, r: 10, label: String(m.n), state: luck ? state : undefined });
    scene.push({ k: "text", id: `t-${m.n}`, x: 60, y: y0, text: m.at.toFixed(1), size: 13, variant: "mono" });
    const label = luck && m.text.length < 9 ? `${m.text} (${luck})` : m.text;
    // On the way back, the label stands between this arrow and the one before it.
    let place = { x: x0 + 9, y: y0 - 6, anchor: "start" };
    if (dir < 0) place = luck === "slow" ? { x: x0 - 60, y: y0 + 16, anchor: "middle" } : { x: x0 - 90, y: y0, anchor: "middle" };
    scene.push({ k: "text", id: `l-${m.n}`, ...place, text: label, size: 14, state: luck ? state : undefined });
    if (luck === "lost") {
      const end = x0 + dir * 112;
      scene.push({ k: "path", id: `a-${m.n}`, points: [[x0, y0], [end, y0 + high * 0.6]], state });
      scene.push({ k: "dot", id: `x-${m.n}`, x: end + dir * 7, y: y0 + high * 0.64, r: 6, shape: "cross", state });
    } else {
      const down = y(m.lands ?? rows) - 3;
      const points = luck === "slow" ? [[x0, y0], [x0 + dir * 112, y0 + 6], [x1 - dir * 3, down]] : [[x0, y0], [x1 - dir * 3, down]];
      scene.push({ k: "path", id: `a-${m.n}`, points, state, arrow: true });
    }
    if (m.took) scene.push({ k: "text", id: `took-${m.n}`, x: LANES.bank + 12, y: y0, text: "−50", size: 16, anchor: "start", variant: "title", state: m.took > 1 ? "warn" : "done" });
  });
  run.ignored.forEach((row, i) => {
    if (shown >= row) scene.push({ k: "text", id: `ignored-${i}`, x: LANES.payments + 8, y: y(row) - 2, text: "not again!", size: 14, anchor: "start", variant: "muted" });
  });
  return scene;
}

function panels(s, view, end) {
  const { run, plan } = view;
  const list = [{ label: "Trouble with message", value: words(plan) }];
  if (end) {
    list.push({ label: "Charged", value: `${run.charges}×`, state: run.charges === 1 ? undefined : "warn" });
    list.push({ label: "The shop heard", value: run.told ? "paid" : "nothing", state: run.told ? undefined : "warn" });
  }
  if (s.search) list.push({ label: "All plans", value: s.search });
  return list;
}

/** Every message is one frame. The last one says how the evening ended. */
function film(s, intro) {
  const run = evening(s.plan, s.version);
  const view = { run, plan: s.plan, shown: 0 };
  const rec = new Recorder(() => draw(view));
  s.length = run.story.length;
  const ignore = (row) => {
    if (run.ignored.includes(row)) rec.snap("Payments is still busy with order 42. It does nothing, and doesn't answer.", { panels: panels(s, view, false) });
  };
  run.story.forEach((m, i) => {
    ignore(i);
    view.shown = i + 1;
    const luck = m.luck === "lost" ? " This message gets lost." : m.luck === "slow" ? " This message needs 2.5 seconds." : "";
    rec.snap(`${m.why}${luck}`, { panels: panels(s, view, false) });
  });
  ignore(run.story.length);
  const end = run.complaint ? COMPLAINTS[run.complaint] : "The customer has paid once, and the shop knows it.";
  rec.snap(`${intro ? `${intro} ` : ""}${end}`, { panels: panels(s, view, true) });
  return rec.frames;
}

function chance(seed) {
  const r = rng(seed);
  const plan = {};
  for (let n = 1; n <= FIRST; n++) if (r.uniform() < 0.2) plan[n] = r.uniform() < 0.5 ? "lost" : "slow";
  return plan;
}

export default {
  title: "You are the bad luck",
  size: [W, H],
  layout: "wide",
  clickable: true,
  legend: [
    ["path", "a message, 0.1 seconds"],
    ["active", "slow, 2.5 seconds"],
    ["warn", "lost, or a mistake"],
  ],
  fields: [
    {
      name: "version", label: "Payments", type: "select", value: "asis", keep: true, action: "again",
      options: [
        { value: "asis", label: "as it is: notes the order at the end" },
        { value: "note", label: "repair 1: notes the order first" },
        { value: "busy", label: "repair 2: one request at a time" },
        { value: "pass", label: "repair 3: tells the bank the number" },
      ],
    },
    { name: "message", label: "Message", type: "select", value: "1", keep: true, options: Array.from({ length: FIRST }, (_, i) => ({ value: String(i + 1), label: `no. ${i + 1}` })) },
  ],
  actions: [
    { id: "lose", label: "Lose it", primary: true },
    { id: "slow", label: "Make it slow", primary: true },
    { id: "reset", label: "No trouble" },
    { id: "chance", label: "By chance" },
    { id: "all", label: "Try all plans" },
  ],

  setup(params) {
    const s = { plan: {}, version: params.version || "asis", seed: 0, search: null, length: 0 };
    return { state: s, frames: film(s, "An evening without trouble, with four messages.") };
  },

  act(id, s, params, options) {
    const version = ["asis", "note", "busy", "pass"].includes(params.version) ? params.version : "asis";
    if (version !== s.version) s.search = null;
    s.version = version;
    let intro = "";
    let set = null;
    const change = (n, luck) => {
      if (n > s.length) throw inputError(`This evening has only ${s.length} messages. Choose one of them.`);
      const plan = { ...s.plan };
      if (luck && plan[n] !== luck) plan[n] = luck;
      else delete plan[n];
      s.plan = plan;
      intro = plan[n] ? `Message ${n} ${luck === "lost" ? "got lost" : "was slow"}.` : `Message ${n} arrives as usual again.`;
    };

    if (id === "click") {
      const hit = /^[nltax]-(\d+)$/.exec(options?.target ?? "");
      if (!hit) return null;
      const n = Number(hit[1]);
      if (n > FIRST) return null;
      change(n, { lost: "slow", slow: null }[s.plan[n]] ?? (s.plan[n] ? null : "lost"));
      set = { message: String(n) };
    } else if (id === "lose" || id === "slow") change(Number(params.message) || 1, id === "lose" ? "lost" : "slow");
    else if (id === "chance") {
      s.seed++;
      const { story } = evening(chance(s.seed), s.version);
      s.plan = Object.fromEntries(story.filter((m) => m.luck).map((m) => [m.n, m.luck]));
      intro = `Seed ${s.seed} has made this plan.`;
    } else if (id === "all") {
      const count = { twice: 0, never: 0, silent: 0 };
      let first = null;
      let plans = 0;
      for (const plan of everyPlan(3)) {
        plans++;
        const { complaint } = evening(plan, s.version);
        if (!complaint) continue;
        count[complaint]++;
        first ??= plan;
      }
      const bad = count.twice + count.never + count.silent;
      s.plan = first ?? {};
      s.search = bad ? `${bad} of ${plans} are bad` : `0 of ${plans} are bad`;
      if (first) {
        const list = [[count.twice, "charged more than once"], [count.never, "never charged"], [count.silent, "no answer"]].filter(([n]) => n).map(([n, what]) => `${n} times ${what}`);
        intro = `All ${plans} plans with up to three faults: ${list.join(", ")}. This is the shortest one of them.`;
      } else intro = `None of the ${plans} plans with up to three faults goes wrong. This is the evening without trouble.`;
    } else if (id === "again") intro = Object.keys(s.plan).length ? "The same trouble for the other program." : "The other program, without trouble.";
    else throw inputError("Unknown action.");

    const frames = film(s, intro);
    frames.startAt = frames.length - 1;
    if (set) frames.set = set;
    return frames;
  },
};
