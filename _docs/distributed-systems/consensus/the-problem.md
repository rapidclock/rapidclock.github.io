---
title: "Consensus: The Problem"
description: What it means for machines to agree, why agreement is the root of leader election, locks and replicated databases, why majorities are the key tool, and what the famous impossibility result does and does not rule out.
kind: concept
level: Intermediate
time: 20 min
prereqs:
  - /distributed-systems/replication/leader-follower/
  - /distributed-systems/replication/consistency-models/
next:
  - /distributed-systems/consensus/paxos/
  - /distributed-systems/consensus/raft-leader-election/
papers:
  - fischer-1985
  - dwork-1988
---

## The problem

On the [replication page](/distributed-systems/replication/leader-follower/), a leader died and a follower had to take over. The danger was two machines each deciding "I am the leader now". The fix sounds simple: the machines must **agree** on one leader.

Now try to write that down. Machines can crash at any moment. Messages can be lost or arrive late. No machine can tell a crashed peer from a slow one. Under those conditions, getting a group to settle on one value and never go back on it is the **consensus problem**. It took the field about a decade to solve well, and the solutions are the subject of this stage.

## Building the idea

### Step 1: State the goal exactly

Several nodes may each **propose** a value. A correct consensus algorithm guarantees:

- **Agreement.** No two nodes decide different values.
- **Validity.** The value decided was proposed by some node. (No inventing answers.)
- **Integrity.** A node decides at most once. A decision is final.
- **Termination.** Every node that stays up eventually decides.

The first three are safety properties: nothing bad ever happens. The last is a liveness property: something good eventually happens. The page on [partial failure](/distributed-systems/foundations/partial-failure/) introduced the split.

### Step 2: One problem behind many

A surprising number of problems turn out to be this one in disguise:

| You want | Which is agreeing on |
| --- | --- |
| Leader election | who the leader is |
| A lock service | who holds the lock |
| [Atomic commit](/distributed-systems/transactions/two-phase-commit/) | whether the transaction commits |
| A replicated database | the next change to apply |
| A linearizable store | the order of all operations |

Solve consensus once, as a reusable building block, and you get all of these.

### Step 3: Why the obvious attempts fail

**Attempt 1: a fixed boss decides.** The boss crashes. Everyone waits forever. This is the problem you started with.

**Attempt 2: accept the first proposal you hear, and a value wins when everyone has accepted it.** One crashed node means "everyone" never happens. Stuck.

**Attempt 3: a value wins when a majority has accepted it.** Better. But three proposers offer red, green and blue at the same time, and each acceptor hears a different one first. One vote each. No majority. Stuck. If you let acceptors change their minds to break the tie, you can no longer be sure an earlier majority's choice stays chosen. Unsafe.

Attempt 3 is close. Fixing its two flaws, in the right order, gives [Paxos](/distributed-systems/consensus/paxos/).

### Step 4: The power of majorities

Take five nodes. Pick any three. Pick any three again. The two groups share at least one node. Always.

```text
group 1:  A  B  C
group 2:        C  D  E      C is in both
```

This is the single most important fact in consensus. If a decision is recorded by a majority, then **any later majority contains someone who knows about it**. A decision can never be forgotten or contradicted, as long as every step consults a majority. The shared node is the system's memory.

It also sets the fault tolerance. With `2f + 1` nodes, a majority is `f + 1`, so the system keeps working with `f` nodes down: 3 nodes tolerate 1 failure, 5 tolerate 2. And it explains why even sizes are a waste: 4 nodes need 3 for a majority and still tolerate only 1.

### Step 5: The impossibility result

In 1985 Fischer, Lynch and Paterson proved something that sounds fatal. In a fully [asynchronous](/distributed-systems/foundations/partial-failure/) system, where messages can take arbitrarily long, **no deterministic algorithm can guarantee consensus if even one node might crash**. The result is known as **FLP**, after the authors.

The intuition: you cannot tell a crashed node from a slow one. At any point where the outcome still hangs on one node's message, the algorithm must either wait for it (and wait forever if the node is dead) or go ahead without it (and be wrong if the message was merely late). A hostile scheduler can keep the algorithm at such a point indefinitely.

### Step 6: What FLP does not say

It does not say consensus is impossible in practice. It says you cannot have guaranteed safety **and** guaranteed termination in the worst possible network.

So real algorithms make a deliberate choice:

- **Safety always.** Never two different decisions, no matter how badly the network behaves.
- **Termination when the network cooperates.** If messages start arriving within some bound for long enough, a decision is reached.

Real networks are [partially synchronous](/distributed-systems/foundations/partial-failure/): they misbehave for a while and then recover. This middle ground is called **partial synchrony**. Algorithms use timeouts and randomness to make progress during the good periods. FLP only promises that some unlucky schedule exists. Randomness makes hitting it forever vanishingly unlikely.

### Step 7: Where this is going

1. [Paxos](/distributed-systems/consensus/paxos/) agrees on a single value.
2. [A replicated log](/distributed-systems/consensus/replicated-log/) turns that into agreeing on a sequence, which is a database.
3. [Raft](/distributed-systems/consensus/raft-leader-election/) packages the same ideas to be easier to understand and build.

You can read Raft without Paxos. Reading Paxos first shows where Raft's rules come from.

## What people get wrong

- **"Consensus means everyone agrees."** It means nobody *disagrees*: no two nodes ever decide differently. Nodes that are down or cut off may not have decided at all yet.
- **"A majority vote is democracy: the most popular value wins."** The majority is not there to find the popular value. It is there so that any two decisions must share a witness, which makes contradiction impossible.
- **"More nodes make it more reliable, so use an even bigger cluster."** Four nodes tolerate one failure, exactly as three do, and every decision now waits for three replies. Size buys fault tolerance in steps of two, and costs speed every time.
- **"FLP means consensus cannot be done."** It means no algorithm can promise to *finish* under every possible timing. Real algorithms keep safety unconditionally and finish whenever the network behaves for a while.
- **"If the algorithm is stuck, something is broken."** Stuck is the safe failure. An algorithm that cannot reach a majority is supposed to stop. The dangerous failure is two different decisions.
- **"A timeout tells you the node is dead."** It tells you that you stopped waiting. Every consensus algorithm is designed around never having to know the difference.

## Try it yourself

{% include viz.html type="majority" %}

Five nodes in a ring. Click nodes to form two groups, one teal and one blue.

1. Make two groups of three. Try to make them not overlap.
2. Change the group size to two. Find two groups with no node in common. That gap is where two different decisions could hide.
3. Change the cluster to four nodes with groups of three. Count how many nodes can fail before no group can form.
4. Run the **Split vote** scenario: three proposers, three acceptors, first come first served.

## Build it by hand

You will build two small experiments. The first proves by exhaustion that any two majorities share a node, and that anything smaller than a majority does not. The second runs the "first come, first served" voting scheme from Step 3 and catches it getting stuck.

### Build 1: List every possible group

A group of nodes that is allowed to make a decision is called a **quorum**. To test a claim about quorums, generate all of them. `combinations(range(n), size)` yields every way to pick `size` nodes out of `n`.

```python
def always_overlap(n: int, size: int) -> bool:
    """Do any two groups of `size` nodes, out of n, share at least one node?"""
    groups = [set(g) for g in combinations(range(n), size)]
```

For 5 nodes and groups of 3 this gives 10 groups. Each is turned into a `set` so that two groups can be intersected.

### Build 2: Test every pair

Now ask the question for every pair of groups: do they have a node in common? `a & b` is the set of shared nodes, and an empty set counts as false.

```python
    return all(a & b for a, b in combinations(groups, 2))
```

`all(...)` is true only if every single pair overlaps. One counterexample anywhere makes it false. This is a proof by checking every case, which works because the numbers are small.

### Build 3: Print the table

```python
for n in range(3, 8):
    majority = n // 2 + 1
    print(
        f"{n} nodes: majority {majority}, tolerates {n - majority} down, "
        f"majorities always overlap: {always_overlap(n, majority)}, "
        f"groups of {majority - 1} always overlap: {always_overlap(n, majority - 1)}"
    )
```

For every cluster size, majorities always overlap and groups one smaller do not. The table also shows that 4 nodes tolerate one failure, the same as 3, which is why clusters have odd sizes.

### Build 4: A voting scheme that almost works

Now the scheme: each acceptor (a node that votes) takes the first proposal it hears and never changes its mind. A value wins with a majority of acceptors. The input describes, for each acceptor, the order in which proposals reached it.

```python
def first_come_first_served(arrival_order: dict[str, list[str]]) -> str | None:
    """Attempt 3: each acceptor keeps the first proposal it hears."""
    votes = Counter(order[0] for order in arrival_order.values())
    value, count = votes.most_common(1)[0]
    return value if count > len(arrival_order) // 2 else None
```

`order[0]` is the first proposal that acceptor heard, which is its vote. `Counter(...).most_common(1)` gives the leading value and its count. If that count is not a majority, the function returns `None`: no decision.

### Build 5: Break it with timing alone

```python
lucky = {"a1": ["red", "blue"], "a2": ["red", "green"], "a3": ["blue", "red"]}
split = {"a1": ["red", "blue"], "a2": ["green", "red"], "a3": ["blue", "green"]}
print("first come first served, two hear red first:", first_come_first_served(lucky))
print("first come first served, three-way split:   ", first_come_first_served(split))
```

In the first run two acceptors happen to hear red first, and red wins. In the second, the three proposals arrive in three different orders, every acceptor votes differently, and nobody may change their vote. No machine failed. The network's timing alone was enough.

### Check it

- For `n` from 3 to 7: majorities overlap, True. One smaller, False.
- The lucky run returns "red". The split run returns `None`.
- Break it on purpose: let acceptors change their vote to the most popular value they have heard of. Now find an arrival order where a value reaches a majority, one acceptor switches away, and a different value later reaches a majority. Being stuck was the safe failure. Two decisions is the dangerous one.

### Take it further

1. Add a crash to the lucky run: red has two votes, then one of those two acceptors dies. From the outside, can the survivors tell whether red was chosen? Write down what each survivor knows.
2. Generalise `always_overlap` to two different sizes: do all groups of size `q1` overlap all groups of size `q2`? You will find the rule `q1 + q2 > n`, which returns on the [last page of this stage](/distributed-systems/consensus/after-raft/).
3. Fix the voting scheme yourself before reading the Paxos page. Hint: let proposers try again with numbered attempts, and think about what an acceptor must promise.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
majority(n)   = n / 2, rounded down, plus 1
tolerates(n)  = n - majority(n)

claim: any two groups of size majority(n) share a node
why:   two groups with no node in common would need
       2 * majority(n) > n nodes
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter
from itertools import combinations


def always_overlap(n: int, size: int) -> bool:
    """Do any two groups of `size` nodes, out of n, share at least one node?"""
    groups = [set(g) for g in combinations(range(n), size)]
    return all(a & b for a, b in combinations(groups, 2))


def first_come_first_served(arrival_order: dict[str, list[str]]) -> str | None:
    """Attempt 3: each acceptor keeps the first proposal it hears."""
    votes = Counter(order[0] for order in arrival_order.values())
    value, count = votes.most_common(1)[0]
    return value if count > len(arrival_order) // 2 else None


if __name__ == "__main__":
    for n in range(3, 8):
        majority = n // 2 + 1
        print(
            f"{n} nodes: majority {majority}, tolerates {n - majority} down, "
            f"majorities always overlap: {always_overlap(n, majority)}, "
            f"groups of {majority - 1} always overlap: {always_overlap(n, majority - 1)}"
        )

    lucky = {"a1": ["red", "blue"], "a2": ["red", "green"], "a3": ["blue", "red"]}
    split = {"a1": ["red", "blue"], "a2": ["green", "red"], "a3": ["blue", "green"]}
    print("first come first served, two hear red first:", first_come_first_served(lucky))
    print("first come first served, three-way split:   ", first_come_first_served(split))
```

</div>
</div>

Output:

```text
3 nodes: majority 2, tolerates 1 down, majorities always overlap: True, groups of 1 always overlap: False
4 nodes: majority 3, tolerates 1 down, majorities always overlap: True, groups of 2 always overlap: False
5 nodes: majority 3, tolerates 2 down, majorities always overlap: True, groups of 2 always overlap: False
6 nodes: majority 4, tolerates 2 down, majorities always overlap: True, groups of 3 always overlap: False
7 nodes: majority 4, tolerates 3 down, majorities always overlap: True, groups of 3 always overlap: False
first come first served, two hear red first: red
first come first served, three-way split:    None
```

## Where it shows up

- **Kubernetes** stores all cluster state in etcd, which uses Raft. If etcd loses its majority, the cluster's control plane, the part that manages everything else, stops accepting changes.
- **Apache Kafka** has used a Raft-based controller quorum since version 4.0, replacing ZooKeeper.
- **Distributed SQL databases** such as Spanner, CockroachDB and TiDB run one consensus group per slice of data.
- **Coordination services** such as ZooKeeper and Consul exist to offer consensus to applications that should not build their own.

## The papers

One paper proves what cannot be done, and the other shows what can.

{% include paper.html id="fischer-1985" %}

{% include paper.html id="dwork-1988" %}

## Limits

- **Consensus gives agreement, not speed.** Every decision needs a round trip to a majority. Adding nodes makes it slower, not faster.
- **Even numbers buy nothing.** Use 3, 5 or 7. Two nodes are worse than one: either failure stops the pair.
- **A majority must be reachable.** Lose it, and the system stops making decisions. That is the [CP](/distributed-systems/replication/cap-and-pacelc/) choice.
- **It assumes nodes don't lie.** Crashed or slow, yes. Malicious, no. For that see [Byzantine faults](/distributed-systems/consensus/byzantine-faults/).
- **Don't write your own.** The algorithms are short and the bugs are subtle. Use an existing library or service.

## Check yourself

<details class="check">
<summary>A seven-node cluster is split by a network fault into groups of four and three. Which group can still make decisions, and how many more failures can it survive?</summary>
<p>The group of four, since a majority of seven is four. It has exactly a majority, so it cannot lose even one more node.</p>
</details>

<details class="check">
<summary>Why does "a decision is recorded by a majority" guarantee that a later leader, elected by a majority, will know about it?</summary>
<p>Any two majorities of the same cluster share at least one node. The node in both sets recorded the decision and takes part in the election, so the information reaches the new leader.</p>
</details>

<details class="check">
<summary>FLP proves consensus is impossible, yet etcd runs in production everywhere. Resolve the contradiction.</summary>
<p>FLP rules out an algorithm that always terminates in a fully asynchronous network. Practical algorithms keep safety unconditionally and only promise to terminate when the network behaves well for a while, which real networks do. Randomized timeouts make the endless bad schedule practically impossible.</p>
</details>
