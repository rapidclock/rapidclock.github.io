---
title: "Partitioning: Splitting Data Across Machines"
description: When the data or the write load outgrows one machine, split it. Range and hash partitioning, why hash-mod-N is a trap, hot keys, routing, and what gets harder once data is split.
kind: concept
level: Intermediate
time: 19 min
prereqs:
  - /distributed-systems/replication/leader-follower/
next:
  - /distributed-systems/scaling/consistent-hashing/
  - /distributed-systems/scaling/the-log/
papers:
  - chang-2006
---

## The problem

[Replication](/distributed-systems/replication/leader-follower/) puts the same data on every machine. That helps availability and read load. It does nothing when the data set is larger than one disk, or when writes arrive faster than one machine can take them, because every replica must still hold everything and apply every write.

To grow past one machine you split the data so that each machine holds a part. Each part is a **partition**, and splitting data this way is called **partitioning** or **sharding**. You will also see a part called a shard, range, region, tablet or vnode. They mean the same thing.

Partitioning and replication are combined: each partition is itself replicated on a few machines.

## Building the idea

### Step 1: You need a rule from key to partition

Given a key, such as a user id, which partition holds it? Everything follows from this one function. There are two families.

### Step 2: Partition by key range

Sort the keys and cut the sorted order into ranges, like volumes of an encyclopedia: A to F, G to M, N to Z.

- **Good:** keys that are close stay together, so a range scan ("all orders from March") reads one partition.
- **Bad:** load follows the data. If keys are timestamps, every new write lands in the last range. One partition is overloaded and the others sit idle. This is a **hot spot**.

Range-partitioned stores split a range in two when it grows too large and merge small neighbours.

### Step 3: Partition by hash

Run each key through a hash function and use the result to choose a partition. A good hash scatters even very similar keys evenly.

- **Good:** load spreads evenly, whatever the keys look like.
- **Bad:** neighbouring keys end up far apart. A range scan must ask every partition.

### Step 4: The modulo trap

The obvious hash rule is `partition = hash(key) % N`, with `N` machines. It works until `N` changes.

Go from 4 machines to 5 and `hash % 4` and `hash % 5` disagree for about 80% of keys. Nearly all your data has to move, right when you were short of capacity.

Two standard fixes:

- **Fixed slots.** Create many more partitions than machines, say 1,024 or 16,384, with `slot = hash(key) % 16384`. That mapping never changes. Machines own sets of slots. To add a machine, hand it some slots from each existing machine. Only those slots move.
- **Consistent hashing.** Covered on the [next page](/distributed-systems/scaling/consistent-hashing/).

### Step 5: Skew and hot keys

Even a perfect hash cannot split a single key. A celebrity with fifty million followers is one key, and every write about them lands on one partition. Options: split that key by adding a suffix (and merge on read), cache it hard, or give it dedicated machines. First you have to measure which keys are hot.

### Step 6: Someone has to know the map

A request arrives for key K. Three common ways to find its partition:

- **Smart client.** The client library holds the map and goes straight to the right node.
- **Proxy.** A routing tier holds the map and forwards.
- **Any node.** Ask any node. It forwards if the key is not its own.

In every case the map itself must be consistent across the cluster. It is kept in a [consensus-backed store](/distributed-systems/consensus/locks-and-leases/) or spread by [gossip](/distributed-systems/scaling/gossip/).

### Step 7: What partitioning costs

Operations inside one partition stay simple. Anything spanning partitions gets harder:

- **Secondary indexes.** "Find users by email" when data is partitioned by user id means either asking every partition, or maintaining a separate index that is partitioned differently and updated in step.
- **Joins and aggregates** must gather data from many machines.
- **Transactions** that touch two partitions need a protocol to commit on both or neither. That is the [transactions stage](/distributed-systems/transactions/two-phase-commit/).

**The choice of partition key is the most important decision in a scaled-out design.** Pick the key so that the operations you do most touch one partition.

## What people get wrong

- **"Sharding and replication are alternatives."** They answer different questions. Replication keeps copies of the same data for safety. Partitioning splits different data for capacity. Real systems do both: each partition is replicated.
- **"Hashing spreads the load evenly."** It spreads *keys* evenly. If one key takes a tenth of the traffic, one partition takes a tenth of the traffic, whatever the hash.
- **"More partitions can always be added later."** With `hash % N` adding one moves almost everything. Whether growing is cheap is decided on day one by the mapping you chose.
- **"Pick the partition key from the data model."** Pick it from the queries. The right key is the one that lets your most frequent operation touch a single partition, and it is often not the primary key you would have chosen on one machine.
- **"A query across partitions is just a slower query."** It is as slow as the slowest partition it asks, and it fails if any one of them fails. Ask 100 partitions that each answer slowly 1% of the time, and most queries hit a slow one.
- **"The partition map is configuration."** It is replicated state that changes while requests are in flight. A client with an old map sends a write to a node that no longer owns the key, and that node must know to refuse.

## Try it yourself

{% include viz.html type="partitioning" %}

A stream of keys falling into four buckets.

1. Choose **Range** with timestamp keys. Watch one bucket fill while the others stay empty.
2. Switch to **Hash**. The same keys spread evenly.
3. With `hash % N`, press **Add a node**. The keys that must move are highlighted. Count them.
4. Switch to **Fixed slots** and add a node again. Compare.
5. Turn on **One hot key** and see what hashing can and cannot fix.

## Build it by hand

You will build the two standard ways of assigning keys to machines, feed both the worst input for range partitioning, and then measure how many keys move when a machine is added under two different hashing schemes.

### Build 1: A hash function you can trust

Python's built-in `hash()` gives different results for strings each time the interpreter starts, to protect against certain attacks. Partitioning needs the opposite: every machine, today and after a restart, must compute the same number for the same key. So take the first step of every real system and use a fixed function.

```python
def h(key: str) -> int:
    return int(hashlib.md5(key.encode()).hexdigest(), 16)
```

A **hash function** turns any input into a number that looks random but is always the same for the same input. MD5 is fine for spreading keys. It is not fine for security, which is not what we are using it for.

### Build 2: Range against hash, on timestamps

```python
def spread(counts: Counter[int], partitions: int) -> list[int]:
    return [counts[p] for p in range(partitions)]

# One day of events, keyed by timestamp, in a store with one range per quarter.
stamps = [f"2026-12-21T{hour:02}:{minute:02}" for hour in range(24) for minute in range(60)]
by_range = Counter((int(s[5:7]) - 1) // 3 for s in stamps)
by_hash = Counter(h(s) % 4 for s in stamps)
print("timestamp keys by range:", spread(by_range, 4))
print("timestamp keys by hash: ", spread(by_hash, 4))
```

`by_range` assigns each key to a quarter of the year, which is what a range-partitioned store with one range per quarter does. All of today's keys fall in December, so every one lands in the last partition. `by_hash` scatters the same keys and comes out nearly even.

The first result is a **hot spot**: one partition taking all the traffic while the others sit idle. It is the standard failure of range partitioning on keys that only increase.

### Build 3: The modulo trap

The obvious way to turn a hash into a machine number is the remainder after dividing by the number of machines. Measure what happens when that number changes.

```python
def moved_with_modulo(keys: list[str], nodes: int) -> float:
    """Share of keys that change machine when one node is added, using hash % N."""
    return sum(h(k) % nodes != h(k) % (nodes + 1) for k in keys) / len(keys)
```

For each key, compare its machine under 4 nodes with its machine under 5. A key stays put only if both remainders happen to agree, which is rare. Each `!=` is True or False, and `sum` counts the Trues.

### Build 4: Fixed slots

The fix is a level of indirection. Hash keys into a fixed number of **slots** that never changes, and keep a small table saying which node owns each slot. Adding a node means handing it some slots. The key-to-slot mapping is untouched.

```python
def moved_with_slots(keys: list[str], nodes: int, slots: int = 1024) -> float:
    """The same, with fixed slots: the new node takes a share of slots from each old node."""
    owner = [slot % nodes for slot in range(slots)]
    new_owner = list(owner)
    seen: Counter[int] = Counter()
    for slot, node in enumerate(owner):
        seen[node] += 1
        if seen[node] % (nodes + 1) == 0:  # every (nodes+1)-th slot of each node moves
            new_owner[slot] = nodes
    return sum(owner[h(k) % slots] != new_owner[h(k) % slots] for k in keys) / len(keys)
```

`owner` deals the 1024 slots out evenly to the existing nodes. The loop then gives every fifth slot of each old node to the new one, so the new node ends up with about a fifth of everything, taken evenly from all. A key moves only if its slot moved.

### Build 5: Compare

```python
keys = [f"user:{i}" for i in range(10_000)]
print(f"add a 5th node, hash % N:    {moved_with_modulo(keys, 4):.0%} of keys move")
print(f"add a 5th node, fixed slots: {moved_with_slots(keys, 4):.0%} of keys move")
```

About 80% of keys move with modulo and about 20% with slots. 20% is the least you can move when a fifth node takes its fair share.

### Check it

- Range on timestamps: all 1440 keys in one partition. Hash: each partition near 360.
- `moved_with_modulo(keys, 4)` should be close to 0.8 and `moved_with_slots(keys, 4)` close to 0.2.
- Every key that moves under slots must move *to* the new node, never between old ones. Add a check for that.
- Break it on purpose: use Python's `hash()` in place of `h`, print the partition of `"user:1"`, and run the program twice. The answers differ between runs unless you set the `PYTHONHASHSEED` environment variable.

### Take it further

1. Build a range-partitioned store that splits itself: when a partition holds more than 100 keys, cut it at its median key. Feed it timestamps and watch only the last partition ever split.
2. Add a hot key: make 30% of requests use one key. No partitioning scheme spreads a single key, so add a random two-digit suffix on write and read from all hundred variants.
3. Build the routing table as a real component: a `Router` class that maps slot to node and carries a version number. Give a client a stale copy and have nodes answer "not mine, try node X", as Redis Cluster does with its `MOVED` reply.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
range:        partition = the range whose bounds contain key
hash mod N:   partition = hash(key) % N               (N = number of machines)
fixed slots:  slot = hash(key) % 1024                 (never changes)
              partition = owner[slot]                 (a small table that does)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
from collections import Counter


def h(key: str) -> int:
    return int(hashlib.md5(key.encode()).hexdigest(), 16)


def moved_with_modulo(keys: list[str], nodes: int) -> float:
    """Share of keys that change machine when one node is added, using hash % N."""
    return sum(h(k) % nodes != h(k) % (nodes + 1) for k in keys) / len(keys)


def moved_with_slots(keys: list[str], nodes: int, slots: int = 1024) -> float:
    """The same, with fixed slots: the new node takes a share of slots from each old node."""
    owner = [slot % nodes for slot in range(slots)]
    new_owner = list(owner)
    seen: Counter[int] = Counter()
    for slot, node in enumerate(owner):
        seen[node] += 1
        if seen[node] % (nodes + 1) == 0:  # every (nodes+1)-th slot of each node moves
            new_owner[slot] = nodes
    return sum(owner[h(k) % slots] != new_owner[h(k) % slots] for k in keys) / len(keys)


def spread(counts: Counter[int], partitions: int) -> list[int]:
    return [counts[p] for p in range(partitions)]


if __name__ == "__main__":
    # One day of events, keyed by timestamp, in a store with one range per quarter.
    stamps = [f"2026-12-21T{hour:02}:{minute:02}" for hour in range(24) for minute in range(60)]
    by_range = Counter((int(s[5:7]) - 1) // 3 for s in stamps)
    by_hash = Counter(h(s) % 4 for s in stamps)
    print("timestamp keys by range:", spread(by_range, 4))
    print("timestamp keys by hash: ", spread(by_hash, 4))

    keys = [f"user:{i}" for i in range(10_000)]
    print(f"add a 5th node, hash % N:    {moved_with_modulo(keys, 4):.0%} of keys move")
    print(f"add a 5th node, fixed slots: {moved_with_slots(keys, 4):.0%} of keys move")
```

</div>
</div>

Output:

```text
timestamp keys by range: [0, 0, 0, 1440]
timestamp keys by hash:  [358, 352, 374, 356]
add a 5th node, hash % N:    80% of keys move
add a 5th node, fixed slots: 20% of keys move
```

A fifth node should take a fifth of the data. Fixed slots move about that much. Modulo moves four times as much.

## Where it shows up

- **Redis Cluster** uses 16,384 fixed hash slots.
- **Apache Kafka** splits each topic into a fixed number of partitions and picks one by hashing the message key.
- **Cassandra** and **DynamoDB** hash the partition key. DynamoDB also splits partitions that run hot.
- **Bigtable, HBase, Spanner, CockroachDB and TiKV** partition by key range and split automatically.
- **Vitess** (for MySQL) and **Citus** (for PostgreSQL) add sharding on top of an existing single-node database.

## The paper

{% include paper.html id="chang-2006" %}

## Limits

- **A poor partition key is hard to undo.** Changing it means rewriting all the data.
- **Hot keys defeat every scheme.** Partitioning spreads many keys. It cannot spread one.
- **Rebalancing is real work.** Moving a partition copies gigabytes while the system is serving traffic. It needs throttling, or the cure hurts more than the overload.
- **Cross-partition queries are slow.** A query that asks every partition is as slow as the slowest one and uses the whole cluster for one request.
- **More partitions is not always better.** Each partition has overhead: files, memory and a replication group. Thousands of near-empty partitions waste resources.

## Check yourself

<details class="check">
<summary>An events table is range-partitioned on the event timestamp. Writes are slow and one machine is at 100% while the others are idle. Why, and what would you change?</summary>
<p>New events all have recent timestamps, so they all fall in the last range and one partition takes every write. Partition on something that spreads writes, such as a hash of the device id, or put the device id first in a compound key so that each device's events still sort by time.</p>
</details>

<details class="check">
<summary>With hash % N, going from 10 to 11 machines moves roughly what share of keys? What share would be ideal?</summary>
<p>About 10 in 11, or 91%. A key stays put only if its hash gives the same remainder for both divisors. Ideally only the new machine's fair share moves: 1 in 11, about 9%.</p>
</details>

<details class="check">
<summary>Users are partitioned by user id. The product needs "log in by email address". Why is that expensive, and what are the two usual answers?</summary>
<p>The email does not tell you which partition the user is in, so a lookup would have to ask all of them. Either accept that scatter-and-gather cost, or keep a second table from email to user id, partitioned by email, and keep it updated together with the users table.</p>
</details>

<details class="check">
<summary>A cluster uses 16,384 fixed slots on 4 machines and adds a fifth. How many slots does each machine own before and after, and how many slots move in total?</summary>
<p>Before: 4,096 each. After: about 3,277 each. Each old machine hands about 819 slots to the new one, so about 3,277 slots move, a fifth of the data, and every one of them moves to the new machine. No key's slot number changed.</p>
</details>

<details class="check">
<summary>A query must ask all 100 partitions and wait for every answer. Each partition answers within 10 ms 99% of the time and takes a second otherwise. How often does the whole query take a second?</summary>
<p>It is fast only if all 100 are fast: 0.99 to the power 100 is about 0.37. So about 63% of queries take a second. Rare slowness in each part becomes the normal case for anything that fans out, which is the strongest reason to design keys so that common operations touch one partition.</p>
</details>
