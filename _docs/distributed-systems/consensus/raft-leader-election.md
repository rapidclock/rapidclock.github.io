---
title: "Raft: Electing a Leader"
description: The first half of Raft, the consensus algorithm designed to be understood. Terms, heartbeats, randomized timeouts and the voting rules that allow at most one leader at a time.
kind: concept
level: Intermediate
time: 24 min
prereqs:
  - /distributed-systems/consensus/the-problem/
next:
  - /distributed-systems/consensus/raft-log-replication/
papers:
  - ongaro-2014
---

## The problem

By 2013 [Paxos](/distributed-systems/consensus/paxos/) had been the standard answer to consensus for over a decade, and it had a reputation. Students found it baffling. Engineers who built it found that the papers stopped well short of a working system, and each team filled the gaps differently.

Diego Ongaro and John Ousterhout at Stanford set a different goal: design a consensus algorithm whose first priority is that people can **understand** it. They split the problem into three parts that can be learned one at a time:

1. **Leader election.** Choose one server to be in charge. This page.
2. **Log replication.** The leader copies its log to the others. [Next page](/distributed-systems/consensus/raft-log-replication/).
3. **Safety.** The rules that tie the two together. Also next page.

The result is **Raft**. It builds a [replicated log](/distributed-systems/consensus/replicated-log/), as Multi-Paxos does, with far fewer decisions left to the implementer.

## Building the idea

### Step 1: Three roles

Every server is in one of three states:

- **Follower.** Passive. Answers requests from leaders and candidates.
- **Candidate.** Trying to become leader.
- **Leader.** Handles all client requests and tells followers what to do.

Everyone starts as a follower. In normal operation there is one leader and the rest are followers.

### Step 2: Terms

Time is divided into **terms**, numbered 1, 2, 3 and so on. Each term starts with an election. If a candidate wins, it leads for the rest of that term. Raft guarantees **at most one leader per term**.

The term number is a [logical clock](/distributed-systems/time/lamport-clocks/). Every message carries the sender's term, and two rules apply everywhere:

- If you see a **higher** term than yours, adopt it and become a follower at once.
- If you receive a message with a **lower** term, reject it. The sender is out of date.

Those two rules are how a stale leader finds out it has been replaced.

### Step 3: Heartbeats and the election timeout

A leader sends a **heartbeat** to every follower several times a second. Each follower runs a countdown, the **election timeout**, and resets it whenever a heartbeat arrives.

If the countdown reaches zero, the follower concludes there is no working leader and starts an election.

The numbers have to sit in the right order. A heartbeat reaches every follower in something like 1 to 20 ms. The timeout must be several times longer than that, or ordinary network jitter will look like a dead leader. And it must be far shorter than the time between real failures, which is weeks or months, or the cluster will spend too long leaderless after each one. The paper's suggestion of 150 to 300 ms sits comfortably between the two.

### Step 4: Running for election

The follower:

1. Adds one to its term.
2. Becomes a candidate and votes for itself.
3. Sends **RequestVote** to all the other servers.

Each server grants its vote under two conditions. It has **not already voted in this term**. And the candidate's log is at least as up to date as its own (explained on the next page). A server writes its vote to disk before replying, so a restart cannot make it vote twice.

### Step 5: Three ways an election ends

- **The candidate wins.** It gets votes from a majority, becomes leader, and immediately sends heartbeats so nobody else starts an election.
- **Someone else wins.** A heartbeat arrives from a leader with a term at least as high. The candidate steps back to follower.
- **Nobody wins.** Two candidates split the votes and neither has a majority. They time out and try again in a new term.

### Step 6: Randomness prevents repeated ties

If every server used the same timeout, they would all become candidates together, forever. So each server picks its timeout **at random** from a range. The paper suggests 150 to 300 ms. Usually one server times out well before the rest, wins, and sends heartbeats before anyone else wakes up. When a tie does happen, the next round's fresh random timeouts break it.

This is how Raft lives with [FLP](/distributed-systems/consensus/the-problem/): safety never depends on timing, and randomness makes endless ties practically impossible.

### Step 7: Why two leaders cannot share a term

Each server votes at most once per term. Winning needs a majority. Two candidates would need two majorities, and [any two majorities share a server](/distributed-systems/consensus/the-problem/), which would have had to vote twice.

Two leaders can exist at the same moment in **different** terms. A leader cut off by a partition does not know a new one was elected. But it cannot reach a majority, so it cannot commit anything, and the first message it sees from the newer term makes it step down.

### Step 8: One run, start to finish

Five servers with timeouts of 5, 3, 7, 4 and 6 ticks. This is the run the program below produces.

```text
tick 3     n2 has the shortest timeout and runs out of patience first.
           It starts term 1. All five vote for it. Leader.
tick 4, 5  n2 sends heartbeats. Every countdown resets.
tick 6     n2 crashes. Silence.
tick 8     n4 has the next shortest timeout. It starts term 2 and gets
           4 votes of 5 (n2 is down). Leader.
tick 12    n2 restarts, still believing it leads term 1. Its first
           heartbeat meets a server in term 2. It steps down.
```

Notice what did the work. Nobody decided that n2 was dead, and nobody told n2 it had been replaced. Silence triggered the election, a majority settled it, and a term number corrected the one server with an out-of-date view.

## What people get wrong

- **"Raft guarantees one leader at a time."** It guarantees one leader per *term*. Two servers can both believe they lead at the same moment, in different terms. Only the one in the newer term can get anything committed.
- **"The election picks the best server."** It picks the first up-to-date server whose timer fires. Speed, load and location play no part unless you add them.
- **"A higher term means a more legitimate leader."** A higher term means a more recent *attempt*. A server that has been cut off can run its term up to 50 without ever winning anything. Terms order events. They do not confer authority.
- **"Randomised timeouts make split votes impossible."** They make them short. A tie can still happen, and the cure is simply another round with fresh timeouts.
- **"A crashed server forgets everything, so restarting it is harmless."** Its term and its vote are on disk for exactly this reason. A server that forgot its vote could vote twice in one term.
- **"A candidate needs a majority of the servers that are up."** A majority of *all* servers, dead ones included. Otherwise each side of a partition would count itself as the whole cluster.

## Try it yourself

{% include viz.html type="raft" scenario="election" %}

Five servers in a ring. Each shows its role, its term and a countdown arc for its election timeout.

1. Press **Play**. Watch one timeout expire first, the vote requests go out, and a leader emerge.
2. Click the leader and choose **Crash**. Watch the followers' countdowns run out and a new term begin.
3. Choose **Restart** on the old leader. It comes back as a follower in its old term and knows nothing of the new leader. Watch what the first heartbeat from the new leader does to it.
4. Press **Force split vote** to make three timeouts expire together. Step through the failed election and the retry.
5. Use **Partition** to isolate two servers. Their terms climb as they keep failing to get elected.

## Build it by hand

You will build the election half of a Raft node and run a five-node cluster on a simulated clock: a first election, a leader crash, a second election, and the old leader coming back. Time advances in **ticks**, one loop iteration each, so the run is the same every time.

### Build 1: What a node remembers

```python
@dataclass
class Node:
    name: str
    timeout: int  # ticks of silence before starting an election
    term: int = 0
    voted_for: str | None = None
    role: str = "follower"
    silence: int = 0
    alive: bool = True
```

`term` and `voted_for` are the two fields Raft's safety rests on, and a real node writes both to disk before answering any message. `timeout` is how many ticks of silence this node tolerates before it suspects the leader is gone, and `silence` counts the ticks since it last heard from one. Each node gets a different timeout, which stands in for Raft's randomised timers.

### Build 2: Become a candidate

A node whose patience runs out starts a new term, votes for itself and asks everyone else.

```python
def start_election(candidate: Node, nodes: list[Node], tick: int) -> None:
    candidate.term += 1
    candidate.role, candidate.voted_for, candidate.silence = "candidate", candidate.name, 0
    votes = 1
```

Incrementing `term` first is what makes this a new attempt, distinct from every earlier one. The node counts its own vote.

### Build 3: How a peer decides its vote

In a real cluster this is the `RequestVote` message and its reply. Here the candidate's loop plays both sides.

```python
    for peer in nodes:
        if peer is candidate or not peer.alive:
            continue
        if candidate.term > peer.term:  # a higher term: adopt it, forget the old vote
            peer.term, peer.voted_for, peer.role = candidate.term, None, "follower"
        if peer.term == candidate.term and peer.voted_for is None:
            peer.voted_for, peer.silence = candidate.name, 0  # one vote per term
            votes += 1
```

Two rules, in order. First, any node that sees a higher term adopts it at once, forgets its old vote and becomes a follower. This is how an old leader gets deposed. Second, a node grants its vote only if it has not voted in this term. `voted_for is None` is the entire "one vote per term" rule, and it is why two leaders cannot be elected in the same term: each would need a majority, and two majorities share a node that would have had to vote twice.

Granting a vote also resets the voter's `silence`, so that it does not start a competing election a moment later.

### Build 4: Count

```python
    won = votes > len(nodes) // 2
    if won:
        candidate.role = "leader"
    result = "becomes leader" if won else "no majority"
    print(f"tick {tick:2}: {candidate.name} times out, term {candidate.term}, {votes} of {len(nodes)} votes, {result}")
```

More than half of *all* nodes, counting dead ones. A candidate that can reach only two of five can never win, which is what keeps the small side of a partition from electing its own leader.

### Build 5: Heartbeats

A leader keeps its followers quiet by sending a message every tick.

```python
def send_heartbeats(leader: Node, nodes: list[Node], tick: int) -> None:
    for peer in nodes:
        if peer is leader or not peer.alive:
            continue
        if peer.term > leader.term:  # someone has moved on without me
            print(f"tick {tick:2}: {leader.name} (term {leader.term}) sees term {peer.term} and steps down")
            leader.term, leader.role, leader.voted_for = peer.term, "follower", None
            return
        if peer.term < leader.term:
            peer.term, peer.voted_for = leader.term, None
        peer.role, peer.silence = "follower", 0
```

The first branch is the leader discovering it is out of date: some peer is in a later term, so an election happened without it. It steps down immediately. Otherwise the heartbeat brings the peer up to the leader's term and resets its silence counter.

### Build 6: The clock

One tick: leaders send heartbeats, everyone else waits a little longer, and whoever has waited too long runs for election.

```python
def step(nodes: list[Node], tick: int) -> None:
    for node in nodes:
        if not node.alive:
            continue
        if node.role == "leader":
            send_heartbeats(node, nodes, tick)
        else:
            node.silence += 1
            if node.silence >= node.timeout:
                start_election(node, nodes, tick)
```

Then script a crash and a return.

```python
nodes = [Node("n1", 5), Node("n2", 3), Node("n3", 7), Node("n4", 4), Node("n5", 6)]
n2 = nodes[1]
for tick in range(1, 14):
    if tick == 6:
        n2.alive = False
        print("tick  6: n2 crashes")
    if tick == 12:
        n2.alive = True
        print("tick 12: n2 restarts, still believing it leads term 1")
    step(nodes, tick)
print("final:", ", ".join(f"{n.name} {n.role} t{n.term}" for n in nodes))
```

`n2` has the shortest timeout and wins term 1. It crashes at tick 6. Nobody hears a heartbeat, `n4` runs out of patience first and wins term 2. At tick 12 `n2` comes back still marked leader of term 1, sends a heartbeat, sees term 2 and steps down.

### Check it

- At no tick may two live nodes be leader in the same term. Add that as an `assert` at the end of `step`.
- `term` must never decrease on any node.
- Break it on purpose: remove the `peer.voted_for is None` condition. Then give two nodes the same timeout. Both become leader of the same term.
- Give all five the same timeout with the rule restored. Every election splits and nobody ever wins. That is why the timeouts are random.

### Take it further

1. Replace the direct loops with real messages: `RequestVote`, `VoteReply` and `Heartbeat` objects in a queue with seeded random delays. Candidates must now collect replies over several ticks, and a candidate that hears a heartbeat from a leader in its own term must give up.
2. Pick a fresh random timeout every time a node's silence counter resets, as real Raft does.
3. Add partitions: a table of which pairs of nodes can reach each other. Isolate the leader with one follower and check that the majority side elects a new one while the minority side cannot.
4. Add the voting restriction from the [next page](/distributed-systems/consensus/raft-log-replication/): refuse a candidate whose log is behind yours. Election and log replication together are a complete Raft node.

## In code

A small deterministic simulation. Timeouts are fixed, not random, so the output is repeatable, and messages are delivered instantly within a tick.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
on election timeout (follower or candidate):
    term = term + 1
    role = candidate
    voted_for = me
    send RequestVote(term, me, my last log position) to all

on RequestVote(term, candidate, last log position):
    if term > my term: my term = term; voted_for = none; role = follower
    if term == my term
       and voted_for is none or candidate
       and candidate's log is at least as up to date as mine:
        voted_for = candidate      (write to disk first)
        reset election timeout
        grant vote
    else: refuse

candidate, on votes from a majority:
    role = leader
    send heartbeats to all, and keep sending
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass
class Node:
    name: str
    timeout: int  # ticks of silence before starting an election
    term: int = 0
    voted_for: str | None = None
    role: str = "follower"
    silence: int = 0
    alive: bool = True


def start_election(candidate: Node, nodes: list[Node], tick: int) -> None:
    candidate.term += 1
    candidate.role, candidate.voted_for, candidate.silence = "candidate", candidate.name, 0
    votes = 1
    for peer in nodes:
        if peer is candidate or not peer.alive:
            continue
        if candidate.term > peer.term:  # a higher term: adopt it, forget the old vote
            peer.term, peer.voted_for, peer.role = candidate.term, None, "follower"
        if peer.term == candidate.term and peer.voted_for is None:
            peer.voted_for, peer.silence = candidate.name, 0  # one vote per term
            votes += 1
    won = votes > len(nodes) // 2
    if won:
        candidate.role = "leader"
    result = "becomes leader" if won else "no majority"
    print(f"tick {tick:2}: {candidate.name} times out, term {candidate.term}, {votes} of {len(nodes)} votes, {result}")


def send_heartbeats(leader: Node, nodes: list[Node], tick: int) -> None:
    for peer in nodes:
        if peer is leader or not peer.alive:
            continue
        if peer.term > leader.term:  # someone has moved on without me
            print(f"tick {tick:2}: {leader.name} (term {leader.term}) sees term {peer.term} and steps down")
            leader.term, leader.role, leader.voted_for = peer.term, "follower", None
            return
        if peer.term < leader.term:
            peer.term, peer.voted_for = leader.term, None
        peer.role, peer.silence = "follower", 0


def step(nodes: list[Node], tick: int) -> None:
    for node in nodes:
        if not node.alive:
            continue
        if node.role == "leader":
            send_heartbeats(node, nodes, tick)
        else:
            node.silence += 1
            if node.silence >= node.timeout:
                start_election(node, nodes, tick)


if __name__ == "__main__":
    nodes = [Node("n1", 5), Node("n2", 3), Node("n3", 7), Node("n4", 4), Node("n5", 6)]
    n2 = nodes[1]
    for tick in range(1, 14):
        if tick == 6:
            n2.alive = False
            print("tick  6: n2 crashes")
        if tick == 12:
            n2.alive = True
            print("tick 12: n2 restarts, still believing it leads term 1")
        step(nodes, tick)
    print("final:", ", ".join(f"{n.name} {n.role} t{n.term}" for n in nodes))
```

</div>
</div>

Output:

```text
tick  3: n2 times out, term 1, 5 of 5 votes, becomes leader
tick  6: n2 crashes
tick  8: n4 times out, term 2, 4 of 5 votes, becomes leader
tick 12: n2 restarts, still believing it leads term 1
tick 12: n2 (term 1) sees term 2 and steps down
final: n1 follower t2, n2 follower t2, n3 follower t2, n4 leader t2, n5 follower t2
```

## Where it shows up

- **etcd**, the store behind every Kubernetes cluster, is a Raft implementation.
- **HashiCorp Consul**, **Nomad** and **Vault** share one Raft library.
- **Apache Kafka** replaced ZooKeeper with KRaft, a Raft-based controller quorum. From version 4.0 in 2025 it is the only mode.
- **CockroachDB**, **TiKV** and **YugabyteDB** run thousands of Raft groups, one per range of data.
- **RabbitMQ** quorum queues, **ScyllaDB**'s cluster metadata and **Redpanda** all use Raft.

## The paper

Section 5.2 is leader election. The rest of section 5 is the next page.

{% include paper.html id="ongaro-2014" %}

The site [raft.github.io](https://raft.github.io/) has an interactive visualization by the authors and a list of implementations in dozens of languages.

## Limits

- **Timeouts need tuning.** Too short, and a slow disk or a busy network triggers pointless elections. Too long, and a real failure takes a long time to notice. The paper's guidance: the timeout should be about ten times the time a message takes to reach the others and be answered.
- **A returning server can disrupt a healthy cluster.** A server that was cut off keeps starting elections and raising its term. When it reconnects, its high term forces the working leader to step down. The **pre-vote** extension fixes this and is covered under [Raft in production](/distributed-systems/consensus/raft-in-production/).
- **No leader, no progress.** During an election, typically a few hundred milliseconds, the cluster accepts no writes.
- **Leadership is not enough.** Electing a leader says nothing yet about whose log is right. That is the [next page](/distributed-systems/consensus/raft-log-replication/).

## Check yourself

<details class="check">
<summary>A leader in term 4 is cut off from the cluster. The others elect a leader for term 5. The link is restored. What happens to the old leader, step by step?</summary>
<p>It sends a heartbeat with term 4. The receivers have term 5 and reject it, replying with their term. The old leader sees a higher term, updates to 5 and becomes a follower. It then accepts heartbeats from the term-5 leader.</p>
</details>

<details class="check">
<summary>Why must a server write its vote to disk before answering?</summary>
<p>If it voted, crashed, restarted with no memory of the vote and voted again in the same term for someone else, two candidates could each collect a majority. That would mean two leaders in one term.</p>
</details>

<details class="check">
<summary>In a five-server cluster, two candidates each receive two votes (counting their own) and the fifth server is down. What happens next?</summary>
<p>Neither has the three votes needed. Both wait out a new random election timeout. Whichever times out first starts a new term and asks for votes again. With different timeouts, one will usually win cleanly.</p>
</details>

<details class="check">
<summary>A server is cut off alone for a minute. Its election timeout is about 200 ms. Roughly what is its term when the link comes back, and has it ever been leader?</summary>
<p>It times out and starts a new election about five times a second, so its term has risen by roughly 300. It has never been leader: each time it had one vote, its own. When it reconnects, that high term will force the real leader to step down, which is the disruption that pre-vote, on a later page, exists to prevent.</p>
</details>

<details class="check">
<summary>Heartbeats take about 10 ms to reach followers. Someone sets the election timeout to 15 ms to make failover fast. What goes wrong?</summary>
<p>Any heartbeat delayed by a few milliseconds looks like a dead leader. Followers start elections against a healthy leader, terms climb, and the cluster spends its time electing instead of working. The timeout must be several times the heartbeat's travel time, which is why the paper suggests 150 to 300 ms.</p>
</details>

<details class="check">
<summary>Six servers, split three and three by a partition. Can either side elect a leader? What does that say about even cluster sizes?</summary>
<p>No. A majority of six is four, and each side has three. A five-server cluster split three and two would still have a working side. The sixth server raised the majority without raising the number of failures survived, so it bought nothing.</p>
</details>
