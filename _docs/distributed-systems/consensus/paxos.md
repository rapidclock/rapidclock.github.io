---
title: "Paxos: Agreeing on One Value"
description: Build the Paxos algorithm one rule at a time, starting from a voting scheme that gets stuck. Ballot numbers, promises, and the one rule that keeps a chosen value chosen.
kind: concept
level: Advanced
time: 26 min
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

The [last page](/distributed-systems/consensus/the-problem/) ended with a voting scheme that almost worked: a value is chosen once a majority of acceptors has accepted it. It had two flaws.

- If each acceptor keeps the first value it hears, a split vote leaves the system stuck forever.
- If acceptors may change their minds, a value that a majority had accepted could be replaced, and two nodes could decide differently.

**Paxos** lets acceptors change their minds, so the system never gets stuck, while guaranteeing that **once a value is chosen, no other value can ever be chosen**. The whole algorithm is the answer to "how can both be true?".

## Building the idea

### Step 1: The roles

- **Proposers** suggest values.
- **Acceptors** vote. They are the system's memory. Use an odd number, say three or five.
- **Learners** find out what was chosen.

One server usually plays all three. A value is **chosen** when a majority of acceptors has accepted it in the same attempt.

### Step 2: Number every attempt

Each attempt to get a value chosen carries a **ballot number**. Ballot numbers are unique and ordered. A common scheme is `(counter, proposer id)`, so two proposers never share one. A higher ballot outranks a lower one.

This is a [Lamport clock](/distributed-systems/time/lamport-clocks/) for attempts. It is what lets an acceptor change its mind in a controlled way: only in favour of a higher ballot.

### Step 3: Ask before you propose (phase 1)

A proposer does not open with its value. It first sends **prepare(n)** to the acceptors, which asks two things:

1. "Promise to ignore any attempt numbered below `n`."
2. "Tell me the value you have already accepted, if any, and its ballot."

An acceptor agrees if `n` is higher than any ballot it has promised before. Its reply is a **promise**.

The proposer needs promises from a majority to continue.

### Step 4: The rule that makes Paxos safe

The proposer looks at the promises.

- If **none** of them reports an accepted value, the proposer may propose its own value.
- If **any** of them reports an accepted value, the proposer must give up its own and propose **the reported value with the highest ballot**.

Why? Suppose an earlier value was already chosen. Then a majority accepted it. The proposer has just heard from a majority. [Two majorities overlap](/distributed-systems/consensus/the-problem/), so at least one promise reports that value. By adopting it, the proposer can only re-propose what was already chosen. It becomes a helper that finishes the earlier attempt, not a rival.

### Step 5: Propose (phase 2)

The proposer sends **accept(n, value)**. An acceptor accepts unless it has since promised a higher ballot. When a majority accepts, the value is chosen.

```text
proposer                         acceptors (a majority)
   |---- prepare(n) --------------->|   phase 1
   |<--- promise(n, accepted?) -----|
   |
   |  choose value: highest-ballot accepted value, or my own
   |
   |---- accept(n, value) --------->|   phase 2
   |<--- accepted(n) ---------------|
```

Acceptors must write their promise and their accepted value to disk before replying. A promise forgotten in a crash is a promise broken.

### Step 6: Walk through a contest

Three acceptors: a1, a2, a3.

1. P1 sends prepare(1) to a1 and a2. Both promise. Nothing accepted yet, so P1 will propose "red".
2. P1's accept(1, red) reaches a1. Then P1 crashes. Red is on one acceptor. It is **not** chosen.
3. P2 sends prepare(2) to a2 and a3. Both promise and report nothing accepted. P2 proposes "blue". Both accept. **Blue is chosen.**
4. P1 recovers and tries again with prepare(3) to a1 and a2. a1 reports (1, red). a2 reports (2, blue). The highest ballot is 2, so P1 must propose **blue**.

Red could never win after step 3. Any majority P1 asks must include a2 or a3, and both hold blue with a higher ballot than red.

### Step 7: The price is liveness

P1 prepares with ballot 1. Before it can send accept, P2 prepares with ballot 2, which makes the acceptors ignore ballot 1. P1 retries with 3, which blocks P2's accept. P2 retries with 4. This can go on indefinitely.

That is [FLP](/distributed-systems/consensus/the-problem/) showing through. Paxos is always safe. It makes progress only when one proposer gets a clear run. In practice, proposers back off for a random time, or the system picks one distinguished proposer, a leader. The [next page](/distributed-systems/consensus/replicated-log/) builds on that.

## Try it yourself

{% include viz.html type="paxos" %}

Two proposers on the left, three acceptors on the right. Each acceptor shows its promised ballot and its accepted `(ballot, value)`.

1. Run **One proposer**. Watch the two phases and the moment the value is chosen.
2. Run **Late rival**. P2 starts after P1's value is chosen. Watch P2 discover that value and propose it in place of its own.
3. Run **Crash mid-accept**, the walk-through above. Step slowly through P1's return.
4. Run **Duel** and watch the ballots climb with nothing chosen. Then turn on **random backoff**.
5. Use **Drop next message** at any step and check that no two different values are ever chosen.

## Build it by hand

You will build single-value Paxos: an acceptor with two methods, and a proposer as one function. Then you will drive it through the contest from Step 6 and watch the safety rule force a proposer to abandon its own value. The acceptor is eleven lines. Most of the understanding is in the proposer's one-line rule.

### Build 1: What an acceptor remembers

An acceptor needs two facts and nothing else. `promised` is the highest ballot (attempt number) it has promised to respect. `accepted` is the last proposal it accepted, as a `(ballot, value)` pair, or `None`.

```python
Accepted = tuple[int, str]  # (ballot, value)

@dataclass
class Acceptor:
    name: str
    promised: int = 0
    accepted: Accepted | None = None
```

In a real system both fields are written to disk before any reply is sent. An acceptor that forgets a promise after a restart can break the whole protocol.

### Build 2: Phase 1, the promise

A proposer first asks: "will you ignore anything older than my ballot, and what have you already accepted?"

```python
    def prepare(self, ballot: int) -> tuple[bool, Accepted | None]:
        if ballot > self.promised:
            self.promised = ballot
            return True, self.accepted
        return False, None
```

Two things happen on success. The acceptor raises `promised`, which shuts out every older ballot from now on. And it reports what it has accepted so far. That report is how news of an earlier, possibly successful, proposal reaches the new proposer.

### Build 3: Phase 2, the accept

Then the proposer asks the acceptor to accept a value under that ballot.

```python
    def accept(self, ballot: int, value: str) -> bool:
        if ballot >= self.promised:
            self.promised = ballot
            self.accepted = (ballot, value)
            return True
        return False
```

Note `>=` here and `>` in `prepare`. An acceptor accepts the very ballot it promised to, and refuses only if it has since promised a higher one.

### Build 4: The proposer

One attempt by one proposer: gather promises from a majority, pick the value, send accepts.

```python
def propose(who: str, ballot: int, wanted: str, quorum: list[Acceptor], reach: list[Acceptor] | None = None) -> None:
    """One attempt by one proposer. `reach` limits how far the accept message gets."""
    replies = [a.prepare(ballot) for a in quorum]
    if not all(ok for ok, _ in replies):
        print(f"{who} ballot {ballot}: refused, must retry with a higher ballot")
        return
```

If any acceptor in the chosen majority refuses, someone with a higher ballot is active, and this attempt is over.

```python
    seen = [accepted for _, accepted in replies if accepted is not None]
    value = max(seen)[1] if seen else wanted  # the rule that makes Paxos safe
```

This is the line the whole algorithm exists for. `seen` holds every `(ballot, value)` the promises reported. If it is empty, the proposer is free to use its own value. If not, it **must** propose the value with the highest ballot, and `max` on tuples finds exactly that. The proposer's own wish is dropped.

Why this is safe: if some value was already chosen, a majority accepted it. The proposer's majority overlaps that one, so at least one promise reports it, and no promise can report anything with a higher ballot that is different. The proposer finishes the earlier work instead of contradicting it.

```python
    accepts = sum(a.accept(ballot, value) for a in (quorum if reach is None else reach))
    outcome = "CHOSEN" if accepts >= 2 else f"not chosen, on {accepts} acceptor"
    note = "" if value == wanted else f" (wanted {wanted}, found {value} already accepted)"
    print(f"{who} ballot {ballot}: proposes {value}{note}: {outcome}")
```

The value is chosen once a majority, here 2 of 3, has accepted it. `reach` exists only so the test can make a proposer crash after its accept reached one acceptor.

### Build 5: Three contests

```python
print("Late rival:")
a1, a2, a3 = Acceptor("a1"), Acceptor("a2"), Acceptor("a3")
propose("P1", 1, "red", [a1, a2])
propose("P2", 2, "blue", [a2, a3])

print("Crash mid-accept:")
a1, a2, a3 = Acceptor("a1"), Acceptor("a2"), Acceptor("a3")
propose("P1", 1, "red", [a1, a2], reach=[a1])  # P1 crashes after reaching a1
propose("P2", 2, "blue", [a2, a3])
print("a late accept(1, red) arrives at a2:", "accepted" if a2.accept(1, "red") else "refused")
propose("P1", 3, "red", [a1, a2])  # P1 is back and still wants red

print("Duel:")
a1, a2, a3 = Acceptor("a1"), Acceptor("a2"), Acceptor("a3")
a1.prepare(1), a2.prepare(1)  # P1 gets its promises
a1.prepare(2), a2.prepare(2)  # P2 gets in before P1 can send accept
print("P1's accept with ballot 1:", [a.accept(1, "red") for a in (a1, a2)])
propose("P1", 1, "red", [a1, a2])
```

Follow the middle one. P1's red reaches only `a1`. P2 asks `a2` and `a3`, hears of nothing, and gets blue chosen. A stale accept for red then turns up at `a2` and is refused, because `a2` has promised ballot 2. When P1 comes back wanting red, its promises report `(1, red)` and `(2, blue)`. It takes the highest and proposes blue.

### Check it

- Late rival: P2 ends up proposing red. Crash mid-accept: blue is chosen and P1 later proposes blue. Duel: P1's accepts are `[False, False]`.
- Add a check after every `propose`: collect the values that a majority of acceptors hold with the same ballot. That list must never contain two different values.
- Break it on purpose: change the rule to `value = wanted`. In the crash scenario P1 now proposes red with ballot 3, `a1` and `a2` accept it, and red is chosen after blue was. Two values chosen: the one thing consensus must never allow.

### Take it further

1. Make ballots unique across proposers. Two proposers must never use the same number, so build each ballot as `(round, proposer_id)` and compare as tuples.
2. Replace the direct method calls with messages in a queue that a seeded random generator may delay, reorder or drop. Run a thousand seeds with two competing proposers and assert the rule from "Check it" on every run.
3. Add a retry loop with random backoff to the proposer, and measure how many rounds a duel lasts with and without it.
4. Give acceptors a `save()` and `load()` to a file, and crash and restart them mid-run. Then delete the save in `prepare` and find the seed where two values get chosen.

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
            self.promised = ballot
            return True, self.accepted
        return False, None

    def accept(self, ballot: int, value: str) -> bool:
        if ballot >= self.promised:
            self.promised = ballot
            self.accepted = (ballot, value)
            return True
        return False


def propose(who: str, ballot: int, wanted: str, quorum: list[Acceptor], reach: list[Acceptor] | None = None) -> None:
    """One attempt by one proposer. `reach` limits how far the accept message gets."""
    replies = [a.prepare(ballot) for a in quorum]
    if not all(ok for ok, _ in replies):
        print(f"{who} ballot {ballot}: refused, must retry with a higher ballot")
        return
    seen = [accepted for _, accepted in replies if accepted is not None]
    value = max(seen)[1] if seen else wanted  # the rule that makes Paxos safe
    accepts = sum(a.accept(ballot, value) for a in (quorum if reach is None else reach))
    outcome = "CHOSEN" if accepts >= 2 else f"not chosen, on {accepts} acceptor"
    note = "" if value == wanted else f" (wanted {wanted}, found {value} already accepted)"
    print(f"{who} ballot {ballot}: proposes {value}{note}: {outcome}")


if __name__ == "__main__":
    print("Late rival:")
    a1, a2, a3 = Acceptor("a1"), Acceptor("a2"), Acceptor("a3")
    propose("P1", 1, "red", [a1, a2])
    propose("P2", 2, "blue", [a2, a3])

    print("Crash mid-accept:")
    a1, a2, a3 = Acceptor("a1"), Acceptor("a2"), Acceptor("a3")
    propose("P1", 1, "red", [a1, a2], reach=[a1])  # P1 crashes after reaching a1
    propose("P2", 2, "blue", [a2, a3])
    print("a late accept(1, red) arrives at a2:", "accepted" if a2.accept(1, "red") else "refused")
    propose("P1", 3, "red", [a1, a2])  # P1 is back and still wants red

    print("Duel:")
    a1, a2, a3 = Acceptor("a1"), Acceptor("a2"), Acceptor("a3")
    a1.prepare(1), a2.prepare(1)  # P1 gets its promises
    a1.prepare(2), a2.prepare(2)  # P2 gets in before P1 can send accept
    print("P1's accept with ballot 1:", [a.accept(1, "red") for a in (a1, a2)])
    propose("P1", 1, "red", [a1, a2])
```

</div>
</div>

Output:

```text
Late rival:
P1 ballot 1: proposes red: CHOSEN
P2 ballot 2: proposes red (wanted blue, found red already accepted): CHOSEN
Crash mid-accept:
P1 ballot 1: proposes red: not chosen, on 1 acceptor
P2 ballot 2: proposes blue: CHOSEN
a late accept(1, red) arrives at a2: refused
P1 ballot 3: proposes blue (wanted red, found blue already accepted): CHOSEN
Duel:
P1's accept with ballot 1: [False, False]
P1 ballot 1: refused, must retry with a higher ballot
```

## The papers

{% include paper.html id="lamport-1998" %}

The original, and a famous oddity. Lamport presented the algorithm as the reconstructed legislative procedure of an ancient Greek island, Paxos, whose part-time legislators kept wandering out of the chamber. He submitted it in 1990. The reviewers did not see past the story, and it was published in 1998, largely unchanged. Underneath is a complete treatment: the single-value protocol, the proof, and the extension to a sequence of decisions. It is worth knowing about more than reading first.

{% include paper.html id="lamport-2001" %}

Lamport's second attempt, eleven pages with no Greeks. Its abstract is one sentence: "The Paxos algorithm, when presented in plain English, is very simple." **Read this one.** Section 2 derives the algorithm by starting from the safety requirement and asking what must be true for it to hold, which is the same route this page takes. The steps on this page follow that section.

Barbara Liskov and Brian Oki arrived at an equivalent protocol independently in 1988, called Viewstamped Replication. It comes up on the next page.

## Where it shows up

- **Google Chubby** and **Spanner** are built on Paxos.
- **Apache Cassandra** uses Paxos for its "lightweight transactions" (`INSERT ... IF NOT EXISTS`).
- **Amazon DynamoDB** keeps each partition's replicas in agreement with a Paxos variant.
- **Ceph** monitors and **Microsoft Azure Storage** use Paxos to manage cluster state.
- **Raft** and **Viewstamped Replication** solve the same problem with the same core idea: numbered attempts, majorities, and a new leader that must respect what earlier ones may have decided.

## Limits

- **It can stall.** Duelling proposers may prevent progress. Safety is never at risk, and a leader or random backoff restores progress.
- **It decides one value.** A database needs a sequence. Getting from one to many efficiently is its own subject.
- **Disk writes are mandatory.** An acceptor that answers before its state is safely on disk can break agreement after a crash. This is also the main cost.
- **The paper leaves a lot out.** Changing the set of servers, trimming a log that grows for ever, reads and client retries are all up to the implementer. Google's engineers wrote a whole paper about that gap, discussed next.
- **It is hard to get right.** The rules are few and every one is load-bearing. Change any detail casually and safety goes.

## Check yourself

<details class="check">
<summary>A proposer receives promises from a1 and a2. a1 reports (3, "x"), and a2 reports (5, "y"). Which value must it propose, and why not its own?</summary>
<p>It must propose "y", the value with the highest ballot. Either reported value might already be chosen, and the highest-ballot one is the only one that can be. Proposing its own value could overwrite a chosen value.</p>
</details>

<details class="check">
<summary>Why must phase 1 hear from a majority, and not from just one acceptor?</summary>
<p>A chosen value lives on a majority. Only another majority is guaranteed to overlap it. A single acceptor might be one of the minority that never saw the chosen value, and the proposer would then propose something else.</p>
</details>

<details class="check">
<summary>An acceptor promises ballot 7, crashes, and restarts with empty memory. It then accepts a proposal with ballot 4. What has gone wrong?</summary>
<p>It broke its promise to ignore ballots below 7. The proposer with ballot 7 relied on that promise when it chose its value. Two different values can now be accepted by majorities. Promises and accepted values must be on disk before the acceptor replies.</p>
</details>

<details class="check">
<summary>In the duel, nothing is chosen. Is any safety property violated?</summary>
<p>No. Agreement, validity and integrity all hold, because no value was decided at all. Only termination suffers, and FLP says some such schedule must exist.</p>
</details>
