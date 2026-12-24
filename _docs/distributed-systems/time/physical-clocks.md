---
title: Why You Cannot Trust the Clock
description: Computer clocks drift, jump and disagree. See how far apart they get, how NTP pulls them back, and how ordering events by timestamp silently loses data.
kind: concept
level: Beginner
time: 30 min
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

A computer keeps time by counting the vibrations of a quartz crystal. Crystals are cheap and slightly wrong, and their speed changes with temperature. A typical server's clock runs fast or slow by tens of parts per million (ppm). This steady error in speed is called **drift**. Google assumes up to 200 ppm in the design of Spanner, its worldwide database. That is 17 seconds a day.

### Step 2: Synchronizing helps, up to a point

**NTP** (Network Time Protocol) asks a better clock for the time. The trouble is that the answer is old by the time it arrives. So the client measures the round trip and assumes the request and the reply took equally long:

```text
t0  client sends the request     (client's clock)
t1  server receives it           (server's clock)
t2  server sends the reply       (server's clock)
t3  client receives it           (client's clock)

offset = ((t1 - t0) + (t2 - t3)) / 2
```

If the two directions were not equally fast, the estimate is off by half the difference. Over the internet, NTP usually gets within some tens of milliseconds. On a good local network it can reach a millisecond or less. When the program that does this has died, or a firewall blocks it, clocks can be off by minutes and nobody notices.

### Step 3: A machine has two clocks

- The **time-of-day clock** answers "what time is it?". NTP may move it forwards or backwards at any moment. In Python it is `time.time()` and `datetime.now()`.
- The **monotonic clock** answers "how long since some arbitrary point?". It only moves forwards and means nothing to another machine. In Python it is `time.monotonic()`.

Use the monotonic clock for durations and timeouts. Use the time-of-day clock to show humans a date. Mixing them up produces negative durations, and those have taken down production systems.

### Step 4: Timestamps cannot order close events

If two clocks may differ by 10 ms, then two events on different machines closer than 10 ms apart have no reliable order by timestamp. The numbers will pick an order anyway. It may be the wrong one.

Last write wins turns that uncertainty into data loss: a write with a "too early" timestamp is dropped as if it were old.

Those clocks were a little apart, and one write was lost. It gets worse if a clock is *far* off. Somebody plays with the date of a tablet, and it saves one version of a shopping list with a stamp from the year 2031. From now on, every honest change of this list carries an earlier time, and loses. All writes are lost, on every copy that the stamp has reached, until 2031. And a repair on the server alone doesn't last, because the next device that syncs brings the stamp back. Exercise 5 builds this, finds it and repairs it.

### Step 5: Three ways out

1. **Let the write say what it is based on.** This repairs the story at the top of the page, and it needs no clock at all. The first save gets a number back, say version 7. The browser keeps the number and sends it along with the next save: "this one comes after version 7". Server B now knows that it holds the newer value, whatever its clock says. Build 5 does this.
2. **Stop using physical time for ordering, everywhere.** The first way works because one browser saw both saves. For events all over a system, count instead of looking at the clock. That gives [logical clocks](/distributed-systems/time/lamport-clocks/), the next page.
3. **Keep physical time, but admit the error.** If you know the clock is right to within 5 ms, you can wait out the doubt. That is the idea behind [TrueTime](/distributed-systems/time/hybrid-clocks/).

## What people get wrong

- **"Servers know what time it is."** Each has an estimate with an error it usually cannot see. Two servers asked at the same instant will give different answers.
- **"We run NTP, so our clocks agree."** To within some milliseconds on a good day. NTP that is blocked, misconfigured or pointed at a bad source fails silently, and clocks minutes apart look perfectly healthy from inside.
- **"A later timestamp means it happened later."** Only if the gap between the events is larger than the gap between the clocks. Below that, timestamp order is a coin toss that looks like a fact.
- **"Time only moves forwards."** The time-of-day clock is adjusted, and an adjustment can be backwards. Code that subtracts two readings of it can get a negative duration.
- **"Last write wins loses a write only when two users collide."** It can lose a single user's second save, as on this page. The condition is skew between two servers, and no conflict is needed.
- **"Better clocks would make the problem go away."** They shrink the window. Atomic clocks and GPS get the error down to about a millisecond or less, and events closer together than that are still unordered. The honest fix is to count events, or to carry the error bound with the timestamp.

## Try it yourself

{% include viz.html type="clock-drift" %}

Two servers, each with a clock that runs slightly fast or slow, and a true-time line above them.

1. Let the clocks run without sync and watch the gap grow.
2. Turn on **NTP sync** and see the sawtooth: drift, correct, drift.
3. Press **Write via A** and then **Write via B**. Find a moment where the later write gets the earlier timestamp and is lost.
4. Make the network asymmetric and see NTP settle on the wrong offset.

## Build it by hand

You will build three small things: a pair of servers with wrong clocks that lose a write under "last write wins", the four-timestamp calculation NTP uses to estimate how wrong a clock is, and the repair that needs no clock.

### Build 1: A server with a clock that is off

Give each server a fixed error, its **skew**: the difference between what its clock says and the true time. Positive means fast. The server never sees true time. It only sees `clock()`.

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

### Build 5: Repair it without a clock

```python
def save(via: Server, value: str, seen: int) -> int:
    """No clock. The client says which version it has seen, and gets the new one."""
    via.value, via.stamp = value, max(seen, via.stamp) + 1
    return via.stamp


def compare_notes(a: Server, b: Server) -> None:
    """Later the two servers talk, and both keep the higher version."""
    newer = max(a, b, key=lambda server: server.stamp)
    for server in (a, b):
        server.value, server.stamp = newer.value, newer.stamp
```

```python
a = Server("A", skew_ms=+120)
b = Server("B", skew_ms=-90)
seen = save(a, "alice@old.example", seen=0)  # the browser keeps the number
seen = save(b, "alice@new.example", seen)  # and sends it with the next save
compare_notes(a, b)
print(f"with version numbers: {a.value!r}, version {a.stamp}")
```

The clocks are as wrong as before, and nobody asks them. Look at what server B knows when the second save arrives: nothing. It has not heard of the first one yet. It gives out number 2 all the same, because the *browser* carried the number 1 from A to B. The order travels with the message.

### Check it

- The stored value after the first two writes must be the old address.
- After the two saves with numbers it must be the new one, with version 2. If you send `seen=0` both times, both servers give out version 1, and the order is lost again.
- With equal delays in both directions, `ntp_offset` must return exactly 250.
- Break it on purpose: give both servers the same skew in Build 3. The write is no longer lost. It is the *difference* between clocks that hurts, not their distance from true time.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **The sawtooth.** Let a clock lose 3 ms in every second, and correct it with `ntp_offset` every ten seconds. The request takes 20 ms and the reply 30 ms. Print the error before and after every correction. (It climbs to 30, later 35, and falls back to 5 each time. Never to 0)
2. **The smallest gap.** How far apart must two writes be, so that last write wins keeps the right one? Take the skews +120 and -90, and then find a formula. (211 ms. The first skew minus the second, plus 1)
3. **Set back during a measurement.** Time a request that takes 0.3 seconds with a clock that is set back by 3.5 seconds in the middle. (-3.2 seconds)
4. **Two devices.** Repeat Build 5, but let a phone and a laptop both start from version 1 and save different addresses, through different servers. Which one is kept? (Both get version 2, and it is a coin toss)
5. **A write from the future.** A phone, a server and a tablet keep one shopping list, and the later stamp wins. For one day, the tablet's clock is five years ahead, and it saves once. Show that the phone can't change the list any more. Find the copies whose stamp can't be true. Repair it on the server alone, sync, and look again. Then give every copy a rule: a stamp that is more than a minute ahead of its own clock is not accepted, and its own stamp is set back once. (After the repair on the server, the old text is back on all three. With the rule, the phone's change stays, and a second mistake of the tablet reaches nobody)

<details class="check" markdown="1">
<summary>Solutions 1 and 2: the sawtooth, and the smallest gap</summary>

```python
# Goes below the program from "In code".
def survives(gap_ms: int, skew_a: int, skew_b: int) -> bool:
    """Is the write kept that comes gap_ms later, through the other server?"""
    return gap_ms + skew_b > skew_a


if __name__ == "__main__":
    error = 0.0  # how far the client's clock is behind the server, in ms
    for second in range(0, 41, 5):
        if second and second % 10 == 0:
            t1 = 0 + error + 20
            measured = ntp_offset(0, t1, t1 + 2, 20 + 2 + 30)
            print(f"second {second}: {error:3.0f} ms behind", end=", ")
            error -= measured
            print(f"after the correction {error:3.0f}")
        error += 5 * 3  # it loses 3 ms in every second

    gap = next(g for g in range(1_000) if survives(g, +120, -90))
    print("smallest gap for skews +120 and -90:", gap, "ms")
```

```text
second 10:  30 ms behind, after the correction   5
second 20:  35 ms behind, after the correction   5
second 30:  35 ms behind, after the correction   5
second 40:  35 ms behind, after the correction   5
smallest gap for skews +120 and -90: 211 ms
```

The error climbs, is corrected, and climbs again. But the correction never ends at 0. It ends at 5, half the difference between the 20 ms there and the 30 ms back. NTP cannot see that error, so it corrects to the wrong value with great care.

For the gap: the second stamp must be larger than the first, so the gap must be larger than 120 + 90 = 210. At exactly 210 the stamps are equal, and "keep it only if it is higher" drops the new one.

</details>

<details class="check" markdown="1">
<summary>Solution 3: set back during a measurement</summary>

```python
# Goes below the program from "In code".
class Clock:
    def __init__(self, now: float) -> None:
        self.now = now


def measure(clock: Clock, correction: float) -> float:
    start = clock.now
    clock.now += 0.3  # the request takes 0.3 seconds
    clock.now += correction  # NTP corrects the clock in the meantime
    return clock.now - start


if __name__ == "__main__":
    print(f"time of day: {measure(Clock(50_000), correction=-3.5):.1f} seconds")
    print(f"monotonic:   {measure(Clock(700), correction=0):.1f} seconds")
```

```text
time of day: -3.2 seconds
monotonic:   0.3 seconds
```

A negative duration is the lucky case, because somebody notices. If the clock is set *forward* by 3.5 seconds, the request seems to have taken 3.8 seconds. It is counted as a timeout, somebody looks for a slow server, and there is none.

</details>

<details class="check" markdown="1">
<summary>Solution 4: two devices</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    a, b = Server("A", 0), Server("B", 0)
    seen = save(a, "alice@old.example", seen=0)
    compare_notes(a, b)  # both servers have version 1, and so do both devices

    phone = save(a, "alice@phone.example", seen)
    laptop = save(b, "alice@laptop.example", seen)
    print("phone was given version", phone, "and the laptop version", laptop)
    compare_notes(a, b)
    print("kept:", a.value)
```

```text
phone was given version 2 and the laptop version 2
kept: alice@phone.example
```

Both changes are based on version 1, and neither knows of the other. Both get the number 2. `max` then keeps the first of the two that it sees, and that is as good as tossing a coin.

A number can say "this comes after that". Here nothing came after anything. The two changes are side by side, and a single number has no way to say so. The page on [vector clocks](/distributed-systems/time/vector-clocks/) builds a clock that can.

</details>

<details class="check" markdown="1">
<summary>Solution 5: a write from the future</summary>

```python
# This one stands alone.
DAY = 24 * 60 * 60
YEAR = 365 * DAY


class Copy:
    """A device or the server. It keeps one list. The later stamp wins."""

    def __init__(self, name: str, ahead: int = 0) -> None:
        self.name, self.ahead = name, ahead  # ahead: how wrong its clock is
        self.stamp, self.text = 0, ""
        self.limit: int | None = None  # how far ahead a stamp may be

    def save(self, now: int, text: str) -> None:
        self.stamp, self.text = now + self.ahead, text

    def take(self, other: "Copy", now: int) -> None:
        if self.limit is not None and other.stamp > now + self.limit:
            return  # a stamp from the future: not accepted
        if other.stamp > self.stamp:
            self.stamp, self.text = other.stamp, other.text

    def clean(self, now: int) -> None:
        """Looks at its own stamp once, and sets it back if it can't be true."""
        if self.limit is not None and self.stamp > now + self.limit:
            self.stamp = now


def sync(now: int, *copies: Copy) -> None:
    for a in copies:
        for b in copies:
            a.take(b, now)


def show(what: str, *copies: Copy) -> None:
    print(f"{what:31}" + "".join(f"{c.text:13}" for c in copies).rstrip())


if __name__ == "__main__":
    phone, server, tablet = Copy("phone"), Copy("server"), Copy("tablet")
    print(" " * 31 + "phone        server       tablet")
    phone.save(1 * DAY, "milk")
    sync(1 * DAY, phone, server, tablet)
    tablet.ahead = 5 * YEAR  # somebody has played with the date
    tablet.save(2 * DAY, "milk, toys")
    sync(2 * DAY, phone, server, tablet)
    tablet.ahead = 0  # and has put it right again
    phone.save(3 * DAY, "milk, bread")
    show("day 3, the phone has saved", phone, server, tablet)
    sync(3 * DAY, phone, server, tablet)
    show("  after the sync", phone, server, tablet)

    now = 4 * DAY
    late = [c.name for c in (phone, server, tablet) if c.stamp > now]
    print("stamps from the future:", late)

    server.save(now, "milk, bread")  # repair 1: put it right on the server
    show("day 4, repaired on the server", phone, server, tablet)
    sync(now, phone, server, tablet)
    show("  after the sync", phone, server, tablet)

    for copy in (phone, server, tablet):  # repair 2: a rule on every copy
        copy.limit = 60
        copy.clean(now)
    phone.save(now + 1, "milk, bread")
    sync(now + 1, phone, server, tablet)
    show("day 4, a limit on every copy", phone, server, tablet)
    tablet.ahead = 5 * YEAR  # and if it happens again?
    tablet.save(5 * DAY, "toys, toys")
    sync(5 * DAY, phone, server, tablet)
    show("day 5, the tablet is ahead", phone, server, tablet)
```

```text
                               phone        server       tablet
day 3, the phone has saved     milk, bread  milk, toys   milk, toys
  after the sync               milk, toys   milk, toys   milk, toys
stamps from the future: ['phone', 'server', 'tablet']
day 4, repaired on the server  milk, toys   milk, bread  milk, toys
  after the sync               milk, toys   milk, toys   milk, toys
day 4, a limit on every copy   milk, bread  milk, bread  milk, bread
day 5, the tablet is ahead     milk, bread  milk, bread  toys, toys
```

**How do you prove it?** Look at the stamps, and not at the texts. A stamp that is later than now can't be true, and here all three copies have it. In a real system, that is one question to the database: which rows have a time in the future, and which device wrote them?

**Why does the repair on the server not last?** The server gets a true stamp, and a true stamp is earlier than 2031. At the next sync, the tablet wins again. Under "the later one wins", a wrong stamp can only be beaten by a stamp that is even more wrong. So the repair has to reach *every* copy, and it has to be a rule and not a single correction.

**What the rule doesn't do.** On day 5, the tablet stands alone with "toys, toys". Nobody takes it, which is good. But the tablet also takes nothing from the others, as long as it holds its own stamp from the future. So a device should compare its clock with the server's at every sync, and refuse to *save* while the two are far apart.

**And for good?** The cause is that a device's clock decides. Go over to version numbers, as in Build 5. For a list that exists already, you do it once: the server keeps what it has as version 1, forgets the stamps, and from then on, every save says which version it is based on.

</details>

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

versions in place of clocks:
    client sends (value, seen)      seen = the last version it was given
    server: version = max(seen, my version) + 1
            store (value, version), and send version back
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


def save(via: Server, value: str, seen: int) -> int:
    """No clock. The client says which version it has seen, and gets the new one."""
    via.value, via.stamp = value, max(seen, via.stamp) + 1
    return via.stamp


def compare_notes(a: Server, b: Server) -> None:
    """Later the two servers talk, and both keep the higher version."""
    newer = max(a, b, key=lambda server: server.stamp)
    for server in (a, b):
        server.value, server.stamp = newer.value, newer.stamp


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

    a = Server("A", skew_ms=+120)
    b = Server("B", skew_ms=-90)
    seen = save(a, "alice@old.example", seen=0)  # the browser keeps the number
    seen = save(b, "alice@new.example", seen)  # and sends it with the next save
    compare_notes(a, b)
    print(f"with version numbers: {a.value!r}, version {a.stamp}")
```

</div>
</div>

Output:

```text
true time 1000: write 'alice@old.example' via A, stamped 1120
true time 1100: write 'alice@new.example' via B, stamped 1010
stored: 'alice@old.example'  (the newer write was dropped)
NTP estimates the offset as 245.0 ms; the truth is 250
with version numbers: 'alice@new.example', version 2
```

The NTP estimate is 5 ms off, which is half of the 10 ms difference between the two directions. With version numbers the newer address survives, although the clocks have not changed.

## At work: which clock for what

| You want to | Use | Never |
| --- | --- | --- |
| measure how long something took | `time.monotonic()`, or `time.perf_counter()` for very short times | the difference of two `time.time()` |
| wait, or expire something after 30 seconds | a duration, on the monotonic clock of the machine that waits | "expires at 12:00:30", compared with another machine's clock |
| let one machine write an end, and another one judge it: a login, a voucher, a link that is good for a day | one clock for both, for example the database's: it writes `now() + 1 day`, and later it is asked `WHERE valid_until > now()` | a monotonic value. It counts from the start of one computer, and means nothing on another one, or after a restart |
| show a person when something happened | the time of day, stored in UTC: `datetime.now(timezone.utc)` | local time without a time zone. In autumn, 2:30 in the morning happens twice |
| decide which of two changes is newer | a version number, or a number that one database gives out | a timestamp |
| measure something that begins on one machine and ends on another: a lap, a request that passes two services | one clock for both ends, if you can. If not, the two errors add up: with clocks that are right to within 20 ms each, the result is right to within 40 ms | a ranking that is finer than both errors together |

One thing softens the last row. An error that stays the same is in *every* measurement, so it cancels when you compare two of them. If the clock at the finish line is 15 ms ahead all afternoon, every lap looks 15 ms too long, and the fastest one is still the fastest. That holds only as long as no clock is set in between, and that happens every few minutes without anybody telling you. So for a ranking, use the first way: both ends on one machine, on its monotonic clock.

### A deadline, and many clocks

Answers to an exam are accepted until 12:00:00. Forty servers take them, and each clock is right to within 50 ms. Two students press the button in the same moment, and one of them is turned away. Can that be? Yes. One server is 50 ms ahead and says "too late", and another one is 50 ms behind and says "in time". Write down what you really know:

| The answer arrives, by the true time | The servers say |
| --- | --- |
| before 11:59:59.950 | all of them: in time |
| in the 100 ms between | it depends on which server you reach |
| after 12:00:00.050 | all of them: too late |

So you can't promise "until 12:00:00". You can promise "certainly until 11:59:59.950", and you have to decide who gets the doubt. There are two honest ways.

- **Be generous by the size of the error.** Every server accepts until its own clock shows 12:00:00.050. Then nobody who was in time is turned away. The price: some who were up to 100 ms late get in, and two students in the same moment can still be judged differently, only later.
- **Let one clock judge.** All answers get their time in one place, for example from the database that stores them: `now()` in the same statement that writes the row. Then everybody is measured alike, even if that clock is a little wrong. The price: everything passes through one place, and it must not fail at noon.

Better clocks make the doubtful time smaller, and never zero. And none of this covers the way from the student to you. The clock judges when the answer *arrives*. Say that in the rules of the exam, before the first complaint.

Code that depends on time is hard to test, unless you can hand it a clock. So let the clock be a parameter. Then a test can turn the hands:

```python
import time
from collections.abc import Callable


class FakeClock:
    """A clock for tests. It shows what you tell it to show."""

    def __init__(self, now: float) -> None:
        self.now = now

    def __call__(self) -> float:
        return self.now


class Login:
    """Good for 30 minutes."""

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self.clock, self.started = clock, clock()

    def minutes_left(self) -> float:
        return 30 - (self.clock() - self.started) / 60


if __name__ == "__main__":
    time_of_day, monotonic = FakeClock(50_000), FakeClock(700)
    logins = {"time of day": Login(time_of_day), "monotonic": Login(monotonic)}
    for clock in (time_of_day, monotonic):
        clock.now += 20 * 60  # twenty minutes pass
    time_of_day.now -= 60 * 60  # and somebody corrects the time of day by an hour
    for name, login in logins.items():
        print(f"{name:12} {login.minutes_left():.0f} minutes left")
    print("the real clock:", Login().minutes_left() > 29.9)
```

```text
time of day  70 minutes left
monotonic    10 minutes left
the real clock: True
```

After twenty minutes, the login on the time of day is good for longer than when it was new. In a program that is running you would never see why. In the test it takes one line to set the clock back.

### Is a clock wrong? How to look

Clocks go wrong without an error message, so you have to ask. On a Linux server, `timedatectl` says whether the clock is synchronized at all. `chronyc tracking` says by how much it is off at this moment. (That works if the server uses the program chrony, as many do.) Let your monitoring ask this of every server, and tell a person when one of them is off by more than you can bear.

What about yesterday? Then look for effects that come before their causes. If replies from server B are stored up to three seconds *before* the questions from server A, the two clocks were at least three seconds apart. No reply travels backwards, so this is a proof, and not a guess. One such pair is enough.

## Where it shows up

- **Cassandra** resolves conflicting writes by timestamp, cell by cell. Its documentation tells operators to keep clocks tightly synchronized for exactly this reason.
- **Leap seconds.** On 1 January 2017 a leap second made time appear to go backwards inside Cloudflare's DNS software, which computed a negative duration and crashed on some machines.
- **Leases and certificates.** Anything that expires "at time T" trusts that both sides agree on when T is.
- **Cloud time services.** By 2026 the large clouds offer clock sync in the microsecond range using hardware timestamping, and expose the error bound to applications. The error is smaller. It is still not zero.

## The paper

{% include paper.html id="mills-1991" %}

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

<details class="check">
<summary>A clock drifts by up to 200 parts per million and is corrected every 30 seconds. How far wrong can it be just before a correction? What if synchronization silently stops for a day?</summary>
<p>200 millionths of 30 seconds is 6 ms. After a day without correction, 200 millionths of 86,400 seconds is about 17 seconds. The first is the sort of bound a database can be designed around. The second quietly breaks any rule that compares timestamps across machines.</p>
</details>

<details class="check">
<summary>A cache stores each entry with "expires at 12:00:30" and one server's time-of-day clock is 40 seconds fast. What does that server do with fresh entries, and how should expiry have been written?</summary>
<p>Even an entry that was written this very moment looks as if it had expired 10 seconds ago. The server discards every entry, so its cache is useless. Expiry should be a duration, "30 seconds from when I received this", measured on the receiving machine's monotonic clock, which is unaffected by skew between machines.</p>
</details>
