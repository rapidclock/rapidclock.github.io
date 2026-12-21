#!/usr/bin/env node
// Runs the protocol code behind the Distributed Systems visuals under random
// faults and checks the safety properties the pages promise:
//   Raft:  at most one leader per term; servers never disagree about a
//          committed entry; a committed entry is never lost (every later
//          leader holds it); the same seed gives the same run.
//   Paxos: whatever messages are lost, at most one value is ever chosen.
//
//   node scripts/check_protocols.mjs            # 200 seeds each
//   node scripts/check_protocols.mjs --seeds 50
//
// The modules are written for the browser; a two-line stub stands in for
// window and document so that they load in Node.

globalThis.window = { matchMedia: () => ({ matches: true, addEventListener() {} }) };
globalThis.document = { querySelectorAll: () => [] };

const { createCluster } = await import("../assets/js/viz/raft-core.js");
const { simulate } = await import("../assets/js/viz/paxos.js");
const { rng } = await import("../assets/js/viz/engine.js");

const arg = process.argv.indexOf("--seeds");
const SEEDS = arg > 0 ? Number(process.argv[arg + 1]) : 200;
let failures = 0;

function fail(msg) {
  failures++;
  if (failures <= 20) console.error(`FAIL ${msg}`);
}

/* ---------------- Raft ---------------- */

function raftRun(seed) {
  const n = seed % 2 ? 5 : 3;
  const c = createCluster({ n, seed, prevote: seed % 3 === 0 });
  const r = rng(seed * 7919 + 1);
  const ever = new Map(); // index -> term, for every entry any server ever marked committed
  let nextFault = 120;
  let cmd = 0;
  const END = 4000;
  while (c.sim.now < END) {
    if (c.sim.now >= nextFault) {
      nextFault = c.sim.now + 60 + r.uniform() * 140;
      const roll = r.uniform();
      const down = c.ids.filter((id) => !c.node(id).up);
      if (roll < 0.15 && down.length < Math.floor((n - 1) / 2) + 1) {
        const up = c.ids.filter((id) => c.node(id).up);
        c.crash(r.choice(up));
      } else if (roll < 0.3 && down.length) {
        c.restart(r.choice(down));
      } else if (roll < 0.42) {
        const ids = r.shuffle(c.ids);
        const k = 1 + r.int(0, n - 2);
        c.sim.partition([ids.slice(0, k), ids.slice(k)]);
      } else if (roll < 0.55) {
        c.sim.heal();
      } else {
        c.command(`c${cmd++}`);
      }
    }
    const step = c.step();
    if (!step) break;
    // Election safety.
    for (const [term, leaders] of c.leaderOf) {
      if (new Set(leaders).size > 1) fail(`raft seed ${seed}: term ${term} has leaders ${leaders.join(", ")}`);
    }
    // Committed entries never disagree and are never lost.
    for (const id of c.ids) {
      const x = c.node(id);
      const log = x.state.durable.log;
      for (let i = 1; i <= Math.min(x.state.commit, log.length); i++) {
        const t = log[i - 1].term;
        if (ever.has(i) && ever.get(i) !== t) fail(`raft seed ${seed}: index ${i} committed as term ${ever.get(i)} and term ${t}`);
        ever.set(i, t);
      }
    }
    const L = c.leader();
    if (L) {
      const log = L.state.durable.log;
      for (const [i, t] of ever) {
        if (!log[i - 1] || log[i - 1].term !== t) {
          // Only a leader of a newer term than the commit must hold it; an
          // old leader cut off by a partition may still believe it leads.
          const newest = Math.max(...c.ids.map((id) => c.node(id).state.durable.term));
          if (L.state.durable.term === newest) fail(`raft seed ${seed}: leader ${L.id} of term ${L.state.durable.term} lacks committed index ${i}`);
        }
      }
    }
    if (failures > 20) return "";
  }
  raftCommitted += ever.size;
  raftElections += c.elections;
  return c.sim.trace.join("\n");
}

let raftCommitted = 0;
let raftElections = 0;
for (let seed = 1; seed <= SEEDS; seed++) raftRun(seed);
const summary = `${raftElections} elections, ${raftCommitted} committed entries`;
for (const seed of [1, 2, 3]) {
  if (raftRun(seed) !== raftRun(seed)) fail(`raft seed ${seed}: two runs with the same seed differ`);
}

/* ---------------- Paxos ---------------- */

for (const name of ["one", "late", "race", "crash", "duel"]) {
  for (let seed = 1; seed <= SEEDS; seed++) {
    const r = rng(seed);
    const drops = new Set();
    const k = r.int(1, 6);
    for (let i = 0; i < k; i++) drops.add(r.int(0, 40));
    const recs = simulate(name, { drops, backoff: seed % 2 === 0 });
    const chosen = recs.at(-1).chosen;
    if (chosen.length > 1) fail(`paxos ${name} seed ${seed}: chose ${chosen.join(" and ")} (dropped ${[...drops].join(", ")})`);
  }
  const a = JSON.stringify(simulate(name, {}));
  if (a !== JSON.stringify(simulate(name, {}))) fail(`paxos ${name}: two runs differ`);
}

if (failures) {
  console.error(`\n${failures} protocol check(s) failed.`);
  process.exit(1);
}
console.log(`Protocol checks passed: Raft ${SEEDS} seeds (${summary}), Paxos ${SEEDS} seeds x 5 scenarios.`);
