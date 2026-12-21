---
title: Consensus After Raft
description: The ideas that came after Multi-Paxos and Raft. Quorums that need not be majorities, protocols with no leader, cheap tie-breakers, and the growing habit of borrowing consensus from a storage service.
kind: concept
level: Advanced
time: 13 min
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

Raft and Multi-Paxos share three properties that hurt in some settings:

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

If you have access to one small strongly consistent store, any group of machines can agree on something by racing to [compare-and-swap](/distributed-systems/foundations/concurrency-problems/) a value in it. The first to succeed wins, and the others see the result. Leader election becomes:

```text
read (leader, version)
if no leader or its lease has expired:
    compare_and_swap(expected version, new leader = me)
```

The store might be etcd, a DynamoDB table with conditional writes, or an object in S3 written with an `If-Match` header. Someone else runs the Paxos underneath. This is not a shortcut around the theory. Maurice Herlihy proved in 1991 that compare-and-swap is **universal**: with it, any number of processes can solve consensus. The page on [object storage](/distributed-systems/frontier/object-storage/) shows how far this idea has gone.

### Step 6: Prove it, don't trust it

Every protocol on this page is subtle enough that confident, published designs have been wrong. The response has been tooling. New protocols now arrive with a machine-checkable specification, usually in TLA+, and implementations are run through millions of simulated failures. Both are covered under [testing](/distributed-systems/operations/testing/).

## Try it yourself

{% include viz.html type="majority" mode="flexible" %}

A cluster with two sliders: the election quorum `Q1` and the commit quorum `Q2`.

1. With five nodes, set both to 3. Click out one of each. They overlap.
2. Set `Q2 = 2` and `Q1 = 4`. Still safe. Notice how small the commit group is.
3. Set `Q2 = 2` and `Q1 = 3`. Find a commit group and an election group with no node in common. The new leader would miss the committed command.
4. With `Q1 = 4`, take two nodes down. Commits still work. Can a new leader be elected?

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

## The papers

{% include paper.html id="howard-2016" %}

A short paper with a surprising result about an algorithm people had studied for 25 years. Howard, Malkhi and Spiegelman observe that Paxos's proof never used the fact that two phase-2 quorums overlap, and so that requirement can go. The paper is easy to read if you know Paxos, and it changed how people talk about quorums. Kafka's replication, where a variable set of in-sync replicas acknowledges writes and a separate controller handles elections, can be seen as a relative of this idea.

{% include paper.html id="moraru-2013" %}

The EPaxos paper. Its introduction lays out the case against a single leader clearly: the leader is a bottleneck, it is in the wrong place for most clients, and its failure causes a pause. Read sections 1 to 3 for the idea and the fast path. The details of recovery are intricate, and a 2021 follow-up paper ("EPaxos Revisited") corrected and re-evaluated parts of it. Apache Cassandra's newer transaction protocol, Accord, is a leaderless design in this family.

{% include paper.html id="herlihy-1991" %}

A theory paper with very practical consequences. Herlihy ranks shared objects by how many processes can reach consensus using them. A plain read/write register: only one. A queue or a test-and-set flag: two. **Compare-and-swap: any number.** That makes compare-and-swap a universal building block, and it is the reason a storage service that offers conditional writes can stand in for a consensus protocol.

## Where it shows up

- **Google Spanner** supports witness replicas. Many cloud databases offer a similar "two regions plus a tie-breaker" layout.
- **CockroachDB** and others move leaseholders towards the workload and serve follower reads.
- **Apache Cassandra** has been adding general transactions on a leaderless protocol.
- **Kubernetes controllers**, **Delta Lake** and **Apache Iceberg** commits, and many newer databases elect leaders or commit changes by compare-and-swap against a store that someone else keeps consistent.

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
