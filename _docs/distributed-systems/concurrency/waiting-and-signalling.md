---
title: "Waiting for a Condition: Semaphores and Condition Variables"
description: A lock keeps threads out. Sometimes a thread needs to wait until something becomes true. Bounded buffers, condition variables, why the wait goes in a loop, lost wake-ups, semaphores and backpressure.
kind: concept
level: Intermediate
time: 60 min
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

A **semaphore** is an older and simpler tool: a counter with two operations. **Acquire** waits until the counter is above zero, then subtracts one. **Release** adds one and wakes a waiter. The units it hands out are called permits. A semaphore that starts at 1 behaves like a lock. One that starts at N lets N threads in at once, which makes it the natural tool for limits: at most 10 connections to the database, at most 4 downloads at a time.

It limits how many run *at once*. It does not limit how many run *per second*, and the two are easily mixed up. A supplier allows five calls a second, and somebody guards the calls with a semaphore of 5. If each call takes 10 milliseconds, every permit is used a hundred times a second, and about 500 calls get through. Exercise 5 builds the tool that the supplier wanted.

A bounded buffer of size N can be built from two semaphores, one counting free slots and one counting items.

### Step 7: You will usually use a queue

In practice you rarely write this by hand. Most languages ship a thread-safe bounded queue that contains exactly this logic: `queue.Queue(maxsize=...)` in Python, a buffered channel in Go, `ArrayBlockingQueue` in Java. [At work](#at-work-a-queue-between-two-threads) shows how to use it. The reason to build it once is to understand what a blocking `get()` is doing, why `maxsize` matters, and what has gone wrong when a program hangs with every thread waiting.

## What people get wrong

- **"A notify hands the item to the waiter."** It only makes the waiter runnable. Before it gets the lock back, another thread may take the item, so the waiter must look again.
- **"`if` is fine, since there is only one consumer."** Today. The second consumer arrives in a later change, far from this code, and many systems may also wake a waiter for no reason. Waiting in a `while` loop costs nothing and is always right.
- **"Sleeping a little and checking again is good enough."** It trades wasted work against delay and gets neither right. A condition variable wakes the thread at the moment something changed and costs nothing while nothing has.
- **"Notify is remembered until someone waits."** A notify with nobody waiting is lost. That is why the condition lives in shared state checked under the lock, and the notify is only a prompt to check it.
- **"An unbounded queue is the safe default, because nothing is ever refused."** It hides overload until memory runs out, and by then every request in it is hours old. A bound is how a slow consumer tells a fast producer to slow down.
- **"A semaphore is just a lock that counts."** A lock belongs to the thread that took it, and only that thread should release it. (Python's `Lock` and Go's `Mutex` do not check this. Any thread can release them, and that is a bug when it happens.) A semaphore's permits are meant to be released by any thread, which makes it right for limiting how many run at once and for signalling, and easy to misuse as a mutex.

## Try it yourself

{% include viz.html type="bounded-buffer" %}

A buffer with two slots, one producer and two consumers. You choose which thread takes the next step.

1. Step a consumer first. It finds the buffer empty and moves into the waiting area.
2. Step the producer. It adds an item and notifies. Watch the waiting consumer move to "woken, needs the lock".
3. Before the woken consumer runs, step the *other* consumer and let it take the item. Then step the first one. With **recheck: while** it goes back to waiting.
4. Switch to **recheck: if** and repeat. The first consumer takes from an empty buffer.
5. Fill the buffer and step the producer again. It waits. That pause is backpressure.
6. Load **Lost wake-up**, where release and sleep are two separate steps, and find the schedule that leaves a consumer asleep although an item is there. The next item would wake it. But catch *both* consumers between the two steps, let the producer fill the buffer and fall asleep, and step the consumers again: now all three sleep for ever.

## Build it by hand

You will build a monitor (a lock with condition variables) inside the hand-made scheduler, use it for a bounded buffer, and run a producer and two consumers under thousands of random schedules. Then you will change one `while` to an `if` and let the scheduler find the schedule that breaks it.

### Build 1: The monitor's state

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
    threads = {
        "producer": producer(m, buffer, 1, [10, 20]),
        "c1": consumer(m, buffer, "c1", taken, recheck),
        "c2": consumer(m, buffer, "c2", taken, recheck),
    }
    for _ in range(500):  # far more turns than a good run needs
        if not threads:
            return "ok" if sorted(taken) == [10, 20] else "wrong items"
        name = rng.choice(list(threads))  # the scheduler's decision
        try:
            next(threads[name])
        except StopIteration:  # this thread has reached its end
            del threads[name]
        except IndexError:
            return "took from an empty buffer"
    return "stuck: everyone is asleep"
```

One producer making two items, a buffer of size 1, and two consumers taking one item each. The scheduler picks any live thread at random each time. The seed fixes every choice, so a failing run can be repeated. A generator that has reached its end raises `StopIteration`, and the thread is then taken off the list. After 500 turns the scheduler gives up, because by then nobody can be left who will ever wake anybody.

```python
for recheck in (False, True):
    results = Counter(run(seed, recheck) for seed in range(2000))
    label = "while (recheck)" if recheck else "if (no recheck)"
    print(f"{label:16} {dict(sorted(results.items()))}")
print("first failing seed with 'if':", next(s for s in range(2000) if run(s, False) != "ok"))
```

### Check it

- With `while`: 2,000 runs, all ok. With `if`: some runs take from an empty buffer.
- Print `name` at every turn of the first failing seed, 6, and match the order against the four-step story in Step 5. (c2, producer, c1, c2: c2 falls asleep, the producer adds 10 and wakes it, c1 takes the 10, and c2 finds nothing.)
- Break it differently: in `wait`, put a `yield` between `m.owner = None` and `sleepers.append(me)`. That is the gap from Step 3. Now 914 of the 2,000 runs with `while` end with "stuck: everyone is asleep", because a notify arrived before the thread was listed as asleep.

### Take it further

Each exercise has its result in brackets. A hint and the solutions are below.

1. **One condition for both.** Let producers and consumers sleep in the same list. One changed line in `Monitor` is enough. How often is everyone asleep at the end, and what changes when a notify wakes every sleeper? (330 of 2,000 runs, and 0)
2. **A semaphore.** Build it from the monitor: a counter, a `take` that waits while the counter is zero, a `give` that adds one and notifies. Send five threads through a semaphore of 2. (All runs end, and there are never more than 2 threads inside)
3. **A buffer from two semaphores.** Build the bounded buffer a second time, without any condition of your own. One semaphore counts the free slots, and the other counts the items. (With two producers, two consumers and two slots, all six items arrive in 2,000 of 2,000 runs)
4. **Real threads.** Write the buffer with `threading.Lock` and `threading.Condition`, as in the second program under [At work](#waiting-for-something-that-isnt-a-queue), and send 1,000 items through it. Then throw your class away and use `queue.Queue(maxsize=1)`. Read the source of `queue.Queue.get` in the standard library afterwards. You will recognise it. (Every item arrives once)
5. **Five at once, or five a second?** A supplier allows five calls a second, and a call takes 10 milliseconds. Guard the calls with `threading.Semaphore(5)` and count how many get through in a second. Then write a `RateLimit` that keeps the promise. (About 450, and 5)

<details class="check" markdown="1">
<summary>Hint for 5</summary>

Keep a list of the moments at which the last five calls have begun. The next one may begin one second after the oldest of them. So a caller looks at the list under a lock, works out how long it has to sleep, lets the lock go, sleeps, and looks *again*. Somebody else may have been faster.

Write the class first with a method `wait_for_turn()`. If you call it `__enter__` and add `def __exit__(self, *_): pass`, then `with limit:` works, as it does for a semaphore. (Python hands three things about an error to `__exit__`, and `*_` takes them and ignores them.)

</details>

<details class="check" markdown="1">
<summary>Solution 1: one condition for both</summary>

```python
# Goes below the program from "In code".
class OneCondition(Monitor):
    def __init__(self) -> None:
        super().__init__()
        self.not_full = self.not_empty  # producers and consumers sleep together


def notify_all(sleepers: list[str]) -> None:
    sleepers.clear()  # everyone wakes, and looks for themselves


def count() -> dict[str, int]:
    return dict(Counter(run(seed, recheck=True) for seed in range(2000)))


if __name__ == "__main__":
    Monitor = OneCondition  # run() now builds this one
    print("notify:    ", count())
    notify = notify_all
    print("notify_all:", count())
```

```text
notify:     {'ok': 1670, 'stuck: everyone is asleep': 330}
notify_all: {'ok': 2000}
```

One schedule that goes wrong: c1 and c2 fall asleep. The producer adds 10 and wakes c1. It wants to add 20, finds the buffer full, and falls asleep in the same list, behind c2. Now c1 takes the 10 and wakes the first in the list. That is c2, which finds an empty buffer and goes back to sleep. The producer could go on, and nobody tells it.

</details>

<details class="check" markdown="1">
<summary>Solutions 2 and 3: a semaphore, and a buffer made of two</summary>

```python
# Goes below the program from "In code".
class Semaphore:
    def __init__(self, permits: int) -> None:
        self.permits = permits
        self.m = Monitor()
        self.waiting: list[str] = []  # threads asleep until there is a permit


def take(s: Semaphore, me: str) -> Thread:
    yield from acquire(s.m, me)
    while s.permits == 0:
        yield from wait(s.m, s.waiting, me)
    s.permits -= 1
    s.m.owner = None


def give(s: Semaphore, me: str) -> Thread:
    yield from acquire(s.m, me)
    s.permits += 1
    notify(s.waiting)
    s.m.owner = None


def visitor(s: Semaphore, me: str, inside: list, most: list) -> Thread:
    yield from take(s, me)
    inside.append(me)
    most.append(len(inside))
    yield
    inside.remove(me)
    yield from give(s, me)


def put_all(free, items, buffer, todo: list, me: str, most: list) -> Thread:
    for item in todo:
        yield from take(free, me)  # wait for a free slot
        buffer.append(item)
        most.append(len(buffer))
        yield from give(items, me)  # one more item to take


def take_all(free, items, buffer: list, taken: list, me: str) -> Thread:
    for _ in range(3):
        yield from take(items, me)
        taken.append(buffer.pop(0))
        yield from give(free, me)


def run_all(threads: list[Thread], rng: random.Random) -> bool:
    for _ in range(5000):
        if not threads:
            return True
        thread = rng.choice(threads)
        if next(thread, "done") == "done":
            threads.remove(thread)
    return False


if __name__ == "__main__":
    most: list[int] = []
    ended = 0
    for seed in range(2000):
        s, inside = Semaphore(2), []
        five = [visitor(s, f"v{i}", inside, most) for i in range(5)]
        ended += run_all(five, random.Random(seed))
    print(f"semaphore of 2: {ended} runs ended, at most {max(most)} inside")
    most, good = [], 0
    for seed in range(2000):
        free, items, buffer, taken = Semaphore(2), Semaphore(0), [], []
        threads = [
            put_all(free, items, buffer, [1, 2, 3], "p1", most),
            put_all(free, items, buffer, [4, 5, 6], "p2", most),
            take_all(free, items, buffer, taken, "c1"),
            take_all(free, items, buffer, taken, "c2"),
        ]
        run_all(threads, random.Random(seed))
        good += sorted(taken) == [1, 2, 3, 4, 5, 6]
    print(f"buffer of 2: all items in {good} runs, at most {max(most)} inside")
```

```text
semaphore of 2: 2000 runs ended, at most 2 inside
buffer of 2: all items in 2000 runs, at most 2 inside
```

The one semaphore starts at the number of free slots, the other at 0. A producer turns a free slot into an item, and a consumer turns an item into a free slot.

The buffer itself has no lock here. That works because `append` and `pop` are single steps in this scheduler. If changing the buffer took several steps, it would need a third semaphore, one that starts at 1.

</details>

<details class="check" markdown="1">
<summary>Solution 4: the same with threading.Condition</summary>

```python
import threading
from collections import deque


class Buffer:
    def __init__(self, size: int) -> None:
        self.size, self.items = size, deque()
        self.lock = threading.Lock()
        self.not_empty = threading.Condition(self.lock)  # both share one lock
        self.not_full = threading.Condition(self.lock)

    def put(self, item: int) -> None:
        with self.lock:
            while len(self.items) >= self.size:
                self.not_full.wait()
            self.items.append(item)
            self.not_empty.notify()

    def get(self) -> int:
        with self.lock:
            while not self.items:
                self.not_empty.wait()
            item = self.items.popleft()
            self.not_full.notify()
            return item


if __name__ == "__main__":
    buffer, taken = Buffer(1), []

    def produce() -> None:
        for item in range(1000):
            buffer.put(item)

    def consume() -> None:
        for _ in range(500):
            taken.append(buffer.get())

    threads = [threading.Thread(target=f) for f in (produce, consume, consume)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("every item once:", sorted(taken) == list(range(1000)))
```

```text
every item once: True
```

With `queue.Queue(maxsize=1)` the whole class goes away, and `put` and `get` stay. Its source is short, and it has the same lock, the same two conditions and the same two loops.

If each condition gets a lock of its own, Python stops with "cannot notify on un-acquired lock". The two conditions guard one buffer, so they need one lock.

</details>

<details class="check" markdown="1">
<summary>Solution 5: five at once, or five a second</summary>

```python
import threading
import time
from collections import deque


class RateLimit:
    """At most `limit` starts within any one second."""

    def __init__(self, limit: int) -> None:
        self.limit, self.starts = limit, deque()
        self.lock = threading.Lock()  # guards self.starts

    def __enter__(self) -> None:
        while True:
            with self.lock:
                now = time.monotonic()
                while self.starts and now - self.starts[0] >= 1:
                    self.starts.popleft()  # more than a second ago
                if len(self.starts) < self.limit:
                    self.starts.append(now)
                    return
                pause = 1 - (now - self.starts[0])
            time.sleep(pause)  # outside the lock

    def __exit__(self, *_) -> None:
        pass  # nothing to give back


def calls_in_one_second(guard) -> int:
    calls: list[float] = []
    end = time.monotonic() + 0.95

    def caller() -> None:
        while time.monotonic() < end:
            with guard:
                calls.append(time.monotonic())
                time.sleep(0.01)  # one call to the supplier

    threads = [threading.Thread(target=caller) for _ in range(5)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return sum(moment < end for moment in calls)


if __name__ == "__main__":
    at_once = calls_in_one_second(threading.Semaphore(5))
    print("semaphore of 5: more than 100 calls in a second:", at_once > 100)
    limited = calls_in_one_second(RateLimit(5))
    print("rate limit of 5:", limited, "calls in a second")
```

```text
semaphore of 5: more than 100 calls in a second: True
rate limit of 5: 5 calls in a second
```

A semaphore gives its permit back when the call ends. The rate limit gives it back when a second has passed. Both are needed in practice: the one protects you from a slow supplier, the other protects the supplier from you.

</details>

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
    threads = {
        "producer": producer(m, buffer, 1, [10, 20]),
        "c1": consumer(m, buffer, "c1", taken, recheck),
        "c2": consumer(m, buffer, "c2", taken, recheck),
    }
    for _ in range(500):  # far more turns than a good run needs
        if not threads:
            return "ok" if sorted(taken) == [10, 20] else "wrong items"
        name = rng.choice(list(threads))  # the scheduler's decision
        try:
            next(threads[name])
        except StopIteration:  # this thread has reached its end
            del threads[name]
        except IndexError:
            return "took from an empty buffer"
    return "stuck: everyone is asleep"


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

## At work: a queue between two threads

`queue.Queue` is a bounded buffer with its lock and both conditions inside. Here is the story from the top of the page with the real thing: one thread reads lines, two threads parse them.

```python
import queue
import threading
import time

STOP = None  # a value that says: nothing more will come


def read(lines: list[str], q: queue.Queue, workers: int) -> None:
    for line in lines:
        q.put(line)  # waits while the queue is full
    for _ in range(workers):
        q.put(STOP)  # one for each worker


def length(line: str) -> int:
    time.sleep(0.001)  # parsing takes longer than reading
    if not line:
        raise ValueError("an empty line")
    return len(line)


def parse(q: queue.Queue, results: list[int], bad: list[str]) -> None:
    while True:
        line = q.get()  # waits while the queue is empty
        if line is STOP:
            return
        try:
            results.append(length(line))
        except Exception as error:  # one bad line must not end the worker
            bad.append(str(error))


if __name__ == "__main__":
    lines = ["x" * n for n in range(100)]
    q: queue.Queue = queue.Queue(maxsize=3)
    results: list[int] = []
    bad: list[str] = []
    threads = [
        threading.Thread(target=read, args=(lines, q, 2)),
        threading.Thread(target=parse, args=(q, results, bad)),
        threading.Thread(target=parse, args=(q, results, bad)),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(len(results), "lines parsed, bad:", bad)
    print("every thread has ended")

    small: queue.Queue = queue.Queue(maxsize=1)
    small.put("first job")
    try:
        small.put("second job", timeout=0.1)
    except queue.Full:
        print("full: ask the caller to come back later")
```

```text
99 lines parsed, bad: ['an empty line']
every thread has ended
full: ask the caller to come back later
```

No lock and no condition is in sight. What remains for you are three decisions, and most hanging programs got one of them wrong.

**How do the workers learn that nothing more will come?** Without the `STOP` values, the two parsers wait in `get()` for ever after the last line, and the program never ends. Each worker takes one `STOP` and leaves, so there has to be one for each.

Careful with two queues in a row, where six workers pass on their results to one writer. If each of the six passes on its `STOP` as well, the writer must not leave at the first one. The other five are still working, and their last results would be lost without an error. So the writer counts, and leaves at the sixth.

**What happens when the queue is full?** You have three choices, and the right one depends on who is waiting:

| Call | When the queue is full | Good for |
| --- | --- | --- |
| `put(x)` | waits, however long it takes | a program that reads a file: slowing down is all it has to do |
| `put(x, timeout=0.1)` | waits a moment, then raises `queue.Full` | a short burst that will soon be over |
| `put_nowait(x)` | raises `queue.Full` at once | a web request: a quick "try again later" is better than no answer |

Two traps wait in the standard library. `queue.Queue()` without a `maxsize` has no bound at all. And a `ThreadPoolExecutor` puts your jobs into an inner queue that has no bound either, so `submit()` never waits and never refuses, however far behind the workers are.

**What happens to a worker that meets an error?** Leave out the `try`, and it dies of the first bad line, and takes nothing more out of the queue. When all workers have died, the queue is full, the reader waits in `put()`, and the whole program stands still for a reason that nobody sees.

### Waiting for something that isn't a queue

On the [first page](/distributed-systems/concurrency/threads-and-races/), five threads wanted the same answer at the same moment, and the database was asked five times. One of them should ask, and the others should wait until the answer is there. That is a condition. And suppose that the database can't take more than two questions at once. That is a semaphore.

```python
import threading
import time


class Answers:
    def __init__(self) -> None:
        self.known: dict[str, str] = {}
        self.under_way: set[str] = set()
        self.changed = threading.Condition()  # a lock and its waiting room
        self.places = threading.Semaphore(2)  # two questions at once
        self.asked: list[str] = []

    def ask_database(self, key: str) -> str:
        with self.places:  # waits while two others are in here
            self.asked.append(key)
            time.sleep(0.05)
            return key.upper()

    def get(self, key: str) -> str:
        with self.changed:  # takes the lock
            give_up_at = time.monotonic() + 2
            while key in self.under_way:  # somebody is asking already
                left = give_up_at - time.monotonic()
                if left <= 0:
                    raise TimeoutError(f"still no answer for {key}")
                self.changed.wait(timeout=left)
            if key in self.known:
                return self.known[key]
            self.under_way.add(key)  # reserved: this question is mine
        try:
            answer = self.ask_database(key)  # slow, and no lock is held
            with self.changed:
                self.known[key] = answer
            return answer
        finally:  # after an error, too, or the others wait for nothing
            with self.changed:
                self.under_way.discard(key)
                self.changed.notify_all()


if __name__ == "__main__":
    answers = Answers()
    wanted = ["ann", "ben", "cy", "di"] * 5
    threads = [threading.Thread(target=answers.get, args=(w,)) for w in wanted]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print(len(threads), "threads,", len(answers.asked), "questions")
    print("known now:", sorted(answers.known.values()))
```

```text
20 threads, 4 questions
known now: ['ANN', 'BEN', 'CY', 'DI']
```

You know every line of it by now. `with self.changed:` takes the lock. `wait()` lets it go, sleeps, and takes it again before it goes on. So the question stands in a `while`. And there are three things to copy:

- **A limit for the whole wait.** Without a limit, a mistake somewhere else lets this thread sleep for ever. But `wait(timeout=2)` inside the loop would not be that limit. All keys share this one waiting room, and every finished question wakes everybody. Each time, a thread would look, find its own key still under way, and begin two *new* seconds. We tried it with one question that takes 4.8 seconds while other keys are answered every 0.3 seconds: the waiting thread came back after 4.8 seconds, and no `TimeoutError` was raised. So work out the moment to give up once, before the loop, and wait only for the time that is left. With that, the same trial ends with a `TimeoutError` after 2.0 seconds. (Python has this loop ready-made: `self.changed.wait_for(lambda: key not in self.under_way, timeout=2)`. The two seconds are for the whole wait, and the answer is `False` when they are over.)
- **The `finally`.** If the database gives an error, the note "under way" has to go, and the others have to wake up. Then one of them asks again.
- **One `threading.Semaphore(2)`, and `with self.places:`** around the call. That is all that it takes for "at most two at once". Make it once, where the object is made. A `with threading.Semaphore(2):` in the method would make a new one at every call, and nobody would ever wait. It also closes the second trap from above: call `acquire()` before `pool.submit(...)`, and `release()` when the job is done. Then never more than so many jobs wait in the pool. Give the place back in a `finally`, or with `add_done_callback`, so that a job that fails returns it as well. [Overload](/distributed-systems/operations/overload/#two-more-protections-in-real-code) has the whole class, in a dozen lines. These are the lines that count:

```python
places = threading.Semaphore(100)  # at most 100 jobs in the pool


def submit(pool, job, *args):
    places.acquire()  # waits here while the pool has 100 jobs
    try:
        future = pool.submit(job, *args)
    except BaseException:
        places.release()  # the pool didn't take it
        raise
    future.add_done_callback(lambda _: places.release())  # after an error, too
    return future
```

## Pitfalls at work

The steps above show waiting while it works. This section is about the days when it doesn't. Each heading is a question that somebody with experience asks when they read code that waits. Ask it of your own program first. Then read what it finds.

### Who is woken, and is it the one who can go on?

**It shows itself like this.** A loading yard has room for five. A van needs one place and a truck needs three. Now and then a van stands at the gate for minutes although a place is free. Nothing has crashed, and the next departure "fixes" it.

All waiters sleep on one condition, and they wait for *different* things. `notify()` wakes one of them. If that one can't go on, it looks, goes back to sleep, and the one that could have gone on is never asked.

```python
# This one stands alone.
import threading
import time


class Yard:
    def __init__(self, free: int, wake_all: bool) -> None:
        self.free, self.wake_all = free, wake_all
        self.changed = threading.Condition()
        self.opened = time.monotonic()
        self.log: list[str] = []

    def note(self, text: str) -> None:
        after = time.monotonic() - self.opened
        self.log.append(f"{text} after {after:.1f} s")

    def enter(self, who: str, needs: int, patience: float) -> None:
        give_up_at = time.monotonic() + patience
        with self.changed:
            while self.free < needs:
                left = give_up_at - time.monotonic()
                if left <= 0:
                    return self.note(f"{who} gives up")
                self.changed.wait(timeout=left)
            self.free -= needs
            self.note(f"{who} is in")

    def leave(self, places: int) -> None:
        with self.changed:
            self.free += places
            if self.wake_all:
                self.changed.notify_all()
            else:
                self.changed.notify()


if __name__ == "__main__":
    for wake_all in (False, True):
        yard = Yard(free=0, wake_all=wake_all)
        truck = threading.Thread(target=yard.enter, args=("truck", 3, 1.5))
        van = threading.Thread(target=yard.enter, args=("van", 1, 1.0))
        truck.start()
        time.sleep(0.1)  # the truck is the first in the waiting room
        van.start()
        time.sleep(0.1)
        yard.leave(1)  # one place becomes free, 0.2 s after opening
        van.join()
        truck.join()
        print("notify_all:" if wake_all else "notify:    ", yard.log)
```

```text
notify:     ['van is in after 1.1 s', 'truck gives up after 1.5 s']
notify_all: ['van is in after 0.2 s', 'truck gives up after 1.5 s']
```

The place became free after 0.2 seconds. With `notify()`, it woke the truck, which needs three and went back to sleep. The van slept on beside a free place. It got in after 1.1 seconds, and only because its patience of one second ran out and it looked once more. Without a time limit, it would still be asleep. (Python woke the one that had waited longest here. The documentation doesn't promise which one it wakes, so never build on it.)

**What to do.** There are two honest ways, and each has a price.

- **`notify_all()`.** Everybody looks, and those who can go on do. It is always correct. Its price is work: with 500 waiters, every departure wakes 500 threads, and 499 go back to sleep. For a few dozen waiters, take this and stop thinking.
- **One condition for each kind of waiter,** on the same lock: `threading.Condition(lock)` twice. Then `leave` has to know whom its news can help. One free place helps a van. A truck is only worth waking when three are free. This is fast, and it is the version in which a forgotten case sleeps for ever.

**And when every signal is right?** Then look at who *never* gets in. Vans come all day. Each time a place is free, a van takes it. Three places are never free at once, and the truck waits until the evening. Every `notify_all` was correct, and one waiter starved. The cure is a rule: once a truck is waiting, no van may pass it. Write that into the condition of the van's `while`: `self.free < 1 or self.truck_is_waiting`. And when the truck gets in, or gives up, it takes the note away and calls `notify_all()`. The vans now wait for *that* as well. Without the call, they would sleep on beside free places.

**The question:** for each `notify`, ask "who is in the waiting room, and what is each of them waiting for?" If the answers differ, `notify()` is wrong. Then ask who can be passed for ever.

### What else does the waiter hold while it sleeps?

**It shows itself like this.** A worker counts what it has done, and somebody wraps the whole loop in the lock of the statistics, "to be safe". From then on, the program hangs as soon as the queue is empty once.

`wait()` lets go of one lock: its own. Every other lock that the thread holds stays held while it sleeps. And the thread that would bring the news needs exactly that lock.

```python
# This one stands alone.
import queue
import threading


def worker_v1(stats, jobs, done) -> None:
    with stats:  # held while it sleeps in get()
        done.append(jobs.get())


def worker_v2(stats, jobs, done) -> None:
    job = jobs.get()  # sleeps with empty hands
    with stats:
        done.append(job)


def producer(stats, jobs) -> None:
    with stats:  # it wants to count as well
        pass
    jobs.put("job 1")


if __name__ == "__main__":
    for worker in (worker_v1, worker_v2):
        stats, jobs, done = threading.Lock(), queue.Queue(maxsize=10), []
        w = threading.Thread(target=worker, args=(stats, jobs, done))
        p = threading.Thread(target=producer, args=(stats, jobs))
        w.daemon = p.daemon = True  # so that the program can end
        w.start()
        p.start()
        w.join(timeout=1)
        print(worker.__name__, "has done", done)
```

```text
worker_v1 has done []
worker_v2 has done ['job 1']
```

**What to do.** Before any line that can wait, such as `get()`, `put()`, `wait()`, `join()`, `result()` or a call over the network, look at what your hands hold. It should be nothing, or only the one lock that this `wait()` gives back. This is the rule from the page about locks, "before you wait for somebody, let go of everything that they might need", and a blocking queue is the place where people break it without seeing a `wait` anywhere.

**The question:** which lines of this function can sleep? What is held at each of them?

### Who tells the waiters that it is over?

**It shows itself like this.** The program has done all its work and doesn't end. Or it ends, and the last twenty jobs are missing from the result.

A worker in `get()` waits for the next job. When no next job will ever come, somebody has to tell it, or it waits for ever. There are two wrong ways out and two right ones.

```python
# This one stands alone.
import queue
import threading

STOP = None  # a job that means: there will be no more


def worker(jobs: queue.Queue, done: list) -> None:
    while (job := jobs.get()) is not STOP:
        done.append(job * 2)


if __name__ == "__main__":
    jobs: queue.Queue = queue.Queue(maxsize=5)
    done: list[int] = []
    workers = [
        threading.Thread(target=worker, args=(jobs, done)) for _ in range(3)
    ]
    for w in workers:
        w.start()
    for number in range(20):
        jobs.put(number)
    for _ in workers:
        jobs.put(STOP)  # one for each worker, behind all the work
    for w in workers:
        w.join()
    print(len(done), "jobs done, and every worker has gone home")
```

```text
20 jobs done, and every worker has gone home
```

`:=` gives the job a name and compares it in the same line. The `STOP` stands *behind* the work in the same queue, so nothing is cut off, and there is one for each worker, because each worker takes one and leaves.

**Since Python 3.13, the queue can say it itself.** In place of the loop with the `STOP`s, call `jobs.shutdown()` after the last `put`. The workers still get all the work that stands in the line. Then `get()` raises `queue.ShutDown` in every worker, also in one that is asleep, and you don't have to count them:

```python
def worker(jobs: queue.Queue, done: list) -> None:
    while True:
        try:
            job = jobs.get()
        except queue.ShutDown:  # the line is empty, and nothing more will come
            return
        done.append(job * 2)
```

The two wrong ways: `daemon=True` alone lets the program end, and it kills the workers in the middle of whatever they are doing, so the last jobs are lost. (Together with `jobs.join()` it is fine. That waits until the workers have called `jobs.task_done()` for every job.) And a flag `running = False` is never seen by a worker that sleeps in `get()`. It needs `get(timeout=1)` and a loop to notice.

Think of the other direction too. If the *producer* dies of an error, nobody puts the `STOP`s in. So the `put(STOP)` lines, or the `shutdown()`, belong into a `finally`.

**The question:** for every line that waits, who wakes it on the last day? And who does it if that somebody has crashed?

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**The line is full. How old is what comes out of it?** A camera at a gate takes 10 pictures a second, and the program that reads the number plates manages 8. Between them is a queue with 600 places. After a few minutes the gate opens for cars that drove away long ago.

A bounded queue protects the memory. It does not make a slow reader fast. Do the sum: the line grows by 10 − 8 = 2 pictures a second, so it is full after 600 / 2 = 300 seconds. From then on, every picture waits behind 600 others that leave at 8 a second: 600 / 8 = **75 seconds**, and it stays like that. Somebody proposes 6,000 places. Then it is full after 50 minutes, and every picture is 6,000 / 8 = 750 seconds old, which is twelve and a half minutes. A longer line is the same fault, later and worse.

So ask what an old item is worth. If only the newest counts, as with pictures, positions and prices, keep one place and let a new item replace the one that lies there. Two pictures in ten are thrown away, and the one that is read is a fraction of a second old. If every item counts, as with a paid ticket that opens the exit, nothing may be dropped. Then the line may be long for a while, `put` waits, and a line that grows all day needs more readers. The same choice from the sender's side is on the page about [message passing](/distributed-systems/concurrency/message-passing/#if-one-receiver-is-slow-who-waits).

**Do the jobs in this pool wait for other jobs in the same pool?** A shipping program has a pool of 8 threads. Each "order" job hands a "label" job to the same pool and waits for it. On the busiest Friday of the year, everything stands still. The processor is idle, and no error is logged.

Eight orders hold the eight threads, and each waits for a label that only one of these eight threads could make. It is a deadlock, and the thing that is held is a place in the pool.

```python
# This one stands alone.
import time
from concurrent.futures import ThreadPoolExecutor, TimeoutError

made: list[str] = []


def label(n: int) -> str:
    time.sleep(0.2)
    made.append(f"label {n}")
    return made[-1]


def order(pool: ThreadPoolExecutor, n: int) -> str:
    time.sleep(0.1)  # by now, every order is under way
    try:
        return "got " + pool.submit(label, n).result(timeout=1)
    except TimeoutError:
        return f"order {n} gave up"


if __name__ == "__main__":
    for orders in (1, 2):
        made.clear()
        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = [pool.submit(order, pool, n) for n in range(orders)]
            print(f"{orders} at once:", [job.result() for job in jobs])
        print("   labels made in the end:", sorted(made))
```

```text
1 at once: ['got label 0']
   labels made in the end: ['label 0']
2 at once: ['order 0 gave up', 'order 1 gave up']
   labels made in the end: ['label 0', 'label 1']
```

With two threads, one order at a time works and two don't. A pool of N threads carries at most N − 1 such jobs. That is why it ran for years: on a normal day one thread was always free. More threads only move the day on which it happens. Giving up after a while, as here, frees the threads, and they make labels for orders that have already failed. Three repairs hold for any number. The order makes its label itself, with an ordinary call, since its thread was only waiting anyway. Or the labels get a pool of their own, whose jobs never wait for another job. Or the order doesn't wait at all, and the label job is followed by a job that does the rest. Take the first unless there is a reason against it.

### Find it yourself

Three complaints. For each, say which question finds it and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A printing service keeps a pool of 8 printer connections. A photo book needs 3 of them at once, a postcard needs 1. Postcards are quick and come all day. Customers complain that photo books take hours on busy days, and minutes at night.</summary>

*Who can be passed for ever?* Each time a connection comes back, a postcard takes it. Three are almost never free at once, so the photo book starves, although every wake-up is correct. At night there are no postcards, and it gets in. Add the line: when a photo book is waiting, a postcard that arrives later waits behind it. Then connections collect until there are three. The price is that postcards are a little slower while a book waits, and that is the trade you wanted.

</details>

<details class="check" markdown="1">
<summary>A downloader starts four worker threads and waits for them with <code>join()</code>. Each worker runs <code>while True: url = jobs.get(); fetch(url)</code>. All files arrive, and the program never ends.</summary>

*Who tells the waiters that it is over?* Nobody. Four workers sleep in `get()`, and `join()` waits for them. Put one `STOP` for each worker into the queue after the last address, in a `finally`, and let the loop end when it takes one. `daemon=True` does not help as long as the `join()` is there. Without it, the program would end, but at once, and every file that is not complete yet is cut off.

</details>

<details class="check" markdown="1">
<summary>A cache refreshes its entries in a background thread: <code>with self.lock: fresh = self.results.get()</code>, where <code>results</code> is a queue that the loader fills. The loader ends each job with <code>with cache.lock: cache.loaded += 1</code>. After a quiet minute, every request to the cache hangs.</summary>

*What does the waiter hold while it sleeps?* The background thread holds the cache's lock and sleeps in `get()` on an empty queue. The loader wants that lock before it can deliver, so nothing will ever arrive, and every request that needs the lock waits behind them. Take from the queue first, with empty hands, and take the lock only to store what came.

</details>

## Where it shows up

- **Thread-safe queues** with a limit are bounded buffers with this logic inside.
- **Thread pools.** Idle workers wait on a condition for work to arrive.
- **Connection pools** are semaphores: a fixed number of permits, and callers wait for one.
- **Go channels** are a bounded buffer offered as a language feature, which the page on [actors and channels](/distributed-systems/concurrency/message-passing/) builds on.
- **Backpressure in distributed systems.** TCP's flow control and a bounded queue in front of a service are the same idea across machines. A [log such as Kafka](/distributed-systems/scaling/the-log/) makes the opposite choice. It keeps everything on disk for a set time (a week, unless you change it) and never slows the producer down. So you have to watch how far behind the consumers are: what they have not read by then is gone. The [overload page](/distributed-systems/operations/overload/) shows what happens to a queue with no bound.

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
