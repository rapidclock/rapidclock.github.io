---
title: "Paxos: Agreeing on One Value"
description: Derive Paxos by fixing a voting scheme three times. Each broken version produces two winners in a run you can trace by hand, and each fix becomes one rule of the algorithm. Then build it and break it the same three ways.
kind: concept
level: Advanced
time: 80 min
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

To let acceptors change their vote without chaos, number the attempts. Each attempt carries a **ballot number** (the papers say proposal number), and a higher ballot outranks a lower one. No two attempts may share a number. That is easy to arrange: with two proposers, one uses the odd numbers and the other the even ones. (You know this kind of number. The *epoch* of a [leader](/distributed-systems/replication/leader-follower/) is the same thing: it only goes up, and whoever has seen the higher one refuses the lower one.) First rule, the simplest that avoids getting stuck: *an acceptor accepts any proposal with a higher ballot than the one it holds*.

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

Could red have been chosen under ballot 1? Whoever ran ballot 2 sent a `prepare` to a majority before proposing anything, and if red had been chosen that majority would have reported it, and ballot 2 would have carried red. Ballot 2 carried blue. So red was not chosen under ballot 1, and by Step 5 it can't be chosen under that number any more.

Read that again as a general statement. **A proposal with ballot `n` is a certificate that nothing different was chosen below `n`**, because its proposer already did this check. So the highest-ballot report vouches for the whole history beneath it. Every lower report is either the same value, or a value that was not chosen under any number below `n`. P1 does not need to know what happened. It only needs the highest ballot it was shown.

Could something have been chosen *above* the highest report, but below P1's own ballot? With 2 and 3 there is no room between them. But suppose P1 comes back with ballot 7. A value chosen under 4, 5 or 6 would sit on a majority, that majority overlaps the one P1 asked, and the shared acceptor would have reported it. So the answer is no.

So P1, which wanted red, proposes blue with ballot 3. Blue is accepted again. The decision stands, and now P1 knows it too.

**"Not chosen" is not "dead".** It is tempting to read the rule as "the lower value has lost for good". It hasn't, and a run shows it. Here x reaches one acceptor and y reaches another, so neither is chosen. P3 hears both and would carry y, but it crashes. Then P1 asks a1 and a3, hears only x, and must carry it.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    print("The older value wins:")
    a1, a2, a3 = fresh()
    attempt("P1", 3, "x", [a1, a2], reach=[a1])  # x reaches only a1
    attempt("P2", 5, "y", [a2, a3], reach=[a2])  # y reaches only a2
    phase1("P3", 6, "z", [a1, a2])  # P3 hears both, and crashes
    attempt("P1", 7, "w", [a1, a3])  # P1 hears only a1 and a3
    print("  chosen:", chosen())
```

```text
The older value wins:
  P1 prepare(3): free to propose x
  P1 accept(3, x): taken by ['a1']
  P2 prepare(5): free to propose y
  P2 accept(5, y): taken by ['a2']
  P3 prepare(6): heard [(3, 'x'), (5, 'y')], must propose y
  P1 prepare(7): heard [(3, 'x')], must propose x
  P1 accept(7, x): taken by ['a1', 'a3']
  chosen: ['x']
```

The older value won under a new number, although a newer one existed, and nobody was lied to: y was never on a majority, so no one was ever told "y". In Step 6's own run red really is finished, but the reason is that *blue was chosen*, and every later proposer will meet blue. The rule never says which value deserves to win. It says one thing only: **if anything has been chosen, it is the value of the highest report you were shown.** As long as nothing has been chosen, any value that still sits on an acceptor may be the one.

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

- **An acceptor** promises `prepare(n)` if `n` is higher than anything it has promised, and reports what it has accepted. (If it refuses, a friendly acceptor adds the number it has promised, so that the proposer knows how high it has to go.) It accepts `accept(n, v)` unless it has since promised something higher.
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
from dataclasses import dataclass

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
def phase2(who: str, ballot: int, value: str, reach: list[Acceptor]) -> int:
    """Send accept to the acceptors in `reach`. Returns how many take it."""
    took = [a.name for a in reach if a.accept(ballot, value)]
    votes.setdefault((ballot, value), set()).update(took)
    print(f"  {who} accept({ballot}, {value}): taken by {took or 'nobody'}")
    return len(took)


def attempt(
    who: str,
    ballot: int,
    wanted: str,
    quorum: list[Acceptor],
    reach: list[Acceptor] | None = None,
) -> None:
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

**Break 3: adopt the wrong report.** Change `max(seen)` to `min(seen)`, so that the proposer adopts the lowest ballot it hears. Crash mid-accept ends the same way, with both values chosen. P1 adopted `(1, red)`, although the higher report said that something else may have been chosen since. Here it had been.

Each rule, removed alone, produces two winners in a run you can follow line by line.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **The same number twice.** Two proposers must never use the same ballot. Why not? Let both use 1. Each asks two of the three acceptors, one after the other, and then sends its value to the same two. Go through all nine choices of whom they ask, and for each one through all orders in which the messages of the two can arrive. Count the runs with two winners. Then change `>` to `>=` in `prepare` and count again. (None with `>`. With `>=`, 506 of 630)
2. **A network that loses and mixes up messages.** Replace the direct calls with messages that a random generator delays, reorders or drops. Run 1,000 seeds with two rivals and check after every step that at most one value is chosen. Then try each of the three breaks. This is the most valuable exercise on this page. The box below has a skeleton. (Correct: never two winners. "Take the lowest" fails in very few runs, so a short test would miss it)
3. **How long is a duel?** Two proposers begin 5 ms apart, and each phase takes 10 ms. After a refusal they try again at once, after 20 ms, or after a random time up to 20 ms. How many attempts until somebody wins? (At once: nobody ever does. With a pause: two or three attempts on average)
4. **A promise that is forgotten.** Save an acceptor's state to a file, and let a2 crash and restart between the two phases of the close race. Then leave out the saving in `prepare`. (With it: blue. Without it: blue and red)
5. **Find out what was chosen.** A server slept through everything. Can it ask the acceptors what they hold, and be sure? (Two with the same ballot are a proof. But a value can be chosen although no two of them show the same)

<details class="check" markdown="1">
<summary>A skeleton for exercise 2</summary>

The difficulty is that `phase1` on this page gets all replies at once. Over a network they arrive one by one, and some of them belong to an attempt that you gave up long ago. So the proposer becomes an object that remembers how far it is, and reacts to one message at a time.

```python
class Proposer:
    def start(self, send):
        """A new attempt: a higher ballot, forget all old replies, send prepare to all."""

    def handle(self, acceptor, message, send):
        """One reply has arrived."""
        # 1. Is it a reply to my current ballot? If not, ignore it.
        # 2. A promise: note it. With the second one, choose the value and send accept to all.
        # 3. An "accepted": count it. With the second one, I know the result.
```

The network is a list. In a loop, take a random message out of it. Throw it away in 15% of the cases, or deliver it and put the reply into the list. If the list is empty, or now and then by chance, call `start` on a proposer that is not finished. That is its timeout.

</details>

<details class="check" markdown="1">
<summary>Solution 1: the same number twice</summary>

```python
# Goes below the program from "In code".
from collections.abc import Iterator
from itertools import combinations


def proposer(ballot: int, wanted: str, quorum: list[Acceptor]) -> Iterator:
    """The same proposer as above, but it stops before each message."""
    replies = []
    for a in quorum:
        yield
        replies.append(a.prepare(ballot))
    if all(ok for ok, _ in replies):
        seen = [accepted for _, accepted in replies if accepted is not None]
        value = max(seen)[1] if seen else wanted
        for a in quorum:
            yield
            if a.accept(ballot, value):
                votes.setdefault((ballot, value), set()).add(a.name)


def explore(ballots: tuple, quorums: tuple, order: tuple = ()) -> tuple:
    """Go through every order of the messages: (how many, with two winners)."""
    acceptors, running = fresh(), {}
    for i, wanted in enumerate(("red", "blue")):
        quorum = [acceptors[n] for n in quorums[i]]
        running[i] = proposer(ballots[i], wanted, quorum)
        next(running[i])  # go to the first message
    for i in order:  # one message of proposer i arrives
        if next(running[i], "done") == "done":
            del running[i]
    if not running:
        return 1, int(len(chosen()) > 1)
    parts = [explore(ballots, quorums, (*order, i)) for i in list(running)]
    return sum(all_ for all_, _ in parts), sum(bad for _, bad in parts)


def careless(self: Acceptor, ballot: int) -> tuple[bool, Accepted | None]:
    if ballot >= self.promised:  # the page has > here
        self.promised = ballot
        return True, self.accepted
    return False, None


if __name__ == "__main__":
    pairs = list(combinations(range(3), 2))
    strict = Acceptor.prepare
    for prepare, sign in ((strict, "> "), (careless, ">=")):
        Acceptor.prepare = prepare
        for ballots in ((1, 2), (1, 1)):
            parts = [explore(ballots, (a, b)) for a in pairs for b in pairs]
            total, bad = (sum(column) for column in zip(*parts))
            print(f"{sign} and ballots {ballots}: {bad} of {total} go wrong")
```

```text
>  and ballots (1, 2): 0 of 388 go wrong
>  and ballots (1, 1): 0 of 188 go wrong
>= and ballots (1, 2): 0 of 388 go wrong
>= and ballots (1, 1): 506 of 630 go wrong
```

With `>` an acceptor promises each number only once, so two proposers with the same number can never both get a majority. The program is safe by that one character. With `>=` both may get it, and then an acceptor takes `(1, red)`, and another one `(1, blue)`, and "the highest ballot" does not mean anything any more.

You should not rely on the one character. Make the numbers unique: `(attempt, proposer)`, compared as a pair, is the trick from the [Lamport clock](/distributed-systems/time/lamport-clocks/). Or let one proposer use the odd numbers and the other the even ones.

</details>

<details class="check" markdown="1">
<summary>Solution 2: a network that loses and mixes up messages</summary>

```python
import random
from collections import Counter

Ballot = tuple[int, int]  # (attempt, proposer)


class NetAcceptor:
    def __init__(self, broken: int) -> None:
        self.promised, self.accepted, self.broken = (0, 0), None, broken

    def handle(self, kind: str, ballot: Ballot, value: str | None) -> tuple:
        if kind == "prepare" and ballot > self.promised:
            if self.broken != 1:
                self.promised = ballot
            return "promise", ballot, self.accepted
        if kind == "accept" and ballot >= self.promised:
            self.promised, self.accepted = ballot, (ballot, value)
            return "accepted", ballot, value
        return "no", ballot, None


class NetProposer:
    def __init__(self, me: int, wanted: str, broken: int) -> None:
        self.me, self.wanted, self.broken = me, wanted, broken
        self.attempt, self.result = 0, None

    def start(self) -> list[tuple]:
        self.attempt += 1
        self.ballot = (self.attempt, self.me)
        self.promises, self.yes, self.asking = {}, set(), True
        return [(self.me, n, "prepare", self.ballot, None) for n in range(3)]

    def handle(self, n: int, kind: str, ballot: Ballot, data) -> list[tuple]:
        if ballot != self.ballot or self.result:
            return []  # a late reply to an attempt that I gave up
        if kind == "promise" and self.asking:
            self.promises[n] = data
            if len(self.promises) == 2:
                self.asking = False
                seen = [a for a in self.promises.values() if a is not None]
                choose = min if self.broken == 3 else max
                use_own = self.broken == 2 or not seen
                value = self.wanted if use_own else choose(seen)[1]
                return [(self.me, n, "accept", ballot, value) for n in range(3)]
        if kind == "accepted":
            self.yes.add(n)
            if len(self.yes) == 2:
                self.result = data
        return []


def simulate(seed: int, broken: int) -> int:
    """Returns how many different values were chosen."""
    rng, took, winners = random.Random(seed), {}, set()
    acceptors = [NetAcceptor(broken) for _ in range(3)]
    proposers = [NetProposer(0, "red", broken), NetProposer(1, "blue", broken)]
    network = proposers[0].start() + proposers[1].start()
    for _ in range(400):
        waiting = [p for p in proposers if not p.result]
        if not waiting:
            break
        if not network or rng.random() < 0.03:  # a timeout
            network += rng.choice(waiting).start()
            continue
        who, n, kind, ballot, data = network.pop(rng.randrange(len(network)))
        if rng.random() < 0.15:
            continue  # lost
        if kind in ("prepare", "accept"):
            reply = acceptors[n].handle(kind, ballot, data)
            network.append((who, n, *reply))
            if reply[0] == "accepted":
                took.setdefault((ballot, data), set()).add(n)
                winners |= {data} if len(took[ballot, data]) == 2 else set()
        else:
            network += proposers[who].handle(n, kind, ballot, data)
    return len(winners)


if __name__ == "__main__":
    names = "correct", "no promise", "ignore what you heard", "take the lowest"
    for broken, name in enumerate(names):
        results = [simulate(seed, broken) for seed in range(1000)]
        bad = Counter(results)[2]
        first = results.index(2) if bad else "-"
        print(f"{name:22} two winners in {bad:3} of 1000, first seed: {first}")
```

```text
correct                two winners in   0 of 1000, first seed: -
no promise             two winners in 241 of 1000, first seed: 2
ignore what you heard  two winners in 1000 of 1000, first seed: 0
take the lowest        two winners in   6 of 1000, first seed: 237
```

The third mistake is the instructive one. After a hundred green runs you would have called it harmless. It needs three attempts that cross each other in one particular way. Rare mistakes in a protocol are not found by luck. They are found by thousands of seeds, and by the argument with the shared acceptor.

</details>

<details class="check" markdown="1">
<summary>Solution 3: how long is a duel?</summary>

```python
import random
from collections.abc import Callable


def duel(seed: int, wait: Callable[[random.Random], float]) -> int | None:
    """A phase takes 10 ms, P2 begins 5 ms after P1. Attempts until one wins."""
    rng, promised, ballot, attempts = random.Random(seed), 0, {}, 0
    events = [(0, "P1", "prepare"), (5, "P2", "prepare")]
    while attempts < 1000:
        events.sort()
        time, who, what = events.pop(0)
        if what == "prepare":
            attempts += 1
            ballot[who] = promised = promised + 1
            events.append((time + 10, who, "accept"))
        elif ballot[who] == promised:
            return attempts
        else:  # refused, so try again
            events.append((time + wait(rng), who, "prepare"))
    return None


if __name__ == "__main__":
    for name, wait in (
        ("at once", lambda rng: 0),
        ("after 20 ms", lambda rng: 20),
        ("after 0 to 20 ms, by chance", lambda rng: rng.uniform(0, 20)),
    ):
        results = [duel(seed, wait) for seed in range(1000)]
        if None in results:
            print(f"{name:28} no winner after 1000 attempts")
        else:
            average = sum(results) / len(results)
            print(f"{name:28} {average:.1f} on average, {max(results)} at most")
```

```text
at once                      no winner after 1000 attempts
after 20 ms                  2.0 on average, 2 at most
after 0 to 20 ms, by chance  2.4 on average, 8 at most
```

Whoever is refused and answers at once with a higher number shuts out the other one, who is just about to finish. A pause gives the other one the time to finish. That is all it takes.

The fixed pause does well here because the two began at different moments. If both are refused at the same moment and wait equally long, they meet again, and again. Chance protects against that. It is the jitter from the page about [retries](/distributed-systems/foundations/retries-and-idempotency/), and you will meet it again in Raft's election timeouts.

</details>

<details class="check" markdown="1">
<summary>Solution 4: a promise that is forgotten</summary>

```python
# Goes below the program from "In code".
import json
import tempfile
from pathlib import Path


class DiskAcceptor(Acceptor):
    folder = Path(tempfile.mkdtemp())
    careful = True

    def save(self) -> None:
        state = json.dumps([self.promised, self.accepted])
        (self.folder / self.name).write_text(state)

    def prepare(self, ballot: int) -> tuple[bool, Accepted | None]:
        answer = super().prepare(ballot)
        if self.careful:
            self.save()  # before the answer leaves the machine
        return answer

    def accept(self, ballot: int, value: str) -> bool:
        ok = super().accept(ballot, value)
        self.save()
        return ok


def restart(name: str) -> DiskAcceptor:
    new, file = DiskAcceptor(name), DiskAcceptor.folder / name
    if file.exists():
        new.promised, accepted = json.loads(file.read_text())
        new.accepted = tuple(accepted) if accepted else None
    return new


if __name__ == "__main__":
    for careful in (True, False):
        DiskAcceptor.careful = careful
        for file in DiskAcceptor.folder.iterdir():
            file.unlink()
        votes.clear()
        a1, a2, a3 = (DiskAcceptor(name) for name in ("a1", "a2", "a3"))
        print("saves the promise:", careful)
        phase1("P1", 1, "red", [a1, a2])
        phase1("P2", 2, "blue", [a2, a3])
        a2 = restart("a2")  # a2 crashes and comes back
        phase2("P1", 1, "red", [a1, a2])
        phase2("P2", 2, "blue", [a2, a3])
        print("  chosen:", chosen())
```

```text
saves the promise: True
  P1 prepare(1): free to propose red
  P2 prepare(2): free to propose blue
  P1 accept(1, red): taken by ['a1']
  P2 accept(2, blue): taken by ['a2', 'a3']
  chosen: ['blue']
saves the promise: False
  P1 prepare(1): free to propose red
  P2 prepare(2): free to propose blue
  P1 accept(1, red): taken by ['a1', 'a2']
  P2 accept(2, blue): taken by ['a2', 'a3']
  chosen: ['blue', 'red']
```

It is Break 1 again. A promise that is lost in a crash was never a promise. Therefore every system of this kind waits for the disk before it answers. (Writing the file as it is done here can leave half a file after a crash. The page about [Raft's log](/distributed-systems/consensus/raft-log-replication/) shows how to do it properly.)

</details>

<details class="check" markdown="1">
<summary>Solution 5: find out what was chosen</summary>

```python
# Goes below the program from "In code".
import contextlib
import io
import random


def ask(acceptors: list[Acceptor]) -> str | None:
    """Two acceptors with the same ballot are a proof."""
    seen = [a.accepted for a in acceptors if a.accepted]
    proof = [vote for vote in seen if seen.count(vote) >= 2]
    return proof[0][1] if proof else None


if __name__ == "__main__":
    known = unknown = 0
    for seed in range(5000):
        rng, acceptors = random.Random(seed), fresh()
        with contextlib.redirect_stdout(io.StringIO()):  # no printing here
            for ballot in range(1, rng.randint(3, 5)):
                quorum = rng.sample(acceptors, 2)
                reach = rng.sample(quorum, rng.randint(0, 2))  # may crash
                attempt("P", ballot, rng.choice(("red", "blue")), quorum, reach)
        if chosen():
            assert ask(acceptors) in (None, *chosen())
            known += ask(acceptors) is not None
            unknown += ask(acceptors) is None
    print(f"chosen, and all three acceptors show it: {known}")
    print(f"chosen, and they do not show it:         {unknown}")
```

```text
chosen, and all three acceptors show it: 2701
chosen, and they do not show it:         781
```

If two acceptors report the same ballot, the value is chosen, and that is certain. But the other direction does not hold. A value can be chosen under ballot 1, then ballot 2 with the same value reaches one of the two and stops. Now three acceptors show three different things, and the fact is still true.

So a learner that finds no proof has to *make* one: run both phases itself, with whatever value it hears. In practice you ask the leader, who knows, or the leader tells everybody.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
acceptor state (on disk): promised, accepted = (ballot, value) or none

on prepare(n):
    if n > promised:
        promised = n
        reply promise(accepted)
    else: reply no(promised)

on accept(n, v):
    if n >= promised:
        promised = n
        accepted = (n, v)
        reply accepted
    else: reply no(promised)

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


def phase2(who: str, ballot: int, value: str, reach: list[Acceptor]) -> int:
    """Send accept to the acceptors in `reach`. Returns how many take it."""
    took = [a.name for a in reach if a.accept(ballot, value)]
    votes.setdefault((ballot, value), set()).update(took)
    print(f"  {who} accept({ballot}, {value}): taken by {took or 'nobody'}")
    return len(took)


def attempt(
    who: str,
    ballot: int,
    wanted: str,
    quorum: list[Acceptor],
    reach: list[Acceptor] | None = None,
) -> None:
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

## At work: "create only if absent"

You will probably never write Paxos for a living. But you will need what it gives, and it has a plain name. **Whenever exactly one of several may win, you need "create this, but only if it is not there yet".** Claim a username. Become the leader. Be the one who runs the job tonight. Take seat 14.

Here is that operation, made of the pieces of this page. The third acceptor is dead the whole time.

```python
# Goes below the program from "In code".
ALL = 3  # how many acceptors there are, whether they answer or not


def create_if_absent(who: str, first_ballot: int, wanted: str, up: list[Acceptor]) -> str:
    """Returns the value that holds from now on. It may be somebody else's."""
    if len(up) <= ALL // 2:
        raise ConnectionError("no majority, so nothing can be decided")
    ballot = first_ballot
    while True:
        value = phase1(who, ballot, wanted, up)
        if value is not None and phase2(who, ballot, value, up) > ALL // 2:
            return value
        ballot += 2  # Ann takes the odd numbers and Bob the even ones


if __name__ == "__main__":
    a1, a2, a3 = fresh()
    print("The name 'sunny' belongs to", create_if_absent("Ann", 1, "Ann", [a1, a2]))
    print("The name 'sunny' belongs to", create_if_absent("Bob", 2, "Bob", [a1, a2]))
```

```text
  Ann prepare(1): free to propose Ann
  Ann accept(1, Ann): taken by ['a1', 'a2']
The name 'sunny' belongs to Ann
  Bob prepare(2): heard [(1, 'Ann'), (1, 'Ann')], must propose Ann
  Bob accept(2, Ann): taken by ['a1', 'a2']
The name 'sunny' belongs to Ann
```

Look at `ALL`. It counts the acceptors that *exist*, and not those that answer. This is a popular mistake. With five acceptors and a fixed "two are enough", Ann may win two of them and Bob two others, and the name has two owners.

Bob does not get an error message. He gets the *answer*, and it is Ann. That is worth copying in your own programs: let the loser find out who has won. For that, the value must fit one owner only. Two people who are both called Ann would both read "Ann" here and both believe that they have won, so at work the value is an account number and not a name. [More on this below](#it-is-there-already-is-it-mine).

One more thing about the loop. It tries the next ballot at once. Here that does no harm, because Ann and Bob call one after the other. Two programs that do it at the same moment can duel for ever, as [Step 8](#step-8-the-price-is-progress) showed. Real code waits a random moment before the next ballot.

In practice you take this from a store that has it. It goes by many names:

| If you have | "Create only if absent" is |
| --- | --- |
| an SQL database | `INSERT` into a table with a `UNIQUE` column |
| Amazon S3 | a `PUT` with the header `If-None-Match: *` |
| DynamoDB | a `PutItem` with the condition `attribute_not_exists(id)` |
| etcd | a transaction with the condition that the key does not exist (its create revision is 0) |
| Cassandra | `INSERT … IF NOT EXISTS` |
| Redis | `SET name ann NX`. One leader decides, and a failover may forget it, so use it only where a second winner does no great harm |

And there is a habit to take along, even where no machine votes. **Before you do your own thing, look for the traces of somebody who has begun, and finish theirs.** A worker that takes over a job after a crash should first ask how far the last one came. P2, who wanted blue and proposed red, is the model.

## Pitfalls at work

The steps above show why Paxos never decides two things. At work you rarely run it yourself. You use "create only if absent" from a store, and the pitfalls are in how you ask and whom you ask. Each heading is a question that somebody with experience asks of such a line of code. Ask it of your own first. Then read what it finds.

### "It is there already." Is it mine?

**It shows itself like this.** A user picks a name, the app waits a long moment, and then says "this name is taken". The user tries three others. Next day, the first name turns out to be theirs.

"Create only if absent" has two outcomes: created, or there already. After a timeout you send it again, as you must. And now "there already" has two meanings. Somebody else was first, or *you* were, a moment ago, and the answer got lost.

```python
# This one stands alone.
import sqlite3


def claim(db: sqlite3.Connection, name: str, me: str, how: str) -> bool:
    """Create only if absent. Do I hold the name afterward?"""
    done = db.execute("INSERT OR IGNORE INTO names VALUES (?, ?)", (name, me))
    if how == "did my INSERT create it?":
        return done.rowcount == 1
    holder = db.execute("SELECT holder FROM names WHERE name = ?", (name,))
    return holder.fetchone()[0] == me  # "who holds it? Is that me?"


def try_it(how: str, first: str, second: str) -> str:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE names (name PRIMARY KEY, holder)")
    answers = [claim(db, "sunny", who, how) for who in (first, second)]
    return " then ".join("yours" if mine else "taken" for mine in answers)


if __name__ == "__main__":
    created, holder = "did my INSERT create it?", "who holds it?"
    print("One person asks twice, because the first answer was lost:")
    print("   did my INSERT create it? ", try_it(created, "Ann", "Ann"))
    print("   who holds it, by name?   ", try_it(holder, "Ann", "Ann"))
    print("Two people who are both called Ann:")
    print("   who holds it, by name?   ", try_it(holder, "Ann", "Ann"))
    print("   who holds it, by number? ", try_it(holder, "4711", "9020"))
```

```text
One person asks twice, because the first answer was lost:
   did my INSERT create it?  yours then taken
   who holds it, by name?    yours then yours
Two people who are both called Ann:
   who holds it, by name?    yours then yours
   who holds it, by number?  yours then taken
```

The first way asks "did my write create it?" and tells the owner "taken" on the second try. The second way reads who holds the name and compares. That repairs the retry. With the name "Ann" as the value, it breaks for two people called Ann: both read "Ann", and both believe that they won. Only the last line gets both cases right. The value says who holds the thing, in a way that fits one holder only and that is the same on every try of that holder.

The page said: let the loser find out who has won. That includes the winner who doesn't know it yet.

**What to do.** Put into the value something that belongs to one owner: an account number, or an id that the client chooses once and keeps for all its tries. After every "there already", read the holder and compare. This is the key of the page about [retries](/distributed-systems/foundations/retries-and-idempotency/), seen from the side of a decision.

**The question:** "if my first try worked and I never heard of it, what does my second try tell me?"

### If the store's leader dies right after "created", who holds it?

**It shows itself like this.** Two servers ran last night's job at the same time. Each had asked the store, and each was told that it was the one.

The table above ends with a warning for one store. It holds for every store that confirms a write before a second machine has it. On the page about [leaders and followers](/distributed-systems/replication/leader-follower/), a write that was lost in this way was an order. Here it is a decision, and a lost decision is made a second time, differently.

```python
# This one stands alone.
class Store:
    """A leader and one copy. Does "created" wait for the copy?"""

    def __init__(self, waits_for_copy: bool) -> None:
        self.leader: dict[str, str] = {}
        self.copy: dict[str, str] = {}
        self.waits_for_copy = waits_for_copy

    def create_if_absent(self, key: str, value: str) -> str:
        if key not in self.leader:
            self.leader[key] = value
            if self.waits_for_copy:
                self.copy[key] = value
        return self.leader[key]  # the holder, whoever it is

    def leader_dies(self) -> None:
        self.leader, self.copy = self.copy, {}  # the copy takes over


if __name__ == "__main__":
    for waits in (False, True):
        store = Store(waits)
        ann = store.create_if_absent("job of tonight", "server 1")
        store.leader_dies()  # a millisecond after the answer
        bob = store.create_if_absent("job of tonight", "server 2")
        kind = "waits for the copy" if waits else "answers at once   "
        print(f"{kind}: first told {ann}, second told {bob}")
```

```text
answers at once   : first told server 1, second told server 2
waits for the copy: first told server 1, second told server 1
```

**What to do.** Before you borrow a decision from a store, ask what "created" means there: on how many machines is it when the answer is sent? Then choose by the harm of a second winner.

- If two winners only waste work, as with a job that can run twice without damage, any store will do.
- If two winners do damage, use a store that confirms after a majority has it, and ask for that mode by name. Many stores have both modes, and the fast one is the default.
- A check in your own code, "read, see that it is free, then write", is no decision at all, on any store. Two programs can both read "free".

**The question:** "on how many machines is this decision at the moment when I am told of it?"

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A worker takes a job by creating the row "job 81 is taken" and gets True or False back. After a night with a slow network, some jobs were never done. Each of them has its row.</summary>

*"It is there already." Is it mine?* A worker created the row, the answer was lost, and it asked again. Now it was told False, so it left the job to "the other one". There was no other one. The row has to say *which* worker holds the job, and a worker that hears "there already" has to look whether the name in it is its own.

</details>

<details class="check" markdown="1">
<summary>A team keeps "who is the leader" in a cache with a fast "set if not there". Once in a few months, after the cache's own machine is replaced, two leaders run for some minutes.</summary>

*If the store's leader dies right after "created", who holds it?* Whoever asks next. The cache confirmed the first leader before any other machine had heard of it, the machine was replaced, and the new one knew nothing. For a leader, two winners do damage, so this decision needs a store in which a majority stands behind every answer, such as etcd or ZooKeeper. The page on [locks](/distributed-systems/consensus/locks-and-leases/) adds what even those need: a number that the old leader's late writes can be refused by.

</details>

<details class="check" markdown="1">
<summary>A sign-up page checks with a <code>SELECT</code> whether an email address is free, shows a green tick, and then does a plain <code>INSERT</code>. The table has no unique rule. Support finds eleven addresses that have two accounts.</summary>

Nobody decided anything here. Two requests read "free", perhaps two clicks of the same impatient person, and both wrote. A look is a hint for the user while they type, and no more. The decision is the write itself, with a rule that the store checks while it writes: a `UNIQUE` column. Before that rule can be added, the eleven pairs have to be found and merged, because the store refuses a rule that the data breaks already. That is "what is here already?" from the page about [carrying it through](/distributed-systems/foundations/carrying-it-through/).

</details>

## Where it shows up

- **Google Chubby** and **Spanner** are built on Paxos. Chubby is the lock service the next pages discuss, and Spanner runs one Paxos group per slice of its data.
- **Apache Cassandra** uses Paxos for its "lightweight transactions" (`INSERT ... IF NOT EXISTS`): the one place where an otherwise leaderless database needs a majority of the replicas to agree on who was first.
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
<p>It must propose "y". And "x" cannot have been chosen under ballot 3: the proposer of ballot 5 asked a majority before proposing, and if "x" had been chosen it would have heard so and ballot 5 would carry "x". Ballot 5 carries "y", so "x" was not chosen under ballot 3, and because of the promises that ballot 5 collected it can't be chosen under that number any more. That doesn't make "x" dead. If "y" has not reached a majority and this proposer crashes, a later one may hear only "x", must carry it, and "x" is chosen under a new number. That is a correct run, and Step 6 plays it.</p>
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
<p>For every lower ballot, yes, and for ever: a chosen value sits on a majority, which overlaps the one that just answered, and the promises close the past. For a <em>higher</em> ballot, no. While the replies were on their way, somebody with a higher number may have asked, proposed and won. The answer is a photograph, exactly as in Step 4. It does no harm. The proposer may propose its own value, and if a higher ballot has been there, a majority will refuse it.</p>
</details>
