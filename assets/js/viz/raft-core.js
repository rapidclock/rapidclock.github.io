// A compact, real Raft implementation on the dist.js simulation kernel:
// leader election (with optional pre-vote), log replication with the
// consistency check and repair, and the commit rule that only counts
// entries from the leader's own term. Used by the raft visual and by
// scripts/check_protocols.mjs, which runs it under random faults.
// Each handler writes one plain sentence per interesting event to
// cluster.notes, so the visual's captions say why things happen.
import { Sim } from "./dist.js";

export const HEARTBEAT = 50;
export const ELECTION = [150, 300];
export const DELAY = [8, 16];

const lastTerm = (log) => (log.length ? log[log.length - 1].term : 0);

/**
 * Build a cluster. Options:
 *   n          number of servers (S1..Sn)
 *   seed       seed for delays and timeouts
 *   prevote    use pre-vote before real elections
 *   timeouts   optional function(id) -> [lo, hi] for election timeouts
 *   init       optional { term, leader, logs: { S1: [terms or {term, cmd}] }, commit }
 */
export function createCluster({ n = 5, seed = 7, prevote = false, timeouts = null, init = null } = {}) {
  const sim = new Sim({ seed, delay: DELAY });
  const ids = Array.from({ length: n }, (_, i) => `S${i + 1}`);
  const c = {
    sim,
    ids,
    n,
    prevote,
    notes: [],
    elections: 0,
    overwritten: 0,
    leaderOf: new Map(), // term -> leader id, to check election safety
    flags: {},
  };
  const maj = () => Math.floor(n / 2) + 1;
  const note = (text) => c.notes.push(text);

  const resetTimer = (node) => {
    const [lo, hi] = timeouts ? timeouts(node.id) : ELECTION;
    const after = lo + sim.r.uniform() * (hi - lo);
    node.state.tStart = sim.now;
    node.state.tEnd = sim.now + after;
    node.setTimer("election", after);
  };

  const stepDown = (node, term, why) => {
    const st = node.state;
    const d = st.durable;
    const wasLeader = st.role === "leader";
    if (term > d.term) {
      d.term = term;
      d.votedFor = null;
    }
    st.role = "follower";
    st.votes = new Set();
    if (wasLeader) {
      node.clearTimer("heartbeat");
      resetTimer(node);
      if (why) note(why);
    }
  };

  const upToDate = (d, m) => m.lastTerm > lastTerm(d.log) || (m.lastTerm === lastTerm(d.log) && m.lastIndex >= d.log.length);

  const sendAppend = (node, peer) => {
    const st = node.state;
    const d = st.durable;
    const prevIndex = st.next[peer] - 1;
    const prevTerm = prevIndex > 0 ? d.log[prevIndex - 1].term : 0;
    node.send(peer, { type: "AppendEntries", term: d.term, prevIndex, prevTerm, entries: d.log.slice(prevIndex).map((e) => ({ ...e })), commit: st.commit });
  };

  const heartbeats = (node) => {
    for (const p of ids) if (p !== node.id) sendAppend(node, p);
    node.setTimer("heartbeat", HEARTBEAT);
  };

  const becomeLeader = (node) => {
    const st = node.state;
    st.role = "leader";
    st.leader = node.id;
    st.next = Object.fromEntries(ids.map((p) => [p, st.durable.log.length + 1]));
    st.match = Object.fromEntries(ids.map((p) => [p, 0]));
    st.acked = new Set();
    node.clearTimer("election");
    c.leaderOf.set(st.durable.term, [...(c.leaderOf.get(st.durable.term) || []), node.id]);
    c.flags.newLeader = true;
    note(`${node.id} has votes from a majority (${[...st.votes].sort().join(", ")}) and becomes leader of term ${st.durable.term}. It sends heartbeats at once so nobody else starts an election.`);
    heartbeats(node);
  };

  const startElection = (node, why) => {
    const st = node.state;
    const d = st.durable;
    const retry = st.role === "candidate";
    const got = st.votes.size;
    d.term += 1;
    d.votedFor = node.id;
    st.role = "candidate";
    st.leader = null;
    st.votes = new Set([node.id]);
    st.prevotes = null;
    c.elections += 1;
    c.flags.election = true;
    note(why ?? (retry
      ? `${node.id} was a candidate in term ${d.term - 1} but got only ${got} vote${got > 1 ? "s" : ""}, and a majority is ${maj()}. Its new random timeout runs out, so it tries again in term ${d.term}.`
      : `${node.id}'s election timeout runs out before it heard from a leader. It becomes a candidate for term ${d.term}, votes for itself and asks the others.`));
    for (const p of ids) if (p !== node.id) node.send(p, { type: "RequestVote", term: d.term, lastIndex: d.log.length, lastTerm: lastTerm(d.log) });
    resetTimer(node);
  };

  const advanceCommit = (node) => {
    const st = node.state;
    const d = st.durable;
    for (let N = d.log.length; N > st.commit; N--) {
      const count = ids.filter((p) => (p === node.id ? d.log.length : st.match[p]) >= N).length;
      if (count < maj()) continue;
      if (d.log[N - 1].term !== d.term) {
        if (!c.flags[`old-${d.term}-${N}`]) {
          c.flags[`old-${d.term}-${N}`] = true;
          note(`Index ${N} is on a majority, but it is from term ${d.log[N - 1].term}, not the leader's term ${d.term}. A leader counts replicas only for entries from its own term, so it waits.`);
        }
        continue;
      }
      const from = st.commit + 1;
      st.commit = N;
      note(`Index ${N} is on ${count} of ${n} servers and is from the leader's own term, so ${node.id} marks it committed${from < N ? `, together with everything before it from index ${from}` : ""}.`);
      return;
    }
  };

  const handlers = {
    init(node) {
      const st = node.state;
      const d = st.durable;
      if (d.term == null) {
        d.term = 0;
        d.votedFor = null;
        d.log = [];
      }
      st.role = "follower";
      st.leader = null;
      st.commit = 0;
      st.votes = new Set();
      st.prevotes = null;
      st.lastHeard = -Infinity;
      st.next = {};
      st.match = {};
      st.acked = new Set();
      resetTimer(node);
    },

    onTimer(node, name) {
      const st = node.state;
      const d = st.durable;
      if (name === "heartbeat") {
        if (st.role === "leader") heartbeats(node);
        return;
      }
      if (st.role === "leader") return;
      if (c.prevote) {
        st.prevotes = new Set([node.id]);
        note(`${node.id}'s timeout runs out. With pre-vote it first asks whether it could win term ${d.term + 1}, without raising its own term (still ${d.term}).`);
        for (const p of ids) if (p !== node.id) node.send(p, { type: "RequestVote", pre: true, term: d.term + 1, lastIndex: d.log.length, lastTerm: lastTerm(d.log) });
        resetTimer(node);
        return;
      }
      startElection(node);
    },

    onMessage(node, m, from) {
      const st = node.state;
      const d = st.durable;
      if (m.type === "RequestVote" && m.pre) {
        const leading = st.role === "leader";
        const recent = leading || (sim.now - st.lastHeard < ELECTION[0] && st.leader);
        const granted = m.term > d.term && upToDate(d, m) && !recent;
        node.send(from, { type: "vote", pre: true, term: m.term, granted });
        if (leading) note(`${node.id} is the leader and working, so it refuses ${from}'s pre-vote.`);
        else if (recent) note(`${node.id} refuses ${from}'s pre-vote: it heard from leader ${st.leader} a moment ago, so there is no reason for an election.`);
        else if (!granted) note(`${node.id} refuses ${from}'s pre-vote: ${from}'s log is behind or its term is not newer.`);
        else note(`${node.id} has not heard from a leader lately and ${from}'s log is up to date, so it would vote for ${from}. Its own term does not change.`);
        return;
      }
      if (m.type === "RequestVote") {
        if (m.term > d.term) {
          const wasLeader = st.role === "leader";
          const old = d.term;
          stepDown(node, m.term);
          if (wasLeader) note(`${node.id} was leading term ${old}, but ${from}'s request carries term ${m.term}, which is higher, so ${node.id} must step down.`);
        }
        let reason;
        let granted = false;
        if (m.term < d.term) reason = `${node.id} refuses ${from}: ${from}'s term ${m.term} is older than its own term ${d.term}.`;
        else if (d.votedFor && d.votedFor !== from) reason = d.votedFor === node.id ? `${node.id} is a candidate in this term and has already voted for itself. One vote per term.` : `${node.id} already voted for ${d.votedFor} in this term. One vote per term.`;
        else if (!upToDate(d, m)) {
          const mine = lastTerm(d.log);
          reason = m.lastTerm < mine
            ? `${node.id} refuses: ${from}'s last entry is from term ${m.lastTerm}. Mine is from term ${mine}. I will not vote for a log that is behind mine.`
            : `${node.id} refuses: ${from}'s log ends at index ${m.lastIndex}, mine at ${d.log.length}, both in term ${mine}. I will not vote for a log that is behind mine.`;
        } else {
          granted = true;
          d.votedFor = from;
          resetTimer(node);
          reason = `${node.id} has not voted in term ${d.term} and ${from}'s log is at least as up to date, so it grants its vote.`;
        }
        note(reason);
        node.send(from, { type: "vote", term: d.term, granted });
        return;
      }
      if (m.type === "vote" && m.pre) {
        if (!st.prevotes || st.role === "leader" || m.term !== d.term + 1) return;
        if (m.granted) st.prevotes.add(from);
        if (st.prevotes.size >= maj()) {
          st.prevotes = null;
          startElection(node, `${node.id} has pre-votes from a majority, so a real election can succeed. It becomes a candidate for term ${d.term + 1}.`);
        }
        return;
      }
      if (m.type === "vote") {
        if (m.term > d.term) {
          stepDown(node, m.term);
          return;
        }
        if (st.role !== "candidate" || m.term !== d.term || !m.granted) return;
        st.votes.add(from);
        if (st.votes.size >= maj()) becomeLeader(node);
        return;
      }
      if (m.type === "AppendEntries") {
        if (m.term < d.term) {
          node.send(from, { type: "reply", term: d.term, success: false, stale: true });
          note(`${node.id} rejects ${from}'s AppendEntries: it is from term ${m.term}, older than ${node.id}'s term ${d.term}.`);
          return;
        }
        const wasLeader = st.role === "leader";
        const oldTerm = d.term;
        const oldLeader = st.leader;
        if (m.term > d.term || st.role !== "follower") stepDown(node, m.term);
        if (wasLeader) note(`${node.id} still believes it leads term ${oldTerm}. The heartbeat carries term ${m.term}, which is higher, so ${node.id} steps down.`);
        const quiet = sim.now - st.lastHeard > ELECTION[1];
        st.leader = from;
        st.lastHeard = sim.now;
        st.prevotes = null;
        resetTimer(node);
        if (!wasLeader && m.term > oldTerm && oldTerm > 0) note(`${node.id} was still in term ${oldTerm}. The message from ${from} carries term ${m.term}, which is higher, so ${node.id} moves to term ${m.term} and follows ${from}.`);
        else if (oldLeader !== from && !wasLeader) note(`${node.id} hears from ${from}, leader of term ${m.term}, and resets its election timer.`);
        else if (quiet && !wasLeader && Number.isFinite(st.tStart)) note(`${node.id} hears from ${from} again after a long silence and goes back to following it. Its term is still ${d.term}, so nothing else changes.`);
        if (m.prevIndex > d.log.length || (m.prevIndex > 0 && d.log[m.prevIndex - 1].term !== m.prevTerm)) {
          node.send(from, { type: "reply", term: d.term, success: false, prevIndex: m.prevIndex });
          const has = m.prevIndex > d.log.length ? "nothing" : `term ${d.log[m.prevIndex - 1].term}`;
          note(`${node.id} checks index ${m.prevIndex}: it has ${has} there, not term ${m.prevTerm} as the leader expects. It refuses.`);
          return;
        }
        let idx = m.prevIndex;
        let added = 0;
        let cut = null;
        for (const e of m.entries) {
          idx++;
          if (d.log[idx - 1] && d.log[idx - 1].term !== e.term) {
            const removed = d.log.length - (idx - 1);
            c.overwritten += removed;
            cut = { at: idx, term: d.log[idx - 1].term, removed };
            d.log.length = idx - 1;
          }
          if (!d.log[idx - 1]) {
            d.log.push({ ...e });
            added++;
          }
        }
        const before = st.commit;
        st.commit = Math.max(st.commit, Math.min(m.commit, m.prevIndex + m.entries.length));
        if (added) {
          let text = m.prevIndex > 0 ? `${node.id} finds term ${m.prevTerm} at index ${m.prevIndex}, as the leader expects.` : `${node.id} starts from the beginning of its log.`;
          if (cut) text += ` From index ${cut.at} its entries (term ${cut.term}) conflict with the leader's, so it deletes ${cut.removed} of them. They were never committed.`;
          text += ` It appends ${added} entr${added > 1 ? "ies" : "y"} from the leader.`;
          note(text);
        } else if (st.commit > before) note(`${node.id} learns that the log is committed up to index ${st.commit}.`);
        node.send(from, { type: "reply", term: d.term, success: true, match: m.prevIndex + m.entries.length });
        return;
      }
      if (m.type === "reply") {
        if (m.term > d.term) {
          const old = d.term;
          stepDown(node, m.term, `${node.id} learns of term ${m.term}, newer than its ${old}, and steps down.`);
          return;
        }
        if (st.role !== "leader" || m.term !== d.term) return;
        if (m.success) {
          st.match[from] = Math.max(st.match[from], m.match);
          st.next[from] = st.match[from] + 1;
          st.acked.add(from);
          advanceCommit(node);
        } else if (!m.stale) {
          // Replies to older probes arrive late; only step back once per index.
          const next = Math.max(1, Math.min(st.next[from], m.prevIndex));
          if (next < st.next[from]) {
            st.next[from] = next;
            note(`${node.id} steps back for ${from}: next it will offer the entries after index ${next - 1}.`);
            sendAppend(node, from);
          }
        }
      }
    },
  };

  for (const id of ids) sim.addNode(id, handlers);
  c.node = (id) => sim.nodes.get(id);

  if (init) {
    for (const id of ids) {
      const node = c.node(id);
      const d = node.state.durable;
      d.term = init.term ?? 0;
      d.votedFor = init.leader ?? null;
      d.log = (init.logs?.[id] ?? []).map((e) => (typeof e === "number" ? { term: e } : { ...e }));
      const commit = typeof init.commit === "object" ? init.commit[id] ?? 0 : init.commit ?? 0;
      node.state.commit = Math.min(commit, d.log.length);
      if (init.leader) {
        node.state.leader = init.leader;
        node.state.lastHeard = 0;
      }
    }
    if (init.leader) {
      const L = c.node(init.leader);
      L.state.role = "leader";
      L.state.next = Object.fromEntries(ids.map((p) => [p, L.state.durable.log.length + 1]));
      L.state.match = Object.fromEntries(ids.map((p) => [p, 0]));
      L.state.acked = new Set(ids.filter((p) => p !== init.leader));
      L.clearTimer("election");
      L.setTimer("heartbeat", 5);
      c.leaderOf.set(init.term, [init.leader]);
    }
  }

  /** Deliver the next event. Returns { rec, notes } or null when nothing is left. */
  c.step = () => {
    c.notes = [];
    c.flags.election = false;
    c.flags.newLeader = false;
    const rec = sim.step();
    if (!rec) return null;
    return { rec, notes: c.notes, election: c.flags.election, newLeader: c.flags.newLeader };
  };

  c.leader = () => {
    const up = ids.map(c.node).filter((x) => x.up && x.state.role === "leader");
    up.sort((a, b) => b.state.durable.term - a.state.durable.term);
    return up[0] ?? null;
  };

  /** A leader is known to, and acknowledged by, every live server it can reach. */
  c.stable = () => {
    const L = c.leader();
    if (!L) return false;
    return ids.every((p) => {
      if (p === L.id) return true;
      const x = c.node(p);
      if (!x.up || !sim.reachable(L.id, p)) return true;
      return x.state.leader === L.id && x.state.durable.term === L.state.durable.term && L.state.acked.has(p);
    });
  };

  /** A client command at the leader. Returns the new index or null. */
  c.command = (cmd) => {
    const L = c.leader();
    if (!L) return null;
    const d = L.state.durable;
    d.log.push({ term: d.term, cmd });
    for (const p of ids) if (p !== L.id) sendAppend(L, p);
    return d.log.length;
  };

  /** The leader sends one round of AppendEntries now (used for ReadIndex). */
  c.heartbeatNow = (id) => {
    const L = c.node(id);
    if (L.state.role !== "leader") return;
    L.state.acked = new Set();
    heartbeats(L);
  };

  c.crash = (id) => {
    const x = c.node(id);
    if (x.state.role === "leader") x.clearTimer("heartbeat");
    sim.crash(id);
  };
  c.restart = (id) => sim.restart(id);

  /** Committed entries as seen by each server: index -> term. */
  c.committed = () => {
    const out = {};
    for (const id of ids) {
      const x = c.node(id);
      const d = x.state.durable;
      for (let i = 0; i < Math.min(x.state.commit, d.log.length); i++) out[`${id}:${i + 1}`] = d.log[i].term;
    }
    return out;
  };

  return c;
}
