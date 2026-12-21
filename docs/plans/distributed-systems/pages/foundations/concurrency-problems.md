---
title: Concurrency Bugs on One Machine
description: Race conditions, locks, deadlock and compare-and-swap on a single computer, and the three comforts of one machine that disappear when the threads become separate servers.
kind: concept
level: Beginner
time: 12 min
prereqs:
  - /distributed-systems/foundations/why-distributed/
next:
  - /distributed-systems/foundations/partial-failure/
  - /distributed-systems/transactions/isolation/
papers:
  - dijkstra-1965
---

## The problem

Two bank tellers serve the same account at the same moment. Each deposits 1. The balance starts at 0 and ends at 1. One deposit has vanished, and no line of code is wrong.

Distributed systems are concurrency problems with worse luck. So before adding a network, get the single-machine version clear. If you have read [Concurrency](/languages/general/detailed-concurrency/) in the Languages track, this is a short recap with a different goal: spotting the ideas that return later under new names.

## Building the idea

### Step 1: One line is three steps

`counter = counter + 1` looks like one action. The machine does three:

```text
tmp = counter      read
tmp = tmp + 1      compute
counter = tmp      write
```

### Step 2: The scheduler picks the order

With two threads, the operating system may switch between them after any step. Each possible ordering is an **interleaving**. Here is a bad one:

```text
A: read 0
B: read 0
A: write 1
B: write 1      B never saw A's write, and overwrites it
```

Two threads of three steps each have 20 interleavings. Only 2 give the right answer: all of A then all of B, or the reverse. The other 18 lose an update. A bug whose result depends on timing is a **race condition**.

### Step 3: Make the steps indivisible with a lock

The three steps form a **critical section**: code that must not be interleaved with itself. A **lock** (or mutex) lets one thread in at a time. Everyone else waits. The 18 bad interleavings become impossible.

### Step 4: Locks bring deadlock

Thread A holds lock 1 and wants lock 2. Thread B holds lock 2 and wants lock 1. Both wait forever. The standard fix is a rule: **everyone takes locks in the same order**.

### Step 5: Compare-and-swap, the lock-free way

Instead of excluding others, detect them. **Compare-and-swap (CAS)** is a single indivisible instruction: "set the value to `new`, but only if it is still `expected`". If someone else got in first, the CAS fails and you retry with the fresh value.

```text
loop:
    seen = counter
    if compare_and_swap(counter, expected = seen, new = seen + 1):
        done
```

Hold on to this idea. "Write only if nothing changed since I looked" is the single most reused trick in this track. It returns as conditional writes, version checks, fencing tokens and ballot numbers.

### Step 6: What one machine gives you for free

Locks and CAS work on one machine because of three comforts:

1. **Shared memory.** Every thread sees the same `counter`. There is one copy of the truth.
2. **Reliable signals.** When a thread releases a lock, the waiter is told, always and at once.
3. **Failing together.** If the process crashes, every thread stops. No thread is left holding a lock while the others wonder.

Spread the threads across machines and all three go. There is no shared memory, only messages. Messages can be lost or late. And one machine can die while holding the lock. The rest of the track rebuilds these comforts, one at a time, at a price.

## Try it yourself

{% include viz.html type="race" %}

You are the scheduler. Step thread A and thread B yourself.

1. In **unsafe** mode, find an ordering that ends with `counter = 1`.
2. Find one of the two orderings that gives the right answer.
3. Switch to **mutex** and try to break it.
4. Switch to the two-lock scenario and produce a deadlock.

## In code

A real thread race depends on timing, so it gives different results each run. To make it repeatable, the program below acts as its own scheduler: each thread is a generator that pauses at every `yield`, and a seeded random number generator decides who runs next.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
unsafe increment:            compare-and-swap increment:
    tmp = counter                loop:
    tmp = tmp + 1                    seen = counter
    counter = tmp                    new = seen + 1
                                     if counter is still seen:
                                         counter = new      (one indivisible step)
                                         stop
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import Counter
from collections.abc import Callable, Iterator


class Shared:
    def __init__(self) -> None:
        self.counter = 0


def unsafe_increment(s: Shared) -> Iterator[None]:
    tmp = s.counter  # read
    yield  # the scheduler may switch threads here
    tmp += 1
    yield
    s.counter = tmp  # write


def cas_increment(s: Shared) -> Iterator[None]:
    while True:
        seen = s.counter
        yield
        new = seen + 1
        yield
        if s.counter == seen:  # compare-and-swap: no yield, so indivisible
            s.counter = new
            return
        # someone else wrote first: go round again with the fresh value


def run(make_thread: Callable[[Shared], Iterator[None]], seed: int) -> int:
    rng = random.Random(seed)
    shared = Shared()
    threads = [make_thread(shared), make_thread(shared)]
    while threads:
        thread = rng.choice(threads)  # the scheduler's decision
        try:
            next(thread)
        except StopIteration:
            threads.remove(thread)
    return shared.counter


if __name__ == "__main__":
    for name, fn in [("unsafe", unsafe_increment), ("compare-and-swap", cas_increment)]:
        results = Counter(run(fn, seed) for seed in range(10_000))
        print(f"{name:17} final counter: {dict(sorted(results.items()))}")
```

</div>
</div>

Output:

```text
unsafe            final counter: {1: 7496, 2: 2504}
compare-and-swap  final counter: {2: 10000}
```

Out of 10,000 random schedules, the unsafe version loses an update in most of them. The CAS version never does.

## The paper

{% include paper.html id="dijkstra-1965" %}

One page long. Dijkstra states the mutual exclusion problem precisely for the first time: several processes, each with a critical section, and at most one may be inside at any moment. He also sets the two demands that every later algorithm is judged by. Nothing bad ever happens (two inside at once), and something good eventually happens (a process that wants in gets in). Those two demands are now called **safety** and **liveness**, and you will meet them again on nearly every page.

## Where it shows up

- **Lost updates in web apps.** Two requests read a row, change it in memory and write it back. The database page on [isolation levels](/distributed-systems/transactions/isolation/) is about this bug.
- **Check-then-act.** `if not exists(file): create(file)` is a race on any shared resource, local or remote.
- **CAS everywhere.** CPU instructions (`lock cmpxchg` on x86), `AtomicInteger` in Java, `UPDATE ... WHERE version = 7` in SQL, `If-Match` headers in HTTP, and transactions in etcd are all the same idea at different sizes.

## Limits

- **Locks don't compose.** Two correct, locked pieces of code can deadlock when combined.
- **Races hide.** A schedule that triggers the bug may occur once in a million runs, and never under a debugger. Tests that pass prove little. The page on [testing](/distributed-systems/operations/testing/) shows how to search schedules on purpose.
- **CAS can spin.** Under heavy contention many threads retry over and over. A lock that makes them queue may be faster.
- **Everything here assumed one machine.** A lock held by a crashed server, or a CAS whose reply is lost, needs ideas from the next pages.

## Check yourself

<details class="check">
<summary>Two threads each run the three-step increment once. Why do only 2 of the 20 interleavings give 2?</summary>
<p>The result is right only if one thread writes before the other reads. That means one thread runs all three steps first. There are two ways to choose which thread goes first. In every other ordering both threads read 0.</p>
</details>

<details class="check">
<summary>A CAS loop reads 5, computes 6, and the CAS fails. What does that tell the thread, and what must it do?</summary>
<p>Another thread changed the value after the read. The 6 was computed from stale data and must be thrown away. The thread reads again and recomputes.</p>
</details>

<details class="check">
<summary>A thread takes a lock and the whole process crashes. Why is that not a problem on one machine, and why is it a problem when the lock holder is a separate server?</summary>
<p>On one machine the crash kills every thread, so nobody is left waiting. Across machines the other servers keep running and wait for a release that will never come. They also cannot tell a crashed holder from a slow one.</p>
</details>
