---
title: Hybrid Clocks and TrueTime
description: Two ways to get timestamps that are close to real time and still safe to order by. Hybrid logical clocks patch a physical clock with a counter, and TrueTime waits out its own uncertainty.
kind: concept
level: Advanced
time: 20 min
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

You now have two kinds of clock, each with half of what a database wants.

- **Physical clocks** mean something. You can ask for "the data as of 12:00:05". But they are wrong by milliseconds, so they can order events incorrectly.
- **Logical clocks** never order a cause after its effect. But "event 48121" means nothing to a person, and two machines that have not exchanged messages have unrelated counters.

A database spread over several regions wants both: timestamps that look like wall-clock time, and an order it can trust.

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

When clocks are well synchronized, the physical clock keeps moving `l` forward and `c` stays at 0. When a message arrives from a node whose clock is ahead, the receiver adopts the larger `l` and uses `c` to stay ahead of it, exactly as a Lamport clock would.

### Step 3: What HLC gives you

- If `a` happened before `b`, then `HLC(a) < HLC(b)`. The Lamport guarantee.
- `l` never strays from true time by more than the clock error. Timestamps stay meaningful.
- It fits in 64 bits, so it can replace a plain timestamp column.

### Step 4: What HLC cannot give you

Take two transactions on different nodes with **no message between them**. T1 finishes, and a moment later in real time T2 starts. If T2's node has a slow clock, T2 can get the smaller timestamp. Anyone reading "as of T2's time" will not see T1, even though T1 was already finished. Order by timestamp no longer matches order in real time.

Databases that use HLC handle this with an **uncertainty window**. If a read finds a value stamped slightly in its future, within the maximum clock error, it cannot tell whether that value was really written earlier. So it restarts at a later timestamp. This is correct and occasionally slow.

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

Any transaction that starts after this one finished will ask for the time after that wait, and so will get a timestamp larger than `s`. Timestamp order now matches real-time order, everywhere on Earth, with no message between the two transactions. Spanner calls this **external consistency**.

The price is the wait: about the width of the interval on every read-write transaction. That is why Google spends money on clocks. **Better clocks mean shorter waits.**

### Step 7: The trade in one sentence

To order two events you can either talk (exchange messages, as in logical clocks) or wait (out-sit the clock error, as in TrueTime). Hybrid systems do a bit of each.

## What people get wrong

- **"A hybrid clock is a more accurate clock."** It is exactly as accurate as the physical clocks under it. What it adds is that timestamps never contradict the messages that were actually exchanged.
- **"HLC orders any two events correctly."** Only events connected by messages. Two events on nodes that have not talked are ordered by their physical clocks, with all the error that implies.
- **"TrueTime means Google's clocks are perfect."** It means they are honest. The API's whole point is to say how wrong the clock might be, and the database waits out exactly that much.
- **"Commit wait slows every operation."** It delays read-write transactions by about the width of the interval. Reads at a timestamp do not wait at all, and that is the bulk of most workloads.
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

You will build a hybrid logical clock: a class with two numbers and two methods. It is the Lamport clock from two pages ago with one change, which is that it reads the machine's own clock first and only falls back to counting when that clock would break the ordering.

### Build 1: The state

A stamp is a pair. `l` is the largest physical time this node has seen anywhere, in milliseconds. `c` is a counter that separates events sharing the same `l`.

```python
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

### Check it

- Every stamp a node issues must be greater than its previous one.
- A receive must return a stamp greater than the message's stamp.
- `l` must never exceed the largest physical clock reading in the system. Here that bounds the gap between `l` and true time by the clock error, 50 ms.
- Break it on purpose: in the second branch of `update`, set `self.c = 0`. Send two messages with the same `l` and counters 0 and 1. The receiver can now issue the same stamp twice.

### Take it further

1. Refuse messages whose `l` is too far ahead of your physical clock, say 500 ms. CockroachDB does this so that one node with a badly wrong clock cannot drag the whole cluster's timestamps into the future.
2. Pack `(l, c)` into one 64-bit integer, with 48 bits for milliseconds and 16 for the counter, so it fits where a plain timestamp did.
3. Build commit wait: a `TrueTime` class whose `now()` returns `(earliest, latest)`, and a `commit` that picks `latest` and sleeps until `earliest` has passed it. Show two transactions on nodes with different clock errors always getting stamps in their real order.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
commit(transaction):
    s = TT.now().latest
    apply writes with timestamp s
    while TT.now().earliest <= s:
        wait
    release locks, reply to client
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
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
```

</div>
</div>

Output:

```text
true 100: fast node sends       (150, 0)
true 105: slow node receives    (150, 1)   (its own clock says 55)
true 110: slow node, next event (150, 2)
true 300: slow node, much later (250, 0)   (physical time has caught up)
```

The slow node's own clock read 55 when the message arrived. A plain physical timestamp would have placed the receive 95 ms before the send. The hybrid clock keeps it after.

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
- **Commit wait is latency.** Every write transaction pays the uncertainty width. It is small with good clocks and unacceptable with bad ones.
- **TrueTime needs hardware.** Atomic clocks and GPS antennas in every data center were once a Google-only luxury. Cloud time services have made bounded clocks available to everyone, with error bounds you should still measure and not assume.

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
<p>A transaction is not reported as finished until true time is definitely past its timestamp. Any transaction that starts afterwards reads a clock interval that lies entirely after that timestamp, so it must pick a larger one.</p>
</details>

<details class="check">
<summary>A database assumes clocks are within 250 ms of each other. A read at timestamp 1,000 finds a value stamped 1,100 and another stamped 1,400. What does it do with each?</summary>
<p>The value at 1,100 is within 250 ms of the read's timestamp, so it might have been written before the read began by a node with a fast clock. The read cannot tell, so it restarts at a timestamp above 1,100 and will then see it. The value at 1,400 is beyond the uncertainty window. It was certainly written after the read began and is ignored.</p>
</details>

<details class="check">
<summary>Spanner's interval is a few milliseconds wide. A competitor with ordinary clocks must assume 250 ms. Why can the competitor not simply use commit wait as well?</summary>
<p>It could, and every read-write transaction would then pause for about 250 ms. Commit wait costs the width of the uncertainty on each commit, which is affordable at a few milliseconds and not at a quarter of a second. So systems on ordinary clocks pay in occasional read restarts instead, and accept that a pair of unrelated transactions may be ordered against real time.</p>
</details>
