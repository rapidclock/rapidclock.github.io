---
title: Quorums and Leaderless Replication
description: Replicate without a leader by writing to several nodes and reading from several, sized so the two sets always overlap. The Dynamo design, its repair mechanisms, and what it does not guarantee.
kind: concept
level: Intermediate
time: 19 min
prereqs:
  - /distributed-systems/replication/leader-follower/
  - /distributed-systems/replication/consistency-models/
next:
  - /distributed-systems/replication/crdts/
  - /distributed-systems/scaling/consistent-hashing/
papers:
  - decandia-2007
  - gifford-1979
---

## The problem

With a [leader](/distributed-systems/replication/leader-follower/), every write depends on one machine. When it fails, writes stop until failover finishes, and failover is the risky part.

Around 2004, Amazon decided that for the shopping cart this was unacceptable. A customer must always be able to add an item, even with disks failing and data centers unreachable. Their answer was to remove the leader. Any replica accepts writes. The question becomes: with no single source of truth, how does a reader find the latest value?

## Building the idea

### Step 1: Write to several, don't wait for all

Keep each value on **N** replicas. To write, send it to all N and call it a success once **W** of them confirm. A slow or dead replica does not hold you up, as long as W others answer.

### Step 2: Read from several, take the newest

Each value is stored with a version. To read, ask the replicas and wait for **R** answers. Return the one with the highest version.

### Step 3: Make the sets overlap

Here is the central idea. If

```text
R + W > N
```

then any R replicas and any W replicas must share at least one member. The reader is sure to ask at least one replica that has the latest write.

With `N = 3`, `W = 2`, `R = 2`: a write lands on two replicas. A read asks two. Among three replicas, two sets of two always share one.

### Step 4: Tune it

| Setting (N = 3) | Effect |
| --- | --- |
| W = 2, R = 2 | Balanced. Survives one dead replica for both reads and writes. |
| W = 3, R = 1 | Fast reads. One dead replica blocks all writes. |
| W = 1, R = 3 | Fast writes. One dead replica blocks all reads. |
| W = 1, R = 1 | Fastest. No overlap, so reads may be stale. |

### Step 5: Repair the stragglers

Replicas that missed a write need to catch up. Three mechanisms do it:

- **Read repair.** A reader that sees an old version on one replica writes the newest version back to it.
- **Anti-entropy.** A background process compares replicas and copies what is missing. Hash trees (Merkle trees), which summarise a large data set as a small tree of checksums, let two replicas find their differences without sending all the data.
- **Hinted handoff.** If a replica is down, another node keeps the write for it and passes it on when the replica returns.

### Step 6: Concurrent writes still conflict

Two clients write the same key at the same time through different replicas. No leader put them in order. The system must either detect the conflict with [vector clocks](/distributed-systems/time/vector-clocks/) and keep both versions, or pick one by timestamp and silently drop the other, with the [clock problems](/distributed-systems/time/physical-clocks/) that brings.

### Step 7: Overlap is not linearizability

Even with `R + W > N`, a quorum store does not behave like one copy:

- A write that reached only one replica before failing still exists there. Some readers will see it and some will not.
- A read that overlaps a write can see the new value, and a later read can see the old one.
- A **sloppy quorum** accepts writes on stand-in nodes when the proper replicas are unreachable. That keeps writes available and breaks the overlap.

For true single-copy behaviour you need [consensus](/distributed-systems/consensus/the-problem/).

## What people get wrong

- **"R + W > N means I always read the latest value."** It means that if a write *completed* on W replicas and nothing else is going on, a read will find it. Concurrent writes, failed writes and sloppy quorums all get through that condition.
- **"A quorum is a majority."** A quorum is whatever sets you chose so that the overlap you need is guaranteed. `W = 3, R = 1` on three replicas has no majorities for reads and still overlaps.
- **"A failed write did not happen."** It may sit on one replica, and read repair may later copy it to the rest. A write that reported failure can become the value everyone sees.
- **"The newest version wins, so nothing is lost."** "Newest" by wall-clock timestamp silently discards a concurrent write. Whether you lose data depends on how conflicts are detected, and timestamps are the lossy option.
- **"W = 1 is a small risk for a big speed-up."** With `R = 1` as well, most reads of a recent write are stale: on five replicas a read hits the one fresh copy one time in five.
- **"Leaderless means no coordination problems."** It trades failover for conflicts. The work moves from the system, which no longer orders writes, to the application, which must merge them.

## Try it yourself

{% include viz.html type="quorum" %}

Five replicas in a ring, each showing its value and version. Sliders set N, W and R.

1. Set `W = 3`, `R = 3`. Write, then read. The nodes that answered both are highlighted: the overlap.
2. Set `W = 2`, `R = 2`. Press **Read** several times until the read misses every node that took the write.
3. Turn on **read repair** and watch a stale replica get fixed by a read.
4. Take two replicas down. Which settings can still write? Which can still read?

## Build it by hand

You will build two things. First a brute-force proof of the quorum rule: try every possible write set and read set and count the reads that miss the write. Then a quorum read with read repair. Seeing the count hit exactly zero is worth more than the algebra.

### Build 1: What a replica holds

Each replica stores a value and a version number that grows with every write. Putting the version first means Python's `max` picks the newest.

```python
Replica = tuple[int, str]  # (version, value)
```

### Build 2: Enumerate every write set and read set

A write with `W = 3` out of 5 succeeds once any three replicas have it. Which three depends on timing. `combinations(range(n), w)` lists every possible choice, and the same goes for which `r` replicas answer a read.

```python
def stale_reads(n: int, w: int, r: int) -> tuple[int, int]:
    """Try every choice of W replicas for a write and R replicas for the next read."""
    stale = total = 0
    for wrote in combinations(range(n), w):
        for asked in combinations(range(n), r):
            total += 1
            if not set(wrote) & set(asked):  # nobody we asked has the new value
                stale += 1
    return stale, total
```

`set(wrote) & set(asked)` is the intersection: the replicas that took the write *and* were asked by the read. If it is empty, nobody the reader asked has the new value, and the read is stale.

### Build 3: Run the table

```python
n = 5
for w, r in [(3, 3), (4, 2), (2, 4), (2, 3), (2, 2), (1, 1)]:
    stale, total = stale_reads(n, w, r)
    rule = "R + W > N " if r + w > n else "R + W <= N"
    print(f"N={n} W={w} R={r}  {rule}  stale reads: {stale:3} of {total}")
```

Whenever `R + W > N`, the stale count is 0 out of every possible combination. Drop to `R + W = N` and stale reads appear. This is the pigeonhole argument from Step 3, checked exhaustively.

### Build 4: A quorum read

The reader asks `R` replicas and takes the answer with the highest version.

```python
def read(replicas: list[Replica], asked: tuple[int, ...], repair: bool) -> Replica:
    newest = max(replicas[i] for i in asked)
    if repair:
        for i in asked:
            replicas[i] = newest  # read repair: bring stale replicas up to date
    return newest
```

`max(replicas[i] for i in asked)` compares `(version, value)` pairs, so the version decides. The `repair` branch is **read repair**: having learned the newest value, the reader writes it back to any replica it asked that was behind. Reads slowly heal the cluster as a side effect.

### Build 5: Watch repair happen

```python
replicas: list[Replica] = [(1, "old")] * 5
for i in (0, 1, 2):
    replicas[i] = (2, "new")  # a write with W = 3 reached replicas 0, 1, 2
print("read from 2, 3, 4:", read(replicas, (2, 3, 4), repair=True))
print("replicas after read repair:", [value for _, value in replicas])
```

The write reached replicas 0, 1 and 2. The read asks 2, 3 and 4. Replica 2 is the overlap that carries the new value, and after the read, 3 and 4 hold it too.

### Check it

- Every row with `R + W > N` must show 0 stale reads. `W=2, R=3` must show some.
- `W=1, R=1` on five replicas: 20 of 25 reads are stale. That is the default of many "fast" configurations.
- Break it on purpose: store `(value, version)` with the value first. `max` now compares strings, and "old" beats "new" alphabetically.

### Take it further

1. Add replica failures: mark some replicas down, and make writes and reads fail when fewer than `W` or `R` are up. Tabulate which settings survive one and two failures.
2. Build the write path too: `write(replicas, reached, value)` that reads the current highest version first and stores version + 1.
3. Issue two writes concurrently from the same starting version. Both get the same version number, and `max` breaks the tie on the value. Replace the integer with a vector clock and return both values as siblings.
4. Implement a sloppy quorum: when a home replica is down, write to a stand-in with a hint, and deliver the hint when the home replica returns. Then find a read that misses a sloppy write despite `R + W > N`.

## In code

Try every possible choice of write set and read set, and count how often the reader misses the latest write.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
write(key, value):
    version = newest version I know + 1
    send (value, version) to all N replicas
    succeed when W have confirmed

read(key):
    ask all N replicas, wait for R answers
    newest = the answer with the highest version
    send newest back to any replica that answered with less   (read repair)
    return newest
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations

Replica = tuple[int, str]  # (version, value)


def stale_reads(n: int, w: int, r: int) -> tuple[int, int]:
    """Try every choice of W replicas for a write and R replicas for the next read."""
    stale = total = 0
    for wrote in combinations(range(n), w):
        for asked in combinations(range(n), r):
            total += 1
            if not set(wrote) & set(asked):  # nobody we asked has the new value
                stale += 1
    return stale, total


def read(replicas: list[Replica], asked: tuple[int, ...], repair: bool) -> Replica:
    newest = max(replicas[i] for i in asked)
    if repair:
        for i in asked:
            replicas[i] = newest  # read repair: bring stale replicas up to date
    return newest


if __name__ == "__main__":
    n = 5
    for w, r in [(3, 3), (4, 2), (2, 4), (2, 3), (2, 2), (1, 1)]:
        stale, total = stale_reads(n, w, r)
        rule = "R + W > N " if r + w > n else "R + W <= N"
        print(f"N={n} W={w} R={r}  {rule}  stale reads: {stale:3} of {total}")

    replicas: list[Replica] = [(1, "old")] * 5
    for i in (0, 1, 2):
        replicas[i] = (2, "new")  # a write with W = 3 reached replicas 0, 1, 2
    print("read from 2, 3, 4:", read(replicas, (2, 3, 4), repair=True))
    print("replicas after read repair:", [value for _, value in replicas])
```

</div>
</div>

Output:

```text
N=5 W=3 R=3  R + W > N   stale reads:   0 of 100
N=5 W=4 R=2  R + W > N   stale reads:   0 of 50
N=5 W=2 R=4  R + W > N   stale reads:   0 of 50
N=5 W=2 R=3  R + W <= N  stale reads:  10 of 100
N=5 W=2 R=2  R + W <= N  stale reads:  30 of 100
N=5 W=1 R=1  R + W <= N  stale reads:  20 of 25
read from 2, 3, 4: (2, 'new')
replicas after read repair: ['new', 'new', 'new', 'new', 'new']
```

Whenever `R + W > N` there is no way to choose the sets that produces a stale read. Below that, some choices do.

## Where it shows up

- **Apache Cassandra** and **ScyllaDB** let you choose the consistency level per query: `ONE`, `QUORUM`, `ALL`.
- **Riak** follows the Dynamo paper most closely, siblings included.
- **Amazon Aurora** stores six copies of your data across three zones and writes with a quorum of four. See [object storage](/distributed-systems/frontier/object-storage/).
- **Consensus protocols** use the same overlap argument, with majorities. See [the consensus problem](/distributed-systems/consensus/the-problem/).

## The papers

{% include paper.html id="decandia-2007" %}

One trap: **Amazon DynamoDB is not Dynamo.** The cloud service launched in 2012 shares the name and little else. Its 2022 paper describes a leader per partition, kept in agreement with [Multi-Paxos](/distributed-systems/consensus/replicated-log/), a consensus protocol from later in this track.

{% include paper.html id="gifford-1979" %}

## Limits

- **Not linearizable**, for the reasons in step 7.
- **Timestamps decide conflicts in most deployments.** Cassandra keeps the write with the highest timestamp, so a server with a fast clock wins arguments it should lose.
- **Deletes can come back.** A deleted value must be remembered as a "tombstone" until every replica has heard. Drop the tombstone too early and an out-of-date replica brings the value back.
- **Tail latency**, the time taken by the slowest few requests. Waiting for the R-th or W-th fastest answer is good. But a request needing 3 of 3 is as slow as the slowest replica.

## Check yourself

<details class="check">
<summary>N = 5 and you want writes to survive two dead replicas. What is the largest W, and what R keeps reads up to date?</summary>
<p>With two replicas dead, three can confirm, so W is at most 3. For overlap you need R + W > 5, so R must be at least 3.</p>
</details>

<details class="check">
<summary>With N = 3, W = 2, R = 2, a write is confirmed by replicas A and B. A read asks B and C. Which value does it return, and what does read repair then do?</summary>
<p>B has the new version and C has the old one. The reader returns the newer value from B, then writes that value to C so that C is no longer stale.</p>
</details>

<details class="check">
<summary>A write is sent with W = 2 but only one replica confirms before the client times out. The client reports failure. Is the write gone?</summary>
<p>No. One replica has it. A later read that includes that replica will return it, and read repair may spread it to the others. A "failed" quorum write can still take effect, which is one reason quorum stores are not linearizable.</p>
</details>

<details class="check">
<summary>Two clients write the same key at the same moment with N = 3, W = 2. Client 1's write lands on A and B. Client 2's lands on B and C. Both report success. What is stored where, and what does a reader need in order to notice?</summary>
<p>A holds client 1's value, C holds client 2's, and B holds whichever arrived second, or both. Both writes met their quorum. A reader asking any two replicas can receive two different values. With version vectors it sees that they are concurrent and keeps both for merging. With timestamps it keeps the larger and one client's acknowledged write is gone.</p>
</details>
