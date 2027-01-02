---
title: "Atomics and Compare-and-Swap: Sharing Without Locks"
description: Instead of keeping other threads out, notice when one got in. Atomic operations, the compare-and-swap retry loop, a lock-free stack, the ABA problem, and the idea this whole track reuses under other names.
kind: concept
level: Advanced
time: 65 min
as_of: 2026-12
prereqs:
  - /distributed-systems/concurrency/locks-and-deadlock/
next:
  - /distributed-systems/concurrency/message-passing/
papers:
  - michael-1996
---

## The problem

A lock is a pessimist. It assumes another thread will interfere, so it makes everyone queue, even when nobody else was coming.

That costs more than time. A thread can be paused by the operating system *while it holds the lock*, and then every other thread that wants the lock waits for a thread that is not running. A thread that dies holding a lock leaves the others waiting for ever.

Is there a way to update shared data with no lock at all, and still never lose an update?

## Building the idea

### Step 1: Operations the hardware makes indivisible

The lost update on the [first page](/distributed-systems/concurrency/threads-and-races/) happened because read, add and write were three steps. Processors offer a small set of instructions that do such a sequence as one step that cannot be interrupted. An operation like that is called **atomic**, and a variable that is only ever touched through them is an **atomic variable**, or just an **atomic**.

For a counter, "add one atomically" solves the problem directly. Most languages expose it: `AtomicInteger.incrementAndGet()` in Java, `fetch_add` in C++ and Rust, `atomic.AddInt64` in Go.

But "add one" is a single fixed operation. What if the update is "double it", or "append to this list", or "set it to the larger of the two"? There cannot be a processor instruction for every idea.

### Step 2: Compare-and-swap, one instruction that builds the rest

There is one general-purpose atomic instruction, and it is enough to build all the others. **Compare-and-swap**, written **CAS**, takes three things: a memory location, the value you expect to find there, and a new value.

```text
compare_and_swap(location, expected, new):     (one indivisible step)
    if location holds expected:
        location = new
        return true
    return false
```

In words: "change it to `new`, but only if it is still what I last saw". It reports whether it worked.

### Step 3: The retry loop

CAS turns any update into a three-part routine: look, compute, try to commit. Computing may take as long as you like, and the commit happens only if nobody has changed the value.

```text
loop:
    seen = counter                               look
    wanted = seen + 1                            compute
    if compare_and_swap(counter, seen, wanted):  commit
        done
    otherwise start again with the fresh value
```

No thread is ever kept out. Two threads may both look and both compute. The first to commit wins. The second one's CAS fails, because the value is no longer what it saw, so it throws its stale result away and tries again.

This is **optimistic** concurrency: assume no one will interfere, and check at the last moment. A lock is the **pessimistic** kind: assume someone will, and keep them out in advance.

### Step 4: What "lock-free" promises

A failed CAS means *another thread's CAS succeeded*. So whenever threads are fighting, at least one of them is making progress. An algorithm with that guarantee is called **lock-free**. A paused or dead thread cannot hold the others up, because it holds nothing.

Lock-free does not promise that *your* thread makes progress. An unlucky thread could lose the race again and again. The stronger promise, that every thread finishes in a bounded number of its own steps, is called **wait-free**, and it is much harder to achieve.

### Step 5: The same loop with a person in it

Ann and Ben edit one document. Both open it. Ann adds a paragraph and saves. Ben, who still has the old text on his screen, corrects a word and saves. Ann's paragraph is gone. It is the lost update again, with minutes between the read and the write in place of nanoseconds.

A lock is no answer here. Nobody wants a document that stays closed because Ann went to lunch. The retry loop is one. Store a number next to the text, the **version**, and let it go up by one with every save. Whoever opens the document gets the text and the version. A save says: "write this, but only if the version is still 7".

```text
Ann opens    version 7        Ben opens    version 7
Ann saves    "if still 7"     -> done, the version is now 8
                              Ben saves    "if still 7"
                              -> refused, somebody was faster
                              Ben opens    version 8, with Ann's paragraph
                              Ben saves    "if still 8"  -> done
```

The check and the write have to be one indivisible step, exactly as in the processor. Whoever keeps the document has to provide that step, and every database does.

### Step 6: A lock-free stack, and what a pointer is

A counter is one number. Real structures consist of parts that point at each other. A **pointer** is the address of a place in memory, and it is how one part says where the next one is. You can picture it with a dictionary that maps each part to the next one:

```text
head = "A"
next = {"A": "B", "B": "C", "C": None}       A on top, then B, then C
```

This is a stack kept as a **linked list**. Each part is called a node. To push a node, let it point at the current top, and then let `head` point at the new node. To pop, let `head` point at the node below.

```text
push(node):
    loop:
        old = head
        next[node] = old
        if compare_and_swap(head, old, node):
            done

pop():
    loop:
        old = head
        if old is None:
            return None        the stack is empty
        below = next[old]
        if compare_and_swap(head, old, below):
            return old
```

Both are the same look, compute, commit loop. The only shared thing that changes is `head`, and it changes in one CAS. This design is known as the **Treiber stack**, after R. Kent Treiber, who described it at IBM in 1986.

### Step 7: The ABA problem

CAS checks that the value is *the same as before*. It cannot check that *nothing happened in between*. Those are different, and the gap has a name: the **ABA problem**.

The stack holds A on top, then B, then C.

1. A slow thread starts a pop. It reads `head = A` and `below = B`. Then it is paused.
2. Another thread pops A, then pops B, and starts to use them.
3. That thread pushes A back. The stack is now A, then C.
4. The slow thread wakes and runs `compare_and_swap(head, A, B)`. Head is A, exactly as it saw. The CAS succeeds.

Head now points at B, a node that somebody else has already taken. The next pop hands B out a second time. In a language where the programmer returns memory by hand it is worse. B's memory may already hold something else, and `head` points into it.

The value went from A to B to A, and CAS saw only "A, still A".

### Step 8: Compare a version, not the value

You already have the repair from Step 5. Store a counter next to the pointer, add one on every change, and compare both together, in one CAS. (Processors have a CAS for two words that lie side by side. Or the counter goes into bits of the one word that the pointer doesn't need.) The slow thread saw `(A, version 0)`. After two pops and a push, head is `(A, version 3)`. The CAS fails, as it should.

The lesson is general: **compare a version, not the value**. A version only moves forward, so "same version" really does mean "nothing happened". (Give the counter enough bits. One of 16 bits is back at its old number after 65,536 changes.)

A **garbage collector**, which reclaims memory by itself once nothing refers to it any more, helps only halfway. While the slow thread still refers to A and B, their memory is not reused for something else. But if the *same* node A is pushed again, the story ends as above, with B handed out twice. In Java, Go or Python you are safe if every push makes a new node, because the A that comes back is then a different one. Where memory is returned by hand, a stamp alone is not enough. It stops the wrong CAS, but the slow thread may still look into a node that has been given back. Schemes with names such as hazard pointers and epoch-based reclamation see to that. They keep a node until nobody can be looking at it any more.

### Step 9: When everybody wants the same number

Many threads count visits with `fetch_add` on one counter. No update is lost and no lock is in sight. And yet it hardly gets faster with more cores, because only one core at a time can own that piece of memory. The cores pass it around and wait for each other. It is a queue all the same, even though the program contains no lock.

The cure is not a better instruction. It is to stop sharing. Give every thread a counter of its own, which nobody else touches. Whoever wants the total adds them up.

There is a trap in it, called **false sharing**. Memory doesn't travel between the cores number by number, but in blocks of 64 bytes or more. Sixteen counters side by side in one list sit in the same few blocks, and so the cores still pass them around. In a test with Go, four threads added five million times each:

```text
one counter for all four:            420 ms
four counters, side by side:         430 ms   nothing gained
four counters, 128 bytes apart:       55 ms
```

So either keep the counters apart, or do what is simpler still: let every thread count in an ordinary local variable, and hand in its sum at the end or once a second.

```text
one counter:       16 threads take turns on it, every time
16 counters:       each thread adds to its own, nobody waits
                   total = the sum of the 16, a moment old
```

Writing becomes cheap and reading becomes a little dearer and slightly behind. For counting visits that is a good trade. Java has it ready-made as `LongAdder`. You will meet the same cure for a database row that everybody updates, in [partitioning](/distributed-systems/scaling/partitioning/), and for counters on many machines, in [CRDTs](/distributed-systems/replication/crdts/).

### Step 10: The same idea at every size

Hold on to "write only if nothing changed since I looked". It is the most reused idea in this track, and it works across machines, where there is no lock to hold.

| Where | How it is written |
| --- | --- |
| A processor | the compare-and-swap instruction |
| A SQL database | `UPDATE ... WHERE version = 7` |
| HTTP | an `If-Match` header carrying the version you last saw |
| Object storage | [conditional writes](/distributed-systems/frontier/object-storage/) |
| etcd and ZooKeeper | a transaction that checks a key's revision |
| Distributed locks | [fencing tokens](/distributed-systems/consensus/locks-and-leases/) |
| Paxos and Raft | [ballot numbers](/distributed-systems/consensus/paxos/) and terms |

<div class="callout callout-warn" markdown="1">
**In Python.** Python has no public compare-and-swap for ordinary variables. The standard interpreter relies on its global lock, and the free-threaded build protects built-in objects such as lists and dictionaries with small internal locks. So inside one Python program you use `threading.Lock`, or a thread-safe type such as `queue.Queue`. The version check is a different matter. You will write it in Python as often as in any other language, against a database, and [At work](#at-work-only-if-nobody-changed-it) shows how. The program below models CAS inside the hand-made scheduler, which is enough to see every behaviour on this page.
</div>

## What people get wrong

- **"Lock-free means faster."** It means that some thread always makes progress, even if others are paused. Whether it is faster depends on what a failed attempt throws away. For adding 1 that is nothing worth mentioning. If each attempt first computes for a while, the losers do all of it again, and a lock is the better choice.
- **"Lock-free means nobody waits."** One particular thread can fail its compare-and-swap again and again while others succeed. The guarantee is about the system as a whole. A guarantee for every thread is the stronger property called wait-free.
- **"If the value is the same, nothing changed."** That is the ABA problem. The value went from A to B and back, and everything else you had read about the structure may now be false. Compare a version, not a value.
- **"Atomic variables make my code thread-safe."** Each operation on one is indivisible. Two of them in a row are not, and neither is an atomic read followed by a decision.
- **"A failed compare-and-swap is an error."** It is information: someone else got there first. The correct response is to read again and recompute from the fresh value, never to retry with the old result.
- **"This is a low-level trick for library authors."** "Write only if the version is still 7" is the same operation, and it is how optimistic locking in databases, conditional HTTP requests and commits to object storage all work.

## Try it yourself

{% include viz.html type="cas-stack" %}

A stack drawn as linked boxes, with `head` pointing at the top. Two threads each show what they have read so far. You choose which thread takes the next step.

1. In **Counter** mode, step both threads to "read" before either commits. Then commit both. One CAS fails and goes round again. The total is still right.
2. Switch to **Stack**. Step thread 1 twice, so that it pops A. Then choose **Push A** for thread 1 and **Push D** for thread 2. Step both to "read", commit both, and watch one of them look again.
3. Load the **ABA** preset. Thread 1 has read `head = A, below = B` and is paused.
4. Step thread 2 three times: pop A, pop B, push A. B turns grey, meaning its memory has been freed.
5. Step thread 1. Its CAS succeeds, and head now points at the freed node.
6. Turn on **Version stamps** and repeat. The stamp beside `head` reads 3, thread 1 expected 0, and the CAS fails.

## Build it by hand

You will build a memory cell with compare-and-swap, a counter that needs no lock, a document that two people edit, and a lock-free stack. Then you will break the stack with the ABA problem and repair it. As on the earlier pages, each thread is a Python generator, and every `yield` is a point where another thread may run.

### Build 1: A cell with compare-and-swap

```python
import random
from collections import Counter
from collections.abc import Iterator
from typing import Any


class Cell:
    """One memory location with an indivisible compare-and-swap."""

    def __init__(self, value: Any) -> None:
        self.value = value

    def cas(self, expected: Any, new: Any) -> bool:
        if self.value != expected:
            return False  # someone changed it since you looked
        self.value = new
        return True
```

`cas` is an ordinary method, so nothing can run in the middle of it. That is the one property the real processor instruction provides, and the only thing the rest of the program relies on.

### Build 2: Increment with a retry loop

```python
def increment(counter: Cell) -> Iterator[None]:
    while True:
        seen = counter.value
        yield  # another thread may run here
        if counter.cas(seen, seen + 1):
            return
```

Look, pause, try to commit. The `yield` sits between the read and the CAS, at the exact point where the lost update happened on the first page. Here a thread that was overtaken finds out, because its CAS returns `False`, and goes round again.

### Build 3: Run it under random schedules

```python
def run(threads: dict[str, Iterator[None]], rng: random.Random) -> str:
    """Run the threads in a random order until all have ended. Returns the order."""
    order = ""
    while threads:
        name = rng.choice(list(threads))
        order += name
        if next(threads[name], "done") == "done":
            del threads[name]
    return order
```

```python
finals, orders = Counter(), set()
for seed in range(10_000):
    counter = Cell(0)
    threads = {"a": increment(counter), "b": increment(counter)}
    orders.add(run(threads, random.Random(seed)))
    finals[counter.value] += 1
print(f"two increments: final values {dict(finals)}, {len(orders)} different orders")
```

The scheduler picks a random thread for every step. `next(thread, "done")` runs a thread to its next `yield`, and returns `"done"` when the thread has finished.

All 10,000 runs end at 2. The program also collects the orders, and there are only 6 different ones, because two such short threads have no more. Every one of them came up many times. So this is more than a good sign. Every order there is has been tried, and that proves the loop correct for two threads.

### Build 4: Two people, one document

```python
class Document:
    """A text with a version that goes up on every save."""

    def __init__(self) -> None:
        self.text, self.version = "", 0

    def save(self, text: str) -> None:
        self.text, self.version = text, self.version + 1

    def save_if(self, text: str, seen: int) -> bool:
        if self.version != seen:
            return False
        self.save(text)
        return True


def editor(doc: Document, word: str, check: bool) -> Iterator[None]:
    while True:
        text, version = doc.text, doc.version  # open the document
        yield  # think and type, while anybody else may save
        if not check:
            return doc.save(text + word)
        if doc.save_if(text + word, version):
            return  # saved, and nobody was in between
```

`editor` is `increment` with other names. Opening the document is the look, typing is the compute, and `save_if` is the CAS. It compares the version, and not the text. With `check` off, the editor saves without asking.

```python
for check in (False, True):
    lost = 0
    for seed in range(10_000):
        doc = Document()
        team = {"a": editor(doc, "ann ", check), "b": editor(doc, "ben ", check)}
        run(team, random.Random(seed))
        lost += len(doc.text.split()) < 2
    print(f"two editors, version check {check!s:5}: an edit was lost in {lost} of 10,000 runs")
```

Without the check, about half of the runs lose an edit. With it, none does. (In the `print`, `{check!s:5}` writes `True` or `False` as text, in a column five characters wide, so that the two lines stand under each other.)

### Build 5: A stack whose only shared word is `head`

```python
class Stack:
    """A lock-free stack. `head` holds (name of the top node, stamp)."""

    def __init__(self, names: list[str], stamped: bool) -> None:
        self.stamped = stamped
        self.next: dict[str, str | None] = {}
        self.head = Cell((None, 0))
        self.popped: list[str] = []  # the nodes that were handed out
        for name in reversed(names):
            self.next[name] = self.head.value[0]
            self.head.value = (name, 0)

    def stamp(self, old: tuple) -> int:
        return old[1] + 1 if self.stamped else 0  # a stamp that changes on every update
```

Nodes are named by strings, and `next` maps each node to the one below it, as in Step 6. `head` is a `Cell` holding a pair: the name of the top node and a stamp. With `stamped` off, the stamp stays at 0 and plays no part. With it on, every update adds one.

The next three functions belong to the class, so keep the indentation.

```python
    def push(self, name: str) -> Iterator[None]:
        while True:
            old = self.head.value
            self.next[name] = old[0]
            yield
            if self.head.cas(old, (name, self.stamp(old))):
                return

    def pop(self) -> Iterator[None]:
        while True:
            old = self.head.value
            if old[0] is None:
                return  # the stack is empty
            below = self.next[old[0]]  # what I believe is under the top node
            yield  # the dangerous pause
            if self.head.cas(old, (below, self.stamp(old))):
                self.popped.append(old[0])
                return
```

Both have the shape of `increment`. In `pop`, the line that matters is the `yield` between reading `below` and the CAS. Whatever the thread believed about `below` may be out of date by the time it commits. `popped` notes which nodes were handed out, so that a mistake can be seen.

```python
    def contents(self) -> list[str]:
        names, name = [], self.head.value[0]
        while name is not None:
            names.append(name)
            name = self.next[name]
        return names
```

### Build 6: Stage the ABA schedule

```python
def finish(thread: Iterator[None]) -> None:
    for _ in thread:
        pass


def aba(stamped: bool) -> Stack:
    stack = Stack(["A", "B", "C"], stamped)
    slow = stack.pop()
    next(slow)  # slow reads: top is A, below it is B. Then it is paused.
    finish(stack.pop())  # another thread pops A,
    finish(stack.pop())  # pops B,
    finish(stack.push("A"))  # and pushes A back. The top is A again.
    finish(slow)  # slow wakes up and tries its compare-and-swap
    return stack
```

`aba` plays the scheduler by hand. `next(slow)` runs the slow pop up to its `yield`, so that it has read `head = A` and `below = B`. Three complete operations by another thread follow. Then the slow thread is allowed to finish.

```python
for stamped in (False, True):
    stack = aba(stamped)
    print(f"stack, stamps {stamped!s:5}: handed out {stack.popped}, still on it {stack.contents()}")
```

### Check it

- The counter ends at 2 in all 10,000 runs, and there are 6 different orders.
- The stack began with A, B and C, and A was pushed once more. So A may be handed out twice, and B and C once each. Without stamps, B was handed out *and* is still on the stack, so the next pop will hand it out again. With stamps, only `C` is left.
- Break it on purpose: in `increment`, replace the last two lines with `counter.value = seen + 1` and `return`. Now nobody looks whether somebody was faster, and 5,018 of the 10,000 runs end at 1.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **What contention costs.** Count how often a CAS fails in one run, on average over 2,000 runs, with 2 threads and with 8. (0.5, and about 10)
2. **The largest so far.** Build "raise this value to mine, if mine is larger" from the same loop. Let three threads offer 3, 9 and 5. Then write it without CAS and compare. (Always 9. Without CAS, 9 in about 6,100 of 10,000 runs)
3. **A counter for each thread.** Repeat exercise 1 with 8 threads and 8 cells, one for each, and add them up at the end. (No failure at all, and the sum is 8)
4. **Does a garbage collector help?** In `aba`, push a new node "A2" in place of the old "A". (Without stamps: handed out A, B, A2, and C is left, which is right)
5. **Ten people, one seat.** Read [At work](#at-work-only-if-nobody-changed-it) first, which has the SQL that you need. Use `sqlite3` with a file, a table `seat (id, owner)`, and ten threads, each with its own connection. First let each one look whether the seat is free, sleep 0.05 seconds, and then write its name. Then do it in one statement. How many are told that the seat is theirs? (10, and 1)
6. **A queue without a lock.** This one is hard. Build a queue with a `head`, a `tail` and an empty node in front, and only the operation `add`. Adding takes two steps: link the new node behind the last one, then move `tail`. Find out what goes wrong when a thread is paused between the two, and repair it as the paper below does. (With the repair, a second thread is done after a few turns, 7 in the solution, although the first one never wakes up. Without it, never)

<details class="check" markdown="1">
<summary>Hints for 5 and 6</summary>

- **5:** Open the connections with `sqlite3.connect(file, timeout=30, isolation_level=None)`. With `isolation_level=None` every statement is saved at once. The one statement is an `UPDATE` whose `WHERE` asks for a seat without an owner (`owner IS NULL`, because `owner = NULL` is never true in SQL), and `rowcount` tells you whether you got it.
- **6:** Give each node a `next` that is a `Cell`. An adder reads `tail`, then reads that node's `next`. If `next` is empty, it tries `next.cas(None, node)`, and then moves `tail` with a second CAS. If `next` is *not* empty, somebody is in the middle of adding. A thread that only waits for them waits for ever. What could it do for them, with one CAS, using only what it has read?

</details>

<details class="check" markdown="1">
<summary>Solutions 1 and 3: contention, and a counter for each thread</summary>

```python
# Goes below the program from "In code".
class CountingCell(Cell):
    failed = 0

    def cas(self, expected: Any, new: Any) -> bool:
        done = super().cas(expected, new)
        self.failed += not done
        return done


def failures(threads: int, cells: int, runs: int = 2_000) -> float:
    """Average number of failed attempts in a run."""
    failed = 0
    for seed in range(runs):
        counters = [CountingCell(0) for _ in range(cells)]
        team = {str(i): increment(counters[i % cells]) for i in range(threads)}
        run(team, random.Random(seed))
        assert sum(c.value for c in counters) == threads  # nothing is lost
        failed += sum(c.failed for c in counters)
    return failed / runs


if __name__ == "__main__":
    print(f"2 threads, 1 counter:  {failures(2, 1):.1f} failed attempts")
    print(f"8 threads, 1 counter:  {failures(8, 1):.1f} failed attempts")
    print(f"8 threads, 8 counters: {failures(8, 8):.1f} failed attempts")
```

```text
2 threads, 1 counter:  0.5 failed attempts
8 threads, 1 counter:  10.1 failed attempts
8 threads, 8 counters: 0.0 failed attempts
```

Four times as many threads fail twenty times as often. With a counter for each thread nobody ever fails, because nobody ever meets anybody. The `assert` adds the counters up at the end, and the sum is right.

</details>

<details class="check" markdown="1">
<summary>Solution 2: the largest so far</summary>

```python
# Goes below the program from "In code".
def raise_to(cell: Cell, mine: int) -> Iterator[None]:
    while True:
        seen = cell.value
        if seen >= mine:
            return  # nothing to do
        yield
        if cell.cas(seen, mine):
            return


def careless(cell: Cell, mine: int) -> Iterator[None]:
    seen = cell.value
    yield
    cell.value = max(seen, mine)


if __name__ == "__main__":
    for way in (raise_to, careless):
        right = 0
        for seed in range(10_000):
            best = Cell(0)
            team = {str(n): way(best, n) for n in (3, 9, 5)}
            run(team, random.Random(seed))
            right += best.value == 9
        print(f"{way.__name__:9} ends at 9 in {right} of 10,000 runs")
```

```text
raise_to  ends at 9 in 10000 of 10,000 runs
careless  ends at 9 in 6056 of 10,000 runs
```

`max` is computed in Python here, and no processor has to know it. Any update that you can write as "read, compute, commit" works in this loop.

</details>

<details class="check" markdown="1">
<summary>Solution 4: a garbage collector and ABA</summary>

```python
# Goes below the program from "In code".
def story(pushed_back: str) -> None:
    stack = Stack(["A", "B", "C"], stamped=False)
    slow = stack.pop()
    next(slow)
    finish(stack.pop())
    finish(stack.pop())
    finish(stack.push(pushed_back))
    finish(slow)
    print(f"push {pushed_back}: out {stack.popped}, left {stack.contents()}")


if __name__ == "__main__":
    story("A")  # the same node again
    story("A2")  # the same value in a new node
```

```text
push A: out ['A', 'B', 'A'], left ['B', 'C']
push A2: out ['A', 'B', 'A2'], left ['C']
```

With the new node the CAS fails as it should, because `head` is `A2` and not `A`. The slow thread looks again, and pops `A2`. This is why programs in Java or Go seldom meet the ABA problem: `push(value)` makes a new node every time. A program that keeps its nodes and reuses them, to save memory, has the problem back.

</details>

<details class="check" markdown="1">
<summary>Solution 5: ten people, one seat</summary>

```python
import os
import sqlite3
import tempfile
import threading
import time

FILE = os.path.join(tempfile.mkdtemp(), "seats.db")


def connect() -> sqlite3.Connection:
    return sqlite3.connect(FILE, timeout=30, isolation_level=None)


def look_then_book(person: str) -> bool:
    db = connect()
    [(owner,)] = db.execute("SELECT owner FROM seat WHERE id = 12").fetchall()
    if owner is not None:
        return False
    time.sleep(0.05)  # the page is shown, somebody clicks
    db.execute("UPDATE seat SET owner = ? WHERE id = 12", (person,))
    return True


def book_if_free(person: str) -> bool:
    db = connect()
    time.sleep(0.05)
    result = db.execute(
        "UPDATE seat SET owner = ? WHERE id = 12 AND owner IS NULL", (person,)
    )
    return result.rowcount == 1


if __name__ == "__main__":
    connect().execute("CREATE TABLE seat (id INTEGER PRIMARY KEY, owner TEXT)")
    for book in (look_then_book, book_if_free):
        connect().execute("INSERT OR REPLACE INTO seat VALUES (12, NULL)")
        happy: list[str] = []

        def customer(person: str) -> None:
            if book(person):
                happy.append(person)

        people = [
            threading.Thread(target=customer, args=(f"person {n}",))
            for n in range(10)
        ]
        for thread in people:
            thread.start()
        for thread in people:
            thread.join()
        print(f"{book.__name__:14} told {len(happy)} people: the seat is yours")
```

```text
look_then_book told 10 people: the seat is yours
book_if_free   told 1 people: the seat is yours
```

Here the value itself is compared, "is there no owner yet?", and no version is needed. ABA does no harm in this case. If somebody booked the seat and gave it back in the meantime, it is free, and that is all the booking has to know. Ask yourself each time: does it matter *what* is there now, or that *nothing happened* in between? Only the second question needs a version.

</details>

<details class="check" markdown="1">
<summary>Solution 6: a lock-free queue</summary>

```python
# Goes below the program from "In code".
class Node:
    def __init__(self, item: int | None) -> None:
        self.item, self.next = item, Cell(None)


class Queue:
    """`head` is an empty node, and the first item is behind it."""

    def __init__(self) -> None:
        empty = Node(None)
        self.head, self.tail = Cell(empty), Cell(empty)

    def add(self, item: int, help_others: bool = True) -> Iterator[None]:
        node = Node(item)
        while True:
            last = self.tail.value
            yield
            behind = last.next.value
            yield
            if behind is not None:  # somebody linked a node and is not done yet
                if help_others:
                    self.tail.cas(last, behind)  # move the tail for them
                yield
            elif last.next.cas(None, node):  # 1. link my node behind the last
                yield  # the gap: linked, and the tail still points at the old
                self.tail.cas(last, node)  # 2. move the tail
                return

    def items(self) -> list[int]:
        found, node = [], self.head.value.next.value
        while node is not None:
            found.append(node.item)
            node = node.next.value
        return found


def turns_of_the_second(help_others: bool) -> str:
    queue = Queue()
    slow, fast = queue.add(1), queue.add(2, help_others)
    for _ in range(3):
        next(slow)  # links its node, and is then paused in the gap
    for turn in range(1, 1_000):
        if next(fast, "done") == "done":
            return f"done after {turn} turns"
    return "still trying after 999 turns"


if __name__ == "__main__":
    good = 0
    for seed in range(5_000):
        queue = Queue()
        run({str(n): queue.add(n) for n in range(4)}, random.Random(seed))
        good += sorted(queue.items()) == [0, 1, 2, 3]
    print(f"four adders: all items there in {good} of 5,000 runs")
    print("the first adder sleeps in the gap. The second, with helping:")
    print("  ", turns_of_the_second(True))
    print("and without helping:")
    print("  ", turns_of_the_second(False))
```

```text
four adders: all items there in 5000 of 5,000 runs
the first adder sleeps in the gap. The second, with helping:
   done after 7 turns
and without helping:
   still trying after 999 turns
```

Without the helping step one paused thread stops everybody else, and the queue is no longer lock-free, although it contains no lock. That is the point of the paper below: whoever finds a half-finished operation finishes it.

</details>

## In code

The program models a memory cell with CAS and runs two increments under 10,000 random schedules. Then two editors change one document, with and without a version check. At the end it replays the ABA story on a lock-free stack, with and without stamps.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
increment(counter):
    loop:
        seen = counter
        if compare_and_swap(counter, seen, seen + 1):
            return

edit(document):
    loop:
        text, version = open(document)
        new text = change(text)             takes as long as it takes
        if save_if_version_is_still(version, new text):
            return

pop(stack):
    loop:
        old = head                          a pair: (top node, version)
        if old.node is None:
            return None                     the stack is empty
        below = next[old.node]
        if compare_and_swap(head, old, (below, old.version + 1)):
            return old.node
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import Counter
from collections.abc import Iterator
from typing import Any


class Cell:
    """One memory location with an indivisible compare-and-swap."""

    def __init__(self, value: Any) -> None:
        self.value = value

    def cas(self, expected: Any, new: Any) -> bool:
        if self.value != expected:
            return False  # someone changed it since you looked
        self.value = new
        return True


def increment(counter: Cell) -> Iterator[None]:
    while True:
        seen = counter.value
        yield  # another thread may run here
        if counter.cas(seen, seen + 1):
            return


def run(threads: dict[str, Iterator[None]], rng: random.Random) -> str:
    """Run the threads in a random order until all have ended. Returns the order."""
    order = ""
    while threads:
        name = rng.choice(list(threads))
        order += name
        if next(threads[name], "done") == "done":
            del threads[name]
    return order


class Document:
    """A text with a version that goes up on every save."""

    def __init__(self) -> None:
        self.text, self.version = "", 0

    def save(self, text: str) -> None:
        self.text, self.version = text, self.version + 1

    def save_if(self, text: str, seen: int) -> bool:
        if self.version != seen:
            return False
        self.save(text)
        return True


def editor(doc: Document, word: str, check: bool) -> Iterator[None]:
    while True:
        text, version = doc.text, doc.version  # open the document
        yield  # think and type, while anybody else may save
        if not check:
            return doc.save(text + word)
        if doc.save_if(text + word, version):
            return  # saved, and nobody was in between


class Stack:
    """A lock-free stack. `head` holds (name of the top node, stamp)."""

    def __init__(self, names: list[str], stamped: bool) -> None:
        self.stamped = stamped
        self.next: dict[str, str | None] = {}
        self.head = Cell((None, 0))
        self.popped: list[str] = []  # the nodes that were handed out
        for name in reversed(names):
            self.next[name] = self.head.value[0]
            self.head.value = (name, 0)

    def stamp(self, old: tuple) -> int:
        return old[1] + 1 if self.stamped else 0  # a stamp that changes on every update

    def push(self, name: str) -> Iterator[None]:
        while True:
            old = self.head.value
            self.next[name] = old[0]
            yield
            if self.head.cas(old, (name, self.stamp(old))):
                return

    def pop(self) -> Iterator[None]:
        while True:
            old = self.head.value
            if old[0] is None:
                return  # the stack is empty
            below = self.next[old[0]]  # what I believe is under the top node
            yield  # the dangerous pause
            if self.head.cas(old, (below, self.stamp(old))):
                self.popped.append(old[0])
                return

    def contents(self) -> list[str]:
        names, name = [], self.head.value[0]
        while name is not None:
            names.append(name)
            name = self.next[name]
        return names


def finish(thread: Iterator[None]) -> None:
    for _ in thread:
        pass


def aba(stamped: bool) -> Stack:
    stack = Stack(["A", "B", "C"], stamped)
    slow = stack.pop()
    next(slow)  # slow reads: top is A, below it is B. Then it is paused.
    finish(stack.pop())  # another thread pops A,
    finish(stack.pop())  # pops B,
    finish(stack.push("A"))  # and pushes A back. The top is A again.
    finish(slow)  # slow wakes up and tries its compare-and-swap
    return stack


if __name__ == "__main__":
    finals, orders = Counter(), set()
    for seed in range(10_000):
        counter = Cell(0)
        threads = {"a": increment(counter), "b": increment(counter)}
        orders.add(run(threads, random.Random(seed)))
        finals[counter.value] += 1
    print(f"two increments: final values {dict(finals)}, {len(orders)} different orders")

    for check in (False, True):
        lost = 0
        for seed in range(10_000):
            doc = Document()
            team = {"a": editor(doc, "ann ", check), "b": editor(doc, "ben ", check)}
            run(team, random.Random(seed))
            lost += len(doc.text.split()) < 2
        print(f"two editors, version check {check!s:5}: an edit was lost in {lost} of 10,000 runs")

    for stamped in (False, True):
        stack = aba(stamped)
        print(f"stack, stamps {stamped!s:5}: handed out {stack.popped}, still on it {stack.contents()}")
```

</div>
</div>

Output:

```text
two increments: final values {2: 10000}, 6 different orders
two editors, version check False: an edit was lost in 5018 of 10,000 runs
two editors, version check True : an edit was lost in 0 of 10,000 runs
stack, stamps False: handed out ['A', 'B', 'A'], still on it ['B', 'C']
stack, stamps True : handed out ['A', 'B', 'A'], still on it ['C']
```

No lock anywhere, and no increment is lost. The version check does the same for the document. In the stack, comparing only the name leaves B on the stack after it was handed out, and adding a stamp gives the right answer.

## At work: only if nobody changed it

In most systems the shared data sits in a database, and the database offers both tools of this page: an update in one indivisible step, and "write only if it is still what I saw". This program uses SQLite, a small database that comes with Python. The SQL is the same in the big ones.

```python
import sqlite3


def open_document(db: sqlite3.Connection) -> tuple[str, int]:
    return db.execute("SELECT text, version FROM document WHERE id = 1").fetchone()


def save_if(db: sqlite3.Connection, text: str, seen: int) -> bool:
    result = db.execute(
        "UPDATE document SET text = ?, version = version + 1 WHERE id = 1 AND version = ?",
        (text, seen),
    )
    db.commit()
    return result.rowcount == 1  # how many rows were changed: 1, or 0


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE document (id INTEGER PRIMARY KEY, text TEXT, version INTEGER)")
    db.execute("INSERT INTO document VALUES (1, 'Agenda.', 7)")

    ann_text, ann_version = open_document(db)
    ben_text, ben_version = open_document(db)
    print("Ann saves:", save_if(db, ann_text + " Budget.", ann_version))
    print("Ben saves:", save_if(db, ben_text + " Lunch.", ben_version))

    ben_text, ben_version = open_document(db)  # he looks again
    print("Ben again:", save_if(db, ben_text + " Lunch.", ben_version))
    print(open_document(db))
```

```text
Ann saves: True
Ben saves: False
Ben again: True
('Agenda. Budget. Lunch.', 9)
```

Read the `UPDATE` slowly once. Each `?` is a gap, and the values in the brackets below fill the gaps in their order: the new text, and the version that the person has seen. So for Ben it says: "Put in his text and make the version one higher, in the row that has id 1 *and still has version 7*."

The whole trick is `WHERE ... AND version = ?` together with the look at `rowcount`. If somebody else has saved in between, no row fits, nothing is changed, and `rowcount` is 0. Forget to look at it, and Ben's save fails without a word. That is the most common mistake with this pattern.

**First ask whether one statement is enough.** Reading a balance, subtracting in Python and writing it back needs a version check. Letting the database do the sum needs none:

```sql
UPDATE account SET balance = balance - 50 WHERE id = 1 AND balance >= 50
```

This is the check and the act in one step, and again `rowcount` tells you whether it happened. It is the `fetch_add` of the database. Use it when the change is a short sum. Use the version when a program or a person has to think in between.

**Then decide what a refusal means.** There are three cases:

- The change can be computed again. Read, compute, save, in a loop, as `increment` does.
- A person made the change. Show both versions and let that person decide.
- The change no longer makes sense. Somebody else has booked the seat. Say so, and do not try again.

Web interfaces speak the same language. The server sends the version in a header, `ETag: "7"`. The browser saves with `If-Match: "7"`, and gets the answer 412, "precondition failed", if somebody was faster.

## Pitfalls at work

The steps above show the check while it works. This section is about the days when it doesn't. Each heading is a question that somebody with experience asks when they read code that says "only if nobody changed it". Ask it of your own program first. Then read what it finds.

### Is the check part of the write?

**It shows itself like this.** A shop counts what is left of each article in an atomic number, "so it is thread-safe". After a busy evening, one article shows minus three.

Each operation on an atomic number is one step. "Look whether one is left" and "take one" are two steps, and the page said that two in a row are not safe. Here is that mistake, and the loop that repairs it. The threads are generators again, and each `yield` is a place where another thread can run.

```python
# This one stands alone.
class Number:
    """A model of an atomic number. Each method is one indivisible step."""

    def __init__(self, value: int) -> None:
        self.value = value

    def load(self) -> int:
        return self.value

    def add(self, n: int) -> int:
        self.value += n
        return self.value

    def cas(self, seen: int, new: int) -> bool:
        if self.value != seen:
            return False
        self.value = new
        return True


def buyer_v1(left: Number, log: list, who: str):
    if left.load() > 0:  # look ...
        yield
        left.add(-1)  # ... and take, as a second step
        log.append(f"{who} bought")
    else:
        log.append(f"{who}: sold out")


def buyer_v2(left: Number, log: list, who: str):
    while True:
        seen = left.load()
        if seen == 0:
            log.append(f"{who}: sold out")
            return
        yield
        if left.cas(seen, seen - 1):  # take, but only if it is still so
            log.append(f"{who} bought")
            return


def both_look_then_both_take(buyer) -> tuple[int, list]:
    left, log = Number(1), []
    threads = [buyer(left, log, "ann"), buyer(left, log, "ben")]
    for turn in (0, 1, 0, 1, 0, 1):
        next(threads[turn], None)  # None: this thread has finished
    return left.load(), log


if __name__ == "__main__":
    for buyer in (buyer_v1, buyer_v2):
        left, log = both_look_then_both_take(buyer)
        print(f"{buyer.__name__}: {left} left, {log}")
```

```text
buyer_v1: -1 left, ['ann bought', 'ben bought']
buyer_v2: 0 left, ['ann bought', 'ben: sold out']
```

`buyer_v2` is the retry loop of [Step 3](#step-3-the-retry-loop), with one line more: the check stands *inside* the loop, so it is made again after every failed attempt. Ben's first attempt failed, he looked again, saw zero, and went away.

In a database, the same repair is one statement, and At work has shown it: `UPDATE article SET stock = stock - 1 WHERE id = ? AND stock > 0`, and then a look at `rowcount`.

**The question:** say the rule in one sentence, "take one, but never below zero". Every word after "but" has to be inside the one step that writes.

### Who else writes this number, and what do my corrections lean on?

**It shows itself like this.** Somebody repaired the minus three in another way: subtract first, and if the result is below zero, add one back. It looks fine and passes every test. Weeks later, the count says 11 where 10 are on the shelf, always on a morning after a delivery.

```python
# Goes below the program from "Is the check part of the write?".
def buyer_v3(left: Number, log: list, who: str):
    after = left.add(-1)  # take first ...
    if after < 0:
        yield
        left.add(1)  # ... and give it back if that was one too many
        log.append(f"{who}: sold out, gave it back")
    else:
        log.append(f"{who} bought")


if __name__ == "__main__":
    left, log = Number(0), []
    ben = buyer_v3(left, log, "ben")
    next(ben)  # 0 becomes -1, and Ben is about to give it back
    left.value = 10  # the delivery: somebody counts the shelf and SETS 10
    next(ben, None)  # Ben's "+1" arrives now
    print(f"buyer_v3: 10 on the shelf, the number says {left.load()}")
    print("  ", log)
```

```text
buyer_v3: 10 on the shelf, the number says 11
   ['ben: sold out, gave it back']
```

Ben's correction leaned on something: "the minus one that I caused is still in there". The delivery wiped it out, and the correction then added a book that doesn't exist. An undo is a second step, and the world can move between a step and its undo.

**What to do.** Two rules, and either would have saved this number.

- **Don't write a wrong value and repair it afterwards.** `buyer_v2` never writes anything that needs to be taken back, so no correction can arrive late. And nobody else ever sees the minus one.
- **A number that many correct is never *set* by anybody.** The delivery should add ten, not write ten. A `set` throws away everything that is on its way. If it really has to set, because somebody has counted the shelf, then it is a writer like all the others: it needs the version, and the buyers need to check it.

**The question:** list everybody who writes this value, including the job that runs once a month and the tool that support uses. Does any of them *set* it? Does any of them write something that it plans to correct later?

### How long is the gap, and how many others are in it?

**It shows itself like this.** A document is saved with a version check. Small edits go through all day. The monthly report, which reads the document, computes for a while and saves, fails every single time with "somebody else has changed it". Its author tries for an hour and then writes to support.

Between the read and the write lies a gap, and a save succeeds only if nobody else saved in that gap. Count it in ticks of a clock:

```python
# This one stands alone.
import random


def saves(ticks: int, writers: dict[str, tuple[int, int]]) -> None:
    """writers: name -> (pause before a read, gap from read to save)."""
    dice = random.Random(1)
    version = 0
    reads_at = {name: 1 for name in writers}
    saves_at: dict[str, int] = {}
    based_on: dict[str, int] = {}
    tried = {name: 0 for name in writers}
    done = {name: 0 for name in writers}
    for tick in range(1, ticks + 1):
        for name, (pause, gap) in writers.items():
            if reads_at.get(name) == tick:
                based_on[name] = version
                saves_at[name] = tick + gap
            if saves_at.get(name) == tick:
                tried[name] += 1
                if based_on[name] == version:  # the version check
                    version += 1
                    done[name] += 1
                reads_at[name] = tick + 1 + dice.randint(0, 2 * pause)
    for name in writers:
        print(f"   {name:7} saved {done[name]:3} of {tried[name]:3} tries")


if __name__ == "__main__":
    print("the report alone:")
    saves(2000, {"report": (0, 50)})
    print("with three people who make small edits:")
    saves(2000, {"report": (0, 50), "ann": (30, 3), "ben": (30, 3),
                 "cy": (30, 3)})
```

```text
the report alone:
   report  saved  39 of  39 tries
with three people who make small edits:
   report  saved   0 of  39 tries
   ann     saved  46 of  54 tries
   ben     saved  46 of  57 tries
   cy      saved  40 of  50 tries
```

Alone, the report saves every time. Beside three people who each make a small edit now and then, it never gets through, in 39 tries. The three lose a save to each other now and then, try again, and hardly notice. Nothing is broken. The check is correct, every refusal is correct, and one writer starves. The page called this the price of "lock-free": *somebody* always gets through, and it need not be you.

**What to do.** In this order:

1. **Make the gap small.** Do everything first that doesn't need the document. Then read the text and its version, both together and as late as you can, put your part in, and save. Never read the version later than the text. The check would always fit, and you would overwrite what the others saved in between.
2. **Make fewer meet.** Give each chapter its own version, and the report collides only with edits of the chapter that it writes. A counter that everybody adds to should be one statement, `likes = likes + 1`, which has no gap at all.
3. **Give the long one a turn.** When the gap can't shrink, the optimistic way is the wrong tool for this writer. Let it reserve the document first, as in [the page about locks](/distributed-systems/concurrency/locks-and-deadlock/#step-5-when-the-slow-part-is-in-the-middle), but only for a minute. A lock with an end is called a [lease](/distributed-systems/consensus/locks-and-leases/).
4. **Don't start over on a refusal.** If the two changes touch different lines, merge them and keep the work.

**The question:** how long is the gap for each kind of writer, and how often does somebody else save? If the gap is longer than the time between two saves of the others, this writer will not get through.

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**The check is repaired. Whom did the old one harm, and what does my code do when the new one says no?** A nightly job looked at 400 bikes, worked for 200 seconds, and then ended every rental that was "still rented". Some of those were new rentals that had begun in between. The check now compares the number of the rental.

Two things are still open after such a repair. First, the damage that is there already. Ask what the faulty step could never rightly have touched, and search for exactly that: rentals that the job ended although they had begun after the job looked. If the job's writes were not recorded, compare the times at which rentals ended with the times of its runs. Then correct the bills.

Second, the "no". A check that fails is an answer, and the code has to read it. An `UPDATE ... WHERE rental = 5512` that changes no row, or an `INSERT` that a unique rule refuses, is a failed compare-and-swap. Sometimes the right move is to read again and try again (a new number for a raffle ticket). Sometimes it is to do nothing, because what the job knew belonged to the old state (the bike). Never go on as if it had worked: look at the number of rows that were changed before you charge anybody.

When the rule goes into a database that already holds doubles, the order matters. Stop the source of new doubles first, even by a blunt step such as one process in place of four. List the doubles and settle them with the people whom they concern. Only then can the unique rule be added, because the database refuses it while doubles exist. Then release the new code, and only then go back to four processes.

### Find it yourself

Three complaints. For each, say which question finds it and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A wiki saves a page with <code>UPDATE page SET text = ?, updated_at = ? WHERE id = ? AND updated_at = ?</code>, where <code>updated_at</code> is the time of the last save in whole seconds. Once in a while an edit vanishes, and both people saw "saved".</summary>

*Is the check part of the write?* It is, but it compares the wrong thing. Two saves in the same second give the row the same `updated_at`. Ann and Ben both read at 12:00:05, shortly after a save in that second. Ann saves at 12:00:05 as well, so the time doesn't change, and Ben's check still fits. This is the ABA problem of [Step 7](#step-7-the-aba-problem) with a clock: the same value does not mean that nothing happened. Use a number that goes up by one with every save. A finer clock makes it rarer and doesn't end it.

</details>

<details class="check" markdown="1">
<summary>Each article has a column <code>likes</code>. The program reads the number and the version, adds one, and saves with a version check, in a loop until it works. When a famous person shares an article, the database is at 100% and the number of likes hardly moves.</summary>

*How long is the gap, and how many others are in it?* Hundreds of clicks a second read the same version, and one of them wins. All the others have made a round trip for nothing and make another one. The work grows with the square of the visitors. This change is a short sum, so it needs no version at all: `UPDATE article SET likes = likes + 1 WHERE id = ?`. The database does one after the other, and there is no gap.

</details>

<details class="check" markdown="1">
<summary>The price of each product has a version, and the shop's screens for the staff check it on every save. Every Monday morning, a few price changes from Friday evening are gone. On Sunday night, a job loads the supplier's new list.</summary>

*Who else writes this number?* The Sunday job. It writes with a plain `UPDATE ... SET price = ?`, without the check and without raising the version. So it overwrites whatever the staff saved since it read the list, and because the version stands still, a screen that was left open on Friday can save its old price on top on Monday. A version protects only if *every* writer checks it and raises it. Put the check into the one function that all of them must use, or into the database itself.

</details>

## Where it shows up

- **Counters and flags.** Metrics, reference counts and "has this started yet" flags are atomics in most runtimes.
- **Inside locks.** Taking an uncontended lock is a single CAS from "free" to "held". Locks are built from this page.
- **Concurrent collections.** Java's `ConcurrentHashMap` and `ConcurrentLinkedQueue`, Go's `sync.Map`, Rust's `crossbeam`.
- **Databases.** Optimistic transactions read without locking and check at commit time that nothing they read has changed. The [isolation page](/distributed-systems/transactions/isolation/) returns to this.
- **Every conditional write in the rest of the track**, as listed in Step 10.

## The paper

{% include paper.html id="michael-1996" %}

For the theory of why compare-and-swap is enough to build everything else, see Herlihy's paper on the [page about what came after Raft](/distributed-systems/consensus/after-raft/).

## Limits

- **Retries can pile up.** When many threads fight over one location, most CAS attempts fail, and what they have computed is thrown away. The longer the computing takes, the more a lock is worth, because it lets each thread compute only once.
- **One location at a time.** CAS changes one word of memory, or two side by side. An update that must change two things together needs a clever design, like the helping in the paper above, or a lock.
- **ABA and memory reclamation.** Knowing when it is safe to free a node that other threads may still be looking at is the hardest part of lock-free code in languages without a garbage collector.
- **Very hard to get right.** Published lock-free algorithms have contained bugs that took years to find. Use a library's structures. Write your own only to learn, and then test it the way the [testing page](/distributed-systems/operations/testing/) describes.
- **It depends on the memory model.** Atomics come with [ordering guarantees](/distributed-systems/concurrency/memory-visibility/) that plain variables do not have. Mixing atomic and plain access to the same data brings back every problem on that page.
- **Speed is not the reason to use it.** In a test with Go, 32 threads added two million times to one number in 83 ms with a CAS loop, and in 120 ms with a lock. With two threads it was 74 and 65. So for a small change the two are close. If many threads fight over one number, change the design, as Step 9 does.

## Check yourself

<details class="check">
<summary>A CAS loop reads 5, computes 6, and the CAS fails. What does that tell the thread, and what must it do?</summary>
<p>Another thread changed the value after the read. The 6 was computed from stale data and must be thrown away. The thread reads again and recomputes from the fresh value.</p>
</details>

<details class="check">
<summary>Why is a paused thread harmless in a lock-free algorithm, and harmful when it holds a lock?</summary>
<p>A lock holder that is paused keeps everyone else waiting until it runs again. In a lock-free algorithm a paused thread holds nothing. Others carry on. If they have changed something, the paused thread's CAS fails when it wakes, and it retries. (Comparing a version makes sure of that. Comparing the value alone does not, because of ABA.)</p>
</details>

<details class="check">
<summary>A value changes from A to B and back to A. Why does CAS succeed, and why can that be wrong?</summary>
<p>CAS compares only the current value with the expected one, and they are equal. It is wrong when the thread's other knowledge, such as "the node below A is B", was true the first time and is no longer true. A version stamp that increases on every change makes the comparison fail.</p>
</details>

<details class="check">
<summary>Two users load the same document, version 7. Both edit and save. How does a version check stop one silently overwriting the other?</summary>
<p>Each save says "write this if the version is still 7". The first succeeds and the version becomes 8. The second finds 8, fails, and the application can show the user the newer version to merge with. This is compare-and-swap with a network in the middle.</p>
</details>
