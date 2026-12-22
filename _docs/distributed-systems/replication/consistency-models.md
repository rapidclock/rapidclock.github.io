---
title: Consistency Models
description: What a reader is allowed to see when data is copied across machines. Linearizability, causal and eventual consistency explained as contracts, with a checker you can run on small histories.
kind: concept
level: Intermediate
time: 20 min
prereqs:
  - /distributed-systems/replication/leader-follower/
next:
  - /distributed-systems/replication/cap-and-pacelc/
  - /distributed-systems/consensus/the-problem/
papers:
  - herlihy-1990
  - vogels-2009
---

## The problem

You write `x = 1` and get "ok". You read `x` and get `0`. Is the database broken?

It depends on what the database promised. A replicated store can show you stale data and still be working exactly as designed. A **consistency model** is the contract: it says which results a client may see when operations overlap and copies lag. You cannot judge a system, or build on it, until you know which contract it offers.

## Building the idea

### Step 1: The strongest contract: behave like one copy

**Linearizability** says the system must act as if there were a single copy of the data, and every operation took effect at one instant somewhere between the moment the client sent it and the moment the client got the answer.

Two consequences follow:

- Once a write has returned, every later read sees it.
- Once any reader has seen a new value, no later reader sees the old one.

The replicas, the lag and the failovers are still there. The client just can never catch the system showing them.

### Step 2: How to check a history

Draw each operation as a bar from its start to its end. Then try to place one dot inside each bar, the instant it "took effect", so that reading the dots left to right gives a sensible story for a single variable.

```text
A: |------ write 1 ------|
B:    |- read 1 -|
C:                  |- read 0 -|
```

A's write is in progress the whole time. B read 1, so the write's dot must be before B's dot. C started after B finished and read 0, so the write's dot must be after C's dot. It cannot be both. **This history is not linearizable**: the value went back in time.

Change C's result to 1 and the puzzle has a solution.

### Step 3: Weaker contracts

Each step down gives up something and gets cheaper.

| Model | The promise | What you can still see |
| --- | --- | --- |
| **Linearizable** | Acts like one copy, in real time. | Nothing surprising. |
| **Sequential** | Everyone sees the same order, and each client's own operations stay in order. | That order may lag behind real time, so stale reads. |
| **Causal** | You never see an effect without its cause. | Two clients may see unrelated writes in different orders. |
| **Eventual** | If writes stop, all copies converge. | Almost anything in the meantime. |

### Step 4: Guarantees for one client's session

Two smaller promises fix the most annoying problems of lagging replicas:

- **Read your writes.** After you write something, you always see it.
- **Monotonic reads.** Once you have seen a value, you never see an older one.

They are cheap to provide and cover most of what users notice.

### Step 5: Why not always choose the strongest?

Linearizability needs the replicas to coordinate before answering. That costs a network round trip on every operation, and during a partition some replicas must refuse to answer at all. The next page, [CAP](/distributed-systems/replication/cap-and-pacelc/), is about that price.

So choose per operation. Claiming a username or taking a lock needs linearizability. A count of likes is fine with eventual consistency.

### Step 6: Two words that get confused

**Serializability** is about transactions: several operations grouped together must appear to run one group at a time. It says nothing about real time. **Linearizability** is about single operations and real time. A database that gives both is called **strictly serializable**. The [transactions stage](/distributed-systems/transactions/isolation/) picks this up.

## What people get wrong

- **"Consistent" has one meaning.** It has at least three. In ACID it means the data obeys your rules. In CAP it means linearizable. In "eventually consistent" it means the copies converge. Ask which one before agreeing with any sentence that uses the word.
- **"Eventual consistency means a short delay."** The definition has no time bound, and no guarantee at all while writes continue. In practice the delay is usually milliseconds, and "usually" is the part that hurts.
- **"Linearizable means every replica is up to date."** Replicas can lag as much as they like. The promise is that no client can *observe* the lag, which is achieved by coordinating before answering.
- **"Strong consistency is a property of the database."** It is a property of each operation as configured. The same store may give linearizable writes and stale reads, and one flag on a query can change the contract.
- **"If a write returned an error, it did not happen."** A timeout tells you nothing. Under linearizability the write either took effect at some instant or never will, and the client must find out which by reading.
- **"Weaker models are for systems that do not care about correctness."** They are for operations where a stale answer is cheap and waiting is expensive. Choosing per operation is the skill.

## Try it yourself

{% include viz.html type="linearizability" %}

Three clients on three lanes, with operations drawn as bars along a time axis.

1. Load the **stale read** example. Press **Check**. The checker tries to place a dot in each bar and shows where it gets stuck.
2. Change the last read's value so the history becomes legal.
3. Move a bar so that two operations overlap: click it (or press **Select next bar**), then press **Start earlier** or **End later**. Overlapping operations may take effect in either order, so more histories become legal.
4. Load **read your writes violated** and decide whether it is linearizable before pressing Check.

## Build it by hand

You will build a linearizability checker: a function that takes a recorded history of operations on one register (a single stored value) and says whether one copy of the data could have produced it. This is what Jepsen-style tests do, in miniature.

### Build 1: Record what clients saw

The checker never looks inside the system. Its only input is what each client did and when: the operation, the value written or returned, the time the client sent it and the time the answer came back.

```python
class Op(NamedTuple):
    client: str
    kind: str  # "write" or "read"
    value: int
    start: int  # when the client sent it
    end: int  # when the client got the answer
```

A `NamedTuple` is a tuple whose fields have names. For a read, `value` is what came back. The interval from `start` to `end` is the window in which the operation could have taken effect.

### Build 2: Try an order

A history is linearizable if you can line the operations up in some single order that satisfies two rules. The brute-force way to find one is to try every order. `permutations` yields each possible arrangement of the list.

```python
def linearizable(history: list[Op], initial: int = 0) -> list[Op] | None:
    """Return a valid order if one exists. Brute force: fine for a handful of ops."""
    for order in permutations(history):
```

### Build 3: The real-time rule

First rule: the order may not contradict the clock. If operation `b` had finished before `a` even started, then `b` cannot be placed after `a`.

```python
        # Real-time rule: if b finished before a started, b cannot come after a.
        if any(b.end < a.start for i, a in enumerate(order) for b in order[i + 1 :]):
            continue
```

The check scans every pair where `b` sits later in the candidate order than `a`, and throws the candidate out if `b` ended before `a` began. Operations whose intervals overlap pass either way round. That freedom is what "concurrent" means here.

### Build 4: The register rule

Second rule: replayed one at a time, the operations must behave like a plain variable. A write sets it. A read must return what is currently in it.

```python
        current, legal = initial, True
        for op in order:
            if op.kind == "write":
                current = op.value
            elif op.value != current:
                legal = False
                break
        if legal:
            return list(order)
    return None
```

The first order that passes both rules is returned as proof. If none does, no explanation exists and the history is not linearizable.

### Build 5: Three histories

```python
def report(name: str, history: list[Op]) -> None:
    order = linearizable(history)
    if order is None:
        print(f"{name}: NOT linearizable")
    else:
        story = ", ".join(f"{op.client} {op.kind} {op.value}" for op in order)
        print(f"{name}: linearizable as [{story}]")

write = Op("A", "write", 1, start=0, end=10)
report("read sees the write early", [write, Op("B", "read", 1, 2, 4), Op("C", "read", 1, 12, 14)])
report("value goes back in time  ", [write, Op("B", "read", 1, 2, 4), Op("C", "read", 0, 5, 7)])
report("stale read after the ack ", [write, Op("C", "read", 0, 12, 14)])
```

The first passes: reader B overlaps the write and may see it early. The second fails: B has already seen 1, and C starts after B finished yet sees 0, so the value went backwards. The third fails: the write had been acknowledged before C began.

### Check it

- Results must be: linearizable, not, not.
- A history with only writes is always linearizable. So is any history where all operations overlap, as long as every read returns the initial value or a value some write wrote.
- Break it on purpose: delete the real-time check. All three histories now pass. What is left is a weaker model called serializability-style ordering, where some order must exist but it need not respect the clock.

### Take it further

1. Brute force tries n! orders, which is hopeless past ten operations. Rewrite it as a depth-first search that only ever picks, as the next operation, one whose start is before every remaining operation's end. This is the Wing and Gong algorithm behind real checkers.
2. Support operations that never returned (`end` is infinity): they may have taken effect at any point after `start`, or not at all.
3. Generate histories by running many threads against a real system, such as a dictionary guarded by a lock, and one deliberately broken version. Your checker should pass the first and catch the second.

## In code

A brute-force checker. It tries every order of the operations, keeps the orders that respect real time, and tests whether any of them is a legal story for one variable. This is the same search that tools like Jepsen run, with smarter pruning.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
linearizable(history):
    for each ordering of the operations:
        skip it if some op is placed before another
            that had already finished when it started
        replay the ordering on a single variable
        if every read returns the current value:
            return this ordering
    return none
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import permutations
from typing import NamedTuple


class Op(NamedTuple):
    client: str
    kind: str  # "write" or "read"
    value: int
    start: int  # when the client sent it
    end: int  # when the client got the answer


def linearizable(history: list[Op], initial: int = 0) -> list[Op] | None:
    """Return a valid order if one exists. Brute force: fine for a handful of ops."""
    for order in permutations(history):
        # Real-time rule: if b finished before a started, b cannot come after a.
        if any(b.end < a.start for i, a in enumerate(order) for b in order[i + 1 :]):
            continue
        current, legal = initial, True
        for op in order:
            if op.kind == "write":
                current = op.value
            elif op.value != current:
                legal = False
                break
        if legal:
            return list(order)
    return None


def report(name: str, history: list[Op]) -> None:
    order = linearizable(history)
    if order is None:
        print(f"{name}: NOT linearizable")
    else:
        story = ", ".join(f"{op.client} {op.kind} {op.value}" for op in order)
        print(f"{name}: linearizable as [{story}]")


if __name__ == "__main__":
    write = Op("A", "write", 1, start=0, end=10)
    report("read sees the write early", [write, Op("B", "read", 1, 2, 4), Op("C", "read", 1, 12, 14)])
    report("value goes back in time  ", [write, Op("B", "read", 1, 2, 4), Op("C", "read", 0, 5, 7)])
    report("stale read after the ack ", [write, Op("C", "read", 0, 12, 14)])
```

</div>
</div>

Output:

```text
read sees the write early: linearizable as [A write 1, B read 1, C read 1]
value goes back in time  : NOT linearizable
stale read after the ack : NOT linearizable
```

## Where it shows up

- **etcd** and **Google Spanner** offer linearizable operations by default.
- **ZooKeeper** linearizes writes, but a plain read may be stale. You call `sync` first when you need a fresh one. Many bugs have come from not knowing this.
- **DynamoDB** lets you choose per read between eventually consistent and strongly consistent.
- **Amazon S3** was eventually consistent for overwrites until December 2020, when it became strongly consistent for all reads after writes. That change is behind a whole [family of newer systems](/distributed-systems/frontier/object-storage/).
- **DNS** and **CDNs** are eventually consistent, with staleness measured in minutes.
- **Jepsen**, the testing project, records real client histories under injected faults and runs a checker like the one above.

## The papers

{% include paper.html id="herlihy-1990" %}

{% include paper.html id="vogels-2009" %}

## Limits

- **"Strong consistency" is not a defined term.** Vendors use it for several different models. Ask which one, and ask what happens during a network partition.
- **Linearizability costs latency.** At least one round trip to a majority of replicas, on every operation that needs it.
- **Weak models push work to you.** With eventual consistency the application must cope with stale reads and conflicting writes. That is real engineering effort, often underestimated.
- **Checking is expensive.** The brute-force search above grows factorially. Real checkers handle thousands of operations with clever pruning, and the general problem is still NP-complete.

## Check yourself

<details class="check">
<summary>A write of x = 5 starts at time 0 and returns at time 10. A read that starts at time 3 and ends at time 6 returns the old value. Is that allowed under linearizability?</summary>
<p>Yes. The read overlaps the write, so the write's effect may be placed after the read's. Only a read that starts after time 10 is required to see 5.</p>
</details>

<details class="check">
<summary>Client B reads x = 5. Then client C, starting after B has finished, reads the old value. Both overlap a slow write of 5. Why is this not linearizable?</summary>
<p>B's read forces the write to take effect before B's read. C's read forces it to take effect after C's read. C's read comes entirely after B's, so no single instant for the write satisfies both.</p>
</details>

<details class="check">
<summary>Which model is enough for each of these: a "seen by" counter on a post, and reserving a unique username?</summary>
<p>The counter is fine with eventual consistency: a slightly stale number harms nobody. The username needs linearizability, because two people must not both be told the same name is free.</p>
</details>

<details class="check">
<summary>You post a comment, refresh, and the comment is missing. You refresh again and it is there. Which session guarantee was violated on the first refresh, and would it have been a violation of eventual consistency?</summary>
<p>Read your writes: you failed to see your own write. Eventual consistency was not violated. It promises only that the copies converge once writes stop, and they did. This is why session guarantees are worth having on top of an eventually consistent store.</p>
</details>

<details class="check">
<summary>A write of x = 7 is sent, and the client's connection drops before any reply. Later, one reader sees 7. Under linearizability, what must every reader that starts after that one see?</summary>
<p>7, or the result of some later write. Once any read has returned the new value, the write's instant of taking effect lies before that read, so no later operation may observe the older value. A system that showed 7 and then the old value again would not be linearizable.</p>
</details>
