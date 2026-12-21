---
title: Gossip and Failure Detection
description: How a thousand machines keep track of who is alive and spread news without a central registry, by each telling a few random others. Epidemic protocols, the SWIM failure detector, and where gossip must not be used.
kind: concept
level: Intermediate
time: 13 min
prereqs:
  - /distributed-systems/foundations/partial-failure/
next:
  - /distributed-systems/scaling/the-log/
  - /distributed-systems/operations/overload/
papers:
  - demers-1987
  - das-2002
---

## The problem

A cluster has a thousand nodes. Each needs a rough idea of which others are alive, and each needs to hear about changes: a node joined, a node died, a setting changed.

A central registry is a bottleneck and one more thing that can fail. Having every node ping every other node costs a million messages per round. You want something with no centre, with a small fixed cost per node, that still works when a tenth of the messages are lost.

## Building the idea

### Step 1: Failure detection is always a guess

From the [foundations](/distributed-systems/foundations/partial-failure/): you cannot tell a dead node from a slow one. A detector can only trade speed against false alarms. A simple heartbeat with a fixed timeout is blunt. A better detector outputs a **suspicion level** that rises the longer a node stays silent, measured against how regular its past heartbeats were. Each application picks its own threshold. This is the **phi accrual** detector used by Cassandra and Akka.

### Step 2: Spread news the way rumours spread

Once per second, every node picks one other node **at random** and tells it everything new it knows. That is the whole protocol.

One node knows a rumour. After one round, two do. Then four, then eight. The number of informed nodes roughly doubles each round until almost everyone knows, with a short tail for the last few. A thousand nodes are covered in under 20 rounds. A million take about 35. The time grows with the **logarithm** of the cluster size.

This is a **gossip** or **epidemic** protocol. The mathematics is the same as for the spread of a disease.

### Step 3: Why it is so robust

- **No coordinator.** Every node runs the same loop. There is nothing central to fail.
- **Constant load.** Each node sends a fixed number of messages per round, whatever the cluster size.
- **Loss tolerant.** If a message is lost, the rumour reaches that node by another path a round or two later. No retries and no acknowledgements are needed.

### Step 4: What gets gossiped

Usually a table with one row per node: its address, its status and a **version number** that the node itself increases. When two nodes compare tables, each keeps the row with the higher version. That merge does not care about order or repeats. It is a small [CRDT](/distributed-systems/replication/crdts/).

### Step 5: SWIM, failure detection by gossip

SWIM is the best known design that does both jobs.

1. Each period, a node picks one random peer and sends **ping**.
2. If no **ack** comes back, it does not conclude anything yet. It asks a few other nodes to ping that peer for it. This **indirect ping** rules out a problem on its own link.
3. If nobody gets an ack, the peer is marked **suspect**, and that suspicion is gossiped.
4. If the suspect does not speak up within a timeout, it is declared **dead**.

A suspected node that is in fact alive hears the rumour about itself and refutes it by announcing a higher **incarnation number**. Membership updates travel piggybacked on the pings, so there is no separate gossip traffic.

### Step 6: Know what gossip cannot do

Gossip gives every node a view that is **eventually** the same. At any instant, two nodes may disagree about who is in the cluster. That is fine for hints: where to route a request, how loaded a peer is, which nodes are probably up.

It is **not** fine for decisions that must have one answer: who owns this partition, who is the leader, what the schema is. Those need [consensus](/distributed-systems/consensus/the-problem/). Several databases learned this the slow way and moved such decisions from gossip to Raft.

## Try it yourself

{% include viz.html type="gossip" %}

A grid of nodes. One knows a rumour (teal). The rest do not (grey).

1. Press **Step**. Each informed node tells one random node. Watch the count double.
2. Press **Play** and read the chart of informed nodes per round: slow start, steep middle, slow finish.
3. Raise the grid to 400 nodes. Count how few extra rounds it takes.
4. Set **message loss** to 30%. It still finishes, a few rounds later.
5. Switch to **SWIM**. Kill a node and follow the direct ping, the indirect pings, the suspicion and the declaration.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
every round, on every node that knows the rumour:
    repeat fanout times:
        peer = a node chosen at random
        send the rumour to peer          (it may be lost)

SWIM, every period, on every node:
    target = a random member
    send ping(target)
    if no ack:
        ask k other members to ping target for me
    if still no ack:
        mark target suspect and gossip it
        if no refutation before the timeout: mark target dead
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random


def rounds_to_spread(n: int, fanout: int, loss: float, seed: int) -> int:
    """How many rounds until all n nodes have heard a rumour that starts at one node."""
    rng = random.Random(seed)
    knows = [False] * n
    knows[0] = True
    rounds = 0
    while not all(knows):
        rounds += 1
        for _ in range(sum(knows) * fanout):  # every informed node tells `fanout` peers
            peer = rng.randrange(n)
            if rng.random() >= loss:
                knows[peer] = True
    return rounds


def average_rounds(n: int, fanout: int, loss: float = 0.0) -> float:
    runs = [rounds_to_spread(n, fanout, loss, seed) for seed in range(5)]
    return sum(runs) / len(runs)


if __name__ == "__main__":
    print(f"{'nodes':>7} {'fanout 1':>9} {'fanout 3':>9} {'fanout 3, 30% loss':>19}")
    for n in (10, 100, 1_000, 10_000):
        print(f"{n:>7} {average_rounds(n, 1):>9.1f} {average_rounds(n, 3):>9.1f} {average_rounds(n, 3, 0.3):>19.1f}")
```

</div>
</div>

Output:

```text
  nodes  fanout 1  fanout 3  fanout 3, 30% loss
     10       6.8       3.2                 3.8
    100      12.8       6.0                 7.2
   1000      17.8       8.0                 9.8
  10000      23.6      10.6                13.4
```

A thousand times more nodes costs only a few times more rounds. Losing 30% of messages adds a round or two.

## The papers

{% include paper.html id="demers-1987" %}

The origin of gossip protocols. Xerox ran a company-wide directory replicated at hundreds of sites, and keeping the copies in sync by direct mail between all of them was overloading the network. The authors borrowed the mathematics of epidemics and studied two styles. **Anti-entropy**: regularly compare your whole database with a random peer. **Rumour mongering**: pass on hot news until you keep meeting peers who already know it. The paper's analysis of how many rounds are needed, and how to make sure the last few sites are reached, is still what you will find inside current systems.

{% include paper.html id="das-2002" %}

SWIM stands for Scalable Weakly-consistent Infection-style Process Group Membership. Before it, membership protocols had every node heartbeat to every other, with cost growing as the square of the cluster size. SWIM separates detecting failures from spreading the news and makes both cheap. Sections 3 and 4 give the protocol described in step 5. HashiCorp's memberlist library, used by Consul, Nomad and Serf, is an implementation with refinements published in 2017 under the name Lifeguard.

## Where it shows up

- **Cassandra and ScyllaDB** gossip node state and use an accrual failure detector. ScyllaDB has since moved cluster topology and schema changes onto Raft, keeping gossip for liveness.
- **Consul, Nomad and Serf** use SWIM through the memberlist library.
- **Redis Cluster** nodes gossip over a dedicated "cluster bus".
- **Amazon's Dynamo** used gossip for membership and partition maps.
- **Bitcoin and other blockchains** spread transactions and blocks by gossip between peers.

## Limits

- **Views are only eventually the same.** For some seconds, nodes can disagree about who is alive.
- **False alarms under load.** A node that is busy, or paused by garbage collection, misses its pings and is declared dead. It then comes back. This "flapping" can itself cause load.
- **Convergence is fast, not instant.** On a very large cluster, a change takes tens of seconds to reach everyone.
- **Not for decisions.** Anything that needs exactly one answer belongs in a consensus system.
- **Table size.** Each node keeps a row per member. At tens of thousands of nodes, the table and its exchanges become significant.

## Check yourself

<details class="check">
<summary>Roughly how many more gossip rounds are needed for 1,000,000 nodes than for 1,000?</summary>
<p>Only about 15 to 20 more, on top of the 15 to 20 the smaller cluster needs. Coverage time grows with the logarithm of the size, so a thousand times more nodes roughly doubles the rounds.</p>
</details>

<details class="check">
<summary>In SWIM, why does a node ask others to ping a silent peer before suspecting it?</summary>
<p>The missing ack might be caused by a problem on the path between these two nodes only. If other nodes can reach the peer, it is alive. The indirect ping avoids blaming a healthy node for a local network fault.</p>
</details>

<details class="check">
<summary>A team uses gossip to decide which node owns each shard. What can go wrong?</summary>
<p>Two nodes with different views can both believe they own the same shard and both accept writes to it. Gossip only guarantees that views converge eventually. Ownership needs a single agreed answer at all times, which requires consensus.</p>
</details>
