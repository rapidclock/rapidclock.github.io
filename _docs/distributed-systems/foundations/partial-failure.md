---
title: Partial Failure and the Unreliable Network
description: What a network can do to a message, what a machine can do behind your back, and why a timeout never tells you what happened. The vocabulary every later page relies on.
kind: concept
level: Beginner
time: 18 min
prereqs:
  - /distributed-systems/foundations/why-distributed/
next:
  - /distributed-systems/foundations/retries-and-idempotency/
  - /distributed-systems/time/physical-clocks/
papers:
  - gray-1978
---

## The problem

Your checkout service calls the payment service: `charge(card, $50)`. Five seconds pass and nothing comes back. What happened?

1. The request was lost on the way. Nothing was charged.
2. The payment server crashed before charging. Nothing was charged.
3. The card was charged, and the reply was lost on the way back.
4. The server is slow. It will charge the card in ten seconds.

From where you stand, all four look identical: silence. **A timeout tells you that you don't know.** This one fact shapes the whole field.

## Building the idea

### Step 1: All you have is messages and a clock

Machines share no memory. The only way to learn anything about another machine is to receive a message from it. The only way to notice a missing message is to wait and give up. Every protocol in this track is built from those two tools.

### Step 2: What the network may do to a message

- **Lose it.** A router drops it, a cable is unplugged, a queue overflows.
- **Delay it.** Usually a millisecond. Sometimes a minute.
- **Duplicate it.** A retry at a lower layer delivers it twice.
- **Reorder it.** Two messages take different paths and arrive swapped.

TCP hides loss, duplicates and reordering inside one connection. It cannot hide a connection that breaks, and it cannot tell you whether the other side acted on what you sent.

### Step 3: What a machine may do

- **Crash and stay down.** The simple case.
- **Crash and come back.** Memory is gone. Whatever was written to disk remains.
- **Pause.** A garbage collector, a virtual machine migration or a swapped-out process can freeze a program for seconds. When it resumes, it does not know time has passed. To everyone else it looked dead.
- **Lie.** Send wrong or contradictory messages, through a bug or an attacker. This is a **Byzantine** fault. Most systems inside one company assume it doesn't happen. It gets [its own page](/distributed-systems/consensus/byzantine-faults/).

### Step 4: Slow and dead look the same

A crashed machine sends nothing. A slow or cut-off machine also sends nothing, for a while. No test can separate them, because the test is itself a message that may be delayed. So a "failure detector" is always a guess with a timeout attached. Guess too quickly and you declare healthy machines dead. Guess too slowly and you wait on corpses.

A network fault that splits machines into groups that cannot reach each other is a **partition**. Each side sees the other as dead.

### Step 5: Three assumptions about timing

Algorithms are designed against a model of how bad timing can get:

- **Synchronous.** Every message arrives within a known limit. Pleasant and unrealistic.
- **Asynchronous.** No limits at all. Realistic about the worst case, but so harsh that some problems become unsolvable.
- **Partially synchronous.** The system behaves most of the time and misbehaves for unknown stretches. This matches real networks, and it is what practical algorithms assume.

Good algorithms split their promises in two. **Safety** (nothing bad happens, such as two leaders) must hold always, even during the worst chaos. **Liveness** (something good eventually happens, such as a request finishing) only needs to hold once the network calms down.

### Step 6: The two generals

Two armies camp on either side of a city. They win only if both attack at the same time. They talk by messengers who must cross the city and may be captured.

General A sends "attack at dawn". Did it arrive? A needs a confirmation. B sends one. But did the confirmation arrive? B needs a confirmation of the confirmation. And so on.

Suppose some finite exchange did make both certain. Take the last message in it. It might have been captured, and its sender must be willing to attack anyway. So that message was not needed. Remove it and repeat the argument. You end with no messages at all, which is absurd. **No protocol over a lossy channel can make both sides certain.**

The lesson is not despair. It is a change of goal: stop trying to know what happened, and make it safe to try again. That is the next page.

## What people get wrong

- **"No reply means it did not happen."** No reply means you do not know. The request, the work and the reply can each fail separately, and only one of those leaves the work undone.
- **"A longer timeout gives a surer answer."** It gives fewer false alarms and slower detection of real failures. No length of timeout turns silence into knowledge.
- **"TCP makes the network reliable."** Within a live connection it hides loss, duplication and reordering. It cannot tell you whether the other program acted on your bytes, and when the connection breaks it cannot tell you what got through.
- **"A crashed process is the hard case."** A crash is clean: the process stops acting. The hard case is the process that pauses for twenty seconds and then carries on as if nothing had happened, acting on decisions that are no longer true.
- **"Partitions are rare enough to ignore."** A partition is any time two machines cannot reach each other while both are running. An overloaded switch, a misapplied firewall rule and a long garbage collection pause all produce one.
- **"A good enough protocol lets both sides be sure."** The two generals argument rules that out for any protocol whatever. The way forward is to stop needing certainty: let one side's durable record be the truth, and make every action safe to repeat.

## Try it yourself

{% include viz.html type="two-generals" %}

Send messengers between the two camps and choose which ones are captured.

1. Send "attack at dawn" and let it through. Is general A sure enough to attack?
2. Add an acknowledgement and capture it. Compare what each general now believes.
3. Add as many rounds as you like. Watch the "last messenger" problem move but never go away.

## Build it by hand

You will build a model of one remote call that can fail in three different places, then measure what a timeout tells the caller. The program is short because the point is small and sharp: the caller's view is two outcomes, the truth is four.

### Build 1: Write down the path of a call

A call that charges a card has four stages: the request travels, the server does the work, the reply travels back, the client receives it. Decide where a failure can strike and with what probability. Here: 10% of requests are lost, 5% of the time the server crashes before doing the work, and 10% of replies are lost.

### Build 2: Return what the client sees and what really happened

The function returns a pair. The first item is all the client will ever know. The second is the truth, which only we, standing outside the simulation, can see.

```python
def call_charge(rng: random.Random) -> tuple[str, bool]:
    """One remote call. Returns (what the client sees, was the card charged)."""
    if rng.random() < 0.10:
        return "timeout", False  # request lost on the way
    if rng.random() < 0.05:
        return "timeout", False  # server crashed before charging
    charged = True  # the side effect happens here
    if rng.random() < 0.10:
        return "timeout", charged  # reply lost on the way back
    return "ok", charged
```

Read the function top to bottom as a timeline. Everything above `charged = True` fails before the card is touched. The third failure comes after it. From the client's side, all three produce the same string, `"timeout"`.

The charge is a **side effect**: a change in the outside world that stays done whether or not anyone hears about it.

### Build 3: Run it many times and count

One call proves nothing. Ten thousand calls give stable proportions. `Counter` tallies how many times each (seen, truth) pair occurred.

```python
rng = random.Random(7)
seen = Counter(call_charge(rng) for _ in range(10_000))
for (result, charged), count in sorted(seen.items()):
    truth = "charged" if charged else "not charged"
    print(f"client sees {result:8} card {truth:12} {count:5}")
timeouts = seen["timeout", True] + seen["timeout", False]
share = seen["timeout", True] / timeouts
print(f"of {timeouts} timeouts, {share:.0%} had charged the card")
```

The last three lines answer the question that matters to the caller: given that I saw a timeout, how likely is it that the work was done anyway?

### Check it

- There must be no row reading "ok, not charged". Success as seen by the client always means the work happened.
- There must be two timeout rows, one charged and one not. If you only get one, a failure branch is missing.
- Break it on purpose: set the reply-loss probability to 0. Every timeout now means "not charged" and retrying becomes safe. Lost replies are the whole problem.

### Take it further

1. Add a fourth failure: the server is slow, and replies after the client has given up. The client sees a timeout and the charge still lands, seconds later.
2. Make the client retry once on a timeout. Count how many customers are charged twice. This is the next page's starting point.
3. Replace the fixed probabilities with a delay drawn at random for each message, and a timeout value. Plot how the share of "timeout but charged" changes as the timeout gets shorter.

## In code

The same request, sent ten thousand times through a network that sometimes drops things. Count what the client sees against what really happened.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
call charge():
    send request              may be lost
    server charges the card   server may crash first
    send reply                may be lost
    if no reply in time:
        report "timeout"      true state: unknown
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import Counter


def call_charge(rng: random.Random) -> tuple[str, bool]:
    """One remote call. Returns (what the client sees, was the card charged)."""
    if rng.random() < 0.10:
        return "timeout", False  # request lost on the way
    if rng.random() < 0.05:
        return "timeout", False  # server crashed before charging
    charged = True  # the side effect happens here
    if rng.random() < 0.10:
        return "timeout", charged  # reply lost on the way back
    return "ok", charged


if __name__ == "__main__":
    rng = random.Random(7)
    seen = Counter(call_charge(rng) for _ in range(10_000))
    for (result, charged), count in sorted(seen.items()):
        truth = "charged" if charged else "not charged"
        print(f"client sees {result:8} card {truth:12} {count:5}")
    timeouts = seen["timeout", True] + seen["timeout", False]
    share = seen["timeout", True] / timeouts
    print(f"of {timeouts} timeouts, {share:.0%} had charged the card")
```

</div>
</div>

Output:

```text
client sees ok       card charged       7734
client sees timeout  card not charged   1425
client sees timeout  card charged        841
of 2266 timeouts, 37% had charged the card
```

Roughly four in ten timeouts hide a successful charge. A client that treats timeout as "failed" and a client that treats it as "worked" are both wrong a large part of the time.

## Where it shows up

- **Every timeout in your code.** HTTP clients, database drivers and message consumers all face the four-way ambiguity above.
- **Long pauses.** Some language runtimes freeze the whole program while they reclaim unused memory, and such a garbage collection pause can last seconds. A healthy node then misses its heartbeats, the regular "I am alive" messages it sends. The cluster declares it dead, and then it wakes up and carries on as if nothing happened. The page on [locks and leases](/distributed-systems/consensus/locks-and-leases/) deals with the damage.
- **Partitions in real networks.** In October 2018 a 43-second loss of connectivity between two GitHub data centers led to more than 24 hours of degraded service, because the two sides had each accepted writes the other never saw.
- **Health checks.** A load balancer removing a slow server is a failure detector making a guess.

## The paper

The two generals appear where Gray explains why committing a transaction across machines is hard.

{% include paper.html id="gray-1978" %}

## Limits

- **You cannot build a perfect failure detector.** Every choice of timeout trades false alarms against slow detection.
- **Certainty is not available.** The two generals result means "both sides know, and know that the other knows" cannot be reached over a lossy link. Designs that need it are wrong.
- **The models are simplifications.** Real machines also corrupt data on disk, run out of memory and suffer slow disks. "Crash or pause" covers most cases, not all.
- **Safe during chaos has a cost.** Protocols that never do the wrong thing under partition sometimes have to do nothing at all. The page on [CAP](/distributed-systems/replication/cap-and-pacelc/) makes that precise.

## Check yourself

<details class="check">
<summary>Your call to a remote service times out. A colleague suggests doubling the timeout so you can be sure the call failed. Why doesn't that work?</summary>
<p>No timeout length separates "slow" from "dead" or "request lost" from "reply lost". A longer timeout lowers the number of false alarms but never gives certainty, and it makes real failures slower to notice.</p>
</details>

<details class="check">
<summary>A process is paused for 15 seconds by its garbage collector. From its own point of view, what happened?</summary>
<p>Nothing. It executes one instruction, then the next, with no sign of the gap unless it checks a clock. Meanwhile the rest of the system may have declared it dead and replaced it.</p>
</details>

<details class="check">
<summary>Which promise may an algorithm postpone during a partition: safety or liveness? Give an example of each for a system that elects a leader.</summary>
<p>Liveness may be postponed. Safety: there are never two leaders at once. Liveness: a leader is eventually elected. During a partition the system may go without a leader for a while, but it must never have two.</p>
</details>

<details class="check">
<summary>A client sends a request and the network loses 1% of messages in each direction. Of the calls that time out, roughly what share did the work happen for?</summary>
<p>About half. The request is lost 1% of the time, with no work done. Of the 99% that arrive, the reply is lost about 1% of the time, with the work done. The two kinds of timeout are nearly equally likely, which is why "it timed out, so it failed" is wrong about half the time.</p>
</details>

<details class="check">
<summary>Two generals agree to exchange confirmations until each has received five. Does that make a coordinated attack safe? Which message breaks it?</summary>
<p>No. Take the very last message in any run of the protocol. Its sender must act the same way whether or not it arrives, since it gets no reply. So the receiver's decision cannot depend on it either, or the two could differ. The message carries nothing, and the same argument then applies to the one before. More rounds raise confidence. They never produce certainty.</p>
</details>
