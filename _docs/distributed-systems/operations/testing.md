---
title: Testing Distributed Systems
description: Why ordinary tests miss distributed bugs, and the four techniques that find them. Fault injection, Jepsen-style history checking, deterministic simulation and formal specification.
kind: concept
level: Intermediate
time: 21 min
as_of: 2026-12
prereqs:
  - /distributed-systems/replication/consistency-models/
  - /distributed-systems/concurrency/threads-and-races/
next:
  - /distributed-systems/frontier/object-storage/
  - /distributed-systems/frontier/state-of-the-field/
papers:
  - yuan-2014
  - newcombe-2015
  - zhou-2021
---

## The problem

Your replicated store passes every unit test and every integration test. The bug that will lose data needs this: the leader crashes just after one follower has an entry and before the other does, a delayed message from the old leader arrives after the election, and one node restarts in between.

The chance of that in a week of manual testing is roughly zero. On a thousand clusters in production, it happens monthly.

On the [first concurrency page](/distributed-systems/concurrency/threads-and-races/), two threads of three steps had 20 interleavings. A distributed system has that explosion multiplied by every possible crash, delay, duplicate and reordering. Ordinary tests exercise a handful of these paths. The bugs live in the rest.

## Building the idea

### Step 1: Most disasters start with a mishandled error

A study of 198 real failures in systems such as Cassandra, HBase and HDFS found that almost all catastrophic ones came from **wrong handling of an error that had been detected**. Catch blocks that only log. Handlers marked "TODO". Handlers that abort the whole process for a minor fault. Most could be reproduced with three nodes or fewer.

The first lesson costs nothing: **test your error paths**. Force every handler to run at least once.

### Step 2: Inject faults into a running system

Kill processes. Drop packets. Fill disks. Set clocks wrong. Pause a node for thirty seconds. Causing failures on purpose like this is called **fault injection**. Then check that the system still serves and still holds the right data. Doing this regularly in production is called **chaos engineering**.

It finds the obvious gaps: services that never recover, timeouts that were never set. It is weak on rare interleavings, because each run takes real time and you cannot replay the one that failed.

### Step 3: Check histories against a model

**Jepsen** is both a tool and a long series of public analyses. The method:

1. Run a real cluster.
2. Have clients perform operations and record every call and result with timestamps.
3. Meanwhile inject partitions, crashes and clock changes.
4. Feed the recorded history to a checker that decides whether any legal execution of the claimed [consistency model](/distributed-systems/replication/consistency-models/) could have produced it.

That last step is the linearizability checker from the consistency page, industrial strength. Jepsen treats the system as a black box, so it tests what was actually shipped. It has found consistency violations in most of the databases it has examined.

### Step 4: Make the whole system deterministic

The deepest technique, and the one that changed most in the last few years, is **deterministic simulation testing**.

Run the entire cluster, every node, inside **one single-threaded process**. Replace everything non-deterministic with a simulation you control:

- the **network**: you decide which message is delivered next, dropped, duplicated or delayed
- the **clock**: time advances only when you say
- the **disk**: you decide when a write fails or is corrupted
- **randomness**: every random choice comes from one seeded generator

Now a single integer, the **seed**, determines the whole run. Two consequences:

- **Any failure can be replayed exactly.** Run the seed again and the same bug appears at the same step, under a debugger. The hardest part of distributed debugging, reproducing the problem, is gone.
- **Time is free.** Simulated hours pass in seconds, with no real waiting. You can run years of faulty operation overnight and inject failures far more often than reality would.

FoundationDB was built this way from its first day and is known for its reliability. TigerBeetle, and many systems written since, do the same. Antithesis offers the idea as a service for unmodified software, by making the whole machine deterministic.

### Step 5: Specify the design and check every state

Before writing code, describe the protocol in a specification language such as **TLA+** or **P**: the state, the possible actions, and the properties that must always hold. A **model checker** then explores every reachable state of a small configuration, say three nodes and two values, and reports any sequence of steps that breaks a property.

This finds **design** bugs, in the algorithm itself, before any code exists. Amazon reported finding serious bugs this way in DynamoDB, S3 and other services, some needing 35 steps to trigger. The limit is that the specification is not the code. The implementation can still be wrong.

### Step 6: Use them together

| Technique | Finds | Misses |
| --- | --- | --- |
| Specification and model checking | flaws in the algorithm | bugs in the implementation |
| Deterministic simulation | implementation bugs under rare schedules | anything outside the simulated parts |
| Jepsen-style testing | violations in the real, shipped system | rare schedules, and it cannot replay |
| Chaos engineering | operational gaps, missing recovery | subtle correctness bugs |

A serious system in 2026 specifies its protocol, simulates its implementation, has its release checked from outside and practises failure in production.

## What people get wrong

- **"Good test coverage means the error handling is tested."** Coverage tools count lines run. Error handlers are the lines that normal tests never run, which is exactly where the catastrophic bugs were found.
- **"Distributed bugs need a big cluster to show up."** Nearly all of the studied failures could be reproduced on three nodes or fewer. What they need is a specific *order* of events, and that is a matter of control, not of scale.
- **"We ran it for a week under chaos and nothing broke."** Random faults on a real cluster explore very few interleavings per hour and cannot replay the one that mattered. Absence of failure there is weak evidence.
- **"A proof of the protocol means the system is correct."** The proof is about the specification. The code is another artefact, written by other hands, with its own disk syncs and off-by-one errors.
- **"Deterministic simulation is a kind of mocking."** The real implementation runs. Only its lowest layer, network, clock, disk and randomness, is replaced, so that the same code can be driven through schedules that reality would take years to produce.
- **"Passing Jepsen means the database is correct."** It means those tests, under those faults, found no violation in that version. The analyses themselves say so. Passing is evidence, and failing is proof.

## Try it yourself

{% include viz.html type="sim-explorer" %}

A small simulated system, a client making one purchase through a lossy network, with a seed box and a trace panel.

1. Enter any seed and press **Run**. Read the trace. Run the same seed again and confirm it is identical.
2. Press **Search seeds**. The explorer runs seeds in order until the invariant "never charge more than the price" breaks, and shows that seed's trace.
3. Step through the failing trace. Find the exact message loss that causes the double charge.
4. Turn on the **idempotency key** fix and search again. No seed fails.
5. Raise the **fault rate** and watch bugs appear at lower seed numbers.

## Build it by hand

You will build a deterministic simulation test: a tiny system whose every fault is decided by one number, a search that finds a number that breaks it, and an exact replay of the failure. Then you will fix the bug and let the search confirm the fix. This is the technique behind FoundationDB and TigerBeetle, at toy scale.

### Build 1: One source of randomness

The rule that makes everything else work: all randomness in the test comes from a single generator created from a **seed**. Same seed, same sequence of random numbers, same run.

```python
def run(seed: int, idempotent: bool) -> tuple[int, list[str]]:
    """One simulated purchase over a faulty network. The seed decides every fault."""
    rng = random.Random(seed)
    charged = 0
    seen_keys: set[str] = set()
    trace = []
```

`charged` is the fact we will check. `seen_keys` is the server's memory of idempotency keys. `trace` records every event, so that a failing run explains itself.

### Build 2: A client, a server and a faulty network, in one loop

```python
    for attempt in range(1, 6):
        if rng.random() < 0.2:
            trace.append(f"attempt {attempt}: request lost")
            continue
        if idempotent and "order-42" in seen_keys:
            trace.append(f"attempt {attempt}: server recognises the key, no charge")
        else:
            charged += 50
            seen_keys.add("order-42")
            trace.append(f"attempt {attempt}: server charges 50")
        if rng.random() < 0.2:
            trace.append(f"attempt {attempt}: reply lost, client times out")
            continue
        trace.append(f"attempt {attempt}: client gets the reply")
        break
    return charged, trace
```

Each pass of the loop is one attempt by the client. Follow it as a message's journey. The request may be lost (20% of the time), in which case the client retries. If it arrives, the server charges, unless it is in idempotent mode and recognises the key. Then the reply may be lost, and the client retries without knowing the charge happened. If the reply arrives, the purchase is over.

Every `rng.random()` call is a decision that a real network would make unpredictably. Here the seed makes each one in advance.

### Build 3: State the invariant and search

An **invariant** is a statement that must hold in every run, whatever faults occur. Ours: the customer is never charged more than the price.

```python
def first_failing_seed(idempotent: bool, seeds: int = 10_000) -> int | None:
    for seed in range(seeds):
        charged, _ = run(seed, idempotent)
        if charged > 50:  # the invariant: never charge more than the price
            return seed
    return None
```

The search runs seed after seed until one breaks the invariant. Each seed is a different schedule of faults. Ten thousand of them take a fraction of a second, because nothing here sleeps or touches a real network.

### Build 4: Find, explain, replay

```python
seed = first_failing_seed(idempotent=False)
assert seed is not None
charged, trace = run(seed, idempotent=False)
print(f"without a key: seed {seed} breaks the invariant, customer charged {charged}")
for line in trace:
    print("  ", line)
print("replaying the seed gives the same trace:", run(seed, idempotent=False) == (charged, trace))
```

The search finds a failing seed, and its trace shows exactly how: the server charged, the reply was lost, the client retried, the server charged again.

The line that prints `True` is the point of the method. Running the same seed again gives the same trace, event for event. A bug that would show up once in a thousand real runs, and differently each time, is now a test you can run as often as you like while you fix it.

### Build 5: Fix, and search again

```python
print("with a key: first failing seed in 10,000:", first_failing_seed(idempotent=True))
```

With the idempotency key on, no seed in ten thousand breaks the invariant. That is not a proof, and it is much stronger evidence than a handful of hand-written tests.

### Check it

- The first failing seed without a key is 4, and the customer is charged 150.
- Replaying the seed returns exactly the same pair of charge and trace.
- With a key, the search returns `None`.
- Break it on purpose: inside `run`, call the global `random.random()` in one place where the code uses `rng.random()`. Replay stops matching. One stray source of randomness anywhere, including the machine's real clock or thread timing, destroys reproducibility.

### Take it further

1. Shrink the failure. Given a failing seed, try removing faults one at a time and keep the smallest set that still fails. A two-line trace is far easier to debug than a twenty-line one.
2. Put a real protocol under it. Take your Paxos or Raft from the consensus pages, route every message through a queue that the seeded generator may delay, reorder, duplicate or drop, and check "at most one value chosen" or "at most one leader per term" after every event.
3. Simulate time. Replace sleeps and clock reads with a virtual clock that the test advances, so that a ten-minute timeout takes no real time. Then add clock skew as a fault.
4. Add crashes: at any step, a node may lose everything it has not written to its simulated disk. Many real bugs hide in the gap between "sent the reply" and "saved the state".
5. Try the `hypothesis` library, which generates inputs and shrinks failures for you, and read its documentation on stateful testing.

## In code

A miniature deterministic simulation. The system under test is the payment call from the [retries page](/distributed-systems/foundations/retries-and-idempotency/), with and without its idempotency key.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
run(seed):
    rng = random generator seeded with seed       the only source of randomness
    simulate the system, asking rng for every fault decision
    return the trace and whether the invariant held

search:
    for seed in 0, 1, 2, ...:
        if run(seed) breaks the invariant:
            report seed            anyone can now replay this exact failure
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random


def run(seed: int, idempotent: bool) -> tuple[int, list[str]]:
    """One simulated purchase over a faulty network. The seed decides every fault."""
    rng = random.Random(seed)
    charged = 0
    seen_keys: set[str] = set()
    trace = []
    for attempt in range(1, 6):
        if rng.random() < 0.2:
            trace.append(f"attempt {attempt}: request lost")
            continue
        if idempotent and "order-42" in seen_keys:
            trace.append(f"attempt {attempt}: server recognises the key, no charge")
        else:
            charged += 50
            seen_keys.add("order-42")
            trace.append(f"attempt {attempt}: server charges 50")
        if rng.random() < 0.2:
            trace.append(f"attempt {attempt}: reply lost, client times out")
            continue
        trace.append(f"attempt {attempt}: client gets the reply")
        break
    return charged, trace


def first_failing_seed(idempotent: bool, seeds: int = 10_000) -> int | None:
    for seed in range(seeds):
        charged, _ = run(seed, idempotent)
        if charged > 50:  # the invariant: never charge more than the price
            return seed
    return None


if __name__ == "__main__":
    seed = first_failing_seed(idempotent=False)
    assert seed is not None
    charged, trace = run(seed, idempotent=False)
    print(f"without a key: seed {seed} breaks the invariant, customer charged {charged}")
    for line in trace:
        print("  ", line)
    print("replaying the seed gives the same trace:", run(seed, idempotent=False) == (charged, trace))
    print("with a key: first failing seed in 10,000:", first_failing_seed(idempotent=True))
```

</div>
</div>

Output:

```text
without a key: seed 4 breaks the invariant, customer charged 150
   attempt 1: server charges 50
   attempt 1: reply lost, client times out
   attempt 2: server charges 50
   attempt 2: reply lost, client times out
   attempt 3: request lost
   attempt 4: server charges 50
   attempt 4: client gets the reply
replaying the seed gives the same trace: True
with a key: first failing seed in 10,000: None
```

A real simulator is the same loop with more inside it: a queue of pending messages and timers, and a seeded choice of which one fires next.

## Where it shows up

- **FoundationDB**, **TigerBeetle** and a growing number of newer databases are developed simulator-first.
- **Antithesis** runs unmodified software inside a deterministic hypervisor (the layer that runs virtual machines) to find and replay bugs. Several database vendors publish their results.
- **Rust and Go libraries** such as turmoil and madsim give ordinary services a simulated network and clock.
- **TLA+ and P** are used at Amazon, Microsoft, MongoDB and elsewhere. Raft and Paxos both have published TLA+ specifications.
- **Jepsen** reports have become an expected part of a database's credibility.
- **Netflix's Chaos Monkey** began the practice of killing production instances on purpose.

## The papers

{% include paper.html id="yuan-2014" %}

{% include paper.html id="newcombe-2015" %}

{% include paper.html id="zhou-2021" %}

The [Jepsen analyses](https://jepsen.io/analyses) are not papers but are essential reading. Each one explains a system's claims, the tests run, and exactly how the claims failed.

## Limits

- **Simulation only covers what you simulate.** A bug in the real kernel, the real disk or a library outside the simulator is invisible.
- **Determinism is fragile.** One stray thread, one call to the real clock, one iteration over an unordered map, and the same seed no longer gives the same run.
- **A specification can be wrong, or drift.** If the code changes and the specification does not, you are verifying a system that no longer exists.
- **Checkers need an invariant.** All of these tools find violations of properties you state. A property you never thought to state is never checked.
- **Passing proves nothing absolute.** These methods raise confidence enormously. They do not make a system correct.

## Check yourself

<details class="check">
<summary>What makes a failure found by deterministic simulation so much easier to fix than one found in production?</summary>
<p>The seed reproduces the entire run exactly: the same messages lost, the same timing, the same crash points. The developer can replay it as often as needed, with logging or a debugger, where a production failure may never recur.</p>
</details>

<details class="check">
<summary>A team's simulation tests pass on every seed, and the database loses data in production. Name two ways that can happen.</summary>
<p>The bug may be in something the simulator does not model, such as real disk behaviour or a third-party library. Or the invariant that was violated was never written down as a check, so the simulator had nothing to flag.</p>
</details>

<details class="check">
<summary>What does a Jepsen-style test need besides a cluster and a way to inject faults?</summary>
<p>A recorded history of client operations with their start and end times and results, and a checker that decides whether that history is possible under the consistency model the system claims.</p>
</details>

<details class="check">
<summary>Model checking a TLA+ specification finds no errors. Why might the implementation still be wrong?</summary>
<p>The model checker verified the design as written in the specification, on a small configuration. The code is a separate artefact and may not match it. Implementation mistakes, such as a missing disk sync, are outside what the specification describes.</p>
</details>

<details class="check">
<summary>A bug needs three specific events in a specific order among roughly a million equally likely schedules. A real-cluster chaos test tries one schedule a minute. A simulator tries 1,000 a second. Roughly how long does each take to hit it once?</summary>
<p>The chaos test needs on the order of a million minutes, about two years. The simulator needs about a thousand seconds, under 20 minutes, and then hands you a seed that reproduces the bug every time. That difference in rate, and the replay, are the whole argument for simulation.</p>
</details>

<details class="check">
<summary>An error handler in a storage node reads `except IOError: log.warning("write failed")` and continues. Which finding does this match, and what is the cheapest test that would have caught it?</summary>
<p>It is the commonest pattern behind catastrophic failures: an error that was detected and then mishandled, here by being logged and ignored, so the node carries on as if the write succeeded. The cheapest test is one that forces that handler to run, by making the write raise, and then checks what the node does next.</p>
</details>
