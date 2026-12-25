---
title: Consensus After Raft
description: The ideas that came after Multi-Paxos and Raft. Quorums that need not be majorities, protocols with no leader, cheap tie-breakers, and the growing habit of borrowing consensus from a storage service.
kind: concept
level: Advanced
time: 18 min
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

Research since about 2012 has asked which of these are truly necessary. Mostly, the answer is: fewer than people assumed. You are unlikely to implement any of this. You should recognise the ideas, because they appear in the systems you will choose between.

## Building the idea

### Step 1: Quorums need not be majorities

Why does Paxos use majorities? So that a new leader, in phase 1, is sure to hear about anything an earlier leader got accepted in phase 2. Look at what that actually requires: every **phase-1 quorum** must overlap every **phase-2 quorum**.

Two phase-2 quorums never need to overlap each other. So the real condition is

```text
Q1 + Q2 > N
```

where `Q1` is the number of nodes needed to elect a leader and `Q2` is the number needed to commit a command. Majorities are one way to satisfy it. With six replicas you could also commit with 3 and elect with 4. With five, commit with 2 and elect with 4.

This is **Flexible Paxos**. Commits happen constantly and elections rarely, so making commits cheaper and elections more expensive is often a good trade. The cost: with fewer copies at commit time, fewer failures are tolerated before an election becomes impossible.

### Step 2: No leader

In **EPaxos** (Egalitarian Paxos), any replica may propose a command, and clients use the nearest one. The insight is that most commands do not interfere with each other. "Set x" and "set y" can be applied in either order.

- A replica proposes a command with a list of the commands it conflicts with.
- If a large enough quorum agrees on that list, the command commits in **one round trip**.
- If replicas report different conflicts, a second round settles the order.

Replicas then apply commands in an order consistent with the recorded dependencies. Leaderless designs give the best latency across continents and have no failover pause. They are also much harder to get right. The original protocol had subtle errors that took years to find and fix.

### Step 3: Cheaper replicas

A three-site deployment needs three sites, and the third may be there only to break ties. A **witness** replica votes and stores the log but keeps no copy of the full data. It is small and cheap. Two full replicas and a witness tolerate one failure, like three full replicas, for close to the price of two.

### Step 4: Put the leader near the work

If a leader is unavoidable, at least place it well. Systems that run many independent groups, one per [range of data](/distributed-systems/consensus/raft-in-production/), move each group's leader to the region where most of its requests come from, and let followers serve slightly stale reads locally.

### Step 5: Don't run consensus, borrow it

The most practical trend of the 2020s is to avoid implementing consensus at all.

If you have access to one small strongly consistent store, any group of machines can agree on something by racing to [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/) a value in it. The first to succeed wins, and the others see the result. Leader election becomes:

```text
read (leader, version)
if no leader or its lease has expired:
    compare_and_swap(expected version, new leader = me)
```

The store might be etcd, a DynamoDB table with conditional writes, or an object in S3 written with an `If-Match` header. Someone else runs the Paxos underneath. This is not a shortcut around the theory. Maurice Herlihy proved in 1991 that compare-and-swap is **universal**: with it, any number of processes can solve consensus. The page on [object storage](/distributed-systems/frontier/object-storage/) shows how far this idea has gone.

### Step 6: Prove it, don't trust it

Every protocol on this page is subtle enough that confident, published designs have been wrong. The response has been tooling. New protocols now arrive with a machine-checkable specification, usually in TLA+, and implementations are run through millions of simulated failures. Both are covered under [testing](/distributed-systems/operations/testing/).

## What people get wrong

- **"Consensus requires majorities."** It requires that the group electing a leader overlaps every group that could have committed something. Majorities are the simplest way to guarantee that, and one of several.
- **"A smaller commit quorum is a free speed-up."** It is paid for at election time. Commit with 2 of 5 and an election needs 4 of 5, so two failures stop the cluster until someone returns. Plain majorities would have survived them.
- **"Leaderless is strictly better than a leader."** It wins when clients are spread across regions and commands rarely conflict. On a workload where everything touches the same keys it is slower, and it is harder to implement correctly in every case.
- **"A witness is a replica that does less work."** It is a full voter that stores the log, so it counts towards safety. What it lacks is the data, so it can never serve a read or take over as the only copy.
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

You will build two short experiments. The first checks by exhaustion which pairs of quorum sizes are safe, which is the whole of Flexible Paxos in one function. The second elects a leader with no consensus code at all, by racing to write one versioned value.

### Build 1: Do the two kinds of quorum always meet?

A leader-based protocol uses quorums at two moments: to elect a leader (size `q1`) and to commit an entry (size `q2`). Safety needs a new leader's election quorum to include at least one node from every commit quorum, so that it learns of everything committed.

```python
def safe(n: int, q1: int, q2: int) -> bool:
    """Does every election quorum (q1) overlap every commit quorum (q2)?"""
    return all(set(a) & set(b) for a in combinations(range(n), q1) for b in combinations(range(n), q2))
```

The function generates every election quorum and every commit quorum and intersects each pair. It never compares two commit quorums with each other, and that omission is the paper's insight. Classic Paxos required all quorums to overlap. Only this cross-overlap is needed.

### Build 2: Tabulate the trade

```python
n = 5
for q1, q2 in [(3, 3), (4, 2), (5, 1), (3, 2), (2, 2)]:
    print(
        f"N={n} elect with {q1}, commit with {q2}: safe={safe(n, q1, q2)}, "
        f"commits survive {n - q2} down, elections survive {n - q1} down"
    )
```

Any sizes with `q1 + q2 > N` pass. Shrinking `q2` makes every commit cheaper, since fewer nodes must answer. Growing `q1` to pay for it makes elections harder: with `q1 = 4` of 5, two failures block the election of a new leader. Commits are frequent and elections are rare, which is why the trade is often worth making.

### Build 3: A value with a version

Now the second idea. If something you already run offers compare-and-swap, you can borrow its consensus instead of running your own.

```python
class Register:
    """Stands in for etcd, a DynamoDB item, or an S3 object written with If-Match."""

    def __init__(self) -> None:
        self.value: str | None = None
        self.version = 0

    def read(self) -> tuple[str | None, int]:
        return self.value, self.version

    def cas(self, expected_version: int, new: str) -> bool:
        if self.version != expected_version:
            return False  # someone else changed it since you read
        self.value, self.version = new, self.version + 1
        return True
```

`read` returns the value together with its version. `cas` writes only if the version is still the one the caller read, and bumps it. Etcd, a DynamoDB conditional write and an S3 object written with `If-Match` all behave like this.

### Build 4: Elect a leader by racing

```python
register = Register()
seen = {name: register.read()[1] for name in ("n1", "n2", "n3")}  # all read version 0
for name in ("n2", "n1", "n3"):  # then race to write
    won = register.cas(seen[name], name)
    print(f"{name} tries to become leader: {'wins' if won else 'loses'}")
print("leader:", register.read())
```

All three nodes read version 0. Then each tries to write its own name, on the condition that the version is still 0. The first write succeeds and moves the version to 1. The other two find the version changed and lose. Exactly one winner, whatever the order, and the losers know they lost.

The register's version is doing the job of a Raft term, and whoever runs the register is running the consensus for you.

### Check it

- `(3, 3)`, `(4, 2)` and `(5, 1)` are safe. `(3, 2)` and `(2, 2)` are not.
- Shuffle the order in which nodes attempt the `cas`. There must always be exactly one winner.
- Break it on purpose: replace `cas` with an unconditional write. All three "win", and the last writer silently replaces the others, each of which still believes it leads.

### Take it further

1. Add a [lease](/distributed-systems/consensus/locks-and-leases/) to the election: the winner writes its name and an expiry time, and others may take over with a `cas` once it has expired. Then add a fencing token, using the version number itself.
2. Try grid quorums: arrange 9 nodes in a 3 by 3 square, let a commit quorum be any row and an election quorum be any column. Check with a variant of `safe` that every row meets every column, and note that both quorums are smaller than a majority.
3. Implement a witness: a third node that votes and stores the log but never applies it to a state machine. Work out what it must store for the cluster to stay safe when one of the two full replicas is lost.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
safe(N, Q1, Q2):
    every group of Q1 nodes shares a node with every group of Q2 nodes
    which is true exactly when Q1 + Q2 > N

elect by compare-and-swap:
    (value, version) = register.read()
    if register.cas(expected = version, new = my name): I lead
    else: someone else got there first
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations


def safe(n: int, q1: int, q2: int) -> bool:
    """Does every election quorum (q1) overlap every commit quorum (q2)?"""
    return all(set(a) & set(b) for a in combinations(range(n), q1) for b in combinations(range(n), q2))


class Register:
    """Stands in for etcd, a DynamoDB item, or an S3 object written with If-Match."""

    def __init__(self) -> None:
        self.value: str | None = None
        self.version = 0

    def read(self) -> tuple[str | None, int]:
        return self.value, self.version

    def cas(self, expected_version: int, new: str) -> bool:
        if self.version != expected_version:
            return False  # someone else changed it since you read
        self.value, self.version = new, self.version + 1
        return True


if __name__ == "__main__":
    n = 5
    for q1, q2 in [(3, 3), (4, 2), (5, 1), (3, 2), (2, 2)]:
        print(
            f"N={n} elect with {q1}, commit with {q2}: safe={safe(n, q1, q2)}, "
            f"commits survive {n - q2} down, elections survive {n - q1} down"
        )

    register = Register()
    seen = {name: register.read()[1] for name in ("n1", "n2", "n3")}  # all read version 0
    for name in ("n2", "n1", "n3"):  # then race to write
        won = register.cas(seen[name], name)
        print(f"{name} tries to become leader: {'wins' if won else 'loses'}")
    print("leader:", register.read())
```

</div>
</div>

Output:

```text
N=5 elect with 3, commit with 3: safe=True, commits survive 2 down, elections survive 2 down
N=5 elect with 4, commit with 2: safe=True, commits survive 3 down, elections survive 1 down
N=5 elect with 5, commit with 1: safe=True, commits survive 4 down, elections survive 0 down
N=5 elect with 3, commit with 2: safe=False, commits survive 3 down, elections survive 2 down
N=5 elect with 2, commit with 2: safe=False, commits survive 3 down, elections survive 3 down
n2 tries to become leader: wins
n1 tries to become leader: loses
n3 tries to become leader: loses
leader: ('n2', 1)
```

## Where it shows up

- **Google Spanner** supports witness replicas. Many cloud databases offer a similar "two regions plus a tie-breaker" layout.
- **CockroachDB** and others move leaseholders towards the workload and serve follower reads.
- **Apache Cassandra** has been adding general transactions on a leaderless protocol.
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
<p>Yes to the first: the surviving full replica and the witness are two of three, a majority, and both store the log. No to the second. If the last full replica is lost there is no copy of the data anywhere, only the witness's log, and if the witness is lost there is no majority.</p>
</details>

<details class="check">
<summary>A team implements leader election with a conditional write to a cache that replicates asynchronously and may briefly return old versions. What can go wrong?</summary>
<p>Two nodes can each read the old version from different replicas of the cache and each have their conditional write accepted by a different replica before the two replicas reconcile. Both believe they won. Compare-and-swap gives consensus only when the store itself is linearizable.</p>
</details>
