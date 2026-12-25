---
title: "The Log: Kafka and Event Streaming"
description: An append-only, replayable log as the meeting point for all the data in a company. Offsets, partitions, consumer groups, what "exactly once" means here, and where Kafka stands in 2026.
kind: concept
level: Intermediate
time: 21 min
as_of: 2026-12
prereqs:
  - /distributed-systems/scaling/partitioning/
  - /distributed-systems/foundations/retries-and-idempotency/
next:
  - /distributed-systems/scaling/batch-and-stream/
  - /distributed-systems/transactions/sagas/
papers:
  - kreps-2011
  - kreps-2013
---

## The problem

An order is placed. The orders database must be updated. So must the search index, the cache, the analytics warehouse, the fraud checker and the email service.

The first attempt is for the order service to write to all six. Then one write fails halfway and the systems disagree, with no record of which ones got the update. The second attempt is for each system to pull from each other. With six systems that is up to thirty custom pipelines.

What you want is one place where every change is recorded, once, in order, and where each system can read at its own pace.

## Building the idea

### Step 1: A log

A **log** is an append-only sequence of records. Each record gets the next number, its **offset**. Records are never changed.

```text
offset:   0        1        2        3        4
record:  order A  order B  paid A   order C  paid B   ->  new records go here
```

You have met this structure three times already: the log a [leader ships to followers](/distributed-systems/replication/leader-follower/), the [replicated log of consensus](/distributed-systems/consensus/replicated-log/), and the write-ahead log inside a database. Here it becomes a product in its own right.

### Step 2: Readers keep their own place

A **producer** appends. A **consumer** reads from some offset and remembers how far it has got. The log does not track or delete what has been read. It keeps records for a configured time, or forever.

This differs from a traditional message queue, where the broker hands each message to one worker and deletes it once acknowledged. With a log:

- Many independent consumers read the same records.
- A consumer that was down for an hour carries on where it stopped.
- A new consumer can start from the beginning and **replay** history.
- A consumer with a bug can be fixed, rewound and run again.

### Step 3: Partitions for scale

One log on one machine has a ceiling. A **topic** is therefore split into [partitions](/distributed-systems/scaling/partitioning/), each an independent log. The producer picks the partition by hashing the record's **key**.

The consequence: **order is guaranteed within a partition, not across the topic.** Choose the key so that records which must stay in order, such as all events for one order, share a key.

### Step 4: Consumer groups

A **consumer group** is a set of worker processes sharing one job. The partitions are divided among the members, each partition read by exactly one member. Add workers, and the partitions are shared out again. If one dies, the others take over its partitions. The number of partitions caps how many workers can usefully run.

### Step 5: Durability

Each partition is replicated with a [leader and followers](/distributed-systems/replication/leader-follower/). The leader tracks which followers are fully caught up, the **in-sync replicas**. A producer that asks for full acknowledgement is answered only after every in-sync replica has the record. Cluster metadata, including who leads each partition, is kept by a small [Raft](/distributed-systems/consensus/raft-in-production/) group.

### Step 6: Delivery guarantees

A consumer reads a batch, processes it and then **commits** its offset.

- Commit **after** processing: a crash between the two means the batch is processed again. **At least once.**
- Commit **before** processing: a crash means the batch is skipped. **At most once.**

At least once is the normal choice, which makes it your job to handle repeats [idempotently](/distributed-systems/foundations/retries-and-idempotency/). Kafka's "exactly once" features cover one specific case: read from Kafka, compute, write back to Kafka, with the output and the offset committed together in one transaction. The moment a consumer does something outside Kafka, such as sending an email or charging a card, you are back to at least once plus idempotency.

### Step 7: A log that is also a table

With **log compaction**, the log keeps only the latest record for each key and discards older ones. What remains is a snapshot of current state that can still be read as a stream. A log of changes and a table of current values are two views of the same data. Replay the log and you get the table. Record every change to the table and you get the log.

### Step 8: Where it stands in 2026

- **No more ZooKeeper.** Kafka 4.0, released in 2025, runs only on its own Raft-based controller.
- **Storage is moving to object stores.** Keeping every record on broker disks, replicated three ways across zones, is expensive. Newer designs write batches straight to [object storage](/distributed-systems/frontier/object-storage/) and make brokers nearly stateless. Kafka's own version of this, "diskless topics", was accepted as a proposal in March 2026.
- **The protocol outlived the implementation.** Several independent systems speak the Kafka protocol, so "Kafka" now often means the interface.

## What people get wrong

- **"A log is a queue."** A queue hands each message to one worker and forgets it. A log keeps everything and lets any number of readers move through it at their own pace. Reading does not consume.
- **"Kafka keeps my events in order."** Within one partition. Across partitions there is no order at all, so the key you produce with decides which events can be relied on to arrive in sequence.
- **"More partitions means more throughput, so use lots."** Each partition is an independent ordered log. Events you need in order must share one, and partition counts are hard to change later because the key-to-partition mapping changes with them.
- **"Exactly-once delivery."** No such thing exists across a network. What exists is at-least-once delivery plus processing that is idempotent, or whose effects commit atomically with the offset. Outside the log's own transactions, that part is your code.
- **"Committing the offset means the work is done."** It means "do not show me these again". Commit before the work is safely finished and a crash silently skips records.
- **"The log is a pipe, and the database is the truth."** It can be the other way round. If every change goes through the log first, the log is the record, and each database, index and cache is a view that can be rebuilt by replaying it.

## Try it yourself

{% include viz.html type="partitioned-log" %}

A topic with three partitions drawn as rows of cells, producers on the left and a consumer group on the right.

1. Produce records with keys `A`, `B` and `C`. Each key always lands in the same partition.
2. Watch each consumer's offset pointer advance independently.
3. Press **Crash consumer** after it has processed but before it commits. Restart it and see the records processed a second time.
4. Add a consumer to the group and watch the partitions being reassigned.
5. Press **New consumer group** and replay the topic from offset 0.

## Build it by hand

You will build a partitioned log, a consumer that tracks its position, and the crash that makes it process records twice. Then you will make the consumer safe against that. This is the core of Kafka's model in under fifty lines.

### Build 1: An append-only log with partitions

A record is an account name and an amount. The log is a list of partitions, and each partition is a list that only ever grows at the end.

```python
Record = tuple[str, int]  # (account, amount)

class Log:
    def __init__(self, partitions: int) -> None:
        self.partitions: list[list[Record]] = [[] for _ in range(partitions)]

    def produce(self, key: str, amount: int) -> None:
        p = zlib.crc32(key.encode()) % len(self.partitions)  # same key, same partition
        self.partitions[p].append((key, amount))
```

`produce` picks the partition by hashing the key, so every record for one account lands in the same partition, in the order it was produced. Order is guaranteed within a partition and nowhere else. `zlib.crc32` is used because it gives the same answer on every run, which the built-in `hash()` does not for strings.

A record's index within its partition is its **offset**. The pair (partition, offset) names one record forever.

### Build 2: A consumer with a bookmark

The log does not track who has read what. Each consumer keeps its own position per partition, the **committed offset**, and saves it somewhere durable.

```python
def consume(log: Log, committed: dict[int, int], apply: Callable[[int, int, Record], None], crash: bool = False) -> None:
    for p, records in enumerate(log.partitions):
        for offset in range(committed.get(p, 0), len(records)):
            apply(p, offset, records[offset])
        if not crash:
            committed[p] = len(records)  # save the position only after processing
```

For each partition the consumer starts from its saved position, hands each record to `apply`, and only afterwards saves the new position. The order of those two actions is the whole design decision.

Process first and save second, as here, and a crash in between means the same records are read again after a restart: **at-least-once** delivery. Save first and process second, and a crash loses them: **at-most-once**. There is no third order.

`crash=True` simulates dying after processing and before saving.

### Build 3: Fill the log

```python
log = Log(partitions=2)
for key, amount in [("alice", 10), ("bob", 5), ("alice", 7), ("carol", 1), ("bob", 2)]:
    log.produce(key, amount)
for p, records in enumerate(log.partitions):
    print(f"partition {p}: {records}")
```

Look at where each account landed. All of an account's records are in one partition, in order.

### Build 4: A consumer that is not ready for repeats

```python
naive: dict[str, int] = {}

def add(p: int, offset: int, record: Record) -> None:
    naive[record[0]] = naive.get(record[0], 0) + record[1]
```

Adding an amount to a balance is not idempotent: doing it twice gives a different result from doing it once.

### Build 5: A consumer that is

```python
safe: dict[str, int] = {}
done: set[tuple[int, int]] = set()  # stored together with the balances

def add_once(p: int, offset: int, record: Record) -> None:
    if (p, offset) not in done:
        safe[record[0]] = safe.get(record[0], 0) + record[1]
        done.add((p, offset))
```

`done` remembers which (partition, offset) pairs have been applied. A repeat is recognised and skipped. The comment matters: `done` and the balances must be stored together, in one transaction. If they could be saved separately, a crash between the two saves would bring the problem straight back.

### Build 6: Crash both and compare

```python
for name, apply, balances in [("naive", add, naive), ("idempotent", add_once, safe)]:
    committed: dict[int, int] = {}
    consume(log, committed, apply, crash=True)  # processed, then died before committing
    consume(log, committed, apply)  # restarted: reads the same records again
    print(f"{name:10} balances after a crash and restart: {dict(sorted(balances.items()))}")
```

Each consumer processes everything, dies before saving its position, restarts and reads everything again. The naive balances are doubled. The idempotent ones are right.

### Check it

- Idempotent balances: alice 17, bob 7, carol 1. Naive: exactly double.
- All records with the same key must be in one partition.
- Run `consume` a third time on either consumer. Nothing new should be processed, because the position was saved on the second run.
- Break it on purpose: move the `committed[p] = ...` line above the inner loop. Now crash in the middle of processing. Records are lost, and no error is raised anywhere.

### Take it further

1. Store less. In place of a set of every offset, keep one number per partition, the highest offset applied, next to the balances. Within a partition offsets only go up, so that is enough.
2. Add consumer groups: several consumers share the partitions, each partition assigned to exactly one. Add and remove a consumer and reassign. Show that the newcomer resumes from the committed offset.
3. Add a second consumer group that starts from offset 0 and builds a different view of the same records, such as the number of transactions per account. Nothing about the first group changes.
4. Add retention and compaction: delete records older than a limit, or keep only the latest record per key. Work out what a new consumer can and cannot rebuild after each.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
produce(key, value):
    p = hash(key) % number of partitions
    append (key, value) to partition p

consumer loop, for each partition assigned to me:
    records = read from my committed offset
    for each record:
        process it                  (must tolerate seeing it twice)
    commit the new offset
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import zlib
from collections.abc import Callable

Record = tuple[str, int]  # (account, amount)


class Log:
    def __init__(self, partitions: int) -> None:
        self.partitions: list[list[Record]] = [[] for _ in range(partitions)]

    def produce(self, key: str, amount: int) -> None:
        p = zlib.crc32(key.encode()) % len(self.partitions)  # same key, same partition
        self.partitions[p].append((key, amount))


def consume(log: Log, committed: dict[int, int], apply: Callable[[int, int, Record], None], crash: bool = False) -> None:
    for p, records in enumerate(log.partitions):
        for offset in range(committed.get(p, 0), len(records)):
            apply(p, offset, records[offset])
        if not crash:
            committed[p] = len(records)  # save the position only after processing


if __name__ == "__main__":
    log = Log(partitions=2)
    for key, amount in [("alice", 10), ("bob", 5), ("alice", 7), ("carol", 1), ("bob", 2)]:
        log.produce(key, amount)
    for p, records in enumerate(log.partitions):
        print(f"partition {p}: {records}")

    naive: dict[str, int] = {}

    def add(p: int, offset: int, record: Record) -> None:
        naive[record[0]] = naive.get(record[0], 0) + record[1]

    safe: dict[str, int] = {}
    done: set[tuple[int, int]] = set()  # stored together with the balances

    def add_once(p: int, offset: int, record: Record) -> None:
        if (p, offset) not in done:
            safe[record[0]] = safe.get(record[0], 0) + record[1]
            done.add((p, offset))

    for name, apply, balances in [("naive", add, naive), ("idempotent", add_once, safe)]:
        committed: dict[int, int] = {}
        consume(log, committed, apply, crash=True)  # processed, then died before committing
        consume(log, committed, apply)  # restarted: reads the same records again
        print(f"{name:10} balances after a crash and restart: {dict(sorted(balances.items()))}")
```

</div>
</div>

Output:

```text
partition 0: [('bob', 5), ('bob', 2)]
partition 1: [('alice', 10), ('alice', 7), ('carol', 1)]
naive      balances after a crash and restart: {'alice': 34, 'bob': 14, 'carol': 2}
idempotent balances after a crash and restart: {'alice': 17, 'bob': 7, 'carol': 1}
```

Each account's records sit in one partition, in the order they were produced. After the crash, the naive consumer has counted everything twice. The idempotent one, which remembers the offsets it has applied, is correct.

## Where it shows up

- **Change data capture.** Tools such as Debezium read a database's replication log and publish every row change to Kafka, feeding caches, search indexes and warehouses without touching application code.
- **Event-driven services.** Services publish facts ("order placed") and others react. See [sagas](/distributed-systems/transactions/sagas/).
- **Stream processing.** Engines such as Flink compute over the log continuously. See [batch and stream](/distributed-systems/scaling/batch-and-stream/).
- **Alternatives with the same model.** Redpanda, Apache Pulsar, Amazon Kinesis and Google Pub/Sub Lite all offer partitioned, replayable logs.

## The papers

{% include paper.html id="kreps-2011" %}

{% include paper.html id="kreps-2013" %}

## Limits

- **No order across partitions.** If two related events have different keys, consumers may see them in either order.
- **One bad record can block a partition.** A consumer that crashes on record 42 crashes again after every restart. You need a plan: skip, or park it in a separate "dead letter" topic.
- **Consumer lag.** A slow consumer falls behind. If it falls behind further than the retention period, it loses data.
- **Rebalances pause work.** When group membership changes, partitions are reassigned and consumption stops briefly.
- **Partition count is hard to change.** Adding partitions changes which partition a key maps to, which breaks per-key ordering for existing data.
- **Not a database.** You cannot query a log by anything but offset. Build a table from it when you need lookups.

## Check yourself

<details class="check">
<summary>Events for the same order sometimes arrive out of order at a consumer. The topic has 12 partitions and records are produced with no key. What is wrong and how do you fix it?</summary>
<p>Without a key, records are spread across partitions, and order is only kept within one partition. Produce with the order id as the key so that all events for one order go to the same partition.</p>
</details>

<details class="check">
<summary>A consumer processes a batch, sends emails for it, and crashes before committing its offset. What happens on restart, and what would prevent duplicate emails?</summary>
<p>It reads the same batch again and sends the emails a second time. To prevent that, make the send idempotent: record which (partition, offset) or which message ids have been handled, in the same place as the effect, and skip those on replay.</p>
</details>

<details class="check">
<summary>A topic has 6 partitions and a consumer group has 8 members. How many members do useful work?</summary>
<p>Six. Each partition is read by exactly one member of the group, so two members have nothing assigned. They only help as standbys.</p>
</details>

<details class="check">
<summary>How does a log make it possible to add a brand-new search index to a system that has been running for a year?</summary>
<p>The new indexer starts a new consumer group at offset 0 and replays the retained history to build its index, then keeps reading to stay current. No other system has to change or even know.</p>
</details>

<details class="check">
<summary>A consumer falls behind: records arrive at 5,000 a second and it processes 4,000 a second. The topic keeps records for 7 days. What happens, and when does it become a correctness problem?</summary>
<p>Its lag grows by 1,000 records a second, about 86 million a day. Nothing breaks at first, since the log simply holds the backlog, which is one of its strengths. After seven days the oldest unread records start being deleted before the consumer reaches them, and from then on data is silently skipped. Lag has to be monitored, and the fix is more partitions and workers or faster processing.</p>
</details>

<details class="check">
<summary>A compacted topic holds user profiles keyed by user id. A user changes their email three times and then deletes their account. What does a new consumer starting from the beginning eventually see for that user?</summary>
<p>After compaction, only the latest record for the key: the deletion marker, and later nothing at all once the marker itself is cleaned up. The three earlier emails are gone. A compacted log answers "what is the current state?" and gives up "what happened along the way?".</p>
</details>
