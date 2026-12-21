---
title: Raft in Production
description: What a real Raft system adds to the one-page algorithm. Snapshots, safe membership changes, reads that are never stale, pre-vote, and running thousands of Raft groups side by side.
kind: concept
level: Advanced
time: 16 min
as_of: 2026-12
prereqs:
  - /distributed-systems/consensus/raft-log-replication/
next:
  - /distributed-systems/consensus/locks-and-leases/
  - /distributed-systems/consensus/after-raft/
  - /distributed-systems/transactions/distributed-sql/
papers:
  - ongaro-thesis-2014
  - howard-2020
---

## The problem

The core of Raft, [election](/distributed-systems/consensus/raft-leader-election/) plus [log replication](/distributed-systems/consensus/raft-log-replication/), fits on one page. Run only that for a year and you hit four walls:

- The log has grown until the disk is full.
- A machine died for good and you cannot replace it.
- A client read a value that had already been overwritten.
- A server with a flaky network keeps knocking the leader over.

Each has a standard answer. Together they are the difference between a consensus algorithm and a system you can operate.

## Building the idea

### Step 1: Snapshots keep the log short

Once entries are applied, the state machine already contains their effect. So periodically each server writes its whole state to disk as a **snapshot**, tagged with the index and term of the last entry it covers, and throws away the log up to that point.

A follower that is so far behind that the leader has already discarded the entries it needs is sent the snapshot itself, then the entries after it.

### Step 2: Changing the members safely

You want to go from servers {A, B, C} to {A, B, D}. The danger is the moment when some servers use the old list and some the new one. A majority of the old list (A, C) and a majority of the new (B, D) have no server in common. Two leaders could be elected in the same term.

The fix in common use is to **change one server at a time**. When the old and new lists differ by one server, any majority of one overlaps any majority of the other. The change itself is a log entry, replicated and committed like any command.

A new server starts with an empty log. If it counted towards the majority right away, the cluster would be one slow member away from stalling. So it first joins as a **learner**: it receives the log and does not vote. It is promoted once it has caught up.

### Step 3: Reads that are never stale

A leader could answer a read from its own state without touching the log. That is fast and wrong. The leader may have been replaced without knowing, and a newer leader may have committed newer writes. The client gets a stale value, which breaks [linearizability](/distributed-systems/replication/consistency-models/).

Three ways to be safe:

- **Put the read in the log.** Correct, and it costs a full write for every read.
- **ReadIndex.** The leader notes its commit index, sends a round of heartbeats, and answers once a majority has replied. That proves it was still leader when the read arrived. No disk write.
- **Leader lease.** Followers promise not to elect anyone else for a set time after each heartbeat. Within that window the leader answers at once. Fastest, and it relies on [clocks](/distributed-systems/time/physical-clocks/) not drifting too far.

### Step 4: Stopping disruptive servers

A server cut off from the rest keeps timing out and raising its term. When it reconnects, its higher term forces the healthy leader to step down, for no benefit.

**Pre-vote** prevents this. Before raising its term, a would-be candidate asks: "would you vote for me?". Servers that are hearing from a working leader say no. The isolated server never raises its term and rejoins quietly.

### Step 5: Many groups, not one big one

A single Raft group has one leader, so one machine handles every write. To scale, systems cut the data into ranges and give each range **its own Raft group**, typically three or five replicas. One cluster may run hundreds of thousands of groups, with leaders spread across machines. This is **Multi-Raft**. It combines consensus with [partitioning](/distributed-systems/scaling/partitioning/), and it is the base of [distributed SQL databases](/distributed-systems/transactions/distributed-sql/).

### Step 6: Disks lie too

The papers assume a disk either works or stops. Real disks also return corrupted data, or report a write as saved when it is not. Production systems checksum every log entry, and a server that finds a damaged entry repairs it from its peers. It must not treat the damage as "the log ends here", because that can silently discard committed data.

## Try it yourself

{% include viz.html type="raft" scenario="stale-read" %}

Three servers, with a client attached to the old leader.

1. Press **Partition leader**. The other two elect a new leader and commit a new value.
2. Press **Read (local)** on the old leader. It answers with the old value. That is the stale read.
3. Press **Read (ReadIndex)**. The old leader tries its heartbeat round, gets no majority and refuses.
4. Switch to the **Membership** scenario. Try to swap two servers at once and find the moment with two disjoint majorities. Then do it one server at a time.
5. In the **Disruptive server** scenario, compare a rejoining server with pre-vote off and on.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
leader, on read (ReadIndex):
    read_index = commit_index
    send a heartbeat to all followers
    if fewer than a majority acknowledge my term:
        refuse: "not the leader"
    wait until last_applied >= read_index
    answer from the state machine

leader, on read (lease):
    if now < time of last majority heartbeat + lease length:
        answer from the state machine
    else:
        fall back to ReadIndex
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass
class Server:
    name: str
    term: int
    value: str
    believes_leader: bool = False


class NotLeader(Exception):
    pass


def read_local(leader: Server) -> str:
    return leader.value  # trusts that it is still the leader


def read_index(leader: Server, reachable: list[Server], cluster_size: int) -> str:
    """Prove leadership first: a majority must still accept this server's term."""
    acks = 1 + sum(1 for peer in reachable if peer.term <= leader.term)
    if acks <= cluster_size // 2:
        raise NotLeader(f"{leader.name} reached {acks} of {cluster_size}")
    return leader.value


if __name__ == "__main__":
    a = Server("A", term=1, value="v1", believes_leader=True)
    b = Server("B", term=1, value="v1")
    c = Server("C", term=1, value="v1")

    # A is cut off. B and C elect B for term 2 and commit a new value.
    b.term = c.term = 2
    b.believes_leader = True
    b.value = c.value = "v2"

    print("client asks A, local read:", read_local(a), " <- stale, v2 is already committed")
    try:
        read_index(a, reachable=[], cluster_size=3)
    except NotLeader as err:
        print("client asks A, ReadIndex : refused,", err)
    print("client asks B, ReadIndex :", read_index(b, reachable=[c], cluster_size=3))
```

</div>
</div>

Output:

```text
client asks A, local read: v1  <- stale, v2 is already committed
client asks A, ReadIndex : refused, A reached 1 of 3
client asks B, ReadIndex : v2
```

## The papers

{% include paper.html id="ongaro-thesis-2014" %}

Diego Ongaro's PhD thesis is the Raft paper with everything put back in. Chapter 4 covers membership changes, including the single-server method. Chapter 5 covers log compaction. Chapter 6 covers client interaction, including ReadIndex and leases. Chapter 9 covers pre-vote. If you operate or implement Raft, this is the document to keep open. It is clearly written and can be read a chapter at a time.

A footnote on how hard this is: in 2015 Ongaro reported a bug in the thesis's own single-server membership change. Two changes started by different leaders in quick succession could produce two majorities with no server in common. The fix is one rule: a new leader must commit an entry from its own term before starting a membership change.

{% include paper.html id="howard-2020" %}

Heidi Howard and Richard Mortier describe Multi-Paxos in Raft's vocabulary and compare the two line by line. Their conclusion: the algorithms are far more alike than their reputations suggest. The real difference is in leader election. Raft only lets an up-to-date server win, which keeps things simple. Paxos lets any server win and makes it catch up, which is more flexible. Raft's advantage is mostly in presentation. A good paper to read once you know both.

## Where it shows up

- **etcd** uses learners, pre-vote, ReadIndex and optional lease reads. Its slow-disk warnings are among the most searched Kubernetes messages, because disk sync time feeds directly into heartbeats.
- **CockroachDB**, **TiKV** and **YugabyteDB** are Multi-Raft systems with a Raft group per range.
- **Apache Kafka** from 4.0 runs its metadata on KRaft only. ZooKeeper support was removed in 2025.
- **Consul** exposes the read choice directly: `consistent`, `default` (lease-based) and `stale`.

## Limits

- **Every extension is a new source of bugs.** Membership changes and snapshots are where real implementations fail. Use a library that has been tested hard. See [testing](/distributed-systems/operations/testing/).
- **Lease reads depend on clocks.** A clock that jumps can make a deposed leader believe its lease is still valid.
- **Snapshots are heavy.** Writing and shipping a multi-gigabyte snapshot competes with normal traffic. Keeping groups small is one reason for Multi-Raft.
- **Disk speed is cluster health.** Every write waits for a disk sync on a majority. A slow disk on the leader looks like a slow cluster, and a very slow one triggers elections.
- **Losing a majority needs manual repair.** If two of three members are lost for good, no automatic procedure can safely recover. An operator has to force a new configuration and accept possible data loss.

## Check yourself

<details class="check">
<summary>Why is swapping two of three servers in one step unsafe, when swapping one at a time is safe?</summary>
<p>From {A, B, C} to {A, D, E}, an old majority {B, C} and a new majority {D, E} share no server, so each could elect a leader. When the lists differ by a single server, every old majority overlaps every new majority.</p>
</details>

<details class="check">
<summary>A leader answers a read from local state without checking anything. Describe a sequence where the client sees stale data.</summary>
<p>The leader is partitioned from the others. They elect a new leader, which commits a write. The old leader has not yet noticed and still believes it leads. A client connected to it reads and gets the value from before that write.</p>
</details>

<details class="check">
<summary>What does a learner protect against?</summary>
<p>A brand-new server has an empty log. As a voting member it would count towards the majority size without being able to help commit anything until it caught up, so one more slow or failed server could stall the cluster. A learner catches up first and only then gets a vote.</p>
</details>
