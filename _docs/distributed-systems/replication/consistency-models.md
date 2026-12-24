---
title: Consistency Models
description: What a reader is allowed to see when data is copied across machines. Linearizability, causal and eventual consistency explained as contracts, with a checker you can run on small histories.
kind: concept
level: Intermediate
time: 50 min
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

Think of a group chat whose messages are copied to several servers. Each reader is connected to one of them. Each contract below gives up something that the one above it promises, and gets cheaper.

**Sequential.** Everybody watches the same film, and some of them are a few scenes behind. All readers see the messages in the same order, and you never miss what you did yourself. But while Bob reads the newest message, Carol may still be at yesterday's. Bob calls her and says "have you seen it?", and she has not. A linearizable system does not allow that phone call.

**Causal.** You never see an effect without its cause. Bob asks "Where do we eat?" and Alice, who has read this, answers "At the pizza place". Nobody may see the answer without the question. But at the same time Dave wrote "Happy birthday!", and he had seen neither of the two. So one reader may see his message first and another one last. There is no single film any more, only this rule: what somebody had seen before they wrote comes before what they wrote.

**Eventual.** When nobody writes any more, all copies become equal in the end. That is all. On the way there, Carol may see the pizza place, then the question, then for a moment neither of them.

| May this happen? | Linearizable | Sequential | Causal | Eventual |
| --- | --- | --- | --- | --- |
| Bob has seen the new message. A minute later Carol has not | no | yes | yes | yes |
| Two readers see two unrelated messages in different orders | no | no | yes | yes |
| Carol sees the answer, but not the question | no | no | no | yes |

### Step 4: Guarantees for one client's session

Two smaller promises fix the most annoying problems of lagging replicas:

- **Read your writes.** After you write something, you always see it.
- **Monotonic reads.** Once you have seen a value, you never see an older one.

They cover most of what users notice, and they are cheap. The client remembers how far it has seen or written, and does not accept an answer from a copy that is behind that. You built this on [the last page](/distributed-systems/replication/leader-follower/).

### Step 5: Choose for each operation

Linearizability needs the replicas to coordinate before one of them answers. That costs a trip over the network, and while the network is broken some replicas must refuse to answer at all. The next page, [CAP](/distributed-systems/replication/cap-and-pacelc/), is about that price. So you do not buy it for everything. You ask three questions about each operation:

1. **Who must see the change?** If it is only the person who made it, "read your writes" is enough.
2. **From when on?** If "a few seconds later" harms nobody, eventual is enough. If an old answer must at least make sense, you want causal. If everybody must see it from the moment when it was confirmed, that is linearizable.
3. **Does somebody act on what they read, and would it hurt if two people did?** Then no read is good enough.

The third one needs a second look, because it surprises almost everybody. Ann and Bob want the same username.

```text
Ann reads the name:   free
Bob reads the name:   free
Ann writes:           it is Ann's      "ok"
Bob writes:           it is Bob's      "ok"
```

This is perfectly linearizable. One single copy of the data would have given the same answers. Both reads were true, and both were old when they were used. You know this from the very first page of the track: check, then act, and a gap in between. The cure is the same as there. The check and the write must be **one step**, "create this name, but only if it does not exist", and one place must carry it out. Linearizable is what you want that one place to be. It is not a replacement for the one step.

### Step 6: Two words that get confused

**Serializability** is about transactions: several operations grouped together must appear to run one group at a time. It says nothing about real time. **Linearizability** is about single operations and real time. A database that gives both is called **strictly serializable**. The [transactions stage](/distributed-systems/transactions/isolation/) picks this up.

## What people get wrong

- **"Consistent" has one meaning.** It has at least three. In ACID, a list of four promises that databases make about transactions, it means the data obeys your rules. In CAP it means linearizable. In "eventually consistent" it means the copies converge. Ask which one before agreeing with any sentence that uses the word.
- **"Eventual consistency means a short delay."** The definition has no time bound, and no guarantee at all while writes continue. In practice the delay is usually milliseconds, and "usually" is the part that hurts.
- **"Linearizable means every replica is up to date."** Replicas can lag as much as they like. The promise is that no client can *observe* the lag, which is achieved by coordinating before answering.
- **"Strong consistency is a property of the database."** It is a property of each operation as configured. The same store may give linearizable writes and stale reads, and one flag on a query can change the contract.
- **"If a write returned an error, it did not happen."** A timeout tells you nothing. Under linearizability the write takes effect at some instant, or never. If you read afterwards and see the new value, you know. If you see the old value, you know nothing, because the write may still be on its way and arrive a second later.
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
from itertools import permutations
from typing import NamedTuple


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
def find_order(history: list[Op], real_time: bool = True) -> list[Op] | None:
    """An order that explains what the clients saw. Fine for a handful of ops."""
    for order in permutations(history):
```

`real_time` is a switch for the last build. Until then it stays on.

### Build 3: The real-time rule

First rule: the order may not contradict the clock. If operation `b` had finished before `a` even started, then `b` cannot be placed after `a`.

```python
        # If b had finished before a started, b cannot come after a.
        if any(
            b.end < a.start and (real_time or a.client == b.client)
            for i, a in enumerate(order)
            for b in order[i + 1 :]
        ):
            continue
```

The check scans every pair where `b` sits later in the candidate order than `a`, and throws the candidate out if `b` ended before `a` began. Operations whose intervals overlap pass either way round. That freedom is what "concurrent" means here.

### Build 4: The register rule

Second rule: replayed one at a time, the operations must behave like a plain variable that begins at 0. A write sets it. A read must return what is currently in it.

```python
        current, legal = 0, True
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
    order = find_order(history)
    if order is None:
        print(f"{name}: NOT linearizable")
    else:
        story = ", ".join(f"{op.client} {op.kind} {op.value}" for op in order)
        print(f"{name}: linearizable as [{story}]")
```

```python
write = Op("A", "write", 1, start=0, end=10)
early = [write, Op("B", "read", 1, 2, 4), Op("C", "read", 1, 12, 14)]
back = [write, Op("B", "read", 1, 2, 4), Op("C", "read", 0, 5, 7)]
stale = [write, Op("C", "read", 0, 12, 14)]
report("read sees the write early", early)
report("value goes back in time  ", back)
report("stale read after the ack ", stale)
```

The first passes: reader B overlaps the write and may see it early. The second fails: B has already seen 1, and C starts after B finished yet sees 0, so the value went backwards. The third fails: the write had been acknowledged before C began.

### Build 6: One rung down

What is sequential consistency, exactly? Look at the rule from Build 3 once more. With `real_time` off, it applies only if both operations come from the *same* client. Your own actions stay in order. Whether something of yours came before something of mine, on the clock, does not matter any more.

```python
own = [write, Op("A", "read", 0, 12, 14)]
ann, bob = 1, 2  # 0 means the name is free
username = [
    Op("Ann", "read", 0, 0, 2),
    Op("Bob", "read", 0, 1, 3),
    Op("Ann", "write", ann, 4, 6),
    Op("Bob", "write", bob, 7, 9),
    Op("Ann", "read", bob, 10, 11),
]
print("                               linearizable  sequential")
for name, history in (
    ("read sees the write early", early),
    ("value goes back in time", back),
    ("stale read of somebody else", stale),
    ("A does not see its own write", own),
    ("one username, two owners", username),
):
    strong = find_order(history) is not None
    weaker = find_order(history, real_time=False) is not None
    print(f"{name:30} {strong!s:13} {weaker}")
```

One word in a rule, and the contract has changed. Now somebody else's stale read passes. Missing your *own* write still fails, because that would put your own actions in the wrong order.

And the last line: one username, two owners, and both contracts are satisfied. Remember this one when somebody tells you that a stronger database will solve the problem.

### Check it

- The first three results must be: linearizable, not, not.
- A history with only writes is always linearizable. So is any history where all operations overlap, as long as every read returns the initial value or a value some write wrote.
- Break it on purpose: delete the whole check from Build 3, the `if any(…): continue`. Now every history in the table passes, even the one where A does not see its own write. A contract that forbids so little is of no use to anybody.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Think ahead.** Trying all orders is hopeless with more than ten operations. Write a search that builds the order one operation at a time, and tries as the next one only operations that start *no later* than the earliest end among the remaining ones. This is the idea of Wing and Gong, behind real checkers. (The same verdict as brute force on 3,000 random histories, and 200 operations take a blink, with an old read among them or without)
2. **Writes without an answer.** A sends a write and never hears back. It may take effect at any later time, or never. Set its end to `float("inf")`, a number larger than every other, and try both. Can A look and see the old value, and B see the new one later? (Yes, that is possible. The new one first and the old one later is not)
3. **Catch a real system.** Let three threads write and read a value that is protected by a lock, and record what they see. Then replace it with two copies, where the second one gets every write 5 ms later and each read picks one of them. (The first is never caught, the second almost always)

<details class="check" markdown="1">
<summary>Solution 1: search with thinking ahead</summary>

```python
# Goes below the program from "In code".
import random


def search(history: list[Op]) -> list[Op] | None:
    tried: set[tuple[frozenset[int], int]] = set()

    def go(left: frozenset[int], current: int) -> list[Op] | None:
        if not left:
            return []
        if (left, current) in tried:
            return None  # we have been here before, and it led nowhere
        first_end = min(history[i].end for i in left)
        for i in sorted(left):
            op = history[i]
            if op.start > first_end:
                continue  # another one had finished before this one began
            if op.kind == "read" and op.value != current:
                continue  # a dead end, so do not look any further here
            rest = go(left - {i}, op.value)
            if rest is not None:
                return [op, *rest]
        tried.add((left, current))
        return None

    return go(frozenset(range(len(history))), 0)


def random_history(rng: random.Random, size: int) -> list[Op]:
    history = []
    for i in range(size):
        start, took = rng.randint(0, 20), rng.randint(0, 8)
        kind, value = rng.choice(["read", "write"]), rng.randint(0, 2)
        history.append(Op(f"c{i}", kind, value, start, start + took))
    return history


if __name__ == "__main__":
    rng, same, possible = random.Random(3), 0, 0
    for _ in range(3000):
        history = random_history(rng, rng.randint(1, 5))
        slow, fast = find_order(history), search(history)
        same += (slow is None) == (fast is None)
        possible += slow is not None
    print(f"same verdict on {same} of 3000, and {possible} are linearizable")
    long = []
    for i in range(0, 1000, 10):  # the write and the read overlap each time
        long += [Op("A", "write", i, i, i + 8), Op("B", "read", i, i + 2, i + 9)]
    print("200 operations:", "linearizable" if search(long) else "NOT")
    long[-1] = long[-1]._replace(value=0)  # the last read finds a very old value
    print("one old read:  ", "linearizable" if search(long) else "NOT")
```

```text
same verdict on 3000 of 3000, and 1289 are linearizable
200 operations: linearizable
one old read:   NOT
```

The two versions of `continue` cut off whole branches. Brute force notices only at the end that an order was wrong from its second operation on. For 200 operations it would have to try more orders than there are atoms in the universe.

`tried` is just as important, although you notice it only when something is wrong. If the history is fine, the search soon finds an order and stops. If it is *not*, the search has to go through everything, and comes to the same place on many ways: the same operations left, the same value stored. Without the memory, three clients and one old read among 60 operations keep it busy for almost a minute, and each further operation makes it much worse. A checker that hangs exactly when there is something to find is of no use.

</details>

<details class="check" markdown="1">
<summary>Solution 2: writes without an answer</summary>

```python
# Goes below the program from "In code".
from itertools import combinations

NEVER = float("inf")  # larger than every number


def find_with_pending(history: list[Op]) -> list[Op] | None:
    done = [op for op in history if op.end != NEVER]
    pending = [op for op in history if op.end == NEVER]
    for count in range(len(pending) + 1):
        for landed in combinations(pending, count):
            order = find_order(done + list(landed))
            if order is not None:
                return order
    return None


if __name__ == "__main__":
    lost = Op("A", "write", 7, 0, NEVER)
    for name, first, second in (
        ("nobody ever sees the 7", 0, 0),
        ("everybody sees the 7", 7, 7),
        ("A looks and sees 0, later B sees 7", 0, 7),
        ("A sees 7, later B sees 0", 7, 0),
    ):
        reads = [Op("A", "read", first, 10, 11), Op("B", "read", second, 20, 21)]
        order = find_with_pending([lost, *reads])
        print(f"{name:36}", "possible" if order else "NOT possible")
```

```text
nobody ever sees the 7               possible
everybody sees the 7                 possible
A looks and sees 0, later B sees 7   possible
A sees 7, later B sees 0             NOT possible
```

The third line is the important one. After a timeout, A looks, sees the old value, and concludes "it did not work". Then the write lands after all. If A has sent it a second time in the meantime, it happens twice. This is why a repeated request needs a [key](/distributed-systems/foundations/retries-and-idempotency/), and not a look.

</details>

<details class="check" markdown="1">
<summary>Solution 3: catch a real system</summary>

```python
# Goes below the program from "In code".
import random
import threading
import time


class OneCopy:
    def __init__(self) -> None:
        self.value, self.lock = 0, threading.Lock()

    def write(self, value: int) -> None:
        with self.lock:
            self.value = value

    def read(self) -> int:
        with self.lock:
            return self.value


class LateCopy:
    """A leader and a follower. The follower gets every write 5 ms later."""

    def __init__(self) -> None:
        self.copies = [0, 0]

    def write(self, value: int) -> None:
        self.copies[0] = value
        threading.Timer(0.005, self.arrive, [value]).start()  # 5 ms from now

    def arrive(self, value: int) -> None:
        self.copies[1] = value

    def read(self) -> int:
        return random.choice(self.copies)


def record(store: OneCopy | LateCopy) -> list[Op]:
    """Three clients, two operations each, at the same time."""
    history: list[Op] = []

    def client(name: str) -> None:
        for kind in ("write", "read"):
            value, start = random.randint(1, 1000), time.perf_counter_ns()
            if kind == "write":
                store.write(value)
            else:
                value = store.read()
            history.append(Op(name, kind, value, start, time.perf_counter_ns()))

    threads = [threading.Thread(target=client, args=(name,)) for name in "ABC"]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return history


if __name__ == "__main__":
    caught = {OneCopy: 0, LateCopy: 0}
    for kind in caught:
        for _ in range(40):
            caught[kind] += find_order(record(kind())) is None
    print("one copy with a lock, caught:", caught[OneCopy], "of 40")
    print("a copy that is late, caught in most runs:", caught[LateCopy] > 20)
```

```text
one copy with a lock, caught: 0 of 40
a copy that is late, caught in most runs: True
```

You never looked inside the store. Three clients wrote down what they saw, and that was enough to convict it. This is how Jepsen has found mistakes in dozens of well-known databases.

Did you try to break it by leaving out the lock? Then you caught nothing. In Python, one assignment to a variable is a single step already, so there is nothing to catch. A test finds only what can really go wrong in it, and that is worth checking before you trust a green result.

</details>

## In code

A brute-force checker. It tries every order of the operations, keeps the orders that respect real time, and tests whether any of them is a legal story for one variable. This is the same search that tools like Jepsen run, with smarter pruning.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
find_order(history):
    for each ordering of the operations:
        skip it if some op is placed before another
            that had already finished when it started
            (sequential: only if both are from the same client)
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


def find_order(history: list[Op], real_time: bool = True) -> list[Op] | None:
    """An order that explains what the clients saw. Fine for a handful of ops."""
    for order in permutations(history):
        # If b had finished before a started, b cannot come after a.
        if any(
            b.end < a.start and (real_time or a.client == b.client)
            for i, a in enumerate(order)
            for b in order[i + 1 :]
        ):
            continue

        current, legal = 0, True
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
    order = find_order(history)
    if order is None:
        print(f"{name}: NOT linearizable")
    else:
        story = ", ".join(f"{op.client} {op.kind} {op.value}" for op in order)
        print(f"{name}: linearizable as [{story}]")


if __name__ == "__main__":
    write = Op("A", "write", 1, start=0, end=10)
    early = [write, Op("B", "read", 1, 2, 4), Op("C", "read", 1, 12, 14)]
    back = [write, Op("B", "read", 1, 2, 4), Op("C", "read", 0, 5, 7)]
    stale = [write, Op("C", "read", 0, 12, 14)]
    report("read sees the write early", early)
    report("value goes back in time  ", back)
    report("stale read after the ack ", stale)

    own = [write, Op("A", "read", 0, 12, 14)]
    ann, bob = 1, 2  # 0 means the name is free
    username = [
        Op("Ann", "read", 0, 0, 2),
        Op("Bob", "read", 0, 1, 3),
        Op("Ann", "write", ann, 4, 6),
        Op("Bob", "write", bob, 7, 9),
        Op("Ann", "read", bob, 10, 11),
    ]
    print("                               linearizable  sequential")
    for name, history in (
        ("read sees the write early", early),
        ("value goes back in time", back),
        ("stale read of somebody else", stale),
        ("A does not see its own write", own),
        ("one username, two owners", username),
    ):
        strong = find_order(history) is not None
        weaker = find_order(history, real_time=False) is not None
        print(f"{name:30} {strong!s:13} {weaker}")
```

</div>
</div>

Output:

```text
read sees the write early: linearizable as [A write 1, B read 1, C read 1]
value goes back in time  : NOT linearizable
stale read after the ack : NOT linearizable
                               linearizable  sequential
read sees the write early      True          True
value goes back in time        False         True
stale read of somebody else    False         True
A does not see its own write   False         False
one username, two owners       True          True
```

## At work: choose the contract

You rarely choose a contract for a whole system. You choose it for one screen, one button, one check. Here are four of them, with the same five answers each time. Say your answer aloud, with the reason, before you click.

{% include drill.html id="ds-contract-order" %}

{% include drill.html id="ds-contract-comments" %}

{% include drill.html id="ds-contract-access" %}

{% include drill.html id="ds-contract-ticket" %}

**The one step, in a real database.** For a name that may exist only once, every database has a rule that it checks *while* it writes. In SQL it is a primary key or `UNIQUE`:

```python
import sqlite3


def claim(db: sqlite3.Connection, name: str, person: str) -> bool:
    """Check and write in one step. The database decides, not we."""
    try:
        with db:
            db.execute("INSERT INTO names VALUES (?, ?)", (name, person))
        return True
    except sqlite3.IntegrityError:
        return False


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE names (name TEXT PRIMARY KEY, owner TEXT)")
    for person in ("Ann", "Bob"):
        print(person, "looks:", db.execute("SELECT owner FROM names").fetchall())
    for person in ("Ann", "Bob"):
        print(person, "gets the name:", claim(db, "sunny", person))
```

```text
Ann looks: []
Bob looks: []
Ann gets the name: True
Bob gets the name: False
```

Both looked, and both saw a free name. It does no harm, because nobody trusts the look. Show it to the user as a hint while they type, and let the `INSERT` decide.

**What the contracts are called.** Every database has a cheap read and an expensive one, and the cheap one is often the default:

| System | The cheap read, perhaps old | The read that sees every confirmed write |
| --- | --- | --- |
| PostgreSQL or MySQL with followers | from a follower | from the leader |
| DynamoDB | the default | `ConsistentRead=True` |
| MongoDB | `readPreference: "secondary"` | `readConcern: "linearizable"` |
| etcd | `--consistency=s` | the default |
| ZooKeeper | the default | `sync` first, then read |

When you review somebody's code, look for reads of the first kind whose result decides something.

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
- **Linearizability costs latency.** Before a replica may answer, it has to be sure that nothing newer exists. Usually that means a trip to a majority of the replicas, or to the one machine that decides.
- **Weak models push work to you.** With eventual consistency the application must cope with stale reads and conflicting writes. That is real engineering effort, often underestimated.
- **Checking is expensive.** The brute-force search above grows factorially. Real checkers handle thousands of operations with clever pruning, and for the general problem nobody knows a way that is always fast. (In the language of theory, it is NP-complete.)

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
<p>The counter is fine with eventual consistency: a slightly stale number harms nobody. For the username no read is enough, however fresh. Two people may both be told, truthfully, that the name is free, and then both take it. The claim has to be one step, "create it only if it does not exist", at a place that decides for everybody.</p>
</details>

<details class="check">
<summary>You post a comment, refresh, and the comment is missing. You refresh again and it is there. Which session guarantee was violated on the first refresh, and would it have been a violation of eventual consistency?</summary>
<p>Read your writes: you failed to see your own write. Eventual consistency was not violated. It promises only that the copies converge once writes stop, and they did. This is why session guarantees are worth having on top of an eventually consistent store.</p>
</details>

<details class="check">
<summary>A write of x = 7 is sent, and the client's connection drops before any reply. Later, one reader sees 7. Under linearizability, what must every reader that starts after that one see?</summary>
<p>7, or the result of some later write. Once any read has returned the new value, the write's instant of taking effect lies before that read, so no later operation may observe the older value. A system that showed 7 and then the old value again would not be linearizable.</p>
</details>
