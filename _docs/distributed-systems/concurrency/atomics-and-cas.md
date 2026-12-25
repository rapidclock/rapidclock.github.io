---
title: "Atomics and Compare-and-Swap: Sharing Without Locks"
description: Instead of keeping other threads out, notice when one got in. Atomic operations, the compare-and-swap retry loop, a lock-free stack, the ABA problem, and the idea this whole track reuses under other names.
kind: concept
level: Advanced
time: 26 min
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
compare_and_swap(location, expected, new):     all of this is one indivisible step
    if location holds expected:
        location = new
        return true
    return false
```

In words: "change it to `new`, but only if it is still what I last saw". It reports whether it worked.

### Step 3: The retry loop

CAS turns any update into a three-part routine: look, compute, try to commit.

```text
loop:
    seen = counter                               look
    wanted = seen + 1                            compute, taking as long as you like
    if compare_and_swap(counter, seen, wanted):  commit only if nobody changed it
        done
    otherwise go round again with the fresh value
```

No thread is ever kept out. Two threads may both look and both compute. The first to commit wins. The second one's CAS fails, because the value is no longer what it saw, so it throws its stale result away and tries again.

This is **optimistic** concurrency: assume no one will interfere, and check at the last moment. A lock is the **pessimistic** kind: assume someone will, and keep them out in advance.

### Step 4: What "lock-free" promises

A failed CAS means *another thread's CAS succeeded*. So whenever threads are fighting, at least one of them is making progress. An algorithm with that guarantee is called **lock-free**. A paused or dead thread cannot hold the others up, because it holds nothing.

Lock-free does not promise that *your* thread makes progress. An unlucky thread could lose the race again and again. The stronger promise, that every thread finishes in a bounded number of its own steps, is called **wait-free**, and it is much harder to achieve.

### Step 5: A lock-free stack

A counter is one number. Real structures have pointers. The simplest is a stack kept as a linked list, where a variable called `head` points at the top node, and each node points at the one below it. This design is known as the **Treiber stack**, after R. Kent Treiber, who described it at IBM in 1986.

```text
push(node):                                  pop():
    loop:                                        loop:
        old = head                                   old = head
        node.next = old                              below = old.next
        if compare_and_swap(head, old, node):        if compare_and_swap(head, old, below):
            done                                         return old
```

Both are the same look, compute, commit loop. The only shared thing that changes is `head`, and it changes in one CAS.

### Step 6: The ABA problem

CAS checks that the value is *the same as before*. It cannot check that *nothing happened in between*. Those are different, and the gap has a name: the **ABA problem**.

The stack holds A on top, then B, then C.

1. A slow thread starts a pop. It reads `head = A` and `below = B`. Then it is paused.
2. Another thread pops A, then pops B. B's memory is handed back to the system to be reused.
3. That thread pushes A back. The stack is now A, then C.
4. The slow thread wakes and runs `compare_and_swap(head, A, B)`. Head is A, exactly as it saw. The CAS succeeds.

Head now points at B, a node that is no longer part of the stack and whose memory may hold anything. The value went from A to B to A, and CAS saw only "A, still A".

### Step 7: Fix it with a version stamp

Store a counter next to the pointer and add one on every change. Compare both together. The slow thread saw `(A, version 0)`. After two pops and a push, head is `(A, version 3)`. The CAS fails, as it should.

The lesson is general: **compare a version, not the value**. A version only moves forward, so "same version" really does mean "nothing happened".

Languages with a **garbage collector**, which reclaims memory automatically only when nothing refers to it any more, avoid this particular case: the slow thread still refers to node A, so A's memory cannot be reused for a new node. Languages where the programmer frees memory by hand need stamps or more elaborate schemes with names such as hazard pointers and epoch-based reclamation.

### Step 8: The same idea at every size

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
**In Python.** Python has no public compare-and-swap for ordinary variables. The standard interpreter relies on its global lock, and the free-threaded build protects built-in objects such as lists and dictionaries with small internal locks. So in Python you use `threading.Lock`, or a thread-safe type such as `queue.Queue`. The program below models CAS inside the hand-made scheduler, which is enough to see every behaviour on this page.
</div>

## What people get wrong

- **"Lock-free means faster."** It means that some thread always makes progress, even if others are paused. Under heavy contention a retry loop can waste more work than a lock would have made threads wait.
- **"Lock-free means nobody waits."** One particular thread can fail its compare-and-swap again and again while others succeed. The guarantee is about the system as a whole. A guarantee for every thread is the stronger property called wait-free.
- **"If the value is the same, nothing changed."** That is the ABA problem. The value went from A to B and back, and everything else you had read about the structure may now be false. Compare a version, not a value.
- **"Atomic variables make my code thread-safe."** Each operation on one is indivisible. Two of them in a row are not, and neither is an atomic read followed by a decision.
- **"A failed compare-and-swap is an error."** It is information: someone else got there first. The correct response is to read again and recompute from the fresh value, never to retry with the old result.
- **"This is a low-level trick for library authors."** "Write only if the version is still 7" is the same operation, and it is how optimistic locking in databases, conditional HTTP requests and commits to object storage all work.

## Try it yourself

{% include viz.html type="cas-stack" %}

A stack drawn as linked boxes, with `head` pointing at the top. Two threads each show what they have read so far. You choose which thread takes the next step.

1. In **Counter** mode, step both threads to "read" before either commits. Then commit both. One CAS fails and goes round again. The total is still right.
2. Switch to **Stack**. Push from both threads at once and watch one retry.
3. Load the **ABA** preset. Thread 1 has read `head = A, below = B` and is paused.
4. Step thread 2 three times: pop A, pop B, push A. B turns grey, meaning its memory has been freed.
5. Step thread 1. Its CAS succeeds, and head now points at the freed node.
6. Turn on **Version stamps** and repeat. The stamp beside `head` reads 3, thread 1 expected 0, and the CAS fails.

## Build it by hand

You will build a memory cell with compare-and-swap, a counter that needs no lock, and a lock-free stack, then break the stack with the ABA problem and repair it with a version stamp. As on the earlier pages, each thread is a Python generator, and every `yield` is a point where another thread may run.

### Build 1: A cell with compare-and-swap

```python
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
finals: Counter[int] = Counter()
for seed in range(10_000):
    rng, counter = random.Random(seed), Cell(0)
    threads = [increment(counter), increment(counter)]
    while threads:
        thread = rng.choice(threads)
        if next(thread, "done") == "done":
            threads.remove(thread)
    finals[counter.value] += 1
print("two increments, 10,000 random schedules:", dict(finals))
```

The scheduler picks a random thread for every step. `next(thread, "done")` runs a thread to its next `yield`, and returns `"done"` when the thread has finished. Ten thousand different schedules all end at 2.

### Build 4: A stack whose only shared word is `head`

```python
class Stack:
    """A lock-free stack. `head` holds (name of the top node, stamp)."""

    def __init__(self, names: list[str], stamped: bool) -> None:
        self.stamped = stamped
        self.next: dict[str, str | None] = {}
        self.head = Cell((None, 0))
        for name in reversed(names):
            self.next[name] = self.head.value[0]
            self.head.value = (name, 0)

    def stamp(self, old: tuple) -> int:
        return old[1] + 1 if self.stamped else 0  # a stamp that changes on every update
```

Nodes are named by strings, and `next` maps each node to the one below it, which stands in for a pointer. `head` is a `Cell` holding a pair: the name of the top node and a stamp. With `stamped` off, the stamp stays at 0 and plays no part. With it on, every update adds one.

### Build 5: Push and pop as CAS loops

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
            below = self.next[old[0]]  # what I believe is under the top node
            yield  # the dangerous pause
            if self.head.cas(old, (below, self.stamp(old))):
                self.next[old[0]] = "FREED"  # the node's memory goes back to the allocator
                return
```

Both have the shape of `increment`. In `pop`, the line that matters is the `yield` between reading `below` and the CAS. Whatever the thread believed about `below` may be out of date by the time it commits. The `"FREED"` mark models giving the node's memory back.

### Build 6: Read the result, and stage the ABA schedule

```python
    def contents(self) -> list[str | None]:
        names, name = [], self.head.value[0]
        while name is not None and name != "FREED":
            names.append(name)
            name = self.next[name]
        return names + (["<freed memory>"] if name == "FREED" else [])
```

```python
def finish(thread: Iterator[None]) -> None:
    for _ in thread:
        pass

def aba(stamped: bool) -> list[str | None]:
    stack = Stack(["A", "B", "C"], stamped)
    slow = stack.pop()
    next(slow)  # slow reads: top is A, below it is B. Then it is paused.
    finish(stack.pop())  # another thread pops A,
    finish(stack.pop())  # pops B,
    finish(stack.push("A"))  # and pushes A back. The top is A again.
    finish(slow)  # slow wakes up and tries its compare-and-swap
    return stack.contents()
```

`aba` plays the scheduler by hand. `next(slow)` runs the slow pop up to its `yield`, so that it has read `head = A` and `below = B`. Three complete operations by another thread follow. Then the slow thread is allowed to finish.

### Build 7: Compare the two stacks

```python
print("stack should end as ['C']")
print("  compare the name only:   ", aba(stamped=False))
print("  compare name and a stamp:", aba(stamped=True))
```

### Check it

- The counter ends at 2 in all 10,000 schedules.
- After two pops and one push on `A, B, C`, the stack should hold only `C` once the slow pop has also removed `A`. Without stamps it reports `B` and then freed memory. With stamps it reports `['C']`.
- Break it on purpose: in `increment`, replace the CAS with a plain `counter.value = seen + 1`. The loop now always "succeeds", and the tally shows many schedules ending at 1.

### Take it further

1. Count how many times each thread's CAS fails across the 10,000 schedules. Then run 8 threads instead of 2 and watch the failures grow. That is the cost of contention.
2. Build an atomic "set to the maximum of the current value and mine" from the same loop. Any read, compute, commit update works the same way.
3. Add a lock-free queue with a head and a tail, following the paper below. The hard part is the moment after a node is linked in and before the tail pointer is moved. Add the helping step and find a schedule that needs it.
4. Remove the `"FREED"` mark and keep popped nodes for ever, as a garbage collector would while a thread still refers to them. Show that the ABA schedule becomes harmless.
5. Write the counter with real atomics in Rust (`AtomicU64::compare_exchange`), Go (`atomic.CompareAndSwapInt64`) or Java (`AtomicLong.compareAndSet`), with many real threads, and compare its speed with a mutex at 2, 8 and 32 threads.

## In code

The program models a memory cell with CAS, runs two CAS-loop increments under 10,000 random schedules, and then replays the ABA scenario on a lock-free stack, with and without version stamps.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
increment(counter):
    loop:
        seen = counter
        if compare_and_swap(counter, seen, seen + 1):
            return

pop(stack):
    loop:
        old = head                          a pair: (top node, version)
        below = old.node.next
        if compare_and_swap(head, old, (below, old.version + 1)):
            free(old.node)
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
        # lost the race: go round again with the fresh value


class Stack:
    """A lock-free stack. `head` holds (name of the top node, stamp)."""

    def __init__(self, names: list[str], stamped: bool) -> None:
        self.stamped = stamped
        self.next: dict[str, str | None] = {}
        self.head = Cell((None, 0))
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
            below = self.next[old[0]]  # what I believe is under the top node
            yield  # the dangerous pause
            if self.head.cas(old, (below, self.stamp(old))):
                self.next[old[0]] = "FREED"  # the node's memory goes back to the allocator
                return

    def contents(self) -> list[str | None]:
        names, name = [], self.head.value[0]
        while name is not None and name != "FREED":
            names.append(name)
            name = self.next[name]
        return names + (["<freed memory>"] if name == "FREED" else [])


def finish(thread: Iterator[None]) -> None:
    for _ in thread:
        pass


def aba(stamped: bool) -> list[str | None]:
    stack = Stack(["A", "B", "C"], stamped)
    slow = stack.pop()
    next(slow)  # slow reads: top is A, below it is B. Then it is paused.
    finish(stack.pop())  # another thread pops A,
    finish(stack.pop())  # pops B,
    finish(stack.push("A"))  # and pushes A back. The top is A again.
    finish(slow)  # slow wakes up and tries its compare-and-swap
    return stack.contents()


if __name__ == "__main__":
    finals: Counter[int] = Counter()
    for seed in range(10_000):
        rng, counter = random.Random(seed), Cell(0)
        threads = [increment(counter), increment(counter)]
        while threads:
            thread = rng.choice(threads)
            if next(thread, "done") == "done":
                threads.remove(thread)
        finals[counter.value] += 1
    print("two increments, 10,000 random schedules:", dict(finals))

    print("stack should end as ['C']")
    print("  compare the name only:   ", aba(stamped=False))
    print("  compare name and a stamp:", aba(stamped=True))
```

</div>
</div>

Output:

```text
two increments, 10,000 random schedules: {2: 10000}
stack should end as ['C']
  compare the name only:    ['B', '<freed memory>']
  compare name and a stamp: ['C']
```

All 10,000 schedules give 2, with no lock anywhere. In the stack, comparing only the name leaves `head` pointing into freed memory, and adding a stamp gives the right answer.

## Where it shows up

- **Counters and flags.** Metrics, reference counts and "has this started yet" flags are atomics in every runtime.
- **Inside locks.** Taking an uncontended lock is a single CAS from "free" to "held". Locks are built from this page.
- **Concurrent collections.** Java's `ConcurrentHashMap` and `ConcurrentLinkedQueue`, Go's `sync/atomic`, Rust's `crossbeam`.
- **Databases.** Optimistic transactions read without locking and check at commit time that nothing they read has changed. The [isolation page](/distributed-systems/transactions/isolation/) returns to this.
- **Every conditional write in the rest of the track**, as listed in Step 8.

## The paper

{% include paper.html id="michael-1996" %}

For the theory of why compare-and-swap is enough to build everything else, see Herlihy's paper on the [page about what came after Raft](/distributed-systems/consensus/after-raft/).

## Limits

- **Retries can pile up.** When many threads fight over one location, most CAS attempts fail and the work is thrown away. Under heavy contention a lock, which makes threads queue, is often faster.
- **One location at a time.** CAS changes one word of memory. An update that must change two things together needs a clever design, like the helping in the paper above, or a lock.
- **ABA and memory reclamation.** Knowing when it is safe to free a node that other threads may still be looking at is the hardest part of lock-free code in languages without a garbage collector.
- **Very hard to get right.** Published lock-free algorithms have contained bugs that took years to find. Use a library's structures. Write your own only to learn, and then test it the way the [testing page](/distributed-systems/operations/testing/) describes.
- **It depends on the memory model.** Atomics come with [ordering guarantees](/distributed-systems/concurrency/memory-visibility/) that plain variables do not have. Mixing atomic and plain access to the same data brings back every problem on that page.

## Check yourself

<details class="check">
<summary>A CAS loop reads 5, computes 6, and the CAS fails. What does that tell the thread, and what must it do?</summary>
<p>Another thread changed the value after the read. The 6 was computed from stale data and must be thrown away. The thread reads again and recomputes from the fresh value.</p>
</details>

<details class="check">
<summary>Why is a paused thread harmless in a lock-free algorithm, and harmful when it holds a lock?</summary>
<p>A lock holder that is paused keeps everyone else waiting until it runs again. In a lock-free algorithm a paused thread holds nothing. Others carry on, and the worst that happens is that the paused thread's CAS fails when it wakes and it retries.</p>
</details>

<details class="check">
<summary>A value changes from A to B and back to A. Why does CAS succeed, and why can that be wrong?</summary>
<p>CAS compares only the current value with the expected one, and they are equal. It is wrong when the thread's other knowledge, such as "the node below A is B", was true the first time and is no longer true. A version stamp that increases on every change makes the comparison fail.</p>
</details>

<details class="check">
<summary>Two users load the same document, version 7. Both edit and save. How does a version check stop one silently overwriting the other?</summary>
<p>Each save says "write this if the version is still 7". The first succeeds and the version becomes 8. The second finds 8, fails, and the application can show the user the newer version to merge with. This is compare-and-swap with a network in the middle.</p>
</details>
