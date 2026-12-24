---
title: Threads, Interleavings and Race Conditions
description: Two threads, one counter and a lost update. What a thread is, why one line of code is several steps, how many ways two threads can interleave, and why this kind of bug survives testing.
kind: concept
level: Beginner
time: 30 min
as_of: 2026-12
next:
  - /distributed-systems/concurrency/locks-and-deadlock/
papers:
  - lu-2008
---

## The problem

Two bank tellers serve the same account at the same moment. Each deposits 1. The balance starts at 0 and ends at 1. One deposit has vanished, and no line of code is wrong.

This page finds out where the deposit went. It is the first of six on concurrency within a single machine. A distributed system is the same set of problems with the protection taken away, so it pays to see each problem clearly here first, where everything can be controlled. If you have read [Concurrency](/languages/general/detailed-concurrency/) in the Languages track, you know how to use threads and locks in Python, Rust and Go. These pages go underneath that: why the tools are shaped the way they are.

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

Two threads of three steps each make six steps in total. An interleaving is a choice of which three of the six slots belong to thread A, and there are 20 ways to choose. (With a third thread, there are nine slots. A's three can be chosen in 84 ways, and for each of them B's three in 20 ways out of the six that are left. That makes 84 × 20 = 1,680.)

Only 2 of the 20 give the right answer: all of A then all of B, or all of B then all of A. In the other 18, the second thread reads before the first has written, and one update is lost.

So the correct result is the rare case. Step 5 explains why it looks like the common one.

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

You are the scheduler. Step thread A and thread B yourself. First set **Increments per thread** to 1, so that the visual matches the steps above.

1. With the program **counter += 1, no lock**, find an ordering that ends with a counter of 1.
2. Find both orderings that give 2.
3. Try to find an ordering that gives 0 or 3. Work out why none exists.
4. Switch the program to **Atomic increment**, where the increment is a single step, and try to break it.
5. Go back to the first program and set **Increments per thread** to 2. What is the smallest value you can reach now?

<details class="check">
<summary>The smallest value, with two increments each</summary>
<p>It is 2. A reads 0 and is stopped. B does one whole increment, so the counter is 1. Now A writes its old 1 over it. B begins its second increment and reads this 1, and is stopped. A does its second increment whole. Then B writes 1 + 1 = 2, over everything that A has done. It can't be 1: for that, the very last write would have to come from a thread that has read a 0. But whoever writes last is in its second increment, and has read what its own first one or somebody else left behind, which is at least 1.</p>
</details>

## Build it by hand

You will build a tiny scheduler that runs two "threads" one step at a time in any order you give it, and then use it to try every possible order. Real threads would show the same bug, but rarely and never the same way twice. A scheduler you control shows it on demand.

### Build 1: Shared state

Begin the file with the imports. The later pieces need them.

```python
import random
from collections import Counter
from collections.abc import Iterator
from itertools import combinations
```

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

(The notes `s: Shared` and `-> Iterator[None]` say what goes in and what comes out. They are for people who read the program. Python itself ignores them, here and on all other pages.)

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
losing = [s for s in schedules if run(s) == 1]
print("  one that loses an update:", " ".join(losing[0]) if losing else "none")
```

`Counter` from the standard library counts how often each result came up. It has nothing to do with the counter that the threads share.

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
- Break it on purpose, in the good direction: delete both `yield` lines, and put a single `yield` after the write. A thread now reads, adds and writes in one turn, nobody can come in between, and the program prints `20 schedules: 20 end with 2, 0 end with 1`. Atomic means that there is no gap, and every `yield` between the read and the write is a gap. (Keep the one `yield`. A function without any is no longer a generator, and `next()` stops with a `TypeError`.)

### Take it further

Each exercise has its result in brackets, so that you can check your own program. The solutions are below.

1. **Three threads.** Add a third thread, and run every schedule for three. How many are there, and how do they end? (1,680. 1,404 of them end with 1, 270 with 2, and 6 with 3)
2. **Check, then act.** Write `withdraw` as a generator. It checks that the balance is at least 50, yields, and then subtracts 50. Run two of them against a balance of 50, in every possible order. (6 schedules. 4 end at -50, such as A B A B, and 2 at 0)
3. **A realistic scheduler.** Let the scheduler stay with one thread, and switch only with a small probability `p` at each `yield`. How many runs does it take on average until the first update is lost? (About 5 for `p = 0.1`, 50 for 0.01, and 500 for 0.001, which is 1 / (2p))
4. **Loaded five times.** Use real threads, as shown in [At work](#at-work-the-same-bug-with-real-threads). `get(key)` looks into a dictionary. If the key is missing, it calls `load(key)`, which takes 0.05 seconds, and stores the result. Five threads ask for the same key at once. How often does `load` run, and is that a bug? (5 times. The answers are right, and the work is done five times)

<details class="check" markdown="1">
<summary>Solution 1: three threads</summary>

```python
# Goes below the program from "In code".
def run_three(schedule: list[str]) -> int:
    shared = Shared()
    threads = {name: increment(shared) for name in "ABC"}
    for name in schedule:
        next(threads[name], None)
    return shared.counter


def schedules_of_three(steps: int) -> list[list[str]]:
    result = []
    for a_turns in combinations(range(3 * steps), steps):
        left = [i for i in range(3 * steps) if i not in a_turns]
        for b_turns in combinations(left, steps):
            schedule = ["C"] * (3 * steps)
            for i in a_turns:
                schedule[i] = "A"
            for i in b_turns:
                schedule[i] = "B"
            result.append(schedule)
    return result


if __name__ == "__main__":
    three = schedules_of_three(3)
    results = Counter(map(run_three, three))
    print(len(three), "schedules:", sorted(results.items()))
```

```text
1680 schedules: [(1, 1404), (2, 270), (3, 6)]
```

First choose A's turns among all nine. Then choose B's among those that are left, and C gets the rest. Only 6 schedules in 1,680 are right, one for each order in which three threads can run whole.

The number grows fast. With five steps for each thread there are 756,756.

</details>

<details class="check" markdown="1">
<summary>Solution 2: check, then act</summary>

```python
# Goes below the program from "In code".
class Account:
    def __init__(self) -> None:
        self.balance = 50


def withdraw(account: Account) -> Iterator[None]:
    if account.balance >= 50:  # check
        yield  # the gap
        account.balance -= 50  # act


def run_withdrawals(schedule: list[str]) -> int:
    account = Account()
    threads = {"A": withdraw(account), "B": withdraw(account)}
    for name in schedule:
        next(threads[name], None)
    return account.balance


if __name__ == "__main__":
    for schedule in all_schedules(2):
        print(" ".join(schedule), "->", run_withdrawals(schedule))
```

```text
A A B B -> 0
A B A B -> -50
A B B A -> -50
B A A B -> -50
B A B A -> -50
B B A A -> 0
```

Each of the two accesses is a single step here. The balance goes below zero anyway, because the decision and the act are two steps.

</details>

<details class="check" markdown="1">
<summary>Solution 3: a realistic scheduler</summary>

```python
# Goes below the program from "In code".
def run_lazily(p: float, rng: random.Random) -> int:
    """Stay with one thread, and switch only with probability p."""
    shared = Shared()
    threads = {"A": increment(shared), "B": increment(shared)}
    now = rng.choice("AB")
    while threads:
        if next(threads[now], "done") == "done":  # it has finished
            del threads[now]
        others = [name for name in threads if name != now]
        if others and (now not in threads or rng.random() < p):
            now = others[0]
    return shared.counter


def runs_until_a_loss(p: float, rng: random.Random) -> int:
    runs = 1
    while run_lazily(p, rng) == 2:
        runs += 1
    return runs


if __name__ == "__main__":
    rng = random.Random(1)
    for p in (0.1, 0.01, 0.001):
        tries = [runs_until_a_loss(p, rng) for _ in range(300)]
        average = sum(tries) / len(tries)
        print(f"p = {p}: {average:.0f} runs, 1 / (2p) = {1 / (2 * p):.0f}")
```

```text
p = 0.1: 5 runs, 1 / (2p) = 5
p = 0.01: 49 runs, 1 / (2p) = 50
p = 0.001: 512 runs, 1 / (2p) = 500
```

`next(thread, "done")` gives `None` when the thread pauses at a `yield`, and `"done"` when it is over. That is how the scheduler sees the end.

There are two gaps in which a switch does harm, so a run loses an update with a probability of about 2p. And if something happens in one of ten runs, you wait ten runs for it on average. So it takes about 1 / (2p) runs. A real switch lands in one given gap perhaps once in a hundred thousand times. That is the reason why ten thousand green test runs say so little.

</details>

<details class="check" markdown="1">
<summary>Solution 4: loaded five times</summary>

```python
import threading
import time

cache: dict[str, str] = {}
loads: list[str] = []


def load(key: str) -> str:
    loads.append(key)
    time.sleep(0.05)  # a slow database
    return key.upper()


def get(key: str) -> str:
    if key not in cache:  # check
        cache[key] = load(key)  # act
    return cache[key]


if __name__ == "__main__":
    threads = [threading.Thread(target=get, args=("ann",)) for _ in range(5)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("cache:", cache, "loads:", len(loads))
```

```text
cache: {'ann': 'ANN'} loads: 5
```

It is the check-then-act race again. Whether it does harm depends on `load`. Here it only wastes work. If `load` charged a card, there would be five charges. And when a thousand threads miss at the same moment, the database gets a thousand equal questions, which can bring it down. The repair is that one of them asks and the others wait for its answer. You can build it after [the next but one page](/distributed-systems/concurrency/waiting-and-signalling/), and [Caches](/distributed-systems/scaling/caches/#step-7-six-hundred-ask-at-once) shows it at work.

</details>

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
    losing = [s for s in schedules if run(s) == 1]
    print("  one that loses an update:", " ".join(losing[0]) if losing else "none")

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

## At work: the same bug with real threads

In a real program, the operating system is the scheduler. This is how a thread is started and awaited:

```python
import threading

thread = threading.Thread(target=work, args=(1,))  # work is any function of yours
thread.start()  # from here on, it runs beside the rest of the program
thread.join()   # wait until it has finished
```

You will often not write these lines yourself. A web framework, a job runner or a `ThreadPoolExecutor` starts the threads, and your function runs in several of them at once without a word about it in your own code. So ask of every function that touches shared data: can this run twice at the same moment?

The next program runs both races of this page with real threads.

```python
import threading
import time

counter = 0
balance = 50


def plus_one(n: int) -> int:
    return n + 1


def count_up() -> None:
    global counter
    for _ in range(1_000_000):
        counter = plus_one(counter)  # a call between read and write


def withdraw() -> None:
    global balance
    if balance >= 50:  # check
        time.sleep(0.01)  # make the gap wide enough to hit
        balance -= 50  # act


def two_at_once(task) -> None:
    threads = [threading.Thread(target=task) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


if __name__ == "__main__":
    two_at_once(count_up)
    print("2 x 1,000,000 increments, some of them lost:", counter < 2_000_000)
    negative = 0
    for _ in range(20):
        balance = 50
        two_at_once(withdraw)
        negative += balance < 0
    print(f"two withdrawals of 50 from 50: negative in {negative} of 20 runs")
```

```text
2 x 1,000,000 increments, some of them lost: True
two withdrawals of 50 from 50: negative in 20 of 20 runs
```

Both tricks in it are worth remembering.

**The call between the read and the write.** Write `counter += 1` in the loop, and the standard Python counts to exactly 2,000,000 nearly every time. The bug is still there, and the box about the GIL above says why it stays hidden. Real code seldom reads and writes in one breath. It calls something in between, and then six runs of this loop ended between 1,320,843 and 1,712,126.

**The sleep in the gap.** This is the quickest way to test a suspicion in code that you did not write. Find the line that decides and the line that acts on the decision. Put a short `time.sleep` between them, and let two threads call the function at the same moment, as `two_at_once` does. If the result is wrong with the sleep, then it is wrong without it as well, only more rarely.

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
<p>Nine steps, three per thread, can be ordered in 1,680 ways. The program from the first exercise counts them. The smallest final value is 1: all three read 0 before any of them writes, and each then writes 1. From 20 orderings to 1,680 for one extra thread is why reasoning by listing cases stops working almost at once.</p>
</details>
