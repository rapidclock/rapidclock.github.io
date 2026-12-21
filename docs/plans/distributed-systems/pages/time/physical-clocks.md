---
title: Why You Cannot Trust the Clock
description: Computer clocks drift, jump and disagree. See how far apart they get, how NTP pulls them back, and how ordering events by timestamp silently loses data.
kind: concept
level: Beginner
time: 16 min
prereqs:
  - /distributed-systems/foundations/partial-failure/
next:
  - /distributed-systems/time/lamport-clocks/
papers:
  - mills-1991
---

## The problem

A user fixes a typo in their email address. The first save goes through server A. A moment later they correct it again, and that save goes through server B. Each server stamps the write with its own clock, and the database keeps the write with the latest timestamp. This rule is called **last write wins**.

Server B's clock is a fifth of a second behind server A's. The second save gets an earlier timestamp than the first. The database throws away the newer write and keeps the older one. Nobody is told.

## Building the idea

### Step 1: Every clock drifts

A computer keeps time by counting the vibrations of a quartz crystal. Crystals are cheap and slightly wrong, and their speed changes with temperature. A typical server's clock runs fast or slow by tens of parts per million (ppm). This steady error in speed is called **drift**. Google assumes up to 200 ppm when designing Spanner. That is 17 seconds a day.

### Step 2: Synchronizing helps, up to a point

**NTP** (Network Time Protocol) asks a better clock for the time. The trouble is that the answer is old by the time it arrives. So the client measures the round trip and assumes the request and the reply took equally long:

```text
t0  client sends the request     (client's clock)
t1  server receives it           (server's clock)
t2  server sends the reply       (server's clock)
t3  client receives it           (client's clock)

offset = ((t1 - t0) + (t2 - t3)) / 2
```

If the two directions were not equally fast, the estimate is off by half the difference. Over the internet, NTP usually gets within a few milliseconds. Inside a data center it can reach well under a millisecond. When it is misconfigured or blocked, clocks can be off by minutes and nobody notices.

### Step 3: A machine has two clocks

- The **time-of-day clock** answers "what time is it?". NTP may move it forwards or backwards at any moment.
- The **monotonic clock** answers "how long since some arbitrary point?". It only moves forwards and means nothing to another machine.

Use the monotonic clock for durations and timeouts. Use the time-of-day clock to show humans a date. Mixing them up produces negative durations, and those have taken down production systems.

### Step 4: Timestamps cannot order close events

If two clocks may differ by 10 ms, then two events on different machines closer than 10 ms apart have no reliable order by timestamp. The numbers will pick an order anyway. It may be the wrong one.

Last write wins turns that uncertainty into data loss: a write with a "too early" timestamp is dropped as if it were old.

### Step 5: Two ways out

1. **Stop using physical time for ordering.** Count events instead. That gives [logical clocks](/distributed-systems/time/lamport-clocks/), the next page.
2. **Keep physical time, but admit the error.** If you know the clock is right to within 5 ms, you can wait out the doubt. That is the idea behind [TrueTime](/distributed-systems/time/hybrid-clocks/).

## Try it yourself

{% include viz.html type="clock-drift" %}

Two servers, each with a clock that runs slightly fast or slow, and a true-time line above them.

1. Let the clocks run without sync and watch the gap grow.
2. Turn on **NTP sync** and see the sawtooth: drift, correct, drift.
3. Press **Write via A** and then **Write via B**. Find a moment where the later write gets the earlier timestamp and is lost.
4. Make the network asymmetric and see NTP settle on the wrong offset.

## Build it by hand

You will build two small things: a pair of servers with wrong clocks that lose a write under "last write wins", and the four-timestamp calculation NTP uses to estimate how wrong a clock is.

### Build 1: A server with a clock that is off

Give each server a fixed error, its **skew**: the difference between what its clock says and the true time. Positive means fast. The server never sees true time. It only sees `clock()`.

```python
@dataclass
class Server:
    name: str
    skew_ms: int  # how far this server's clock is from true time
    value: str = ""
    stamp: int = -1

    def clock(self, true_ms: int) -> int:
        return true_ms + self.skew_ms
```

`@dataclass` writes the constructor for you from the listed fields. `value` and `stamp` are the stored data and the timestamp of the write that put it there.

### Build 2: Last write wins

The simplest rule for conflicting writes: every write carries a timestamp, and a replica keeps a write only if its timestamp is higher than what it already holds. The timestamp comes from the clock of whichever server took the request.

```python
def write(replicas: list[Server], via: Server, true_ms: int, value: str) -> None:
    stamp = via.clock(true_ms)  # the receiving server's idea of "now"
    for replica in replicas:
        if stamp > replica.stamp:  # last write wins
            replica.value, replica.stamp = value, stamp
    print(f"true time {true_ms}: write {value!r} via {via.name}, stamped {stamp}")
```

The rule is one comparison, `stamp > replica.stamp`. It is only as good as the stamps.

### Build 3: Lose a write

Send one write through the fast server, then a later one through the slow server.

```python
a = Server("A", skew_ms=+120)
b = Server("B", skew_ms=-90)
write([a, b], via=a, true_ms=1000, value="alice@old.example")
write([a, b], via=b, true_ms=1100, value="alice@new.example")
print(f"stored: {a.value!r}  (the newer write was dropped)")
```

The second write happens 100 ms later in true time. But A stamped the first at 1120 and B stamps the second at 1010. The comparison says the newer write is older, and it is dropped without any error.

### Build 4: Estimate a clock's error

To correct a clock you ask a better one what time it is. The catch is that the answer is stale by the time it arrives. NTP records four times: `t0` when the client sends, `t1` when the server receives, `t2` when the server replies, `t3` when the client receives. `t0` and `t3` are read from the client's clock, `t1` and `t2` from the server's.

```python
def ntp_offset(t0: int, t1: int, t2: int, t3: int) -> float:
    return ((t1 - t0) + (t2 - t3)) / 2
```

`t1 - t0` is the server's lead plus the outbound delay. `t2 - t3` is the server's lead minus the return delay. Average them and the delays cancel, if they are equal.

```python
# The server is really 250 ms ahead. The request takes 20 ms, the reply 30 ms.
t0 = 1000
t1 = t0 + 250 + 20
t2 = t1 + 2
t3 = t0 + 20 + 2 + 30
print(f"NTP estimates the offset as {ntp_offset(t0, t1, t2, t3)} ms; the truth is 250")
```

Here the request takes 20 ms and the reply 30 ms. The estimate is off by 5 ms, which is half the difference between the two delays. No amount of arithmetic can remove that error, because the client has no way to measure each direction on its own.

### Check it

- The stored value must be the old address.
- With equal delays in both directions, `ntp_offset` must return exactly 250.
- Break it on purpose: give both servers the same skew. The write is no longer lost. It is the *difference* between clocks that hurts, not their distance from true time.

### Take it further

1. Add drift: make skew grow by a few milliseconds per simulated second, and run `ntp_offset` every ten seconds to pull it back. Plot the sawtooth.
2. Find the smallest gap between two writes that last-write-wins orders correctly, as a function of the two skews.
3. Use both of your machine's real clocks: time a `time.sleep(1)` with `time.time()` and with `time.monotonic()`, and read the documentation for why only the second is safe for measuring durations.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
last write wins, on each replica:
    on write(value, stamp):
        if stamp > stored stamp:
            store (value, stamp)
        else:
            drop the write          looks old, may not be

NTP offset:
    offset = ((t1 - t0) + (t2 - t3)) / 2
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass
class Server:
    name: str
    skew_ms: int  # how far this server's clock is from true time
    value: str = ""
    stamp: int = -1

    def clock(self, true_ms: int) -> int:
        return true_ms + self.skew_ms


def write(replicas: list[Server], via: Server, true_ms: int, value: str) -> None:
    stamp = via.clock(true_ms)  # the receiving server's idea of "now"
    for replica in replicas:
        if stamp > replica.stamp:  # last write wins
            replica.value, replica.stamp = value, stamp
    print(f"true time {true_ms}: write {value!r} via {via.name}, stamped {stamp}")


def ntp_offset(t0: int, t1: int, t2: int, t3: int) -> float:
    return ((t1 - t0) + (t2 - t3)) / 2


if __name__ == "__main__":
    a = Server("A", skew_ms=+120)
    b = Server("B", skew_ms=-90)
    write([a, b], via=a, true_ms=1000, value="alice@old.example")
    write([a, b], via=b, true_ms=1100, value="alice@new.example")
    print(f"stored: {a.value!r}  (the newer write was dropped)")

    # The server is really 250 ms ahead. The request takes 20 ms, the reply 30 ms.
    t0 = 1000
    t1 = t0 + 250 + 20
    t2 = t1 + 2
    t3 = t0 + 20 + 2 + 30
    print(f"NTP estimates the offset as {ntp_offset(t0, t1, t2, t3)} ms; the truth is 250")
```

</div>
</div>

Output:

```text
true time 1000: write 'alice@old.example' via A, stamped 1120
true time 1100: write 'alice@new.example' via B, stamped 1010
stored: 'alice@old.example'  (the newer write was dropped)
NTP estimates the offset as 245.0 ms; the truth is 250
```

The NTP estimate is 5 ms off, which is half of the 10 ms difference between the two directions.

## The paper

{% include paper.html id="mills-1991" %}

David Mills designed NTP and looked after it for three decades. This paper describes version 3: a hierarchy of servers (stratum 1 has an atomic or GPS clock, stratum 2 asks stratum 1, and so on), the offset formula above, and the filtering that picks the most believable of several servers. The part worth reading as an engineer is the error analysis. NTP does not only estimate the time. It estimates how wrong it might be. Most software throws that second number away, and the idea of keeping it is what TrueTime later built on.

## Where it shows up

- **Cassandra** resolves conflicting writes by timestamp, cell by cell. Its documentation tells operators to keep clocks tightly synchronized for exactly this reason.
- **Leap seconds.** On 1 January 2017 a leap second made time appear to go backwards inside Cloudflare's DNS software, which computed a negative duration and crashed on some machines.
- **Leases and certificates.** Anything that expires "at time T" trusts that both sides agree on when T is.
- **Cloud time services.** By 2026 the large clouds offer clock sync in the microsecond range using hardware timestamping, and expose the error bound to applications. The error is smaller. It is still not zero.

## Limits

- **No sync is perfect.** NTP's accuracy depends on the network being symmetric, and it usually is not quite.
- **A clock can be badly wrong and look fine.** A machine with a dead NTP daemon keeps answering "what time is it?" confidently.
- **Virtual machines pause.** A paused VM resumes with a clock that jumps forward, or worse, one that has not yet noticed.
- **Timestamps are still useful.** For logs, metrics and anything a human reads, wall-clock time is right. The trap is using it to decide which of two writes survives.

## Check yourself

<details class="check">
<summary>A server measures how long a request took by subtracting two time-of-day readings and gets a negative number. What happened, and what should it have used?</summary>
<p>NTP (or a leap second) moved the time-of-day clock backwards between the two readings. Durations should come from the monotonic clock, which never goes backwards.</p>
</details>

<details class="check">
<summary>NTP's request takes 5 ms and the reply takes 45 ms. How wrong is the offset estimate?</summary>
<p>The formula assumes both took 25 ms. The error is half the difference between the two directions: (45 − 5) / 2 = 20 ms.</p>
</details>

<details class="check">
<summary>Two servers are synchronized to within 10 ms. Two writes to the same key arrive 3 ms apart at different servers. Why is last write wins unsafe here?</summary>
<p>The gap between the writes is smaller than the clock error, so the later write can carry the earlier timestamp. Last write wins would then keep the older value and drop the newer one without any error.</p>
</details>
