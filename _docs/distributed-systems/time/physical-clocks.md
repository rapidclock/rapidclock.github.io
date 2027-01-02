---
title: Why You Cannot Trust the Clock
description: Computer clocks drift, jump and disagree. See how far apart they get, how NTP pulls them back, and how ordering events by timestamp silently loses data.
kind: concept
level: Beginner
time: 50 min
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

Two servers, one with a clock that runs too fast and one with a clock that runs too slow. The lines show how far each of them is off, and the dashed line between them is a clock that is always right. The drift is about a thousand times larger than a real one, so that you can see it within seconds.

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
print(f"stored: {a.value!r}")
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

Here the request takes 20 ms and the reply 30 ms. The estimate is off by 5 ms, which is half the difference between the two delays. No amount of arithmetic can remove that error, because the client has no way to measure each direction on its own. But it knows how bad it can be. The whole round trip took 50 ms. At worst, all of it went into one direction, and then the estimate is off by half the round trip, 25 ms. That half, and a little more for the drift since the last question, is what stands behind a sentence such as "this clock is right to within 30 ms".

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
    print(f"stored: {a.value!r}")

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
stored: 'alice@old.example'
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
| show a person when something happened | the time of day, stored in UTC: `datetime.now(timezone.utc)` | local time without a time zone. In autumn, one hour of the night happens twice |
| decide which of two changes is newer | a version number, or a number that one database gives out | a timestamp |
| find what you have not handled yet: an export, a search index, a report | a mark on each row, set when it is handled | "everything newer than my last run". [A row can get its stamp before your cut and become visible after it](#is-a-time-my-cut-between-done-and-not-done-yet) |
| measure something that begins on one machine and ends on another: a lap, a request that passes two services | one clock for both ends, if you can. If not, the two errors add up: with clocks that are right to within 20 ms each, the result is right to within 40 ms | a ranking by differences that are smaller than both errors together |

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

Clocks go wrong without an error message, so you have to ask. On a Linux server, `timedatectl` says whether the clock is synchronized at all. `chronyc tracking` says how far off the clock believes it is at this moment ("System time"). (That works if the server uses the program chrony, as many do.) The error from unequal paths is not in this number, because nobody can see it. For the worst case, add half of "Root delay", which is the round trip, and all of "Root dispersion", which collects the other doubts. Let your monitoring ask this of every server, and tell a person when the sum is more than you can bear.

What about yesterday? Then look for effects that come before their causes. If replies from server B are stored up to three seconds *before* the questions from server A, the two clocks were at least three seconds apart. No reply travels backwards, so this is a proof, and not a guess. One such pair is enough.

## Pitfalls at work

The steps above show what a clock can and can't say. This section is about the code that asks it all the same. Each heading is a question that somebody with experience asks when they see a timestamp in a program. Ask it of your own program first. Then read what it finds.

### Is a time my cut between "done" and "not done yet"?

**It shows itself like this.** Every ten seconds a job sends the new orders to the warehouse: "all orders that are newer than my last run". For two years nobody complains. Then a customer does, and somebody counts: about one order in 450 was never sent to the warehouse. There is no error in any log.

No clock is wrong here, and there is only one machine. The mistake is to believe that a row with the stamp 12:00:00 can be *seen* at 12:00:00. The stamp is written when the order's transaction begins. Other programs see the row when the transaction commits, a little later. If the job runs in between, it misses the row, and the next run doesn't look so far back.

```python
# This one stands alone.
import random


def orders(seconds: int, dice: random.Random) -> list[tuple[float, float]]:
    """(stamp, visible) for each order, 50 a second.

    The stamp is taken when the order's transaction begins. Other
    programs can see the row only when the transaction has committed.
    """
    rows = []
    for n in range(seconds * 50):
        stamp = n / 50
        takes = dice.uniform(0.001, 0.02)  # most commit within 20 ms
        if dice.random() < 0.01:
            takes = dice.uniform(0.02, 0.5)  # one in a hundred is slow
        rows.append((stamp, stamp + takes))
    return rows


def export(rows: list[tuple[float, float]], seconds: int, cut: str) -> int:
    """Runs every ten seconds. Returns how many orders it never exports."""
    exported: set[int] = set()
    first = 0  # rows before this one are settled
    for now in range(10, seconds + 20, 10):
        n = first
        while n < len(rows) and rows[n][0] <= now:
            if rows[n][1] <= now:  # the export can see this row
                exported.add(n)
            n += 1
        if cut == "newer than my last run":
            first = n  # everything stamped up to now counts as done
        else:  # "not marked yet": begin again at the oldest unmarked row
            while first < len(rows) and first in exported:
                first += 1
    return len(rows) - len(exported)


if __name__ == "__main__":
    rows = orders(3600, random.Random(3))
    for cut in ("newer than my last run", "not marked yet"):
        lost = export(rows, 3600, cut)
        print(f"{cut:23} {lost:4} of {len(rows):,} orders never exported")
```

```text
newer than my last run   406 of 180,000 orders never exported
not marked yet             0 of 180,000 orders never exported
```

**What to do.** Don't cut by time. Ask for what you have not handled, and make "handled" a fact that is stored with each row.

- **A mark on each row.** The job takes the rows with `sent = 0`, sends them, and sets the mark. A row that becomes visible late has no mark, so the next run takes it. If the job dies between sending and marking, it sends that row again, so the warehouse needs the key of [the page about retries](/distributed-systems/foundations/retries-and-idempotency/).
- **Or look back and compare.** If you can't change the table, let each run ask for the last ten minutes again, and skip what the other side has already. Then compare the two sides every night: `SELECT number FROM orders EXCEPT SELECT number FROM sent_to_warehouse` lists what is in the first set and missing in the second. It must be empty.

A number that the database gives out, such as 1, 2, 3, has the same flaw as a time. Order 1001 can become visible after 1002. So "everything above the highest number that I have seen" loses rows too.

**The question:** wherever a program says "since", "newer than" or "after my last run", ask: "can something get a stamp from before my cut and become visible after it?"

### Whose clock wrote this time, and may it lie?

**It shows itself like this.** A quiz app gives the prize to whoever answers first. Each phone sends its answer with the time that it took. The same three players win every evening, with thinking times of a tenth of a second.

A time from a machine that you don't control is a claim, and here the one who makes the claim gains by it. The table above said "one clock for both ends, if you can". The server can't hold the phone's clock. But it has two readings of its own that no player can touch: when it sent the question, and when the answer arrived. The player's thinking time must fit between them.

```python
# This one stands alone.
ROUND_TRIP = 0.2  # the longest way there and back that we have measured


def by_claim(players: dict) -> str:
    return min(players, key=lambda name: players[name]["claims"])


def window(sent: float, got: float) -> tuple[float, float]:
    """The thinking time that the server's own two readings allow."""
    return max(0.0, got - sent - ROUND_TRIP), got - sent


def by_window(players: dict) -> str:
    spans = {n: window(p["sent"], p["got"]) for n, p in players.items()}
    for name, (least, most) in spans.items():
        others = [s for other, s in spans.items() if other != name]
        if all(most < other_least for other_least, _ in others):
            return name
    return "too close to call"


if __name__ == "__main__":
    # sent, got: the server's clock. claims: seconds, says the phone.
    quiz = {
        "ann": {"sent": 100.0, "got": 101.58, "claims": 1.5},
        "ben": {"sent": 100.0, "got": 103.08, "claims": 0.1},
    }
    print("by what the phones say:    ", by_claim(quiz))
    for name, p in quiz.items():
        least, most = window(p["sent"], p["got"])
        print(f"   {name} thought for {least:.2f} to {most:.2f} s")
    print("by the server's two clocks:", by_window(quiz))
    quiz["ben"]["got"] = 101.70
    print("and with ben's answer at 101.70:", by_window(quiz))
```

```text
by what the phones say:     ben
   ann thought for 1.38 to 1.58 s
   ben thought for 2.88 to 3.08 s
by the server's two clocks: ann
and with ben's answer at 101.70: too close to call
```

Ben's phone says a tenth of a second. The server knows that 3.08 seconds passed between its question and his answer, and that the way there and back never takes more than 0.2. So he thought for at least 2.88 seconds, whatever his phone says. Ann's window ends before his begins, so she was faster, and that is proven.

The last line is the honest part. When Ben's answer arrives at 101.70, the two windows overlap, and no method can say who was first. The server can only rank differences that are larger than its doubt. Decide before the first evening what happens then: both win, or nobody does.

**What to do.** Use a foreign clock for display, never for a decision. Where you must decide, enclose the claim between two readings of a clock that you own, and call it a tie when the windows overlap.

**The question:** "who gains if this number is wrong, and can they set the clock that writes it?"

### A clock was wrong for an hour. Which writes do I look at?

**It shows itself like this.** Three servers take price changes, and the later stamp wins. Monitoring shows that server C's clock was three seconds behind from ten to eleven. It is repaired now. The team lead asks: "Is anything wrong in the database, and if so, what?"

Most people stop at "repair the clock". The first look of [Carrying It Through](/distributed-systems/foundations/carrying-it-through/) asks for more: what is already wrong, and how do I find all of it? Here that can be worked out. A change is in danger only if it came through the slow server, *after* a change to the same article through another server, and by less than three seconds. Then its stamp was the smaller one, and the newer price lost.

```python
# This one stands alone.
import random

SLOW, BEHIND = "server C", 3.0  # C's clock was 3 seconds behind


def an_hour(dice: random.Random) -> list[dict]:
    """Price changes: when they really happened, where, and their stamp."""
    log: list[dict] = []

    def change(article: int, at: float) -> None:
        server = dice.choice(["server A", "server B", "server C"])
        stamp = at - BEHIND if server == SLOW else at
        log.append({"n": len(log), "article": article, "at": at,
                    "server": server, "stamp": stamp})

    for _ in range(2000):
        article, at = dice.randrange(800), dice.uniform(0, 3600)
        change(article, at)
        if dice.random() < 0.3:  # somebody corrects a typo a moment later
            change(article, at + dice.uniform(0.5, 8))
    return log


def kept(log: list[dict], order: str) -> dict[int, int]:
    """For each article, the change that wins if `order` decides."""
    winner: dict[int, dict] = {}
    for change in log:
        best = winner.get(change["article"])
        if best is None or change[order] > best[order]:
            winner[change["article"]] = change
    return {article: change["n"] for article, change in winner.items()}


def suspects(log: list[dict], database: dict[int, int]) -> list[int]:
    """Uses only what you have at work: the logs and the stored rows."""
    stored = {change["n"]: change for change in log}
    found = []
    for change in log:
        now = stored[database[change["article"]]]
        if (change["server"] == SLOW and now["server"] != SLOW
                and 0 < now["stamp"] - change["stamp"] < BEHIND):
            found.append(change["article"])
    return found


if __name__ == "__main__":
    log = an_hour(random.Random(5))
    database, truth = kept(log, "stamp"), kept(log, "at")
    wrong = [a for a in database if database[a] != truth[a]]
    look_at = suspects(log, database)
    print(f"{len(log):,} changes to {len(database)} articles in the hour")
    print(f"{len(wrong)} articles hold an old price")
    print(f"{len(set(look_at))} suspects by the rule")
    print("every wrong one is a suspect:", set(wrong) <= set(look_at))
```

```text
2,599 changes to 735 articles in the hour
21 articles hold an old price
21 suspects by the rule
every wrong one is a suspect: True
```

The function `suspects` uses only what is there after the hour: the servers' logs of what they were asked to write, and the rows in the database. It never looks at `at`, the true time, which nobody has. Its rule: a change through C, an article whose stored price came through another server, and two stamps less than three seconds apart.

Now the second half. **Where is the price that was lost?** It is not in the database, which kept the other one. It stands in one place only: server C's log of requests. If that log is deleted after a day, the lost prices are gone, and all you can do is tell people which articles to check.

**What to do.** When a clock was wrong, write down three numbers: which machine, from when to when, and by how much. Then list the changes from that machine and that time whose stamp lies within the error of a stored change from elsewhere. Repair each one from the log of the machine that took it. And for the future, do what [Step 5](#step-5-three-ways-out) said, and let a version decide, not a clock.

**The question:** "which pairs of writes were closer together than the clocks were apart?" Those are all the suspects, and the list is usually short.

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**Has this moment happened, or is it planned?** A laundry pays its night shift from 22:00 to 06:00. Twice a year the pay is wrong by an hour. A job that orders linen at 02:30 orders twice on one night of the year, and not at all on another.

```python
# This one stands alone.
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

BERLIN = ZoneInfo("Europe/Berlin")


def shift(evening: str, morning: str) -> str:
    begin = datetime.fromisoformat(evening)
    end = datetime.fromisoformat(morning)
    on_the_wall = end - begin
    begin_utc = begin.replace(tzinfo=BERLIN).astimezone(timezone.utc)
    end_utc = end.replace(tzinfo=BERLIN).astimezone(timezone.utc)
    return f"the wall says {on_the_wall}, worked were {end_utc - begin_utc}"


if __name__ == "__main__":
    print("a night in June: ", shift("2026-06-13 22:00", "2026-06-14 06:00"))
    print("clocks go back:  ", shift("2026-10-24 22:00", "2026-10-25 06:00"))
    print("clocks go ahead: ", shift("2027-03-27 22:00", "2027-03-28 06:00"))
    for day in ("2026-12-01", "2027-06-01"):
        six = datetime.fromisoformat(day + " 06:00").replace(tzinfo=BERLIN)
        print(f"06:00 on {day} is {six.astimezone(timezone.utc):%H:%M} UTC")
```

```text
a night in June:  the wall says 8:00:00, worked were 8:00:00
clocks go back:   the wall says 8:00:00, worked were 9:00:00
clocks go ahead:  the wall says 8:00:00, worked were 7:00:00
06:00 on 2026-12-01 is 05:00 UTC
06:00 on 2027-06-01 is 04:00 UTC
```

The time on the wall jumps twice a year. In autumn one hour comes twice, so a job set for 02:30 can run twice, and "02:10 to 02:40" can be 30 minutes or 90, and nobody can tell which. In spring one hour doesn't exist, so the job may not run at all. (It depends on the program that starts the job. The `cron` of Debian and Red Hat takes care of both nights. Others don't, so read what yours promises.) UTC knows no summer and no winter. It is the same everywhere, and local time is UTC plus a distance that changes with the season.

That gives two rules, and the second one is the one that people get wrong after they have learned the first. **A moment that has happened** is stored in UTC (or as local time together with its distance from UTC). Do the sums in it, and turn it into the time on the wall only to show it. **A plan** means the clock on the wall: "the shift begins at 06:00". The last two lines of the output show why it must not be turned into UTC when it is written down. The same 06:00 is 05:00 UTC in winter and 04:00 in summer, so one fixed UTC time would be an hour wrong for half of the year. Store a plan as local time and place, and compute the moment when its day comes. Put a nightly job outside of the hours that jump, and let its work carry the day that it is for, so that a second run for the same day does nothing.

Old entries can be repaired where only one reading is possible: 22:00 and 06:00 exist once in each night, so those shifts can be computed again. A local time between 02:00 and 03:00 on the autumn night can't.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A search index is kept up to date by a job that runs every minute and asks the database for all articles with <code>changed_at</code> later than the start of its last run. Now and then an article is found under its old name for weeks, until somebody edits it again.</summary>

*Is a time my cut?* It is. A change that began before the job's cut and committed after it is skipped for ever. It gets worse when a long import holds its transaction open for minutes: everything in it has old stamps. Give each article a mark "must be indexed", set it in the same transaction as the change, and let the job take the marked ones and clear the mark. Until that is built, let every run look ten minutes further back than its last start. Indexing an article twice does no harm.

</details>

<details class="check" markdown="1">
<summary>A homework site closes at midnight. The app sends each answer with the time on the phone, so that a slow network is not held against anybody. In the week before the holidays, a third of all answers carry the time 23:59.</summary>

*Whose clock wrote this time, and may it lie?* The phone's, and its owner can set it. The server's own clock is the only one that can judge, and it sees when the answer *arrives*. If a slow network should be forgiven, forgive everybody by the same fixed amount, such as two minutes, and say so in the rules. The server can also note when it handed out the sheet. An answer can't have been written before that.

</details>

<details class="check" markdown="1">
<summary>A machine comes back from a repair with its clock a whole day ahead. It runs for twenty minutes before somebody notices and sets the clock right. The system keeps, for each customer record, the change with the latest stamp. The next morning a customer says that their new address "doesn't stick".</summary>

*Which writes do I look at?* Every record that this machine wrote in those twenty minutes carries a stamp from tomorrow. Until that moment has really come, every other change to such a record has a smaller stamp and is thrown away. Today the suspects are easy to find, with one question to the database: the records whose stamp is later than now. Set those stamps back to now, as exercise 5 of this page does. Then look in the servers' logs for the changes that were refused since yesterday, because the database has kept nothing of them. And for the future, never believe a stamp from the future: take the earlier one of the writer's time and your own.

</details>

## Where it shows up

- **Cassandra** resolves conflicting writes by timestamp, cell by cell. Its documentation tells operators to keep clocks tightly synchronized for exactly this reason.
- **Leap seconds.** On 1 January 2017 a leap second made time appear to go backwards inside Cloudflare's DNS software. It computed a negative duration, and on a small number of machines some lookups failed until the program was repaired.
- **Leases and certificates.** Anything that expires "at time T" trusts that both sides agree on when T is.
- **Cloud time services.** In 2026, Amazon gives many of its machines a clock that is usually right to within a tenth of a millisecond, and a program can ask how large the error may be. Google aims at one millisecond, on its newer machines. The error is smaller. It is still not zero.

## The paper

{% include paper.html id="mills-1991" %}

## Limits

- **No sync is perfect.** NTP's accuracy depends on the network being symmetric, and it usually is not quite.
- **A clock can be badly wrong and look fine.** A machine with a dead NTP daemon keeps answering "what time is it?" confidently.
- **Virtual machines pause.** A paused VM resumes with a clock that jumps forward, or worse, one that has not yet noticed.
- **The monotonic clock can sleep.** On Linux, `time.monotonic()` doesn't count the time in which the machine was suspended, such as a night with the lid of the laptop closed. A login that is "good for 30 minutes" on this clock is still good the next morning. Where that hurts, ask `time.clock_gettime(time.CLOCK_BOOTTIME)`, which goes on counting, or let a server judge.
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
<summary>A cache keeps each entry for 30 seconds. At 12:00:00 a new one is stored, with "expires at 12:00:30". One server's time-of-day clock is 40 seconds fast. What does that server do with fresh entries, and how should expiry have been written?</summary>
<p>Even an entry that was written this very moment looks as if it had expired 10 seconds ago. The server discards every entry, so its cache is useless. Expiry should be a duration, "30 seconds from when I received this", measured on the receiving machine's monotonic clock, which is unaffected by skew between machines.</p>
</details>
