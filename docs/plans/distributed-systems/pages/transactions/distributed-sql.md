---
title: How Distributed SQL Databases Work
description: Spanner, CockroachDB and their relatives, taken apart layer by layer. Ranges, a consensus group per range, versioned storage, two-phase commit on top, and a clock to order it all.
kind: concept
level: Advanced
time: 18 min
as_of: 2026-12
prereqs:
  - /distributed-systems/transactions/two-phase-commit/
  - /distributed-systems/consensus/raft-log-replication/
  - /distributed-systems/scaling/partitioning/
  - /distributed-systems/time/hybrid-clocks/
next:
  - /distributed-systems/operations/overload/
  - /distributed-systems/frontier/object-storage/
papers:
  - corbett-2012
  - thomson-2012
  - taft-2020
---

## The problem

For years you had to choose. A relational database gave you SQL and transactions on one machine. A "NoSQL" store gave you scale across many machines and took transactions away. Application developers were left to reinvent consistency by hand.

In 2012 Google published Spanner, which did both: SQL, strictly serializable transactions, automatic sharding, and survival of a whole data center failing. A family of systems followed. None of them contains a new trick. Each is an assembly of ideas you have already met, stacked in layers. This page is that assembly.

## Building the idea

### Layer 1: Split the data into ranges

All rows live in one large sorted map from key to value. The map is cut into [ranges](/distributed-systems/scaling/partitioning/) of a few hundred megabytes. Ranges split when they grow and merge when they shrink. Any single machine holds a subset of the ranges.

### Layer 2: Replicate each range with consensus

Every range is its own [Raft or Paxos group](/distributed-systems/consensus/raft-in-production/), usually three or five replicas in different zones or regions. A write to a range goes to that group's leader and is committed once a majority has it.

A cluster runs many thousands of these groups at once. Losing a machine means every group that had a replica there loses one member, keeps its majority, and carries on.

### Layer 3: Keep multiple versions of every value

Storage is [multi-version](/distributed-systems/transactions/isolation/). Each write adds a version stamped with a timestamp. A read at timestamp `t` sees the newest version at or before `t`.

This gives lock-free snapshot reads. A long analytical query reads "the database as of 12:00:00" while writes continue.

### Layer 4: Commit across ranges with two-phase commit

A transaction touching one range is a single consensus write. A transaction touching several ranges uses [two-phase commit](/distributed-systems/transactions/two-phase-commit/), with a twist that removes its weakness: **every participant is a consensus group**, and the transaction's commit record is itself stored in one. No single machine failure can leave a transaction in doubt.

While a transaction is in progress, its writes are stored as provisional versions, often called **intents**. A reader that meets an intent checks the transaction's status: if committed, treat the intent as a real version, and if aborted, ignore it.

### Layer 5: Order everything with a clock

Each transaction needs a commit timestamp, and timestamp order must agree with real-time order across the whole cluster, or readers would see transactions out of sequence. Three approaches are in use, all from the [clocks pages](/distributed-systems/time/hybrid-clocks/):

- **TrueTime and commit wait** (Spanner). Special clocks give a tight bound on the error, and each commit waits that bound out.
- **Hybrid logical clocks with an uncertainty window** (CockroachDB, YugabyteDB). Ordinary synchronized clocks, with reads restarted when they find a value too close to call.
- **A timestamp oracle** (TiDB). One service hands out increasing timestamps to everyone. Simple, and every transaction makes a round trip to it.

### The whole stack

```text
        SQL             parse, plan, turn rows into key-value operations
   transactions         two-phase commit across ranges, with timestamps
     versioned KV       many versions per key, snapshot reads
      consensus         one Raft or Paxos group per range
       ranges           the keyspace, cut into pieces and spread out
```

### A different architecture: decide the order first

Everything above runs the transaction first and then tries to commit it, aborting if it conflicts. **Deterministic databases** reverse that. All replicas first agree on a **global order of transaction requests**, using a [replicated log](/distributed-systems/consensus/replicated-log/). Each replica then executes the transactions in that order. Since execution is deterministic, every replica reaches the same state with no two-phase commit and no in-doubt period. The Calvin paper introduced the idea. FoundationDB shares some of it: a small set of sequencer and resolver processes orders and conflict-checks transactions before storage servers apply them.

### 2026: the pieces come apart

The newest systems split the layers into separate services that scale on their own. Amazon Aurora DSQL, generally available since 2025, has stateless query processors, a separate service that checks for conflicts at commit time, a replicated journal that orders committed transactions, and storage that follows the journal. Transactions run optimistically against a snapshot and are checked only at commit. Timestamps come from a bounded-error clock service. The same layers are all there, rearranged, with [object storage](/distributed-systems/frontier/object-storage/) increasingly at the bottom.

## Try it yourself

{% include viz.html type="distributed-txn" %}

Two ranges, each with three replicas spread over three regions, and a transaction that moves money from a key in one range to a key in the other.

1. Press **Run transfer** and step through: read, write intents through each range's leader, prepare, commit record, resolve intents.
2. During the transfer, press **Read total at snapshot**. The total is the same before and after, never mid-way.
3. **Kill one region** and run the transfer again. Each range still has a majority.
4. **Kill two replicas of range 1**. The transfer cannot prepare and aborts. Nothing changes in range 2.
5. Turn on **Commit wait** and watch the pause before the client is answered. Widen the clock uncertainty and watch it grow.

## In code

A toy with the layers visible: ranges that need a majority, provisional intents, a commit timestamp and snapshot reads.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
transfer(from, to, amount):
    ts = now
    a = read(from, ts); b = read(to, ts)
    for each range involved:                     phase 1
        write an intent through that range's consensus group
        if the range has no majority, or the key is locked: abort everything
    write "committed at commit_ts" to the transaction record   (a consensus write)
    for each range involved:                     phase 2, can be lazy
        turn intents into real versions stamped commit_ts

read(key, ts):
    newest version of key with timestamp <= ts
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Range:
    """One slice of the keyspace, replicated on three nodes."""

    def __init__(self, name: str, data: dict[str, int]) -> None:
        self.name = name
        self.versions = {key: [(0, value)] for key, value in data.items()}  # (timestamp, value)
        self.intents: dict[str, tuple[str, int]] = {}  # key -> (transaction, provisional value)
        self.replicas_up = 3

    def has_majority(self) -> bool:
        return self.replicas_up >= 2

    def prepare(self, txn: str, key: str, value: int) -> bool:
        if not self.has_majority() or key in self.intents:
            return False  # cannot replicate, or another transaction holds the key
        self.intents[key] = (txn, value)  # in a real system: a consensus write
        return True

    def finish(self, txn: str, commit_ts: int | None) -> None:
        for key, (owner, value) in list(self.intents.items()):
            if owner == txn:
                if commit_ts is not None:
                    self.versions[key].append((commit_ts, value))
                del self.intents[key]

    def read(self, key: str, ts: int) -> int:
        return next(value for stamp, value in reversed(self.versions[key]) if stamp <= ts)


class Database:
    def __init__(self, ranges: dict[str, Range]) -> None:
        self.ranges = ranges  # which range holds each key
        self.clock = 0

    def read(self, key: str, ts: int) -> int:
        return self.ranges[key].read(key, ts)

    def transfer(self, txn: str, source: str, target: str, amount: int) -> bool:
        ts = self.clock
        writes = {source: self.read(source, ts) - amount, target: self.read(target, ts) + amount}
        prepared = all(self.ranges[key].prepare(txn, key, value) for key, value in writes.items())
        commit_ts = None
        if prepared:
            self.clock += 1
            commit_ts = self.clock  # the commit record: also a consensus write
        for key in writes:
            self.ranges[key].finish(txn, commit_ts)
        return prepared


if __name__ == "__main__":
    r1, r2 = Range("r1", {"alice": 100}), Range("r2", {"bob": 50})
    db = Database({"alice": r1, "bob": r2})

    print("transfer 30:", db.transfer("t1", "alice", "bob", 30))
    for ts in (0, 1):
        a, b = db.read("alice", ts), db.read("bob", ts)
        print(f"  snapshot at {ts}: alice {a}, bob {b}, total {a + b}")

    r1.replicas_up = 2
    print("one replica of r1 down, transfer 10:", db.transfer("t2", "alice", "bob", 10))
    r1.replicas_up = 1
    print("two replicas of r1 down, transfer 10:", db.transfer("t3", "alice", "bob", 10))
    a, b = db.read("alice", db.clock), db.read("bob", db.clock)
    print(f"  latest: alice {a}, bob {b}, total {a + b}, leftover intents: {r1.intents | r2.intents}")
```

</div>
</div>

Output:

```text
transfer 30: True
  snapshot at 0: alice 100, bob 50, total 150
  snapshot at 1: alice 70, bob 80, total 150
one replica of r1 down, transfer 10: True
two replicas of r1 down, transfer 10: False
  latest: alice 60, bob 90, total 150, leftover intents: {}
```

## The papers

{% include paper.html id="corbett-2012" %}

The paper that showed a globally distributed database could be strictly serializable. Half of it is the stack described above: tablets, Paxos groups, two-phase commit across groups. The other half is TrueTime, covered on the [clocks page](/distributed-systems/time/hybrid-clocks/). Read section 2 for the architecture and section 4 for how transactions and timestamps fit together. One line from the paper became a motto for the whole movement: it is better to have application programmers deal with performance problems due to overuse of transactions as bottlenecks arise, than to always code around the lack of transactions.

{% include paper.html id="thomson-2012" %}

Published the same year as Spanner, with the opposite design. Calvin's authors observe that the expensive, fragile part of a distributed transaction is agreeing on the outcome after the fact. If replicas agree on the **input**, the ordered list of transactions, before executing anything, the outcome is already determined and no commit protocol is needed. The cost is that a transaction must declare what it will read and write in advance. It is a clear paper to read after Spanner to see that the layered design is a choice, not a necessity.

{% include paper.html id="taft-2020" %}

The CockroachDB paper is the most approachable description of a Spanner-style system built **without** special clocks. It covers the Raft-per-range layout, the transaction protocol with write intents, the hybrid logical clock and uncertainty restarts, and the optimisations that cut two-phase commit's latency. If you read one paper to understand how these databases work in practice, read this one.

## Where it shows up

- **Google Spanner** and its cloud service.
- **CockroachDB** and **YugabyteDB**, which speak the PostgreSQL protocol.
- **TiDB**, which speaks the MySQL protocol, on top of the TiKV store.
- **Amazon Aurora DSQL**, a serverless, multi-region, PostgreSQL-compatible service.
- **FoundationDB**, a transactional key-value store that others build databases on, including Apple's and Snowflake's metadata layers.

Sharded-but-not-transactional systems such as Vitess and Citus sit nearby. They spread a single-node database over shards and offer limited cross-shard transactions.

## Limits

- **Latency has a floor.** A write waits for a majority of its range. Spread replicas across continents and every write costs a cross-continent round trip. A transaction across ranges costs more.
- **Contention means retries.** Under optimistic or serializable schemes, transactions that collide are aborted and rerun. Hot rows can spend most of their time retrying.
- **Hot ranges.** A sequential primary key sends every insert to the last range. The same [hot-spot advice](/distributed-systems/scaling/partitioning/) applies.
- **Cost and operations.** Three or five copies of everything, many moving parts, and expertise that is harder to hire for than PostgreSQL.
- **Most applications do not need one.** A single well-provisioned PostgreSQL server with a replica handles a very large amount of work. Reach for distributed SQL when you have outgrown that, or when you must survive the loss of a region with no data loss.

## Check yourself

<details class="check">
<summary>A transaction writes to keys in two ranges. Count the consensus groups involved in committing it, and say what each does.</summary>
<p>At least two, one per range, each replicating that range's write intents. The transaction's commit record is also a consensus write, stored in one of those groups or a third. Because all of them are replicated, no single machine failure leaves the transaction in doubt.</p>
</details>

<details class="check">
<summary>A reader finds a write intent on a key. What must it do before it knows which value to return?</summary>
<p>Look up the status of the transaction that owns the intent. If that transaction committed with a timestamp at or before the reader's, the intent is the value to return. If it aborted, the intent is ignored. If it is still pending, the reader waits or pushes it.</p>
</details>

<details class="check">
<summary>Your three replicas are in Virginia, Frankfurt and Singapore. Roughly what is the minimum latency of a single-range write, and why?</summary>
<p>About one round trip from the leader to the nearest other replica, since a majority of three is two. With the leader in Virginia, that is the Virginia to Frankfurt round trip, around 90 ms. No software change can remove it.</p>
</details>

<details class="check">
<summary>How does a deterministic database avoid two-phase commit?</summary>
<p>All replicas agree on the order of transaction requests before executing them. Since every replica runs the same deterministic transactions in the same order, they all reach the same outcome without having to vote on it afterwards.</p>
</details>
