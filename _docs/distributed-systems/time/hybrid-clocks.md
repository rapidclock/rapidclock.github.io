---
title: Hybrid Clocks and TrueTime
description: Two ways to get timestamps that are close to real time and still safe to order by. Hybrid logical clocks patch a physical clock with a counter, and TrueTime waits out its own uncertainty.
kind: concept
level: Advanced
time: 65 min
as_of: 2026-12
prereqs:
  - /distributed-systems/time/lamport-clocks/
next:
  - /distributed-systems/transactions/distributed-sql/
papers:
  - kulkarni-2014
  - corbett-2012
---

## The problem

Your shop takes orders on one server and payments on another. For a report you need the data "as of 12:00". Each server hands over everything that it stamped up to noon, and the report shows a payment for an order that does not exist.

Nothing was lost. The clock of the order server runs 50 ms fast, and the clock of the payment server 50 ms slow.

```text
                  really happened     stamped by its server
order             11:59:59.980        12:00:00.030     after noon
its payment       11:59:59.990        11:59:59.940     before noon
```

The picture of noon holds the effect without its cause. A backup made like this would not fit together either.

You now have two kinds of clock, each with half of what is needed here.

- **Physical clocks** mean something. You can ask for "the data as of 12:00". But they are wrong by milliseconds, so they can put an effect before its cause.
- **Logical clocks** never order a cause after its effect. But "event 48121" means nothing to a person, and two machines that have not exchanged messages have unrelated counters.

A database spread over several servers wants both: timestamps that look like wall-clock time, and an order it can trust.

## Building the idea

### Step 1: Glue a counter onto the physical clock

A **hybrid logical clock (HLC)** timestamp is a pair `(l, c)`:

- `l` is the largest physical time this node has seen, from its own clock or from any message.
- `c` is a small counter that orders events sharing the same `l`.

Compare timestamps by `l` first, then `c`.

### Step 2: The rules

```text
local event or send:
    if my physical clock > l:   l = physical clock, c = 0
    else:                       c = c + 1

receive a message stamped (ml, mc):
    l' = max(l, ml, my physical clock)
    if l' is my physical clock alone:   c = 0
    else if l == ml == l':              c = max(c, mc) + 1
    else if l' == l:                    c = c + 1
    else:                               c = mc + 1
    l = l'
```

`l'` is read "l prime". It is the new value of `l`, kept apart for a moment because the lines below still compare with the old one. [Build 3](#build-3-a-receive) asks the same thing as four plain questions, and you may find those easier.

When clocks are well synchronized, the physical clock keeps moving `l` forward and `c` stays at 0. When a message arrives from a node whose clock is ahead, the receiver adopts the larger `l` and uses `c` to stay ahead of it, exactly as a Lamport clock would.

### Step 3: What HLC gives you

- If `a` happened before `b`, then `HLC(a) < HLC(b)`. The Lamport guarantee.
- So a picture "as of 12:00" fits together. If a payment is in it, the order has a smaller stamp, and is in it too.

  There is one condition: take the picture late enough. Suppose you ask at 12:00:00 sharp, and the clock of one server still shows 11:59:58. It hands over its list. A second later, it stamps a payment with 11:59:59. That payment belongs in the picture, and it isn't in it. So ask at 12:01, when no clock can still show 11:59. Databases don't have to wait. The question itself carries the stamp 12:00, and a hybrid clock that hears it moves past noon at once. So the server that showed 11:59:58 can't stamp anything with 11:59:59 any more: its next stamp is after noon. [A program below](#can-something-still-turn-up-below-the-line-that-i-just-drew) counts what is lost without this, and shows what a picture that is taken every second needs.
- `l` never strays from true time by more than the clock error. Timestamps stay meaningful.
- It fits in 64 bits, so it can replace a plain timestamp column.

### Step 4: What HLC cannot give you

(In what follows, a transaction is a group of changes that count all together or not at all, and it *commits* at the moment when they begin to count. A later stage of this track is about nothing else.)

Take two transactions on different nodes with **no message between them**. T1 finishes, and a moment later in real time T2 starts. If T2's node has a slow clock, T2 can get the smaller timestamp. Anyone reading "as of T2's time" will not see T1, even though T1 was already finished. Order by timestamp no longer matches order in real time.

Databases that use HLC handle this with an **uncertainty window**. Say a read starts at timestamp 1,000, and the administrator has promised that no two clocks differ by more than 250 ms. The read meets three values:

| Stamp of the value | What the read can conclude | What it does |
| --- | --- | --- |
| 900 | It was written before me. Or a slow clock wrote it a moment ago. Then it is there all the same, and does no harm. | Take it. |
| 1,100 | Perhaps it was written after me. Perhaps it was written before me, by a node whose clock is fast. I cannot tell. | Start again, at timestamp 1,100. Now the value counts. |
| 1,400 | No clock is wrong by 400 ms. It was written after I started. | Ignore it. |

The read never guesses. When it does not know, it moves itself to a later moment, where there is no doubt. That is correct, and now and then it is slow.

### Step 5: TrueTime admits the uncertainty

Google's Spanner takes a different route. Its clock API does not return a time. It returns an **interval**:

```text
TT.now()  ->  [earliest, latest]     true time is guaranteed to be inside
```

GPS receivers and atomic clocks in every data center keep the interval narrow. The Spanner paper reported a width of a few milliseconds in 2012, and Google has since described it as under a millisecond.

### Step 6: Commit wait

To commit a transaction, Spanner:

1. Picks the commit timestamp `s = TT.now().latest`. True time is certainly not past `s` yet.
2. **Waits** until `TT.now().earliest > s`. Now true time is certainly past `s`.
3. Only then releases locks and tells the client "committed".

Any transaction that starts after this one finished will ask for the time after that wait. True time is past `s` by then. The other node's `latest` lies past true time, because that is what the interval promises. So the new timestamp is larger than `s`. Timestamp order now matches real-time order, everywhere on Earth, with no message between the two transactions. Spanner calls this **external consistency**.

The price is the wait: about the width of the interval, for every transaction that writes. Spanner sends the change to the other copies of the data during the wait, and that usually takes longer. So with a narrow interval, the wait costs almost nothing extra. That is why Google spends money on clocks. **Better clocks mean shorter waits.**

### Step 7: The trade in one sentence

To order two events you can either talk (exchange messages, as in logical clocks) or wait (out-sit the clock error, as in TrueTime). Hybrid systems do a bit of each.

## What people get wrong

- **"A hybrid clock is a more accurate clock."** It is exactly as accurate as the physical clocks under it. What it adds is that timestamps never contradict the messages that were actually exchanged.
- **"HLC orders any two events correctly."** Only events connected by messages. Two events on nodes that have not talked are ordered by their physical clocks, with all the error that implies.
- **"TrueTime means Google's clocks are perfect."** It means they are honest. The API's whole point is to say how wrong the clock might be, and the database waits out exactly that much.
- **"Commit wait slows every operation."** It can only delay transactions that write, and only if the interval is wider than the time for sending the change to the other copies, which goes on during the wait. A read as of some moment in the past does not wait at all. A read as of now waits at most until the copy it asks has caught up.
- **"If the clock bound is ever violated, things just get a little slower."** Slowness is what happens when the bound is wide. If the *true* error exceeds the bound the system assumes, the guarantee itself fails and a read can miss a committed write. That is why these systems monitor clock offset and stop a node that drifts.
- **"Talking or waiting is a property of the clock."** It is a property of the problem. To know that one event came after another, information must have had time to get there. A message carries it, or enough waiting stands in for it.

## Try it yourself

{% include viz.html type="truetime" %}

Two transactions on two continents, each drawn against a band of clock uncertainty.

1. With **commit wait off**, run T1 and then T2. Find a clock error that gives T2 the smaller timestamp.
2. Turn **commit wait on**. T1 now holds its reply until its uncertainty band has passed. Try to break the order.
3. Drag the **uncertainty** slider. Watch the wait grow and shrink with it.
4. Switch to **HLC** mode and send a message from the fast node to the slow one. See the receiver's `l` jump and its `c` start counting.

## Build it by hand

You will build a hybrid logical clock: a class with two numbers and two methods. It is the Lamport clock from two pages ago with one change, which is that it reads the machine's own clock first and only falls back to counting when that clock would break the ordering. Then you will take the picture of noon with it, and at the end you will build the other way, the one that waits.

### Build 1: The state

A stamp is a pair. `l` is the largest physical time this node has seen anywhere, in milliseconds. `c` is a counter that separates events sharing the same `l`.

```python
from collections.abc import Callable

Stamp = tuple[int, int]  # (l, c)


class HLC:
    def __init__(self, physical: Callable[[], int]) -> None:
        self.physical = physical  # this node's own wall clock, in ms
        self.l = 0
        self.c = 0
```

The clock is passed in as a function, `physical`, so a test can hand each node a clock that is wrong by a chosen amount. Real code would pass `lambda: time.time_ns() // 1_000_000`.

### Build 2: A local event or a send

Read the physical clock. If it has moved past `l`, adopt it and reset the counter: this is the normal case, and the stamp is then simply the wall-clock time. If it has not, because the clock is behind or two events fell in the same millisecond, keep `l` and count.

```python
    def now(self) -> Stamp:
        """Timestamp a local event or an outgoing message."""
        pt = self.physical()
        if pt > self.l:
            self.l, self.c = pt, 0
        else:
            self.c += 1
        return (self.l, self.c)
```

Either way the new stamp is larger than the last one this node issued. Compare stamps as tuples: `l` first, then `c`.

### Build 3: A receive

Now three numbers compete: the node's physical clock `pt`, its own `l`, and the message's `ml`. The new `l` is the largest of the three. What happens to `c` depends on which one won.

```python
    def update(self, message: Stamp) -> Stamp:
        """Timestamp the receipt of a message."""
        pt = self.physical()
        ml, mc = message
        if pt > self.l and pt > ml:
            self.l, self.c = pt, 0
        elif ml > self.l:
            self.l, self.c = ml, mc + 1
        elif self.l > ml:
            self.c += 1
        else:
            self.c = max(self.c, mc) + 1
        return (self.l, self.c)
```

Read the four branches as four questions:

- **Is my physical clock ahead of everything?** Use it and reset `c`.
- **Is the message ahead?** Jump to its `l` and continue from its counter.
- **Am I ahead of the message?** Keep my `l` and count.
- **Are we level?** Take the larger of the two counters and add one.

In every branch the result is greater than both the node's previous stamp and the message's stamp. That is Lamport's rule, kept intact.

### Build 4: Two nodes with wrong clocks

Give one node a clock 50 ms fast and the other 50 ms slow, and send a message from fast to slow.

```python
true_time = 0
fast = HLC(lambda: true_time + 50)  # this node's clock runs 50 ms ahead
slow = HLC(lambda: true_time - 50)  # this one is 50 ms behind

true_time = 100
sent = fast.now()
print(f"true {true_time}: fast node sends       {sent}")

true_time = 105
received = slow.update(sent)
print(f"true {true_time}: slow node receives    {received}   (its own clock says {true_time - 50})")

true_time = 110
print(f"true {true_time}: slow node, next event {slow.now()}")

true_time = 300
print(f"true {true_time}: slow node, much later {slow.now()}   (physical time has caught up)")
```

The slow node's own clock says 55 when the message stamped 150 arrives. It jumps to `(150, 1)`. Its next event is `(150, 2)`: still counting, because its physical clock has not reached 150. By true time 300 its clock reads 250, which is past 150, and the stamp snaps back to physical time with the counter at zero.

### Build 5: The picture of noon

Now the story from the top of the page. Orders arrive on one server and payments on another, the clocks are up to 50 ms wrong in either direction, and somebody takes a picture at a random moment.

```python
import random


def wrong_picture(hybrid: bool, seed: int) -> bool:
    """100 orders and payments, one picture. A payment without its order?"""
    rng, true_time = random.Random(seed), 0
    skew_a, skew_b = rng.randint(-50, 50), rng.randint(-50, 50)
    order_server = HLC(lambda: true_time + skew_a)
    payment_server = HLC(lambda: true_time + skew_b)
    pairs = []
    for _ in range(100):
        true_time += rng.randint(1, 20)
        order = order_server.now()
        true_time += rng.randint(1, 20)  # the message travels
        if hybrid:
            payment = payment_server.update(order)  # looks at the order's stamp
        else:
            payment = payment_server.now()  # looks at its own clock only
        pairs.append((order[0], payment[0]))
    noon = rng.randint(0, true_time)
    return any(payment <= noon < order for order, payment in pairs)
```

```python
for name, hybrid in (("ordinary clocks", False), ("hybrid clocks", True)):
    wrong = sum(wrong_picture(hybrid, seed) for seed in range(2000))
    print(f"{name:15} {wrong:4} of 2000 pictures show a payment without its order")
```

The two versions differ in one line. The hybrid one looks at the stamp that came with the message. The ordinary one looks at its own clock. Three in ten of the ordinary pictures are wrong, and none of the others.

### Build 6: The other way, waiting

No message this time. `World` holds the true time, which no node can see. A node's clock is wrong by `error`, and it knows only that the error is at most `bound`.

```python
class World:
    time = 0  # true time in ms, which no node can see


class TrueTime:
    """A clock that says how wrong it may be."""

    def __init__(self, world: World, error: int, bound: int = 3) -> None:
        self.world, self.error, self.bound = world, error, bound

    def now(self) -> tuple[int, int]:
        clock = self.world.time + self.error
        return clock - self.bound, clock + self.bound  # (earliest, latest)


def commit(clock: TrueTime, wait: bool) -> int:
    stamp = clock.now()[1]  # it cannot be later than this
    while wait and clock.now()[0] <= stamp:
        clock.world.time += 1  # sleep for a millisecond
    return stamp
```

`commit` takes the latest time that it could be, and then it sits still until even the earliest possible time is past that.

```python
def wrong_order(wait: bool, seed: int, real_error: int = 3) -> bool:
    """T2 starts after T1 has answered. Does T2 get the smaller stamp?"""
    rng, world = random.Random(seed), World()
    one, two = (TrueTime(world, rng.randint(-real_error, real_error)) for _ in range(2))
    first = commit(one, wait)
    world.time += rng.randint(0, 5)
    return commit(two, wait) <= first
```

```python
for name, wait in (("no wait", False), ("commit wait", True)):
    wrong = sum(wrong_order(wait, seed) for seed in range(2000))
    print(f"{name:15} {wrong:4} of 2000 pairs are stamped in the wrong order")
```

The second transaction never hears of the first one. It gets the larger stamp all the same, because the first one did not say "done" until its own stamp was certainly in the past.

### Check it

- Every stamp a node issues must be greater than its previous one.
- A receive must return a stamp greater than the message's stamp.
- `l` must never exceed the largest physical clock reading in the system. Here that bounds the gap between `l` and true time by the clock error, 50 ms.
- The picture must never be wrong with hybrid clocks, and the order must never be wrong with commit wait.
- Break it on purpose: in the second branch of `update`, set `self.c = 0`. Then send the slow node a message stamped `(150, 1)`. It stamps the receipt `(150, 0)`, which is before the message was sent.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Refuse a message from the far future.** A message whose `l` is more than 500 ms ahead of the node's own clock comes from a broken clock. Let `update` raise an error. CockroachDB does this so that one bad node cannot drag the timestamps of the whole cluster along. Try it with a node at time 1000 and a message from a clock that is one hour fast. (Without the check the node jumps to `(3601000, 1)`. With it, it goes on with `(1000, 0)`)
2. **One number.** Databases keep the stamp in one 64-bit integer: `l * 65_536 + c`. Write `pack` and `unpack` and check that packed stamps sort in the same order. What happens when the counter is full? (Same order for 10,000 random stamps. After `(1000, 65535)` comes `(1001, 0)`)
3. **Take, restart or ignore.** Write the read of Step 4. It gets the stamps of a record's versions, its own start timestamp and the maximum error. Which part must *not* change on a restart? (With versions 900, 1,100 and 1,400 it restarts once and finds 1,100. With 900 and 1,400 it does not restart, and finds 900)
4. **Worse than promised.** Let the clocks in Build 6 be wrong by up to 9 ms while the program goes on believing 3. (256 of 2,000 pairs are in the wrong order)

<details class="check" markdown="1">
<summary>Solution 1: refuse a message from the far future</summary>

```python
# Goes below the program from "In code".
class CarefulHLC(HLC):
    def update(self, message: Stamp) -> Stamp:
        ahead = message[0] - self.physical()
        if ahead > 500:
            raise ValueError(f"refused, {ahead} ms ahead of my clock")
        return super().update(message)


if __name__ == "__main__":
    one_hour_fast = (1000 + 3_600_000, 0)
    plain, careful = HLC(lambda: 1000), CarefulHLC(lambda: 1000)
    print("plain node:   ", plain.update(one_hour_fast))
    try:
        careful.update(one_hour_fast)
    except ValueError as reason:
        print("careful node: ", reason)
    print("goes on with: ", careful.now())
```

```text
plain node:    (3601000, 1)
careful node:  refused, 3600000 ms ahead of my clock
goes on with:  (1000, 0)
```

The plain node will now count for an hour, `(3601000, 2)`, `(3601000, 3)` and so on, until its own clock has caught up. And it infects everyone it talks to. The careful one loses one message and tells you about it.

</details>

<details class="check" markdown="1">
<summary>Solution 2: one number</summary>

```python
# Goes below the program from "In code".
def pack(stamp: Stamp) -> int:
    return stamp[0] * 65_536 + stamp[1]


def unpack(number: int) -> Stamp:
    return divmod(number, 65_536)


if __name__ == "__main__":
    rng = random.Random(1)
    stamps = [
        (rng.randrange(2**48), rng.randrange(65_536)) for _ in range(10_000)
    ]
    print("there and back:", all(unpack(pack(s)) == s for s in stamps))
    packed = sorted(pack(s) for s in stamps)
    print("same order:    ", [unpack(n) for n in packed] == sorted(stamps))
    print("counter full:  ", unpack(pack((1000, 65_535)) + 1))
```

```text
there and back: True
same order:     True
counter full:   (1001, 0)
```

It works like the digits of a number. `l` stands on the left and decides first, `c` stands on the right. If the counter is full, one more event carries over into `l`, exactly as 1,999 is followed by 2,000. The stamp is then a millisecond ahead of the clock, and still larger than the one before. (The node must take over the carried value into its own `l` and `c`, or it will hand out `(1001, 0)` a second time.) While `l` keeps up with the clock, that takes 65 million events in a second on one machine. But if a message from a fast clock has pushed `l` ahead, the counter goes on counting until real time has caught up. For an `l` that is an hour ahead, 20 events a second are enough. That is one more reason for the check in exercise 1.

</details>

<details class="check" markdown="1">
<summary>Solution 3: take, restart or ignore</summary>

```python
def read(stamps: list[int], start: int, max_error: int) -> str:
    now, limit, restarts = start, start + max_error, 0
    while in_doubt := [s for s in stamps if now < s <= limit]:
        now, restarts = max(in_doubt), restarts + 1
    found = max(s for s in stamps if s <= now)
    return f"found {found}, reading at {now}, restarts: {restarts}"


if __name__ == "__main__":
    print(read([900, 1400], start=1000, max_error=250))
    print(read([900, 1100, 1400], start=1000, max_error=250))
    print(read([900, 1100, 1250, 1300], start=1000, max_error=250))
```

```text
found 900, reading at 1000, restarts: 0
found 1100, reading at 1100, restarts: 1
found 1250, reading at 1250, restarts: 1
```

The important line is the one with `limit`. It is computed once, when the read starts, and it does not move. Whatever is stamped above 1,250 was certainly written after the read began, however often the read has restarted since. If the limit moved along, a busy record would keep a reader running for ever.

</details>

<details class="check" markdown="1">
<summary>Solution 4: worse than promised</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    for real_error in (3, 4, 6, 9):
        wrong = sum(wrong_order(True, seed, real_error) for seed in range(2000))
        print(f"really up to {real_error} ms: {wrong:3} of 2000 in the wrong order")
```

```text
really up to 3 ms:   0 of 2000 in the wrong order
really up to 4 ms:  20 of 2000 in the wrong order
really up to 6 ms: 109 of 2000 in the wrong order
really up to 9 ms: 256 of 2000 in the wrong order
```

Nothing gets slower, and nobody sees an error. The order is simply wrong now and then. That is why the operators of such systems watch their clocks as closely as others watch their disks, and why a node whose clock is off has to stop itself.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
now(), for an event or a send:
    if my clock > l:  l, c = my clock, 0
    else:             c = c + 1

receive(ml, mc):
    l' = largest of l, ml and my clock
    c  = 0 if only my clock is that large
         otherwise 1 + the counter that belongs to l' (the larger, if both)

commit(transaction):
    s = TT.now().latest
    send the writes with timestamp s to the other copies
    while TT.now().earliest <= s:
        wait
    apply the writes, release locks, reply to client
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections.abc import Callable

Stamp = tuple[int, int]  # (l, c)


class HLC:
    def __init__(self, physical: Callable[[], int]) -> None:
        self.physical = physical  # this node's own wall clock, in ms
        self.l = 0
        self.c = 0

    def now(self) -> Stamp:
        """Timestamp a local event or an outgoing message."""
        pt = self.physical()
        if pt > self.l:
            self.l, self.c = pt, 0
        else:
            self.c += 1
        return (self.l, self.c)

    def update(self, message: Stamp) -> Stamp:
        """Timestamp the receipt of a message."""
        pt = self.physical()
        ml, mc = message
        if pt > self.l and pt > ml:
            self.l, self.c = pt, 0
        elif ml > self.l:
            self.l, self.c = ml, mc + 1
        elif self.l > ml:
            self.c += 1
        else:
            self.c = max(self.c, mc) + 1
        return (self.l, self.c)


def wrong_picture(hybrid: bool, seed: int) -> bool:
    """100 orders and payments, one picture. A payment without its order?"""
    rng, true_time = random.Random(seed), 0
    skew_a, skew_b = rng.randint(-50, 50), rng.randint(-50, 50)
    order_server = HLC(lambda: true_time + skew_a)
    payment_server = HLC(lambda: true_time + skew_b)
    pairs = []
    for _ in range(100):
        true_time += rng.randint(1, 20)
        order = order_server.now()
        true_time += rng.randint(1, 20)  # the message travels
        if hybrid:
            payment = payment_server.update(order)  # looks at the order's stamp
        else:
            payment = payment_server.now()  # looks at its own clock only
        pairs.append((order[0], payment[0]))
    noon = rng.randint(0, true_time)
    return any(payment <= noon < order for order, payment in pairs)


class World:
    time = 0  # true time in ms, which no node can see


class TrueTime:
    """A clock that says how wrong it may be."""

    def __init__(self, world: World, error: int, bound: int = 3) -> None:
        self.world, self.error, self.bound = world, error, bound

    def now(self) -> tuple[int, int]:
        clock = self.world.time + self.error
        return clock - self.bound, clock + self.bound  # (earliest, latest)


def commit(clock: TrueTime, wait: bool) -> int:
    stamp = clock.now()[1]  # it cannot be later than this
    while wait and clock.now()[0] <= stamp:
        clock.world.time += 1  # sleep for a millisecond
    return stamp


def wrong_order(wait: bool, seed: int, real_error: int = 3) -> bool:
    """T2 starts after T1 has answered. Does T2 get the smaller stamp?"""
    rng, world = random.Random(seed), World()
    one, two = (TrueTime(world, rng.randint(-real_error, real_error)) for _ in range(2))
    first = commit(one, wait)
    world.time += rng.randint(0, 5)
    return commit(two, wait) <= first


if __name__ == "__main__":
    true_time = 0
    fast = HLC(lambda: true_time + 50)  # this node's clock runs 50 ms ahead
    slow = HLC(lambda: true_time - 50)  # this one is 50 ms behind

    true_time = 100
    sent = fast.now()
    print(f"true {true_time}: fast node sends       {sent}")

    true_time = 105
    received = slow.update(sent)
    print(f"true {true_time}: slow node receives    {received}   (its own clock says {true_time - 50})")

    true_time = 110
    print(f"true {true_time}: slow node, next event {slow.now()}")

    true_time = 300
    print(f"true {true_time}: slow node, much later {slow.now()}   (physical time has caught up)")

    for name, hybrid in (("ordinary clocks", False), ("hybrid clocks", True)):
        wrong = sum(wrong_picture(hybrid, seed) for seed in range(2000))
        print(f"{name:15} {wrong:4} of 2000 pictures show a payment without its order")
    for name, wait in (("no wait", False), ("commit wait", True)):
        wrong = sum(wrong_order(wait, seed) for seed in range(2000))
        print(f"{name:15} {wrong:4} of 2000 pairs are stamped in the wrong order")
```

</div>
</div>

Output:

```text
true 100: fast node sends       (150, 0)
true 105: slow node receives    (150, 1)   (its own clock says 55)
true 110: slow node, next event (150, 2)
true 300: slow node, much later (250, 0)   (physical time has caught up)
ordinary clocks  605 of 2000 pictures show a payment without its order
hybrid clocks      0 of 2000 pictures show a payment without its order
no wait          527 of 2000 pairs are stamped in the wrong order
commit wait        0 of 2000 pairs are stamped in the wrong order
```

The slow node's own clock read 55 when the message arrived. A plain physical timestamp would have placed the receive 95 ms before the send. The hybrid clock keeps it after.

The last four lines are the two answers of this page. If a message connects the events, carry the stamp along. If nothing connects them, wait until your own stamp is past.

## At work: which clock for which question

You will rarely write a hybrid clock yourself. You will often have to decide what "before" means in a system, and now you have all the clocks to choose from. Begin with the question, not with the clock.

| The question | What answers it |
| --- | --- |
| How long did this take? | The monotonic clock of one machine |
| When was that, for a person to read? | The time of day, in UTC |
| Is this change based on the newest version? | A version number, if one place decides |
| In which order do I process the events of many machines, causes first? | A Lamport clock |
| Did these two know of each other, or did they happen side by side? | A vector clock |
| What did all the servers look like at 12:00? | A hybrid clock |
| Must the order match real time, even between two parties that never exchanged a message? | One server that hands out the numbers, or clocks with a known error and a wait |

The two places where you meet the last lines are databases and logs.

**In a database.** CockroachDB lets you ask `SELECT … AS OF SYSTEM TIME '-10s'`, and other databases of its kind have something similar. That is the picture of noon. It is ideal for reports and backups. It fits together, it disturbs nobody who writes, and any nearby copy can answer it.

**And the shop from the top of this page,** with two ordinary databases? It borrows the idea and leaves out the rest. The message to the payment server carries the order's time along. A payment gets the later of two times: the server's own, or the order's time and one millisecond. Then no payment is ever older than its order. And the report for 12:00 is made at 12:05.

It is one line, and you can try it. This is the picture of noon from Build 5 once more, with two ordinary clocks and nothing else:

```python
# This one stands alone.
import random


def wrong_picture(later_of_two: bool, seed: int) -> bool:
    """100 orders and payments, two ordinary clocks, one picture of noon."""
    rng, true_time = random.Random(seed), 0
    skew_a, skew_b = rng.randint(-50, 50), rng.randint(-50, 50)
    pairs = []
    for _ in range(100):
        true_time += rng.randint(1, 20)
        order = true_time + skew_a  # the order server looks at its clock
        true_time += rng.randint(1, 20)  # the message travels
        payment = true_time + skew_b  # and the payment server at its own
        if later_of_two:
            payment = max(payment, order + 1)
        pairs.append((order, payment))
    noon = rng.randint(0, true_time)
    return any(payment <= noon < order for order, payment in pairs)


if __name__ == "__main__":
    for name, rule in ("its own clock only", False), ("the later of two", True):
        wrong = sum(wrong_picture(rule, seed) for seed in range(2000))
        print(f"{name:19} {wrong:4} of 2,000 pictures are wrong")
```

```text
its own clock only   605 of 2,000 pictures are wrong
the later of two       0 of 2,000 pictures are wrong
```

The same idea, turned around, answers a question about a deadline. If a clock tells you how wrong it may be, you can sort every moment into "certainly before 12:00", "certainly after" and "nobody knows". [Physical Clocks](/distributed-systems/time/physical-clocks/#a-deadline-and-many-clocks) shows what to promise then.

**In logs.** You collect the logs of three services in one place, sorted by time, and look for the reason why a payment failed. The order of the lines is only as good as the clocks:

```python
# Goes below the program from "In code".
def handle_request(use_hybrid: bool) -> list[tuple[Stamp, str]]:
    true_time, log = 1000, []
    web = HLC(lambda: true_time + 40)
    orders = HLC(lambda: true_time)
    payments = HLC(lambda: true_time - 35)
    header = None  # travels with the request
    for service, clock, line in (
        ("web", web, "customer presses Buy"),
        ("orders", orders, "order 7 saved"),
        ("payments", payments, "card refused"),
        ("orders", orders, "order 7 cancelled"),
        ("web", web, "customer sees: card refused"),
    ):
        true_time += 5
        stamp = clock.update(header) if use_hybrid and header else clock.now()
        header = stamp
        log.append((stamp, f"{service}: {line}"))
    return sorted(log)


if __name__ == "__main__":
    for use_hybrid in (False, True):
        print("sorted by hybrid stamps" if use_hybrid else "sorted by clock time")
        for stamp, line in handle_request(use_hybrid):
            print("  ", stamp if use_hybrid else stamp[0], line)
```

```text
sorted by clock time
   980 payments: card refused
   1010 orders: order 7 saved
   1020 orders: order 7 cancelled
   1045 web: customer presses Buy
   1065 web: customer sees: card refused
sorted by hybrid stamps
   (1045, 0) web: customer presses Buy
   (1045, 1) orders: order 7 saved
   (1045, 2) payments: card refused
   (1045, 3) orders: order 7 cancelled
   (1065, 0) web: customer sees: card refused
```

In the first list the card is refused before anybody has pressed "Buy". Whoever trusts it will look for the fault in the wrong service. The hybrid stamps put the lines in the order in which they really followed from each other, and they cost one header.

Tracing tools get the same result in another way. Every request carries an id for the whole journey and the id of the step that called it, for example in the standard header `traceparent`. Then the tool can draw the steps as a tree, whatever the clocks say. If your system has no tracing yet, a request id in every log line is the first step, and it helps more than better clocks.

## Pitfalls at work

The steps above show one picture of noon, taken once, with clocks that keep their promise. This section is about a picture that is taken every second, and about a clock that breaks its promise. Each heading is a question that somebody with experience asks when stamps decide what belongs together. Ask it of your own system first. Then read what it finds.

### Can something still turn up below the line that I just drew?

**It shows itself like this.** Every second, a job copies "all payments since the last cut" to the bookkeeping. At the end of the month, bookkeeping has a few payments fewer than the shop. Each missing payment was written close to a full second, or it was one that took unusually long to save.

Step 3 said: take the picture late enough. A picture is a cut, and a cut is only right when nothing can still appear below it. Two things can. A server whose clock is behind stamps a payment "before the cut" after you have drawn it. And a payment gets its stamp when the server begins to handle it, but other programs can see it only when the write is finished. Most writes take 20 ms. One in 500 waits three seconds for a lock.

```python
# This one stands alone.
import random


def lost_rows(wait: int, tell_cut: bool, seed: int = 1) -> tuple[int, int]:
    """One minute of payments on two servers, one export every second."""
    rng = random.Random(seed)
    skew = {"east": -30, "west": 20}  # how wrong each clock is, in ms
    floor = {"east": 0, "west": 0}  # no new stamp may be at or below this
    rows, exported, last_cut, longest = [], 0, 0, 0
    for now in range(1, 60_001):  # true time in ms
        if rng.random() < 0.1:  # a payment arrives
            server = rng.choice(["east", "west"])
            stamp = max(now + skew[server], floor[server] + 1)
            slow = 3000 if rng.random() < 0.002 else rng.randint(1, 40)
            rows.append((stamp, now + slow))  # stamped now, visible later
        if now % 1000 == 0:  # the export runs
            cut = now - wait
            mine = [r for r in rows if last_cut < r[0] <= cut]
            if tell_cut:
                floor = {server: cut for server in floor}
                longest = max([longest] + [seen - now for _, seen in mine])
            else:
                mine = [r for r in mine if r[1] <= now]  # what it can see
            exported += len(mine)
            last_cut = cut
    return sum(stamp <= last_cut for stamp, _ in rows) - exported, longest


if __name__ == "__main__":
    for wait in (0, 100, 1000):
        lost, _ = lost_rows(wait, tell_cut=False)
        print(f"cut {wait:4} ms before now: {lost:3} payments never exported")
    lost, longest = lost_rows(0, tell_cut=True)
    print(f"the servers are told the cut: {lost} lost,",
          f"longest answer {longest} ms")
```

```text
cut    0 ms before now: 178 payments never exported
cut  100 ms before now:  15 payments never exported
cut 1000 ms before now:  15 payments never exported
the servers are told the cut: 0 lost, longest answer 2794 ms
```

Waiting helps a great deal, from 178 to 15. Then it stops helping. The 15 are the writes that hung for three seconds, and a full second of waiting doesn't reach them. You can wait five seconds. Then a write that hangs for ten gets through. **Waiting makes the loss rare. It does not end it,** and a rare loss is found later than a frequent one.

The last line has no wait at all and loses nothing. This is what "the question itself carries the stamp" means in Step 3. The export tells each server where it cuts, and the server does two things:

1. It moves its clock past the cut, as a hybrid clock does with any stamp that it hears. From now on it can't give out a stamp at or below the cut.
2. It answers only when everything that it has already stamped below the cut is finished and visible.

After that, nothing can turn up below the line. The price is in the output: one answer took 2.8 seconds, because it had to wait for a write that hung.

**What to do.** It depends on what you have.

- **A database with hybrid stamps** does both steps for you. Ask it for the state "as of" a stamp, and don't build the cut yourself from a column of times.
- **Ordinary databases, and you need what is new:** don't cut by time at all. Put a mark on each row and let the export take the rows without one, as [Physical Clocks](/distributed-systems/time/physical-clocks/#is-a-time-my-cut-between-done-and-not-done-yet) shows. A row that turns up late is still without a mark and goes with the next run.
- **Ordinary databases, and you need the state at one moment,** such as the books at midnight: let every writer publish the oldest stamp that it is still working on, and never cut above the smallest of them. Tools that process streams call this number a watermark. Until you have that, cut late, build the same picture once more an hour later, and raise an alarm when the two differ.

**The question:** "after I have drawn this line, who could still write something below it, and what stops them?"

### One clock is far ahead. What happens to all the others?

**It shows itself like this.** On Tuesday at 14:05 the report "orders as of ten seconds ago" stops growing. New orders are saved, and a plain read shows them. Their stamps carry Wednesday's date. Nobody changed any code.

A hybrid clock takes over the largest stamp that it hears. That is its strength, and it is how a mistake on one machine reaches every machine. Limits says so in a sentence, and exercise 1 lets you build the defense. Here is what happens without it, and what the defense leaves for you to do.

```python
# Goes below the program from "In code".
class CarefulHLC(HLC):
    def update(self, message: Stamp) -> Stamp:
        if message[0] - self.physical() > 500:
            raise ValueError("a stamp from the far future")
        return super().update(message)


def one_wrong_minute(kind: type[HLC]) -> None:
    rng, true_time, refused = random.Random(1), 0, 0
    wrong_by = {"a": 0, "b": 3, "c": -4}
    nodes = {n: kind(lambda n=n: true_time + wrong_by[n]) for n in "abc"}
    for true_time in range(0, 600_000, 5):  # ten minutes, a message every 5 ms
        # For one minute, c's clock shows the same time one day later.
        wrong_by["c"] = 86_400_000 if 60_000 <= true_time < 120_000 else -4
        sender, receiver = rng.sample("abc", 2)
        try:
            nodes[receiver].update(nodes[sender].now())
        except ValueError:
            refused += 1
    print(f"{kind.__name__}: after ten minutes, {refused} messages refused")
    for name, node in nodes.items():
        ahead = (node.l - true_time) / 3_600_000
        print(f"   {name}: {ahead:4.1f} hours ahead, counter at {node.c:,}")


if __name__ == "__main__":
    one_wrong_minute(HLC)
    one_wrong_minute(CarefulHLC)
```

```text
HLC: after ten minutes, 0 messages refused
   a: 23.9 hours ahead, counter at 118,092
   b: 23.9 hours ahead, counter at 118,093
   c: 23.9 hours ahead, counter at 118,090
CarefulHLC: after ten minutes, 35920 messages refused
   a:  0.0 hours ahead, counter at 0
   b:  0.0 hours ahead, counter at 0
   c: 23.9 hours ahead, counter at 63,924
```

In the first run, one wrong minute on one machine was enough. Eight minutes after the clock was set right, all three nodes still stamp a day ahead, and they will until the real time has caught up, tomorrow. During that day:

- A read "as of ten seconds ago" sees none of the new writes, because all of them lie in its future. That was the report that stopped growing.
- The clocks do nothing any more. Only the counter moves, by one for each event. If the stamp is packed into one number with 16 bits for the counter, as in exercise 2, that counter is full at 65,536. The run passed that after about five minutes.
- Anything that compares a stamp with a real time is wrong by a day, such as "delete what is older than an hour".

In the second run, nodes a and b refused every stamp that was more than half a second ahead of their own clock, and they are fine. The damage stays on c. But look at c: its clock is right again, its own stamps are still a day ahead, and the others refuse everything that it sends, 35,920 messages in nine minutes. **The defense protects the healthy nodes. It does not repair the sick one.**

**What to do.**

- Refuse a stamp from too far ahead. The limit is the largest difference that you allow between two clocks, and a message beyond it is a fault to report, not a time to take over.
- Let every node watch one number: its own `l` minus its own clock. It is normally a few milliseconds. A node that sees it far above the limit knows that it has been wrong or has heard something wrong. It should stop taking writes and call for a person.
- What the wrong node stamped in its bad minute stays in the data with tomorrow's time, and it wins every comparison until then. Finding those rows is the job from [Physical Clocks](/distributed-systems/time/physical-clocks/#a-clock-was-wrong-for-an-hour-which-writes-do-i-look-at).

**The question:** "how far ahead of my own clock may a stamp from somebody else be, and what do I do with one that is further?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**What exactly does the clock promise: its distance from the true time, or from the other clocks?** Somebody reads "our clocks are good to 200 ms", sets the wait before "done" to 200 ms, and now and then a change still gets a later stamp than something that came after it. Or they set it to 400 ms, and every write is slower than it has to be.

The wait has to be as long as the largest distance between *two* clocks, because the next event is stamped by another machine. So read the promise word by word. "Every clock is at most 200 ms away from the true time" allows one clock 200 ms ahead and another 200 ms behind: wait 400 ms. "Any two of our clocks are at most 200 ms apart" is the distance itself: wait 200 ms. In numbers, for the second promise: a server whose clock is 120 ms ahead stamps a change with .120 and waits until the true time is .200. A server that is 60 ms behind then stamps everything that begins afterwards with .140 or later, and .140 is after .120.

Then say who pays and what it leans on. The one who writes pays, on every write, and readers pay nothing. The wait leans on the promise: a server that is 3 seconds behind breaks it, and the wait protects nothing. Passing the stamp along with the request, as the hybrid clock does, doesn't lean on any clock, but it only reaches those to whom something carries the stamp. A friend on another phone gets no stamp from your laptop. The wait covers the friend too. That is why systems that can do both, do both, and take a server out when its clock is off by more than the promise.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A team builds the report "all orders up to 12:00" at 12:00:00 sharp, from every row with a stamp up to noon. The same report, built once more at 12:05 for a check, has three orders more.</summary>

*Can something still turn up below the line?* It did, three times: orders that were stamped just before noon and finished writing just after, or that came from a server whose clock was a little behind. Building the report at 12:05 makes this rare. It ends only when the servers are told the cut, or when each writer publishes the oldest stamp that it still works on. The check that found it is worth keeping: build the picture twice, some time apart, and compare.

</details>

<details class="check" markdown="1">
<summary>A database of this kind runs on three virtual machines and is told that clocks differ by at most 500 ms. One night, the host moves a machine, and it stands still for two seconds. Next morning, one customer reports having seen an old balance right after a deposit.</summary>

The 500 ms are a promise that the database builds on, as Limits says. When the machine went on, its clock was two seconds behind, until something set it right. A read on that machine got a stamp that was older than the deposit, and it was served without the restart that [Step 4](#step-4-what-hlc-cannot-give-you) describes, because the deposit lay outside the window in which the database looks. The read can't notice this, and the nodes, which do compare their clocks, find out a little later. So measure the difference between the clocks from outside as well, with an alarm at half the limit. If machines are moved while they run, let the database read a clock that doesn't stand still with them (in CockroachDB, `--clock-device`). And let a node that finds itself beyond the limit stop, which is what such databases do. A node that stops is a small outage. A node that goes on answers wrongly without telling anyone.

</details>

<details class="check" markdown="1">
<summary>A home-made service stamps every change with a hybrid clock that it keeps in memory. After a restart, a few records show an older value than before the restart, although newer changes were saved.</summary>

Before the restart, the node's `l` was ahead of its own clock, because it had heard a stamp from a machine with a faster clock. The restart threw `l` away, and the node began again at its own clock, a little *below* stamps that it had already given out. Changes after the restart got smaller stamps than changes before it, and so they lost. It is the restart question from [Lamport Clocks](/distributed-systems/time/lamport-clocks/#what-number-does-it-give-out-after-a-restart-and-after-a-restore) with a clock in it. Either write a limit to the disk from time to time ("I give out nothing above this without writing again") and begin above it after a restart. Or wait after a start for as long as two clocks may differ, before the first stamp.

</details>

## Where it shows up

- **CockroachDB and YugabyteDB** use hybrid logical clocks with a configured maximum clock offset, and restart reads that fall inside the uncertainty window.
- **MongoDB** orders operations across a cluster with a hybrid "cluster time".
- **Google Spanner** uses TrueTime and commit wait.
- **Amazon Aurora DSQL**, generally available since 2025, orders transactions using timestamps from Amazon's precision time service, which reports an error bound in the same spirit as TrueTime.

## The papers

{% include paper.html id="kulkarni-2014" %}

For Spanner, the TrueTime part is Sections 3 and 4.1. The rest of the paper is the subject of the [distributed SQL page](/distributed-systems/transactions/distributed-sql/).

{% include paper.html id="corbett-2012" %}

## Limits

- **One bad clock can poison HLC.** A node whose clock is an hour ahead drags everyone's `l` forward. Systems defend themselves by rejecting timestamps too far in the future, and CockroachDB makes a node shut itself down if its clock strays past the limit.
- **The configured error bound is a promise.** If real clock error exceeds the maximum offset you configured, HLC-based databases can return [stale reads](/distributed-systems/replication/consistency-models/), values older than one already confirmed, without knowing.
- **Commit wait can be latency.** No write is confirmed before the uncertainty has passed. With good clocks, that is usually over before the other copies of the data have answered. With bad ones, every write waits for it.
- **A narrow interval over long distances needs hardware.** Atomic clocks and GPS antennas in every data center were once a Google-only luxury. Cloud time services have made bounded clocks available to everyone, with error bounds you should still measure and not assume. Since 2026, there is also a Spanner for your own machines (Spanner Omni) whose TrueTime is made of software: one server gives the time, and every machine counts the journey to it as uncertainty. That needs no atomic clock, and the interval grows with the length of the journey.

## Check yourself

<details class="check">
<summary>An HLC node has (l=200, c=0) and its physical clock reads 180. It receives a message stamped (200, 3). What is its new timestamp?</summary>
<p>The largest of l, ml and the physical clock is 200, and both l and ml equal it. So l stays 200 and c becomes max(0, 3) + 1 = 4. The result is (200, 4), which is after both the node's last event and the message.</p>
</details>

<details class="check">
<summary>TrueTime returns [1000, 1006]. A transaction picks commit timestamp 1006. When may it tell the client it has committed?</summary>
<p>When TT.now().earliest is greater than 1006, meaning true time has certainly passed 1006. With a 6 ms wide interval that is about 6 ms later.</p>
</details>

<details class="check">
<summary>Why does commit wait make timestamp order match real-time order without any messages between transactions?</summary>
<p>A transaction is not reported as finished until true time is definitely past its timestamp. Any transaction that starts afterwards picks the upper end of its own interval. That end lies past true time, and true time is already past the first timestamp. So it must pick a larger one.</p>
</details>

<details class="check">
<summary>A database assumes that clocks are within 500 ms of each other. A read at timestamp 20,000 finds values stamped 19,700, 20,400 and 20,700. What does it do?</summary>
<p>20,400 is less than 500 ms ahead, so it may have been written before the read began, by a node with a fast clock. The read cannot tell, so it starts again at 20,400 and takes this value. What about 20,700, which is now only 300 ms ahead? It is still ignored. The limit is counted from the moment when the read really began, and that was 20,000 by its clock. Whatever is stamped later than 20,500 was certainly written after that. If the limit moved along with every restart, a read on a busy record might never end.</p>
</details>

<details class="check">
<summary>Spanner's interval is a few milliseconds wide. A competitor with ordinary clocks must assume 250 ms. Why can the competitor not simply use commit wait as well?</summary>
<p>It could, and every read-write transaction would then pause for about 250 ms. Commit wait lasts for the width of the uncertainty on each commit. A few milliseconds are usually over before the other copies of the data have answered. A quarter of a second is not. So systems on ordinary clocks pay in occasional read restarts instead, and accept that a pair of unrelated transactions may be ordered against real time.</p>
</details>
