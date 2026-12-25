---
title: "The Log: Kafka and Event Streaming"
description: An append-only, replayable log as the meeting point for all the data in a company. Offsets, partitions, consumer groups, what "exactly once" means here, and where Kafka stands in 2026.
kind: concept
level: Intermediate
time: 85 min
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

You have met this structure before: the log a [leader ships to followers](/distributed-systems/replication/leader-follower/), and the [replicated log of consensus](/distributed-systems/consensus/replicated-log/). Every database has one inside, too. It writes each change into a file before it touches its tables, so that it can finish or undo the work after a crash. Here it becomes a product in its own right.

### Step 2: Readers keep their own place

A **producer** appends. A **consumer** reads from some offset and remembers how far it has got. The log does not track or delete what has been read. It keeps records for a configured time, or forever.

With a log:

- Many independent consumers read the same records.
- A consumer that was down for an hour carries on where it stopped.
- A new consumer can start from the beginning and **replay** history.
- A consumer with a bug can be fixed, rewound and run again.

A [work queue](/distributed-systems/scaling/work-queues/) looks similar from outside and is something else. There, each message is a *job*. It is handed to one worker and deleted when the work is done. Which of the two do you need?

| Your situation | Take |
| --- | --- |
| Something has *happened*, and several parties want to know. Some of them want to read it again later. The order of the events for one customer matters | a log |
| Something is *to be done*, once, by somebody. Some jobs take a second and some take ten minutes. Their order does not matter, and one bad job must not hold up the others | a work queue |

The border has become less sharp. Since version 4.2, Kafka can also hand out single records of a topic to a group of workers and wait for an answer to each of them, like a queue.

### Step 3: Partitions for scale

One log on one machine has a ceiling. A **topic** is therefore split into [partitions](/distributed-systems/scaling/partitioning/), each an independent log. The producer picks the partition by hashing the record's **key**.

The consequence: **order is guaranteed within a partition, not across the topic.** Choose the key so that records which must stay in order, such as all events for one order, share a key.

### Step 4: Consumer groups

A **consumer group** is a set of worker processes sharing one job. The partitions are divided among the members, each partition read by exactly one member. Add workers, and the partitions are shared out again. If one dies, the others take over its partitions. The number of partitions caps how many workers can usefully run. That is the price for the order: two workers on one partition could overtake each other.

### Step 5: Durability

Each partition is replicated with a [leader and followers](/distributed-systems/replication/leader-follower/). The leader tracks which followers are fully caught up, the **in-sync replicas**. A producer that asks for full acknowledgement is answered only after every in-sync replica has the record. Cluster metadata, including who leads each partition, is kept by a small [Raft](/distributed-systems/consensus/raft-in-production/) group.

### Step 6: Delivery guarantees

A consumer reads a batch, processes it and then **commits** its offset.

- Commit **after** processing: a crash between the two means the batch is processed again. **At least once.**
- Commit **before** processing: a crash means the batch is skipped. **At most once.**

At least once is the normal choice, which makes it your job to handle repeats [idempotently](/distributed-systems/foundations/retries-and-idempotency/). Kafka's "exactly once" features cover one specific case: read from Kafka, compute, write back to Kafka, with the output and the offset committed together in one transaction. The moment a consumer does something outside Kafka, such as sending an email or charging a card, you are back to at least once plus idempotency.

### Step 7: How does a change get into the log?

One question is still open, and it is the one we began with. The order service saves the order in its own database. Then it writes the record to the log. That is again *two writes in two places*, and the service can crash between them. Then there is an order that nobody else ever hears of. The other way round is no better: the log says "ordered", and the order does not exist.

There are two good answers. In both, the program writes to *one* place, and the log gets its record from there.

- **The outbox.** In the same transaction as the order, write a second row into a table of the same database: "to be announced: order 17". Either both rows exist or none. A small separate process reads this table and passes the rows on to the log, again and again until the log has confirmed them.
- **Change data capture.** The database already has a log of its own, the one that it [sends to its followers](/distributed-systems/replication/leader-follower/). A tool such as Debezium behaves like a follower, reads all changes and writes them to Kafka. The program does not have to know about it.

The section "At work" builds the first one, and the page about [sagas](/distributed-systems/transactions/sagas/) puts it to use.

### Step 8: A log that is also a table

A log of changes and a table of current values are two views of the same data. Replay the log and you get the table. Record every change to the table and you get the log.

A log grows for ever. With **log compaction** it keeps only the latest record for each key and discards older ones. What remains is a snapshot of the current state that can still be read as a stream. This works only if each record holds the **whole new value**: "alice has 17 now". If the records are changes, "alice gets 7 more", you must not throw away the older ones. So decide early what a record should say.

### Step 9: Where it stands in 2026

If your team runs Kafka, these are the names of the ideas from this page.

| The idea | In Kafka |
| --- | --- |
| Save the position *after* the work (Step 6) | `enable.auto.commit=false` in the consumer, and a commit of your own when a batch is done. If you leave it on, the position is saved by the clock, whether the work is done or not |
| A confirmed record is on several machines (Step 5) | `acks=all` in the producer, and `min.insync.replicas=2` for the topic. With 1, the leader alone is "all" |
| A producer that tries again doesn't write twice | `enable.idempotence=true`. The producer numbers its records, and the broker drops a repeat |
| All events of one customer stay in order (Step 3) | give each record a key |

- **No more ZooKeeper.** Kafka 4.0, released in 2025, runs only on its own Raft-based controller.
- **Storage is moving to object stores.** Keeping every record on broker disks, replicated three ways across zones, is expensive. Newer designs write batches straight to [object storage](/distributed-systems/frontier/object-storage/) and make brokers nearly stateless. Kafka's own version of this, "diskless topics", was accepted as a proposal in March 2026.
- **The protocol outlived the implementation.** Several independent systems speak the Kafka protocol, so "Kafka" now often means the interface.

## What people get wrong

- **"A log is a queue."** A queue hands each message to one worker and forgets it. A log keeps everything and lets any number of readers move through it at their own pace. Reading does not consume.
- **"First save it, then write it to Kafka."** Those are two writes, and one day only the first of them happens. Write to one place, and let the log get its records from there.
- **"Kafka keeps my events in order."** Within one partition. Across partitions there is no order at all, so the key you produce with decides which events can be relied on to arrive in sequence.
- **"We can add partitions when we need them."** Then `hash(key) % partitions` changes, and the new events of a customer land in another partition than the old ones. The order is lost at this point. So take enough from the beginning: as many as you will ever want workers, times two. But not thousands, because each partition costs files, memory and an election when a broker dies. (A *broker* is one of the servers on which Kafka keeps the partitions.) And if you have too few already? Then change the number in a way that keeps the order. Stop the writers for a moment. Let the readers work through everything that lies in the old partitions. Only then start writers and readers with the new number. Now no key has an old event waiting behind a new one. If the writers can't stop, let them write into a *new* topic with the new number, and let the readers finish the old topic before they begin with the new one.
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

You will build a partitioned log and a consumer that tracks its position. Then the consumer dies in the middle of its work, and you compare three ways of coping with that. This is the core of Kafka's model in about fifty lines.

### Build 1: An append-only log with partitions

A record is an account name and an amount. The log is a list of partitions, and each partition is a list that only ever grows at the end.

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
```

`produce` picks the partition by hashing the key, so every record for one account lands in the same partition, in the order it was produced. Order is guaranteed within a partition and nowhere else. `zlib.crc32` is used because it gives the same answer on every run, which the built-in `hash()` does not for strings.

A record's index within its partition is its **offset**. The pair (partition, offset) names one record forever.

```python
log = Log(partitions=2)
for key, amount in [("alice", 10), ("bob", 5), ("alice", 7), ("carol", 1), ("bob", 2)]:
    log.produce(key, amount)
for p, records in enumerate(log.partitions):
    print(f"partition {p}: {records}")
```

Look at where each account landed. All of an account's records are in one partition, in order.

### Build 2: A consumer with a bookmark

The log does not track who has read what. Each consumer keeps its own position per partition, the **committed offset**, and saves it somewhere durable. (In Kafka that is another small topic. In your own program it can be a table.)

```python
def consume(
    log: Log,
    committed: dict[int, int],
    apply: Callable[[int, int, Record], None],
    save_first: bool = False,
    crash_at: tuple[int, int] | None = None,
) -> None:
    for p, records in enumerate(log.partitions):
        start = committed.get(p, 0)
        if save_first:
            committed[p] = len(records)
        for offset in range(start, len(records)):
            if (p, offset) == crash_at:
                return  # the process dies here
            apply(p, offset, records[offset])
        if not save_first:
            committed[p] = len(records)
```

For each partition the consumer starts from its saved position and hands each record to `apply`. When should it save the new position? There are two moments, before the work and after it, and there is no third.

- *Process first, save afterwards.* If the consumer dies in between, the same records are read again after the restart: **at-least-once** delivery.
- *Save first, process afterwards.* If it dies in between, the rest of these records is never read: **at-most-once** delivery.

With `crash_at` you can let the consumer die in front of any record.

### Build 3: A consumer that is not ready for repeats

```python
class Naive:
    def __init__(self) -> None:
        self.balances: dict[str, int] = {}

    def apply(self, p: int, offset: int, record: Record) -> None:
        account, amount = record
        self.balances[account] = self.balances.get(account, 0) + amount
```

Adding an amount to a balance is not idempotent: doing it twice gives a different result from doing it once.

### Build 4: A consumer that is

```python
class Careful(Naive):
    def __init__(self) -> None:
        super().__init__()
        self.done: set[tuple[int, int]] = set()  # stored together with the balances

    def apply(self, p: int, offset: int, record: Record) -> None:
        if (p, offset) not in self.done:
            super().apply(p, offset, record)
            self.done.add((p, offset))
```

`done` remembers which (partition, offset) pairs have been applied. A repeat is recognised and skipped. The comment matters: `done` and the balances must be stored together, in one transaction. If they could be saved separately, a crash between the two saves would bring the problem straight back.

### Build 5: Let it die in the middle

Partition 1 holds two records for Alice and one for Carol. The consumer has handled the first of them, and dies. Then it starts again.

```python
print("the consumer dies in the middle of partition 1 and starts again")
for name, consumer, save_first in [
    ("save first            ", Naive(), True),
    ("process first         ", Naive(), False),
    ("process first, careful", Careful(), False),
]:
    committed: dict[int, int] = {}
    consume(log, committed, consumer.apply, save_first, crash_at=(1, 1))
    consume(log, committed, consumer.apply, save_first)
    print(f"{name} {dict(sorted(consumer.balances.items()))}")
```

The right answer is Alice 17, Bob 7, Carol 1. Only the third line has it.

- *Save first:* Alice's 7 and Carol's 1 are gone. The bookmark said that they were done. No error is raised anywhere.
- *Process first:* Alice's first 10 were counted twice.
- *Process first and be careful:* the repeat came as well, and did no harm.

### Check it

- All records with the same key must be in one partition.
- Run `consume` a third time on any consumer. Nothing new should be processed, because the position was saved on the second run.
- Let the crash happen at every possible place, one after the other. The careful consumer must always end with 17, 7 and 1.
- Break it on purpose: let `Careful` note the offset *before* it changes the balance, and raise an error between the two lines, once. The record is lost, although the bookmark was right. The two belong into one transaction.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Store less.** In place of a set of every offset, keep one number per partition: the highest offset applied. Why is that enough? Let the consumer die at every possible place. (Always 17, 7 and 1)
2. **A group.** Several consumers share the partitions, each partition assigned to exactly one. The bookmarks belong to the group. Let a third member join two others. Where does it begin? Then let a member die after its work and before it has saved its place. (The newcomer goes on where the group stopped. Five records are handled twice, and all balances are right)
3. **Another view.** Add a second group that starts from offset 0 and counts the payments of each account. Nothing about the first group changes. (Alice 2, Bob 2, Carol 1)
4. **Cleaning up.** Keep only the last three records. Then, in a fresh copy, keep only the latest record for each key. Which balances can a new consumer still build? What would you have to write into a record so that it can? (Neither is right as long as the records are changes)
5. **The number that came too late.** Orders are written by transactions that overlap. Each gets its number at the start, and can be seen only after its commit. A reader always reads everything above its bookmark. How many of 20 events does it miss? Find a rule by which it misses none. (About five. Afterwards 0)

<details class="check" markdown="1">
<summary>Solution 1: one number is enough</summary>

```python
# Goes below the program from "In code".
class Short(Naive):
    def __init__(self) -> None:
        super().__init__()
        self.highest: dict[int, int] = {}  # partition -> last offset applied

    def apply(self, p: int, offset: int, record: Record) -> None:
        if offset > self.highest.get(p, -1):
            super().apply(p, offset, record)
            self.highest[p] = offset


if __name__ == "__main__":
    log = Log(partitions=2)
    for key, amount in [("alice", 10), ("bob", 5), ("alice", 7), ("carol", 1), ("bob", 2)]:
        log.produce(key, amount)
    places = [(p, o) for p in range(2) for o in range(len(log.partitions[p]))]
    for place in places:  # let it die everywhere
        consumer, committed = Short(), {}
        consume(log, committed, consumer.apply, crash_at=place)
        consume(log, committed, consumer.apply)
        print(place, dict(sorted(consumer.balances.items())), consumer.highest)
```

```text
(0, 0) {'alice': 17, 'bob': 7, 'carol': 1} {0: 1, 1: 2}
(0, 1) {'alice': 17, 'bob': 7, 'carol': 1} {0: 1, 1: 2}
(1, 0) {'alice': 17, 'bob': 7, 'carol': 1} {0: 1, 1: 2}
(1, 1) {'alice': 17, 'bob': 7, 'carol': 1} {0: 1, 1: 2}
(1, 2) {'alice': 17, 'bob': 7, 'carol': 1} {0: 1, 1: 2}
```

This works because one reader takes the records of a partition in order. If two threads shared a partition, number 5 could be done before number 4, and "highest is 5" would swallow number 4.

</details>

<details class="check" markdown="1">
<summary>Solution 2: a group of consumers</summary>

```python
# Goes below the program from "In code".
import random


class Group:
    """Shares the partitions among its members. The bookmarks belong to the
    group, not to a member."""

    def __init__(self, log: Log) -> None:
        self.log, self.committed, self.work = log, {}, Careful()
        self.members: list[str] = []
        self.handled: list[tuple[str, int, int]] = []

    def partitions_of(self, member: str) -> list[int]:
        every, mine = len(self.members), self.members.index(member)
        return list(range(mine, len(self.log.partitions), every))

    def poll(self, member: str, dies: bool = False) -> None:
        for p in self.partitions_of(member):
            start = self.committed.get(p, 0)
            batch = self.log.partitions[p][start : start + 5]
            for offset, record in enumerate(batch, start):
                self.work.apply(p, offset, record)
                self.handled.append((member, p, offset))
            if dies:
                self.members.remove(member)
                return
            self.committed[p] = start + len(batch)


if __name__ == "__main__":
    rng, log, right = random.Random(1), Log(partitions=6), {}
    for _ in range(300):
        account, amount = f"account{rng.randrange(40)}", rng.randrange(1, 10)
        log.produce(account, amount)
        right[account] = right.get(account, 0) + amount
    group = Group(log)
    group.members = ["m1", "m2"]
    for member in ("m1", "m2"):
        group.poll(member)
    group.members.append("m3")
    print("m3 joins and gets partitions", group.partitions_of("m3"))
    group.poll("m3")
    first = next(o for m, p, o in group.handled if m == "m3")
    print("it begins at offset", first)
    group.poll("m1", dies=True)
    print("m1 dies. Now m2 has", group.partitions_of("m2"))
    for _ in range(40):
        for member in group.members:
            group.poll(member)
    twice = len(group.handled) - len({(p, o) for _, p, o in group.handled})
    print("records handled twice:", twice)
    print("all balances right:   ", group.work.balances == right)
```

```text
m3 joins and gets partitions [2, 5]
it begins at offset 5
m1 dies. Now m2 has [0, 2, 4]
records handled twice: 5
all balances right:    True
```

The newcomer goes on exactly where the group had stopped, because the bookmark belongs to the group. The member that died had handled five records and not saved its place, so somebody else handled them again. Without `Careful`, five amounts would be wrong now.

</details>

<details class="check" markdown="1">
<summary>Solution 3: another view of the same records</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    log = Log(partitions=2)
    for key, amount in [("alice", 10), ("bob", 5), ("alice", 7), ("carol", 1), ("bob", 2)]:
        log.produce(key, amount)
    balances, first_group = Naive(), {}
    consume(log, first_group, balances.apply)

    count: dict[str, int] = {}

    def count_them(p: int, offset: int, record: Record) -> None:
        count[record[0]] = count.get(record[0], 0) + 1

    second_group: dict[int, int] = {}  # a bookmark of its own, from the start
    consume(log, second_group, count_them)
    print("balances:", balances.balances)
    print("payments:", count)
```

```text
balances: {'bob': 7, 'alice': 17, 'carol': 1}
payments: {'bob': 2, 'alice': 2, 'carol': 1}
```

</details>

<details class="check" markdown="1">
<summary>Solution 4: what is left after a clean-up</summary>

```python
# Goes below the program from "In code".
def compact(records: list[Record]) -> list[Record]:
    last = {key: i for i, (key, _) in enumerate(records)}
    return [record for i, record in enumerate(records) if last[record[0]] == i]


def total(records: list[Record]) -> dict[str, int]:
    result: dict[str, int] = {}
    for key, amount in records:
        result[key] = result.get(key, 0) + amount
    return result


if __name__ == "__main__":
    names = ["alice", "bob", "alice", "carol", "bob"]
    changes = list(zip(names, [10, 5, 7, 1, 2]))
    so_far: dict[str, int] = {}
    values = []  # the same story, but each record says the whole new balance
    for key, amount in changes:
        so_far[key] = so_far.get(key, 0) + amount
        values.append((key, so_far[key]))

    print("right:                     ", total(changes))
    print("changes, the last 3 kept:  ", total(changes[-3:]))
    print("changes, compacted:        ", total(compact(changes)))
    print("whole values, compacted:   ", dict(compact(values)))
```

```text
right:                      {'alice': 17, 'bob': 7, 'carol': 1}
changes, the last 3 kept:   {'alice': 7, 'carol': 1, 'bob': 2}
changes, compacted:         {'alice': 7, 'carol': 1, 'bob': 2}
whole values, compacted:    {'alice': 17, 'carol': 1, 'bob': 7}
```

Only the last line is right. If you let old records expire, a new reader can never again build the right balances from changes. If each record says the whole value, the latest one for each key is enough.

</details>

<details class="check" markdown="1">
<summary>Solution 5: number 8 is visible before number 7</summary>

```python
# Goes below the program from "In code".
import random


def run(seed: int, careful: bool) -> int:
    """20 orders by overlapping transactions. How many events are missed?"""
    rng = random.Random(seed)
    running: dict[int, int] = {}  # number -> time at which it is committed
    visible: set[int] = set()
    read, bookmark, number = set(), 0, 0
    for now in range(200):
        if number < 20 and rng.random() < 0.3:
            number += 1  # the number is given out at the start...
            running[number] = now + rng.randint(1, 10)
        for n in [n for n, end in running.items() if end <= now]:
            visible.add(n)  # ...and can be seen after the commit
            del running[n]
        limit = min(running, default=10**9) if careful else 10**9
        new = {n for n in visible if bookmark < n < limit}
        read |= new
        bookmark = max(new, default=bookmark)
    return number - len(read)


if __name__ == "__main__":
    for careful in (False, True):
        missed = sum(run(seed, careful) for seed in range(1000))
        name = "up to the oldest one running" if careful else "all that I can see"
        print(f"read {name}: {missed} of 20000 missed")
```

```text
read all that I can see: 5132 of 20000 missed
read up to the oldest one running: 0 of 20000 missed
```

A quarter of all events are missed, and there is no error message. In a test with one user at a time, you would never notice. The careful reader stops in front of the oldest transaction that is still running.

How do you do that in PostgreSQL? There are two good ways.

**One reader: a mark in place of a bookmark.** Give the table a column `sent`. Then no number has to be compared, and an event that appears late is simply one that is not marked yet.

```sql
UPDATE events SET sent = true
WHERE number IN (SELECT number FROM events WHERE NOT sent ORDER BY number LIMIT 100)
RETURNING number, data;
```

Mind where the `COMMIT` stands. Run this statement in a transaction, send the events, wait until the log has confirmed them, and commit only then. If you commit first and the program dies before it has sent anything, the events are marked and never sent. That is "save first" from Build 2. With "send, then commit", a crash sends some events a second time, so whoever receives them must be able to live with a repeat.

**Several readers: a bookmark with two parts.** The row also stores which transaction wrote it. A reader stops in front of the oldest one that is still running, and its bookmark is the pair of transaction and number.

```sql
ALTER TABLE events ADD COLUMN tx xid8 NOT NULL DEFAULT pg_current_xact_id();

SELECT tx, number, data FROM events
WHERE (tx, number) > (:last_tx, :last_number)              -- the bookmark
  AND tx < pg_snapshot_xmin(pg_current_snapshot())         -- older than all that still run
ORDER BY tx, number;
```

Why the pair? It is tempting to add only the second condition, and to keep the plain number as bookmark. But a transaction can begin early and take its number late. Then its event has an *old* transaction and a *high* number, and the bookmark jumps over the lower number of a younger one. We let eight programs write 3,978 events into a real PostgreSQL 16 at the same time, and four readers read along:

```text
the number alone                             1,753 events missed
the number, and stop at the oldest running   1,610 events missed
the pair, and stop at the oldest running         0 events missed
a mark in place of a bookmark                    0 events missed
```

The price of the pair: one transaction that stays open for an hour stops all readers for an hour.

Tools for change data capture do not have this problem at all, because they read the database's own log, and that is in the order of the commits.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
produce(key, value):
    p = hash(key) % number of partitions
    append (key, value) to partition p

change something and announce it:
    in ONE transaction: write the change, write a row "to be announced"
    a separate process passes those rows on, until the log confirms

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


def consume(
    log: Log,
    committed: dict[int, int],
    apply: Callable[[int, int, Record], None],
    save_first: bool = False,
    crash_at: tuple[int, int] | None = None,
) -> None:
    for p, records in enumerate(log.partitions):
        start = committed.get(p, 0)
        if save_first:
            committed[p] = len(records)
        for offset in range(start, len(records)):
            if (p, offset) == crash_at:
                return  # the process dies here
            apply(p, offset, records[offset])
        if not save_first:
            committed[p] = len(records)


class Naive:
    def __init__(self) -> None:
        self.balances: dict[str, int] = {}

    def apply(self, p: int, offset: int, record: Record) -> None:
        account, amount = record
        self.balances[account] = self.balances.get(account, 0) + amount


class Careful(Naive):
    def __init__(self) -> None:
        super().__init__()
        self.done: set[tuple[int, int]] = set()  # stored together with the balances

    def apply(self, p: int, offset: int, record: Record) -> None:
        if (p, offset) not in self.done:
            super().apply(p, offset, record)
            self.done.add((p, offset))


if __name__ == "__main__":
    log = Log(partitions=2)
    for key, amount in [("alice", 10), ("bob", 5), ("alice", 7), ("carol", 1), ("bob", 2)]:
        log.produce(key, amount)
    for p, records in enumerate(log.partitions):
        print(f"partition {p}: {records}")

    print("the consumer dies in the middle of partition 1 and starts again")
    for name, consumer, save_first in [
        ("save first            ", Naive(), True),
        ("process first         ", Naive(), False),
        ("process first, careful", Careful(), False),
    ]:
        committed: dict[int, int] = {}
        consume(log, committed, consumer.apply, save_first, crash_at=(1, 1))
        consume(log, committed, consumer.apply, save_first)
        print(f"{name} {dict(sorted(consumer.balances.items()))}")
```

</div>
</div>

Output:

```text
partition 0: [('bob', 5), ('bob', 2)]
partition 1: [('alice', 10), ('alice', 7), ('carol', 1)]
the consumer dies in the middle of partition 1 and starts again
save first             {'alice': 10, 'bob': 7}
process first          {'alice': 27, 'bob': 7, 'carol': 1}
process first, careful {'alice': 17, 'bob': 7, 'carol': 1}
```

## At work: a log in your own database

You do not need Kafka to use this idea. If there is one database and a moderate number of events, a *table* is a log: a row per event, a number that goes up, and rows that nobody changes. It even has an advantage. The event can be written in the same transaction as the order. This is the outbox from Step 7.

Three readers follow. One keeps a sum for each customer, in the same database. One sends mails, and that happens somewhere else. The third one joins later and starts from the beginning. In the middle of it all, a reader dies.

```python
import json
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
    CREATE TABLE orders (id INTEGER PRIMARY KEY, customer, cents);
    CREATE TABLE events (number INTEGER PRIMARY KEY, kind, data);
    CREATE TABLE bookmarks (reader PRIMARY KEY, upto);
    CREATE TABLE sums (customer PRIMARY KEY, cents);
""")
mails: list[tuple[int, str]] = []  # what the mail service has received


def place_order(customer: str, cents: int) -> None:
    with db:  # one transaction: the order AND its event, or nothing
        row = db.execute("INSERT INTO orders VALUES (NULL, ?, ?)", (customer, cents))
        data = {"order": row.lastrowid, "customer": customer, "cents": cents}
        event = ("ordered", json.dumps(data))
        db.execute("INSERT INTO events VALUES (NULL, ?, ?)", event)


def read(reader: str, handle, dies_after: int | None = None) -> None:
    """Handle all new events. The bookmark is saved with the effect."""
    try:
        with db:  # one transaction again
            found = db.execute("SELECT upto FROM bookmarks WHERE reader = ?", (reader,))
            upto = (found.fetchone() or (0,))[0]
            question = "SELECT number, data FROM events WHERE number > ? ORDER BY number"
            for count, (number, data) in enumerate(db.execute(question, (upto,)).fetchall()):
                if count == dies_after:
                    raise RuntimeError
                handle(number, json.loads(data))
                upto = number
            db.execute("INSERT OR REPLACE INTO bookmarks VALUES (?, ?)", (reader, upto))
    except RuntimeError:
        print(f"   {reader} died after {dies_after} events")


def add_up(number: int, event: dict) -> None:
    db.execute("INSERT OR IGNORE INTO sums VALUES (?, 0)", (event["customer"],))
    change = "UPDATE sums SET cents = cents + ? WHERE customer = ?"
    db.execute(change, (event["cents"], event["customer"]))


def send_mail(number: int, event: dict) -> None:
    mails.append((number, event["customer"]))  # outside of our database


if __name__ == "__main__":
    for customer, cents in [("ann", 500), ("bob", 200), ("ann", 300), ("cid", 100)]:
        place_order(customer, cents)
    read("sums", add_up, dies_after=2)
    read("sums", add_up)
    print("sums: ", db.execute("SELECT * FROM sums").fetchall())
    read("mails", send_mail, dies_after=2)
    read("mails", send_mail)
    print("mails:", mails)

    seen: list[int] = []
    read("statistics", lambda number, event: seen.append(event["cents"]))
    print("a new reader has seen", len(seen), "orders, average", sum(seen) / len(seen))
```

```text
   sums died after 2 events
sums:  [('ann', 800), ('bob', 200), ('cid', 100)]
   mails died after 2 events
mails: [(1, 'ann'), (2, 'bob'), (1, 'ann'), (2, 'bob'), (3, 'ann'), (4, 'cid')]
a new reader has seen 4 orders, average 275.0
```

The sums are right, although the reader died in the middle. The crash took back the half-finished sums *and* left the bookmark where it was, because both were in one transaction. This is the strongest guarantee you can get, and it comes for free when the effect lives in the same database.

The first two mails went out twice. No transaction reaches into the mail service. The best you can do is to pass the number of the event on as a [key](/distributed-systems/foundations/retries-and-idempotency/), so that the other side recognises the second one.

**One trap, before you copy this.** In SQLite, one writer waits for the other. In PostgreSQL or MySQL, two transactions run at the same time. Order 7 gets its number, then order 8 gets its number, and *8 is committed first*. A reader looks, finds 8, and moves its bookmark to 8. A moment later 7 appears, and nobody will ever read it. With many writers that happens all the time. If you have only one reader, use a column `sent` in place of the bookmark, and the trap is gone. For several readers, the solution of exercise 5 has the SQL.

**And when do you need Kafka?** When several services with databases of their own want the events. When reading them would slow down your database. When there are tens of thousands a second. Then a small process passes the rows of the table on to Kafka, and your program stays as it is.

### Practice: a table, a queue, or Kafka?

{% include drill.html id="ds-log-kafka" %}

{% include drill.html id="ds-log-key" %}

## Pitfalls at work

The steps above have a reader that saves its place and finds it again. This section is about the two times when that doesn't hold: the place is gone, or there never was one. Each heading is a question that somebody with experience asks of any reader of a log. Ask it of your own first. Then read what it finds.

### My place is older than the oldest record that is left. Who tells me?

**It shows itself like this.** The report of a shop is 4% below the bank statement for three days in March. There is no error in any log. Somebody remembers that the reader of the payments was switched off for ten days during a move, and that the topic keeps one week.

A log deletes old records without asking who has read them. That is [what makes it simple](#step-1-a-log). The other half is that a reader can come back to a place that no longer exists, and most logs answer that politely.

```python
# This one stands alone.
class Log:
    def __init__(self) -> None:
        self.oldest = 0  # the number of the oldest record that is still kept
        self.records: list[int] = []

    def trim(self, keep: int) -> None:
        drop = max(0, len(self.records) - keep)
        self.records, self.oldest = self.records[drop:], self.oldest + drop

    def read_from(self, number: int) -> tuple[int, list[int]]:
        """Like most logs: a position that is too old is moved up, quietly."""
        start = max(number, self.oldest)
        return start, self.records[start - self.oldest :]


def catch_up(log: Log, bookmark: int, database: list[int], check: bool) -> str:
    start, records = log.read_from(bookmark)
    note = "no complaint"
    if check and start > bookmark:  # the log no longer has my place
        records = database[bookmark:start] + records  # ask who wrote them
        note = f"a hole from {bookmark} to {start - 1}, filled by the database"
    return f"{len(records)} of {len(database) - bookmark} applied, {note}"


if __name__ == "__main__":
    database = list(range(100))  # every change that was ever made
    log = Log()
    log.records = list(database)
    log.trim(keep=30)  # the log keeps a week. The reader was away for longer
    print("v1:", catch_up(log, 40, database, check=False))
    print("v2:", catch_up(log, 40, database, check=True))
```

```text
v1: 30 of 60 applied, no complaint
v2: 60 of 60 applied, a hole from 40 to 69, filled by the database
```

The first version asked for record 40 and was handed record 70. Half of what it had missed was applied, the other half never, and no line of its code could have noticed. Kafka does this by default, and by default it is worse than here: the setting `auto.offset.reset` decides, and its default `latest` jumps to the *newest* record. With `earliest` it is the oldest one that is left, as in the program. Only with `none` does the reader get an error, and then also at its very first start.

The second version compares what it asked for with what it got. Then the hole has two ends, and that is all that a repair needs.

**What to do.**

- **Compare at every start.** If the saved place is below the oldest record that is left, stop or raise an alarm. Don't go on quietly.
- **Fill the hole from whoever wrote the records.** That is the database, for exactly the range of the hole. It has the values of today and not every step between, so write whole values and not differences. If the log was the only place that had those records, they are gone. A log that is [the only truth](#step-8-a-log-that-is-also-a-table) must never throw away the last record of a key.
- **Watch the lag as a time.** A reader that is three days behind on a log that keeps seven needs somebody today. An alarm at half of what is kept leaves the other half for the repair.
- **Keep records for longer than a reader can be away, and do the sum first.** 5,000 records a second of 1 KB are 432 GB a day and 3 TB a week. On three copies that is 9 TB, and 39 TB if you ask for thirty days.

The opposite is on the page about [leader and followers](/distributed-systems/replication/leader-follower/#what-does-a-follower-that-is-away-cost-the-leader): a store that keeps everything for a reader that is away will fill its disk. There is no setting without a price. You choose which of the two you want to be woken for.

**The question:** "what does this reader get if it asks for a place that isn't there, and would anybody see that?"

### A view is filled while its reader already runs. Which write comes last?

**It shows itself like this.** A new search index was built last month. A job copied all 200,000 products from the database, while the reader of the log already applied the changes of the day. Since then, thirty products show an old price, and four that were deleted can still be found. A new change to a product repairs it.

That fill is the promise of [Step 8](#step-8-a-log-that-is-also-a-table) put to work. Two writers now write the same rows, and one of them carries values that it read a while ago.

```python
# This one stands alone.
Row = tuple[int, str | None]  # (the number of the change, the price or None)


def put(index: dict[str, Row], key: str, row: Row, compare: bool) -> None:
    if compare and key in index and index[key][0] >= row[0]:
        return  # what is there is newer
    index[key] = row


def fill(compare: bool, deletes_leave_a_row: bool) -> str:
    """A new search index is filled from a copy of the database, while a
    reader of the log already keeps it up to date."""
    index: dict[str, Row] = {}
    copy: dict[str, Row] = {"tea": (3, "4.00"), "milk": (5, "1.20")}
    put(index, "tea", (8, "4.50"), compare)  # live: tea has a new price
    if deletes_leave_a_row:
        put(index, "milk", (9, None), compare)  # live: milk is sold no more
    else:
        index.pop("milk", None)
    for key, row in copy.items():  # the fill arrives with what it read earlier
        put(index, key, row, compare)
    milk = "found" if index.get("milk", (0, None))[1] else "not found"
    return f"tea {index['tea'][1]}, milk {milk}"


if __name__ == "__main__":
    print("the database:                           tea 4.50, milk not found")
    print("the fill writes whatever it has:       ", fill(False, False))
    print("every write compares the numbers:      ", fill(True, False))
    print("and a delete leaves a row with a number:", fill(True, True))
```

```text
the database:                           tea 4.50, milk not found
the fill writes whatever it has:        tea 4.00, milk found
every write compares the numbers:       tea 4.50, milk found
and a delete leaves a row with a number: tea 4.50, milk not found
```

The fill read tea at change 3. Then the price changed, the reader wrote 4.50, and after that the fill arrived with its 4.00. So every row needs the number of the change that wrote it, and every write is "only if mine is newer". That is the third line. It still gets the milk wrong: the delete removed the row, and with the row its number, so the old milk from the fill was simply new. A delete has to leave a row that says "gone at change 9", until the fill is over.

**What to do.** Give every row of the view the position of the change that wrote it: the offset, or a version number from the database. Let every writer compare. Many stores can do it for you. Elasticsearch takes the number with `version_type=external` and refuses an older write. And ask how long your store remembers a delete: Elasticsearch keeps the number of a deleted document for 60 seconds (`index.gc_deletes`) unless you change it, and a fill takes longer than that.

**The question:** "can two writers reach this row, and what decides between them: who was later, or whose data is newer?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**How long does one fetch take, against the time after which I count as dead?** A reader sends a mail for every scan of a parcel. One morning the address service that it calls is slow, 0.8 seconds in place of 0.1. For three hours the customers at the front of the line get about thirty mails each, and nobody behind them gets any. Six more readers are started, and nothing changes.

A reader fetches a number of records, works through them, and then notes its place. If it doesn't come back for more within a time limit, the group takes it for dead and gives its partitions to another reader. In Kafka the two settings are `max.poll.records`, 500 unless you change it, and `max.poll.interval.ms`, five minutes. On a normal day, 500 × 0.1 s = 50 seconds. On this morning, 500 × 0.8 s = 400 seconds, which is more than 300. The reader is taken for dead while it works. Another one begins at the last note, with the same 500 scans and the same mails, and the first one's note is refused. The place never moves. More readers don't help, since each of them fetches 500 as well.

Fetch fewer: 300 / 0.8 = 375 would just fit, so take 100, which is 80 seconds. Better, don't lean on a count. The reader looks at its clock and notes its place after two minutes, however far it has got, and the call to the slow service gets a time limit. Making the five minutes an hour "to be safe" has a price: a reader that really is dead is then missed for an hour.

Then do the sum for catching up. In three hours, 10 scans a second have piled up to 108,000. Six readers do 6 / 0.8 = 7.5 a second, which is less than the 10 that arrive, so they never catch up. Twelve do 15 a second: 108,000 / 5 = 6 hours. With 12 partitions, a thirteenth reader has nothing to do.

**More partitions: what happens to what already waits?** A reader was down for two hours, and 14.4 million events wait in 6 partitions. Six readers do 3,000 a second, 2,000 arrive, so the backlog is gone in four hours. A colleague wants 12 partitions and 12 readers now, and counts one hour.

The events that wait stay where they are, in the six old partitions, and each of those is still read by one reader. Each old partition holds 2.4 million and now receives 167 new ones a second where it had 333. That is 500 − 167 = 333 a second gained, so two hours and not one, while the six new readers have nearly nothing to do.

And it does harm. With 12 partitions, half of the keys land in another partition than before. Their old events wait in the old one for up to two hours, and their new ones are handled at once in the new, empty one. "Returned" from 08:05 is shown at once, and at 09:30 the "sent" from 07:00 arrives and overwrites it. Nobody gets an error.

Here, doing nothing is right: at noon everything is correct by itself, and late is better than wrong. Tell the customers that the status is some hours old. Change the number of partitions when nothing waits, or when every event carries a number that goes up for each order, so that an older one can never overwrite a newer one.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>In a cleanup, a developer renamed the consumer group "mailer" to "mail-service". After the next release, 400,000 customers got the order confirmations of the last week once more.</summary>

*What does this reader get if it asks for a place that isn't there?* The bookmark is saved under the name of the group. A new name has no bookmark, and that is the same case as a bookmark that is too old: `auto.offset.reset` decides. Here it was `earliest`, so the reader began with the oldest record that was left. With `latest` nobody would have got a second mail, and everybody who ordered during the release would have got none. Copy the positions to the new name before the switch. And a mailer should not depend on it: with a table of the order numbers that it has sent, the second pass sends nothing.

</details>

<details class="check" markdown="1">
<summary>A team builds a second copy of its customer table in another database. The copy job and the reader of the changes ran together for one night. The counts are equal. A sample of 1,000 customers finds 3 with an old address.</summary>

*Which write comes last?* Three customers changed their address during the night. The reader wrote the new one, and then the copy job arrived with the row as it had read it hours before. Equal counts can't show that, because no row is missing. Give the copy a column with the number of the change, and let both writers write only if their number is higher. To repair it now, compare that column, or all the columns, with the source for every row that changed since the copy began, and write those again.

</details>

<details class="check" markdown="1">
<summary>A topic with payments gets 1,000 records a second and keeps them for seven days. Its reader was slow for a month. The lag was on a dashboard, as a number of records, and went from 2 million to 520 million. Nobody acted. On day 36 the totals began to be wrong.</summary>

"520 million records" says nothing to a person who doesn't have the rate in mind. Divided by 1,000 a second it says: six days behind, on a log that keeps seven. The fifth question under [Check yourself](#check-yourself) does the same sum with other numbers. Put the lag on the dashboard as the age of the next record that the reader will read, beside the time that the log keeps, with an alarm at half. Then let the reader compare its place with the oldest record at every start, and fill what is missing from the database of the payments.

</details>

## Where it shows up

- **Change data capture.** Tools such as Debezium read a database's replication log and publish every row change to Kafka, feeding caches, search indexes and warehouses without touching application code.
- **Event-driven services.** Services publish facts ("order placed") and others react. See [sagas](/distributed-systems/transactions/sagas/).
- **Stream processing.** Engines such as Flink compute over the log continuously. See [batch and stream](/distributed-systems/scaling/batch-and-stream/).
- **Alternatives with the same model.** Redpanda, Apache Pulsar and Amazon Kinesis all offer partitioned, replayable logs.

## The papers

{% include paper.html id="kreps-2011" %}

{% include paper.html id="kreps-2013" %}

## Limits

- **No order across partitions.** If two related events have different keys, consumers may see them in either order.
- **One bad record can block a partition.** A consumer that crashes on record 42 crashes again after every restart. You need a plan: skip, or park it in a separate "dead letter" topic. Think about what comes after it, too. If event 42 of an account is parked, event 43 of the same account may build on it. So park by key: as long as one event of account 77 is parked, the later ones of account 77 go to the same place, in their order, and all other accounts go on. And tell a person, because a parked event is a customer who is waiting.
- **Consumer lag.** A slow consumer falls behind. If it falls behind further than the retention period, it loses data. Nobody tells it: see [the first pitfall](#my-place-is-older-than-the-oldest-record-that-is-left-who-tells-me).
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
<p>It reads the same batch again and sends the emails a second time. A list of the mails that you have sent does not fully help, because you can die between the mail and the list. If the mail service accepts a key, send partition and offset as the key, and the service throws away the second one. If it does not, you must choose: sometimes twice, or sometimes never.</p>
</details>

<details class="check">
<summary>A topic has 6 partitions and a consumer group has 8 members. How many members do useful work?</summary>
<p>Six. Each partition is read by exactly one member of the group, so two members have nothing assigned. They only help as standbys.</p>
</details>

<details class="check">
<summary>How does a log make it possible to add a brand-new search index to a system that has been running for a year?</summary>
<p>The new indexer starts a new consumer group at offset 0, replays the history to build its index, and then keeps reading to stay current. No other system has to change or even know. But this only works if the history is still there. A topic that keeps 7 days holds 7 days. It must have been kept for ever, or compacted with the whole value in each record.</p>
</details>

<details class="check">
<summary>A consumer falls behind: records arrive at 5,000 a second and it processes 4,000 a second. The topic keeps records for 7 days. What happens, and when does it become a correctness problem?</summary>
<p>Its lag grows by 1,000 records a second, about 86 million a day. Nothing breaks at first, since the log simply holds the backlog, which is one of its strengths. When is the first unread record deleted? Each day the consumer falls a fifth of a day further behind. After 7 days, the next record that it reads is only 1.4 days old. After 35 days it is 7 days old, and from then on records are deleted before anybody has read them, without any error. So watch the <em>age</em> of the oldest unread record, not only the number of unread ones. The fix is more partitions and workers, or faster processing.</p>
</details>

<details class="check">
<summary>A compacted topic holds user profiles keyed by user id. A user changes their email three times and then deletes their account. What does a new consumer starting from the beginning eventually see for that user?</summary>
<p>After compaction, only the latest record for the key: the deletion marker, and later nothing at all once the marker itself is cleaned up. The three earlier emails are gone. A compacted log answers "what is the current state?" and gives up "what happened along the way?".</p>
</details>

<details class="check">
<summary>An order service saves the order and then sends "ordered" to Kafka. Once a week, an order never reaches the warehouse. The log of the service shows a restart at each of these moments. What is wrong, and how do you repair it without a transaction across both systems?</summary>
<p>The service died after the first write and before the second. Swapping the two lines only turns "order without event" into "event without order". Write the event into a table of the same database, in the same transaction as the order. A separate process reads this table and passes the events on until Kafka has confirmed them. It may send one twice, so the warehouse has to recognise the order number.</p>
</details>
