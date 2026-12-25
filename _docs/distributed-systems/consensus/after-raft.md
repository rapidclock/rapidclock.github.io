---
title: Consensus After Raft
description: The ideas that came after Multi-Paxos and Raft. Quorums that need not be majorities, protocols with no leader, cheap tie-breakers, and the growing habit of borrowing consensus from a storage service.
kind: concept
level: Advanced
time: 70 min
as_of: 2026-12
prereqs:
  - /distributed-systems/consensus/paxos/
  - /distributed-systems/consensus/raft-log-replication/
next:
  - /distributed-systems/frontier/object-storage/
  - /distributed-systems/operations/testing/
papers:
  - howard-2016
  - moraru-2013
  - herlihy-1991
---

## The problem

Raft and [Multi-Paxos](/distributed-systems/consensus/replicated-log/) share three properties that hurt in some settings:

- **One leader.** Every write passes through one machine.
- **The leader may be far away.** A client in Tokyo using a group whose leader is in Frankfurt pays an intercontinental round trip before the protocol even starts.
- **Majorities for everything.** Every write waits for more than half of the replicas.

Research since about 2012 has asked which of these are truly necessary. Mostly, the answer is: fewer than people assumed. You are unlikely to implement any of this. But you will choose between systems that are built on these ideas, and you will decide where their copies stand. For that, you must know what each idea buys and what it costs.

And there is a second kind of reader. You have three copies of a small program, and exactly one of them should do the work. You don't want to run Raft at all. You already have a database. Step 5 is for you.

## Building the idea

### Step 1: Quorums need not be majorities

Why does Paxos use majorities? So that a new leader, in phase 1, is sure to hear about anything an earlier leader got accepted in phase 2. Look at what that actually requires: every **phase-1 quorum** must overlap every **phase-2 quorum**.

Two phase-2 quorums never need to overlap each other. So the real condition is

```text
Q1 + Q2 > N
```

where `Q1` is the number of nodes needed to elect a leader and `Q2` is the number needed to commit a command. You have met this inequality before, as `R + W > N` on the page about [quorums](/distributed-systems/replication/quorums/). An election is a *read* of what was committed. Majorities are one way to satisfy it. With six replicas you could also commit with 3 and elect with 4. With five, commit with 2 and elect with 4.

This is **Flexible Paxos**. Commits happen constantly and elections rarely, so making commits cheaper and elections more expensive is often a good trade. The cost: electing with 4 of 5 means that two failures block every election.

The groups need not even be counted. Put nine nodes in a square, three by three. Commit with any full row, elect with any full column. A row and a column always cross in one node, so both groups can be small, only three of nine.

**Careful with Raft.** You may make Raft's elections *larger*, for example elect with 4 of 5 and commit with 2. You must not make them smaller than a majority. In Paxos, every ballot number belongs to one candidate from the start. In Raft, a term belongs to whoever collects the votes. If 2 of 5 votes were enough, two candidates could win the *same* term, each with other voters. In a test with the server from [A Complete Raft Server](/distributed-systems/consensus/raft-server/), elections of 4 and commits of 2 went well in all 300 runs. The other way round, 169 of 300 runs had two leaders in one term. The grid does not suit Raft either, because two columns never cross.

### Step 2: No leader

In **EPaxos** (Egalitarian Paxos), any replica may propose a command, and clients use the nearest one. The insight is that most commands do not interfere with each other. "Set x to 1" and "set y to 7" can be applied in either order, and the result is the same. Only "set x to 1" and "set x to 2" need an order. So the replicas need not agree on one long list. They need to agree, for each command, on *which others it must come after*.

- A replica gets command `b`, "set x to 2". It knows of an earlier command `a` on `x`. So it sends `b` to the others with the note *after a*.
- If enough of them answer "yes, that is all I know too", the command commits in **one round trip**.
- If one of them knows of another command on `x`, say `c`, the notes differ. A second round trip settles the note, *after a and c*.

A replica then carries out each command after those in its note. Commands that do not touch each other may run in any order. In Build 3 you will do exactly this.

What does it buy? Everybody has the leader next door, and there is no pause when a leader dies. What does it cost? The more often two people touch the same thing at the same moment, the more often the second round trip is needed. And it is much harder to get right. The recovery of the original protocol had a [mistake](https://arxiv.org/abs/1906.10917) that was found six years later.

### Step 3: Cheaper replicas

A three-site deployment needs three sites, and the third may be there only to break ties. A **witness** replica votes and stores the log but keeps no copy of the full data. It is small and cheap. Two full replicas and a witness tolerate one failure, like three full replicas, for close to the price of two.

There is one trap in it. Suppose one full replica was away for a while. The other one and the witness committed entries without it. Now that other one burns down. The replica that comes back lacks those entries, so the witness must refuse to vote for it. Who can lead then? Only the witness itself. It has no data and can't serve anybody, but it has the *log*. So it must be allowed to lead for a moment, until the full replica has received the missing entries, and then hand over. If you forbid the witness to lead, such a group stands still for ever. In a test with the same server, that happened in 100 of 100 runs.

### Step 4: Put the leader near the work

If a leader is unavoidable, at least place it well. To see what "well" means, count milliseconds. A write needs two trips:

```text
time of a write = client to leader and back
                + leader to the nearest majority and back
```

The leader counts as one vote itself. So with three copies it waits for the *nearest one* of the two others, and with five for the second nearest.

An example. The users sit in Ireland. The three copies are in Virginia, Ohio and Ireland. Round trips: Ireland to Virginia takes 70 ms, Ireland to Ohio 80 ms, Virginia to Ohio 12 ms.

| | To the leader | To the nearest majority | A write | A read from the leader |
| --- | --- | --- | --- | --- |
| Leader in Virginia | 70 | 12 (Ohio) | **82 ms** | 70 ms |
| Leader moved to Ireland | 1 | 70 (Virginia) | **71 ms** | 1 ms |
| Leader in Ireland, and one copy moved from Ohio to Frankfurt | 1 | 25 (Frankfurt) | **26 ms** | 1 ms |

Moving only the leader hardly helps the writes. The trip across the ocean is still there, it has only changed its place in the sum. It helps the *reads*, if the leader may answer them alone, with a [lease](/distributed-systems/consensus/raft-in-production/). For fast writes, a *majority* must stand near the leader.

Systems that run many independent groups, one per [range of data](/distributed-systems/consensus/raft-in-production/), can do this separately for each group. The data of European users gets its leader and its majority in Europe, the data of Japanese users in Japan. Followers can serve reads locally too, if the reader accepts an answer that is a little old.

### Step 5: Don't run consensus, borrow it

The most practical trend of the 2020s is to avoid implementing consensus at all.

If you have access to one small strongly consistent store, any group of machines can agree on something by racing to [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/) a value in it. The first to succeed wins, and the others see the result. Leader election becomes:

```text
each of the three copies, every few seconds:
    in ONE step, and by the clock of the store:
        if the lease is mine:         make it longer
        if it has run out:            take it, with the next number
    it worked:       do the next small piece of work, and show the number
    it didn't:       do nothing, and look again in a few seconds
```

This is what you need for "three copies of a program, and exactly one should do the work". By the clock of the *store*, because the clocks of the three may differ. Exercise 1 shows what happens otherwise. A copy that loses the lease in the middle of its work must stop, and since it may not notice at once, the work itself has to refuse an old number.

The store might be the database that you have already. The complete program, with a real table, is on the page about [locks and leases](/distributed-systems/consensus/locks-and-leases/#at-work-a-lease-in-the-database-you-already-have): three statements, and you can copy them. It might be etcd, a DynamoDB table with conditional writes, or an object in S3 written with an `If-Match` header. Someone else runs the Paxos underneath. This is not a shortcut around the theory. Maurice Herlihy proved in 1991 that compare-and-swap is **universal**: with it, any number of processes can solve consensus. The page on [object storage](/distributed-systems/frontier/object-storage/) shows how far this idea has gone.

### Step 6: Prove it, don't trust it

Every protocol on this page is subtle enough that confident, published designs have been wrong. The response has been tooling. New protocols now arrive with a machine-checkable specification, usually in TLA+, and implementations are run through millions of simulated failures. Both are covered under [testing](/distributed-systems/operations/testing/).

## What people get wrong

- **"Consensus requires majorities."** It requires that the group electing a leader overlaps every group that could have committed something. Majorities are the simplest way to guarantee that, and one of several.
- **"A smaller commit quorum is a free speed-up."** It is paid for at election time. Commit with 2 of 5 and an election needs 4 of 5, so two failures, one of them the leader, stop the cluster until someone returns. Plain majorities would have survived them.
- **"Leaderless is strictly better than a leader."** It wins when clients are spread across regions and commands rarely conflict. On a workload where everything touches the same keys it is slower, and it is harder to implement correctly in every case.
- **"A witness is a replica that does less work."** It is a full voter that stores the log, so it counts towards safety. What it lacks is the data, so it can never serve a read or be the only copy. But it must be able to lead for a moment, or the group can get stuck (Step 3).
- **"Move the leader close to the users, and writes get fast."** Only the first of the two trips gets shorter. If the nearest majority is still far from the leader, you have gained next to nothing.
- **"Using a store's compare-and-swap avoids consensus."** It moves consensus into the store. Your correctness now depends on that store's guarantees, and on your reading them carefully: a conditional write on an eventually consistent store proves nothing.
- **"Winning the compare-and-swap makes me leader until I lose it."** It makes you leader until your lease runs out, by a clock that is not yours. What to do about that gap is the subject of [locks and leases](/distributed-systems/consensus/locks-and-leases/).

## Try it yourself

{% include viz.html type="majority" mode="flexible" %}

A cluster with two sliders: the election quorum `Q1` and the commit quorum `Q2`.

1. With five nodes, set both to 3. Click out one of each. They overlap.
2. Set `Q2 = 2` and `Q1 = 4`. Still safe. Notice how small the commit group is.
3. Set `Q2 = 2` and `Q1 = 3`. Find a commit group and an election group with no node in common. The new leader would miss the committed command.
4. With `Q1 = 4`, take two nodes down. Commits still work. Can a new leader be elected?

## Build it by hand

You will build four short experiments, one for each big idea of this page: smaller groups, milliseconds, no leader, and borrowed consensus.

### Build 1: Do the two kinds of quorum always meet?

A leader-based protocol uses quorums at two moments: to elect a leader (size `q1`) and to commit an entry (size `q2`). Safety needs a new leader's election quorum to include at least one node from every commit quorum, so that it learns of everything committed.

```python
from itertools import combinations, permutations

def safe(n: int, q1: int, q2: int) -> bool:
    """Does every election quorum (q1) overlap every commit quorum (q2)?"""
    elections = [set(group) for group in combinations(range(n), q1)]
    commits = [set(group) for group in combinations(range(n), q2)]
    return all(a & b for a in elections for b in commits)


n = 5
print("elect  commit  safe   commits survive  elections survive")
for q1, q2 in [(3, 3), (4, 2), (5, 1), (3, 2), (2, 2)]:
    print(f"{q1:5} {q2:7}  {safe(n, q1, q2)!s:5} {n - q2:9} down {n - q1:13} down")
```

The function makes every election quorum and every commit quorum and compares each pair. It never compares two commit quorums with each other, and that omission is the paper's insight. Classic Paxos required all quorums to overlap. Only this cross-overlap is needed.

Any sizes with `q1 + q2 > N` pass. Shrinking `q2` makes every commit cheaper, since fewer nodes must answer. Growing `q1` to pay for it makes elections harder: with `q1 = 4` of 5, two failures block the election of a new leader. Commits are frequent and elections are rare, which is why the trade is often worth making.

### Build 2: Count the milliseconds

First a table of round trips. These are rounded values, of the kind you will measure between big cloud regions. Before you decide anything with them, measure your own.

```python
WAY = {  # round trips in milliseconds, typical and rounded
    ("Virginia", "Ohio"): 12,
    ("Virginia", "Oregon"): 65,
    ("Virginia", "Ireland"): 70,
    ("Virginia", "Frankfurt"): 90,
    ("Virginia", "Tokyo"): 150,
    ("Ohio", "Oregon"): 50,
    ("Ohio", "Ireland"): 80,
    ("Ohio", "Frankfurt"): 100,
    ("Ohio", "Tokyo"): 135,
    ("Oregon", "Ireland"): 120,
    ("Oregon", "Frankfurt"): 140,
    ("Oregon", "Tokyo"): 100,
    ("Ireland", "Frankfurt"): 25,
    ("Ireland", "Tokyo"): 205,
    ("Frankfurt", "Tokyo"): 225,
}

```

`way` looks a pair up in either order. Inside one place, we say 1 ms.

```python
def way(a: str, b: str) -> int:
    return 1 if a == b else WAY.get((a, b)) or WAY[b, a]


def write_ms(client: str, leader: str, copies: list[str]) -> int:
    """To the leader and back, then to the nearest majority and back."""
    others = sorted(way(leader, copy) for copy in copies if copy != leader)
    needed = len(copies) // 2  # votes besides the leader's own
    return way(client, leader) + others[needed - 1]


first, second = ["Virginia", "Ohio", "Ireland"], ["Virginia", "Ireland", "Frankfurt"]
for leader, copies in [("Virginia", first), ("Ireland", first), ("Ireland", second)]:
    ms = write_ms("Ireland", leader, copies)
    print(f"copies in {', '.join(copies)}, leader in {leader}: {ms} ms")
```

Compare the three lines with the table in Step 4. The first change moves the leader and saves 11 ms. The second change moves a *follower*, and saves 45.

### Build 3: Order only what needs an order

A command has a name, a key and a value. Its note says which commands must come first. A replica carries out what it can, and lets the rest wait.

```python
def carry_out(arrival: list[tuple], notes: dict[str, set[str]]) -> dict[str, int]:
    """Carry out commands as they arrive, but each one after those in its note."""
    state, done, waiting = {}, set(), list(arrival)
    while waiting:
        ready = [c for c in waiting if notes.get(c[0], set()) <= done]
        if not ready:
            raise RuntimeError(f"stuck, still waiting: {len(waiting)}")
        name, key, value = ready[0]
        state[key] = value
        done.add(name)
        waiting.remove(ready[0])
    return state


def end_states(commands: list[tuple], notes: dict[str, set[str]]) -> int:
    """In how many different states can replicas end up?"""
    results = [carry_out(order, notes) for order in permutations(commands)]
    return len({tuple(sorted(state.items())) for state in results})

```

`end_states` plays all replicas that there could be. The commands reach each of them in another order. We collect how they end up.

```python
commands = [("a", "x", 1), ("b", "x", 2), ("c", "y", 7)]
print("without notes, different end states:", end_states(commands, {}))
print("with 'b after a':                   ", end_states(commands, {"b": {"a"}}))
```

Without notes, some replicas end with `x = 1` and some with `x = 2`. With one short note, "b after a", all of them end up the same, although `c` still runs wherever it likes. Nobody had to agree on the place of `c`. That is the whole gain of leaderless consensus.

What must be agreed on is the *note*. If two replicas had different notes for `b`, they would drift apart again. The rest of EPaxos is there to make sure that this never happens.

### Build 4: Elect a leader with one versioned value

Now the last idea. If something you already run offers compare-and-swap, you can borrow its consensus instead of running your own.

```python
class Register:
    """Stands in for a table row with a version, etcd, a DynamoDB item, S3."""

    def __init__(self) -> None:
        self.value: object = None
        self.version = 0

    def read(self) -> tuple[object, int]:
        return self.value, self.version

    def cas(self, expected_version: int, new: object) -> bool:
        if self.version != expected_version:
            return False  # someone else changed it since you read
        self.value, self.version = new, self.version + 1
        return True

```

`read` returns the value together with its version. `cas` writes only if the version is still the one the caller read. A row with a version column, etcd, a DynamoDB conditional write and an S3 object written with `If-Match` all behave like this. One difference matters. S3 calls its version an **ETag**, and that is a fingerprint, not a number that grows. If you need a fencing token, keep a counter inside the object.

```python
register = Register()
seen = {name: register.read()[1] for name in ("n1", "n2", "n3")}
for name in ("n2", "n1", "n3"):  # all have read version 0, now they race
    won = register.cas(seen[name], name)
    print(f"{name} tries to become leader: {'wins' if won else 'loses'}")
print("leader:", register.read())
```

All three nodes read version 0. Then each tries to write its own name, on the condition that the version is still 0. The first write succeeds and moves the version to 1. The other two find the version changed and lose. Exactly one winner, whatever the order, and the losers know they lost.

The register's version is doing the job of a Raft term, and whoever runs the register is running the consensus for you.

### Check it

- `(3, 3)`, `(4, 2)` and `(5, 1)` are safe. `(3, 2)` and `(2, 2)` are not.
- Shuffle the order in which nodes attempt the `cas`. There must always be exactly one winner.
- Break it on purpose: let `cas` write without looking at the version. All three "win", and the program ends with `leader: ('n3', 3)`. Two others have been told that they lead, and nobody tells them otherwise.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Whose clock?** Add a [lease](/distributed-systems/consensus/locks-and-leases/) to Build 4. The winner writes its name and the time until which it leads, and renews it. When that time is over, others may take over with a `cas`. Now let one clock be 12 ticks ahead, with a lease of 10. For how long do two nodes lead at once? Find a rule that never compares two clocks. (With the written time, two leaders for thousands of ticks in 200 runs. With the better rule, not one)
2. **Rows and columns.** Put nine nodes in a square. Commit with any full row, elect with any full column. Check that it is safe. How many nodes may be down? And why is this grid not good enough for Raft? (Any two may be down. With three down it works in 36 of 84 cases)
3. **Two that wait for each other.** Two commands on the same key arrive at the same moment in two different places. Each gets the other one into its note. What does `carry_out` do? Find a rule by which every replica gets out of this in the same way, also when the ring goes through three commands or more. Your rule may look only at the notes, which are the same on every replica. It may not look at which commands have arrived so far, because that differs from one replica to the next. (It is stuck. After your repair, every random case has exactly one end state)
4. **The witness, on paper.** Two full replicas A and B, and a witness. Go through the machines that can be lost for ever, once while B is up to date and once while B is behind. Who can lead? Which entries may the witness throw away, and when? (In one case only the witness can lead)

<details class="check" markdown="1">
<summary>Solution 1: whose clock?</summary>

```python
# Goes below the program from "In code".
import random

LEASE = 10


class Node:
    def __init__(self, name: str, ahead: int, careful: bool) -> None:
        self.name, self.ahead, self.careful = name, ahead, careful
        self.mine, self.until = None, 0  # my version, and how long it is good
        self.seen, self.since = 0, 0  # the last version I saw, and since when

    def leads(self, now: int) -> bool:
        return self.mine is not None and now + self.ahead < self.until

    def look(self, now: int, register: Register) -> None:
        clock = now + self.ahead  # all it knows about the time
        value, version = register.read()
        if version != self.seen:
            self.seen, self.since = version, clock
        if value is None:
            free = True
        elif version == self.mine:
            free = clock >= self.until - LEASE + 3  # time to renew it
        elif self.careful:
            free = clock - self.since > LEASE  # nothing has moved for so long
        else:
            free = clock >= value[1]  # the time that the other one wrote down
        if free and register.cas(version, (self.name, clock + LEASE)):
            self.mine, self.until = version + 1, clock + LEASE


def trial(seed: int, careful: bool) -> tuple[int, int]:
    rng, register = random.Random(seed), Register()
    nodes = [Node(f"n{ahead}", ahead, careful) for ahead in (0, 12, 1)]
    cut = [0, 0, 0]  # until when a node can't reach the register
    two = nobody = 0
    for now in range(300):
        for i, node in enumerate(nodes):
            if rng.random() < 0.01:
                cut[i] = now + 25
            if now >= cut[i]:
                node.look(now, register)
        leaders = sum(node.leads(now) for node in nodes)
        two += leaders > 1
        nobody += leaders == 0
    return two, nobody


if __name__ == "__main__":
    print("300 ticks, 200 runs, one clock is 12 ticks ahead")
    for careful in (False, True):
        results = [trial(seed, careful) for seed in range(200)]
        two, nobody = (sum(column) for column in zip(*results))
        rule = "wait on my own clock " if careful else "read the time written"
        print(f"{rule}: two leaders for {two} ticks, nobody for {nobody}")
```

```text
300 ticks, 200 runs, one clock is 12 ticks ahead
read the time written: two leaders for 5294 ticks, nobody for 5092
wait on my own clock : two leaders for 0 ticks, nobody for 1254
```

The written time does harm in both directions. The clock that is ahead takes over while the lease of another node still runs. And when that node leads and is cut off, the others wait for a time that is, for them, 12 ticks too late. The careful node never compares its clock with a time that somebody else wrote down. It only asks how long *it* has seen no change. That works as long as the clocks run at about the same speed, and they do, even if they show different times. The version number is your fencing token.

</details>

<details class="check" markdown="1">
<summary>Solution 2: rows and columns</summary>

```python
# Goes below the program from "In code".
def meet(some: list[set], others: list[set]) -> bool:
    return all(a & b for a in some for b in others)


if __name__ == "__main__":
    rows = [{0, 1, 2}, {3, 4, 5}, {6, 7, 8}]
    columns = [{0, 3, 6}, {1, 4, 7}, {2, 5, 8}]
    print("every row meets every column:", meet(rows, columns))
    print("two rows always meet:        ", meet(rows, rows))
    print("two columns always meet:     ", meet(columns, columns))
    for down in range(1, 6):
        works = total = 0
        for lost in combinations(range(9), down):
            up = set(range(9)) - set(lost)
            commit = any(row <= up for row in rows)
            elect = any(column <= up for column in columns)
            total, works = total + 1, works + (commit and elect)
        print(f"{down} of 9 down: works in {works} of {total} cases")
```

```text
every row meets every column: True
two rows always meet:         False
two columns always meet:      False
1 of 9 down: works in 9 of 9 cases
2 of 9 down: works in 36 of 36 cases
3 of 9 down: works in 36 of 84 cases
4 of 9 down: works in 9 of 126 cases
5 of 9 down: works in 0 of 126 cases
```

Compare with majorities of nine: five votes for everything, and *any* four may be down. The grid needs only three votes, but three failures in a bad pattern stop it. That is the trade once more. And two columns do not meet, so Raft would allow two leaders in one term here.

</details>

<details class="check" markdown="1">
<summary>Solution 3: two that wait for each other</summary>

```python
# Goes below the program from "In code".
import random


def before(name: str, notes: dict[str, set[str]]) -> set[str]:
    """All that comes before `name`, directly or around a corner."""
    found, look = set(), [name]
    while look:
        new = notes.get(look.pop(), set()) - found
        found |= new
        look.extend(new)
    return found


def untangle(notes: dict[str, set[str]]) -> dict[str, set[str]]:
    all_before = {name: before(name, notes) for name in notes}
    result = {}
    for name, earlier in all_before.items():
        result[name] = {
            other
            for other in earlier - {name}
            if name not in all_before[other] or other < name  # a ring: by name
        }
    return result


if __name__ == "__main__":
    ring = {"a": {"b"}, "b": {"a"}, "c": set()}
    commands = [("a", "x", 1), ("b", "x", 2), ("c", "y", 7)]
    try:
        carry_out(commands, ring)
    except RuntimeError as problem:
        print("as it is:", problem)
    print("untangled:", untangle(ring))
    print("end states:", end_states(commands, untangle(ring)))

    rng, stuck, states = random.Random(1), 0, set()
    for _ in range(300):
        commands = [(name, rng.choice("xy"), ord(name)) for name in "abcde"]
        notes = {name: set() for name in "abcde"}
        for one, two in combinations(commands, 2):
            if one[1] == two[1]:  # same key: at least one knows of the other
                how = rng.choice(["one", "two", "both"])
                if how != "two":
                    notes[two[0]].add(one[0])
                if how != "one":
                    notes[one[0]].add(two[0])
        try:
            carry_out(commands, notes)
        except RuntimeError:
            stuck += 1
        states.add(end_states(commands, untangle(notes)))
    print(f"300 random cases, {stuck} of them with a ring")
    print("end states after untangling:", states)
```

```text
as it is: stuck, still waiting: 2
untangled: {'a': set(), 'b': {'a'}, 'c': set()}
end states: 1
300 random cases, 276 of them with a ring
end states after untangling: {1}
```

For two commands on the same key, at least *one* must know of the other. It does not matter which one, and both is fine too. This is the promise that EPaxos has to keep, and all its messages serve only that.

Why not simply say "if nobody can go on, take the smallest name"? Here it would work, because all commands are on the table from the beginning. In a real cluster they arrive one by one. One server has already carried out `b` when it hears of `a`, and another one hears of `a` first. So the decision may depend only on the notes themselves, which are the same everywhere, and never on what has arrived so far.

</details>

<details class="check" markdown="1">
<summary>Answer to exercise 4: what the witness must be able to do</summary>

| Lost for ever | The other full replica | What happens |
| --- | --- | --- |
| A | was up to date | B leads, the witness votes. Nothing is lost |
| A | was behind | B lacks entries that A and the witness have committed. The witness must refuse B. So the witness leads for a moment, sends B the missing entries, and hands over |
| the witness | any | A and B are two of three. If one is behind, the other one leads |
| A and the witness | any | Only one of three is left. It may lack entries and cannot know it. It must stop |

So the witness stores the term, whom it voted for, and all entries **until both full replicas have them**. If it threw an entry away earlier, line two would lose data. That is also why a witness needs a real disk, and why its disk fills up while one full replica is away for long.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
safe(N, Q1, Q2):
    every group of Q1 nodes shares a node with every group of Q2 nodes
    which is true exactly when Q1 + Q2 > N

time of a write:
    client to leader and back
    + leader to the nearest majority and back

commit without a leader:
    send the command with a note: which commands on the same key come first
    enough others know of nothing else: committed after one round trip
    otherwise: put their notes together and ask once more
    carry out each command after those in its note

elect by compare-and-swap:
    (value, version) = register.read()
    if register.cas(expected = version, new = my name): I lead
    else: someone else got there first
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations, permutations

WAY = {  # round trips in milliseconds, typical and rounded
    ("Virginia", "Ohio"): 12,
    ("Virginia", "Oregon"): 65,
    ("Virginia", "Ireland"): 70,
    ("Virginia", "Frankfurt"): 90,
    ("Virginia", "Tokyo"): 150,
    ("Ohio", "Oregon"): 50,
    ("Ohio", "Ireland"): 80,
    ("Ohio", "Frankfurt"): 100,
    ("Ohio", "Tokyo"): 135,
    ("Oregon", "Ireland"): 120,
    ("Oregon", "Frankfurt"): 140,
    ("Oregon", "Tokyo"): 100,
    ("Ireland", "Frankfurt"): 25,
    ("Ireland", "Tokyo"): 205,
    ("Frankfurt", "Tokyo"): 225,
}


def safe(n: int, q1: int, q2: int) -> bool:
    """Does every election quorum (q1) overlap every commit quorum (q2)?"""
    elections = [set(group) for group in combinations(range(n), q1)]
    commits = [set(group) for group in combinations(range(n), q2)]
    return all(a & b for a in elections for b in commits)


def way(a: str, b: str) -> int:
    return 1 if a == b else WAY.get((a, b)) or WAY[b, a]


def write_ms(client: str, leader: str, copies: list[str]) -> int:
    """To the leader and back, then to the nearest majority and back."""
    others = sorted(way(leader, copy) for copy in copies if copy != leader)
    needed = len(copies) // 2  # votes besides the leader's own
    return way(client, leader) + others[needed - 1]


def carry_out(arrival: list[tuple], notes: dict[str, set[str]]) -> dict[str, int]:
    """Carry out commands as they arrive, but each one after those in its note."""
    state, done, waiting = {}, set(), list(arrival)
    while waiting:
        ready = [c for c in waiting if notes.get(c[0], set()) <= done]
        if not ready:
            raise RuntimeError(f"stuck, still waiting: {len(waiting)}")
        name, key, value = ready[0]
        state[key] = value
        done.add(name)
        waiting.remove(ready[0])
    return state


def end_states(commands: list[tuple], notes: dict[str, set[str]]) -> int:
    """In how many different states can replicas end up?"""
    results = [carry_out(order, notes) for order in permutations(commands)]
    return len({tuple(sorted(state.items())) for state in results})


class Register:
    """Stands in for a table row with a version, etcd, a DynamoDB item, S3."""

    def __init__(self) -> None:
        self.value: object = None
        self.version = 0

    def read(self) -> tuple[object, int]:
        return self.value, self.version

    def cas(self, expected_version: int, new: object) -> bool:
        if self.version != expected_version:
            return False  # someone else changed it since you read
        self.value, self.version = new, self.version + 1
        return True


if __name__ == "__main__":
    n = 5
    print("elect  commit  safe   commits survive  elections survive")
    for q1, q2 in [(3, 3), (4, 2), (5, 1), (3, 2), (2, 2)]:
        print(f"{q1:5} {q2:7}  {safe(n, q1, q2)!s:5} {n - q2:9} down {n - q1:13} down")

    print()
    first, second = ["Virginia", "Ohio", "Ireland"], ["Virginia", "Ireland", "Frankfurt"]
    for leader, copies in [("Virginia", first), ("Ireland", first), ("Ireland", second)]:
        ms = write_ms("Ireland", leader, copies)
        print(f"copies in {', '.join(copies)}, leader in {leader}: {ms} ms")

    print()
    commands = [("a", "x", 1), ("b", "x", 2), ("c", "y", 7)]
    print("without notes, different end states:", end_states(commands, {}))
    print("with 'b after a':                   ", end_states(commands, {"b": {"a"}}))

    print()
    register = Register()
    seen = {name: register.read()[1] for name in ("n1", "n2", "n3")}
    for name in ("n2", "n1", "n3"):  # all have read version 0, now they race
        won = register.cas(seen[name], name)
        print(f"{name} tries to become leader: {'wins' if won else 'loses'}")
    print("leader:", register.read())
```

</div>
</div>

Output:

```text
elect  commit  safe   commits survive  elections survive
    3       3  True          2 down             2 down
    4       2  True          3 down             1 down
    5       1  True          4 down             0 down
    3       2  False         3 down             2 down
    2       2  False         3 down             3 down

copies in Virginia, Ohio, Ireland, leader in Virginia: 82 ms
copies in Virginia, Ohio, Ireland, leader in Ireland: 71 ms
copies in Virginia, Ireland, Frankfurt, leader in Ireland: 26 ms

without notes, different end states: 2
with 'b after a':                    1

n2 tries to become leader: wins
n1 tries to become leader: loses
n3 tries to become leader: loses
leader: ('n2', 1)
```

## At work: where should the copies stand?

You will hardly ever write a consensus protocol. But if you set up a database that keeps copies in several regions, somebody asks you: which regions, and where is the leader? Many people guess. You can calculate it.

Ask three questions first.

1. **What must we survive?** If the answer is "the loss of a whole region", then no region may hold a majority of the copies. With three copies that means three different regions. There are two reasons. Without that region, the others can't decide anything. And a write can be confirmed by the copies in that region alone, so that it burns with them.
2. **Where are the users, and how many are where?**
3. **Which writes and reads must be fast?** Not all of them. Nobody notices 80 ms when an order is saved. But a page that makes ten reads one after another turns 70 ms into 700.

Then let the computer try everything.

```python
# Goes below the program from "In code".
USERS = {"Ireland": 50, "Frankfurt": 20, "Virginia": 25, "Tokyo": 5}  # percent
REGIONS = sorted({region for pair in WAY for region in pair})


def trip(leader: str, copies: list[str], gone: str = "") -> int:
    """From the leader to the nearest majority. A lost region never answers."""
    others = sorted(way(leader, c) for c in copies if c not in (leader, gone))
    return others[len(copies) // 2 - 1]


def average(leader: str, copies: list[str], gone: str = "") -> float:
    ms = trip(leader, copies, gone)
    return sum(n * (way(user, leader) + ms) for user, n in USERS.items()) / 100


def bad_day(copies: list[str]) -> float:
    """One region is lost, the worst one. The best of the others takes over."""
    return max(
        min(average(new, copies, gone) for new in copies if new != gone)
        for gone in copies
    )


def no_leader(copies: list[str]) -> float:
    """Every client uses the copy that is best for it."""
    best = {u: min(way(u, c) + trip(c, copies) for c in copies) for u in USERS}
    return sum(n * best[user] for user, n in USERS.items()) / 100


if __name__ == "__main__":
    sets = [list(copies) for copies in combinations(REGIONS, 3)]
    plans = [(average(leader, c), bad_day(c), leader, c) for c in sets for leader in c]
    plans.sort()
    print("good day   bad day   leader    copies")
    for good, bad, leader, copies in plans[:3]:
        print(f"{good:5.0f} ms {bad:6.0f} ms   {leader:9}", ", ".join(copies))
    for good, bad, leader, copies in plans:
        if copies == ["Ireland", "Ohio", "Virginia"]:
            print(f"{good:5.0f} ms {bad:6.0f} ms   {leader:9}", ", ".join(copies))
    copies = min(sets, key=no_leader)
    print(f"{no_leader(copies):5.0f} ms             nobody   ", ", ".join(copies))
```

```text
good day   bad day   leader    copies
   58 ms    136 ms   Ireland   Frankfurt, Ireland, Virginia
   58 ms    146 ms   Ireland   Frankfurt, Ireland, Ohio
   58 ms    186 ms   Ireland   Frankfurt, Ireland, Oregon
   73 ms    113 ms   Virginia  Ireland, Ohio, Virginia
   82 ms    113 ms   Ohio      Ireland, Ohio, Virginia
  103 ms    113 ms   Ireland   Ireland, Ohio, Virginia
   47 ms             nobody    Frankfurt, Ireland, Virginia
```

Three things are worth a look.

- **The best plan has two copies close together, near most of the users, and the third one far away.** On a good day the two near ones decide everything, and the third only listens. So on a good day it does not matter where the third one stands. It matters on the bad day, when one of the near ones is lost. Choose it for that day.
- **The obvious place for the leader can be the worst.** Look at the three lines with Ireland, Ohio and Virginia. Seventy of a hundred users are in Europe, so most people would put the leader in Ireland. That is the slowest of the three plans. In Virginia, the leader has its majority next door.
- **An average hides people.** On the best plan, somebody in Tokyo waits 205 + 25 = 230 ms for every single write. No better place will help them, only another question.

| You want | What helps |
| --- | --- |
| Fast writes for people in one part of the world | the leader there, *and* a second copy close to it |
| Only fast reads | the leader near the readers, with a lease, or a follower whose answer may be a little old |
| Fast writes for people everywhere | many small groups. Each user's rows belong to a group that lives near that user |
| Never to wait for an ocean | no agreement at all. [Merge later](/distributed-systems/replication/crdts/), or copy in the background and accept that the last seconds can get lost |

## Pitfalls at work

The steps above show what can be had beyond plain Raft: other quorums, cheaper members, and a decision that is borrowed from a store. Each of them moves a risk to a place where it is easy to forget. Each heading is a question that somebody with experience asks of such a setup. Ask it of your own first. Then read what it finds.

### The store that decides for me is silent. What may I go on doing?

**It shows itself like this.** The coordination store had trouble for two minutes. In those two minutes, every service of the company stopped, including the ones that had nothing to decide.

Step 5 says: don't run consensus, borrow it. Then your program depends on the lender. But it asks the store for two very different kinds of things, and they need opposite answers when the store is silent.

```python
# This one stands alone.
CUT = range(180, 300)  # for two minutes this machine can't reach the store


def settings(way: str) -> tuple[int, int]:
    """One request a second for ten minutes. Each needs the settings."""
    failed = oldest = read_at = 0
    for second in range(600):
        if second not in CUT:
            read_at = second  # a fresh copy from the store
        elif way == "ask every time":
            failed += 1
        oldest = max(oldest, second - read_at)
    return failed, oldest


def two_leaders(way: str) -> int:
    """This machine leads, on a lease of 15 s that it renews every 5.
    The other machines can reach the store all the time."""
    mine_until = seconds_with_two = 0
    for second in range(600):
        if second < 180 and second % 5 == 0:
            mine_until = second + 15  # renewed
        other_leads = second in CUT and second >= mine_until
        i_lead = second < mine_until or (second in CUT and way == "go on")
        seconds_with_two += i_lead and other_leads
    return seconds_with_two


if __name__ == "__main__":
    failed, _ = settings("ask every time")
    print(f"settings, asked every time: {failed} requests fail")
    failed, oldest = settings("keep a copy")
    print(f"settings, from a kept copy: {failed} fail, up to {oldest} s old")
    for way in ("stop", "go on"):
        both = two_leaders(way)
        print(f"lease, {way:5} at its end:   {both:3} s with two leaders")
```

```text
settings, asked every time: 120 requests fail
settings, from a kept copy: 0 fail, up to 120 s old
lease, stop  at its end:     0 s with two leaders
lease, go on at its end:   110 s with two leaders
```

**Settings** are things that the store *tells* you: addresses, limits, switches. An old copy of them is nearly always better than none. A service that asks the store on every request has tied each request to the store's health, for nothing. Keep the last copy, and say how old it may get, as on the page about [CAP](/distributed-systems/replication/cap-and-pacelc/#how-old-may-an-answer-be-before-this-copy-should-stop-giving-it).

**A lease** is something that the store *decides*: that you lead. Here an old copy is dangerous. From your side, "the store is down" and "I am cut off from it" look the same, and in the second case the store has given your lease to another machine when it ran out. So a leader that can't renew stops at the end of its lease. That is the price of borrowing, and it is the correct behavior.

**What to do.** Go through every call to the store in your code and sort it: is this something that I am told, or something that is decided? Keep copies of the first kind and serve from them. Stop on the second kind. And don't put the two into one helper function with one behavior on errors.

**The question:** "when the store doesn't answer, which of my uses may go on with what they last heard, and which must stop?"

### Writes go on. How many copies of the data are left?

**It shows itself like this.** A database with two full copies and a witness lost one full copy in March. Everything went on, as designed. In April the disk of the other full copy failed, and the data was gone.

Step 3 makes members cheaper: a witness votes and keeps no data. The cluster then survives the loss of any one machine, and the screen stays green. But "can decide" and "has copies" are two different counts, and only the first is on the screen.

```python
# This one stands alone.
from itertools import combinations

FULL, WITNESS = ("A", "B"), ("W",)  # two copies with the data, one that votes


if __name__ == "__main__":
    print("still up     writes go on   copies of the data")
    members = FULL + WITNESS
    for size in (3, 2, 1):
        for up in combinations(members, size):
            goes_on = "yes" if len(up) >= 2 else "no"
            copies = sum(name in FULL for name in up)
            note = "  <- look here" if goes_on == "yes" and copies == 1 else ""
            print(f"{' + '.join(up):12} {goes_on:14} {copies}{note}")
```

```text
still up     writes go on   copies of the data
A + B + W    yes            2
A + B        yes            2
A + W        yes            1  <- look here
B + W        yes            1  <- look here
A            no             1
B            no             1
W            no             0
```

In the two marked rows, a majority is there and writes go on, on *one* copy of the data. From that moment, the cluster is one disk away from losing everything, and nothing in the usual checks says so. With three full copies, the same loss leaves two.

The page said that a witness is a full voter that lacks the data. The other half: after the first loss, you are in a hurry, and with three full copies you would not be.

**What to do.** Put two numbers on the screen: voters that are up, and full copies of the data that are up. Raise an alarm when the second one falls to one, and treat it like an outage although nothing is down. Replace a lost full copy at once, and know how many hours that takes for your amount of data. If nobody can react within those hours, a witness is the wrong saving.

The same goes for a commit quorum that is smaller than a majority, as in Step 1: a committed entry may lie on only two machines.

**The question:** "after the first loss, on how many disks is the newest confirmed write, and how long until it is on more again?"

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>Every web server of a shop reads its feature switches from the coordination store at the start of each request, "so that a change is live at once". When the store's leader changed during a busy hour, the shop showed errors for 40 seconds.</summary>

*What may I go on doing?* Showing pages, with the switches that were valid a minute ago. Switches are told, not decided. Let each server keep its copy and listen for changes, and serve from the copy when the store is silent. A change is then live within a second on a good day. On a bad day the old state stays for a while, which nobody will notice.

</details>

<details class="check" markdown="1">
<summary>A job scheduler holds its right to lead as a lease in a store. The team finds the pauses during store maintenance annoying and adds: "if the store can't be reached, assume that we are still the leader". Two weeks later, each nightly job ran twice.</summary>

It is the last line of the output above. The scheduler was cut off from the store. The store was fine and gave the lease to the second scheduler. Both led. "I can't reach the store" must never be read as "nothing has changed". A leader that can't renew stops when its lease ends. If the pauses hurt, make the store's maintenance shorter, or the lease longer.

</details>

<details class="check" markdown="1">
<summary>Three copies stand in Ireland, Frankfurt and Virginia. To make writes faster, the team lets a write count as confirmed when the leader and one other copy have it, and puts a second copy next to the leader in Ireland. A fire in the Irish data center loses the last minute of orders.</summary>

*How many copies of the data are left?* For the last minute, none outside Ireland. With two copies in one place, the leader's nearest partner is always the one next door, so every confirmed write lay in Ireland first, and Frankfurt and Virginia got it a little later. The page's first question for a layout says that no region may hold a majority. This is the reason that is easy to miss: the trouble is not only that the others stand still. Confirmed writes may exist *only there*. The page about [quorums](/distributed-systems/replication/quorums/#which-machines-fail-together) has the table for it.

</details>

## Where it shows up

- **Google Spanner** puts [witness replicas](https://docs.cloud.google.com/spanner/docs/region-types) in the third region of its large setups. They vote on every write and cannot serve a read. Many cloud databases offer a similar "two regions plus a tie-breaker" layout.
- **CockroachDB** and others move leaseholders towards the workload and serve follower reads.
- **Apache Cassandra** is adding general transactions on a leaderless protocol called Accord. In 2026 they came with the test versions of Cassandra 6.
- **Kubernetes controllers**, **Delta Lake** and **Apache Iceberg** commits, and many newer databases elect leaders or commit changes by compare-and-swap against a store that someone else keeps consistent.

## The papers

{% include paper.html id="howard-2016" %}

{% include paper.html id="moraru-2013" %}

{% include paper.html id="herlihy-1991" %}

## Limits

- **Flexibility lowers a margin somewhere.** A commit quorum of 2 means a committed command exists on only two machines until it spreads further.
- **Leaderless is fast when commands rarely conflict.** Under heavy contention on the same keys, the slow path dominates and a leader would have been faster and simpler.
- **Complexity is a real cost.** A protocol few people understand is a protocol few people can debug at 3 a.m. Raft's popularity is an argument, not an accident.
- **Borrowed consensus has borrowed limits.** You inherit the latency, the cost per request and the availability of the store you depend on.

## Check yourself

<details class="check">
<summary>With N = 7, you want to commit with 3 nodes. What is the smallest safe election quorum, and how many failures can elections then survive?</summary>
<p>Q1 + Q2 must exceed 7, so Q1 is at least 5. Elections then need five of seven nodes and survive two failures, compared with three failures under plain majorities.</p>
</details>

<details class="check">
<summary>Three nodes read version 4 of a register and each tries compare-and-swap with expected version 4. What happens?</summary>
<p>Exactly one succeeds and the version becomes 5. The other two fail because the version no longer matches. They read again and find out who won. This is consensus on "who is the leader", provided by the register.</p>
</details>

<details class="check">
<summary>A workload is mostly updates to a single hot counter. Would a leaderless protocol like EPaxos help?</summary>
<p>No. Every command conflicts with every other, so almost none can take the one-round fast path. The extra conflict resolution makes it slower than a single leader that simply orders the updates.</p>
</details>

<details class="check">
<summary>Two full replicas and a witness, in three sites. One full replica's site burns down. Can the group still commit writes? Can it survive losing one more machine?</summary>
<p>Yes to the first: the surviving full replica and the witness are two of three, a majority, and both store the log. If the surviving replica had fallen behind, the witness first sends it the missing entries. No to the second. If the last full replica is lost there is no copy of the data anywhere, only the witness's log, and if the witness is lost there is no majority.</p>
</details>

<details class="check">
<summary>A team implements leader election with a conditional write to a cache that replicates asynchronously and may briefly return old versions. What can go wrong?</summary>
<p>Two nodes can each read the old version from different replicas of the cache and each have their conditional write accepted by a different replica before the two replicas reconcile. Both believe they won. Compare-and-swap gives consensus only when the store itself is linearizable.</p>
</details>

<details class="check">
<summary>Three copies in Virginia, Ohio and Ireland. The users in Ireland complain about slow writes, and somebody wants to move the leader to Ireland. What do you say?</summary>
<p>A write will still cross the ocean, because the nearest second copy is in Virginia. It takes 71 ms instead of 82. Move a copy instead, from Ohio to Frankfurt. Then the leader in Ireland has its majority 25 ms away, and a write takes 26 ms. Reads are a different matter. With a lease, the move alone brings them from 70 ms to 1.</p>
</details>
