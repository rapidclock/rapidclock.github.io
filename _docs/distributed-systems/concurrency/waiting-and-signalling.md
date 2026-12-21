---
title: "Waiting for a Condition: Semaphores and Condition Variables"
description: A lock keeps threads out. Sometimes a thread needs to wait until something becomes true. Bounded buffers, condition variables, why the wait goes in a loop, lost wake-ups, semaphores and backpressure.
kind: concept
level: Intermediate
time: 24 min
prereqs:
  - /distributed-systems/concurrency/locks-and-deadlock/
next:
  - /distributed-systems/concurrency/message-passing/
papers:
  - hoare-1974
  - lampson-1980
---

## The problem

One thread reads lines from a file. Another parses them. They share a queue: the reader puts lines in, the parser takes them out.

A lock makes the queue safe to share. It does not answer two new questions. What should the parser do when the queue is empty? And what should the reader do when it is producing lines faster than the parser can handle, and the queue is using up all the memory?

Both threads need to *wait for something to become true*, and a lock has no way to say that.

## Building the idea

### Step 1: The bounded buffer

Give the queue a maximum size. This is a **bounded buffer**, and the two threads are traditionally called the **producer** and the **consumer**. It has two rules:

- A consumer that finds it empty waits until there is an item.
- A producer that finds it full waits until there is room.

The second rule is as important as the first. A full buffer that makes the producer wait is how a slow stage slows down the stage before it. That is called **backpressure**, and its absence is behind the overload failures later in this track.

### Step 2: Two ways to wait badly

**Spin.** The consumer takes the lock, looks, finds nothing, releases the lock and immediately tries again, in a loop. It works, and it burns a whole processor core doing nothing. This is **busy-waiting**.

**Sleep and poll.** The consumer checks, and if the buffer is empty sleeps for 10 milliseconds before checking again. Now it wastes less, and reacts up to 10 milliseconds late. Pick a shorter sleep and it wastes more.

What you want is for the consumer to sleep using no processor time at all, and to be woken at the moment an item arrives.

### Step 3: Sleeping while holding a lock does not work

The obvious attempt:

```text
acquire(lock)
if buffer is empty:
    sleep until woken
take an item
release(lock)
```

The consumer goes to sleep still holding the lock. The producer needs that lock to add an item. It can never add one, so it can never wake the consumer. Deadlock.

So release the lock before sleeping:

```text
acquire(lock)
if buffer is empty:
    release(lock)
                        <- producer adds an item and sends a wake-up here
    sleep until woken   <- nobody will ever wake this thread
    acquire(lock)
```

Now there is a gap between releasing and sleeping. If the producer runs in that gap, it sends its wake-up to a thread that is not asleep yet. The signal goes nowhere, and then the consumer falls asleep for good. This is the **lost wake-up**, one of the classic concurrency bugs.

### Step 4: The condition variable

The fix is an operation that does "release the lock and go to sleep" as one indivisible step, with no gap. An object that offers this is a **condition variable**. It has two operations, and it always works together with a lock:

- **wait**: release the lock and fall asleep, atomically. When woken, take the lock again before returning.
- **notify** (also called signal): wake one thread that is waiting, if there is one. **notify all** wakes every waiter.

A lock together with its condition variables is called a **monitor**.

```text
consumer                         producer
acquire(lock)                    acquire(lock)
while buffer is empty:           while buffer is full:
    wait(not_empty)                  wait(not_full)
take an item                     add an item
notify(not_full)                 notify(not_empty)
release(lock)                    release(lock)
```

There are two conditions here because threads wait for two different things. A consumer taking an item makes room, so it notifies `not_full`. A producer adding one notifies `not_empty`.

### Step 5: Why it must be `while`

Look at the consumer's `while buffer is empty`. With one consumer an `if` would do. With two it is a bug.

1. Consumer 1 finds the buffer empty and waits.
2. The producer adds an item and notifies. Consumer 1 is woken, but being woken only makes it *eligible* to run. It still has to get the lock back.
3. Before it does, consumer 2 arrives, takes the lock, sees an item and takes it.
4. Consumer 1 finally gets the lock and carries on from where it stopped. With an `if`, it does not look again. It takes from an empty buffer.

A wake-up is a hint that the condition *may* now be true. It is not a guarantee. Between the notify and the moment the woken thread actually runs, anything can happen. So the rule, with no exceptions: **always wait in a loop that rechecks the condition**.

Many systems are also allowed to wake a waiting thread for no reason at all, called a **spurious wake-up**. The loop handles that too.

### Step 6: Semaphores

A **semaphore** is an older and simpler tool: a counter with two operations. **Acquire** waits until the counter is above zero, then subtracts one. **Release** adds one and wakes a waiter. A semaphore that starts at 1 behaves like a lock. One that starts at N lets N threads in at once, which makes it the natural tool for limits: at most 10 connections to the database, at most 4 downloads at a time.

A bounded buffer of size N can be built from two semaphores, one counting free slots and one counting items.

### Step 7: You will usually use a queue

In practice you rarely write this by hand. Every language ships a thread-safe bounded queue that contains exactly this logic: `queue.Queue(maxsize=...)` in Python, a buffered channel in Go, `ArrayBlockingQueue` in Java. The reason to build it once is to understand what a blocking `get()` is doing, why `maxsize` matters, and what has gone wrong when a program hangs with every thread waiting.

## What people get wrong

- **"A notify hands the item to the waiter."** It only makes the waiter runnable. Before it gets the lock back, another thread may take the item, so the waiter must look again.
- **"`if` is fine, since there is only one consumer."** Today. The second consumer arrives in a later change, far from this code, and many systems may also wake a waiter for no reason. Waiting in a `while` loop costs nothing and is always right.
- **"Sleeping a little and checking again is good enough."** It trades wasted work against delay and gets neither right. A condition variable wakes the thread at the moment something changed and costs nothing while nothing has.
- **"Notify is remembered until someone waits."** A notify with nobody waiting is lost. That is why the condition lives in shared state checked under the lock, and the notify is only a prompt to check it.
- **"An unbounded queue is the safe default, because nothing is ever refused."** It hides overload until memory runs out, and by then every request in it is hours old. A bound is how a slow consumer tells a fast producer to slow down.
- **"A semaphore is just a lock that counts."** A lock has an owner, and only the owner may release it. A semaphore's permits can be released by any thread, which makes it right for limiting concurrency and for signalling, and easy to misuse as a mutex.

## Try it yourself

{% include viz.html type="bounded-buffer" %}

A buffer with two slots, one producer and two consumers. You choose which thread takes the next step.

1. Step a consumer first. It finds the buffer empty and moves into the waiting area.
2. Step the producer. It adds an item and notifies. Watch the waiting consumer move to "woken, needs the lock".
3. Before the woken consumer runs, step the *other* consumer and let it take the item. Then step the first one. With **recheck: while** it goes back to waiting.
4. Switch to **recheck: if** and repeat. The first consumer takes from an empty buffer.
5. Fill the buffer and step the producer again. It waits. That pause is backpressure.
6. Load **Lost wake-up**, where release and sleep are two separate steps, and find the schedule that leaves a consumer asleep for ever.

## Build it by hand

You will build a monitor (a lock with condition variables) inside the hand-made scheduler, use it for a bounded buffer, and run a producer and two consumers under thousands of random schedules. Then you will change one `while` to an `if` and let the scheduler find the schedule that breaks it.

### Build 1: The monitor's state

```python
Thread = Iterator[None]

class Monitor:
    """One lock, plus a list of sleeping threads for each condition."""

    def __init__(self) -> None:
        self.owner: str | None = None
        self.not_empty: list[str] = []  # consumers asleep until an item arrives
        self.not_full: list[str] = []  # producers asleep until there is room
```

`owner` is the name of the thread holding the lock, or `None`. Each condition is a list of the threads asleep on it. Threads are generators, as before: every `yield` is a point where the scheduler may run someone else.

### Build 2: Acquire

```python
def acquire(m: Monitor, me: str) -> Thread:
    while m.owner is not None:
        yield  # blocked: look again next time I am scheduled
    m.owner = me
```

A thread that finds the lock held yields and looks again the next time it is scheduled. In a simulation that is the simplest way to model "blocked". The test and the assignment have no `yield` between them, so two threads can never both see the lock as free.

### Build 3: Wait

This is the operation the whole page is about.

```python
def wait(m: Monitor, sleepers: list[str], me: str) -> Thread:
    m.owner = None  # release the lock and go to sleep, as one indivisible step
    sleepers.append(me)
    while me in sleepers:
        yield  # asleep until someone notifies
    yield from acquire(m, me)  # awake, but must win the lock back before continuing
```

The first two lines have no `yield` between them. Releasing the lock and joining the sleepers happen as one step, which is what prevents the lost wake-up. The thread then stays in the loop for as long as its name is in the list. When a notify removes it, it does not continue straight away. It calls `acquire` and competes for the lock like any other thread.

`yield from` runs another generator as part of this one, passing its yields through. It is how one simulated thread calls a function that may itself block.

### Build 4: Notify

```python
def notify(sleepers: list[str]) -> None:
    if sleepers:
        sleepers.pop(0)  # wake one sleeper; it still has to re-acquire the lock
```

Notify removes one sleeper from the list, and that is all. The notifier keeps the lock and carries on. If nobody is asleep, nothing happens and nothing is remembered.

### Build 5: The producer

```python
def producer(m: Monitor, buffer: list[int], capacity: int, items: list[int]) -> Thread:
    for item in items:
        yield from acquire(m, "producer")
        while len(buffer) >= capacity:
            yield from wait(m, m.not_full, "producer")
        buffer.append(item)
        notify(m.not_empty)
        m.owner = None
        yield
```

Take the lock. While the buffer is full, wait for room. Add the item, tell a sleeping consumer, release. The bare `yield` at the end lets other threads run between items.

### Build 6: The consumer, right and wrong

```python
def consumer(m: Monitor, buffer: list[int], me: str, taken: list[int], recheck: bool) -> Thread:
    yield from acquire(m, me)
    if recheck:
        while not buffer:  # correct: check again after every wake-up
            yield from wait(m, m.not_empty, me)
    elif not buffer:  # the bug: assume that being woken means an item is there
        yield from wait(m, m.not_empty, me)
    taken.append(buffer.pop(0))  # raises IndexError if the buffer is empty
    notify(m.not_full)
    m.owner = None
```

`recheck` switches between the two versions. The correct one loops: every time it wakes, it looks again. The buggy one waits at most once and then assumes there is an item. `buffer.pop(0)` on an empty list raises `IndexError`, which makes the bug announce itself.

### Build 7: A random scheduler and a verdict

```python
def run(seed: int, recheck: bool) -> str:
    rng = random.Random(seed)
    m, buffer, taken = Monitor(), [], []
    threads = [
        producer(m, buffer, 1, [10, 20]),
        consumer(m, buffer, "c1", taken, recheck),
        consumer(m, buffer, "c2", taken, recheck),
    ]
    while threads:
        thread = rng.choice(threads)  # the scheduler's decision
        try:
            next(thread)
        except StopIteration:
            threads.remove(thread)
        except IndexError:
            return "took from an empty buffer"
    return "ok" if sorted(taken) == [10, 20] else "wrong items"
```

One producer making two items, a buffer of size 1, and two consumers taking one item each. The scheduler picks any live thread at random each time. The seed fixes every choice, so a failing run can be repeated.

```python
for recheck in (False, True):
    results = Counter(run(seed, recheck) for seed in range(2000))
    label = "while (recheck)" if recheck else "if (no recheck)"
    print(f"{label:16} {dict(sorted(results.items()))}")
print("first failing seed with 'if':", next(s for s in range(2000) if run(s, False) != "ok"))
```

### Check it

- With `while`: 2,000 runs, all ok. With `if`: some runs take from an empty buffer.
- Print the order of scheduler choices for the first failing seed and match it against the four-step story in Step 5.
- Break it differently: in `wait`, put a `yield` between `m.owner = None` and `sleepers.append(me)`. That is the gap from Step 3. Some seeds now never finish, because a notify arrived before the thread was listed as asleep. Add a step limit to `run` and report those as "stuck".

### Take it further

1. Use one condition for both "not empty" and "not full", with several producers and consumers. Find the schedule in which a notify wakes the wrong kind of thread and everyone ends up asleep. Then fix it with a `notify_all` that wakes every sleeper.
2. Build a semaphore from the monitor: a counter, `acquire` that waits while it is zero, `release` that adds one and notifies.
3. Build the bounded buffer a second time, from two of your semaphores, with no explicit condition variables.
4. Write the same producer and consumers with real threads and `threading.Condition`, then throw that away and use `queue.Queue(maxsize=1)`. Read the source of `queue.Queue.get` in the standard library. You will recognise it.

## In code

The program builds a monitor inside the hand-made scheduler from the earlier pages, runs a producer and two consumers under 2,000 random schedules, and compares `if` with `while`.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
wait(condition):
    release the lock and join the condition's sleepers   (one indivisible step)
    sleep until notified
    acquire the lock again

notify(condition):
    wake one sleeper, if any

consumer:
    acquire the lock
    while buffer is empty:
        wait(not_empty)
    take an item
    notify(not_full)
    release the lock
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import Counter
from collections.abc import Iterator

Thread = Iterator[None]


class Monitor:
    """One lock, plus a list of sleeping threads for each condition."""

    def __init__(self) -> None:
        self.owner: str | None = None
        self.not_empty: list[str] = []  # consumers asleep until an item arrives
        self.not_full: list[str] = []  # producers asleep until there is room


def acquire(m: Monitor, me: str) -> Thread:
    while m.owner is not None:
        yield  # blocked: look again next time I am scheduled
    m.owner = me


def wait(m: Monitor, sleepers: list[str], me: str) -> Thread:
    m.owner = None  # release the lock and go to sleep, as one indivisible step
    sleepers.append(me)
    while me in sleepers:
        yield  # asleep until someone notifies
    yield from acquire(m, me)  # awake, but must win the lock back before continuing


def notify(sleepers: list[str]) -> None:
    if sleepers:
        sleepers.pop(0)  # wake one sleeper; it still has to re-acquire the lock


def producer(m: Monitor, buffer: list[int], capacity: int, items: list[int]) -> Thread:
    for item in items:
        yield from acquire(m, "producer")
        while len(buffer) >= capacity:
            yield from wait(m, m.not_full, "producer")
        buffer.append(item)
        notify(m.not_empty)
        m.owner = None
        yield


def consumer(m: Monitor, buffer: list[int], me: str, taken: list[int], recheck: bool) -> Thread:
    yield from acquire(m, me)
    if recheck:
        while not buffer:  # correct: check again after every wake-up
            yield from wait(m, m.not_empty, me)
    elif not buffer:  # the bug: assume that being woken means an item is there
        yield from wait(m, m.not_empty, me)
    taken.append(buffer.pop(0))  # raises IndexError if the buffer is empty
    notify(m.not_full)
    m.owner = None


def run(seed: int, recheck: bool) -> str:
    rng = random.Random(seed)
    m, buffer, taken = Monitor(), [], []
    threads = [
        producer(m, buffer, 1, [10, 20]),
        consumer(m, buffer, "c1", taken, recheck),
        consumer(m, buffer, "c2", taken, recheck),
    ]
    while threads:
        thread = rng.choice(threads)  # the scheduler's decision
        try:
            next(thread)
        except StopIteration:
            threads.remove(thread)
        except IndexError:
            return "took from an empty buffer"
    return "ok" if sorted(taken) == [10, 20] else "wrong items"


if __name__ == "__main__":
    for recheck in (False, True):
        results = Counter(run(seed, recheck) for seed in range(2000))
        label = "while (recheck)" if recheck else "if (no recheck)"
        print(f"{label:16} {dict(sorted(results.items()))}")
    print("first failing seed with 'if':", next(s for s in range(2000) if run(s, False) != "ok"))
```

</div>
</div>

Output:

```text
if (no recheck)  {'ok': 1861, 'took from an empty buffer': 139}
while (recheck)  {'ok': 2000}
first failing seed with 'if': 6
```

With `if`, about 7% of random schedules end with a consumer taking from an empty buffer. With `while`, none do. The failing seed can be replayed as often as needed, which a real threading bug never allows.

## Where it shows up

- **Thread-safe queues** in every language are bounded buffers with this logic inside.
- **Thread pools.** Idle workers wait on a condition for work to arrive.
- **Connection pools and rate limits** are semaphores: a fixed number of permits, and callers wait for one.
- **Go channels** are a bounded buffer offered as a language feature, which the [next page](/distributed-systems/concurrency/message-passing/) builds on.
- **Backpressure in distributed systems.** TCP's flow control, bounded queues in front of services and Kafka consumers that fall behind are the same idea across machines. The [overload page](/distributed-systems/operations/overload/) shows what happens to a queue with no bound.

## The papers

{% include paper.html id="hoare-1974" %}

{% include paper.html id="lampson-1980" %}

## Limits

- **A missed notify hangs silently.** If one code path changes the condition and forgets to notify, waiters sleep for ever. Nothing crashes and nothing is logged.
- **Notify one or notify all?** Waking one thread is efficient and wrong if waiters are waiting for different things on the same condition. Waking all is always safe and can cause a stampede in which every waiter wakes, one wins and the rest go back to sleep.
- **Waiting has no deadline unless you add one.** A plain wait trusts that the notify will come. Across machines that trust is misplaced, which is why everything in the distributed stages waits with a timeout.
- **An unbounded queue hides the problem.** Without a size limit the producer never waits, memory grows, and the failure arrives later and all at once.

## Check yourself

<details class="check">
<summary>Why must "release the lock" and "go to sleep" be a single indivisible step?</summary>
<p>If another thread can run between them, it may change the condition and send its notify before the first thread is asleep. The notify finds no sleeper and is lost, and the first thread then sleeps with nobody left to wake it.</p>
</details>

<details class="check">
<summary>A consumer is woken by a notify. Why can it not assume the buffer has an item?</summary>
<p>Being woken only makes it ready to run. It must get the lock back first, and another consumer may take the lock and the item before it does. The condition has to be checked again, so the wait belongs in a <code>while</code> loop.</p>
</details>

<details class="check">
<summary>A service puts incoming requests on an unbounded queue for a pool of workers. Traffic doubles and the workers cannot keep up. What happens, and what would a bounded queue change?</summary>
<p>The queue grows without limit, requests wait longer and longer, and memory eventually runs out. A bounded queue fills up and makes the producer wait or refuse new requests at once, so the overload is visible immediately and the work already accepted is still served in reasonable time.</p>
</details>

<details class="check">
<summary>You need to allow at most five threads to call a slow external service at the same time. Which tool fits, and why not a lock?</summary>
<p>A semaphore starting at 5. Each caller acquires a permit before the call and releases it after. A lock allows only one at a time, which is a semaphore of 1.</p>
</details>
