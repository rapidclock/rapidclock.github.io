---
title: How Distributed SQL Databases Work
description: Spanner, CockroachDB and their relatives, put together part by part, each part because the last one leaves a hole. And how to predict what they are fast and slow at, before you use one.
kind: concept
level: Advanced
time: 85 min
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

Your bank has outgrown its machine. The disk is nearly full, the processor is busy all day, and there is no bigger machine to buy. If this one burns down, the bank is closed. So you want to spread the accounts over many machines. But the programmers want to go on writing what they have always written:

```sql
BEGIN;
UPDATE accounts SET balance = balance - 30 WHERE name = 'alice';
UPDATE accounts SET balance = balance + 30 WHERE name = 'bob';
COMMIT;
```

Alice's row is in Virginia now, and Bob's row is in Oregon. Between these lines, a machine can die, somebody can look at both rows, and somebody else can take money from Alice.

You know a remedy for each of these. [Partitioning](/distributed-systems/scaling/partitioning/), [Raft](/distributed-systems/consensus/raft-log-replication/), [two-phase commit](/distributed-systems/transactions/two-phase-commit/), [versions](/distributed-systems/transactions/isolation/), [clocks](/distributed-systems/time/hybrid-clocks/). For years, every team had to put them together itself, or do without transactions. In 2012, Google described Spanner, a database that does all of it inside, behind these four lines. Others followed: CockroachDB, YugabyteDB, TiDB, Aurora DSQL. They are called **distributed SQL** databases.

On this page you put one together. You add one part at a time, and each part is there because the last one leaves a hole.

## Building the idea

### Step 1: Cut the table into pieces

Sort all rows by their key, and cut. Each piece is a [range](/distributed-systems/scaling/partitioning/) of some hundred megabytes. A small table says which machine has which range, and if a range grows too big, it is cut in two.

Now there is room for everybody.

*The hole:* if a machine dies, its ranges are gone.

### Step 2: Keep every piece three times

Three machines keep a copy of each range. They form a [Raft group](/distributed-systems/consensus/raft-in-production/): one of them leads, and a write counts as soon as two of the three have it. If one machine dies, the other two go on.

Be careful here. Not the *database* is a Raft group. *Each range* is one. A cluster has thousands of them, and every machine leads some and follows in others. This is how the work is spread.

```text
             machine 1   machine 2   machine 3   machine 4
a  ... al    leader      copy        copy
al ... mi    copy        leader                  copy
mi ... z                 copy        leader      copy
```

*The hole:* Raft keeps the copies of *one* range equal. But Alice is in the first range, and Bob is in the second one.

### Step 3: Two ranges, one word

A transfer changes two ranges, both or neither. This is a job for two-phase commit. You also know its weakness: if the coordinator dies at the wrong moment, everybody sits there with locks and in doubt.

Here this weakness disappears, because two things are different. The participants are not machines but ranges, each with three copies, and they don't die so easily. And the decision, the [one word in one place](/distributed-systems/transactions/two-phase-commit/#step-2-one-word-in-one-place), is not in the log of a single coordinator. It is a row like any other, the *transaction record*. It lies in one of the ranges, and so it exists three times as well.

1. **Prepare.** Each range gets a **write intent**: the new value, next to the old one, with the name of the transaction on it. "Transaction 7 wants to make this 70." Whoever comes across it knows that somebody is at work here.
2. **Decide.** The transaction record is written: "transaction 7: committed". From this moment on, the money has moved.
3. **Tidy up.** The intents become normal values. This can happen later. If the coordinator dies before that, anybody can do it, because everybody can read the word.

*The hole:* somebody looks at the rows in the middle of all this.

### Step 4: A reader in the middle

Old values are not overwritten. Every row keeps its [versions](/distributed-systems/transactions/isolation/), and each version has a time. A reader who reads *as of time 5* takes the newest version that isn't later than 5. It needs no locks, and nobody has to wait for a long report.

And if there is an intent on the row? Then the reader looks up the transaction record. There are three cases.

| The record says | What the reader does |
| --- | --- |
| committed at 4 | It counts. Take the new value, as if it were tidied up already. |
| aborted | Take the old value. |
| nothing yet | Wait for the decision. |

Why wait in the third case, and not simply take the old value? Imagine that you do. You read Alice's old balance, 100. A moment later the transaction decides: "committed at 4". Then you read Bob, as of 5, and he has the new balance. There are 30 too many in your report. So a real database lets you wait. We tried it with CockroachDB. A transaction had changed one row and then slept for a second. Somebody who wanted to add up all accounts waited for that second.

*The hole:* two people want to write.

### Step 5: Somebody else was faster

Two people take money from Alice at the same time, and both have read 100. The intent only helps if they meet. If the first one has finished when the second one arrives, nobody is there any more.

So the range compares two times. "You have read Alice's row at time 4. But its newest version is from time 5. What you know is out of date." It refuses. (You have built this [version check](/distributed-systems/concurrency/atomics-and-cas/) before.)

The transaction is aborted and must **begin again** from its first line, because what it has read was wrong. The database does some of this for you, silently. The rest reaches your program as an error with the number `40001`, and your program must be ready for it.

*The hole:* all these times. Who hands them out?

### Step 6: What time is it?

So far, there was one counter for all. In a cluster that spans the world, this is a question of distance. You know three answers from [the page on clocks](/distributed-systems/time/hybrid-clocks/):

- **One counter for all.** A **timestamp oracle** hands out the numbers. This is simple, and always right. But every transaction has to ask there first, so it should be near. TiDB works like this.
- **Ordinary clocks, and care.** Each machine looks at its own clock. If a reader finds a version that is only a little later than its own time, it can't be sure which of the two came first, and reads again with a later time. CockroachDB and YugabyteDB work like this.
- **Very good clocks, and a short wait.** The clock knows how wrong it can be, a few milliseconds at most. A transaction takes its time, and waits until that time has passed everywhere before it answers. Spanner works like this.

Now the machine is complete:

```text
SQL            what your program says
transactions   intents, one record, begin again
versions       every value with its time
Raft           three copies of every range
ranges         the table, sorted and cut into pieces
```

### Step 7: Count the journeys

You know all the parts, so you can predict how fast such a database is. The calculating doesn't matter. The journeys do. In glass, light needs about 65 thousandths of a second from Virginia to Frankfurt and back, and no program will ever change that.

Two kinds of journeys count:

- **From your program to the leader of the range.** One for every statement, because your program waits for the answer before it sends the next one. And one more for the commit.
- **From the leader to the next copy that is needed for a majority.** One for each commit.

We measured it with a CockroachDB on nine machines in three regions. (The machines were real programs, and the distances were put into the network by a tool that comes with it.) All leaders were in the east of the USA. The numbers are milliseconds.

| | Program in the east | Program in Europe |
| --- | --- | --- |
| Read one row | 1 | 67 |
| One `UPDATE` | 2 | 133 |
| A transaction with five `UPDATE`s | 9 | 402 |
| The same five changes in one statement | 3 | 133 |
| One `UPDATE`, copies in three regions | 69 | 199 |
| One `UPDATE` of a row that lives in Europe | 140 | 2 |
| Read what the row was some seconds ago | 1 | 1 |

Read the right-hand column from top to bottom. It is the same database on the same machines. Between 402 and 2, there is no faster processor. There is only the question how often somebody has to travel, and how far.

Can you explain each number? One `UPDATE` with `balance = balance - 30` is one statement, and then its commit: two journeys, 2 × 66. (The journey of the statement fetches the row, and the journey of the commit carries the new value.) Five of them, one after the other: 6 × 66 = 396. With copies in three regions, every commit also waits for the nearest other region. In return, a whole region may burn down, and not a single commit is lost. The table has no line for a transaction whose rows live in *two* regions. You find it, measured, under [Pitfalls at work](#which-rows-does-this-transaction-touch-and-where-does-each-of-them-live).

{% include drill.html id="ds-sql-time" %}

{% include drill.html id="ds-sql-help" %}

### Step 8: The key decides where a row lives

In a single database, the key is a matter of taste. Here it decides in which range a row lives, and who its neighbors are. Two mistakes are common.

- **Keys that only go up,** such as 1, 2, 3, or a date at the beginning. All new rows go into the last range. You have 100 machines, and one of them does all the writing. Take a random key, or let the key begin with something that is spread out.

  "But our invoices must be numbered 1, 2, 3, without a gap. That's the law." It is the usual answer to this advice, and it is a fair one. Three things together solve it.

  1. *Separate the key from the number.* The key of the order is random, and no customer sees it. The number of the invoice is an ordinary column, and it is filled in later.
  2. *Give such a number only to what needs it.* An order number may have gaps. So each server fetches a block of 1,000 numbers at a time, and hands them out from its memory. Nobody meets at one row.
  3. *Let one worker give the invoice numbers, afterwards.* It goes through the finished orders, a hundred at a time, and writes their numbers. One writer has nobody in its way, so the row of the counter isn't hot any more. And it changes the counter and the invoices in *one* transaction. If that is refused, the counter goes back with it, and no gap is left. (A sequence of the database can't do this. It doesn't go back when a transaction fails, and that is why sequences have gaps.) The order itself doesn't wait for any of this.
- **Things that belong together, far apart.** An order with ten items in eleven ranges is a two-phase commit with eleven participants. Let the key of an item begin with the number of the order: `(order, item)`. Then they are neighbors, in one range, and saving them is a single Raft write.

{% include drill.html id="ds-sql-key" %}

### Step 9: The other way round: first the order, then the work

Everything so far lets the transactions run and checks at the end whether that was all right. You can also turn it round. **Deterministic databases** first put all *requests* into one order, with a [replicated log](/distributed-systems/consensus/replicated-log/), and then every copy carries them out in this order. The same order gives the same result, so nobody has to vote. The price: the whole transaction must be known at the beginning. "Read, think, then write" with a program far away doesn't work any more. The idea comes from a paper called Calvin.

In between are FoundationDB and Aurora DSQL. There, a transaction collects its changes without telling anybody. At the commit, a few machines that do nothing else check whether anything that it relied on has changed in the meantime. This is Step 5, in one central place.

### Step 10: Do you need one?

One PostgreSQL on a good machine, with a [standby](/distributed-systems/replication/leader-follower/), handles thousands of small transactions a second. Most programs in the world never need more. So ask:

1. **Is there more to *write* than one big machine can write?** Reading doesn't count, there are [caches](/distributed-systems/scaling/caches/) and replicas for that.
2. **Must every commit survive the loss of a whole region?** Then each commit has to wait for a second region. Somebody has to do this, and these databases do it well.
3. **Do people on several continents change *their own* rows, and want that to be fast?** Then the rows have to live near them.

One yes, and it is worth a look. Three times no: stay with one database, and use what you know about [queues](/distributed-systems/scaling/work-queues/) and the [outbox](/distributed-systems/transactions/sagas/). You save yourself many machines, and every commit saves a journey.

{% include drill.html id="ds-sql-need" %}

## What people get wrong

- **"Raft replaces two-phase commit."** They do different jobs, and both are there. Raft keeps the copies of one range equal. Two-phase commit lets several ranges, with different rows in them, change together.
- **"It is distributed, so it is faster."** It can do *more at the same time*. A single commit takes longer than on one machine, because it has to reach a second one. With a small amount of work, a single PostgreSQL wins.
- **"Copies on three continents are free safety."** Every commit now waits for another continent. In our measurement, that turned 2 milliseconds into 69. Where the copies are is the most important decision about speed, and geography makes it.
- **"My program has never seen an error 40001, so it doesn't need to handle it."** It has never seen one with three users. The error comes when many people want the same row, so it comes on your best day.
- **"Clocks only matter for the dates in my rows."** Here, the clock decides what a reader sees. If a machine's clock is wrong by more than the database assumes, it can hand out old values. That is why machines with a bad clock switch themselves off.
- **"Everything that speaks SQL has the same promises."** Some of these databases let [the two doctors](/distributed-systems/transactions/isolation/) go home at the same time. Look up the level that you get if you say nothing. There is [a table below](#which-level-do-you-get).

## Try it yourself

{% include viz.html type="distributed-txn" %}

Two ranges, each with three copies in three regions, and a transaction that moves 30 from a row in one range to a row in the other.

1. Press **Run transfer** and go through it step by step. At which step has the money moved?
2. During the transfer, press **Read total at snapshot** at different steps.
3. **Kill one region** and run the transfer again. Then **Revive all**, press **Kill two replicas of range 1**, and run it once more. What happens in range 2?
4. Set **At the same time** to "Somebody else pays with A" and run the transfer. Who notices, and how?
5. Turn on **Commit wait** and run the transfer. Then widen the uncertainty of the clock.

<details class="check" markdown="1">
<summary>What you should see</summary>

1. When the commit record is written. Everything before it can still be taken back, and everything after it is tidying up.
2. The total is 150 at every step.
3. With one region gone, each range still has two of three copies, and nothing changes for you. With two copies of range 1 gone, range 2 accepts its intent and range 1 can't. The transfer is aborted, and the intent in range 2 disappears again.
4. Range 1 notices that A is newer than what the transfer has read. The transfer is aborted, begins again, and reads 90 this time. In the end, A holds 60.
5. The answer to the customer comes later, by twice the uncertainty. Nobody holds up other rows in the meantime.

</details>

## Build it by hand

You will build a bank with three accounts in three ranges. A transfer stops after each of its steps, so that you can look at the rows in between, and so that a second transfer can get in its way. In the end you try out every order in which two transfers can take their steps.

### Build 1: A range

```python
from collections import Counter
from collections.abc import Generator
from itertools import combinations


class Range:
    """One piece of the table, kept on three machines."""

    def __init__(self, data: dict[str, int]) -> None:
        # key -> its versions, each with the time from which it counts
        self.versions = {key: [(0, value)] for key, value in data.items()}
        self.intents: dict[str, tuple[str, int]] = {}  # key -> (transaction, new value)
        self.replicas_up = 3
```

A row is a list of versions. An intent is a new value that doesn't count yet, with the name of its transaction. `replicas_up` stands for a whole Raft group. All that we need of it is the result: with two or three copies it can save something, with one it can't.

### Build 2: Three reasons to say no

```python
    def prepare(self, txn: str, key: str, value: int, read_at: int) -> bool:
        if self.replicas_up < 2:
            return False  # no majority, so nothing can be saved here
        if key in self.intents:
            return False  # another transaction is at work on this row
        if self.versions[key][-1][0] > read_at:
            return False  # the row has changed since we read it
        self.intents[key] = (txn, value)
        return True
```

No majority: nothing can be saved. An intent of somebody else: wait your turn. A version that is newer than what you have read: what you know is out of date. If none of these applies, the intent is saved. In a real database, this is a Raft write.

### Build 3: From intent to version

```python
    def tidy_up(self, txn: str, commit_time: int | None) -> None:
        for key, (owner, value) in list(self.intents.items()):
            if owner == txn:
                if commit_time is not None:
                    self.versions[key].append((commit_time, value))
                del self.intents[key]
```

If the transaction was committed, its intents become versions with the time of the commit. If it was aborted, they just disappear.

Try the three reasons to say no. Two transactions want Alice's row, and a third one comes too late:

```python
# Try what you have so far.
row = Range({"alice": 100})
print(row.prepare("t1", "alice", 70, read_at=0), row.intents)
print(row.prepare("t2", "alice", 90, read_at=0), "somebody is at work on it")
row.tidy_up("t1", commit_time=1)
print(row.prepare("t3", "alice", 90, read_at=0), "it has changed since I looked")
print(row.versions)
```

```text
True {'alice': ('t1', 70)}
False somebody is at work on it
False it has changed since I looked
{'alice': [(0, 100), (1, 70)]}
```

### Build 4: The reader asks how it ended

```python
class Database:
    def __init__(self, ranges: dict[str, Range]) -> None:
        self.ranges = ranges  # key -> the range that holds it
        self.clock = 0
        self.records: dict[str, int | None] = {}  # commit time, or None for "aborted"

    def read(self, key: str, time: int) -> int:
        place = self.ranges[key]
        if key in place.intents:
            txn, value = place.intents[key]
            committed = self.records.get(txn)
            if committed is not None and committed <= time:
                return value  # it counts already, only the tidying up is missing
        return next(value for t, value in reversed(place.versions[key]) if t <= time)
```

`records` is the transaction record of Step 3: a commit time, or `None` for "aborted", or nothing at all.

Look at `read`. If there is an intent, it asks the record. Committed, and not later than my own time? Then the new value counts, although nobody has tidied up yet. In all other cases it takes the versions.

And "nothing yet"? This program doesn't wait, and gets away with it, because here the time is drawn at the very moment of the decision. So a transaction that is still running will get a *later* time than any reader has now. Exercise 3 takes this comfort away.

### Build 5: The transfer

```python
    def transfer(self, txn: str, source: str, target: str, amount: int) -> Generator[str]:
        """Stops after each step, so that others can do something in between."""
        now = self.clock
        new = {source: self.read(source, now) - amount}
        new[target] = self.read(target, now) + amount
        yield "has read"
        for key, value in new.items():
            if not self.ranges[key].prepare(txn, key, value, now):
                self.records[txn] = None
                break
            yield f"intent on {key}"
        else:  # the loop had no `break`, so all have accepted
            self.clock += 1
            self.records[txn] = self.clock  # the one word that decides
        yield "aborted" if self.records[txn] is None else "committed"
        for key in new:
            self.ranges[key].tidy_up(txn, self.records[txn])
            yield f"tidied up {key}"
```

Read it along the steps of the page. Look at the rows as of now. Calculate. Put down the intents, one after the other. If all of them were accepted, draw a time and write down the one word. (The `else` belongs to the `for`, and not to the `if`. Python runs it only if the loop came to its end without a `break`.) If one was refused, the word is "aborted". Then tidy up in both ranges, whatever the word is.

Each `yield` is a place where others can do something. (You know generators from [Threads and Races](/distributed-systems/concurrency/threads-and-races/).)

### Build 6: Two at once, in every order

```python
def bank() -> Database:
    money = {"alice": 100, "bob": 50, "carol": 0}
    return Database({name: Range({name: n}) for name, n in money.items()})


def look(db: Database) -> list[int]:
    """Reads all three rows, as they are at this moment."""
    return [db.read(name, db.clock) for name in db.ranges]


def two_at_once(turns: set[int]) -> tuple[str, bool]:
    """Two transfers. In the turns given, the first one takes a step, otherwise the second."""
    db = bank()
    first = db.transfer("t1", "alice", "bob", 30)
    second = db.transfer("t2", "bob", "carol", 10)
    always_150 = True
    for turn in range(12):
        next(first if turn in turns else second, None)
        always_150 &= sum(look(db)) == 150
    committed = [txn for txn in ("t1", "t2") if db.records[txn] is not None]
    return " and ".join(committed), always_150
```

Alice pays Bob 30, and Bob pays Carol 10. Both want Bob's row. `turns` says at which of twelve moments the first transfer takes a step. After every single step, somebody adds up all accounts.

```python
db = bank()
for step in db.transfer("t1", "alice", "bob", 30):
    print(f"{step:16}", look(db))

print("two of the three machines with alice's row are down")
db.ranges["alice"].replicas_up = 1
for step in db.transfer("t2", "bob", "alice", 10):
    print(f"{step:16}", look(db), db.ranges["bob"].intents)

results = [two_at_once(set(turns)) for turns in combinations(range(12), 6)]
print("two at once:", dict(Counter(committed for committed, _ in results)))
print("wrong totals:", sum(not ok for _, ok in results), "of", len(results))
```

First you see one transfer from the inside. The new balances count from the word "committed", before anything has been tidied up. Then Alice's range loses two machines. Bob's range accepts its intent, Alice's range can't, and the intent has to be taken away again. And in the end: 924 orders, and nobody ever sees a wrong total.

### Check it

- In 21 of the 924 orders, both transfers go through. In all the others, one of them is refused, because the other one was at Bob's row or had just been there. It would have to begin again (exercise 1).
- After the second transfer, `intents` must be empty: `{}`.
- Break it on purpose. Each time, change one thing and look at the last two lines.

| Break | Both go through | Wrong totals |
| --- | --- | --- |
| The reader doesn't ask: delete the two lines with `committed <= time` and `return value` in `read` | 21 | 924 of 924 |
| No version check: delete the third `if` in `prepare` | 119 | 98 of 924 |
| No look at intents: delete the second `if` in `prepare` | 826 | 805 of 924 |
| Two different commit times: `tidy_up` gets `+ 1` for Bob's row | 0 | 924 of 924 |

The second line is the most dangerous one. In only 98 of 924 orders does anything go wrong. You would find it after weeks, in a report, as a difference that nobody can explain.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Begin again.** 20 customers want to pay at the same time, each from one random account to another. Whoever is refused begins again, with a new name. Let a random one of the running transfers take the next step, again and again, until all have paid. How many attempts does it take with 1,000, 40, 4 and 2 accounts? (On average 21, 37, 167 and 287 attempts.)
2. **The coordinator dies.** Let a transfer stop for ever after 1, 2, … 6 steps. Then somebody else wants to pay from the same account. Repair the database so that this always works, and so that the totals stay right even if the dead one wakes up again. Try it with a second payment from Alice to Bob. (Before: in 4 of 6 cases, nobody can pay any more. After: in none.)
3. **Draw first, write later.** Put a `yield` between drawing the time and writing the word. A photographer takes pictures of the past: after each step, they read both rows as of time 0, as of time 1, and so on. Find a photo that changes afterwards. Then repair the reader. (The photo of time 1 changes from 100, 50 to 70, 80. If the reader waits, no photo changes.)
4. **Cut a range in two.** Alice and Bob live in one range. In the middle of the transfer, the range is cut between them. What has to move along? Try it at each of the six steps. (The total is always 150. If you forget the intents, it is 120 at two of the steps.)
5. **Predict the time.** Write a function that predicts the numbers of the table in Step 7. It gets the region of the program, the region of the leader, the number of statements, and the regions of the copies. The distances: Europe to east 66, west to east 68, Europe to west 146, within a region 1. (The predictions differ from the measured times by a few milliseconds at most.)

<details class="check" markdown="1">
<summary>Hints: I don't know how to begin</summary>

1. Keep a list of wishes and a dictionary of running transfers. `next(steps, "end")` takes one step. Afterwards, `db.records[name]` tells you how it ended.
2. Who can find out what became of an old intent, and where does it say so? And if it doesn't say anything there, who may decide?
3. Keep an album: for each time, the first photo. Compare every new photo of the same time with it. For the repair, the reader needs a way to say "not yet", for example an exception.
4. Put both keys into one `Range`, and let `db.ranges` point to it twice. To cut it, make an empty second `Range`, move everything of Bob's over, and change the entry for Bob.
5. Statements plus one, times the distance to the leader. Then add the distance from the leader to the nearest other copy that is still needed for a majority.

</details>

<details class="check" markdown="1">
<summary>Solution 1: Begin again</summary>

```python
# Goes below the program from "In code".
import random


def rush(customers: int, accounts: int, seed: int) -> tuple[int, bool]:
    """All customers want to pay at once. How many attempts does it take?"""
    rnd = random.Random(seed)
    db = Database({f"a{i}": Range({f"a{i}": 100}) for i in range(accounts)})
    attempts = 0
    waiting = [rnd.sample(range(accounts), 2) for _ in range(customers)]
    running = {}  # transaction -> (its steps, the wish of the customer)
    while waiting or running:
        while waiting:
            wish = waiting.pop()
            attempts += 1
            txn = f"t{attempts}"  # a new name for every attempt
            payer, payee = (f"a{number}" for number in wish)
            running[txn] = (db.transfer(txn, payer, payee, 1), wish)
        txn = rnd.choice(list(running))
        steps, wish = running[txn]
        if next(steps, "end") == "end":
            del running[txn]
            if db.records[txn] is None:
                waiting.append(wish)  # begin again, and read again
    total = sum(db.read(key, db.clock) for key in db.ranges)
    return attempts, total == 100 * accounts


if __name__ == "__main__":
    for accounts in (1000, 40, 4, 2):
        runs = [rush(20, accounts, seed) for seed in range(20)]
        average = sum(attempts for attempts, _ in runs) / len(runs)
        print(f"20 payments, {accounts:4} accounts: {average:6.1f} attempts,",
              "totals right:", all(ok for _, ok in runs))
```

```text
20 payments, 1000 accounts:   21.0 attempts, totals right: True
20 payments,   40 accounts:   36.9 attempts, totals right: True
20 payments,    4 accounts:  166.5 attempts, totals right: True
20 payments,    2 accounts:  287.1 attempts, totals right: True
```

With 1,000 accounts, 20 payments need 21 attempts. With two accounts, they need 287. This is the same shape as in the measurement with the real database: it isn't the number of customers that hurts, but how many of them want the same row.

Two things in the program are easy to get wrong. Every attempt has a *new name*, because the old name is marked as aborted for ever. And every attempt *reads again*. Whoever keeps the old numbers and only repeats the writing is refused again and again.

</details>

<details class="check" markdown="1">
<summary>Solution 2: The coordinator dies</summary>

```python
# Goes below the program from "In code".
class Careful(Database):
    def clear(self, key: str) -> None:
        """Is there an old intent on this row? Find out what became of it."""
        place = self.ranges[key]
        if key in place.intents:
            txn, _ = place.intents[key]
            self.records.setdefault(txn, None)  # no word yet: "aborted"
            place.tidy_up(txn, self.records[txn])

    def transfer(self, txn, source, target, amount):
        now = self.clock
        new = {source: self.read(source, now) - amount}
        new[target] = self.read(target, now) + amount
        yield "has read"
        ok = True
        for key, value in new.items():
            self.clear(key)
            ok = ok and self.ranges[key].prepare(txn, key, value, now)
            yield f"asked {key}"
        if ok:
            self.clock += 1
        # Only the first word counts. Perhaps somebody has already ended us.
        self.records.setdefault(txn, self.clock if ok else None)
        yield "decided"
        for key in new:
            self.ranges[key].tidy_up(txn, self.records[txn])
            yield f"tidied up {key}"


def dies_after(steps: int, kind: type, wakes_up: bool) -> tuple[bool, int]:
    db = kind(bank().ranges)
    old = db.transfer("old", "alice", "bob", 30)
    for _ in range(steps):
        next(old)
    for attempt in range(3):  # somebody else pays, in three attempts
        for _ in db.transfer(f"new{attempt}", "alice", "bob", 10):
            pass
        if db.records[f"new{attempt}"] is not None:
            break
    if wakes_up:
        for _ in old:
            pass
    return db.records[f"new{attempt}"] is not None, sum(look(db))


if __name__ == "__main__":
    for kind in (Database, Careful):
        for wakes_up in (False, True):
            ends = [dies_after(steps, kind, wakes_up) for steps in range(1, 7)]
            print(f"{kind.__name__}, the old one wakes up again: {wakes_up}")
            print("    the new payment went through:", [ok for ok, _ in ends])
            print("    totals:", [total for _, total in ends])
```

```text
Database, the old one wakes up again: False
    the new payment went through: [True, False, False, False, False, True]
    totals: [150, 150, 150, 150, 150, 150]
Database, the old one wakes up again: True
    the new payment went through: [True, False, False, False, False, True]
    totals: [150, 150, 150, 150, 150, 150]
Careful, the old one wakes up again: False
    the new payment went through: [True, True, True, True, True, True]
    totals: [150, 150, 150, 150, 150, 150]
Careful, the old one wakes up again: True
    the new payment went through: [True, True, True, True, True, True]
    totals: [150, 150, 150, 150, 150, 150]
```

Without repair, the two rows are locked for ever in four of six cases, although one of them has long been decided.

The heart of the repair is one word: `setdefault`. If there is no decision yet, write "aborted" *in the record of the other transaction*. Whoever writes first wins. If the old coordinator wakes up again and wants to write "committed", the place is taken, and it has to accept that. In a real database this is a [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/) in the range that holds the record.

When may you do that to somebody? If you are too quick, slow transactions never get through. Therefore a running transaction sends a sign of life every few moments, and only if several of them are missing, others may end it. You know this from [leases](/distributed-systems/consensus/locks-and-leases/).

</details>

<details class="check" markdown="1">
<summary>Solution 3: Draw first, write later</summary>

```python
# Goes below the program from "In code".
class Wait(Exception):
    """This row is being changed, and nobody knows yet how it ends."""


class SlowWord(Database):
    waits = False

    def transfer(self, txn, source, target, amount):
        now = self.clock
        new = {source: self.read(source, now) - amount}
        new[target] = self.read(target, now) + amount
        for key, value in new.items():
            self.ranges[key].prepare(txn, key, value, now)
            yield
        self.clock += 1
        time = self.clock
        yield  # the time has been drawn, but the word isn't written yet
        self.records[txn] = time
        yield
        for key in new:
            self.ranges[key].tidy_up(txn, time)
            yield

    def read(self, key: str, time: int) -> int:
        if self.waits and key in self.ranges[key].intents:
            txn, _ = self.ranges[key].intents[key]
            if txn not in self.records:
                raise Wait
        return super().read(key, time)


def photos(waits: bool) -> None:
    db = SlowWord(bank().ranges)
    db.waits = waits
    album, had_to_wait, changed = {}, 0, []
    for _ in db.transfer("t1", "alice", "bob", 30):
        for time in range(db.clock + 1):
            try:
                photo = (db.read("alice", time), db.read("bob", time))
            except Wait:
                had_to_wait += 1
                continue
            if album.setdefault(time, photo) != photo:
                changed.append(f"time {time}: {album[time]} became {photo}")
    print("the reader waits:" if waits else "the reader doesn't wait:")
    print("    photos that changed:", *(changed[:1] or ["none"]))
    print("    had to wait:", had_to_wait, "times")


if __name__ == "__main__":
    photos(waits=False)
    photos(waits=True)
```

```text
the reader doesn't wait:
    photos that changed: time 1: (100, 50) became (70, 80)
    had to wait: 0 times
the reader waits:
    photos that changed: none
    had to wait: 4 times
```

At time 1, the first photo shows 100 and 50. A little later, the photo *of the same time* shows 70 and 80. A picture of the past must never change.

Between the drawing and the writing, the reader met the intent, found no word, and concluded: "not committed, so it doesn't count." But the time had already been drawn, and it was not later than the reader's own. So "nothing yet" doesn't mean "no". It is the *silence* from [Sagas](/distributed-systems/transactions/sagas/#step-3-there-are-three-answers), and the answer is the same: ask again.

</details>

<details class="check" markdown="1">
<summary>Solution 4: Cut a range in two</summary>

```python
# Goes below the program from "In code".
def split(db: Database, key: str, forget_intents: bool) -> None:
    """The row `key` moves into a new range of its own."""
    old, new = db.ranges[key], Range({})
    new.versions[key] = old.versions.pop(key)
    intent = old.intents.pop(key, None)
    if intent and not forget_intents:
        new.intents[key] = intent
    db.ranges[key] = new  # from now on, everybody finds it there


def split_during_a_transfer(step: int, forget_intents: bool) -> int:
    both = Range({"alice": 100, "bob": 50})
    db = Database({"alice": both, "bob": both})
    for number, _ in enumerate(db.transfer("t1", "alice", "bob", 30)):
        if number == step:
            split(db, "bob", forget_intents)
    return sum(look(db))


if __name__ == "__main__":
    for forget in (False, True):
        totals = [split_during_a_transfer(step, forget) for step in range(6)]
        print("intents forgotten:" if forget else "intents move along:", totals)
```

```text
intents move along: [150, 150, 150, 150, 150, 150]
intents forgotten: [150, 150, 120, 120, 150, 150]
```

The transaction doesn't notice the cut, because it asks for the range of a key anew at each step, and because everything about a row moves along: its versions *and* its intent. If the intent stays behind, Bob's 30 disappear at the moment of the commit.

In a real database, the cut is an entry in the Raft log of the old range: "from here on, you are two". All three copies do it at the same place of their log. And programs that still have the old table of ranges get the answer "I don't have this row any more, ask again".

</details>

<details class="check" markdown="1">
<summary>Solution 5: Predict the time</summary>

```python
# This one stands alone.
ROUND_TRIP = {  # in thousandths of a second
    ("eu", "eu"): 1, ("east", "east"): 1, ("west", "west"): 1,
    ("eu", "east"): 66, ("west", "east"): 68, ("eu", "west"): 146,
}


def trip(a: str, b: str) -> int:
    return ROUND_TRIP.get((a, b)) or ROUND_TRIP[b, a]


def predict(program: str, leader: str, questions: int, copies: tuple) -> int:
    """One journey for each question, one for the commit, and the majority."""
    others = list(copies)
    others.remove(leader)
    needed = len(copies) // 2  # so many of the others make a majority
    majority = sorted(trip(leader, copy) for copy in others)[needed - 1]
    return (questions + 1) * trip(program, leader) + majority


if __name__ == "__main__":
    home = ("east", "east", "east")
    print("program and leader in the same region:")
    print("    1 question ", predict("east", "east", 1, home))
    print("    5 questions", predict("east", "east", 5, home))
    print("program in Europe, leader in the east of the USA:")
    print("    1 question ", predict("eu", "east", 1, home))
    print("    5 questions", predict("eu", "east", 5, home))
    print("leader moved to Europe:")
    print("    5 questions", predict("eu", "eu", 5, ("eu", "eu", "eu")))
    print("copies in three regions, all in the east:")
    print("    1 question ", predict("east", "east", 1, ("east", "west", "eu")))
```

```text
program and leader in the same region:
    1 question  3
    5 questions 7
program in Europe, leader in the east of the USA:
    1 question  133
    5 questions 397
leader moved to Europe:
    5 questions 7
copies in three regions, all in the east:
    1 question  68
```

The prediction is 133, 397, 7 and 68. The measurement was 133, 402, 9 and 69. Two rules and a table with six distances are enough to know, before you have bought a single machine, that the plan "program in Europe, leader in the USA, 20 statements for each click" takes 1.4 seconds per click.

What the calculation leaves out: a busy machine, on which requests stand in line. That is the topic of [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/).

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
transfer(from, to, amount):
    now = time
    read both rows as of now, calculate the new values
    for each range involved:                      prepare
        refuse if  there is no majority
                or somebody else's intent is there
                or the row is newer than now
        otherwise save the intent                 a Raft write
    if all have accepted:
        write "committed at (new time)" into the transaction record
    else:
        write "aborted"
    for each range involved:                      tidy up, can come later
        committed: turn the intent into a version
        aborted:   delete the intent

read(row, time):
    if there is an intent: look into the record of its transaction
        committed, and not later than time: its value counts
        no word yet:                        wait
    otherwise take the newest version that is not later than time
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter
from collections.abc import Generator
from itertools import combinations


class Range:
    """One piece of the table, kept on three machines."""

    def __init__(self, data: dict[str, int]) -> None:
        # key -> its versions, each with the time from which it counts
        self.versions = {key: [(0, value)] for key, value in data.items()}
        self.intents: dict[str, tuple[str, int]] = {}  # key -> (transaction, new value)
        self.replicas_up = 3

    def prepare(self, txn: str, key: str, value: int, read_at: int) -> bool:
        if self.replicas_up < 2:
            return False  # no majority, so nothing can be saved here
        if key in self.intents:
            return False  # another transaction is at work on this row
        if self.versions[key][-1][0] > read_at:
            return False  # the row has changed since we read it
        self.intents[key] = (txn, value)
        return True

    def tidy_up(self, txn: str, commit_time: int | None) -> None:
        for key, (owner, value) in list(self.intents.items()):
            if owner == txn:
                if commit_time is not None:
                    self.versions[key].append((commit_time, value))
                del self.intents[key]


class Database:
    def __init__(self, ranges: dict[str, Range]) -> None:
        self.ranges = ranges  # key -> the range that holds it
        self.clock = 0
        self.records: dict[str, int | None] = {}  # commit time, or None for "aborted"

    def read(self, key: str, time: int) -> int:
        place = self.ranges[key]
        if key in place.intents:
            txn, value = place.intents[key]
            committed = self.records.get(txn)
            if committed is not None and committed <= time:
                return value  # it counts already, only the tidying up is missing
        return next(value for t, value in reversed(place.versions[key]) if t <= time)

    def transfer(self, txn: str, source: str, target: str, amount: int) -> Generator[str]:
        """Stops after each step, so that others can do something in between."""
        now = self.clock
        new = {source: self.read(source, now) - amount}
        new[target] = self.read(target, now) + amount
        yield "has read"
        for key, value in new.items():
            if not self.ranges[key].prepare(txn, key, value, now):
                self.records[txn] = None
                break
            yield f"intent on {key}"
        else:  # the loop had no `break`, so all have accepted
            self.clock += 1
            self.records[txn] = self.clock  # the one word that decides
        yield "aborted" if self.records[txn] is None else "committed"
        for key in new:
            self.ranges[key].tidy_up(txn, self.records[txn])
            yield f"tidied up {key}"


def bank() -> Database:
    money = {"alice": 100, "bob": 50, "carol": 0}
    return Database({name: Range({name: n}) for name, n in money.items()})


def look(db: Database) -> list[int]:
    """Reads all three rows, as they are at this moment."""
    return [db.read(name, db.clock) for name in db.ranges]


def two_at_once(turns: set[int]) -> tuple[str, bool]:
    """Two transfers. In the turns given, the first one takes a step, otherwise the second."""
    db = bank()
    first = db.transfer("t1", "alice", "bob", 30)
    second = db.transfer("t2", "bob", "carol", 10)
    always_150 = True
    for turn in range(12):
        next(first if turn in turns else second, None)
        always_150 &= sum(look(db)) == 150
    committed = [txn for txn in ("t1", "t2") if db.records[txn] is not None]
    return " and ".join(committed), always_150


if __name__ == "__main__":
    db = bank()
    for step in db.transfer("t1", "alice", "bob", 30):
        print(f"{step:16}", look(db))

    print("two of the three machines with alice's row are down")
    db.ranges["alice"].replicas_up = 1
    for step in db.transfer("t2", "bob", "alice", 10):
        print(f"{step:16}", look(db), db.ranges["bob"].intents)

    results = [two_at_once(set(turns)) for turns in combinations(range(12), 6)]
    print("two at once:", dict(Counter(committed for committed, _ in results)))
    print("wrong totals:", sum(not ok for _, ok in results), "of", len(results))
```

</div>
</div>

Output:

```text
has read         [100, 50, 0]
intent on alice  [100, 50, 0]
intent on bob    [100, 50, 0]
committed        [70, 80, 0]
tidied up alice  [70, 80, 0]
tidied up bob    [70, 80, 0]
two of the three machines with alice's row are down
has read         [70, 80, 0] {}
intent on bob    [70, 80, 0] {'bob': ('t2', 70)}
aborted          [70, 80, 0] {'bob': ('t2', 70)}
tidied up bob    [70, 80, 0] {}
tidied up alice  [70, 80, 0] {}
two at once: {'t1 and t2': 21, 't1': 249, 't2': 654}
wrong totals: 0 of 924
```

## At work: what changes for your program

A distributed SQL database speaks the language of PostgreSQL or MySQL, and so the first program runs at once. What you have learned here tells you which habits you have to change.

### Be ready to begin again

The function `in_transaction` from [Isolation](/distributed-systems/transactions/isolation/) does this: it catches the error 40001, waits a little, and runs the whole transaction once more. With one PostgreSQL you could perhaps do without it. Here you can't.

We let 20 programs make transfers on a CockroachDB with three nodes, for four seconds each time:

| How a transfer is written | Accounts | Transfers per second | Had to begin again |
| --- | --- | --- | --- |
| read, calculate in Python, write | 1,000 | 691 | 22 times, for 2,765 transfers |
| the same | 20 | 322 | 644 times, for 1,290 |
| the same | 2 | 12 | 191 times, for 49 |
| one single `UPDATE` | 2 | 445 | never |

With many accounts, nobody notices anything. With two, everybody stands in everybody's way, and more machines don't help, because it is always the same row.

### Say it in one statement

The last line of the table did the same work as the one above it, in this form:

```sql
UPDATE accounts
SET balance = balance + CASE name WHEN 'alice' THEN -30 ELSE 30 END
WHERE name IN ('alice', 'bob');
```

Nothing is calculated on your side, so there is no journey between the reading and the writing. And if somebody else was faster, the database begins again by itself, next to the data. That makes 445 transfers a second out of 12. "Alice must have enough money" can be said there too, as a rule of the table: `CHECK (balance >= 0)`.

If one row really is changed by everybody, such as "sold today", then cut it into 20 rows, add to a random one of them, and add them up when you read. You know this trick from [the counters](/distributed-systems/replication/crdts/).

### Read a little in the past

A report over all accounts meets many intents, and waits for each of them. If the state of ten seconds ago is good enough, say so. In CockroachDB:

```sql
SELECT sum(balance) FROM accounts AS OF SYSTEM TIME '-10s';
```

Nobody writes in the past any more. So the report waits for nobody, nobody has to begin again because of it, and every copy can answer, also the one in your own region. That is the last line of the table in Step 7.

### Which level do you get?

| Database | If you say nothing | Can the two doctors go home? |
| --- | --- | --- |
| Spanner, CockroachDB | serializable | no |
| TiDB | snapshot (it says "repeatable read") | yes |
| Aurora DSQL | snapshot, and nothing else | yes |
| YugabyteDB | depends on the version and how it was installed: read committed or snapshot | yes |

If the answer is yes, you need the [repairs](/distributed-systems/transactions/isolation/) that you know: a common row, or a rule of the table.

## Pitfalls at work

The steps above count journeys when all leaders are in one place. This section moves the rows home, each to the region of its customer, which is what these databases are bought for. Then some journeys are easy to see and others are hidden. Each heading is a question that somebody with experience asks of any statement on such a database. Ask it of your own first. Then read what it finds.

All numbers are measured, on the nine machines of [Step 7](#step-7-count-the-journeys) and with the same distances. This time each row lives in the region that is written in its first column. In CockroachDB such a table is called `REGIONAL BY ROW`. The program is in Europe.

### Which rows does this transaction touch, and where does each of them live?

**It shows itself like this.** A bank has moved every account to the continent of its owner, and the average transfer now takes 7 milliseconds. The dashboard is green. Support has forty complaints from the same few customers about a transfer page that hangs. All of them send money to relatives overseas.

| A transfer, written as two `UPDATE`s and a commit | Milliseconds |
| --- | --- |
| both accounts in Europe | 3 |
| one in Europe, one in the east of the USA | 139 |
| both in the east of the USA | 199 |
| one in Europe, one in the west of the USA | 273 |
| one in the east, one in the west | 363 |
| twelve statements, all in Europe | 14 |
| twelve statements, six of them on the account in the east | 477 |

Read the first two lines. One row far away costs two long journeys: the statement that touches it, and the commit, which now has to reach both regions. It doesn't help to write the transfer as a single statement. We measured 140 for that. The rules of Step 7 still hold. They now have to be counted for each row.

And look at what the average does. If 97 transfers in 100 stay on one continent and 3 don't, the average is 0.97 × 3 + 0.03 × 139, which is 7 milliseconds. No customer ever waits 7. Most wait 3, and a few wait 139 or, with a chattier program, 477, and they are the same people every time. An average over fast and slow requests describes nobody. Look at the slowest hundredth, and split the numbers by "one region" and "more than one".

**What to do.**

1. **Keep together what changes together.** [Step 8](#step-8-the-key-decides-where-a-row-lives) said it for ranges. It holds for regions. An order and its items live with the customer.
2. **Say the region when you know it.** The next question shows what it costs if you don't.
3. **Fewer statements on the far row.** Each one is a journey. From 477 to 139 there is only a better program.
4. **Or don't cross in one transaction at all.** Take the money from Ann's account and write it to a row "on its way", in her region, in 3 milliseconds. A second transaction, in Bob's region, takes it from there. That is a [saga](/distributed-systems/transactions/sagas/) with two steps, and "on its way" is a place that a report can add up. Ann gets her answer at once. The price is that for a moment the money is in neither account, and that your program has to finish the second step.

**The question:** "which regions does this transaction have to reach before it can say yes, and how often?"

### What does the database have to ask in other regions before it can say yes?

**It shows itself like this.** A sign-up form in Europe takes 150 milliseconds to save one row. The row is stored in Europe, the program is in Europe, and no transaction touches anything else. A colleague says that the database is simply slow.

Some journeys are in no statement of yours. The database makes them to keep a promise that you asked for when you made the table.

| From Europe | Milliseconds | Why |
| --- | --- | --- |
| add a note with a random key | 2 | nothing to ask |
| add a person with a name as the key | 150 | a name may exist only once *in the world*, so every region is asked |
| read a person in Europe by name | 1 | found at home |
| read a person in the east by name | 149 | not at home, so all other regions are asked, and the farthest one sets the time |
| read a name that doesn't exist | 149 | the same |
| read a person in the east, with the region | 66 | one journey, to the right place |
| read the same person as of some seconds ago | 2 | a copy at home can answer |
| add an order that points to a product, products live in the east | 68 | is there such a product? The east is asked |
| the same without the reference | 2 | |
| the same, with products as a table for all regions | 1 | every region has a copy that may answer |

Three promises cost a journey here. *Unique* means unique everywhere. A *reference* to another table means a look into that table, where it lives. And a row that is asked for *without its region* has to be searched for. The database tells you if you ask it. In front of the slow statement, write `EXPLAIN`. For the insert it prints a line `uniqueness check`. For the read by name it shows two searches, first Europe and then the other two regions together.

**What to do.** A key that is drawn at random needs no check, because nobody else can have drawn it. If "unique within a region" is enough, make the region a part of the rule. If it must be unique in the world, as an e-mail address at sign-up must be, then pay the 150 milliseconds knowingly, once for each customer, and not in something that happens on every click. For tables that everybody reads and that rarely change, such as products or prices, ask for a copy that answers in every region. CockroachDB calls that a `GLOBAL` table. It has its own price: a *change* to a product took 841 milliseconds in our measurement.

**The question:** "which promise of this table can only be kept by asking somewhere else?"

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A shop has its orders in the region of each customer and one table of vouchers in the USA. In Europe, every order with a voucher takes 70 milliseconds longer than one without. A voucher is used up by the order that takes it.</summary>

*What has to be asked elsewhere?* The voucher. But this one is not only read: it is changed, so a copy in every region doesn't help, and would make the change very slow. Now the first question applies: *which rows does the transaction touch?* An order in Europe and a voucher in the USA. Either the voucher lives where its customer lives, which is possible if a voucher belongs to one customer. Or the order doesn't wait for it: the order is saved with "voucher asked for", and a second step uses up the voucher and confirms or corrects the price. Which of the two is right depends on whether a voucher has one owner.

</details>

<details class="check" markdown="1">
<summary>A team shows that their database answers in 10 milliseconds on average, and wants to promise "under 50 milliseconds" in a contract. Rows live in three regions. One request in twenty touches two of them.</summary>

Ask for the slowest twentieth and not for the average. The 10 is made of nineteen requests that take 3 milliseconds and one that takes 140: 0.95 × 3 + 0.05 × 140. Nobody waits 10. The promise would be broken for one request in twenty, and always for the same customers. Split the measurement by "one region" and "two", promise a number for each, or change the slow kind so that it answers at home and finishes elsewhere afterward.

</details>

<details class="check" markdown="1">
<summary>A page for support staff looks up a customer by e-mail address. In the office in Ireland it takes 150 milliseconds for some customers and 1 for others, and nobody can say which will be slow.</summary>

*What has to be asked elsewhere?* The address is not the key, and the page doesn't know the region. The database looks at home first. That is the 1. If the customer lives elsewhere, it asks all other regions and waits for the farthest. That is the 150. The slow ones are simply the customers of other continents. If the page may show data that is a few seconds old, let it read in the past, and a copy in Ireland answers for everybody. If not, keep a small table for all regions that maps the address to the region, and read the customer with the region.

</details>

## Where it shows up

- **Google Spanner** is the ancestor, with clocks in every data center that know how wrong they are.
- **CockroachDB** and **YugabyteDB** speak the language of PostgreSQL, and run on ordinary machines with ordinary clocks.
- **TiDB** speaks the language of MySQL, and has one place that hands out the times.
- **Aurora DSQL** runs in several regions at once, checks only at the commit, and locks nothing. There, "begin again" is the normal way to handle a conflict.
- **FoundationDB** has no SQL. It is a store with transactions, and others build their databases on top of it, among them Apple and Snowflake.

Vitess and Citus are close relatives with a different aim. They spread an ordinary MySQL or PostgreSQL over many machines. Transactions within one piece are as you know them. Across pieces, they promise less.

## The papers

{% include paper.html id="corbett-2012" %}

{% include paper.html id="thomson-2012" %}

{% include paper.html id="taft-2020" %}

## Limits

- **There is a floor under every commit.** It has to reach a second machine. If that machine is on another continent, you wait for another continent.
- **Everybody on one row.** This gets slower here than on a single machine, not faster. Change the plan for the data: more rows, fewer readers before the write, one statement.
- **The last range.** A key that only goes up sends all new rows to one machine. This is the [hot spot](/distributed-systems/scaling/partitioning/) that you know.
- **More of everything.** Three or five copies, many machines, and fewer people who know their way around than with PostgreSQL.
- **Our program is a toy.** It has no real Raft, one counter as a clock, no range that moves from one machine to another, and no lost messages. Each of these has its own page, and the order in which they fit together is what you have built here.

## Check yourself

<details class="check">
<summary>A transaction writes to keys in two ranges. Count the consensus groups involved in committing it, and say what each does.</summary>
<p>At least two, one per range, each replicating that range's write intents. The transaction's commit record is also a consensus write, stored in one of those groups or a third. Because all of them have several copies, the loss of one machine never leaves the transaction in doubt.</p>
</details>

<details class="check">
<summary>A reader finds a write intent on a key. What must it do before it knows which value to return?</summary>
<p>Look into the record of the transaction that owns the intent. If it was committed at or before the reader's time, the new value counts. If it was aborted, the old one counts. If there is no decision yet, the reader waits. It must not simply take the old value, because the transaction may still turn out to be committed at an earlier time than the reader's.</p>
</details>

<details class="check">
<summary>Your three replicas are in Virginia, Frankfurt and Singapore. Roughly what is the minimum latency of a single-range write, and why?</summary>
<p>About one round trip from the leader to the nearest other replica, since a majority of three is two. With the leader in Virginia, that is the Virginia to Frankfurt round trip: 65 ms for the light, and around 90 ms on usual cables. No software change can remove it.</p>
</details>

<details class="check">
<summary>How does a deterministic database avoid two-phase commit?</summary>
<p>All replicas agree on the order of transaction requests before executing them. Since every replica runs the same deterministic transactions in the same order, they all reach the same outcome without having to vote on it afterwards.</p>
</details>

<details class="check">
<summary>A table has 3,000 ranges, each replicated three times across 30 machines. One machine dies. Roughly how many consensus groups are affected, and does any of them lose data or stop?</summary>
<p>There are 9,000 replicas over 30 machines, about 300 per machine, so about 300 groups lose one member, and any of them that had its leader there holds an election. Each still has two of three replicas, a majority, so none loses data and none stops for longer than an election. The system then creates new third replicas elsewhere.</p>
</details>

<details class="check">
<summary>A colleague moves an application from PostgreSQL to a distributed SQL database. Tests are fine. On the first day of the sale, one page fails with the error 40001. What has happened, and what do you change?</summary>
<p>Many customers want the same row at the same time, for example the stock of the product on sale. All but one of them are refused, and are supposed to begin again, but the program doesn't know how. First repair: catch the error and run the whole transaction again, from the first line. Second repair: take the pressure off the row, with a single <code>UPDATE … SET stock = stock - 1 WHERE stock &gt; 0</code>, or by cutting the stock into several rows.</p>
</details>

<details class="check">
<summary>Your program runs in Europe, and the leaders are in the USA. For each click it sends 12 statements, one after the other, and one commit. A journey takes 90 ms. How long does a click take, and which two changes would you suggest first?</summary>
<p>13 journeys of 90 ms, about 1.2 seconds. First: fewer journeys, by combining statements, or by running the whole transaction in a small service next to the leader. Then it is one journey across the ocean. Second: let the rows of the European customers live in Europe. More or bigger machines change nothing.</p>
</details>

<details class="check">
<summary>At which moment has the money moved: when the last intent is saved, when the record says "committed", or when the intents have been turned into normal values?</summary>
<p>When the record says "committed". Before that, everything can still be taken back. After it, readers count the new values, even if nobody has tidied up yet. It is one word in one place, and that is why a transfer over two ranges can happen in one moment.</p>
</details>
