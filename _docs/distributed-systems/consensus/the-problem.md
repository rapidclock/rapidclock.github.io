---
title: "Consensus: The Problem"
description: What it means for machines to agree, why agreement is the root of leader election, locks and replicated databases, why majorities are the key tool, and what the famous impossibility result does and does not rule out.
kind: concept
level: Intermediate
time: 45 min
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

A surprising number of problems turn out to be this one in disguise. At work it never introduces itself by name. It sounds like the left column.

| What somebody says | What has to be agreed on | What experts call it |
| --- | --- | --- |
| "The invoice run is set up on two servers. It must happen once each night." | who runs it tonight | a lock |
| "After the failure, both databases said they were the main one." | who leads now | leader election |
| "Two people got the same seat." | who came first | a conditional write |
| "The money left one account and never arrived on the other." | whether the transfer counts | [atomic commit](/distributed-systems/transactions/two-phase-commit/) |
| "The copies got the same changes in different orders." | which change is the next one | a replicated database |

The sign is always the same: **several may want something, and only one can have it.** Solve this once, as a reusable building block, and you get all five.

It is just as useful to know what is *not* in the table. Counting, collecting, copying things that never change, reading and overwriting a single value: all of that works without any agreement, as the last stage has shown.

### Step 3: Why the obvious attempts fail

**Attempt 1: a fixed boss decides.** The boss crashes. Everyone waits forever. This is the problem you started with.

**Attempt 2: accept the first proposal you hear, and a value wins when everyone has accepted it.** One crashed node means "everyone" never happens. Stuck.

**Attempt 3: a value wins when a majority has accepted it.** Better. But three proposers offer red, green and blue at the same time, and each **acceptor** (a node that votes) hears a different one first. One vote each. No majority. Stuck. If you let acceptors change their minds to break the tie, a value may have a majority at noon, somebody is told "it's red", and at one minute past noon blue has the majority. You will make this happen in Build 6. Unsafe.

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

You will build three small experiments. The first proves by exhaustion that any two majorities share a node, and that anything smaller than a majority does not. The second runs the "first come, first served" voting scheme from Step 3 and catches it getting stuck. The third repairs that in the obvious way, and catches something worse.

### Build 1: List every possible group

A group of nodes that is allowed to make a decision is called a **quorum**. To test a claim about quorums, generate all of them. `combinations(range(n), size)` yields every way to pick `size` nodes out of `n`.

```python
from collections import Counter
from itertools import combinations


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
print("nodes  majority  may fail  majorities overlap  one fewer overlaps")
for n in range(3, 8):
    m = n // 2 + 1
    print(f"{n:5} {m:9} {n - m:9}  {always_overlap(n, m)!s:18}  {always_overlap(n, m - 1)}")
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

### Build 6: The repair that is worse

Stuck is annoying. So let the acceptors be more flexible: each one supports the value that it has heard *most often* so far. Now the order in time matters, so the messages come in one by one, and after each of them we look whether some value has a majority.

```python
def decisions(messages: list[tuple[str, str]], acceptors: int) -> list[str]:
    """Now acceptors may switch to the value they have heard most often."""
    heard: dict[str, Counter] = {}
    decided: list[str] = []
    for acceptor, value in messages:  # one message after the other
        heard.setdefault(acceptor, Counter())[value] += 1
        votes = Counter(h.most_common(1)[0][0] for h in heard.values())
        winner, count = votes.most_common(1)[0]
        if count > acceptors // 2 and winner not in decided:
            decided.append(winner)  # from now on, somebody may rely on it
    return decided
```

```python
messages = [("a1", "red"), ("a2", "red"), ("a3", "blue"), ("a2", "blue"), ("a2", "blue")]
print("acceptors may change their minds:")
print("  after three messages:", decisions(messages[:3], 3))
print("  after five messages: ", decisions(messages, 3))
```

After three messages, a1 and a2 support red. That is a majority, and somewhere a client is told "it is red". Then two more messages for blue reach a2, which changes its mind, and blue has a majority too. Two decisions, both by the rules.

This is the danger that this whole stage is about. Compare the two failures. Being stuck costs time. Two decisions cost trust: two leaders, two owners of a seat, two invoices. Every algorithm on the next pages would rather be stuck than decide twice.

### Check it

- For `n` from 3 to 7: majorities overlap, True. One smaller, False.
- The lucky run returns "red". The split run returns `None`.
- With the flexible acceptors the list must hold two values, red and blue.
- Break it on purpose: take away one of the last two messages for blue. Now there is only one decision, and all looks well. The scheme has not become any safer. It was lucky, as it will be on most days. That is why the next page does not trust examples, and argues with the shared node.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **What do the survivors know?** Two acceptors have voted red, one of them dies, and the third one votes blue. Write down what the two survivors can see. Can they tell whether red was chosen? (No. The same picture fits "red was chosen", "blue was chosen" and "nothing was chosen")
2. **Groups of two sizes.** Do all groups of `q1` nodes overlap all groups of `q2`? Try every size and find the rule. (`q1 + q2 > n`. It returns on the [last page of this stage](/distributed-systems/consensus/after-raft/))
3. **Repair the voting scheme yourself.** Let proposers try again with numbered attempts, and think about what an acceptor has to promise. Give yourself ten minutes. You will probably fail, and that is the purpose: afterwards you know what the rules on the next page are good for. (The box shows the three attempts that everybody makes)

<details class="check" markdown="1">
<summary>Solution 1: what the survivors know</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    survivors = ["red", "blue"]  # the third acceptor is dead
    for silent in ("red", "blue", "nothing yet"):
        value, count = Counter([*survivors, silent]).most_common(1)[0]
        result = f"{value} was chosen" if count == 2 else "nothing was chosen"
        print(f"the dead one had voted for {silent:12} -> {result}")
```

```text
the dead one had voted for red          -> red was chosen
the dead one had voted for blue         -> blue was chosen
the dead one had voted for nothing yet  -> nothing was chosen
```

The survivors see one red and one blue in all three cases. So they cannot tell whether red was chosen, blue was chosen, or neither. And still they must not go against a decision that somebody may already rely on.

This is the hardest moment in the whole subject, and Paxos is the answer to it. Keep it in mind when you read the next page: a new proposer finds *traces* of votes, cannot know whether they were enough, and has to act so that it is right in all three cases.

</details>

<details class="check" markdown="1">
<summary>Solution 2: groups of two sizes</summary>

```python
# Goes below the program from "In code".
def overlap(n: int, q1: int, q2: int) -> bool:
    seconds = [set(group) for group in combinations(range(n), q2)]
    return all(set(a) & b for a in combinations(range(n), q1) for b in seconds)


if __name__ == "__main__":
    for q1 in range(1, 6):
        good = [q2 for q2 in range(1, 6) if overlap(5, q1, q2)]
        print("5 nodes, groups of", q1, "always meet groups of", good)
    rule_holds = all(
        overlap(n, q1, q2) == (q1 + q2 > n)
        for n in range(1, 8)
        for q1 in range(1, n + 1)
        for q2 in range(1, n + 1)
    )
    print("the rule q1 + q2 > n holds for every n up to 7:", rule_holds)
```

```text
5 nodes, groups of 1 always meet groups of [5]
5 nodes, groups of 2 always meet groups of [4, 5]
5 nodes, groups of 3 always meet groups of [3, 4, 5]
5 nodes, groups of 4 always meet groups of [2, 3, 4, 5]
5 nodes, groups of 5 always meet groups of [1, 2, 3, 4, 5]
the rule q1 + q2 > n holds for every n up to 7: True
```

It is the rule `R + W > N` from the page on [quorums](/distributed-systems/replication/quorums/), found again. A majority is only the case where both groups have the same size. If one kind of group is asked rarely, it may be large, and the frequent kind small.

</details>

<details class="check" markdown="1">
<summary>Solution 3: three attempts that everybody makes</summary>

**"Try again with a new number, and an acceptor throws away its older vote."** Then red may have had its two votes under number 1, and number 2 comes with blue. The acceptors throw red away, and blue is chosen as well. We let a program run this scheme in all 720 orders of six messages: 264 of them end with two decisions.

**"Before you try again, ask everybody what they voted for."** Better. But while you ask, the old proposer is still on its way with more votes for red. You hear "nothing yet" from somebody who votes for red one second later.

**"Then an acceptor that has been asked must not accept anything older any more."** Now you are close. What is missing is only what you do with the answers: if you hear of any vote, you must give up your own value and carry that one forward, because it *might* have been chosen.

A number for each attempt, a promise not to accept older ones, and "adopt what you find". These three together are Paxos.

</details>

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


def decisions(messages: list[tuple[str, str]], acceptors: int) -> list[str]:
    """Now acceptors may switch to the value they have heard most often."""
    heard: dict[str, Counter] = {}
    decided: list[str] = []
    for acceptor, value in messages:  # one message after the other
        heard.setdefault(acceptor, Counter())[value] += 1
        votes = Counter(h.most_common(1)[0][0] for h in heard.values())
        winner, count = votes.most_common(1)[0]
        if count > acceptors // 2 and winner not in decided:
            decided.append(winner)  # from now on, somebody may rely on it
    return decided


if __name__ == "__main__":
    print("nodes  majority  may fail  majorities overlap  one fewer overlaps")
    for n in range(3, 8):
        m = n // 2 + 1
        print(f"{n:5} {m:9} {n - m:9}  {always_overlap(n, m)!s:18}  {always_overlap(n, m - 1)}")

    lucky = {"a1": ["red", "blue"], "a2": ["red", "green"], "a3": ["blue", "red"]}
    split = {"a1": ["red", "blue"], "a2": ["green", "red"], "a3": ["blue", "green"]}
    print("first come first served, two hear red first:", first_come_first_served(lucky))
    print("first come first served, three-way split:   ", first_come_first_served(split))

    messages = [("a1", "red"), ("a2", "red"), ("a3", "blue"), ("a2", "blue"), ("a2", "blue")]
    print("acceptors may change their minds:")
    print("  after three messages:", decisions(messages[:3], 3))
    print("  after five messages: ", decisions(messages, 3))
```

</div>
</div>

Output:

```text
nodes  majority  may fail  majorities overlap  one fewer overlaps
    3         2         1  True                False
    4         3         1  True                False
    5         3         2  True                False
    6         4         2  True                False
    7         4         3  True                False
first come first served, two hear red first: red
first come first served, three-way split:    None
acceptors may change their minds:
  after three messages: ['red']
  after five messages:  ['red', 'blue']
```

## At work: see it, write it down, borrow it

You will hardly ever write a consensus algorithm. What you need is to notice that you have the problem, before the first night on which it goes wrong. Try it twice.

{% include drill.html id="ds-needs-agreement" %}

{% include drill.html id="ds-agree-on-what" %}

Once you can write the question down, borrow the decision from a system that knows how to decide. Often you already have one, because a database with a unique key will do. Look at this function as the thing that this page has described: you propose, and you get back what was decided.

```python
import sqlite3


def propose(db: sqlite3.Connection, question: str, value: str) -> str:
    """The first proposal fixes the answer. Everybody gets the same one."""
    with db:
        db.execute("INSERT OR IGNORE INTO decisions VALUES (?, ?)", (question, value))
    row = db.execute("SELECT answer FROM decisions WHERE question = ?", (question,))
    return row.fetchone()[0]


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE decisions (question TEXT PRIMARY KEY, answer TEXT)")
    for night in ("2026-12-24", "2026-12-25"):
        for server in ("s1", "s2") if night.endswith("24") else ("s2", "s1"):
            winner = propose(db, f"who sends the invoices of {night}?", server)
            print(night, server, "does it" if winner == server else f"leaves it to {winner}")
```

```text
2026-12-24 s1 does it
2026-12-24 s2 leaves it to s1
2026-12-25 s2 does it
2026-12-25 s1 leaves it to s2
```

Check it against Step 1. Nobody ever hears a different answer. The answer was proposed by somebody. It never changes. And it is there as soon as the database answers.

That last one is the catch. If the database is a single machine, you have built "a fixed boss decides", attempt 1 from Step 3. For an invoice run that is perfectly fine, because it can wait until the database is back. If it is not fine, use a system in which several machines stand behind the answer: etcd, ZooKeeper or Consul, a cloud store with conditional writes, or a database that replicates with Paxos or Raft. The rest of this stage shows how those do it, and what they cannot do for you.

And what if s1 wins, starts, and dies in the middle? The decision is made, and the invoices are not sent. That is the next question to write down, and the page on [locks and leases](/distributed-systems/consensus/locks-and-leases/) deals with it.

## Where it shows up

- **Kubernetes** stores all cluster state in etcd, which uses Raft. If etcd loses its majority, the cluster's control plane, the part that manages everything else, stops accepting changes.
- **Apache Kafka** agrees on its own state with a group of controllers that run a kind of Raft. It was ready for use in version 3.3, and since 4.0 it is the only way. Before that, Kafka needed ZooKeeper for it.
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
