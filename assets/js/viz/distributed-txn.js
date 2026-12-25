// The distributed SQL stack in one picture: two ranges, each a consensus
// group with one replica per region; multi-version values with intents;
// two-phase commit across the ranges with the commit record in range 1;
// and a clock whose uncertainty commit wait waits out. On request, somebody
// else changes A in the middle, so that the transfer has to begin again.
import { Recorder, inputError } from "./engine.js";

const W = 720;
const H = 440;
const RX = [290, 440, 590];
const RY = [150, 285];
const REGIONS = ["region 1", "region 2", "region 3"];
const LEADER = [0, 1]; // range 1 is led from region 1, range 2 from region 2
const KEYS = ["A", "B"];
const AMOUNT = 30;

function newState(params) {
  return {
    wait: params.commit_wait === "on",
    meanwhile: params.meanwhile === "buys",
    eps: Number(params.uncertainty ?? 4),
    now: 1000,
    up: [[true, true, true], [true, true, true]],
    // Committed versions per key: [{ value, ts }].
    versions: { A: [{ value: 100, ts: 900 }], B: [{ value: 50, ts: 900 }] },
    intents: {}, // key -> { value, replicas: Set }
    txn: null, // { start, commitTs, status }
    layer: "ranges",
    msgs: [],
    hold: null, // commit wait interval
    history: [],
    runFrames: null,
    base: 0,
    readResult: null,
  };
}

const latest = (s, k, ts = Infinity) => [...s.versions[k]].reverse().find((v) => v.ts <= ts);
const majority = (s, r) => s.up[r].filter(Boolean).length >= 2;
const total = (s, ts) => latest(s, "A", ts).value + latest(s, "B", ts).value;

function draw(s) {
  const scene = [];
  REGIONS.forEach((name, c) => {
    scene.push({ k: "text", id: `reg${c}`, x: RX[c], y: 70, text: name, size: 12, variant: "title" });
    scene.push({ k: "box", id: `regbox${c}`, x: RX[c] - 68, y: 84, w: 136, h: 270, state: s.up[0][c] || s.up[1][c] ? undefined : "muted", dashed: true });
  });
  for (let r = 0; r < 2; r++) {
    const key = KEYS[r];
    scene.push({ k: "text", id: `rng${r}`, x: 200, y: RY[r], text: `range ${r + 1}`, anchor: "end", size: 12, variant: "muted" });
    scene.push({ k: "text", id: `rngk${r}`, x: 200, y: RY[r] + 16, text: `key ${key}`, anchor: "end", size: 11, variant: "muted" });
    for (let c = 0; c < 3; c++) {
      const up = s.up[r][c];
      const intent = s.intents[key];
      const has = intent && intent.replicas.has(c);
      const v = latest(s, key);
      const lead = LEADER[r] === c;
      scene.push({
        k: "node",
        id: `rep${r}${c}`,
        shape: "rect",
        x: RX[c],
        y: RY[r],
        w: 120,
        h: 56,
        label: `${key} = ${v.value} @${v.ts}`,
        sub: !up ? "down" : has ? `intent ${key} = ${intent.value}` : lead ? "leader" : "follower",
        state: !up ? "ghost" : has ? "compare" : lead ? "active" : undefined,
      });
    }
  }
  const coordState = s.txn ? (s.txn.status === "aborted" ? "warn" : s.txn.status === "committed" ? "done" : "active") : undefined;
  scene.push({ k: "node", id: "coord", shape: "rect", x: 80, y: 218, w: 120, h: 56, label: "coordinator", sub: s.txn ? s.txn.status : "idle", state: coordState });
  for (const m of s.msgs) scene.push({ k: "edge", id: m.id, x1: m.x1, y1: m.y1, x2: m.x2, y2: m.y2, arrow: true, label: m.label, state: m.state ?? "compare", dashed: m.dashed });
  if (s.readResult) scene.push({ k: "node", id: "reader", shape: "rect", x: 80, y: 330, w: 130, h: 46, label: `total = ${s.readResult.total}`, sub: `read @${s.readResult.ts}`, state: "path" });
  // The layer label and the clock.
  scene.push({ k: "text", id: "layer", x: 20, y: 30, text: `layer: ${s.layer}`, anchor: "start", size: 13, state: "active" });
  scene.push({ k: "text", id: "clock", x: 230, y: 385, text: `clock ${s.now} ms, uncertainty ±${s.eps} ms`, anchor: "start", size: 12, variant: "mono" });
  if (s.hold) {
    const x0 = 230;
    const wpx = Math.max(6, (s.hold.ms / 20) * 300);
    scene.push({ k: "box", id: "hold", x: x0, y: 398, w: wpx, h: 14, hatched: true, state: "active" });
    scene.push({ k: "text", id: "hold-l", x: x0 + wpx + 8, y: 405, text: `commit wait ${s.hold.ms} ms`, anchor: "start", size: 11, state: "active" });
  }
  return scene;
}

function panels(s) {
  return [
    { label: "Total of A and B", value: total(s) },
    { label: "Commit timestamp", value: s.txn?.commitTs ?? "none" },
    { label: "Commit wait", value: s.wait ? `${2 * s.eps} ms` : "off" },
  ];
}

// Messages for one consensus write: coordinator to leader, leader to live followers.
function replicate(s, r, label) {
  const lead = LEADER[r];
  const out = [{ id: `w${r}`, x1: 140, y1: 218, x2: RX[lead] - 60, y2: RY[r], label, state: "active" }];
  for (let c = 0; c < 3; c++) {
    if (c === lead) continue;
    out.push({ id: `f${r}${c}`, x1: RX[lead] + (c > lead ? 60 : -60), y1: RY[r] + 10, x2: RX[c] + (c > lead ? -60 : 60), y2: RY[r] + 10, state: s.up[r][c] ? "compare" : "warn", dashed: !s.up[r][c] });
  }
  return out;
}

function snap(s, rec, text) {
  rec.snap(text, { panels: panels(s) });
  s.history.push(JSON.parse(JSON.stringify(s, (k, v) => (k === "history" || k === "runFrames" ? undefined : v instanceof Set ? [...v] : v))));
}

function upCount(s, r) {
  return s.up[r].filter(Boolean).length;
}

const OTHER = 10;

function transfer(s, rec, again = false) {
  if (!again) s.history = [];
  s.readResult = null;
  s.hold = null;
  s.now += 10;
  s.txn = { start: s.now, commitTs: null, status: "reading" };
  s.layer = "ranges and versions";
  s.msgs = [
    { id: "rA", x1: 140, y1: 208, x2: RX[LEADER[0]] - 60, y2: RY[0], label: "read A", state: "path" },
    { id: "rB", x1: 140, y1: 228, x2: RX[LEADER[1]] - 60, y2: RY[1], label: "read B", state: "path" },
  ];
  if (again) snap(s, rec, `The application begins again, from the first line, with a new start timestamp ${s.txn.start}. It reads both rows once more: A = ${latest(s, "A").value}, B = ${latest(s, "B").value}. This time, nobody is faster.`);
  else snap(s, rec, `Move ${AMOUNT} from A to B. A lives in range 1 and B in range 2, on different machines. The coordinator picks start timestamp ${s.txn.start} and reads A = ${latest(s, "A").value} and B = ${latest(s, "B").value} from each range's leader.`);

  const overtaken = s.meanwhile && !again && majority(s, 0);
  if (overtaken) {
    s.now += 2;
    s.layer = "versions";
    s.versions.A.push({ value: latest(s, "A").value - OTHER, ts: s.now });
    s.msgs = [];
    snap(s, rec, `Meanwhile, somebody else pays ${OTHER} with A, in a small transaction of their own. It is finished at once. A now has a newer version: ${latest(s, "A").value}, from ${s.now}. Our transfer doesn't know. It still thinks that A holds ${latest(s, "A", s.txn.start).value}.`);
  }

  s.now += 4;
  s.layer = "consensus";
  s.txn.status = "writing intents";
  s.msgs = [...replicate(s, 0, `intent A = ${latest(s, "A").value - AMOUNT}`), ...replicate(s, 1, `intent B = ${latest(s, "B").value + AMOUNT}`)];
  const seen = latest(s, "A", s.txn.start);
  if (overtaken && majority(s, 1)) {
    s.intents.B = { value: latest(s, "B").value + AMOUNT, replicas: new Set([0, 1, 2].filter((c) => s.up[1][c])) };
    s.msgs = [
      { id: "w0", x1: 140, y1: 218, x2: RX[LEADER[0]] - 60, y2: RY[0], label: "refused", state: "warn" },
      ...replicate(s, 1, `intent B = ${latest(s, "B").value + AMOUNT}`),
    ];
    snap(s, rec, `The transfer sends its intents. Range 2 accepts. Range 1 compares the times: the transfer has read A at ${s.txn.start}, but the newest version is from ${latest(s, "A").ts}. What it knows is out of date, so range 1 refuses. Without this check, A would become ${seen.value - AMOUNT}, and the other payment would be lost.`);
    s.now += 6;
    s.layer = "commit";
    s.txn.status = "aborted";
    delete s.intents.B;
    s.msgs = [{ id: "abB", x1: 140, y1: 228, x2: RX[LEADER[1]] - 60, y2: RY[1], label: "remove intent", state: "warn" }];
    snap(s, rec, "The coordinator aborts and removes the intent on B. The application gets an error that says: begin again. In CockroachDB and PostgreSQL, it has the number 40001.");
    s.meanwhile = false;
    transfer(s, rec, true);
    return;
  }
  const ok0 = majority(s, 0);
  const ok1 = majority(s, 1);
  if (ok1) s.intents.B = { value: latest(s, "B").value + AMOUNT, replicas: new Set([0, 1, 2].filter((c) => s.up[1][c])) };
  if (ok0) s.intents.A = { value: latest(s, "A").value - AMOUNT, replicas: new Set([0, 1, 2].filter((c) => s.up[0][c])) };
  const counts = `Range 1 has ${upCount(s, 0)} of 3 replicas, range 2 has ${upCount(s, 1)} of 3.`;
  if (!ok0) {
    snap(s, rec, `Both intents are written in parallel, each through its range's leader. ${counts} Range 2 reaches a majority, but range 1's leader is alone: it cannot commit anything, so its intent on A never becomes durable.`);
    s.now += 6;
    s.layer = "commit";
    s.txn.status = "aborted";
    delete s.intents.B;
    s.msgs = [{ id: "abB", x1: 140, y1: 228, x2: RX[LEADER[1]] - 60, y2: RY[1], label: "remove intent", state: "warn" }];
    snap(s, rec, "Range 1 cannot prepare, so the coordinator aborts. It removes the intent on B in range 2, which goes back to exactly what it was. All or nothing still holds: nothing changed anywhere.");
    s.msgs = [];
    return;
  }
  snap(s, rec, `Both intents are written in parallel. An intent is a provisional version that readers know to treat with care. Each goes through its range's leader and is durable once a majority of that range holds it. ${counts}${upCount(s, 0) < 3 || upCount(s, 1) < 3 ? " Two of three is a majority, so every step still succeeds." : ""}`);

  s.now += 4;
  s.layer = "commit";
  s.txn.status = "committed";
  s.txn.commitTs = s.now;
  s.msgs = replicate(s, 0, "commit record");
  snap(s, rec, `Both intents are durable, so both ranges are prepared. The coordinator writes the transaction's commit record, timestamp ${s.now}, into range 1, which replicates it like any other write. This is the commit point. The record is in a consensus group, so no single crash can leave the transaction in doubt.`);

  if (s.wait) {
    s.hold = { ms: 2 * s.eps };
    s.layer = "clock";
    s.msgs = [];
    s.now += 2 * s.eps;
    snap(s, rec, `Commit wait: the coordinator holds the reply for ${2 * s.eps} ms, twice the clock uncertainty, so that timestamp ${s.txn.commitTs} is in the past on every clock before anyone hears of the commit. A wider uncertainty means a longer wait.`);
  }

  s.now += 3;
  s.layer = "versions";
  const a = s.intents.A.value;
  const b = s.intents.B.value;
  s.versions.A.push({ value: a, ts: s.txn.commitTs });
  s.versions.B.push({ value: b, ts: s.txn.commitTs });
  s.intents = {};
  s.msgs = [
    { id: "okc", x1: 80, y1: 190, x2: 80, y2: 120, label: "reply: done", state: "done" },
  ];
  snap(s, rec, `The client is answered, and the intents are turned into ordinary versions: A = ${a} and B = ${b}, both at timestamp ${s.txn.commitTs}. The old versions stay, so a read at an earlier timestamp still sees the old values.`);
  s.msgs = [];
}

export default {
  title: "A transaction in a distributed SQL database",
  size: [W, H],
  layout: "wide",
  legend: [
    ["active", "range leader"],
    ["compare", "holds an intent"],
    ["path", "snapshot read"],
    ["ghost", "replica down"],
  ],
  fields: [
    { name: "meanwhile", label: "At the same time", type: "select", value: "none", options: [{ value: "none", label: "Nobody else" }, { value: "buys", label: "Somebody else pays with A" }] },
    { name: "commit_wait", label: "Commit wait", type: "select", value: "off", options: [{ value: "off", label: "Off" }, { value: "on", label: "On" }] },
    { name: "uncertainty", label: "Clock uncertainty (ms)", type: "range", min: 1, max: 10, step: 1, value: 4 },
  ],
  actions: [
    { id: "go", label: "Run transfer", primary: true },
    { id: "read", label: "Read total at snapshot" },
    { id: "region", label: "Kill one region" },
    { id: "two", label: "Kill two replicas of range 1" },
    { id: "revive", label: "Revive all" },
    { id: "reset", label: "Reset" },
  ],

  setup(params) {
    const s = newState(params);
    const rec = new Recorder(() => draw(s));
    rec.snap("Two ranges, each a consensus group with one replica in each of three regions. A holds 100 and B holds 50. Press Run transfer.", { panels: panels(s) });
    return { state: s, frames: rec.frames };
  },

  act(id, s, params, opts) {
    const rec = new Recorder(() => draw(s));
    if (id === "go") {
      if (latest(s, "A").value < AMOUNT + OTHER) throw inputError("A has run out of money. Press Reset.");
      s.meanwhile = params.meanwhile === "buys";
      transfer(s, rec);
      s.runFrames = rec.frames;
      s.base = 0;
      return rec.frames;
    }
    if (id === "read") {
      // Read as of the frame on screen. During a transfer, continue it after the read.
      const runIndex = s.runFrames ? s.base + (opts?.frame ?? 0) : -1;
      const mid = s.runFrames && runIndex < s.runFrames.length - 1;
      const at = mid ? s.history[runIndex] : null;
      const view = at ? { ...at, versions: at.versions, intents: Object.fromEntries(Object.entries(at.intents).map(([k, v]) => [k, { ...v, replicas: new Set(v.replicas) }])) } : s;
      const ts = view.now;
      // A reader that meets an intent checks its transaction's record: if it
      // committed at or before the read timestamp, the intent counts.
      const committedIntents = view.txn && view.txn.status === "committed" && view.txn.commitTs <= ts && Object.keys(view.intents).length > 0;
      const val = (k) => (committedIntents && view.intents[k] ? view.intents[k].value : latest(view, k, ts).value);
      const t = val("A") + val("B");
      const inFlight = !committedIntents && (Object.keys(view.intents).length > 0 || (view.txn && view.txn.status !== "committed" && view.txn.status !== "aborted"));
      const shown = { ...view, readResult: { total: t, ts }, msgs: [{ id: "rd", x1: 145, y1: 330, x2: RX[0] - 60, y2: RY[0] + 20, label: "snapshot read", state: "path" }] };
      const rr = new Recorder(() => draw(shown));
      rr.snap(
        committedIntents
          ? `A reader asks for A + B as of timestamp ${ts}. It meets the intents, checks the transaction's record, finds it committed at ${view.txn.commitTs}, and so counts them: A = ${val("A")}, B = ${val("B")}, total ${t}. Readers never see the money in flight.`
          : inFlight
          ? `A reader asks for A + B as of timestamp ${ts}, in the middle of the transfer. It takes the newest committed versions at or before ${ts}: total ${t}. If it meets an intent whose transaction hasn't decided yet, a real database lets it wait for the decision.`
          : `A reader asks for A + B as of timestamp ${ts}: A = ${latest(view, "A", ts).value}, B = ${latest(view, "B", ts).value}, total ${t}. Before or after the transfer, the total is the same.`,
        { panels: panels(view) },
      );
      if (mid) {
        const rest = s.runFrames.slice(runIndex + 1);
        s.base = runIndex;
        return [...rr.frames, ...rest];
      }
      return rr.frames;
    }
    if (id === "region" || id === "two" || id === "revive") {
      s.runFrames = null;
      s.msgs = [];
      s.readResult = null;
      s.hold = null;
      if (id === "region") {
        s.up = [[true, true, false], [true, true, false]];
        s.layer = "consensus";
        rec.snap("Region 3 goes dark, taking one replica of each range with it. Each range still has two of three replicas, a majority. Press Run transfer.", { panels: panels(s) });
      } else if (id === "two") {
        s.up = [[true, false, false], [true, true, true]];
        s.layer = "consensus";
        rec.snap("Two of range 1's three replicas fail. Its leader in region 1 is still running, but alone it is a minority. Range 2 is untouched. Press Run transfer.", { panels: panels(s) });
      } else {
        s.up = [[true, true, true], [true, true, true]];
        rec.snap("Every replica is back. Returning replicas catch up from their leader's log.", { panels: panels(s) });
      }
      return rec.frames;
    }
    throw inputError("Unknown action.");
  },
};
