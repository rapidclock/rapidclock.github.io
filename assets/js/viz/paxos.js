// Single-decree Paxos, message by message. Two proposers, three acceptors,
// a small discrete-time network. Each scenario is a script of when the
// proposers start, crash and restart; everything else follows from the
// protocol. "Drop next message" loses the next delivery from the frame on
// screen and runs the rest again, so the reader can test the safety claim.
import { Recorder, inputError, rng } from "./engine.js";
import { message } from "./dist.js";

const W = 720;
const H = 380;
const ACC = ["a1", "a2", "a3"];
const ACC_POS = [
  { x: 590, y: 115 },
  { x: 590, y: 225 },
  { x: 590, y: 335 },
];
const PROP_POS = { P1: { x: 120, y: 150 }, P2: { x: 120, y: 300 } };
const WANTS = { P1: "red", P2: "blue" };
const SEND = 2; // ticks from a proposer to an acceptor
const REPLY = 2; // ticks back
const THINK = 3; // ticks between a promise majority and sending accept
const TIMEOUT = 12;
const MAX_TICKS = 90;

const CODE = [
  "proposer(ballot, wanted):",
  "  send prepare(ballot) to the acceptors",
  "  wait for promises from a majority",
  "  seen = accepted values reported in the promises",
  "  value = highest-ballot value in seen, else wanted",
  "  send accept(ballot, value)",
  "  chosen once a majority accepts",
  "acceptor on prepare(n):",
  "  if n > promised: promised = n; reply promise(accepted)",
  "  else: reply refuse(promised)",
  "acceptor on accept(n, v):",
  "  if n >= promised: promised = n; accepted = (n, v); reply ok",
  "  else: reply refuse(promised)",
];

const SCENARIOS = {
  one: {
    intro: "One proposer, P1, wants red. Watch the two phases.",
    script: [{ t: 0, p: "P1", do: "start", ballot: 1, targets: [0, 1, 2] }],
  },
  late: {
    intro: "P1 gets red chosen. Later P2, which wants blue, starts its own attempt with ballot 2.",
    script: [
      { t: 0, p: "P1", do: "start", ballot: 1, targets: [0, 1, 2] },
      { t: 14, p: "P2", do: "start", ballot: 2, targets: [0, 1, 2] },
    ],
  },
  crash: {
    intro: "P1 talks to a1 and a2 only, and crashes in the middle of its accept phase. P2 then talks to a2 and a3.",
    script: [
      { t: 0, p: "P1", do: "start", ballot: 1, targets: [0, 1] },
      { t: 8, p: "P1", do: "crash" },
      { t: 9, p: "P2", do: "start", ballot: 2, targets: [1, 2] },
      { t: 24, p: "P1", do: "restart", ballot: 3, targets: [0, 1] },
    ],
    sticky: true,
    // P1's accept to a2 is stuck in the network and arrives very late.
    delay: (m) => (m.from === "P1" && m.type === "accept" && m.to === 1 && m.ballot === 1 ? 14 : SEND),
  },
  race: {
    intro: "P2's prepare slips in between P1's two phases. P1 talks to a1 and a2, P2 to a2 and a3. Watch what a2 does with P1's accept.",
    script: [
      { t: 0, p: "P1", do: "start", ballot: 1, targets: [0, 1] },
      { t: 3, p: "P2", do: "start", ballot: 2, targets: [1, 2] },
    ],
    sticky: true,
  },
  duel: {
    intro: "Both proposers start close together and retry at once when refused.",
    script: [
      { t: 0, p: "P1", do: "start", ballot: 1, targets: [0, 1, 2] },
      { t: 5, p: "P2", do: "start", ballot: 2, targets: [0, 1, 2] },
    ],
    maxBallot: 8,
  },
};

function nextBallot(p, seen) {
  // P1 uses odd ballots, P2 even ones, so they never share a number.
  let b = Math.max(p.ballot, seen) + 1;
  if ((b % 2 === 1) !== (p.id === "P1")) b++;
  return b;
}

/** Run a scenario to the end. Returns the per-tick records the frames are built from. */
export function simulate(name, { drops = new Set(), backoff = false } = {}) {
  const sc = SCENARIOS[name] || SCENARIOS.one;
  const rand = rng(11);
  const acc = ACC.map(() => ({ promised: 0, accepted: null }));
  const props = {};
  for (const id of ["P1", "P2"]) props[id] = { id, ballot: 0, phase: "idle", up: true, targets: [0, 1, 2], promises: [], oks: 0, value: null, deadline: null, acceptAt: null, retryAt: null, seen: 0, note: `wants ${WANTS[id]}` };
  const flight = [];
  const ever = new Map(); // "ballot|value" -> Set of acceptors that accepted it
  const chosen = [];
  const records = [];
  let seq = 0;
  const maxBallot = sc.maxBallot ?? 9;
  let halted = false;

  const send = (t, from, to, type, ballot, extra = {}) => {
    const m = { seq: seq++, from, to, type, ballot, sent: t, ...extra };
    const d = type === "prepare" || type === "accept" ? (sc.delay ? sc.delay(m) : SEND) : REPLY;
    m.arrive = t + d;
    m.lost = drops.has(m.seq);
    flight.push(m);
    return m;
  };

  const start = (t, p, ballot, targets, texts) => {
    p.ballot = ballot;
    p.targets = targets;
    p.phase = "prepare";
    p.promises = [];
    p.oks = 0;
    p.value = null;
    p.deadline = t + TIMEOUT;
    p.retryAt = null;
    p.note = `wants ${WANTS[p.id]}`;
    for (const a of targets) send(t, p.id, a, "prepare", ballot);
    texts.push({ text: `${p.id} sends prepare(${ballot}) to ${targets.map((a) => ACC[a]).join(", ")}.`, line: 1 });
  };

  const retry = (t, p, texts, why) => {
    if (!p.up) return;
    const b = nextBallot(p, p.seen);
    if (b > maxBallot) {
      for (const q of Object.values(props)) if (q.up) q.phase = "stopped";
      halted = true;
      texts.push({ text: `${why} ${p.id} would retry with ballot ${b}, and this could go on forever. The demonstration stops here: ${Math.ceil(maxBallot / 2)} rounds each, ballots up to ${maxBallot}, and nothing chosen.`, line: 0 });
      return;
    }
    texts.push({ text: `${why} ${p.id} tries again with ballot ${b}.`, line: 1 });
    start(t, p, b, sc.sticky ? p.targets : [0, 1, 2], []);
  };

  for (let t = 0; t <= MAX_TICKS; t++) {
    const texts = [];
    for (const step of sc.script.filter((s) => s.t === t)) {
      const p = props[step.p];
      if (step.do === "start") start(t, p, step.ballot, step.targets, texts);
      if (step.do === "crash") {
        p.up = false;
        p.phase = "down";
        texts.push({ text: `${p.id} crashes. Its accept to a2 is still stuck in the network.`, line: 5 });
      }
      if (step.do === "restart") {
        p.up = true;
        texts.push({ text: `${p.id} recovers. It knows nothing about what happened, so it starts over with a higher ballot, ${step.ballot}.`, line: 0 });
        start(t, p, step.ballot, step.targets, texts);
      }
    }
    // Deliveries due now, in the order they were sent.
    const due = flight.filter((m) => m.arrive === t).sort((a, b) => a.seq - b.seq);
    const vanished = [];
    for (const m of due) {
      flight.splice(flight.indexOf(m), 1);
      if (m.lost) {
        vanished.push(m);
        texts.push({ text: `The network loses ${label(m)} ${typeof m.to === "number" ? `to ${ACC[m.to]}` : `to ${m.to}`}.`, line: null });
        continue;
      }
      if (typeof m.to === "number") {
        const a = acc[m.to];
        const name = ACC[m.to];
        if (m.type === "prepare") {
          if (m.ballot > a.promised) {
            a.promised = m.ballot;
            send(t, m.to, m.from, "promise", m.ballot, { report: a.accepted });
            texts.push({ text: `${name} promises to ignore ballots below ${m.ballot}${a.accepted ? ` and reports it accepted (${a.accepted[0]}, ${a.accepted[1]})` : ". It has accepted nothing"}.`, line: 8 });
          } else {
            send(t, m.to, m.from, "refuse", m.ballot, { promised: a.promised });
            texts.push({ text: `${name} refuses prepare(${m.ballot}): it already promised ${a.promised}, and ${m.ballot} is not higher.`, line: 9 });
          }
        } else if (m.type === "accept") {
          if (m.ballot >= a.promised) {
            a.promised = m.ballot;
            a.accepted = [m.ballot, m.value];
            send(t, m.to, m.from, "ok", m.ballot);
            const key = `${m.ballot}|${m.value}`;
            if (!ever.has(key)) ever.set(key, new Set());
            ever.get(key).add(m.to);
            let text = `${name} accepts (${m.ballot}, ${m.value}).`;
            if (ever.get(key).size === 2 && !chosen.includes(m.value)) {
              chosen.push(m.value);
              text += ` That is a majority for ${m.value} under ballot ${m.ballot}: ${m.value} is now chosen, even before anyone hears about it.`;
            } else if (ever.get(key).size === 2) {
              text += ` A majority again holds ${m.value}, the value already chosen.`;
            }
            texts.push({ text, line: 11 });
          } else {
            send(t, m.to, m.from, "refuse", m.ballot, { promised: a.promised });
            texts.push({ text: `${name} refuses accept(${m.ballot}, ${m.value}): it has promised ${a.promised}, and ${m.ballot} is lower.`, line: 12 });
          }
        }
        continue;
      }
      // Replies to a proposer.
      const p = props[m.to];
      if (!p.up) {
        texts.push({ text: `${label(m)} reaches ${p.id}, which is down, and is lost.`, line: null });
        continue;
      }
      if (m.ballot !== p.ballot) continue;
      if (m.type === "promise" && p.phase === "prepare") {
        p.promises.push(m);
        if (p.promises.length >= 2) {
          const seen = p.promises.map((x) => x.report).filter(Boolean);
          const best = seen.sort((x, y) => y[0] - x[0])[0];
          p.value = best ? best[1] : WANTS[p.id];
          p.phase = "think";
          p.acceptAt = t + THINK;
          p.note = `proposes ${p.value}`;
          let text = `${p.id} has promises from a majority. `;
          if (!best) text += `None reports an accepted value, so ${p.id} is free to propose its own, ${p.value}.`;
          else if (best[1] !== WANTS[p.id]) text += `${p.id} wanted ${WANTS[p.id]}, but a promise reports an accepted value, so ${p.id} must propose ${best[1]}.`;
          else text += `The highest-ballot report is (${best[0]}, ${best[1]}), which is what ${p.id} wanted anyway.`;
          if (new Set(seen.map((x) => x[0])).size > 1) {
            const owner = best[0] % 2 ? "P1" : "P2";
            text = `${p.id} hears ${seen.map((x) => `(${x[0]}, ${x[1]})`).join(" and ")}. The highest ballot reported is ${best[0]}, so ${p.id} has to finish ${owner === p.id ? "its own earlier" : `${owner}'s`} work and propose ${best[1]}.`;
          }
          texts.push({ text, line: 4 });
        }
      } else if (m.type === "ok" && p.phase === "accept") {
        p.oks++;
        if (p.oks === 2) {
          p.phase = "done";
          p.note = `learned ${p.value}`;
          texts.push({ text: `${p.id} hears ok from a majority, so it knows ${p.value} is chosen.`, line: 6 });
        }
      } else if (m.type === "refuse" && ["prepare", "think", "accept"].includes(p.phase)) {
        p.seen = Math.max(p.seen, m.promised);
        p.phase = "refused";
        const why = `${p.id} is refused: an acceptor has promised ${m.promised}, which is higher than ${p.ballot}.`;
        if (backoff) {
          p.retryAt = t + rand.int(1, 12);
          texts.push({ text: `${why} With random backoff it waits ${p.retryAt - t} ticks before retrying.`, line: 0 });
        } else retry(t, p, texts, why);
      }
    }
    // Proposer timers: send accept after thinking, retry after backoff or timeout.
    for (const p of Object.values(props)) {
      if (!p.up) continue;
      if (p.phase === "think" && p.acceptAt === t) {
        p.phase = "accept";
        p.oks = 0;
        p.deadline = t + TIMEOUT;
        for (const a of p.targets) send(t, p.id, a, "accept", p.ballot, { value: p.value });
        texts.push({ text: `${p.id} sends accept(${p.ballot}, ${p.value}) to ${p.targets.map((a) => ACC[a]).join(", ")}.`, line: 5 });
      } else if (p.phase === "refused" && p.retryAt === t) {
        retry(t, p, texts, `${p.id}'s backoff is over.`);
      } else if ((p.phase === "prepare" || p.phase === "accept") && p.deadline === t) {
        p.seen = Math.max(p.seen, p.ballot);
        retry(t, p, texts, `${p.id} has not heard from a majority in time.`);
      }
    }
    if (halted) flight.length = 0;
    if (texts.length || flight.length || vanished.length) {
      records.push({
        t,
        texts,
        flight: flight.map((m) => ({ ...m })),
        vanished,
        acc: acc.map((a) => ({ ...a })),
        props: Object.fromEntries(Object.entries(props).map(([k, v]) => [k, { ...v }])),
        chosen: [...chosen],
        next: flight.filter((m) => !m.lost).sort((a, b) => a.arrive - b.arrive || a.seq - b.seq)[0]?.seq ?? null,
      });
    }
    const busy = flight.length || Object.values(props).some((p) => p.up && ["prepare", "think", "accept", "refused"].includes(p.phase)) || sc.script.some((s) => s.t > t);
    if (!busy || halted) break;
  }
  return records;
}

function label(m) {
  if (m.type === "prepare") return `prepare(${m.ballot})`;
  if (m.type === "accept") return `accept(${m.ballot}, ${m.value})`;
  if (m.type === "promise") return m.report ? `promise ${m.ballot}: (${m.report[0]}, ${m.report[1]})` : `promise ${m.ballot}`;
  if (m.type === "ok") return `ok ${m.ballot}`;
  return `refuse: ${m.promised}`;
}

function pos(end) {
  if (typeof end === "number") return { x: ACC_POS[end].x - 90, y: ACC_POS[end].y };
  return { x: PROP_POS[end].x + 72, y: PROP_POS[end].y };
}

function drawRecord(rec) {
  const scene = [];
  const chosen = rec.chosen;
  scene.push({ k: "node", id: "chosen", shape: "rect", x: 360, y: 34, w: 230, h: 40, label: chosen.length ? `chosen: ${chosen.join(", ")}` : "chosen: nothing yet", state: chosen.length > 1 ? "warn" : chosen.length ? "done" : undefined });
  for (const [id, p] of Object.entries(rec.props)) {
    const state = !p.up ? "ghost" : p.phase === "done" ? "done" : p.phase === "idle" ? undefined : p.phase === "refused" || p.phase === "stopped" ? "warn" : "active";
    scene.push({ k: "node", id, shape: "rect", x: PROP_POS[id].x, y: PROP_POS[id].y, w: 140, h: 50, label: p.ballot ? `${id} · ballot ${p.ballot}` : id, sub: p.up ? p.note : "down", state });
  }
  rec.acc.forEach((a, i) => {
    scene.push({ k: "node", id: ACC[i], shape: "rect", x: ACC_POS[i].x, y: ACC_POS[i].y, w: 170, h: 50, label: `${ACC[i]} · promised ${a.promised}`, sub: a.accepted ? `accepted (${a.accepted[0]}, ${a.accepted[1]})` : "accepted nothing", state: a.accepted ? (rec.chosen.includes(a.accepted[1]) ? "done" : "new") : undefined });
  });
  for (const m of rec.flight) {
    const prog = Math.min(1, (rec.t - m.sent) / (m.arrive - m.sent));
    const reply = typeof m.to !== "number";
    const st = m.type === "refuse" ? "warn" : reply ? (m.type === "ok" ? "done" : "path") : "compare";
    scene.push(...message(`m${m.seq}`, pos(m.from), pos(m.to), prog, { label: label(m), state: st, lost: m.lost && prog >= 0.5 }));
  }
  for (const m of rec.vanished) scene.push(...message(`m${m.seq}`, pos(m.from), pos(m.to), 0.5, { label: label(m), lost: true }));
  return scene;
}

function panels(rec) {
  return [
    { label: "Values ever chosen", value: rec.chosen.length ? rec.chosen.join(", ") : "none", state: rec.chosen.length > 1 ? "warn" : rec.chosen.length ? "done" : undefined },
    { label: "Tick", value: rec.t },
  ];
}

function framesFor(records, from = 0) {
  const out = new Recorder(() => []);
  records.slice(from).forEach((r) => {
    let caption = r.texts.map((x) => x.text).join(" ");
    if (!caption) {
      const names = [...new Set(r.flight.map(label))];
      caption = names.length ? `In flight: ${names.slice(0, 3).join("; ")}${names.length > 3 ? "; and more" : ""}.` : "Nothing is moving.";
    }
    const line = [...r.texts].reverse().find((x) => x.line != null)?.line ?? null;
    out.draw = () => drawRecord(r);
    out.snap(caption, { line, panels: panels(r) });
  });
  return out.frames;
}

export default {
  title: "Paxos, one message at a time",
  size: [W, H],
  layout: "wide",
  code: CODE,
  legend: [
    ["active", "proposer at work"],
    ["compare", "request in flight"],
    ["new", "accepted, not chosen"],
    ["done", "chosen"],
    ["warn", "refused or lost"],
  ],
  fields: [
    { name: "scenario", label: "Scenario", type: "select", value: "one", options: [{ value: "one", label: "One proposer" }, { value: "late", label: "Late rival" }, { value: "race", label: "Close race" }, { value: "crash", label: "Crash mid-accept" }, { value: "duel", label: "Duel" }] },
    { name: "backoff", label: "Backoff", type: "select", value: "off", when: { scenario: "duel" }, options: [{ value: "off", label: "Off" }, { value: "on", label: "Random backoff" }] },
  ],
  actions: [
    { id: "drop", label: "Drop next message" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const name = SCENARIOS[params.scenario] ? params.scenario : "one";
    const s = { name, drops: new Set(), backoff: name === "duel" && params.backoff === "on", offset: 0 };
    s.records = simulate(name, s);
    const frames = framesFor(s.records);
    frames[0].caption = `${SCENARIOS[name].intro} ${frames[0].caption}`;
    return { state: s, frames };
  },

  act(id, s, params, opts = {}) {
    if (id !== "drop") throw inputError("Unknown action.");
    const at = s.offset + (opts.frame ?? 0);
    const rec = s.records[Math.min(at, s.records.length - 1)];
    if (!rec || rec.next == null) throw inputError("No message is still on its way from this point. Step back to an earlier frame, or press Reset.");
    s.drops.add(rec.next);
    s.records = simulate(s.name, s);
    s.offset = Math.min(at, s.records.length - 1);
    const frames = framesFor(s.records, s.offset);
    const lost = s.records[s.offset].flight.find((m) => m.seq === rec.next);
    if (lost) frames[0].caption = `From here, the network will lose ${label(lost)}. The rest of the run is computed again. ${frames[0].caption}`;
    return frames;
  },
};
