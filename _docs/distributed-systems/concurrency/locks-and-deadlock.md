---
title: Locks, Critical Sections and Deadlock
description: How a lock turns several steps into one, what it is built from, and the new bug it brings. Deadlock, its four conditions, lock ordering, and the cousins livelock and starvation.
kind: concept
level: Beginner
time: 60 min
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

The way out is in the hardware. Nearly every processor has an instruction that reads a memory location and writes to it as one indivisible step. The oldest is **test-and-set**: write "taken" into a flag and report what was there before, with no gap in between. If the old value was "free", you have the lock. If it was "taken", you have changed nothing and must wait.

So a lock does not remove the need for an indivisible step. It takes the one tiny indivisible step that hardware offers and uses it to make an arbitrarily long stretch of your code behave as indivisible. The [atomics page](/distributed-systems/concurrency/atomics-and-cas/) uses the same hardware step directly.

### Step 4: Rules for using locks well

- **A lock protects data, not code.** Decide which data each lock guards, and take that lock on every access to it, reads included. One unprotected access anywhere brings the race back.
- **Hold it across the whole unit.** In check-then-act, the check and the act must sit inside one acquire and release. Locking each separately protects nothing.
- **Hold it briefly.** Every other thread that needs the data is waiting. Do slow work, such as network calls, outside the lock. Step 5 shows what to do when the slow work stands between the check and the act.
- **Always release.** If the code inside can fail, release in a `finally` block, or with Python's `with` statement, which releases for you however the block ends.
- **A lock works inside one process.** It is an object in that process's memory. A web server that runs as four processes has four separate locks, and each of them keeps out only its own threads. In a test, two threads with one lock kept all of 4,000 additions to a file. Two processes running the same code lost more than a thousand of them, each time. Data that several processes share needs a lock in a place that they all share, such as the [database](/distributed-systems/transactions/isolation/).

How much one lock should guard is a real trade. One lock around everything, **coarse-grained** locking, is easy to get right and makes threads queue. Many small locks, **fine-grained** locking, let threads work side by side and lead to the next problem. Begin with one lock. Split it when you see that many threads really stand in front of it. A lock that is held for a few microseconds hardly ever has a line.

### Step 5: When the slow part is in the middle

A shop has one hat left. To sell it, the program looks whether a hat is there, charges the customer's card, which takes a second, and takes the hat off the shelf. The check and the act belong inside one lock, says the second rule. The slow call belongs outside, says the third. Here the slow call stands between the two.

Look at what each rule alone does:

- One lock around all three steps is correct. While one customer's card is being charged, every other customer waits, even those who want something else.
- A lock around the check and another around the act is fast. Two customers pass the check, both are charged, and there is one hat.

The way out is to change the order. **Reserve** first, do the slow work, and undo the reservation if the work fails:

```text
acquire(m)
if no hat is left: release(m), and say "sold out"
take one hat off the shelf        # reserved for this customer
release(m)

charge the card                   # slow, and nobody waits

if the charge failed, for whatever reason:
    acquire(m); put the hat back; release(m)
```

The check and the act stand side by side again, and the lock is held for a moment.

Two things about the way back:

- **What has failed?** If it was the customer's card, the hat goes back on the shelf. If the thing itself is broken, put it aside. Otherwise the next customer gets the same broken thing, and the one after that, too.
- **It has a price.** While the hat is reserved, everybody else hears "sold out". Perhaps the card is refused a second later, and the hat is back.

 You will meet the same three moves later in this track with whole services in place of threads. There they are called a [saga](/distributed-systems/transactions/sagas/).

### Step 6: Deadlock

With two locks, a thread can hold one while waiting for the other.

```text
thread A                 thread B
acquire(account 1)       acquire(account 2)
acquire(account 2)  ...  acquire(account 1)  ...
     waits for B              waits for A
```

This is **deadlock**: a set of threads, each waiting for something that another thread in the set holds. Nothing in the set can ever proceed.

The set can even be a single thread. A transfer from account 3 to account 3 takes the lock of account 3 and then waits for the lock of account 3, which it holds itself.

Deadlock needs four things to be true at once:

1. **Mutual exclusion.** The resource can be held by one thread only.
2. **Hold and wait.** A thread keeps what it has while waiting for more.
3. **No preemption.** Nobody can take a lock away from its holder.
4. **Circular wait.** There is a cycle: A waits for B, and B waits for A.

Break any one and deadlock cannot happen. That gives a menu of fixes.

### Step 7: The usual fix is an order

The fourth condition is the easiest to break. Give every lock a position in one global order, and make every thread acquire locks only in that order.

For the transfer: always lock the account with the smaller number first (and refuse a transfer from an account to itself). Thread B now also starts with account 1, finds it held and waits there, holding nothing. No cycle can form, because a cycle would need some thread to be holding a later lock while waiting for an earlier one.

Other fixes attack other conditions. Acquire all the locks you need in one step, or none (no hold and wait). Use a **try-lock** with a timeout, and on failure release everything and start again (a form of preemption). Or use a single lock for both accounts (nothing to wait for while holding).

### Step 8: Two cousins of deadlock

**Livelock.** Two threads each notice the conflict, politely back off, and try again at the same moment, for ever. Think of two people stepping aside in a corridor, both to the same side, repeatedly. Everyone is busy and nothing gets done. Adding a random delay before the retry breaks the symmetry. The same trick, random timeouts, is how [Raft](/distributed-systems/consensus/raft-leader-election/), a protocol later in this track, avoids endless tied elections.

**Starvation.** One thread never gets the lock because others always get in first. Nothing is stuck overall, but that thread makes no progress. Fair locks, which serve waiters in arrival order, prevent it at some cost in speed.

Dijkstra's first paper on this already separated the two demands a solution must meet. Nothing bad ever happens: two threads are never inside together. And something good eventually happens: when threads want in, one of them gets in. (He did not yet ask that each of them does. His solution allows starvation.) These are now called **safety** and **liveness**. A lock gives safety. Deadlock, livelock and starvation are all failures of liveness. You will meet this pair again on nearly every page of this track.

## What people get wrong

- **"A lock protects this code."** It protects *data*, and only if every access to that data, reads included, takes the same lock. One method that skips it "because it only reads" reopens the race.
- **"Add more locks to be safer."** Each lock added is another one that can be taken in the wrong order. Safety comes from a rule about which lock guards what and in which order locks are taken, and fewer locks make that rule easier to keep.
- **"Deadlock means the program crashed."** A deadlocked program is alive, uses no processor time and reports no error. From outside it looks idle, which is why it is usually found by a user and not by a monitor. [At work](#at-work-locks-in-python) shows how to look inside.
- **"Deadlock is bad luck with timing."** It needs four specific conditions at once. Remove any one by design, usually with a global lock order, and no timing can produce it.
- **"A timeout on the lock fixes deadlock."** It converts deadlock into a retry. If both threads time out and retry in step, they collide again for ever: livelock. The retry needs a random delay.
- **"It doesn't matter for how long I hold a lock."** Holding a lock while calling the network or the disk makes every other thread wait on that device too. The longest thing done under a lock sets the speed of everything that needs it.

## Try it yourself

{% include viz.html type="race" mode="mutex" %}

You are the scheduler again. Set **Increments per thread** to 1 and press **Reset**.

1. With the program **counter += 1, with a mutex**, step thread A into the critical section, then try to step thread B. Watch it wait.
2. Try to make the counter end at anything other than 2.
3. Switch the program to **Two locks, opposite order**. Produce a deadlock. It takes two steps.
4. Find a schedule for the same program that does *not* deadlock. The bug is there on every run, and shows only on some.
5. Switch to **Two locks, same order**. Try to deadlock it.

## Build it by hand

You will build a scheduler that understands locks, and a search that tries every possible schedule and reports how many end in deadlock. It is a small model checker: a program that explores every state a system can reach, looking for a bad one.

### Build 1: Threads that announce what they want

On the last page a thread simply yielded between steps. Now the scheduler needs to know *what* a thread is about to do, because a thread asking for a held lock must not be run. So each `yield` hands the scheduler a request.

```python
from collections import Counter
from collections.abc import Callable, Iterator

Request = tuple[str, str] | None  # ("lock", name), ("unlock", name), or None for a plain step
Steps = Iterator[Request]

def transfer(first: str, second: str) -> Steps:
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
def replay(make: Callable[[], list[Steps]], schedule: tuple[int, ...]) -> tuple[list, dict]:
    """Run the threads in this order. Returns what each asks for next, and who holds each lock."""
    threads = make()
    asking = [next(t) for t in threads]
    held: dict[str, int] = {}  # lock name -> index of the thread that holds it
    for i in schedule:
        request = asking[i]
        if isinstance(request, tuple):
            action, name = request
            if action == "lock":
                held[name] = i
            else:
                del held[name]
        asking[i] = next(threads[i], "finished")
    return asking, held
```

`make` is a function that builds a fresh set of threads, so every replay starts from the same beginning. `next(t)` runs each thread to its first `yield`, which collects its first request without performing it.

A schedule is a list of thread numbers. To give thread `i` a turn, the loop carries out the request that the thread was waiting on, and then advances the thread to find out what it wants next. A thread that has run off the end reports "finished".

Notice that a lock request is simply granted here. The caller must only ever schedule threads that are able to run, and the next piece works out which those are.

### Build 3: Who has to wait?

```python
def blocked(request, held: dict[str, int]) -> bool:
    return isinstance(request, tuple) and request[0] == "lock" and request[1] in held
```

A thread is blocked if its next request is for a lock that somebody holds. Every other thread that has not finished can run.

### Build 4: Try everything

```python
def explore(make: Callable[[], list[Steps]], schedule: tuple[int, ...] = ()) -> Counter[str]:
    """Try every schedule. Count how many finish and how many deadlock."""
    asking, held = replay(make, schedule)
    if all(request == "finished" for request in asking):
        return Counter(finished=1)
    runnable = [i for i, r in enumerate(asking) if r != "finished" and not blocked(r, held)]
    if not runnable:
        return Counter(deadlock=1)  # threads remain, and every one is waiting for a lock
    outcomes: Counter[str] = Counter()
    for i in runnable:
        outcomes += explore(make, schedule + (i,))
    return outcomes
```

From any point there are three cases. Everyone has finished: count one good outcome. Threads remain and none can run: that is a deadlock, by definition. Otherwise, try each runnable thread in turn as the next to go, and explore onwards from there.

The function calls itself, each time with a schedule that is one turn longer. Follow it for two threads that take the locks in opposite orders:

```text
()            both can run. Try thread 0 first.
(0,)          thread 0 holds a. Both can run. Try 0 first.
(0, 0)        thread 0 holds a and b. Thread 1 has to wait.
  ...         0 runs to its end, then 1.              finished
(0, 1)        back one step, the other choice: 0 holds a,
              1 holds b, each wants the other lock.   deadlock
(1,)          back at the start, the other choice, and so on
```

Going as deep as possible, then one step back to the last open choice, is called a depth-first search. Replaying from the start at every step is wasteful and keeps the code simple. For threads this small it takes no noticeable time.

### Build 5: Three experiments

```python
opposite = explore(lambda: [transfer("a", "b"), transfer("b", "a")])
print("locks taken in opposite orders:", dict(opposite))
same = explore(lambda: [transfer("a", "b"), transfer("a", "b")])
print("locks taken in the same order: ", dict(same))
three = explore(lambda: [transfer("a", "b"), transfer("b", "c"), transfer("c", "a")])
print("three threads in a cycle:      ", dict(three))
```

(`lambda: [...]` is a function without a name. It is what `make` stands for: called again and again, it builds new threads each time.)

Opposite orders deadlock in 2 of 6 schedules. The same order never does, and it has only 2 schedules, because whoever gets `a` first keeps the other thread waiting until both locks are free again. Three threads, each wanting its own lock and its neighbour's, deadlock in 6 of 234 schedules.

### Check it

- Opposite orders: 4 finished and 2 deadlocked. Same order: 2 finished and no deadlocks.
- Print the schedule when a deadlock is found. For two threads it must be `(0, 1)` or `(1, 0)`: each takes its first lock, and neither can take its second.
- Break the three-thread cycle by changing only the last thread to `transfer("a", "c")`. All locks are now taken in alphabetical order and the deadlock count must drop to zero.

### Take it further

Each exercise has its result in brackets. Hints for the harder ones and all the solutions are below.

1. **Prove mutual exclusion.** Write `locked_increment`: lock, the three steps of an increment with a `yield` between them, unlock. Let the search count the final counters. (2 schedules, and both end with 2)
2. **One thread forgets the lock.** Take the lock out of one of the two threads and search again. (35 schedules: 30 end with 1, and 5 with 2)
3. **How likely is it?** Do not try every schedule. Run 5,000 schedules in which each turn goes to a random thread among those that can run. What share ends in a deadlock, for two threads and for the ring of three? (About half, and about a third)
4. **Let go and try again.** Add a request "try", which fails at once if the lock is held. Write a transfer that lets go of everything when that happens, and starts over. The search now needs a limit on the length of a schedule. (With a limit of 14 turns: 18 finished, 3,332 gave up, no deadlock. Then find the schedule that goes on for ever)
5. **Who waits for whom?** Build the picture that databases use: a dictionary from each waiting thread to the thread that holds the lock it wants. A deadlock is a cycle in it. Compare your answer with the search at every end of the ring. (They agree at 234 of 234)
6. **The last hat.** Use real threads. Five customers want one hat, and charging a card takes 0.05 seconds. Write the sale in the three ways of Step 5, and let a visitor who only wants to see the stock come in the middle. (One lock: 1 charged, and the visitor waits. Two locks: 5 charged, and the stock is -4. Reserving: 1 charged, and nobody waits)
7. **Make it hang.** Use real threads again. Two accounts have a lock each. One thread moves 10 from the first to the second, and another one 10 back. Put a short `time.sleep` between the two locks, so that they meet. Start the threads with `daemon=True` and wait for them with `join(timeout=1)`, so that the program can end although they hang. Let Python tell you where the threads stand, as shown in [At work](#at-work-locks-in-python). Then repair it. (Both threads hang, each at the line of its second lock. After the repair, both finish, and both accounts have what they had)

<details class="check" markdown="1">
<summary>Hints for 1, 2, 4 and 5</summary>

- **1:** `explore` cannot see the counter, because `make()` returns only threads. Let the search create the shared object and hand it over: `replay(lambda: make(shared), schedule)`.
- **2:** Begin the thread without the lock with a plain `yield None`. Without it, the thread reads the counter already in the line `asking = [next(t) for t in threads]`, before anybody has had a turn. You then get 14 and 1 in place of 30 and 5.
- **4:** The thread has to learn whether the try worked. Put an empty list into the request, `yield ("try", second, answer)`, and let the scheduler append `True` or `False` to it. Write the limit first. Without it the search never comes back.
- **5:** Here every thread waits for at most one lock. So follow the arrows from one thread to the next, and stop when you meet one you have seen.

</details>

<details class="check" markdown="1">
<summary>Solutions 1 and 2: with the lock, and without it in one thread</summary>

```python
# Goes below the program from "In code".
class Shared:
    def __init__(self) -> None:
        self.counter = 0


def locked_increment(s: Shared) -> Steps:
    yield ("lock", "m")
    tmp = s.counter
    yield None
    tmp += 1
    yield None
    s.counter = tmp
    yield ("unlock", "m")


def bare_increment(s: Shared) -> Steps:
    yield None  # so that nothing is read before the first turn
    tmp = s.counter
    yield None
    tmp += 1
    yield None
    s.counter = tmp


def final_values(make, schedule: tuple[int, ...] = ()) -> Counter[int]:
    """Like explore, but it counts the final counters."""
    shared = Shared()
    asking, held = replay(lambda: make(shared), schedule)
    if all(request == "finished" for request in asking):
        return Counter({shared.counter: 1})
    results: Counter[int] = Counter()
    for i, r in enumerate(asking):
        if r != "finished" and not blocked(r, held):
            results += final_values(make, schedule + (i,))
    return results


if __name__ == "__main__":
    both = final_values(lambda s: [locked_increment(s), locked_increment(s)])
    print("both with the lock:", dict(both))
    one = final_values(lambda s: [locked_increment(s), bare_increment(s)])
    print("one without it:    ", dict(one))
```

```text
both with the lock: {2: 2}
one without it:     {2: 5, 1: 30}
```

With the lock in both threads there are only 2 schedules left, "0 before 1" and "1 before 0". That is what mutual exclusion means. One thread without the lock is enough to lose updates in 30 of 35 schedules, although the other one behaves.

</details>

<details class="check" markdown="1">
<summary>Solution 3: how likely is it?</summary>

```python
# Goes below the program from "In code".
import random


def random_run(make, rng: random.Random) -> str:
    schedule: tuple[int, ...] = ()
    while True:
        asking, held = replay(make, schedule)
        if all(request == "finished" for request in asking):
            return "finished"
        runnable = [
            i for i, r in enumerate(asking)
            if r != "finished" and not blocked(r, held)
        ]
        if not runnable:
            return "deadlock"
        schedule += (rng.choice(runnable),)


def two() -> list[Steps]:
    return [transfer("a", "b"), transfer("b", "a")]


def ring() -> list[Steps]:
    return [transfer("a", "b"), transfer("b", "c"), transfer("c", "a")]


if __name__ == "__main__":
    rng = random.Random(1)
    for name, make in (("two threads", two), ("a ring of three", ring)):
        stuck = sum(random_run(make, rng) == "deadlock" for _ in range(5_000))
        print(f"{name}: {stuck / 5_000:.0%} of the runs deadlock")
```

```text
two threads: 50% of the runs deadlock
a ring of three: 34% of the runs deadlock
```

For two threads you can work it out. Whoever goes first takes its lock. Then a coin decides: the same thread again, and it has both locks, or the other one, and both are stuck.

</details>

<details class="check" markdown="1">
<summary>Solution 4: let go and try again</summary>

One piece of Python may be new here. `match` compares a value with several shapes. `case ("lock", name):` fits a pair whose first part is `"lock"`, and puts its second part into `name`.

```python
# Goes below the program from "In code".
def polite(first: str, second: str):
    while True:
        yield ("lock", first)
        answer: list[bool] = []
        yield ("try", second, answer)  # the scheduler puts the answer in here
        if answer[0]:
            break
        yield ("unlock", first)  # let go of everything and start over
    yield None
    yield ("unlock", second)
    yield ("unlock", first)


def replay_try(make, schedule: tuple[int, ...]) -> tuple[list, dict[str, int]]:
    threads = make()
    asking = [next(t) for t in threads]
    held: dict[str, int] = {}
    for i in schedule:
        match asking[i]:
            case ("lock", name):
                held[name] = i
            case ("unlock", name):
                del held[name]
            case ("try", name, answer):
                answer.append(name not in held)
                held.setdefault(name, i)
        asking[i] = next(threads[i], "finished")
    return asking, held


def explore_try(make, limit: int, schedule: tuple = ()) -> Counter[str]:
    asking, held = replay_try(make, schedule)
    if all(request == "finished" for request in asking):
        return Counter(finished=1)
    if len(schedule) == limit:
        return Counter(gave_up=1)
    outcomes: Counter[str] = Counter()
    for i, r in enumerate(asking):
        if r != "finished" and not blocked(r, held):
            outcomes += explore_try(make, limit, schedule + (i,))
    return outcomes or Counter(deadlock=1)


def pair() -> list:
    return [polite("a", "b"), polite("b", "a")]


if __name__ == "__main__":
    print("within 14 turns:", dict(explore_try(pair, limit=14)))
    asking, held = replay_try(pair, (0, 1) * 300)
    print("after 0, 1, 0, 1 ... 600 turns:", asking, held)
```

```text
within 14 turns: {'finished': 18, 'gave_up': 3332}
after 0, 1, 0, 1 ... 600 turns: [('lock', 'a'), ('lock', 'b')] {}
```

No deadlock any more. But when both threads move in step, each takes its first lock, fails to get the second, and lets go, for ever. After 600 turns they stand where they stood at the start. This is a livelock, and it is the reason why a retry needs a random delay.

</details>

<details class="check" markdown="1">
<summary>Solution 5: who waits for whom</summary>

```python
# Goes below the program from "In code".
def waits_for(asking: list, held: dict[str, int]) -> dict[int, int]:
    """thread -> the thread that holds the lock it wants"""
    return {i: held[r[1]] for i, r in enumerate(asking) if blocked(r, held)}


def has_cycle(graph: dict[int, int]) -> bool:
    for start in graph:
        seen, now = {start}, graph[start]
        while now in graph and now not in seen:
            seen.add(now)
            now = graph[now]
        if now in seen:
            return True
    return False


def compare(make, schedule: tuple[int, ...] = ()) -> Counter[str]:
    """At every end: do the graph and the search say the same?"""
    asking, held = replay(make, schedule)
    runnable = [
        i for i, r in enumerate(asking)
        if r != "finished" and not blocked(r, held)
    ]
    if not runnable:
        stuck = any(r != "finished" for r in asking)
        same = stuck == has_cycle(waits_for(asking, held))
        return Counter({"agree" if same else "differ": 1})
    total: Counter[str] = Counter()
    for i in runnable:
        total += compare(make, schedule + (i,))
    return total


def ring() -> list[Steps]:
    return [transfer("a", "b"), transfer("b", "c"), transfer("c", "a")]


def two_and_one() -> list[Steps]:
    return [transfer("a", "b"), transfer("b", "a"), transfer("x", "y")]


if __name__ == "__main__":
    print("ring:", dict(compare(ring)))
    graph = waits_for(*replay(two_and_one, (0, 1)))
    print("threads 0 and 1 stuck, 2 still runs:", graph, has_cycle(graph))
```

```text
ring: {'agree': 234}
threads 0 and 1 stuck, 2 still runs: {0: 1, 1: 0} True
```

The last line shows why databases use a graph. The search in the lesson calls it a deadlock only when *nobody* can run. In a real system somebody can always run, and two of a thousand transactions are stuck. The graph finds them. The database then aborts one of the two, and the other goes on.

</details>

<details class="check" markdown="1">
<summary>Solution 6: the last hat</summary>

```python
import threading
import time


def charge_card(charged: list[int], customer: int) -> None:
    time.sleep(0.05)
    charged.append(customer)


class Shop:
    def __init__(self) -> None:
        self.stock = 1
        self.lock = threading.Lock()
        self.charged: list[int] = []

    def one_lock(self, customer: int) -> None:
        with self.lock:
            if self.stock > 0:
                charge_card(self.charged, customer)
                self.stock -= 1

    def two_locks(self, customer: int) -> None:
        with self.lock:
            available = self.stock > 0
        if available:
            charge_card(self.charged, customer)
            with self.lock:
                self.stock -= 1

    def reserve(self, customer: int) -> None:
        with self.lock:
            if self.stock == 0:
                return
            self.stock -= 1
        charge_card(self.charged, customer)

    def look(self) -> float:
        """Somebody only wants to see the stock. How long does it take?"""
        start = time.monotonic()
        with self.lock:
            _ = self.stock
        return time.monotonic() - start


if __name__ == "__main__":
    for way in ("one_lock", "two_locks", "reserve"):
        shop = Shop()
        sell = getattr(shop, way)  # shop.one_lock, and so on
        buyers = [threading.Thread(target=sell, args=(n,)) for n in range(5)]
        for thread in buyers:
            thread.start()
        time.sleep(0.01)  # now a visitor comes
        waited = shop.look() > 0.02
        for thread in buyers:
            thread.join()
        print(f"{way:9}  charged {len(shop.charged)}, stock {shop.stock}, "
              f"visitor had to wait: {waited}")
```

```text
one_lock   charged 1, stock 0, visitor had to wait: True
two_locks  charged 5, stock -4, visitor had to wait: False
reserve    charged 1, stock 0, visitor had to wait: False
```

</details>

<details class="check" markdown="1">
<summary>Solution 7: make it hang</summary>

```python
import threading
import time


class Account:
    def __init__(self, number: int) -> None:
        self.number, self.balance = number, 100
        self.lock = threading.Lock()


def as_it_comes(source: Account, target: Account) -> None:
    with source.lock:
        time.sleep(0.05)  # make the gap wide enough to meet in it
        with target.lock:
            source.balance -= 10
            target.balance += 10


def in_order(source: Account, target: Account) -> None:
    first, second = sorted((source, target), key=lambda a: a.number)
    with first.lock:
        time.sleep(0.05)
        with second.lock:
            source.balance -= 10
            target.balance += 10


if __name__ == "__main__":
    for way in (as_it_comes, in_order):
        one, two = Account(1), Account(2)
        # daemon: the program may end although these threads still hang
        threads = [
            threading.Thread(target=way, args=(one, two), daemon=True),
            threading.Thread(target=way, args=(two, one), daemon=True),
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=1)
        stuck = sum(thread.is_alive() for thread in threads)
        print(f"{way.__name__:11}  {stuck} threads hang, "
              f"balances {one.balance} and {two.balance}")
```

```text
as_it_comes  2 threads hang, balances 100 and 100
in_order     0 threads hang, balances 100 and 100
```

With `faulthandler.dump_traceback_later(0.5)` at the start, Python prints the position of every thread after half a second. Both stand in `as_it_comes`, at the line `with target.lock:`. This is what a deadlock looks like from inside: each waits at its *second* lock.

</details>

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
Steps = Iterator[Request]


def transfer(first: str, second: str) -> Steps:
    yield ("lock", first)
    yield ("lock", second)
    yield None  # move the money while holding both locks
    yield ("unlock", second)
    yield ("unlock", first)


def replay(make: Callable[[], list[Steps]], schedule: tuple[int, ...]) -> tuple[list, dict]:
    """Run the threads in this order. Returns what each asks for next, and who holds each lock."""
    threads = make()
    asking = [next(t) for t in threads]
    held: dict[str, int] = {}  # lock name -> index of the thread that holds it
    for i in schedule:
        request = asking[i]
        if isinstance(request, tuple):
            action, name = request
            if action == "lock":
                held[name] = i
            else:
                del held[name]
        asking[i] = next(threads[i], "finished")
    return asking, held


def blocked(request, held: dict[str, int]) -> bool:
    return isinstance(request, tuple) and request[0] == "lock" and request[1] in held


def explore(make: Callable[[], list[Steps]], schedule: tuple[int, ...] = ()) -> Counter[str]:
    """Try every schedule. Count how many finish and how many deadlock."""
    asking, held = replay(make, schedule)
    if all(request == "finished" for request in asking):
        return Counter(finished=1)
    runnable = [i for i, r in enumerate(asking) if r != "finished" and not blocked(r, held)]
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

With opposite orders, 2 of the 6 possible schedules deadlock. With one order, none can.

Do not read "6 of 234" as "one run in forty". These numbers count orders, and the orders are not equally likely. A schedule that ends in a deadlock is over after 3 turns, the others take 15, and a short one is hit far more often. If somebody picks at random among the threads that can run, a third of all runs end in a deadlock (exercise 3). A real scheduler does not pick at random either. It leaves a thread alone for thousands of steps, so it seldom stops one in the short gap between two locks. Such a bug can pass every test, and then stop a production system on the first busy day.

## At work: locks in Python

A lock is `threading.Lock()`. You take and release it with `with`, and you keep it next to the data that it guards:

```python
import threading
import time


def charge_card(customer: int) -> bool:
    time.sleep(0.05)  # a slow call to the bank
    if customer % 10 == 5:
        raise ConnectionError("the bank is not there")
    return customer % 4 != 0  # every fourth card is refused


class Shop:
    def __init__(self, stock: int) -> None:
        self.stock = stock
        self.lock = threading.Lock()  # guards self.stock, and nothing else

    def buy(self, customer: int, sold: list[int]) -> None:
        with self.lock:  # reserve: the check and the act together
            if self.stock == 0:
                return
            self.stock -= 1
        paid = False
        try:
            paid = charge_card(customer)  # slow, so no lock is held here
        except ConnectionError:
            pass  # a real shop tells the customer
        finally:
            if not paid:  # refused, or an error: give it back
                with self.lock:
                    self.stock += 1
        if paid:
            sold.append(customer)  # list.append is a single step in Python


if __name__ == "__main__":
    shop, sold = Shop(stock=100), []
    threads = [threading.Thread(target=shop.buy, args=(c, sold)) for c in range(60)]
    start = time.monotonic()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    seconds = time.monotonic() - start
    print(f"sold {len(sold)}, left {shop.stock}")
    print("60 customers took less time than 60 charges:", seconds < 60 * 0.05)
```

```text
sold 39, left 61
60 customers took less time than 60 charges: True
```

Every fourth card is refused, and for six customers the bank isn't there at all. Still, no hat is gone: 100 are sold or on the shelf. **A reservation needs the same care as a lock.** Whatever happens in between, it has to be given back, and `finally` runs in every case. In a version that only did `if not paid` after the call, without the `try`, an error would end the thread, and its hat would be lost for ever.

(Here, "the bank is not there" is a clear no. When the bank *doesn't answer*, it may have taken the money. The page about [partial failure](/distributed-systems/foundations/partial-failure/) is about that.)

Six habits cover most of what you need:

- **Write next to the lock what it guards**, as in the comment above. A lock whose data nobody can name is a lock that somebody will forget.
- **Always use `with`.** A thread that fails between `acquire()` and `release()` dies alone. The lock stays taken, and every other thread waits for ever.
- **Look at every slow call under a lock.** Network, disk, `sleep`, and a call into code that you do not know, because it may take a lock of its own. The most dangerous kind are calls that wait for *another thread*: `queue.put` on a full queue, `queue.get`, `join`, `event.wait`. That thread may need the very lock that you hold. So a full queue can be the second lock of a deadlock. The rule for all of them: before you wait for somebody, let go of everything that they might need.
- **A method that is called while the lock is held must not take it.** `withdraw` takes the lock and calls `get_balance`, which takes the same lock. The thread waits for itself, for ever. So split it in two: `_balance()` expects that somebody has the lock already, and `get_balance()` takes it and calls `_balance()`. (Python also has `threading.RLock()`, which one thread may take several times. It helps in old code. But then nobody can see any more at which line the data is free, and [three troubles stay](#what-does-this-code-call-while-it-holds-the-lock).)
- **Two locks need an order.** Sort them before you take them: `first, second = sorted((a, b), key=lambda account: account.number)`.
- **Ask how many processes run the code.** If it is more than one, this lock is not enough.

When a program hangs, ask it where its threads stand. Put these two lines at the start:

```python
import faulthandler

faulthandler.dump_traceback_later(10)  # still running after 10 seconds? Print every thread's position
```

For a deadlock, two threads will each point at a line that takes a lock. The two lines tell you which order is broken. For a program that already runs, the tool py-spy does the same from outside: `py-spy dump --pid 1234`.

## Pitfalls at work

The steps above show a lock while it works. This section is about the days when it doesn't. Each heading is a question that somebody with experience asks when they read code with a lock in it. Ask it of your own program first. Then read what it finds.

### What does this code call while it holds the lock?

**It shows itself like this.** A shop has run for a year. Then somebody adds a small feature: when a book is sold, the screen at the counter shows how many are left. From that day the program stands still at the first sale. No error, no load, nothing in the log.

The page said that a call into code that you do not know is dangerous under a lock. Here is that danger, and the way out.

```python
# This one stands alone.
import threading


class Shelf:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.books = 3
        self.listeners = []

    def left(self) -> int:
        with self.lock:
            return self.books

    def sell_v1(self) -> None:
        with self.lock:
            self.books -= 1
            for tell in self.listeners:
                tell(self)  # somebody else's code, and the lock is held

    def sell_v2(self) -> None:
        with self.lock:
            self.books -= 1
            to_tell = list(self.listeners)  # copy while it is held
        for tell in to_tell:  # the lock is free again
            tell(self)


def screen(shelf: Shelf) -> None:  # written a year later
    print("   screen: books left", shelf.left())


if __name__ == "__main__":
    for sell in ("sell_v1", "sell_v2"):
        shelf = Shelf()
        shelf.listeners.append(screen)
        seller = threading.Thread(target=getattr(shelf, sell), daemon=True)
        seller.start()
        seller.join(timeout=1)
        print(sell, "hangs" if seller.is_alive() else "is done")
```

```text
sell_v1 hangs
   screen: books left 2
sell_v2 is done
```

`sell_v1` holds the lock and calls `screen`. `screen` asks `left()`, which wants the same lock. The thread waits for itself, for ever. Nobody wrote a wrong line. Two right pieces were put together.

**The first repair that a colleague will propose** is `threading.RLock()`, a lock that the thread that holds it may take again. The hang is gone. Three things are not:

- The listener runs *in the middle* of the change. If `sell` has two more fields to update after the call, the listener sees half of a sale.
- A listener that hands its work to another thread and waits for the result hangs as before, because that other thread is not the holder.
- A slow listener, such as one that sends a mail, holds the lock for as long as it takes, and every other seller waits.

**What to do.** `sell_v2`: change the data and copy what you need while the lock is held, let go, and call then. It costs something, and you should know what. Between "let go" and "call", another sale can happen. So the news can be out of date, and two pieces of news can arrive in the wrong order. If the listener needs the number, hand it the number that belonged to *this* sale, and don't let it ask again.

**The question for every lock:** list the calls inside the `with`. For each one, ask whether you can read its code today, and whether you will still know it in a year. A function that was handed in from outside, a method that a subclass may replace, a log handler, a callback: let go first.

### Does a reader hold everything that it compares?

**It shows itself like this.** Two warehouses, each with its own lock, and pallets move between them. The nightly report adds up both, and now and then it is off by one pallet. At the yearly count, nothing is ever missing.

Every access takes a lock, so the first rule of the page is kept. But the report takes the two locks *one after the other*, and a move can happen between the two looks.

```python
# This one stands alone.
import threading


class Warehouse:
    def __init__(self, pallets: int) -> None:
        self.lock = threading.Lock()
        self.pallets = pallets


def move(north: Warehouse, south: Warehouse, pallets: int) -> None:
    with north.lock, south.lock:  # north first, whichever way the lorry goes
        north.pallets -= pallets  # a number below zero: from south to north
        south.pallets += pallets


def report_v1(a: Warehouse, b: Warehouse, between) -> int:
    with a.lock:
        first = a.pallets
    between()  # the lorry leaves at just this moment
    with b.lock:
        return first + b.pallets


def report_v2(a: Warehouse, b: Warehouse, between) -> int:
    with a.lock, b.lock:  # both, in the same order as everybody
        first, second = a.pallets, b.pallets
    between()
    return first + second


if __name__ == "__main__":
    for report in (report_v1, report_v2):
        north, south = Warehouse(10), Warehouse(10)
        total = report(north, south, lambda: move(north, south, 1))
        print(report.__name__, "counts", total, "of 20")
```

```text
report_v1 counts 21 of 20
report_v2 counts 20 of 20
```

The first report saw the north before the lorry left and the south after it arrived, so it counted the pallet twice. With the lorry going the other way (`-1` in place of `1`), it would have missed one.

**What to do.** Whoever compares or adds two things holds both locks for the moment of the reading, taken in the same order as every writer, and copies the values out. Then it lets go and works with the copies.

**The question:** for each reader, write down what it puts side by side. A sum, a comparison, "is A in the list and is B free": everything in that sentence has to come from one moment.

### If it is running already, do I wait or do I go away?

**It shows itself like this.** A cleanup runs every night and can also be started with a button. It takes four minutes. An impatient person presses the button five times. The cleanup now runs five times in a row, for twenty minutes, and the button seems broken.

A plain `with lock:` only knows how to wait. For "one at a time, and the others should give up", a lock can also be asked without waiting:

```python
# This one stands alone.
import threading

cleaning = threading.Lock()


def clean(who: str, begun: threading.Event, done: threading.Event) -> None:
    if not cleaning.acquire(blocking=False):  # ask, and don't wait
        print(f"{who} goes away: it is running already")
        return
    try:
        print(f"{who} cleans")
        begun.set()
        done.wait()  # four minutes of work
    finally:
        cleaning.release()  # after an error, too


if __name__ == "__main__":
    begun, done = threading.Event(), threading.Event()
    timer = threading.Thread(target=clean, args=("the timer", begun, done))
    timer.start()
    begun.wait()
    clean("the button", begun, done)
    done.set()
    timer.join()
    clean("the button, later", begun, done)
```

```text
the timer cleans
the button goes away: it is running already
the button, later cleans
```

`acquire(blocking=False)` answers `True` or `False` at once. `acquire(timeout=2)` waits for at most two seconds and then answers `False`. Both need the `try` and `finally` that a `with` would have written for you. This works inside one program. For two machines, it becomes the lease of [a later page](/distributed-systems/consensus/locks-and-leases/).

**The question:** what should the second one do? Wait, go away, or wait a little and then say so? Each is one line, and `with lock:` is only the first of them.

### What does the data look like if a line in the middle fails?

**It shows itself like this.** Once a month, a customer has a wrong balance. Each time, the log shows an error for some *other* customer a few minutes before.

A `with` gives the lock back when an error flies through it. It does not give the *data* back. If the error came between the two halves of a change, the next thread gets the lock and finds data that no rule ever allowed.

```python
# This one stands alone.
import threading

lock = threading.Lock()
accounts = {"ann": 100, "ben": 100}


def fee(name: str) -> int:
    if name == "ben":
        raise ValueError("no fee table for ben")
    return 1


def move_v1(a: str, b: str, amount: int) -> None:
    with lock:
        accounts[a] -= amount
        accounts[b] += amount - fee(b)  # can fail, and a is changed


def move_v2(a: str, b: str, amount: int) -> None:
    with lock:
        arrives = amount - fee(b)  # everything that can fail comes first
        accounts[a] -= amount
        accounts[b] += arrives


if __name__ == "__main__":
    for move in (move_v1, move_v2):
        accounts.update(ann=100, ben=100)
        try:
            move("ann", "ben", 30)
        except ValueError as error:
            print(move.__name__, "failed:", error)
        print("   lock free:", not lock.locked(), " the books:", accounts)
```

```text
move_v1 failed: no fee table for ben
   lock free: True  the books: {'ann': 70, 'ben': 100}
move_v2 failed: no fee table for ben
   lock free: True  the books: {'ann': 100, 'ben': 100}
```

After `move_v1`, the lock is free, and 30 have left Ann's account and arrived nowhere.

**What to do.** Inside the lock, first do everything that can fail: look things up, work things out, check. Then change the data in lines that can't fail. If that isn't possible, change a copy and put it in place with one assignment at the end.

**The question:** put your finger on each line inside the `with` and say: "an error here". What does the next thread find?

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**Did I get the lock? And is the lock that I give back mine?** A slip printer that three threads share prints lines of three orders mixed together, and it goes on doing that for as long as orders wait. A year ago somebody added `acquire(timeout=5)`, because one evening the program had hung.

`acquire(timeout=5)` does not raise an error when the time is up. It answers `False`. Code that throws the answer away goes on without the lock. And at its end it calls `release()` on a lock that somebody else holds. A `threading.Lock` lets any thread do that.

```python
# This one stands alone.
import threading
import time

lock = threading.Lock()
inside: list[str] = []


def job(name: str, patience: float) -> None:
    lock.acquire(timeout=patience)  # the answer is thrown away
    print(f"{name} goes in. Inside already: {inside}")
    inside.append(name)
    time.sleep(0.2)
    inside.remove(name)
    try:
        lock.release()
    except RuntimeError as error:
        print(f"{name}: {error}")


if __name__ == "__main__":
    threads = []
    for name, patience in [("A", 1), ("B", 0.05), ("C", 1), ("D", 1), ("E", 1)]:
        threads.append(threading.Thread(target=job, args=(name, patience)))
        threads[-1].start()
        time.sleep(0.02)
    for thread in threads:
        thread.join()
```

```text
A goes in. Inside already: []
B goes in. Inside already: ['A']
C goes in. Inside already: ['B']
D goes in. Inside already: ['C']
E goes in. Inside already: ['D']
E: release unlocked lock
```

Only B lost patience, and nobody was alone after that. B went in without the lock. When B left, it opened the lock that C held, so D came in next to C. When C left, it opened D's lock for E. Each one that leaves lets in the next, and this goes on until a quiet moment, when a `release()` finds the lock open and fails. (Which of the waiting threads comes next can differ on your machine.)

The timeout also hid the real fault of that evening. An error had jumped over `release()`, and the lock stayed taken for ever. The repair for that was `with lock:`. So when you find a timeout on a lock, ask what it was added for. Then write it so that every way out is covered:

```python
def print_order(lines: list[str]) -> bool:
    if not lock.acquire(timeout=5):
        return False  # nothing was printed, and there is nothing to give back
    try:
        for line in lines:
            printer.write(line)
    finally:
        lock.release()  # after an error, too
    return True
```

And decide where an order goes that got `False`: onto a list that is tried again, and to a person who hears "the printer does not answer".

### Find it yourself

Three complaints. For each, say which of the four questions finds it and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A chat server keeps a lock for each room. <code>broadcast()</code> takes it and sends the message to every member, one after the other. When one member's phone goes into a tunnel, nobody in that room can write for a minute.</summary>

*What does it call while it holds the lock?* A send over the network, which can wait as long as the other side likes. Copy the list of members while the lock is held, let go, and send then. That frees the room. It doesn't free the *sender*, who still waits for the phone in the tunnel. So each member also gets a queue of their own with a bound, and a slow one only fills their own queue. [Message Passing](/distributed-systems/concurrency/message-passing/#pitfalls-at-work) builds that.

</details>

<details class="check" markdown="1">
<summary>A cache has <code>get(key)</code> and <code>refresh(key, load)</code>, both under one lock. <code>refresh</code> calls the function <code>load</code> that it was given. A new loader reads the settings with <code>cache.get("settings")</code>. In the test with one thread, it hangs at once.</summary>

The same question again. `load` comes from outside and runs under the lock, and it asks the cache, which wants the lock. An `RLock` would make this test pass, and the next loader, which fetches in a thread pool, would hang again. And while one slow `load` runs, every `get` for every key waits. Reserve the key under the lock ("somebody is loading this"), let go, load, and take the lock again to store the result. That is the reserving step of [Step 5](#step-5-when-the-slow-part-is-in-the-middle).

</details>

<details class="check" markdown="1">
<summary>A library lends books, and each book has its own lock. A screen shows "books out: 212, on the shelves: 787" for a library of 1,000 books. A minute later it says 213 and 787.</summary>

*Does a reader hold everything that it compares?* The screen counts the books that are out and the books on the shelves at two different moments, and a loan happened in between. Nothing is lost, and the next reading may be right. Take both counts in one moment: hold whatever protects both, copy the two numbers, and let go. If a count over all books is too slow for that, keep two running totals that `lend()` changes under one lock, and let the screen read those.

</details>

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
- **A holder that dies.** When a whole process crashes, all its threads go with it, and nobody is left waiting. A single Python thread that fails with an error dies alone, and a lock that it took without `with` stays taken. Across machines the holder can always die alone, and the others wait for a release that will never come.
- **Priority inversion.** A low-priority thread holding a lock can block a high-priority one, while medium-priority work runs freely. In 1997, this made the computer of NASA's Mars Pathfinder lander restart again and again, until engineers changed a lock setting from Earth.

## Check yourself

<details class="check">
<summary>A class protects two balances, checking and savings, with one lock. One method, <code>get_total</code>, adds them up without taking the lock, "because it only reads". What can go wrong?</summary>
<p>The reader can see values from the middle of someone else's critical section. A move from checking to savings takes 100 from one and gives it to the other. A reader between these two lines finds a total that is 100 too low, although no money was ever missing. Any decision based on it, such as "may this customer borrow?", is a check-then-act race. A lock protects data only if every access takes it.</p>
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
