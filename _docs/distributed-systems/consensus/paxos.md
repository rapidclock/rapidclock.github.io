---
title: "Paxos: Agreeing on One Value"
description: Derive Paxos by fixing a voting scheme three times. Each broken version produces two winners in a run you can trace by hand, and each fix becomes one rule of the algorithm. Then build it and break it the same three ways.
kind: concept
level: Advanced
time: 30 min
prereqs:
  - /distributed-systems/consensus/the-problem/
next:
  - /distributed-systems/consensus/replicated-log/
  - /distributed-systems/consensus/raft-leader-election/
papers:
  - lamport-1998
  - lamport-2001
---

## The problem

The [last page](/distributed-systems/consensus/the-problem/) ended with a voting scheme that almost worked. Three servers vote, and a value wins once two of them have accepted it. It had two flaws that pull in opposite directions.

- If each server keeps the first value it hears, three rivals can get one vote each, and the system is stuck forever.
- If servers may change their vote to break the tie, a value that two of them had accepted can be replaced, and the system can announce two different winners.

**Paxos** takes the second road. Servers may change their votes, so the system never gets permanently stuck, and yet **once a value has won, no other value can ever win**. Those two statements sound incompatible. This page makes them compatible one repair at a time, and every repair turns out to be one rule of the algorithm.

Paxos is short. The whole of it is two requests, their replies, and three `if` statements. It has a reputation for being hard because it is usually presented finished, and a finished Paxos gives no hint of why each rule is there. So this page builds it by breaking it.

## Building the idea

### Step 1: The cast, and what "chosen" means

- **Proposers** suggest values. This page has two: P1 wants `red`, P2 wants `blue`.
- **Acceptors** vote and remember. They are the system's memory. This page has three: a1, a2, a3.

A proposer may fail to reach every acceptor, so each attempt talks to some majority: P1 usually reaches a1 and a2, and P2 usually reaches a2 and a3. Notice that **a2 is in both**. Any two majorities share at least one acceptor, and everything below rests on that.

A value is **chosen** when a majority of acceptors has accepted it in the same attempt. Chosen is a fact about the acceptors as a group. It becomes true at the instant the second acceptor says yes, and at that instant possibly nobody knows it. The goal: at most one value is ever chosen.

(The papers add a third role, learners, who find out what was chosen. They take no part in deciding, so they wait until the end of this page.)

### Step 2: Let acceptors change their minds, and watch it break

To let acceptors change their vote without chaos, number the attempts. Each attempt carries a **ballot number** (the papers say proposal number), unique to it, and a higher ballot outranks a lower one. First rule, the simplest that avoids getting stuck: *an acceptor accepts any proposal with a higher ballot than the one it holds*.

Run it. Each row shows what the three acceptors hold after the event.

| Event | a1 | a2 | a3 | Chosen so far |
| --- | --- | --- | --- | --- |
| P1 sends `accept(1, red)` to a1, a2 | 1:&nbsp;red | 1:&nbsp;red | | **red** |
| P2 sends `accept(2, blue)` to a2, a3 | 1:&nbsp;red | 2:&nbsp;blue | 2:&nbsp;blue | **red, then blue** |

Two winners. Anyone who asked a1 and a2 after the first row was told red had won, and anyone who asks a2 and a3 now is told blue.

P2 did nothing malicious. It overwrote a decision because it did not know one existed. But a2 knew.

### Step 3: Ask before you propose

So a proposer should ask first. Before proposing, it asks a majority: "what have you already accepted?" If anyone reports a value, the proposer gives up its own and proposes that one.

| Event | a1 | a2 | a3 | Chosen so far |
| --- | --- | --- | --- | --- |
| P1 asks a1, a2: nothing accepted. Sends `accept(1, red)` | 1:&nbsp;red | 1:&nbsp;red | | **red** |
| P2 asks a2, a3. a2 reports `(1, red)` | 1:&nbsp;red | 1:&nbsp;red | | red |
| P2 gives up blue, sends `accept(2, red)` | 1:&nbsp;red | 2:&nbsp;red | 2:&nbsp;red | red |

This is where majorities pay off. If a value was chosen, a majority holds it. P2 asked a majority. The two overlap, so P2 is certain to hear about it. P2 has stopped being a rival and become a helper that finishes the earlier attempt.

It looks done. It is not.

### Step 4: The answer goes stale

Asking and proposing are two separate steps, and things happen in between. Suppose P2's question arrives just before P1's accept messages do.

| Event | a1 | a2 | a3 | Chosen so far |
| --- | --- | --- | --- | --- |
| P1 asks a1, a2: nothing accepted | | | | |
| P2 asks a2, a3: nothing accepted | | | | |
| P1's `accept(1, red)` arrives at a1, a2 | 1:&nbsp;red | 1:&nbsp;red | | **red** |
| P2, told "nothing accepted", sends `accept(2, blue)` | 1:&nbsp;red | 2:&nbsp;blue | 2:&nbsp;blue | **red, then blue** |

Two winners again. P2 followed the rule. The answer it got was true when given and false by the time P2 acted on it.

If you have read [Threads and Race Conditions](/distributed-systems/concurrency/threads-and-races/), you have seen this exact bug: check-then-act. P2 checked ("has anything been accepted?") and then acted ("propose blue") with nothing holding the answer still in between.

### Step 5: Turn the answer into a promise

On one machine you would fix check-then-act with a lock. There are no locks here, but the acceptor can do something close: when it answers the question, it also commits to keeping the answer true.

The question becomes **prepare(n)**, where `n` is the asker's ballot, and it asks two things at once:

1. "Tell me what you have accepted so far."
2. "**Promise** never to accept anything with a ballot below `n` from now on."

An acceptor agrees if `n` is higher than any ballot it has already promised. Run the race again:

| Event | a1 | a2 | a3 | Chosen so far |
| --- | --- | --- | --- | --- |
| P1 sends `prepare(1)` to a1, a2: both promise | promised&nbsp;1 | promised&nbsp;1 | | |
| P2 sends `prepare(2)` to a2, a3: both promise, nothing accepted | promised&nbsp;1 | promised&nbsp;2 | promised&nbsp;2 | |
| P1's `accept(1, red)` arrives | 1:&nbsp;red | **refuses** | | |
| P2's `accept(2, blue)` arrives | 1:&nbsp;red | 2:&nbsp;blue | 2:&nbsp;blue | **blue** |

a2 turned P1 away, because ballot 1 is below its promise of 2. Red sits on one acceptor, which is not a majority. More than that: red can now never be chosen under ballot 1, because a2 and a3 have both promised to refuse ballot 1, and no majority exists without one of them.

That is what the promise buys. **Once a majority has promised `n`, the story of every ballot below `n` is frozen.** Whatever the proposer heard about the past stays true, because the acceptors that told it have closed the past.

### Step 6: When the answers disagree, take the highest ballot

One case is left. P1 is still running. It comes back with ballot 3 and sends `prepare(3)` to a1 and a2.

- a1 reports `(1, red)`.
- a2 reports `(2, blue)`.

Two different values. Which must P1 propose? You know from the table that blue was chosen, but P1 does not have the table. It has two reports, and neither says "chosen". The rule is: **propose the value with the highest ballot**, here blue. The reason is the deepest idea in Paxos, and it takes three sentences.

Could red have been chosen under ballot 1? Whoever ran ballot 2 sent a `prepare` to a majority before proposing anything, and if red had been chosen that majority would have reported it, and ballot 2 would have carried red. Ballot 2 carried blue. So red was not chosen, and by Step 5 it never will be.

Read that again as a general statement. **A proposal with ballot `n` is a certificate that nothing different was chosen below `n`**, because its proposer already did this check. So the highest-ballot report vouches for the whole history beneath it. Every lower report is either the same value or provably dead. P1 does not need to know what happened. It only needs the highest ballot it was shown.

Could something have been chosen *above* the highest report, between ballot 2 and P1's ballot 3? No. A value chosen there would sit on a majority, that majority overlaps the one P1 asked, and the shared acceptor would have reported it.

So P1, which wanted red, proposes blue with ballot 3. Blue is accepted again. The decision stands, and now P1 knows it too.

### Step 7: The whole algorithm

You have now derived all of it.

```text
proposer                              acceptors (a majority)
   |---- prepare(n) ------------------->|   phase 1
   |<--- promise(n, accepted or none) --|
   |
   |  value = the reported value with the highest ballot,
   |          or my own if nothing was reported
   |
   |---- accept(n, value) ------------->|   phase 2
   |<--- accepted(n) -------------------|
```

- **An acceptor** promises `prepare(n)` if `n` is higher than anything it has promised, and reports what it has accepted. It accepts `accept(n, v)` unless it has since promised something higher.
- **A proposer** needs promises from a majority, then applies the rule of Step 6, then needs accepts from a majority.

Each rule exists because of one of the runs above:

| Remove this | And this run produces two winners |
| --- | --- |
| Asking a majority first | Step 2 |
| The promise that comes with the answer | Step 4 |
| "Adopt the highest-ballot value" | Step 6, with P1 proposing red at ballot 3 |

One more rule comes from the machines, not the logic. An acceptor must write its promise and its accepted value to disk **before** it replies. An acceptor that crashes, restarts with an empty memory and accepts an old ballot has broken a promise that some proposer is relying on, and Step 4 is back.

### Step 8: The price is progress

Promises shut out older ballots. Two proposers can use that against each other without meaning to.

P1 prepares with ballot 1. Before its accept arrives, P2 prepares with ballot 2, so P1's accept is refused. P1 retries with ballot 3, which arrives before P2's accept and shuts out ballot 2. P2 retries with 4. This can continue for as long as the timing stays unlucky.

Nothing unsafe happens. No value is chosen, so no two values are chosen. The system has traded getting stuck forever on a split vote for possibly spinning under bad timing, and that is the [FLP result](/distributed-systems/consensus/the-problem/) showing through: when messages can be delayed without limit and even one machine may crash, no deterministic algorithm can guarantee that it always agrees and always finishes.

The practical cure is to make duels rare. Proposers wait a random time before retrying, or the system picks one proposer to do all the proposing, a leader. A leader is an optimisation for progress. **Safety never depends on there being only one**, and that is why Paxos stays correct when two machines each believe they are the leader. The [next page](/distributed-systems/consensus/replicated-log/) builds on this.

## What people get wrong

- **"Accepted means chosen."** One acceptor holding a value means nothing yet. Chosen needs a majority under the same ballot.
- **"Chosen means someone knows."** A value is chosen the moment the second acceptor writes it down. The proposer may have crashed by then. The decision is still final, and the next proposer to ask a majority will find it and finish the job.
- **"A promise is a vote for a value."** A promise is about a number. It says "nothing older than `n`", and mentions no value at all. The vote is the accept.
- **"The highest ballot wins."** The highest ballot wins the right to propose. What it proposes is often its rival's value, as P1 found out. Ballots put attempts in order. They say nothing about which value is better.
- **"An acceptor never changes what it accepted."** It does. a1 held red and later accepted blue. What can never change is the chosen value, and that is a property of majorities, not of any one acceptor.
- **"Paxos needs a leader, or timeouts, or clocks, to be correct."** Those help it finish. Correctness needs none of them. No rule in Step 7 mentions time.

## Try it yourself

{% include viz.html type="paxos" %}

Two proposers on the left, three acceptors on the right. Each acceptor shows its promised ballot and its accepted `(ballot, value)`. This is the finished algorithm, so every run is safe. The scenarios are the runs from the steps above.

1. Run **One proposer**. Watch the two phases, and the moment red is chosen: it is when the second acceptor accepts, before P1 hears anything back.
2. Run **Late rival**. This is Step 3: P2 starts after red is chosen, hears about it in a promise, and proposes red in place of blue.
3. Run **Close race**. This is Step 5: P2's prepare slips in between P1's two phases. Stop at the frame where a2 refuses `accept(1, red)`, and say why it must.
4. Run **Crash mid-accept**. This is Step 6. Step slowly through P1's return and its two conflicting reports.
5. Run **Duel** and watch the ballots climb with nothing chosen. Then turn on **random backoff**.
6. In any scenario, press **Drop next message** at any step, as often as you like. Try to make two values chosen. You will not manage it, and working out why each attempt fails is the best exercise on this page.

## Build it by hand

You will build single-value Paxos in about 60 lines: an acceptor with two methods, a proposer as two functions (one per phase, so that you can interleave two proposers by hand), and a checker that looks over every acceptor's shoulder and reports which values have been chosen. Then you will replay the runs from Steps 3 to 8, and break the algorithm in the three ways the steps did.

### Build 1: What an acceptor remembers

An acceptor needs two facts and nothing else.

```python
Accepted = tuple[int, str]  # (ballot, value)


@dataclass
class Acceptor:
    name: str
    promised: int = 0
    accepted: Accepted | None = None
```

`promised` is the highest ballot it has promised to respect. `accepted` is the last proposal it accepted, as a `(ballot, value)` pair, or `None`. In a real system both are written to disk before any reply is sent.

### Build 2: Phase 1, the promise

```python
    def prepare(self, ballot: int) -> tuple[bool, Accepted | None]:
        if ballot > self.promised:
            self.promised = ballot  # the promise: nothing older from now on
            return True, self.accepted
        return False, None
```

This is Step 5 in four lines. On success the acceptor raises `promised`, which shuts out every older ballot from now on, and returns what it has accepted so far. That return value is how news of an earlier attempt reaches the new proposer.

### Build 3: Phase 2, the accept

```python
    def accept(self, ballot: int, value: str) -> bool:
        if ballot >= self.promised:
            self.promised = ballot
            self.accepted = (ballot, value)
            return True
        return False
```

Note `>=` here and `>` in `prepare`. An acceptor must accept the very ballot it promised, so equal is allowed. It refuses only when it has since promised something higher.

### Build 4: An observer that knows what was chosen

No participant in Paxos can see the whole system. A test can. `votes` records every accept that ever succeeded, and `chosen` reports each value that reached a majority under a single ballot.

```python
votes: dict[Accepted, set[str]] = {}  # every accept ever made: (ballot, value) -> who


def chosen() -> list[str]:
    """Values that a majority (2 of 3) accepted under one ballot. Safe means never more than one."""
    return sorted({value for (_, value), who in votes.items() if len(who) >= 2})
```

`chosen()` is the safety property written as code. **If it ever returns two values, the algorithm is broken.** It keeps history on purpose: an acceptor that held red and later took blue still counts toward red's total under the old ballot, because red may have been announced as the winner in between.

### Build 5: The proposer, one phase at a time

```python
def phase1(who: str, ballot: int, wanted: str, quorum: list[Acceptor]) -> str | None:
    """Ask a majority. Returns the value this ballot must carry, or None if refused."""
    replies = [a.prepare(ballot) for a in quorum]
    if not all(ok for ok, _ in replies):
        print(f"  {who} prepare({ballot}): refused, must retry with a higher ballot")
        return None
    seen = [accepted for _, accepted in replies if accepted is not None]
    value = max(seen)[1] if seen else wanted  # the rule that makes Paxos safe
    note = f"free to propose {value}" if not seen else f"heard {seen}, must propose {value}"
    print(f"  {who} prepare({ballot}): {note}")
    return value
```

`quorum` is the majority this proposer can reach. If any of them refuses, someone with a higher ballot is active and this attempt is over.

The line with the comment is Step 6. `seen` holds every `(ballot, value)` the promises reported. If it is empty the proposer may use its own value. Otherwise it must use the value with the highest ballot, and `max` on tuples compares ballots first, so `max(seen)[1]` is exactly that.

```python
def phase2(who: str, ballot: int, value: str, reach: list[Acceptor]) -> None:
    """Send accept to the acceptors in `reach` and record who takes it."""
    took = [a.name for a in reach if a.accept(ballot, value)]
    votes.setdefault((ballot, value), set()).update(took)
    print(f"  {who} accept({ballot}, {value}): taken by {took or 'nobody'}")


def attempt(who: str, ballot: int, wanted: str, quorum: list[Acceptor], reach: list[Acceptor] | None = None) -> None:
    """Both phases back to back. `reach` limits how far the accept message gets before a crash."""
    value = phase1(who, ballot, wanted, quorum)
    if value is not None:
        phase2(who, ballot, value, quorum if reach is None else reach)
```

`phase2` sends the accept to the acceptors in `reach`, which lets a test deliver it to fewer acceptors than the proposer intended, as if the proposer had crashed partway. `attempt` runs both phases with nothing in between. To interleave two proposers you call `phase1` and `phase2` yourself.

### Build 6: Four runs

```python
def fresh() -> list[Acceptor]:
    votes.clear()
    return [Acceptor("a1"), Acceptor("a2"), Acceptor("a3")]
```

```python
print("Late rival:")
a1, a2, a3 = fresh()
attempt("P1", 1, "red", [a1, a2])
attempt("P2", 2, "blue", [a2, a3])
print("  chosen:", chosen())

print("Close race:")
a1, a2, a3 = fresh()
phase1("P1", 1, "red", [a1, a2])
phase1("P2", 2, "blue", [a2, a3])  # P2 asks before P1's accepts arrive
phase2("P1", 1, "red", [a1, a2])
phase2("P2", 2, "blue", [a2, a3])
print("  chosen:", chosen())

print("Crash mid-accept:")
a1, a2, a3 = fresh()
attempt("P1", 1, "red", [a1, a2], reach=[a1])  # P1 crashes after reaching a1
attempt("P2", 2, "blue", [a2, a3])
attempt("P1", 3, "red", [a1, a2])  # P1 is back and still wants red
print("  chosen:", chosen())

print("Duel:")
a1, a2, a3 = fresh()
phase1("P1", 1, "red", [a1, a2])
phase1("P2", 2, "blue", [a1, a2])  # shuts out ballot 1
phase2("P1", 1, "red", [a1, a2])
phase1("P1", 3, "red", [a1, a2])  # shuts out ballot 2
phase2("P2", 2, "blue", [a1, a2])
print("  chosen:", chosen())
```

`fresh()` gives three new acceptors and an empty record. **Late rival** is Step 3. **Close race** is Step 5, with the two `phase1` calls made before either `phase2`. **Crash mid-accept** is Step 6: P1's accept reaches only a1, and P1 comes back later with ballot 3. **Duel** is Step 8.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
Late rival:
  P1 prepare(1): free to propose red
  P1 accept(1, red): taken by ['a1', 'a2']
  P2 prepare(2): heard [(1, 'red')], must propose red
  P2 accept(2, red): taken by ['a2', 'a3']
  chosen: ['red']
Close race:
  P1 prepare(1): free to propose red
  P2 prepare(2): free to propose blue
  P1 accept(1, red): taken by ['a1']
  P2 accept(2, blue): taken by ['a2', 'a3']
  chosen: ['blue']
Crash mid-accept:
  P1 prepare(1): free to propose red
  P1 accept(1, red): taken by ['a1']
  P2 prepare(2): free to propose blue
  P2 accept(2, blue): taken by ['a2', 'a3']
  P1 prepare(3): heard [(1, 'red'), (2, 'blue')], must propose blue
  P1 accept(3, blue): taken by ['a1', 'a2']
  chosen: ['blue']
Duel:
  P1 prepare(1): free to propose red
  P2 prepare(2): free to propose blue
  P1 accept(1, red): taken by nobody
  P1 prepare(3): free to propose red
  P2 accept(2, blue): taken by nobody
  chosen: []
```

- Late rival: P2 wanted blue and proposed red.
- Close race: P1's accept is taken by a1 only. That is a2 keeping its promise.
- Crash mid-accept: P1 hears both `(1, red)` and `(2, blue)` and must propose blue.
- Duel: every accept is taken by nobody, and nothing is chosen.
- Every `chosen` line holds at most one value.

Now break it three ways, one for each rule in the table of Step 7. Restore the program between experiments.

**Break 1: drop the promise.** In `prepare`, delete the line `self.promised = ballot`. The acceptor still answers the question and no longer commits to the answer. Close race now ends:

```text
  P1 accept(1, red): taken by ['a1', 'a2']
  P2 accept(2, blue): taken by ['a2', 'a3']
  chosen: ['blue', 'red']
```

That is Step 4 exactly: a2 told P2 "nothing accepted" and then accepted red.

**Break 2: ignore what you heard.** In `phase1`, change the commented line to `value = wanted`. Crash mid-accept now ends:

```text
  P1 accept(3, red): taken by ['a1', 'a2']
  chosen: ['blue', 'red']
```

**Break 3: adopt the wrong report.** Change `max(seen)` to `min(seen)`, so that the proposer adopts the lowest ballot it hears. Crash mid-accept ends the same way, with both values chosen. P1 adopted `(1, red)`, the report that Step 6 showed to be dead.

Each rule, removed alone, produces two winners in a run you can follow line by line.

### Take it further

1. Make ballots unique across proposers. Two proposers must never use the same number, so build each ballot as `(round, proposer_id)` and compare them as tuples.
2. Replace the direct method calls with messages in a queue that a seeded random generator may delay, reorder or drop. Run a thousand seeds with two competing proposers and assert `len(chosen()) <= 1` after every delivery. Then apply each of the three breaks and find the first seed that fails.
3. Add a retry loop with random backoff to the proposer, and measure how many rounds a duel lasts with and without it.
4. Give acceptors a `save()` and `load()` to a file, then crash and restart them mid-run. Delete the save from `prepare` and find a run where two values get chosen.
5. Add a learner. How can a node that missed everything find out what was chosen without becoming a proposer? What must it ask, and of how many acceptors?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
acceptor state (on disk): promised, accepted = (ballot, value) or none

on prepare(n):
    if n > promised:
        promised = n
        reply promise(accepted)
    else: reply no

on accept(n, v):
    if n >= promised:
        promised = n
        accepted = (n, v)
        reply accepted
    else: reply no

proposer, to propose v:
    n = a ballot higher than any I have used or seen
    send prepare(n) to all; wait for promises from a majority
    if any promise carries an accepted value:
        v = the one with the highest ballot
    send accept(n, v) to all
    if a majority replies accepted: v is chosen
    otherwise: wait a random time and start again
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass

Accepted = tuple[int, str]  # (ballot, value)


@dataclass
class Acceptor:
    name: str
    promised: int = 0
    accepted: Accepted | None = None

    def prepare(self, ballot: int) -> tuple[bool, Accepted | None]:
        if ballot > self.promised:
            self.promised = ballot  # the promise: nothing older from now on
            return True, self.accepted
        return False, None

    def accept(self, ballot: int, value: str) -> bool:
        if ballot >= self.promised:
            self.promised = ballot
            self.accepted = (ballot, value)
            return True
        return False


votes: dict[Accepted, set[str]] = {}  # every accept ever made: (ballot, value) -> who


def chosen() -> list[str]:
    """Values that a majority (2 of 3) accepted under one ballot. Safe means never more than one."""
    return sorted({value for (_, value), who in votes.items() if len(who) >= 2})


def phase1(who: str, ballot: int, wanted: str, quorum: list[Acceptor]) -> str | None:
    """Ask a majority. Returns the value this ballot must carry, or None if refused."""
    replies = [a.prepare(ballot) for a in quorum]
    if not all(ok for ok, _ in replies):
        print(f"  {who} prepare({ballot}): refused, must retry with a higher ballot")
        return None
    seen = [accepted for _, accepted in replies if accepted is not None]
    value = max(seen)[1] if seen else wanted  # the rule that makes Paxos safe
    note = f"free to propose {value}" if not seen else f"heard {seen}, must propose {value}"
    print(f"  {who} prepare({ballot}): {note}")
    return value


def phase2(who: str, ballot: int, value: str, reach: list[Acceptor]) -> None:
    """Send accept to the acceptors in `reach` and record who takes it."""
    took = [a.name for a in reach if a.accept(ballot, value)]
    votes.setdefault((ballot, value), set()).update(took)
    print(f"  {who} accept({ballot}, {value}): taken by {took or 'nobody'}")


def attempt(who: str, ballot: int, wanted: str, quorum: list[Acceptor], reach: list[Acceptor] | None = None) -> None:
    """Both phases back to back. `reach` limits how far the accept message gets before a crash."""
    value = phase1(who, ballot, wanted, quorum)
    if value is not None:
        phase2(who, ballot, value, quorum if reach is None else reach)


def fresh() -> list[Acceptor]:
    votes.clear()
    return [Acceptor("a1"), Acceptor("a2"), Acceptor("a3")]


if __name__ == "__main__":
    print("Late rival:")
    a1, a2, a3 = fresh()
    attempt("P1", 1, "red", [a1, a2])
    attempt("P2", 2, "blue", [a2, a3])
    print("  chosen:", chosen())

    print("Close race:")
    a1, a2, a3 = fresh()
    phase1("P1", 1, "red", [a1, a2])
    phase1("P2", 2, "blue", [a2, a3])  # P2 asks before P1's accepts arrive
    phase2("P1", 1, "red", [a1, a2])
    phase2("P2", 2, "blue", [a2, a3])
    print("  chosen:", chosen())

    print("Crash mid-accept:")
    a1, a2, a3 = fresh()
    attempt("P1", 1, "red", [a1, a2], reach=[a1])  # P1 crashes after reaching a1
    attempt("P2", 2, "blue", [a2, a3])
    attempt("P1", 3, "red", [a1, a2])  # P1 is back and still wants red
    print("  chosen:", chosen())

    print("Duel:")
    a1, a2, a3 = fresh()
    phase1("P1", 1, "red", [a1, a2])
    phase1("P2", 2, "blue", [a1, a2])  # shuts out ballot 1
    phase2("P1", 1, "red", [a1, a2])
    phase1("P1", 3, "red", [a1, a2])  # shuts out ballot 2
    phase2("P2", 2, "blue", [a1, a2])
    print("  chosen:", chosen())
```

</div>
</div>

Output:

```text
Late rival:
  P1 prepare(1): free to propose red
  P1 accept(1, red): taken by ['a1', 'a2']
  P2 prepare(2): heard [(1, 'red')], must propose red
  P2 accept(2, red): taken by ['a2', 'a3']
  chosen: ['red']
Close race:
  P1 prepare(1): free to propose red
  P2 prepare(2): free to propose blue
  P1 accept(1, red): taken by ['a1']
  P2 accept(2, blue): taken by ['a2', 'a3']
  chosen: ['blue']
Crash mid-accept:
  P1 prepare(1): free to propose red
  P1 accept(1, red): taken by ['a1']
  P2 prepare(2): free to propose blue
  P2 accept(2, blue): taken by ['a2', 'a3']
  P1 prepare(3): heard [(1, 'red'), (2, 'blue')], must propose blue
  P1 accept(3, blue): taken by ['a1', 'a2']
  chosen: ['blue']
Duel:
  P1 prepare(1): free to propose red
  P2 prepare(2): free to propose blue
  P1 accept(1, red): taken by nobody
  P1 prepare(3): free to propose red
  P2 accept(2, blue): taken by nobody
  chosen: []
```

## Where it shows up

- **Google Chubby** and **Spanner** are built on Paxos. Chubby is the lock service the next pages discuss, and Spanner runs one Paxos group per slice of its data.
- **Apache Cassandra** uses Paxos for its "lightweight transactions" (`INSERT ... IF NOT EXISTS`): the one place where an otherwise leaderless database needs all replicas to agree on who was first.
- **Amazon DynamoDB** keeps each partition's replicas in agreement with a Paxos variant.
- **Ceph** monitors and **Microsoft Azure Storage** use Paxos to manage cluster state.
- **Raft** and **Viewstamped Replication** solve the same problem with the same core: numbered attempts, majorities, and a newcomer that must respect what earlier attempts may have decided. If you understand Step 6, you already understand the hardest rule in Raft.

## The papers

Lamport wrote the algorithm up twice. The first paper is the complete one and the second is the readable one.

{% include paper.html id="lamport-1998" %}

{% include paper.html id="lamport-2001" %}

Barbara Liskov and Brian Oki arrived at an equivalent protocol independently in 1988, called Viewstamped Replication. It comes up on the next page.

## Limits

- **It can stall.** Duelling proposers may prevent progress. Safety is never at risk, and a leader or random backoff restores progress.
- **It decides one value.** A database needs a sequence of them. Getting from one to many efficiently is the subject of the next page.
- **Disk writes are mandatory.** An acceptor that answers before its state is safely on disk can break agreement after a crash. The wait for the disk is also the main cost of each decision.
- **The paper leaves a lot out.** Changing the set of servers, trimming a log that grows for ever, serving reads and handling client retries are all left to the implementer. Google's engineers wrote a whole paper about that gap, discussed next.
- **It is hard to change safely.** The rules are few and each one is holding something up, as the three breaks showed. An optimisation that looks harmless can remove one.

## Check yourself

<details class="check">
<summary>A proposer receives promises from a1 and a2. a1 reports (3, "x") and a2 reports (5, "y"). Which value must it propose? Could "x" have been chosen?</summary>
<p>It must propose "y". And "x" cannot have been chosen under ballot 3: the proposer of ballot 5 asked a majority before proposing, and if "x" had been chosen it would have heard so and ballot 5 would carry "x". Ballot 5 carries "y", so "x" was not chosen and, because of the promises ballot 5 collected, never will be.</p>
</details>

<details class="check">
<summary>Why must phase 1 hear from a majority, and not from one acceptor?</summary>
<p>A chosen value lives on a majority. Only another majority is guaranteed to overlap it. A single acceptor might be the one that never saw the chosen value, and the proposer would then propose something else. That is the run in Step 2.</p>
</details>

<details class="check">
<summary>An acceptor promises ballot 7, crashes, and restarts with empty memory. It then accepts a proposal with ballot 4. Which step of this page has just been re-created?</summary>
<p>Step 4, the stale answer. The proposer of ballot 7 chose its value on the strength of that promise. With the promise forgotten, a value can be chosen under ballot 4 after ballot 7's proposer was told the past was closed, and two values can be chosen. This is why promises go to disk before the reply.</p>
</details>

<details class="check">
<summary>Two machines both believe they are the leader and both run the proposer code at once. What is the worst that can happen?</summary>
<p>A duel: they shut each other out and nothing is chosen for a while. Two different values cannot be chosen, because nothing in the safety argument assumes a single proposer. This is the main reason to build on Paxos or Raft instead of on "whoever holds the lock is the leader".</p>
</details>

<details class="check">
<summary>A proposer gets promises from a majority and none reports an accepted value. Is it certain that no value has been chosen?</summary>
<p>Yes, and it will stay that way for every lower ballot. A chosen value sits on a majority, which would overlap the one that just answered, and the shared acceptor would have reported it. And the promises just given prevent anything from being chosen under a lower ballot from now on. The proposer is free to propose its own value.</p>
</details>
