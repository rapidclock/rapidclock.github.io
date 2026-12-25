---
title: Threads, Interleavings and Race Conditions
description: Two threads, one counter and a lost update. What a thread is, why one line of code is several steps, how many ways two threads can interleave, and why this kind of bug survives testing.
kind: concept
level: Beginner
time: 22 min
as_of: 2026-12
next:
  - /distributed-systems/concurrency/locks-and-deadlock/
papers:
  - lu-2008
---

## The problem

Two bank tellers serve the same account at the same moment. Each deposits 1. The balance starts at 0 and ends at 1. One deposit has vanished, and no line of code is wrong.

This page finds out where the deposit went. It is the first of six on concurrency within a single machine. A distributed system is the same set of problems with the safety nets removed, so it pays to see each problem clearly here first, where everything can be controlled. If you have read [Concurrency](/languages/general/detailed-concurrency/) in the Languages track, you know how to use threads and locks in Python, Rust and Go. These pages go underneath that: why the tools are shaped the way they are.

## Building the idea

### Step 1: What a thread is

A **process** is a running program with its own private memory. A **thread** is one sequence of instructions being carried out inside a process. A process can have several threads, and they all share the process's memory: the same variables, the same objects.

Sharing memory is what makes threads convenient, because they can cooperate without copying data around. It is also the source of everything on this page.

Two words that are often mixed up. **Concurrency** means several tasks are in progress during the same period, taking turns. **Parallelism** means several tasks are executing at the same instant on different processor cores. The bugs below need only concurrency. A single core switching between two threads is enough.

### Step 2: One line is three steps

`counter = counter + 1` looks like one action. The machine does three:

```text
tmp = counter      read the shared value into a private place
tmp = tmp + 1      compute
counter = tmp      write the result back
```

Each thread has its own `tmp`. Only `counter` is shared.

### Step 3: The scheduler picks the order

The **scheduler** is the part of the operating system that decides which thread runs next and for how long. It may pause a thread after any step and run another. Your program is not consulted.

Each possible ordering of the two threads' steps is called an **interleaving**. Here is a bad one:

```text
A: read 0
B: read 0
A: write 1
B: write 1      B never saw A's write, and overwrites it
```

Both threads read 0. Both computed 1. The second write did not add to the first, it replaced it.

### Step 4: Count the interleavings

Two threads of three steps each make six steps in total. An interleaving is a choice of which three of the six slots belong to thread A, and there are 20 ways to choose.

Only 2 of the 20 give the right answer: all of A then all of B, or all of B then all of A. In the other 18, the second thread reads before the first has written, and one update is lost.

So the correct result is the rare case. It only looks like the common one because of the next step.

### Step 5: Why it works on your machine

Real schedulers do not pick among the 20 orderings evenly. A thread usually runs for milliseconds before being paused, which is millions of instructions. The three steps of an increment take nanoseconds. The chance that a switch lands in exactly that gap is tiny, so a test that runs the code a thousand times will very likely pass.

Then the code goes to production, runs a billion times a day on a busier machine with more cores, and fails a few times a week. It fails differently each time, and never when a debugger is attached, because the debugger changes the timing.

A bug whose appearance depends on timing is called a **race condition**. The name comes from the two threads racing to the shared data, with the result depending on who gets there first.

### Step 6: Two kinds of race

The term covers two related things, and it helps to tell them apart.

A **data race** is the low-level kind: two threads touch the same memory at the same time, at least one of them writes, and nothing coordinates them. The lost deposit is a data race.

A **race condition** in the wider sense is any result that depends on timing, even when each individual access is safe. The classic shape is **check-then-act**:

```text
if balance >= 50:        check
    balance = balance - 50   act
```

Two threads can both pass the check before either acts, and the account goes negative. Making each line safe on its own does not help. The check and the action have to be one unit.

### Step 7: What has to be true for this to go wrong

Three things, all at once:

1. **Shared** data.
2. That is **changed** by at least one thread.
3. With **no coordination** between the threads.

Take any one away and the race is gone. The rest of this stage is three ways of doing that. Locks add coordination. Atomic operations remove the gap between steps. Message passing stops sharing altogether. Data that is never changed after it is created is safe with no effort at all, which is why so many designs later in this track keep data immutable.

<div class="callout callout-warn" markdown="1">
**Python and the GIL.** The standard Python interpreter has a global interpreter lock (GIL) that lets only one thread run Python code at a time. That does not make `counter += 1` safe in principle: the statement is several interpreter instructions, and the interpreter can switch threads between instructions. In practice, since Python 3.10 the interpreter only switches at certain points, so a simple loop of increments almost never shows the bug. It is hidden, not fixed. The free-threaded build of Python, experimental in 3.13 and officially supported as an option since 3.14, has no GIL and runs threads truly in parallel, and there the same loop loses updates readily. The programs on these pages act as their own scheduler, so that every interleaving can be produced on demand in any Python.
</div>

## What people get wrong

- **"One line of code is one step."** `counter = counter + 1` is a read, an add and a write, and the scheduler may stop a thread between any two of them. What counts as a step is decided by the machine, never by how the source is laid out.
- **"It passed ten thousand runs, so it is correct."** Those runs sampled the interleavings your machine's scheduler happens to produce. The bad ones are rare there and still exist. Testing shows a race is present. It cannot show one is absent.
- **"Races need multiple cores."** One core switching between two threads is enough. The bug is in the order of steps, and a single core can produce every order.
- **"Python has the GIL, so my threads are safe."** The GIL makes each interpreter instruction indivisible. Your statement is several instructions, and a check followed by an action is several statements.
- **"Each access is protected, so the code is safe."** Check-then-act is two safe accesses with a gap between them. The unit that must be indivisible is the decision together with what it decides.
- **"Sharing is the problem."** Sharing *changing* data without coordination is. Ten threads reading the same immutable object need nothing at all, which is why so much of this track turns state into data that is never modified.

## Try it yourself

{% include viz.html type="race" %}

You are the scheduler. Step thread A and thread B yourself.

1. In **unsafe** mode, find an ordering that ends with `counter = 1`.
2. Find both orderings that give 2.
3. Try to find an ordering that gives 0 or 3. Work out why none exists.
4. Switch to **atomic** mode, where the increment is a single step, and try to break it.

## Build it by hand

You will build a tiny scheduler that runs two "threads" one step at a time in any order you give it, and then use it to try every possible order. Real threads would show the same bug, but rarely and never the same way twice. A scheduler you control shows it on demand.

### Build 1: Shared state

Both threads need to touch the same thing. One object holding one number is enough.

```python
class Shared:
    def __init__(self) -> None:
        self.counter = 0
```

### Build 2: A thread that can be paused between steps

The trick of the whole program is to write each thread as a **generator**. A generator is a Python function that contains `yield`. Calling it does not run it. It hands back an object, and each call to `next()` on that object runs the function up to its next `yield` and pauses there. So every `yield` marks a point where the scheduler may switch to the other thread.

```python
def increment(s: Shared) -> Iterator[None]:
    tmp = s.counter  # read
    yield  # the scheduler may switch threads here
    tmp += 1  # compute, on a private copy
    yield
    s.counter = tmp  # write
```

Three steps, exactly the read, compute and write from Step 2. `tmp` is the thread's private copy. The bug lives in the gap between reading `s.counter` and writing it back.

### Build 3: Run one schedule

A **schedule** is a list of names saying whose turn it is at each moment. The runner creates fresh shared state and two fresh threads, then gives each named thread one step, in order.

```python
def run(schedule: list[str]) -> int:
    """Run threads A and B in exactly the given order of turns."""
    shared = Shared()
    threads = {"A": increment(shared), "B": increment(shared)}
    for name in schedule:
        next(threads[name], None)  # one step; None if that thread has finished
    return shared.counter
```

`next(thread, None)` advances a generator by one step, and returns `None` without complaint if that generator has already finished.

### Build 4: Generate every schedule

A schedule for two three-step threads has six slots. Choose which three are A's, and the rest are B's. `combinations(range(6), 3)` lists every way to choose three positions out of six.

```python
def all_schedules(steps: int) -> list[list[str]]:
    """Every way to interleave two threads of `steps` steps each."""
    schedules = []
    for a_turns in combinations(range(2 * steps), steps):
        schedules.append(["A" if i in a_turns else "B" for i in range(2 * steps)])
    return schedules
```

### Build 5: Run them all

```python
schedules = all_schedules(3)
results = Counter(run(s) for s in schedules)
print(f"{len(schedules)} schedules: {results[2]} end with 2, {results[1]} end with 1")
for s in schedules:
    if run(s) == 2:
        print("  correct:", " ".join(s))
print("  one that loses an update:", " ".join(next(s for s in schedules if run(s) == 1)))
```

Twenty schedules, two correct. The program prints both correct ones, and they are the two you would expect: one thread runs completely before the other starts.

### Build 6: Sample at random

```python
rng = random.Random(1)
sample = Counter(run(rng.choice(schedules)) for _ in range(1000))
print(f"1000 random schedules: wrong {sample[1]} times")
```

`random.Random(1)` is a random number generator with a fixed starting point, called its **seed**. The same seed gives the same sequence of choices, so the run can be repeated exactly. Real schedulers give you no such thing, which is why real race conditions are so hard to reproduce.

### Check it

- 20 schedules, 2 ending with 2 and 18 ending with 1. No schedule ends with 0 or 3.
- Break it on purpose, in the good direction: delete both `yield` lines. The thread can no longer be interrupted, each takes one turn to finish, and every schedule gives 2. Atomic means no gap, and one `yield` is a gap.
- Add a third thread and extend `all_schedules`. Count the schedules, and find the smallest final counter that is possible.

### Take it further

1. Write the check-then-act race: a `withdraw` generator that checks the balance, yields, and then subtracts. Find a schedule that leaves the balance negative.
2. Rewrite `increment` with real `threading.Thread` objects and a loop of a million increments. Run it on the standard interpreter and, if you can install it, on the free-threaded build. Compare how often the bug shows with how reliably your scheduler found it.
3. Make the scheduler realistic: switch threads only with a small probability at each `yield`. Measure how many runs it takes to see the first lost update, as that probability shrinks.

## In code

The program below is its own scheduler. It runs every one of the 20 interleavings and counts the results.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
thread increment:
    tmp = counter          (the scheduler may switch here)
    tmp = tmp + 1          (and here)
    counter = tmp

for every way to interleave thread A and thread B:
    counter = 0
    run the steps in that order
    record the final counter
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import Counter
from collections.abc import Iterator
from itertools import combinations


class Shared:
    def __init__(self) -> None:
        self.counter = 0


def increment(s: Shared) -> Iterator[None]:
    tmp = s.counter  # read
    yield  # the scheduler may switch threads here
    tmp += 1  # compute, on a private copy
    yield
    s.counter = tmp  # write


def run(schedule: list[str]) -> int:
    """Run threads A and B in exactly the given order of turns."""
    shared = Shared()
    threads = {"A": increment(shared), "B": increment(shared)}
    for name in schedule:
        next(threads[name], None)  # one step; None if that thread has finished
    return shared.counter


def all_schedules(steps: int) -> list[list[str]]:
    """Every way to interleave two threads of `steps` steps each."""
    schedules = []
    for a_turns in combinations(range(2 * steps), steps):
        schedules.append(["A" if i in a_turns else "B" for i in range(2 * steps)])
    return schedules


if __name__ == "__main__":
    schedules = all_schedules(3)
    results = Counter(run(s) for s in schedules)
    print(f"{len(schedules)} schedules: {results[2]} end with 2, {results[1]} end with 1")
    for s in schedules:
        if run(s) == 2:
            print("  correct:", " ".join(s))
    print("  one that loses an update:", " ".join(next(s for s in schedules if run(s) == 1)))

    rng = random.Random(1)
    sample = Counter(run(rng.choice(schedules)) for _ in range(1000))
    print(f"1000 random schedules: wrong {sample[1]} times")
```

</div>
</div>

Output:

```text
20 schedules: 2 end with 2, 18 end with 1
  correct: A A A B B B
  correct: B B B A A A
  one that loses an update: A A B A B B
1000 random schedules: wrong 900 times
```

Chosen evenly, 9 schedules in 10 are wrong. A real scheduler picks the two good ones nearly every time, which is what makes the bug so hard to catch.

## Where it shows up

- **Lost updates in web apps.** Two requests read a row, change it in memory and write it back. The page on [isolation levels](/distributed-systems/transactions/isolation/) is about this bug inside a database.
- **Check-then-act on files.** `if not exists(file): create(file)` is a race between processes, with the file system as the shared data.
- **Counters and caches.** Hit counters, connection pools and "load it if it is not cached yet" code are where most first races are found.
- **Retries arriving together.** On the [retries page](/distributed-systems/foundations/retries-and-idempotency/), two copies of one request race to insert the same key.
- **Distributed systems.** Replace "thread" with "server" and "scheduler" with "network", and every page after this stage is about interleavings you do not control.

## The paper

Most writing about concurrency bugs is theory. This paper is fieldwork.

{% include paper.html id="lu-2008" %}

## Limits

- **Testing does not find races.** A test exercises a few interleavings out of an enormous number. Passing means the bad ones did not happen this time. The page on [testing](/distributed-systems/operations/testing/) shows how to search interleavings on purpose, which is what this page's program does at small scale.
- **The count explodes.** Two threads of 3 steps have 20 interleavings. Two threads of 10 steps have 184,756. Three threads of 10 steps have more than five trillion. Exhaustive checking only works on small models.
- **This model is still too kind.** It assumes that steps happen one at a time in some order and that a write is visible to everyone at once. Real processors break both assumptions, as the page on [memory models](/distributed-systems/concurrency/memory-visibility/) shows.

## Check yourself

<details class="check">
<summary>Two threads each run the three-step increment once. Why do only 2 of the 20 interleavings give 2?</summary>
<p>The result is right only if one thread writes before the other reads. That means one thread runs all three steps first. There are two ways to choose which thread goes first. In every other ordering both threads read 0.</p>
</details>

<details class="check">
<summary>Can the final counter be 0? Can it be 3?</summary>
<p>No to both. Each thread writes the value it read plus one, and the smallest value it can read is 0, so the final write is at least 1. Neither thread can read more than 1, so no write is more than 2.</p>
</details>

<details class="check">
<summary>A colleague says the code must be fine because the test suite ran it 10,000 times without a failure. What is wrong with that argument?</summary>
<p>The test ran 10,000 times under one machine's scheduler, which rarely pauses a thread inside a three-instruction window. The bad interleavings exist whether or not the test happened to hit them. Different hardware, more load or more cores will change the timing and expose them.</p>
</details>

<details class="check">
<summary>A program has ten threads that all read the same configuration object and never change it. Is there a race?</summary>
<p>No. A race needs shared data that at least one thread changes. Data that is only read is safe to share without any coordination.</p>
</details>

<details class="check">
<summary>Three threads each run the three-step increment once. How many interleavings are there, and what is the smallest possible final value?</summary>
<p>Nine steps, three per thread: 9! / (3! × 3! × 3!) = 1,680 interleavings. The smallest final value is 1: all three read 0 before any of them writes, and each then writes 1. From 20 orderings to 1,680 for one extra thread is why reasoning by listing cases stops working almost at once.</p>
</details>
