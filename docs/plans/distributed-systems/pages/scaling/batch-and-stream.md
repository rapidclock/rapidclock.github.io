---
title: MapReduce to Stream Processing
description: How to compute over more data than one machine can hold, on machines that fail mid-job. The MapReduce idea, what replaced it, and the three concepts stream processing adds, namely event time, windows and watermarks.
kind: concept
level: Intermediate
time: 21 min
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

Between the two, the framework performs the **shuffle**: it groups all pairs by key, across all machines, so that each reducer sees every value for its keys.

```text
input split 1  -> map ->  (a,1) (b,1)  \
input split 2  -> map ->  (a,1) (c,1)   >- shuffle by key ->  a:[1,1,1]  -> reduce -> a:3
input split 3  -> map ->  (a,1) (b,1)  /                      b:[1,1]    -> reduce -> b:2
                                                              c:[1]      -> reduce -> c:1
```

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

### Step 7: Watermarks

If events can be late, when is the 12:00 window finished? You can never be certain. A **watermark** is the system's running estimate: "I believe I have now seen every event up to time T". When the watermark passes the end of a window, the window is closed and its result is emitted.

A watermark is a guess, so you also decide what to do with an event that arrives after its window closed: drop it, or issue a correction. Set the watermark far behind and results are complete and slow. Set it close and results are fast and miss stragglers.

### Step 8: State that survives crashes

A stream job holds state, such as the running counts. To survive a crash, Apache Flink periodically takes a **consistent snapshot** of all operators' state while the job keeps running, using a technique from a 1985 paper by Chandy and Lamport. Markers flow through the data channels, and each operator saves its state when the marker passes.

On failure, the job restores the last snapshot and rewinds its input to the matching offsets, which a [replayable log](/distributed-systems/scaling/the-log/) allows. Every event affects the state exactly once, even though some are processed twice.

## Try it yourself

{% include viz.html type="stream-window" %}

Events appear on two axes: when they happened (horizontal) and when they arrived (vertical). Coloured bands mark one-minute windows. A vertical line is the watermark.

1. Press **Play**. Events fill their windows, and a window emits its count when the watermark crosses its right edge.
2. Find an event that arrives out of order but before the watermark. It is counted correctly.
3. Find the event that arrives after its window has closed. See what **Drop** and **Update result** do with it.
4. Move the **allowed lateness** slider. More lateness means fewer missed events and later results.
5. Switch to **Processing time** and watch the same events land in the wrong windows.

## Build it by hand

You will build two small engines. The first is MapReduce in six lines, without the cluster. The second is a stream processor that groups events into time windows and uses a watermark to decide when a window is finished.

### Build 1: Map, shuffle, reduce

The user supplies two functions. The **mapper** turns one input record into any number of `(key, value)` pairs. The **reducer** turns one key and all of its values into a result. The engine does everything in between.

```python
def map_reduce(records: list[str], mapper: Callable[[str], Iterable[tuple[str, int]]], reducer: Callable[[str, list[int]], int]) -> dict[str, int]:
    groups: defaultdict[str, list[int]] = defaultdict(list)
    for record in records:  # in a real system, many machines do this in parallel
        for key, value in mapper(record):
            groups[key].append(value)  # the shuffle brings equal keys together
    return {key: reducer(key, values) for key, values in sorted(groups.items())}
```

Three stages in six lines. The loops call the mapper on every record. `groups[key].append(value)` is the **shuffle**: bringing all values for the same key together. On a real cluster that line is the expensive part, because it moves data between machines. The last line calls the reducer once per key.

Neither user function knows about machines, files or failures. Because each depends only on its input, the engine may run any piece again on another machine if one dies, and the answer is the same.

### Build 2: Count page views

```python
lines = ["GET /home", "GET /cart", "GET /home", "POST /cart", "GET /home"]
views = map_reduce(lines, mapper=lambda line: [(line.split()[1], 1)], reducer=lambda key, values: sum(values))
print("views per page:", views)
```

The mapper pulls the path out of a log line and emits it with a 1. The reducer adds the ones up. Nearly every MapReduce job is this shape with different functions.

### Build 3: Windows over a stream

A stream has no end, so "count everything" never finishes. Count per **window** instead: a fixed slice of time, such as ten seconds. The important choice is which time. **Event time** is when something happened. **Processing time** is when the system heard about it. Events arrive late and out of order, so the two differ, and correct results need event time.

```python
def windowed_counts(event_times: list[int], size: int, allowed_lateness: int) -> None:
    """Tumbling windows by event time. Events are given in arrival order."""
    counts: defaultdict[int, int] = defaultdict(int)
    watermark = 0
```

`counts` maps each window's start time to its running count. `watermark` is explained next.

### Build 4: The watermark

How does the system know that a window is complete, when a late event might still turn up? It cannot know. It makes a declared guess, the **watermark**: "I believe I have now seen everything that happened up to this time."

```python
    for t in event_times:
        watermark = max(watermark, t - allowed_lateness)
        start = t - t % size
        if start + size <= watermark:
            print(f"  event at {t:2}: too late, window [{start}, {start + size}) already closed")
        else:
            counts[start] += 1
```

This watermark is the latest event time seen so far, minus an allowance for lateness. `max` keeps it from going backwards. `t - t % size` rounds an event's time down to the start of its window. An event whose window ends at or before the watermark has missed its chance. Otherwise it is counted, even if it arrived out of order.

### Build 5: Close windows

```python
        for s in sorted(w for w in counts if w + size <= watermark):
            print(f"  watermark {watermark:2}: window [{s}, {s + size}) closes with {counts.pop(s)} events")
    for s in sorted(counts):
        print(f"  end of input: window [{s}, {s + size}) closes with {counts[s]} events")
```

After each event, any window whose end the watermark has passed is emitted and removed from memory. Removal matters: without it, state would grow for as long as the stream runs. When the input ends, whatever is left is flushed.

### Build 6: Feed it late events

```python
print("events by time of occurrence, in order of arrival: 1, 4, 12, 9, 17, 8, 23, 27")
windowed_counts([1, 4, 12, 9, 17, 8, 23, 27], size=10, allowed_lateness=5)
```

The events at times 9 and 8 both arrive after the event at 12. With five seconds of allowed lateness, 9 is still counted in window 0 to 10. By the time 8 arrives, an event at 17 has pushed the watermark to 12, the window has been emitted, and 8 is dropped.

### Check it

- Page views: `/cart` 2 and `/home` 3.
- Window 0 to 10 closes with 3 events (1, 4 and 9), and the event at 8 is reported as too late.
- Set `allowed_lateness=10` and run again. The 8 is now counted, and every window closes later. That is the trade: completeness against delay.
- Break it on purpose: replace `t` with a counter of arrival order, which is processing time. The windows fill by when events arrived, and the counts no longer describe what happened.

### Take it further

1. Run the mappers in parallel with `concurrent.futures.ProcessPoolExecutor`, splitting the records into chunks. Then make one chunk's worker raise an exception and re-run only that chunk.
2. Handle late events better than dropping: keep a closed window's count for a while, and when a late event arrives, emit a correction.
3. Add sliding windows (every 5 seconds, covering the last 10) and session windows (a window ends after a gap of inactivity).
4. Checkpoint the stream processor: save `counts`, `watermark` and the input position together. Kill it, restart from the checkpoint, and confirm that the output matches an uninterrupted run. That is the idea behind exactly-once processing in Flink.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
map_reduce(records, map, reduce):
    groups = empty
    for each record:
        for each (key, value) in map(record):
            add value to groups[key]              the shuffle
    return reduce(key, values) for each key in groups

windowed count, on each event(time):
    watermark = max(watermark, time - allowed_lateness)
    window = the window containing time
    if window ends at or before the watermark: too late
    else: counts[window] += 1
    emit and remove every window that ends at or before the watermark
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import defaultdict
from collections.abc import Callable, Iterable


def map_reduce(records: list[str], mapper: Callable[[str], Iterable[tuple[str, int]]], reducer: Callable[[str, list[int]], int]) -> dict[str, int]:
    groups: defaultdict[str, list[int]] = defaultdict(list)
    for record in records:  # in a real system, many machines do this in parallel
        for key, value in mapper(record):
            groups[key].append(value)  # the shuffle brings equal keys together
    return {key: reducer(key, values) for key, values in sorted(groups.items())}


def windowed_counts(event_times: list[int], size: int, allowed_lateness: int) -> None:
    """Tumbling windows by event time. Events are given in arrival order."""
    counts: defaultdict[int, int] = defaultdict(int)
    watermark = 0
    for t in event_times:
        watermark = max(watermark, t - allowed_lateness)
        start = t - t % size
        if start + size <= watermark:
            print(f"  event at {t:2}: too late, window [{start}, {start + size}) already closed")
        else:
            counts[start] += 1
        for s in sorted(w for w in counts if w + size <= watermark):
            print(f"  watermark {watermark:2}: window [{s}, {s + size}) closes with {counts.pop(s)} events")
    for s in sorted(counts):
        print(f"  end of input: window [{s}, {s + size}) closes with {counts[s]} events")


if __name__ == "__main__":
    lines = ["GET /home", "GET /cart", "GET /home", "POST /cart", "GET /home"]
    views = map_reduce(lines, mapper=lambda line: [(line.split()[1], 1)], reducer=lambda key, values: sum(values))
    print("views per page:", views)

    print("events by time of occurrence, in order of arrival: 1, 4, 12, 9, 17, 8, 23, 27")
    windowed_counts([1, 4, 12, 9, 17, 8, 23, 27], size=10, allowed_lateness=5)
```

</div>
</div>

Output:

```text
views per page: {'/cart': 2, '/home': 3}
events by time of occurrence, in order of arrival: 1, 4, 12, 9, 17, 8, 23, 27
  watermark 12: window [0, 10) closes with 3 events
  event at  8: too late, window [0, 10) already closed
  watermark 22: window [10, 20) closes with 2 events
  end of input: window [20, 30) closes with 2 events
```

The event at time 9 arrived after the one at 12 and was still counted, because the watermark had not yet reached 10. The event at time 8 arrived after the window had closed.

## The papers

{% include paper.html id="dean-2004" %}

One of the most readable systems papers there is. Jeff Dean and Sanjay Ghemawat describe an interface, two functions, and show that a large class of Google's jobs fit it. Section 3 explains the execution, including fault tolerance by re-running tasks and the use of backup tasks for slow machines. The paper's point is not the algorithm. It is that a restrictive programming model lets the system take over everything that is hard about distribution. The open-source copy, Hadoop, shaped a decade of data engineering.

{% include paper.html id="ghemawat-2003" %}

The storage layer underneath. The opening section lists the assumptions that drove the design, and they are worth reading as a way of thinking: components fail constantly, files are huge, most writes are appends, and throughput matters more than latency. The single-master design was later replaced at Google, but the chunk-and-replicate structure is still how large storage systems work, including HDFS.

{% include paper.html id="akidau-2015" %}

The paper that gave stream processing its vocabulary. The authors argue that "batch versus streaming" is the wrong split. The real distinction is bounded versus unbounded data, and one model can cover both. It organises every pipeline around four questions: **what** is computed, **where** in event time (windows), **when** in processing time results are emitted (watermarks and triggers), and **how** later corrections relate to earlier results. Apache Beam and Flink's APIs follow this model directly.

{% include paper.html id="chandy-1985" %}

How do you photograph the state of a distributed system when there is no instant at which everything stands still? Chandy and Lamport show that you need not stop anything. A node records its own state and sends a marker on each outgoing channel. A node receiving a marker for the first time does the same. The collected states form a snapshot that could have occurred, which is all you need to restart from. Flink's checkpointing is this algorithm adapted to data pipelines.

## Where it shows up

- **Apache Spark** is the standard engine for large batch jobs and for much of machine learning data preparation.
- **Apache Flink** is the standard engine for stateful stream processing with event-time semantics.
- **Cloud warehouses** such as BigQuery and Snowflake are massively parallel SQL engines descended from the same ideas.
- **Kafka Streams** and similar libraries run stream processing inside an ordinary application.
- **Table formats.** By 2026 most large analytical data sits as files in [object storage](/distributed-systems/frontier/object-storage/) under a table format such as Apache Iceberg, read by whichever batch or stream engine you choose.

## Limits

- **Skewed keys.** If one key has most of the data, one reducer does most of the work and the job is as slow as that machine.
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
<p>No. The watermark is at 12:01:10, which is past the end of the 12:00 to 12:01 window, so that window has already closed. The event is late and is dropped or sent as a correction, depending on the policy.</p>
</details>
