---
title: Locks, Critical Sections and Deadlock
description: How a lock turns several steps into one, what it is built from, and the new bug it brings. Deadlock, its four conditions, lock ordering, and the cousins livelock and starvation.
kind: concept
level: Beginner
time: 24 min
prereqs:
  - /distributed-systems/concurrency/threads-and-races/
next:
  - /distributed-systems/concurrency/waiting-and-signalling/
  - /distributed-systems/concurrency/atomics-and-cas/
papers:
  - dijkstra-1965
  - coffman-1971
---

## The problem

The [previous page](/distributed-systems/concurrency/threads-and-races/) ended with a counter that loses updates in 18 of 20 interleavings. The fix sounds simple: let only one thread at a time run the three steps.

Doing that brings a second problem. A bank transfer needs two accounts at once. Thread A locks account 1 and reaches for account 2. Thread B has locked account 2 and is reaching for account 1. Each waits for the other. Neither will ever move. The program has not crashed and is using no processor time. It has simply stopped.

## Building the idea

### Step 1: The critical section

A stretch of code that must not be interleaved with other threads touching the same data is a **critical section**. For the counter it is the read, the add and the write together.

The goal is **mutual exclusion**: at most one thread inside the critical section at any moment.

### Step 2: A lock

A **lock**, also called a **mutex** (short for mutual exclusion), is an object with two operations:

- **acquire** (or lock): if nobody holds the lock, take it and continue. If someone does, wait until they let go.
- **release** (or unlock): give the lock up, so that one waiting thread can take it.

Wrap the critical section in the pair:

```text
acquire(m)
tmp = counter
tmp = tmp + 1
counter = tmp
release(m)
```

The scheduler may still pause the thread anywhere. But any other thread that tries to enter gets stuck at its own `acquire` until the first has finished. The 18 bad interleavings become impossible.

### Step 3: What a lock is made of

A lock looks like the very problem it solves. "If nobody holds it, take it" is a check followed by an action, and two threads could both pass the check.

The way out is in the hardware. Every processor has an instruction that reads a memory location and writes to it as one indivisible step. The oldest is **test-and-set**: write "taken" into a flag and report what was there before, with no gap in between. If the old value was "free", you have the lock. If it was "taken", you have changed nothing and must wait.

So a lock does not remove the need for an indivisible step. It takes the one tiny indivisible step that hardware offers and uses it to make an arbitrarily long stretch of your code behave as indivisible. The [atomics page](/distributed-systems/concurrency/atomics-and-cas/) uses the same hardware step directly.

### Step 4: Rules for using locks well

- **A lock protects data, not code.** Decide which data each lock guards, and take that lock on every access to it, reads included. One unprotected access anywhere brings the race back.
- **Hold it across the whole unit.** In check-then-act, the check and the act must sit inside one acquire and release. Locking each separately protects nothing.
- **Hold it briefly.** Every other thread that needs the data is waiting. Do slow work, such as network calls, outside the lock.
- **Always release.** If the code inside can fail, release in a `finally` block, or with Python's `with` statement, which releases for you however the block ends.

How much one lock should guard is a real trade. One lock around everything, **coarse-grained** locking, is easy to get right and makes threads queue. Many small locks, **fine-grained** locking, let threads work side by side and lead to the next problem.

### Step 5: Deadlock

With two locks, a thread can hold one while waiting for the other.

```text
thread A                 thread B
acquire(account 1)       acquire(account 2)
acquire(account 2)  ...  acquire(account 1)  ...
     waits for B              waits for A
```

This is **deadlock**: a set of threads, each waiting for something that another thread in the set holds. Nothing in the set can ever proceed.

Deadlock needs four things to be true at once:

1. **Mutual exclusion.** The resource can be held by one thread only.
2. **Hold and wait.** A thread keeps what it has while waiting for more.
3. **No preemption.** Nobody can take a lock away from its holder.
4. **Circular wait.** There is a cycle: A waits for B, and B waits for A.

Break any one and deadlock cannot happen. That gives a menu of fixes.

### Step 6: The usual fix is an order

The fourth condition is the easiest to break. Give every lock a position in one global order, and make every thread acquire locks only in that order.

For the transfer: always lock the account with the smaller number first. Thread B now also starts with account 1, finds it held and waits there, holding nothing. No cycle can form, because a cycle would need some thread to be holding a later lock while waiting for an earlier one.

Other fixes attack other conditions. Acquire all the locks you need in one step, or none (no hold and wait). Use a **try-lock** with a timeout, and on failure release everything and start again (a form of preemption). Or use a single lock for both accounts (nothing to wait for while holding).

### Step 7: Two cousins of deadlock

**Livelock.** Two threads each notice the conflict, politely back off, and try again at the same moment, for ever. Think of two people stepping aside in a corridor, both to the same side, repeatedly. Everyone is busy and nothing gets done. Adding a random delay before the retry breaks the symmetry. The same trick, random timeouts, is how [Raft](/distributed-systems/consensus/raft-leader-election/), a protocol later in this track, avoids endless tied elections.

**Starvation.** One thread never gets the lock because others always get in first. Nothing is stuck overall, but that thread makes no progress. Fair locks, which serve waiters in arrival order, prevent it at some cost in speed.

Dijkstra's first paper on this already separated the two demands a solution must meet. Nothing bad ever happens: two threads are never inside together. And something good eventually happens: a thread that wants in gets in. These are now called **safety** and **liveness**. A lock gives safety. Deadlock, livelock and starvation are all failures of liveness. You will meet this pair again on nearly every page of this track.

## What people get wrong

- **"A lock protects this code."** It protects *data*, and only if every access to that data, reads included, takes the same lock. One method that skips it "because it only reads" reopens the race.
- **"Add more locks to be safer."** Each lock added is another one that can be taken in the wrong order. Safety comes from a rule about which lock guards what and in which order locks are taken, and fewer locks make that rule easier to keep.
- **"Deadlock means the program crashed."** A deadlocked program is alive, uses no processor time and reports no error. From outside it looks idle, which is why it is usually found by a user and not by a monitor.
- **"Deadlock is bad luck with timing."** It needs four specific conditions at once. Remove any one by design, usually with a global lock order, and no timing can produce it.
- **"A timeout on the lock fixes deadlock."** It converts deadlock into a retry. If both threads time out and retry in step, they collide again for ever: livelock. The retry needs a random delay.
- **"Locks only matter for writes to memory."** Holding a lock while calling the network or the disk makes every other thread wait on that device too. The longest thing done under a lock sets the speed of everything that needs it.

## Try it yourself

{% include viz.html type="race" mode="mutex" %}

You are the scheduler again.

1. In **mutex** mode, step thread A into the critical section, then try to step thread B. Watch it wait.
2. Try to make the counter end at anything other than 2.
3. Switch to the **deadlock** scenario, two threads taking two locks in opposite orders. Produce a deadlock. It takes two steps.
4. Find a schedule in the same scenario that does *not* deadlock. The bug is there on every run, and shows only on some.
5. Switch to **ordered**. Try to deadlock it.

## Build it by hand

You will build a scheduler that understands locks, and a search that tries every possible schedule and reports how many end in deadlock. It is a small model checker: a program that explores every state a system can reach, looking for a bad one.

### Build 1: Threads that announce what they want

On the last page a thread simply yielded between steps. Now the scheduler needs to know *what* a thread is about to do, because a thread asking for a held lock must not be run. So each `yield` hands the scheduler a request.

```python
Request = tuple[str, str] | None  # ("lock", name), ("unlock", name), or None for a plain step
Thread = Iterator[Request]

def transfer(first: str, second: str) -> Thread:
    yield ("lock", first)
    yield ("lock", second)
    yield None  # move the money while holding both locks
    yield ("unlock", second)
    yield ("unlock", first)
```

A transfer takes two locks, does its work, and releases them in reverse. The two lock names are parameters, so the same function can describe a thread that takes `a` then `b` and one that takes `b` then `a`.

### Build 2: Replay a schedule

The scheduler's state is small: what each thread is asking to do next, and who holds each lock.

```python
def replay(make: Callable[[], list[Thread]], schedule: tuple[int, ...]) -> tuple[list[int], bool]:
    """Run the threads in the given order. Returns (who can run next, has everyone finished)."""
    threads = make()
    asking: list[Request | str] = [next(t) for t in threads]  # what each thread wants to do next
    held: dict[str, int] = {}  # lock name -> index of the thread holding it
```

`make()` builds a fresh set of threads, so every replay starts from the same beginning. `next(t)` runs each thread to its first `yield`, which collects its first request without performing it.

```python
    for i in schedule:
        request = asking[i]
        if isinstance(request, tuple):
            action, name = request
            if action == "lock":
                held[name] = i
            else:
                del held[name]
        asking[i] = next(threads[i], "finished")
```

To give thread `i` a turn: carry out the request it was waiting on, then advance it to find out what it wants next. A thread that has run off the end reports "finished".

Notice that a lock request is simply granted here. The caller must only ever schedule threads that are able to run, and the next lines work out which those are.

### Build 3: Who can run?

```python
    runnable = []
    for i, request in enumerate(asking):
        blocked = isinstance(request, tuple) and request[0] == "lock" and request[1] in held
        if request != "finished" and not blocked:
            runnable.append(i)
    return runnable, all(request == "finished" for request in asking)
```

A thread is blocked if its next request is for a lock that somebody holds. Everything else that has not finished is runnable.

### Build 4: Try everything

```python
def explore(make: Callable[[], list[Thread]], schedule: tuple[int, ...] = ()) -> Counter[str]:
    """Try every schedule. Count how many finish and how many deadlock."""
    runnable, finished = replay(make, schedule)
    if finished:
        return Counter(finished=1)
    if not runnable:
        return Counter(deadlock=1)  # threads remain, and every one is waiting for a lock
    outcomes: Counter[str] = Counter()
    for i in runnable:
        outcomes += explore(make, schedule + (i,))
    return outcomes
```

This is a depth-first search over schedules. From any point there are three cases. Everyone has finished: count one good outcome. Threads remain and none can run: that is a deadlock, by definition. Otherwise, try each runnable thread in turn as the next to go, and explore onwards from there.

Replaying from the start at every step is wasteful and keeps the code simple. For threads this small it takes no noticeable time.

### Build 5: Three experiments

```python
opposite = explore(lambda: [transfer("a", "b"), transfer("b", "a")])
print("locks taken in opposite orders:", dict(opposite))
same = explore(lambda: [transfer("a", "b"), transfer("a", "b")])
print("locks taken in the same order: ", dict(same))
three = explore(lambda: [transfer("a", "b"), transfer("b", "c"), transfer("c", "a")])
print("three threads in a cycle:      ", dict(three))
```

Opposite orders deadlock in 2 of 6 schedules. The same order never does. Three threads, each wanting its own lock and its neighbour's, deadlock in 6 of 234.

### Check it

- Opposite orders: 4 finished and 2 deadlocked. Same order: 2 finished and no deadlocks.
- Print the schedule when a deadlock is found. For two threads it must be `(0, 1)` or `(1, 0)`: each takes its first lock, and neither can take its second.
- Break the three-thread cycle by changing only the last thread to `transfer("a", "c")`. All locks are now taken in alphabetical order and the deadlock count must drop to zero.

### Take it further

1. Add shared data and prove mutual exclusion. Write `locked_increment`, which yields a lock request, does the three steps of an increment with a yield between each, and unlocks. Have `explore` report the final counter at every finished leaf, and check that it is always 2.
2. Remove the lock from one of the two threads in that experiment and let the search find the lost update for you.
3. Add a try-lock request that fails immediately when the lock is held, and write a transfer that releases everything and starts over on failure. The deadlock disappears. Then find the schedule that loops for ever, which is livelock, and add a limit on schedule length so that the search ends.
4. Build deadlock detection the way databases do it: keep a "waits for" graph of which thread waits for which holder, and look for a cycle in it.

## In code

A lock cannot be explored with the simple scheduler from the last page, because a thread may now be unable to run. This scheduler lets a thread say what it wants to do next, and only schedules threads that are able to proceed. Then it tries every possible schedule.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
explore(schedule so far):
    replay the schedule from the start
    runnable = threads not finished and not waiting for a held lock
    if every thread has finished:  count "finished"
    else if runnable is empty:     count "deadlock"
    else:
        for each runnable thread t:
            explore(schedule so far + t)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter
from collections.abc import Callable, Iterator

Request = tuple[str, str] | None  # ("lock", name), ("unlock", name), or None for a plain step
Thread = Iterator[Request]


def transfer(first: str, second: str) -> Thread:
    yield ("lock", first)
    yield ("lock", second)
    yield None  # move the money while holding both locks
    yield ("unlock", second)
    yield ("unlock", first)


def replay(make: Callable[[], list[Thread]], schedule: tuple[int, ...]) -> tuple[list[int], bool]:
    """Run the threads in the given order. Returns (who can run next, has everyone finished)."""
    threads = make()
    asking: list[Request | str] = [next(t) for t in threads]  # what each thread wants to do next
    held: dict[str, int] = {}  # lock name -> index of the thread holding it
    for i in schedule:
        request = asking[i]
        if isinstance(request, tuple):
            action, name = request
            if action == "lock":
                held[name] = i
            else:
                del held[name]
        asking[i] = next(threads[i], "finished")
    runnable = []
    for i, request in enumerate(asking):
        blocked = isinstance(request, tuple) and request[0] == "lock" and request[1] in held
        if request != "finished" and not blocked:
            runnable.append(i)
    return runnable, all(request == "finished" for request in asking)


def explore(make: Callable[[], list[Thread]], schedule: tuple[int, ...] = ()) -> Counter[str]:
    """Try every schedule. Count how many finish and how many deadlock."""
    runnable, finished = replay(make, schedule)
    if finished:
        return Counter(finished=1)
    if not runnable:
        return Counter(deadlock=1)  # threads remain, and every one is waiting for a lock
    outcomes: Counter[str] = Counter()
    for i in runnable:
        outcomes += explore(make, schedule + (i,))
    return outcomes


if __name__ == "__main__":
    opposite = explore(lambda: [transfer("a", "b"), transfer("b", "a")])
    print("locks taken in opposite orders:", dict(opposite))
    same = explore(lambda: [transfer("a", "b"), transfer("a", "b")])
    print("locks taken in the same order: ", dict(same))
    three = explore(lambda: [transfer("a", "b"), transfer("b", "c"), transfer("c", "a")])
    print("three threads in a cycle:      ", dict(three))
```

</div>
</div>

Output:

```text
locks taken in opposite orders: {'finished': 4, 'deadlock': 2}
locks taken in the same order:  {'finished': 2}
three threads in a cycle:       {'finished': 228, 'deadlock': 6}
```

With opposite orders, 2 of the 6 possible schedules deadlock. With one order, none can. Three threads waiting in a ring deadlock in only 6 schedules out of 234, about one run in forty, which is the kind of bug that passes every test and then stops a production system.

## Where it shows up

- **Every language's standard library.** `threading.Lock` in Python, `sync.Mutex` in Go, `std::sync::Mutex` in Rust, `synchronized` in Java. The [Languages track](/languages/general/detailed-concurrency/) shows each in use.
- **Databases.** Row locks are locks with the same rules. A database that reports "deadlock detected, transaction aborted" has found a cycle and broken it by choosing a victim.
- **Operating system kernels.** The Linux kernel has a tool, lockdep, that records the order in which locks are taken during testing and reports any pair ever taken in both orders, without the deadlock needing to happen.
- **Distributed locks.** A lock held by another machine has every problem here and several more. The page on [locks and leases](/distributed-systems/consensus/locks-and-leases/) takes it up.

## The papers

{% include paper.html id="dijkstra-1965" %}

{% include paper.html id="coffman-1971" %}

## Limits

- **Locks do not compose.** Two correct, locked pieces of code can deadlock when combined, because each takes its own lock and then calls the other. You cannot check for deadlock one module at a time.
- **A lock is only a convention.** Nothing stops code from touching the data without taking the lock. Rust is unusual in making the compiler enforce it.
- **Contention.** When many threads want the same lock, they queue, and adding processor cores stops helping.
- **A crashed holder.** On one machine a crash takes every thread down together, so nobody is left waiting. Across machines the holder can die alone, and the others wait for a release that will never come.
- **Priority inversion.** A low-priority thread holding a lock can block a high-priority one, while medium-priority work runs freely. This stalled NASA's Mars Pathfinder lander in 1997 until engineers changed a lock setting from Earth.

## Check yourself

<details class="check">
<summary>A class protects its balance with a lock. One method, <code>get_balance</code>, reads the balance without taking the lock, "because it only reads". What can go wrong?</summary>
<p>The reader can see a value from the middle of someone else's critical section, for example between the two halves of a transfer. Any decision based on it is a check-then-act race. A lock protects data only if every access takes it.</p>
</details>

<details class="check">
<summary>Which of the four conditions does "always lock the lower-numbered account first" remove, and why does that make a cycle impossible?</summary>
<p>Circular wait. A cycle needs at least one thread that holds a later lock while waiting for an earlier one. If everyone acquires in ascending order, no thread is ever in that position.</p>
</details>

<details class="check">
<summary>Two threads deadlock in 2 schedules out of 6 in the program above. Why might the same code run for months in production without deadlocking?</summary>
<p>The scheduler does not pick schedules evenly. A deadlock needs one thread to be paused in the short gap between its two acquires while the other thread takes its first lock. That is rare, until load rises or timing changes.</p>
</details>

<details class="check">
<summary>What is the difference between deadlock and livelock, as you would see it on a CPU monitor?</summary>
<p>Deadlocked threads are waiting and use no processor time. Livelocked threads are running flat out, retrying and backing off, and make no progress either.</p>
</details>
