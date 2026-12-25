---
title: MapReduce to Stream Processing
description: How to compute over more data than one machine can hold, on machines that fail mid-job. The MapReduce idea, what replaced it, and the three concepts stream processing adds, namely event time, windows and watermarks.
kind: concept
level: Intermediate
time: 80 min
as_of: 2026-12
prereqs:
  - /distributed-systems/scaling/the-log/
next:
  - /distributed-systems/transactions/isolation/
  - /distributed-systems/frontier/object-storage/
papers:
  - dean-2004
  - ghemawat-2003
  - akidau-2015
  - chandy-1985
---

## The problem

You have ten terabytes of web server logs and want the number of views per page. On one machine that takes days. You have a thousand machines. But on a thousand cheap machines running for an hour, several will fail before the job ends.

You would like to write the counting logic and nothing else. Splitting the input, moving data between machines, noticing failures and redoing lost work should be someone else's problem.

## Building the idea

### Step 1: Storage that expects failure

First the data needs a home. The Google File System cut huge files into 64 MB chunks, stored each chunk on three machines, and kept track of where everything was on a single master. Its starting assumption was new at the time: on thousands of commodity machines, **failure is the normal case**, so the system must detect and repair it continuously without human help.

### Step 2: Two functions

MapReduce asks you for two functions and does the rest.

- **map(record)** looks at one input record and emits zero or more `(key, value)` pairs. For page views: emit `(url, 1)`.
- **reduce(key, values)** receives one key with all the values emitted for it and produces a result. For page views: add them up.

Between the two, the framework performs the **shuffle**: it groups all pairs by key, across all machines, so that each reducer sees every value for its keys. How do a thousand mappers know, without asking anybody, which reducer collects the key `/home`? By the same trick as in [partitioning](/distributed-systems/scaling/partitioning/): `hash(key) % number of reducers`. Everybody computes the same number.

```text
part 1 -> map -> (a,1) (b,1) \
part 2 -> map -> (a,1) (c,1)  > shuffle > a: 1,1,1 -> reduce -> a: 3
part 3 -> map -> (a,1) (b,1) /            b: 1,1   -> reduce -> b: 2
                                          c: 1     -> reduce -> c: 1
```

The shuffle is the expensive part, because every pair travels over the network. For a sum, you can save most of that. Each mapper adds up its own pairs first, and sends `(a, 5000)` in place of five thousand times `(a, 1)`. This small step is called a **combiner**.

### Step 3: Fault tolerance by doing it again

A map task has no side effects. It reads a fixed input and produces an output. If the machine running it dies, the framework runs the same task on another machine and gets the same output. Nothing needs to be undone.

This is [idempotency](/distributed-systems/foundations/retries-and-idempotency/) used as a design principle. **Deterministic tasks with no side effects can always be retried.** The same trick handles slow machines: start a second copy of a straggling task and take whichever finishes first.

### Step 4: What came next

MapReduce wrote everything to disk between steps and could express only one map and one reduce. Apache Spark kept intermediate data in memory and let you chain many steps. For recovery it records how each dataset was derived, its **lineage**, and recomputes a lost piece from its inputs.

Today few people write MapReduce jobs. The ideas live on inside SQL engines that run queries across many machines.

### Step 5: Streams never end

A batch job has an input with an end. A **stream** does not: clicks, payments and sensor readings keep arriving. You cannot wait for all the data, so you compute over **windows**: views per page per minute.

That raises a question a batch job never faces: which minute does an event belong to?

### Step 6: Event time and processing time

- **Event time** is when the thing happened, stamped by the device.
- **Processing time** is when your system received it.

A phone in a tunnel records a click at 12:00:58 and delivers it at 12:03:10. If you count by processing time, the click is counted in the wrong minute, and your results change depending on network delays. Correct results use **event time**, which means events arrive **out of order** and **late**.

But you know from the page about [physical clocks](/distributed-systems/time/physical-clocks/) that the clocks of devices are wrong, sometimes by hours. Two things help.

- Let the device send *two* times: when it happened, and what its clock shows at the moment of sending. Your server knows what time it really is when the message arrives. The difference tells you how wrong the device is, and you correct the first time by the same amount.
- Refuse events from the future. You will see in a moment why a single one of them can do great harm.

### Step 7: Watermarks

If events can be late, when is the 12:00 window finished? You can never be certain. A **watermark** is the system's running estimate: "I believe I have now seen every event up to time T". The usual rule is simple:

```text
watermark = newest event time seen so far  -  a fixed delay
```

When the watermark passes the end of a window, the window is closed and its result is given out. With a delay of 30 seconds, the 12:00 window closes when the first event from 12:01:30 or later comes in.

**How long should the delay be?** Do not guess. Take a day of real events and look at how late they were. If 90 of 100 are there within a minute and 99 of 100 within ten minutes, you know what each choice costs. Set the watermark far behind, and results are complete and slow. Set it close, and they are fast and miss some.

**What about those that come later still?** Decide it beforehand: throw them away and count how many, or give out a correction.

Three traps wait here, and all of them have cost people their nights.

- **One event from the future closes everything.** A device with a wrong clock sends an event from next week. The newest event time jumps to next week, the watermark follows, all windows close, and every honest event after that is "too late".
- **Silence stops the clock.** The watermark moves only when events come in. If no event comes, no window closes. So the alarm "no orders in the last minute!" never goes off, because it waits for an order that tells it that the minute is over. Therefore let the watermark follow the real clock when nothing has come for a while.
- **One source is silent, and the others go on.** Three antennas send, and one of them has no connection for half an hour. The other two push the newest event time on, the window closes, and a third of the events is missing. Nobody notices, because events do come in. So keep a newest time *for each source*, and let the watermark follow the *smallest* of them. And if a source stays away for too long, go on without it, but say so in the result. Exercise 5 shows the difference.

### Step 8: State that survives crashes

A stream job holds state, such as the running counts. If it crashes, the counts are gone. You know the cure for a single program from the page about [the log](/distributed-systems/scaling/the-log/): save the counts *together with the position in the input*. After a crash, load both and go on reading from there.

A large job has many parts on many machines. One reads, one filters, one counts. They all have state, and events are on their way between them. If each part saves its state whenever it likes, the pieces do not fit together: an event may be in the reader's "done" and not yet in the counter's sum.

You could stop everything, save, and go on. Apache Flink does something nicer, with an idea from a 1985 paper by Chandy and Lamport. It puts a **marker** into the stream, between two events.

```text
events:   e1  e2  e3  |marker 7|  e4  e5

reader:   sends the marker, saves its position: "after e3"
counter:  when the marker arrives, it has counted exactly e1 to e3.
          It saves its counts and passes the marker on
```

Each part saves its state at the moment when the marker comes by. These moments are different, but all the saved pieces describe the same point *in the stream*, namely after e3. Together they are a **consistent snapshot**, and nobody had to stop.

After a crash, all parts load snapshot 7, and the reader goes on with e4. Every event affects the state exactly once, even though some are processed twice.

## What people get wrong

- **"MapReduce is a fast way to process data."** On one machine it is slow. Its achievement is that the same two functions run unchanged on a thousand unreliable machines, with failure handled by someone else.
- **"Retrying a failed task is always safe."** Only if the task is deterministic and writes nowhere except its own output. A map function that sends an email or bumps an external counter does it again on every retry, and on every backup copy.
- **"Streaming is batch with smaller batches."** Batch has an end, so it can wait for all the data. A stream must decide when to stop waiting, and that decision, the watermark, has no counterpart in batch.
- **"Use the time the event arrived. It is nearly the same."** It is the same until a phone is offline or a queue backs up. Then processing time draws a picture of your network delays, and it changes every time you reprocess.
- **"A watermark guarantees the window is complete."** It is an estimate. Some event will arrive after its window closed, and the pipeline needs a stated policy for that: drop it, or emit a correction.
- **"Exactly-once means each event is processed once."** After a failure, events since the last snapshot are processed again. What is exactly-once is their effect on the *state*, because the state was rewound to match. Effects outside the system still need idempotency.

## Try it yourself

{% include viz.html type="stream-window" %}

Events appear on two axes: when they happened (horizontal) and when they arrived (vertical). Coloured bands mark one-minute windows. A vertical line is the watermark.

1. Press **Play**. Events fill their windows, and a window emits its count when the watermark crosses its right edge.
2. Find an event that arrives out of order but before the watermark. It is counted correctly.
3. Find the event that arrives after its window has closed. See what **Drop** and **Update result** do with it.
4. Move the slider **Delay of the watermark**. A longer delay means fewer missed events and later results.
5. Switch to **Processing time** and watch the same events land in the wrong windows.

## Build it by hand

You will build two small engines. The first is MapReduce without the cluster, but with a count of what would travel over the network. The second is a stream processor that groups events into time windows and uses a watermark to decide when a window is finished. At the end, one event from the future breaks it.

### Build 1: Map, shuffle, reduce

The user supplies two functions. The **mapper** turns one input record into any number of `(key, value)` pairs. The **reducer** turns one key and all of its values into a result. The engine does everything in between. A `defaultdict(list)` is a dictionary that makes an empty list for each new key by itself.

```python
import zlib
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable

Pair = tuple[str, int]


def map_reduce(
    parts: list[list[str]],
    mapper: Callable[[str], Iterable[Pair]],
    reducer: Callable[[str, list[int]], int],
    reducers: int = 2,
    combine: bool = False,
) -> dict[str, int]:
    """Each part is one machine's share of the input."""
    inbox = [defaultdict(list) for _ in range(reducers)]  # one per reducer
    sent = 0
    for part in parts:  # on a cluster, all parts run at the same time
        pairs = [pair for record in part for pair in mapper(record)]
        if combine:  # add up at home, before anything travels
            own = defaultdict(list)
            for key, value in pairs:
                own[key].append(value)
            pairs = [(key, reducer(key, values)) for key, values in own.items()]
        for key, value in pairs:  # the shuffle
            target = zlib.crc32(key.encode()) % reducers
            inbox[target][key].append(value)
            sent += 1
    print(f"  {sent} pairs travelled, to {reducers} reducers")
    return {k: reducer(k, values) for box in inbox for k, values in sorted(box.items())}
```

The mapper runs over every record of a part. If `combine` is set, the same machine applies the reducer to its own pairs at once. Then comes the shuffle: the hash of the key picks the reducer. The last line calls the reducer once per key.

Neither user function knows about machines, files or failures. Because each depends only on its input, the engine may run any piece again on another machine if one dies, and the answer is the same.

### Build 2: Count page views

Five machines have 1,000 lines each.

```python
parts = [["GET /home"] * 600 + ["GET /cart"] * 400 for _ in range(5)]
for combine in (False, True):
    print("page views, adding up at home first:", combine)
    views = map_reduce(
        parts,
        mapper=lambda line: [(line.split()[1], 1)],
        reducer=lambda key, values: sum(values),
        combine=combine,
    )
    print(" ", views)
```

The mapper pulls the path out of a log line and emits it with a 1. The reducer adds the ones up. Nearly every MapReduce job is this shape with different functions.

The result is the same both times. But without the combiner 5,000 pairs travel, and with it ten. This works because a sum of sums is the sum. It would not work for an average: the average of averages is not the average. (Send sum and count, and divide at the end.)

### Build 3: Windows over a stream

A stream has no end, so "count everything" never finishes. Count per **window** instead: a fixed slice of time, such as ten seconds. The important choice is which time. **Event time** is when something happened. **Processing time** is when the system heard about it. Events arrive late and out of order, so the two differ, and correct results need event time.

```python
class Windows:
    """Counts events per window of event time, and closes finished windows."""

    def __init__(self, size: int, delay: int) -> None:
        self.size, self.delay = size, delay
        self.counts: Counter[int] = Counter()  # start of a window -> events
        self.watermark = 0
```

`counts` holds the open windows, by the time at which they begin. `delay` says how far the watermark stays behind the newest event.

### Build 4: An event comes in

```python
    def event(self, t: int) -> None:
        start = t - t % self.size
        if start + self.size <= self.watermark:
            print(f"  event at {t:2}: too late, window {self.name(start)} is closed")
        else:
            self.counts[start] += 1
        self.watermark = max(self.watermark, t - self.delay)
        self.close()
```

`t - t % size` rounds an event's time down to the start of its window. If that window has ended before the watermark, the event has missed its chance. Otherwise it is counted, even if it arrived out of order. Then the event moves the watermark, and `max` keeps it from ever going back.

### Build 5: Close windows

```python
    def close(self) -> None:
        for start in sorted(self.counts):
            if start + self.size <= self.watermark:
                count = self.counts.pop(start)
                print(f"  watermark {self.watermark:2}: {self.name(start)} has {count} events")

    def name(self, start: int) -> str:
        return f"{start}-{start + self.size - 1}"
```

Every window whose end the watermark has passed is given out and removed from memory. Removing matters: without it, the state would grow for as long as the stream runs.

```python
print("events at 1, 4, 12, 9, 17, 8, 23, 27, in this order")
windows = Windows(size=10, delay=5)
for t in [1, 4, 12, 9, 17, 8, 23, 27]:
    windows.event(t)
print("  still open:", dict(windows.counts))
```

The events at times 9 and 8 both arrive after the event at 12. When 9 comes in, the watermark is at 7, so it is still counted. By the time 8 arrives, the event at 17 has moved the watermark to 12, the window has been given out, and 8 is too late.

### Build 6: One event from the future

Now a device with a wrong clock takes part. Third in the row is an event with the time 1000.

```python
print("the same with one event from the future")
windows = Windows(size=10, delay=5)
for t in [1, 4, 1000, 12, 9, 17, 8, 23, 27]:
    windows.event(t)
```

The watermark jumps to 995. Every window closes, and *six honest events* are thrown away, one after the other. In a real system it stays that way until the clock on the wall has reached the wrong time. So a stream needs a guard at the door: whatever lies further in the future than your clocks can be wrong is put aside.

### Check it

- Page views: `/cart` 2000 and `/home` 3000, with and without the combiner.
- Window 0-9 closes with 3 events (1, 4 and 9), and the event at 8 is reported as too late.
- Set `delay=10` and run again. The 8 is now counted, and every window closes later. That is the trade: completeness against delay.
- Break it on purpose: replace `t` with a counter of arrivals, which is processing time. Window 0-9 now holds all eight events. That says how fast they came in, and nothing about when they happened.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **A mapper that dies.** Count the pages of 5,000 lines in four parts, on several cores of your computer, with `concurrent.futures.ProcessPoolExecutor`. Let one of the parts fail the first time, and run only this one again. (Five runs for four parts, `/cart` 2,000, `/home` 3,000)
2. **A correction.** Do not throw late events away. Remember the results of closed windows for a while, and give out a correction when a late event comes. (Window 0-9 first has 3 events, then 4)
3. **Other windows.** First, windows that overlap: ten seconds long, and a new one begins every five. Second, *sessions*: a visit to a site ends when nothing happens for 11 minutes. Try clicks in the minutes 1, 4, 30, 33, 12, 20, 60, coming in in this order. How many visits are there after four clicks, and how many after six? (Two, then one)
4. **Crash and go on.** Save the state and the position in the input together, after every third event. Let the program die at every possible place, load the last save, and go on. Are the counts right? Is anything printed twice? (The counts are always right. In some cases a result is printed twice)
5. **One of three is silent.** Three antennas each pass on an alarm every two minutes. From minute 150 to minute 205, antenna C has no connection. Then it delivers all at once. Count per hour, with a delay of 5 minutes, first with `Windows`, and then with a watermark that follows the antenna that is furthest behind. (Of the 90 alarms in the third hour, 75 are counted, and then all 90)

<details class="check" markdown="1">
<summary>Hint for exercise 1: what is new here</summary>

`ProcessPoolExecutor` runs functions in other processes of your computer, one per core. `pool.submit(f, x)` starts `f(x)` and returns a *future* at once. `future.result()` waits for the answer, or raises the error that happened over there.

The function has to travel to the other process by name. So write it with `def` at the top level of the file. A `lambda` can't travel, and you get a `PicklingError`.

</details>

<details class="check" markdown="1">
<summary>Solution 1: a mapper that dies</summary>

```python
from collections import Counter
from concurrent.futures import ProcessPoolExecutor


def count_pages(part: list[str], unlucky: bool) -> Counter:
    if unlucky:
        raise OSError("this machine is gone")
    return Counter(line.split()[1] for line in part)


if __name__ == "__main__":
    lines = ["GET /home", "GET /cart", "GET /home", "GET /cart", "GET /home"]
    parts = [(lines * 1000)[i::4] for i in range(4)]
    total, tries, waiting = Counter(), [0] * 4, {}
    with ProcessPoolExecutor(max_workers=2) as pool:
        for i, part in enumerate(parts):
            waiting[i] = pool.submit(count_pages, part, i == 2)
        while waiting:
            i, future = waiting.popitem()
            tries[i] += 1
            try:
                total += future.result()
            except OSError as problem:
                print(f"part {i}: {problem}. Once more")
                waiting[i] = pool.submit(count_pages, parts[i], False)
    print("tries for each part:", tries)
    print("page views:", dict(sorted(total.items())))
```

```text
part 2: this machine is gone. Once more
tries for each part: [1, 1, 2, 1]
page views: {'/cart': 2000, '/home': 3000}
```

The failed part is simply computed again, and only this part. That is allowed because `count_pages` changes nothing outside of itself. If it wrote its counts into a database as it went along, the second try would count some lines twice.

</details>

<details class="check" markdown="1">
<summary>Solution 2: a correction in place of a loss</summary>

```python
# Goes below the program from "In code".
class Correcting(Windows):
    def __init__(self, size: int, delay: int, keep: int) -> None:
        super().__init__(size, delay)
        self.keep, self.closed = keep, {}  # start of a window -> its result

    def event(self, t: int) -> None:
        start = t - t % self.size
        if start in self.closed:
            self.closed[start] += 1
            count = self.closed[start]
            print(f"  correction: {self.name(start)} has {count} events")
        else:
            before = dict(self.counts)
            super().event(t)
            for s in before.keys() - self.counts.keys():
                self.closed[s] = before[s]
        for s in [s for s in self.closed if s + self.keep <= self.watermark]:
            del self.closed[s]  # we can't remember everything for ever


if __name__ == "__main__":
    windows = Correcting(size=10, delay=5, keep=60)
    for t in [1, 4, 12, 9, 17, 8, 23, 27]:
        windows.event(t)
```

```text
  watermark 12: 0-9 has 3 events
  correction: 0-9 has 4 events
  watermark 22: 10-19 has 2 events
```

Whoever receives the results must be able to deal with a second one for the same window. If they store it under the window's name, the correction simply replaces the first result. (Flink calls the time for which a closed window still takes corrections the *allowed lateness*.)

</details>

<details class="check" markdown="1">
<summary>Solution 3: overlapping windows, and visits</summary>

```python
# Goes below the program from "In code".
def sliding(events: list[int], size: int, every: int) -> dict[int, int]:
    """An event belongs to several windows. Returns start -> events."""
    counts = Counter()
    for t in events:
        start = t - t % every  # the last window that contains t
        while start > t - size:
            counts[start] += 1
            start -= every
    return dict(sorted(counts.items()))


def sessions(events: list[int], gap: int) -> list[tuple[int, int, int]]:
    """A visit ends when nothing happens for `gap`. (first, last, events)"""
    open_ones: list[tuple[int, int, int]] = []
    for t in events:
        first, last, count, others = t, t, 1, []
        for s in open_ones:
            if s[0] - gap < t < s[1] + gap:  # t touches this visit
                first, last = min(first, s[0]), max(last, s[1])
                count += s[2]
            else:
                others.append(s)
        open_ones = [*others, (first, last, count)]
    return sorted(open_ones)


if __name__ == "__main__":
    print("sliding:", sliding([1, 4, 12, 9, 17, 8, 23, 27], size=10, every=5))
    clicks = [1, 4, 30, 33, 12, 20, 60]
    for i in range(4, 8):
        print(f"after {i} clicks:", sessions(clicks[:i], gap=11))
    in_order = sessions(sorted(clicks), gap=11)
    print("same as sorted first:", sessions(clicks, gap=11) == in_order)
```

```text
sliding: {-5: 2, 0: 4, 5: 3, 10: 2, 15: 2, 20: 2, 25: 1}
after 4 clicks: [(1, 4, 2), (30, 33, 2)]
after 5 clicks: [(1, 12, 3), (30, 33, 2)]
after 6 clicks: [(1, 33, 6)]
after 7 clicks: [(1, 33, 6), (60, 60, 1)]
same as sorted first: True
```

Follow the visits. After four clicks there are two of them. The clicks at 12 and 20 come late, and the second one lies between the two visits and *joins them into one*. That is what makes sessions hard: a late event can change the borders. Sorting the events first and comparing is a good check for every stream program.

</details>

<details class="check" markdown="1">
<summary>Solution 4: crash and go on</summary>

```python
# Goes below the program from "In code".
import contextlib
import copy
import io


def run(events: list[int], save_every: int, crash_at: int | None) -> tuple:
    """What was printed, and what is still open at the end."""
    windows, position, printed = Windows(10, 5), 0, io.StringIO()
    saved = (copy.deepcopy(windows), 0)  # state and position, together
    with contextlib.redirect_stdout(printed):
        while position < len(events):
            if position == crash_at:
                crash_at = None  # it dies only once
                windows, position = copy.deepcopy(saved[0]), saved[1]
                continue
            windows.event(events[position])
            position += 1
            if position % save_every == 0:
                saved = (copy.deepcopy(windows), position)
    lines = [line for line in printed.getvalue().splitlines() if "has" in line]
    return lines, dict(windows.counts)


if __name__ == "__main__":
    events = [1, 4, 12, 9, 17, 8, 23, 27, 31, 38, 44]
    for save_every in (1, 3):
        right = run(events, save_every, None)
        same_counts = same_output = 0
        for crash_at in range(1, 11):
            lines, counts = run(events, save_every, crash_at)
            same_counts += set(lines) == set(right[0]) and counts == right[1]
            same_output += lines == right[0]
        print(f"10 crashes, state saved after every {save_every}:")
        print(f"   counts right in {same_counts}, nothing twice in {same_output}")
```

```text
10 crashes, state saved after every 1:
   counts right in 10, nothing twice in 10
10 crashes, state saved after every 3:
   counts right in 10, nothing twice in 7
```

The counts are always right, because state and position are saved together. But if a window closed after the last save, its result is given out a second time. So "exactly once" is true for the state inside, and outside you still need a name for each result, so that the second one does no harm.

</details>

<details class="check" markdown="1">
<summary>Solution 5: one of three is silent</summary>

```python
# Goes below the program from "In code".
class ManySources(Windows):
    """The watermark follows the source that is furthest behind."""

    def __init__(self, size: int, delay: int, sources: str) -> None:
        super().__init__(size, delay)
        self.newest = dict.fromkeys(sources, 0)
        self.late = 0

    def event_from(self, source: str, t: int) -> None:
        self.newest[source] = max(self.newest[source], t)
        start = t - t % self.size
        if start + self.size <= self.watermark:
            self.late += 1
        else:
            self.counts[start] += 1
        self.watermark = max(self.watermark, self.behind() - self.delay)
        self.close()

    def behind(self) -> int:
        return min(self.newest.values())


class OneForAll(ManySources):
    def behind(self) -> int:
        return max(self.newest.values())  # what `Windows` does


def night() -> list[tuple[int, int, str]]:
    """(minute of arrival, minute of the alarm, antenna)"""
    alarms = []
    for t in range(0, 360, 2):
        for antenna in "ABC":
            silent = antenna == "C" and 150 <= t < 205
            alarms.append((205 if silent else t, t, antenna))
    return sorted(alarms)


if __name__ == "__main__":
    for kind in (OneForAll, ManySources):
        print(kind.__name__)
        windows = kind(size=60, delay=5, sources="ABC")
        for arrived, t, antenna in night():
            windows.event_from(antenna, t)
        print("  too late:", windows.late)
```

```text
OneForAll
  watermark 61: 0-59 has 90 events
  watermark 121: 60-119 has 90 events
  watermark 181: 120-179 has 75 events
  watermark 241: 180-239 has 90 events
  watermark 301: 240-299 has 90 events
  too late: 15
ManySources
  watermark 61: 0-59 has 90 events
  watermark 121: 60-119 has 90 events
  watermark 181: 120-179 has 90 events
  watermark 241: 180-239 has 90 events
  watermark 301: 240-299 has 90 events
  too late: 0
```

In each hour, 90 alarms are sent. With one watermark for all, 15 of them are missing in the third hour, and the report looks perfectly normal. With the smallest of three, the hour stays open until C has delivered, and all 90 are there.

Now the price. While C is silent, no window closes at all, not even for A and B. If C never comes back, neither does your report. So a real system adds a limit: whoever has been silent for longer than, say, an hour is left out, and the report says "without antenna C". (Flink calls such a source *idle*.) That is better than both: neither a wrong number that nobody notices, nor no number at all.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
map_reduce(parts, map, reduce):
    on every machine, for its part:
        pairs = all (key, value) from map(record)
        add up the pairs of the same key           (if that is allowed)
        send each pair to reducer hash(key) % R    the shuffle
    on every reducer, for each key: reduce(key, all its values)

windowed count, on each event(time):
    if time is in the future: put it aside
    window = the window containing time
    if window ends at or before the watermark: too late
    else: counts[window] += 1
    watermark = max(watermark, time - delay)
    give out and remove every window that ends at or before the watermark
    no event for a while: let the watermark follow the clock
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import zlib
from collections import Counter, defaultdict
from collections.abc import Callable, Iterable

Pair = tuple[str, int]


def map_reduce(
    parts: list[list[str]],
    mapper: Callable[[str], Iterable[Pair]],
    reducer: Callable[[str, list[int]], int],
    reducers: int = 2,
    combine: bool = False,
) -> dict[str, int]:
    """Each part is one machine's share of the input."""
    inbox = [defaultdict(list) for _ in range(reducers)]  # one per reducer
    sent = 0
    for part in parts:  # on a cluster, all parts run at the same time
        pairs = [pair for record in part for pair in mapper(record)]
        if combine:  # add up at home, before anything travels
            own = defaultdict(list)
            for key, value in pairs:
                own[key].append(value)
            pairs = [(key, reducer(key, values)) for key, values in own.items()]
        for key, value in pairs:  # the shuffle
            target = zlib.crc32(key.encode()) % reducers
            inbox[target][key].append(value)
            sent += 1
    print(f"  {sent} pairs travelled, to {reducers} reducers")
    return {k: reducer(k, values) for box in inbox for k, values in sorted(box.items())}


class Windows:
    """Counts events per window of event time, and closes finished windows."""

    def __init__(self, size: int, delay: int) -> None:
        self.size, self.delay = size, delay
        self.counts: Counter[int] = Counter()  # start of a window -> events
        self.watermark = 0

    def event(self, t: int) -> None:
        start = t - t % self.size
        if start + self.size <= self.watermark:
            print(f"  event at {t:2}: too late, window {self.name(start)} is closed")
        else:
            self.counts[start] += 1
        self.watermark = max(self.watermark, t - self.delay)
        self.close()

    def close(self) -> None:
        for start in sorted(self.counts):
            if start + self.size <= self.watermark:
                count = self.counts.pop(start)
                print(f"  watermark {self.watermark:2}: {self.name(start)} has {count} events")

    def name(self, start: int) -> str:
        return f"{start}-{start + self.size - 1}"


if __name__ == "__main__":
    parts = [["GET /home"] * 600 + ["GET /cart"] * 400 for _ in range(5)]
    for combine in (False, True):
        print("page views, adding up at home first:", combine)
        views = map_reduce(
            parts,
            mapper=lambda line: [(line.split()[1], 1)],
            reducer=lambda key, values: sum(values),
            combine=combine,
        )
        print(" ", views)

    print("events at 1, 4, 12, 9, 17, 8, 23, 27, in this order")
    windows = Windows(size=10, delay=5)
    for t in [1, 4, 12, 9, 17, 8, 23, 27]:
        windows.event(t)
    print("  still open:", dict(windows.counts))

    print("the same with one event from the future")
    windows = Windows(size=10, delay=5)
    for t in [1, 4, 1000, 12, 9, 17, 8, 23, 27]:
        windows.event(t)
```

</div>
</div>

Output:

```text
page views, adding up at home first: False
  5000 pairs travelled, to 2 reducers
  {'/home': 3000, '/cart': 2000}
page views, adding up at home first: True
  10 pairs travelled, to 2 reducers
  {'/home': 3000, '/cart': 2000}
events at 1, 4, 12, 9, 17, 8, 23, 27, in this order
  watermark 12: 0-9 has 3 events
  event at  8: too late, window 0-9 is closed
  watermark 22: 10-19 has 2 events
  still open: {20: 2}
the same with one event from the future
  watermark 995: 0-9 has 2 events
  event at 12: too late, window 10-19 is closed
  event at  9: too late, window 0-9 is closed
  event at 17: too late, window 10-19 is closed
  event at  8: too late, window 0-9 is closed
  event at 23: too late, window 20-29 is closed
  event at 27: too late, window 20-29 is closed
```

## At work: how long do you wait?

Before you think about watermarks at all, ask one question: **may the result still be corrected later?**

- *Yes.* A chart of orders per minute may change by one a few minutes later, and nobody minds. Then you need no watermark. Keep a table `per_minute` with one row for each minute, and let every event update its row, however late it comes: `INSERT INTO per_minute VALUES (:minute, 1) ON CONFLICT (minute) DO UPDATE SET orders = per_minute.orders + 1`. This line *adds*, so the same event must not come through twice. Save the place up to which you have read in the same transaction, as on the page about [the log](/distributed-systems/scaling/the-log/).
- *No.* The result starts something: an invoice, a payment, an alarm. That happens once, so somebody must decide that the minute is over.

Here is a case of the second kind. A shop gets about twenty orders a minute from phones. If there are fewer than eight in a minute, something is broken, and somebody gets a call. But phones are slow: half of the orders need more than twelve seconds to arrive, some need minutes. How long should the alarm wait before it judges a minute? Do not guess. Take a day of orders, try several delays, and count two things: how often it calls for nothing, and how quickly it notices when the shop is really down.

```python
import random

DAY = 24 * 3600
NOON = 12 * 3600
OUTAGE = range(NOON, NOON + 600)  # the shop is down for ten minutes


def orders() -> list[tuple[float, int]]:
    """One day of orders: (when it arrived, when it happened)."""
    rng, result = random.Random(1), []
    for _ in range(20 * 24 * 60):
        happened = rng.randrange(DAY)
        longest = rng.choices([3, 60, 600], [40, 50, 10])[0]
        if happened not in OUTAGE:
            result.append((happened + rng.uniform(0, longest), happened))
    return sorted(result)


def one_day(arrivals: list, delay: int, follow_the_clock: bool) -> tuple[int, int]:
    """False alarms, and seconds until the outage is noticed."""
    counts, minute, i = [0] * (24 * 60), 0, 0
    newest = last_arrival = false_alarms = noticed = 0
    for now in range(DAY):
        while i < len(arrivals) and arrivals[i][0] <= now:
            newest, last_arrival = max(newest, arrivals[i][1]), now
            counts[arrivals[i][1] // 60] += 1
            i += 1
        if follow_the_clock and now - last_arrival > 10:
            newest = max(newest, now - 10)
        while (minute + 1) * 60 <= newest - delay:  # this minute is over
            if counts[minute] < 8 and minute * 60 in OUTAGE:
                noticed = noticed or now - NOON  # keep the first time only
            elif counts[minute] < 8:
                false_alarms += 1
            minute += 1
    return false_alarms, noticed


if __name__ == "__main__":
    day = orders()
    late = sorted(arrived - happened for arrived, happened in day)
    for share in (50, 90, 99):
        seconds = late[len(late) * share // 100]
        print(f"{share} of 100 orders arrive within {seconds:.0f} s")
    print("delay   false alarms   noticed after   without the clock")
    for delay in (0, 15, 30, 60, 120):
        alarms, noticed = one_day(day, delay, True)
        _, only_events = one_day(day, delay, False)
        print(f"{delay:3} s {alarms:10} {noticed:15} s {only_events:16} s")
```

```text
50 of 100 orders arrive within 12 s
90 of 100 orders arrive within 59 s
99 of 100 orders arrive within 541 s
delay   false alarms   noticed after   without the clock
  0 s         40              75 s              614 s
 15 s         16              85 s              614 s
 30 s          5             100 s              614 s
 60 s          2             139 s              614 s
120 s          2             190 s              614 s
```

Go down the middle columns. Waiting costs time and saves false alarms. From 0 to 60 seconds you gain a lot. After that you only lose time, because the few very late ones do not change the picture any more. A minute is the right answer *for these phones*, and it took a day of data to find it.

Now look at the last column. Without the clock, the alarm goes off after about ten minutes, whatever the delay. That is when the shop was up again. During the outage no order came in, so nothing moved the watermark, and the alarm slept through exactly what it was made for.

**And do you need a stream engine?** For one database and a few hundred events a second, a small program that reads a [table of events](/distributed-systems/scaling/the-log/) and keeps its counts in another table will do. For yesterday's report, a query at two in the morning will do, late enough that nearly everything has arrived, and written so that it [can be started twice](#the-nightly-job-stopped-halfway-and-was-started-again-what-is-in-the-table-now). An engine such as Flink is worth it when the events come from many partitions, when the state no longer fits on one machine, or when several streams must be joined.

### Practice: when is it over?

{% include drill.html id="ds-stream-wait" %}

{% include drill.html id="ds-stream-silent" %}

## Pitfalls at work

The steps above run jobs on a thousand machines and windows over streams that never end. The batch job that you will meet first is smaller: a program that fills a table of yesterday's sales at two in the morning. This section is about its two bad days. Each heading is a question that somebody with experience asks of any job that runs by the clock. Ask it of your own first. Then read what it finds.

### The nightly job stopped halfway and was started again. What is in the table now?

**It shows itself like this.** Monday's revenue in the report is 1.7 times that of a usual Monday. Nobody remembers a sale. The log of the job says that the machine was restarted at 02:14, and that somebody started the job again at 07:30.

[Step 3](#step-3-fault-tolerance-by-doing-it-again) says that a task without side effects can always be done again. Your nightly job *is* a side effect: it adds rows to a table. Whether it can be done again depends on how it writes.

```python
# This one stands alone.
import sqlite3

SHOP = """
CREATE TABLE orders (id INTEGER PRIMARY KEY, day TEXT, item TEXT, euros INT);
CREATE TABLE sales (day TEXT, item TEXT, euros INT);
"""
ADD = "INSERT INTO sales SELECT day, item, euros FROM orders WHERE id = ?"
ALIKE = """DELETE FROM sales WHERE rowid NOT IN
           (SELECT min(rowid) FROM sales GROUP BY day, item, euros)"""


def v1(db: sqlite3.Connection, day: str, dies_at: int = 0) -> None:
    """Row by row, and each row is saved at once."""
    ids = db.execute("SELECT id FROM orders WHERE day = ?", [day]).fetchall()
    for n, (order,) in enumerate(ids, 1):
        if n == dies_at:
            raise RuntimeError("the machine is restarted")
        db.execute(ADD, [order])
        db.commit()


def v2(db: sqlite3.Connection, day: str, dies_at: int = 0) -> None:
    """The whole day is taken out and put in, in one transaction."""
    ids = db.execute("SELECT id FROM orders WHERE day = ?", [day]).fetchall()
    with db:  # all of it or nothing
        db.execute("DELETE FROM sales WHERE day = ?", [day])
        for n, (order,) in enumerate(ids, 1):
            if n == dies_at:
                raise RuntimeError("the machine is restarted")
            db.execute(ADD, [order])


def monday(db: sqlite3.Connection) -> str:
    count = "SELECT count(*), sum(euros) FROM sales"
    rows, euros = db.execute(count).fetchone()
    return f"{rows:3} rows, {euros:4} euros"


if __name__ == "__main__":
    for job in (v1, v2):
        db = sqlite3.connect(":memory:")
        db.executescript(SHOP)
        for n in range(100):  # Monday: 100 orders, most of them a tea for 4
            item, euros = ("pot", 19) if n % 10 == 0 else ("tea", 4)
            order = (n, "Mon", item, euros)
            db.execute("INSERT INTO orders VALUES (?, ?, ?, ?)", order)
        db.commit()
        try:
            job(db, "Mon", dies_at=71)
        except RuntimeError:
            db.rollback()
        job(db, "Mon")  # somebody starts it again
        print(f"{job.__name__}, died at row 71, started again:", monday(db))
        if job is v1:
            db.execute(ALIKE)
            print("    then 'delete the rows that look alike':", monday(db))
        else:
            job(db, "Mon")
            print("    and once more, by mistake:            ", monday(db))
    print("true:                                     100 rows,  550 euros")
```

```text
v1, died at row 71, started again: 170 rows,  935 euros
    then 'delete the rows that look alike':   2 rows,   23 euros
v2, died at row 71, started again: 100 rows,  550 euros
    and once more, by mistake:             100 rows,  550 euros
true:                                     100 rows,  550 euros
```

The first version had saved 70 rows when it died. The second start added all 100. Then comes the repair that everybody thinks of first, "delete the rows that look alike", and it is far worse than the mistake: 90 customers bought a tea for 4 euros on Monday, and they all look alike. Real sales look alike all the time.

The second version can die anywhere and be started as often as you like. Three things make it so.

- **The day is an input.** The job is told "Monday". It does not work out "yesterday" from the clock, or a second start on Tuesday night would fill the wrong day.
- **The whole day is replaced, in one transaction.** Take out everything about that day and put in what the source says now. If the job dies, the transaction is undone and the old state stands. Nobody ever reads half a day.
- **A row has a name of its own.** If the table keeps single sales, give it the number of the order with a unique rule. Then "the same row twice" is something that the database can see, and refuses.

**What to do.** Write every job that runs by the clock in this shape, also when its table is a file: write the new file beside the old one, and rename it at the end. Let each run leave a line: which day, from which source, when, how many rows. That is the small form of the *lineage* from [Step 4](#step-4-what-came-next), and it answers "where does this number come from?" on the day when somebody asks. And run the job twice on purpose before it goes live.

**The question:** "if this job is started a second time, for the same day, what is different afterward?"

### The day is closed. Where does later news about it go?

**It shows itself like this.** The owner writes: "Why does Monday keep changing? On Tuesday it was 10,400, on Wednesday 10,650, today it is 10,120. Which one did we give the bank?"

This is the late event of [Step 6](#step-6-event-time-and-processing-time), in a business. "Decide beforehand what happens to those that come later" has a usual answer there, and it is older than computers.

```python
# This one stands alone.
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
# (what, the day it happened, the day we heard of it, euros)
NEWS = [
    ("sales", "Mon", "Mon", 10_400),
    ("sales", "Mon", "Wed", 250),  # shop 3 was offline until Wednesday
    ("return", "Mon", "Fri", -530),  # a pot from Monday is brought back
]


def one_number(today: str) -> int:
    """Monday is one number, and all news about Monday changes it."""
    known = DAYS[: DAYS.index(today) + 1]
    return sum(euros for _, _, heard, euros in NEWS if heard in known)


def book() -> list[tuple[str, str, int]]:
    """Rows are only added: (about, booked on, euros). A late sale is
    about its own day. A return is an event of the day when it comes."""
    return [(heard if what == "return" else day, heard, euros)
            for what, day, heard, euros in NEWS]


if __name__ == "__main__":
    print("one number for Monday, read on each evening:")
    print("  ", ", ".join(f"{d} {one_number(d):,}" for d in DAYS))
    print("a book that only grows:")
    for about, booked, euros in book():
        late = "" if about == booked else "   <- late, a row of its own"
        print(f"   about {about}, booked on {booked}: {euros:7,}{late}")
    closed = sum(e for a, b, e in book() if a == b == "Mon")
    now = sum(e for a, _, e in book() if a == "Mon")
    print(f"   Monday as it was closed: {closed:,}. As known today: {now:,}")
```

```text
one number for Monday, read on each evening:
   Mon 10,400, Tue 10,400, Wed 10,650, Thu 10,650, Fri 10,120
a book that only grows:
   about Mon, booked on Mon:  10,400
   about Mon, booked on Wed:     250   <- late, a row of its own
   about Fri, booked on Fri:    -530
   Monday as it was closed: 10,400. As known today: 10,650
```

With one number for Monday, each piece of news overwrites the answer, and yesterday's answer is gone. Nobody can say what the bank was told, or why it changed. In the book, nothing is ever changed. Each row carries **two days**: the day it is about, and the day on which it was booked. Then both questions have an answer. "What do we know about Monday today?" is all rows about Monday. "What did we know on Tuesday?" is those that were booked by Tuesday.

Look at the pot. It was sold on Monday and brought back on Friday. That is not late news about Monday. On Monday, the pot *was* sold. The return is a new event that happened on Friday, and it belongs to Friday. A sale from a shop that was offline is different: it did happen on Monday, and we only heard of it later.

**What to do.** Close a day at a fixed time, late enough for nearly everything to have arrived. The page's [program](#at-work-how-long-do-you-wait) shows how to find that time. After that, the day's own rows stay as they are. Late news becomes a new row with both days on it, and a report shows it as a correction: "Monday 10,400, later 250 more". Whoever got a number can be told what changed and when.

**The question:** "which day is this row about, on which day did we learn it, and does the table keep both?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**A source is silent. Has it nothing to say, or is it gone?** A fairground counts visitors at 30 gates and orders buses from the number of each hour. The rule "wait for the slowest gate" is right, and it has a hole: a gate where nobody goes through sends nothing, and looks exactly like a gate whose cable is cut. One quiet gate holds up the number of every hour.

Let every source say something regularly. Each gate sends a line once a minute, also when it is empty: "still here, it is 9:40, no visitor". That line moves the gate's newest time on. Then a gate without visitors holds nothing up, and a gate that says nothing at all is broken. Such a gate is no longer waited for after ten minutes, and the number is marked "without gate 17".

And set the end by when the number is needed, not by when it is complete. The buses are ordered at a quarter past, so the number comes out before that in any case, marked with what is missing. A line that arrives later is not thrown away. It leads to a corrected number for its hour.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A nightly job loads "yesterday". On Saturday night it failed. On Monday morning somebody saw the red mark and started it again, and it ran through. At the end of the month, one Saturday has no sales at all.</summary>

*What is different after a second start?* Here: the day. Started on Monday, "yesterday" is Sunday. So Sunday was loaded a second time, and Saturday never. Look whether Sunday is double now: with a job that replaces the day it is not. The day must be an input, and the start on Monday must say "Saturday". Add a watch that does not depend on anybody's memory: a list of the days that must have rows, compared with the days that have. A day that is missing is as wrong as a day that is double, and much quieter.

</details>

<details class="check" markdown="1">
<summary>The screen in the office counts the day's revenue as it happens. The monthly report comes from a job that reads the orders at night. The two differ by one or two percent, and every meeting begins with the question which one is right.</summary>

Two programs work out one number, and nobody has said which of them is the truth. Say it: the nightly one. It has waited for the late ones and it reads the source itself. The quick one is a first look and should say so on the screen, "so far". Then compare the two every morning for the day that was closed. A small difference is the share of late orders, and you know its usual size. A jump in the difference is a mistake in one of the two programs, found on the next day and not in the meeting. That comparison is why running both is worth the trouble.

</details>

<details class="check" markdown="1">
<summary>A running app gives a badge for seven days in a row. People who run in the woods without a signal lose their row of days, although they ran. Their run shows up in the app one day later, on the right day, and the badge is gone all the same.</summary>

*Which day is it about, and on which day did we learn it?* The run is about Tuesday. It arrived on Wednesday. The job that judges the row of days ran on Tuesday at midnight, saw no run, and ended the row. That decision was final, and nothing looks at it again when the late run comes. Either the judgment waits, a day or two, as an alarm waits for its minute. Or it can be corrected: when a run arrives for a day that is closed, the rows of days that touch this day are worked out again, and the badge is given late. For a badge, late is fine. Say which of the two you chose, because the person who writes to support will ask.

</details>

## Where it shows up

- **Apache Spark** is the standard engine for large batch jobs and for much of machine learning data preparation.
- **Apache Flink** is the standard engine for stateful stream processing with event-time semantics.
- **Cloud warehouses** such as BigQuery and Snowflake are massively parallel SQL engines descended from the same ideas.
- **Kafka Streams** and similar libraries run stream processing inside an ordinary application.
- **Table formats.** By 2026 most large analytical data sits as files in [object storage](/distributed-systems/frontier/object-storage/) under a table format such as Apache Iceberg, read by whichever batch or stream engine you choose.

## The papers

{% include paper.html id="dean-2004" %}

{% include paper.html id="ghemawat-2003" %}

{% include paper.html id="akidau-2015" %}

{% include paper.html id="chandy-1985" %}

## Limits

- **Skewed keys.** If one key has most of the data, one reducer does most of the work and the job is as slow as that machine. For sums, a combiner takes care of it. Otherwise split the hot key into several, as with [hot keys](/distributed-systems/scaling/partitioning/).
- **Shuffles are expensive.** Moving all the data between machines by key dominates the cost of most jobs. Good query plans avoid or shrink them.
- **Watermarks are estimates.** You choose between waiting longer and missing late events. No setting gives both speed and completeness.
- **Exactly-once stops at the edge.** Snapshots make the engine's internal state exact. Writing results to an outside system still needs idempotent writes or a transaction with that system.
- **Stream state grows.** A job that keeps a count per user keeps it forever unless you expire it.

## Check yourself

<details class="check">
<summary>A machine dies halfway through a map task. Why can the framework simply run the task again elsewhere?</summary>
<p>A map task reads a fixed input and has no side effects, so running it again gives the same output. The partial output of the dead machine is discarded. Determinism and the absence of side effects make the retry safe.</p>
</details>

<details class="check">
<summary>You count clicks per minute by processing time. A mobile network outage delays ten minutes of clicks, which then arrive together. What does your chart show, and what would event time show?</summary>
<p>By processing time the chart shows ten quiet minutes followed by one huge spike, which describes the network, not user behaviour. By event time each click is counted in the minute it happened, so the chart shows the true activity once the late events are in.</p>
</details>

<details class="check">
<summary>Windows are one minute long and the watermark trails the newest event by 30 seconds. An event stamped 12:00:50 arrives when the newest event seen is 12:01:40. Is it counted?</summary>
<p>No. The watermark is at 12:01:40 minus 30 seconds, which is 12:01:10. That is past the end of the 12:00 to 12:01 window, so that window has already closed. The event is late and is dropped or sent as a correction, depending on the policy.</p>
</details>

<details class="check">
<summary>A job has 2,000 map tasks of about a minute each, on machines where each task has a 0.5% chance of its machine failing mid-run. How many tasks fail in a typical run, and what does the framework do about it?</summary>
<p>About ten. Without automatic recovery, a run would almost never finish cleanly: the chance that all 2,000 succeed is 0.995 to the power 2,000, about 0.00004. The framework reruns just those ten tasks on other machines, which costs about ten task-minutes. Failure being normal is the reason the model insists that tasks have no side effects.</p>
</details>

<details class="check">
<summary>A stream job snapshots its state every 60 seconds, recording the input offset with it. It crashes 45 seconds after a snapshot. What is replayed, and why are the counts not inflated?</summary>
<p>The job restores the snapshot, so its counts go back to what they were 45 seconds earlier, and it resumes reading the input from the offset stored in that snapshot. The 45 seconds of events are processed a second time, against state that no longer includes them, so each is counted once in the end. Anything the job sent outside during those 45 seconds may be sent again.</p>
</details>

<details class="check">
<summary>A dashboard shows sales per minute and has worked for months. Suddenly it stays at zero, although orders are coming in. In the log you find one event with a date in the year 2038. What has happened?</summary>
<p>The watermark follows the newest event time. This one event has moved it to 2038, so all windows up to then count as finished, and every real order is "too late". Repair: set the watermark back by hand, or start again from the last snapshot without this event. Then put a guard at the entrance that sorts out events from the future.</p>
</details>
