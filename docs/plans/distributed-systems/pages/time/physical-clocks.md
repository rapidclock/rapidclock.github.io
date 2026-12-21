---
title: Why You Cannot Trust the Clock
description: Computer clocks drift, jump and disagree. See how far apart they get, how NTP pulls them back, and how ordering events by timestamp silently loses data.
kind: concept
level: Beginner
time: 12 min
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

A computer keeps time by counting the vibrations of a quartz crystal. Crystals are cheap and slightly wrong, and their speed changes with temperature. A typical server drifts by tens of parts per million. Google assumes up to 200 ppm when designing Spanner. That is 17 seconds a day.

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
