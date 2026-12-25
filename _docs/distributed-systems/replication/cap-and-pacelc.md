---
title: CAP and PACELC
description: During a network partition a replicated system must either refuse some requests or let its copies disagree. What the CAP theorem really says, what people wrongly think it says, and the latency trade that applies every day.
kind: concept
level: Intermediate
time: 17 min
prereqs:
  - /distributed-systems/replication/consistency-models/
next:
  - /distributed-systems/replication/quorums/
  - /distributed-systems/replication/crdts/
papers:
  - gilbert-2002
  - abadi-2012
---

## The problem

Your data lives in two data centers. The link between them is cut. Both are still running and both still have customers.

A customer on each side updates the same account. Each data center has two options. Accept the write, knowing the other side cannot be told, so the copies now disagree. Or refuse the write, so the customer sees an error.

There is no third option. That is the whole of the CAP theorem. The rest of this page is about stating it carefully, because it is the most misquoted result in the field.

## Building the idea

### Step 1: The three letters, precisely

- **C, consistency.** Here it means [linearizability](/distributed-systems/replication/consistency-models/): the system behaves like one copy.
- **A, availability.** Every request that reaches a working node gets a real answer, not an error or a timeout.
- **P, partition tolerance.** The system keeps its promises even when the network drops messages between nodes.

### Step 2: The proof is a picture

```text
   client 1               client 2
      |                      |
   [ node 1 ]   --X--   [ node 2 ]
   write x = 1             read x
```

The link is cut. Client 1 writes `x = 1` to node 1 and is told ok. Client 2 reads `x` from node 2. Node 2 has not heard about the write and cannot.

- If node 2 answers, it answers with the old value. Not consistent.
- If node 2 refuses or waits, it is not available.

### Step 3: It is not "pick two of three"

That slogan suggests you could pick C and A and skip P. You cannot skip P. Partitions are something the network does to you, not a feature you decline. The real choice is: **when a partition happens, do you give up C or A?**

- **CP**: stay consistent, and refuse some requests.
- **AP**: answer everything, and let copies diverge for a while.

And the choice is per operation, not per system. A shop can be AP for the shopping cart and CP for payment.

### Step 4: CP rarely means "everything is down"

With three nodes split two against one, the side with two nodes is a majority. It can keep serving reads and writes consistently. Only the lone node must refuse. So "unavailable" under CP usually means "clients stuck on the minority side get errors". This is why majorities matter so much in [consensus](/distributed-systems/consensus/the-problem/).

### Step 5: PACELC, the trade you make every day

Partitions are rare. Daniel Abadi pointed out that CAP says nothing about the other 99.9% of the time, when there is a different trade. To be consistent, a replica must check with others before answering, and that takes time.

**PACELC**: if there is a **P**artition, choose **A** or **C**. **E**lse, choose **L**atency or **C**onsistency.

| System | During a partition | Otherwise |
| --- | --- | --- |
| Dynamo-style stores (Cassandra, Riak) | A | L |
| Spanner, etcd, CockroachDB | C | C |
| Single-leader database with async replicas | A, if you read replicas | L |

The second column is the one you feel in normal operation. A strongly consistent write across regions costs a cross-region round trip every time, partition or not.

### Step 6: A way around, for some programs

Some computations never need coordination. If your program only ever accumulates facts and never retracts one, such as adding items to a set, the order of arrival cannot change the final answer. This is the **CALM** principle: programs that are monotonic can be consistent without coordination. It is the theory behind [CRDTs](/distributed-systems/replication/crdts/).

## What people get wrong

- **"Pick two of three."** Partitions are not optional, so the only choice is what to do when one happens: answer with possibly stale data, or do not answer.
- **"A CP system is down during a partition."** Its majority side carries on. Only clients that can reach nothing but the minority get errors, and often they can be redirected.
- **"An AP system is always available, so it never fails."** Availability in CAP means every working node answers. It says nothing about the answer being useful, and nothing about a node that is overloaded or crashed.
- **"CAP's consistency is the C in ACID."** In CAP it means linearizability, a property of replicated single operations. In ACID it means your data obeys its rules. They share a word.
- **"We are CP" or "we are AP" describes a system.** It describes one operation in one configuration. The same database can be either, depending on a read's consistency setting.
- **"Eventual consistency is the price of surviving partitions."** Mostly it is the price of low latency. Partitions are rare. The round trip to a quorum is paid on every single request, which is the point of PACELC.

## Try it yourself

{% include viz.html type="cap-partition" %}

Three nodes holding one value, with clients on each.

1. Choose **CP**. Press **Partition** to cut off one node. Write on the majority side, then try to read and write on the minority side.
2. Choose **AP** and repeat. Both sides accept writes. Look at the values.
3. Press **Heal**. In CP mode the lone node catches up. In AP mode the nodes hold conflicting values and something must resolve them.
4. Cut the cluster so that no side has a majority. In CP mode nobody can write.

## Build it by hand

You will build a three-node cluster as one small class, cut its network, and run the same requests in two modes. The mode is one `if` statement, and that `if` is the whole CAP choice.

### Build 1: Nodes and who can reach whom

The cluster holds each node's copy of one value, and a list of groups. Nodes in the same group can talk to each other. A healthy network is one group containing everyone.

```python
class Cluster:
    def __init__(self, mode: str) -> None:
        self.mode = mode  # "CP" or "AP"
        self.data = {"n1": "red", "n2": "red", "n3": "red"}
        self.groups = [{"n1", "n2", "n3"}]  # which nodes can reach each other
```

### Build 2: Cut the network

A **partition** splits the nodes into groups that cannot reach each other. Model it by replacing the group list. Two helpers answer the questions every node will need to ask: who can I reach, and is that more than half of the cluster?

```python
    def partition(self, *groups: set[str]) -> None:
        self.groups = list(groups)

    def group_of(self, node: str) -> set[str]:
        return next(g for g in self.groups if node in g)

    def has_majority(self, node: str) -> bool:
        return len(self.group_of(node)) > len(self.data) // 2
```

`len(self.data) // 2` is 1 for three nodes, so a group needs at least two. A node can count the peers it can reach. What it cannot know is whether the others are dead or only cut off, which is why it must decide from the count alone.

### Build 3: Writes

A write reaches every node in the writer's group. The mode decides what happens on the smaller side of a partition.

```python
    def write(self, node: str, value: str) -> str:
        if self.mode == "CP" and not self.has_majority(node):
            return "refused"
        for peer in self.group_of(node):
            self.data[peer] = value
        return "ok"
```

The first two lines are the choice. In CP mode a node that cannot reach a majority refuses, giving up availability to stay consistent. In AP mode the `if` is skipped and the node accepts the write, knowing the other side will not see it.

### Build 4: Reads

Reads face the same choice. A minority node may be holding a value the majority has since replaced.

```python
    def read(self, node: str) -> str:
        if self.mode == "CP" and not self.has_majority(node):
            return "refused"
        return self.data[node]
```

### Build 5: Same requests, both modes

Cut `n3` off, write on both sides, read on the small side.

```python
for mode in ("CP", "AP"):
    c = Cluster(mode)
    c.partition({"n1", "n2"}, {"n3"})
    print(f"{mode}: write blue at n1  -> {c.write('n1', 'blue')}")
    print(f"{mode}: write green at n3 -> {c.write('n3', 'green')}")
    print(f"{mode}: read at n3        -> {c.read('n3')}")
    print(f"{mode}: after the partition, data = {c.data}")
```

In CP mode `n3` refuses twice and all three nodes that answer agree. In AP mode every request succeeds, and when the partition ends the nodes hold blue, blue and green.

### Check it

- CP: one "ok" and two "refused". Final data has no green in it.
- AP: no "refused". Final data has two different values.
- Partition into three groups of one in CP mode. Every write must be refused.
- Break it on purpose: change `>` to `>=` in `has_majority` and split four nodes two and two. Both halves think they are a majority, both accept writes, and CP mode has silently become AP.

### Take it further

1. Add `heal()`. In CP mode the minority copies the majority's value. In AP mode you must pick: [last write wins](/distributed-systems/time/physical-clocks/) needs a timestamp, and keeping both needs [version vectors](/distributed-systems/time/vector-clocks/).
2. Add the PACELC half. Give each node pair a delay and make a write in normal operation either wait for all nodes or return after one. Print latency next to the chance of a stale read.
3. Allow CP reads on the minority side but mark them "possibly stale". Many real systems offer exactly this as a per-request option.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
on write(value) at a node:
    group = the nodes I can currently reach, including me
    if mode is CP and group is not a majority:
        refuse
    else:
        store value on every node in group
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Cluster:
    def __init__(self, mode: str) -> None:
        self.mode = mode  # "CP" or "AP"
        self.data = {"n1": "red", "n2": "red", "n3": "red"}
        self.groups = [{"n1", "n2", "n3"}]  # which nodes can reach each other

    def partition(self, *groups: set[str]) -> None:
        self.groups = list(groups)

    def group_of(self, node: str) -> set[str]:
        return next(g for g in self.groups if node in g)

    def has_majority(self, node: str) -> bool:
        return len(self.group_of(node)) > len(self.data) // 2

    def write(self, node: str, value: str) -> str:
        if self.mode == "CP" and not self.has_majority(node):
            return "refused"
        for peer in self.group_of(node):
            self.data[peer] = value
        return "ok"

    def read(self, node: str) -> str:
        if self.mode == "CP" and not self.has_majority(node):
            return "refused"
        return self.data[node]


if __name__ == "__main__":
    for mode in ("CP", "AP"):
        c = Cluster(mode)
        c.partition({"n1", "n2"}, {"n3"})
        print(f"{mode}: write blue at n1  -> {c.write('n1', 'blue')}")
        print(f"{mode}: write green at n3 -> {c.write('n3', 'green')}")
        print(f"{mode}: read at n3        -> {c.read('n3')}")
        print(f"{mode}: after the partition, data = {c.data}")
```

</div>
</div>

Output:

```text
CP: write blue at n1  -> ok
CP: write green at n3 -> refused
CP: read at n3        -> refused
CP: after the partition, data = {'n1': 'blue', 'n2': 'blue', 'n3': 'red'}
AP: write blue at n1  -> ok
AP: write green at n3 -> ok
AP: read at n3        -> green
AP: after the partition, data = {'n1': 'blue', 'n2': 'blue', 'n3': 'green'}
```

In CP mode the lone node refuses, and all three copies can be brought back in line once the network heals. In AP mode every request succeeded, and the cluster now holds two different answers.

## Where it shows up

- **Choosing a database.** "Is it CP or AP?" is the first question, and "what does it do when there is no partition?" should be the second.
- **Multi-region design.** A CP system spanning regions pays cross-region latency on every write. An AP system is fast everywhere and needs conflict handling.
- **Mixed designs.** Many applications keep a CP core for money and identity and an AP edge for carts, feeds and counters.
- **Incident reviews.** A surprising number of outages come down to a system that behaved as AP when its owners believed it was CP.

## The papers

Eric Brewer proposed CAP as a conjecture in a conference keynote in 2000. Two years later it was stated precisely and proved.

{% include paper.html id="gilbert-2002" %}

{% include paper.html id="abadi-2012" %}

## Limits

- **CAP is narrow.** It covers one consistency model, one definition of availability and one kind of fault. It says nothing about latency, about nodes crashing, or about weaker models that sit between the two extremes.
- **There is no "CA" distributed system.** A system that claims it is assuming partitions never happen. They do. A well-known 2014 survey by Bailis and Kingsbury collected years of public evidence.
- **AP is not free.** Divergent copies have to be reconciled, and the merge logic is yours to write unless you use [CRDTs](/distributed-systems/replication/crdts/).
- **Availability in the theorem is absolute.** Real systems care about "available enough". A CP system with a healthy majority is, in practice, highly available.

## Check yourself

<details class="check">
<summary>A five-node CP cluster is split three against two. Which clients get errors?</summary>
<p>Only the clients whose requests land on the two-node side. The three-node side holds a majority and keeps working consistently.</p>
</details>

<details class="check">
<summary>Why is "we chose consistency and availability, so we gave up partition tolerance" not a real option?</summary>
<p>You don't choose whether partitions occur. When one does, the two-node picture applies, and the system must either answer with possibly stale data or not answer. Claiming CA only means the behaviour during a partition is undefined.</p>
</details>

<details class="check">
<summary>A database is described as PC/EC. What does it do during a partition, and what does it cost you when the network is healthy?</summary>
<p>During a partition it stays consistent and refuses requests on the minority side. In normal operation it also chooses consistency over latency, so each write waits for a round trip to a majority of replicas.</p>
</details>

<details class="check">
<summary>Replicas sit in Virginia, Frankfurt and Singapore. Round trips are about 90 ms between Virginia and Frankfurt and about 220 ms between Virginia and Singapore. With no partition anywhere, what does a consistent write cost a client in Virginia, and which letter of PACELC is that?</summary>
<p>The write must reach a majority, two of three, so it waits for the nearer of the other two: about 90 ms, every time. That is the "else" half of PACELC, choosing consistency over latency. A store that answered from Virginia alone and replicated in the background would take a millisecond or two and could lose or reorder that write.</p>
</details>

<details class="check">
<summary>A system answers every read from the nearest replica, and replicas sync in the background. A partition lasts ten minutes. Classify it with PACELC, and say what a user on each side can observe.</summary>
<p>PA/EL: available during a partition, and favouring latency otherwise. During the ten minutes, users on each side see only their own side's writes, and the same key can hold different values on the two sides. After it heals the copies converge, by whatever conflict rule the store uses, and one side's writes may be discarded if that rule is last write wins.</p>
</details>
