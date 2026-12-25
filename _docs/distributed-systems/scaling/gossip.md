---
title: Gossip and Failure Detection
description: How a thousand machines keep track of who is alive and spread news without a central registry, by each telling a few random others. Epidemic protocols, the SWIM failure detector, and where gossip must not be used.
kind: concept
level: Intermediate
time: 70 min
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

For ten servers, or for fifty, this is easy. *Keep one list in one place*, and let every server report there every few seconds. That is the right answer for most teams, and the section "At work" shows how to do it well.

It goes further than most people think. A thousand servers that report every five seconds are 200 small writes a second, and one ordinary database does that on the side. If the list must never be away, three machines keep it together, with [consensus](/distributed-systems/consensus/locks-and-leases/). Kubernetes does it like that. Each server renews a line in one common store every ten seconds, and the system is made for [up to 5,000 servers](https://kubernetes.io/docs/setup/best-practices/cluster-large/).

But ten thousand nodes? Or a thousand, spread over several data centers that can lose each other? Now the one place gets every report and every question, and for all who can't reach it, nobody is alive. Having every node ask every other one is no way out: with a thousand of them, that is a million messages per second. You want something with no center, with a small fixed cost per node, that still works when a tenth of the messages are lost.

## Building the idea

### Step 1: Failure detection is always a guess

From the [foundations](/distributed-systems/foundations/partial-failure/): you cannot tell a dead node from a slow one. A **failure detector**, the component that guesses which nodes have died, can only trade speed against false alarms. A simple heartbeat (a regular "I am alive" message) with a fixed timeout is blunt. A better detector outputs a **suspicion level** that rises the longer a node stays silent, measured against how regular its past heartbeats were. Each application picks its own threshold. This is the **phi accrual** detector used by Cassandra and Akka.

### Step 2: Spread news the way rumours spread

Once per second, every node picks one other node **at random** and tells it everything new it knows. That is the whole protocol. One such second, in which everybody has told somebody, is called a *round*.

One node knows a rumour. After one round, two do. Then four, then eight. The number of informed nodes roughly doubles each round until almost everyone knows, with a short tail for the last few. A thousand nodes are covered in under 20 rounds. A million take about 35.

Look at how slowly that grows. Each time the cluster becomes *ten times* larger, you need about five more rounds, always the same number. That is what people mean when they say that the time grows with the **logarithm** of the cluster size.

This is a **gossip** or **epidemic** protocol. The mathematics is the same as for the spread of a disease.

### Step 3: Why it is so robust

- **No coordinator.** Every node runs the same loop. There is nothing central to fail.
- **Constant load.** Each node sends a fixed number of messages per round, whatever the cluster size.
- **Loss tolerant.** If a message is lost, the rumour reaches that node by another path a round or two later. No retries and no acknowledgements are needed.

### Step 4: What gets gossiped

Usually a table with one row per node: its address, its status and a **version number**. When two nodes meet, they compare their tables, and for each row both keep the newer one. Which one is newer?

- The row with the **higher number** wins, always.
- Only the node itself may raise the number of its row. Nobody else knows its new address, so nobody else can invent a newer row. So the node must never forget its number, or it can't speak for itself any more: see [the first pitfall](#a-node-starts-again-which-number-does-it-give-its-own-row).
- The others can say one thing about it: "I can't reach it." They mark the row as *suspect* or *dead*, and leave the number as it is. **At the same number, dead beats suspect, and suspect beats alive.**

Let us play it through. Node 7 has the row *number 4, alive*. Somebody can't reach it and spreads *number 4, suspect*. That beats "number 4, alive", so everybody hears about the suspicion. Node 7 hears it too. If it is alive, it raises its number and spreads *number 5, alive*. That beats everything with a 4 in it. And if node 7 says nothing for a while, the others *treat* it as dead. That is still a guess (Step 1). Perhaps it is only cut off from everybody.

This merge does not care about order or repeats. You can hear the same news three times, or the old news after the new one, and end up with the same table. It is a small [CRDT](/distributed-systems/replication/crdts/).

Two styles of exchange are in use, usually together. Passing on only what is new, for as long as it is news, is **rumour mongering**: cheap, fast, and with a small chance of missing someone. Comparing whole tables with a random peer every so often is **anti-entropy**: more expensive, and certain to repair whatever the rumours missed.

### Step 5: SWIM, failure detection by gossip

SWIM is the best known design that does both jobs.

1. Each period, a node picks one random peer and sends **ping**.
2. If no **ack** comes back, it does not conclude anything yet. It asks a few other nodes to ping that peer for it. This **indirect ping** rules out a problem on its own link.
3. If nobody gets an ack, the peer is marked **suspect**, and that suspicion is gossiped.
4. If the suspect does not speak up within a timeout, it is declared **dead**.

A suspected node that is in fact alive hears the rumour about itself and refutes it with a higher number, as in Step 4. SWIM calls it the **incarnation number**. Membership updates travel attached to the pings, a trick known as piggybacking, so there is no separate gossip traffic.

How long does it take until *everybody* knows that a node is dead? Add up three times. Somebody has to ping the dead node by chance: about one round, whatever the size. The suspect gets some time to speak up: say three rounds. And the news has to spread: 10 to 20 rounds for a thousand nodes, as in Step 2. With one round per second, that is about 20 seconds. The first two parts don't grow with the cluster, and the third one hardly does.

### Step 6: Know what gossip cannot do

Gossip gives every node a view that is **eventually** the same. At any instant, two nodes may disagree about who is in the cluster. That is fine for hints: where to route a request, how loaded a peer is, which nodes are probably up.

It is **not** fine for decisions that must have one answer: who owns this partition, who is the leader, what the schema is. Those need [consensus](/distributed-systems/consensus/the-problem/). Several databases learned this the slow way and moved such decisions from gossip to [Raft](/distributed-systems/consensus/raft-leader-election/).

## What people get wrong

- **"Random means unreliable."** Randomness is where the reliability comes from. Any fixed pattern of who tells whom has links whose failure stops the news. A random choice each round has no such link.
- **"Gossip is slow because it is indirect."** It doubles every round. A million nodes hear a rumour in a few dozen rounds, and each node did the same small amount of work as in a cluster of ten.
- **"Everyone has the same membership list."** Everyone *will* have, if changes stop. At any instant two nodes may disagree, and code that uses the list must be correct when they do.
- **"The detector says the node is dead."** It says the node has been silent for longer than usual. Suspicion, indirect pings and refutation all exist because that statement is so often wrong.
- **"A lost gossip message should be retried."** There is nothing to retry. The same news will arrive by another route within a round or two, which is why the protocol needs no acknowledgements.
- **"Gossip can decide things."** It can spread a decision. Two nodes with different views will make two different decisions, so anything that needs one answer needs consensus, with gossip at most carrying the result.

## Try it yourself

{% include viz.html type="gossip" %}

A grid of nodes. One knows a rumour (teal). The rest do not (grey).

1. Press **Step**. Each informed node tells one random node. Watch the count double.
2. Press **Play** and read the chart of informed nodes per round: slow start, steep middle, slow finish.
3. Raise the grid to 400 nodes. Count how few extra rounds it takes.
4. Set **message loss** to 30%. It still finishes, a few rounds later.
5. Switch to **SWIM**. Kill a node and follow the direct ping, the indirect pings, the suspicion and the declaration.

## Build it by hand

You will let a rumour spread through a cluster by random gossip and measure how long it takes as the cluster grows and as messages get lost. Then you replace the rumour with something useful: a table with one row per node, which every node keeps up to date without asking anybody in charge.

### Build 1: Who knows

The entire state of the first simulation is one list of true and false values: does node `i` know the rumour yet? One node starts informed.

```python
import random

RANK = ["alive", "suspect", "dead"]
Row = tuple[int, str, str]  # number, state, address


def rounds_to_spread(n: int, fanout: int, loss: float, seed: int) -> int:
    """How many rounds until all n nodes have heard what one of them knows?"""
    rng = random.Random(seed)
    knows = [False] * n
    knows[0] = True
```

The seeded random generator makes each run repeatable, so a surprising result can be looked at again.

### Build 2: One round

In a round, every node that knows the rumour picks `fanout` peers at random and tells them. **Fanout** is how many peers each node contacts per round.

```python
    for round in range(1, 1000):
        tellers = [node for node in range(n) if knows[node]]
        for teller in tellers:
            for _ in range(fanout):
                peer = rng.randrange(n)
                if rng.random() >= loss:
                    knows[peer] = True
        if all(knows):
            return round
    return 1000  # did not finish
```

Make the list of tellers *before* the round begins. A node that learns the rumour in this round starts telling others in the next one. If you forget this, the news can run through the whole cluster in a single round.

An attempt picks any node at all, including ones that already know. That is wasted effort, and it is also the source of the method's strength: nobody needs to keep track of who knows what. `rng.random() >= loss` drops the message with probability `loss`.

### Build 3: Grow the cluster

One run of a random process can be lucky or unlucky. Average five seeds.

```python
def average_rounds(n: int, fanout: int, loss: float = 0.0) -> float:
    runs = [rounds_to_spread(n, fanout, loss, seed) for seed in range(5)]
    return sum(runs) / len(runs)

print(f"{'nodes':>7} {'fanout 1':>9} {'fanout 3':>9} {'fanout 3, 30% loss':>19}")
for n in (10, 100, 1_000, 10_000):
    one, three = average_rounds(n, 1), average_rounds(n, 3)
    print(f"{n:>7} {one:>9.1f} {three:>9.1f} {average_rounds(n, 3, 0.3):>19.1f}")
```

Read down a column: each time the cluster grows tenfold, about the same number of rounds is added. Read across: three peers per round is about twice as fast as one, and losing 30% of all messages costs one to three rounds, not a failure.

### Build 4: Merge two tables

Now the table. A row holds a number, a state and an address. The two rules of Step 4 fit into one line.

```python
def newer(a: Row, b: Row) -> Row:
    """The higher number wins. At the same number, bad news wins."""
    return max(a, b, key=lambda row: (row[0], RANK.index(row[1])))


def merge(mine: dict[int, Row], theirs: dict[int, Row]) -> None:
    for name, row in theirs.items():
        mine[name] = newer(mine.get(name, row), row)
```

`max` compares the numbers first. Only if they are equal does it look at the state, and there *dead* is the largest. You can call `merge` twice, or in another order, and the result is the same.

### Build 5: A list that nobody is in charge of

In each round, every node picks a random partner, and both take what is newer.

```python
def gossip(tables: list[dict[int, Row]], rng: random.Random, rounds: int) -> None:
    for _ in range(rounds):
        for mine in tables:
            theirs = rng.choice(tables)
            merge(theirs, mine)
            merge(mine, theirs)


def count(tables: list[dict[int, Row]], name: int, row: Row) -> str:
    believers = sum(table[name] == row for table in tables)
    return f"{believers:3} of {len(tables)} nodes say {row}"

print("\n100 nodes, each with a table of all 100")
rng = random.Random(1)
start = {name: (1, "alive", f"10.0.0.{name}") for name in range(100)}
tables = [dict(start) for _ in range(100)]

tables[7][7] = (2, "alive", "10.0.9.9")  # node 7 has a new address
for _ in range(3):
    gossip(tables, rng, 2)
    print("  after 2 more rounds:", count(tables, 7, tables[7][7]))
```

Only node 7 itself has changed something, in its own table. A few rounds later all hundred nodes know the new address. (The loop takes one node after the other, so within one round, news can already travel on through several of them. Build 2 did not allow that. It makes this program a little faster than real gossip, and changes nothing else.)

### Build 6: A false alarm

Node 8 can't reach node 7 and writes that it is dead. It does not touch the number.

```python
number, _, address = tables[8][7]
tables[8][7] = (number, "dead", address)  # node 8 can't reach node 7
gossip(tables, rng, 6)
print("  node 8 was wrong:   ", count(tables, 7, tables[8][7]))

number, _, address = tables[7][7]  # node 7 reads this about itself
tables[7][7] = (number + 1, "alive", address)
gossip(tables, rng, 6)
print("  node 7 objected:    ", count(tables, 7, tables[7][7]))
```

The bad news wins at first, because it has the same number and a worse state. Everybody believes it, node 7 hears it as well, raises its number and objects. Then *that* wins everywhere. Nobody has decided anything here, and nobody was in charge.

### Check it

- With `fanout=1` and no loss, the number of informed nodes can at most double each round, so 1000 nodes need at least 10 rounds. Your result must be above that.
- With `loss=1.0`, nobody ever hears anything, and the function gives up after 1000 rounds.
- Break it on purpose: let each teller talk to its neighbor only, `peer = (teller + 1) % n`. For 100 nodes it now takes 99 rounds in place of 13, and one dead node stops the news for good. Randomness is what buys both the speed and the robustness.
- Break the rule about the number: let node 8 raise the number when it writes "dead". Node 7 has to go higher still. As long as somebody can't reach it, the two of them shout each other down for ever.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **The S-curve.** For 1,000 nodes, print the number of informed nodes after each round as a bar. Where does it take longest? (17 rounds with seed 0, and five of them are for the last 12%)
2. **Ask as well as tell.** Let *every* node contact a random peer in each round, and let the news travel in both directions. How many rounds does it take now, and which part gets shorter? (About 9 in place of 18)
3. **SWIM.** Build the failure detector. In each round, every node pings one random peer. If there is no answer, it asks three others to try. If they fail too, the peer is a suspect, and after three rounds without a sign of life it is dead. To keep it short, let one dictionary `suspect` that everybody can see stand in for the gossip about suspicions. How long does it take to find a dead node among 10, 50 and 200? Then cut the link between two healthy nodes. How often is somebody declared dead by mistake, without and with helpers? (About 4 rounds, whatever the size. With helpers never)
4. **Less to send.** In Build 5, whole tables travel all the time. Send only the numbers first, and then only the rows that are newer. How many rows travel until everybody knows about one change? (99)

<details class="check" markdown="1">
<summary>Hint for exercise 3</summary>

Begin with one function: `answers(a, b, now)`. It says whether `b` answers when `a` pings it. It is False if `b` is dead by then, or if the link between the two is cut. An indirect ping is then two questions: does the helper answer me, and does the peer answer the helper? Every success removes the peer from `suspect`. Every failure notes the round in which the suspicion began, unless there is one already.

</details>

<details class="check" markdown="1">
<summary>Solution 1: the S-curve</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    n, rng = 1000, random.Random(0)
    knows = {0}
    while len(knows) < n:
        knows |= {rng.randrange(n) for _ in range(len(knows))}
        print(f"{len(knows):5} {'#' * (len(knows) // 20)}")
```

```text
    2
    4
    8
   16
   32 #
   63 ###
  121 ######
  217 ##########
  360 ##################
  546 ###########################
  749 #####################################
  883 ############################################
  943 ###############################################
  974 ################################################
  991 #################################################
  996 #################################################
 1000 ##################################################
```

The first half of the time looks as if nothing were happening. Then everybody knows it within a few rounds. And then it takes surprisingly long until the last ten have heard it, because nearly every message now goes to somebody who knows it already.

</details>

<details class="check" markdown="1">
<summary>Solution 2: ask as well as tell</summary>

```python
# Goes below the program from "In code".
def spread(n: int, seed: int, both_ways: bool) -> list[int]:
    rng, knows, history = random.Random(seed), {0}, [1]
    while len(knows) < n:
        before = set(knows)
        for me in range(n):
            peer = rng.randrange(n)
            if me in before:
                knows.add(peer)
            elif both_ways and peer in before:
                knows.add(me)
        history.append(len(knows))
    return history


if __name__ == "__main__":
    for name, both_ways in (("tell only", False), ("tell and ask", True)):
        runs = [spread(1000, seed, both_ways) for seed in range(20)]
        total = sum(len(run) - 1 for run in runs) / 20
        tail = sum(sum(900 <= c < 1000 for c in run) for run in runs) / 20
        print(f"{name:13} {total:5.1f} rounds, {tail:.1f} for the last 10%")
```

```text
tell only      18.1 rounds, 5.2 for the last 10%
tell and ask    9.2 rounds, 1.4 for the last 10%
```

At the end, only a few have not heard it yet. If they have to wait for a call, that takes long. If they ask around themselves, nearly everybody they ask knows it. That is why real systems exchange in both directions.

</details>

<details class="check" markdown="1">
<summary>Solution 3: SWIM with helpers</summary>

One shared dictionary `suspect` stands in for the gossip about suspicions. Three rounds without a sign of life, and a suspect counts as dead.

```python
# Goes below the program from "In code".
def swim(n: int, helpers: int, seed: int, dead=None, cut=None) -> dict:
    """Which nodes are declared dead, and when? `cut` is a broken link."""
    rng, suspect, declared = random.Random(seed), {}, {}

    def answers(a: int, b: int, now: int) -> bool:
        return {a, b} != cut and not (b == dead and now >= 10)

    for now in range(200):
        for me in range(n):
            if me == dead and now >= 10:
                continue
            others = [x for x in range(n) if x != me and x not in declared]
            target = rng.choice(others)
            alive = answers(me, target, now)
            if not alive:  # ask others to try it
                rest = [x for x in others if x != target]
                alive = any(
                    answers(me, helper, now) and answers(helper, target, now)
                    for helper in rng.sample(rest, helpers)
                )
            if alive:
                suspect.pop(target, None)
            else:
                suspect.setdefault(target, now)
        for node, since in suspect.items():
            if now - since >= 3:  # nobody has heard from it for three rounds
                declared.setdefault(node, now)
        if dead in declared:
            break
    return declared


if __name__ == "__main__":
    for n in (10, 50, 200):
        found = [swim(n, 3, seed, dead=5).get(5) - 10 for seed in range(10)]
        print(f"{n:3} nodes: a dead one is found after", sum(found) / 10, "rounds")
    for helpers in (0, 3):
        runs = [swim(20, helpers, seed, cut={5, 6}) for seed in range(30)]
        wrong = sum(len(declared) > 0 for declared in runs)
        print(f"one broken link, {helpers} helpers: a healthy node declared", end="")
        print(f" dead in {wrong} of 30 runs")
```

```text
 10 nodes: a dead one is found after 3.6 rounds
 50 nodes: a dead one is found after 3.3 rounds
200 nodes: a dead one is found after 3.7 rounds
one broken link, 0 helpers: a healthy node declared dead in 10 of 30 runs
one broken link, 3 helpers: a healthy node declared dead in 0 of 30 runs
```

Three of these rounds are the waiting time of the suspect. The time does not depend on the size of the cluster. The more nodes there are, the more of them ping at random, so somebody always hits on the dead one soon. And the helpers do exactly what Step 5 promises: a problem on one link is not a dead node.

</details>

<details class="check" markdown="1">
<summary>Solution 4: first the numbers, then the rows</summary>

```python
# Goes below the program from "In code".
def exchange(mine: dict[int, Row], theirs: dict[int, Row]) -> tuple[int, int]:
    """Send my numbers. Then only those rows travel that are newer."""
    numbers = rows = 0
    for name, row in list(mine.items()):
        numbers += 1
        best = newer(row, theirs[name])
        if best != row or best != theirs[name]:
            rows += 1
            mine[name] = theirs[name] = best
    return numbers, rows


if __name__ == "__main__":
    rng = random.Random(1)
    start = {name: (1, "alive", f"10.0.0.{name}") for name in range(100)}
    tables = [dict(start) for _ in range(100)]
    tables[7][7] = (2, "alive", "10.0.9.9")
    rounds = numbers = rows = 0
    while any(table[7] != tables[7][7] for table in tables):
        rounds += 1
        for mine in tables:
            n, r = exchange(mine, rng.choice(tables))
            numbers, rows = numbers + n, rows + r
    print(f"{rounds} rounds, {numbers:,} numbers sent, {rows} rows sent")
    print(f"with whole tables: {2 * numbers:,} rows sent")
```

```text
5 rounds, 50,000 numbers sent, 99 rows sent
with whole tables: 100,000 rows sent
```

Exactly 99 rows, one for each node that did not know it yet. But the numbers of all rows travel each time, although nearly nothing ever changes. Real systems therefore first send one hash of the whole table. If the hashes are equal, there is nothing to talk about.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
every round, on every node that knows the rumour:
    repeat fanout times:
        peer = a node chosen at random
        send the rumour to peer          (it may be lost)

merge my table with yours:
    for every node: keep the row with the higher number
                    at the same number: dead beats suspect beats alive
    if I read that I am dead: raise my number, say "alive"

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

RANK = ["alive", "suspect", "dead"]
Row = tuple[int, str, str]  # number, state, address


def rounds_to_spread(n: int, fanout: int, loss: float, seed: int) -> int:
    """How many rounds until all n nodes have heard what one of them knows?"""
    rng = random.Random(seed)
    knows = [False] * n
    knows[0] = True
    for round in range(1, 1000):
        tellers = [node for node in range(n) if knows[node]]
        for teller in tellers:
            for _ in range(fanout):
                peer = rng.randrange(n)
                if rng.random() >= loss:
                    knows[peer] = True
        if all(knows):
            return round
    return 1000  # did not finish


def average_rounds(n: int, fanout: int, loss: float = 0.0) -> float:
    runs = [rounds_to_spread(n, fanout, loss, seed) for seed in range(5)]
    return sum(runs) / len(runs)


def newer(a: Row, b: Row) -> Row:
    """The higher number wins. At the same number, bad news wins."""
    return max(a, b, key=lambda row: (row[0], RANK.index(row[1])))


def merge(mine: dict[int, Row], theirs: dict[int, Row]) -> None:
    for name, row in theirs.items():
        mine[name] = newer(mine.get(name, row), row)


def gossip(tables: list[dict[int, Row]], rng: random.Random, rounds: int) -> None:
    for _ in range(rounds):
        for mine in tables:
            theirs = rng.choice(tables)
            merge(theirs, mine)
            merge(mine, theirs)


def count(tables: list[dict[int, Row]], name: int, row: Row) -> str:
    believers = sum(table[name] == row for table in tables)
    return f"{believers:3} of {len(tables)} nodes say {row}"


if __name__ == "__main__":
    print(f"{'nodes':>7} {'fanout 1':>9} {'fanout 3':>9} {'fanout 3, 30% loss':>19}")
    for n in (10, 100, 1_000, 10_000):
        one, three = average_rounds(n, 1), average_rounds(n, 3)
        print(f"{n:>7} {one:>9.1f} {three:>9.1f} {average_rounds(n, 3, 0.3):>19.1f}")

    print("\n100 nodes, each with a table of all 100")
    rng = random.Random(1)
    start = {name: (1, "alive", f"10.0.0.{name}") for name in range(100)}
    tables = [dict(start) for _ in range(100)]

    tables[7][7] = (2, "alive", "10.0.9.9")  # node 7 has a new address
    for _ in range(3):
        gossip(tables, rng, 2)
        print("  after 2 more rounds:", count(tables, 7, tables[7][7]))

    number, _, address = tables[8][7]
    tables[8][7] = (number, "dead", address)  # node 8 can't reach node 7
    gossip(tables, rng, 6)
    print("  node 8 was wrong:   ", count(tables, 7, tables[8][7]))

    number, _, address = tables[7][7]  # node 7 reads this about itself
    tables[7][7] = (number + 1, "alive", address)
    gossip(tables, rng, 6)
    print("  node 7 objected:    ", count(tables, 7, tables[7][7]))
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

100 nodes, each with a table of all 100
  after 2 more rounds:  49 of 100 nodes say (2, 'alive', '10.0.9.9')
  after 2 more rounds:  99 of 100 nodes say (2, 'alive', '10.0.9.9')
  after 2 more rounds: 100 of 100 nodes say (2, 'alive', '10.0.9.9')
  node 8 was wrong:    100 of 100 nodes say (2, 'dead', '10.0.9.9')
  node 7 objected:     100 of 100 nodes say (3, 'alive', '10.0.9.9')
```

A thousand times more nodes costs only a few times more rounds. Losing 30% of messages adds one to three rounds.

## At work: who is alive?

You will probably not write a gossip protocol. But every team that runs more than one server has to answer the question behind it: *which of my servers are alive?* Most let one place decide, such as a load balancer or Kubernetes, which asks every server every few seconds. Two things about this are worth knowing, and both are often done wrong. (If your servers can't be asked, for example because they are workers that only fetch jobs, turn it round and let them report. That comes below.)

**How often may a server stay silent?** A check can fail by bad luck. The server was busy for a moment, or a packet got lost. Say that this happens to one check in a hundred. That sounds rare. Now take fifty servers and one check every five seconds, for a whole day.

**What may the check ask?** Many teams let it try out the database as well, to be thorough. In our example, the database is slow for twenty seconds, once an hour.

```python
import random

SERVERS, CHECKS_A_DAY = 50, 24 * 3600 // 5  # one check every 5 seconds


def one_day(in_a_row: int, asks_database: bool) -> tuple[int, int]:
    """No server ever dies. How often do we believe it, and how often of all?"""
    rng = random.Random(1)
    failed = [0] * SERVERS  # failures in a row, for each server
    alarms = all_gone = 0
    for check in range(CHECKS_A_DAY):
        database_is_slow = check % 720 in (100, 101, 102, 103)
        for server in range(SERVERS):
            bad = rng.random() < 0.01 or (asks_database and database_is_slow)
            failed[server] = failed[server] + 1 if bad else 0
            alarms += failed[server] == in_a_row
        if min(failed) == in_a_row:
            all_gone += 1
    return alarms, all_gone


if __name__ == "__main__":
    print("dead after   found after   false alarms   'all servers are dead'")
    for asks_database in (False, True):
        for in_a_row in (1, 2, 3):
            alarms, gone = one_day(in_a_row, asks_database)
            print(f"{in_a_row} failures {5 * in_a_row:8} s {alarms:14} {gone:14}", end="")
            print("   asks the database too" if asks_database else "")
```

```text
dead after   found after   false alarms   'all servers are dead'
1 failures        5 s           8533              0
2 failures       10 s             88              0
3 failures       15 s              1              0
1 failures        5 s           9645             24   asks the database too
2 failures       10 s           1286             24   asks the database too
3 failures       15 s           1201             24   asks the database too
```

Look at the upper half first. No server died on this day. If one failure is enough, there are 8,533 false alarms. Each further failure that you wait for costs five more seconds, and makes a mistake about a hundred times rarer. That is the trade from Step 1 in numbers, and it is why *three in a row* is such a common setting.

The lower half shows the other mistake. Twenty-four times a day, **all fifty** servers are called dead at the same moment. The whole site is gone, although fifty healthy servers are standing there, and although many pages would have worked without the database. Waiting for more failures does not help. These are no longer independent strokes of bad luck. They have one common cause.

So before you write a check, decide what it is for. There are two different questions, and Kubernetes, for example, has a separate check for each.

| Question | Called | If the answer is no | What it may ask |
| --- | --- | --- | --- |
| Is this process stuck? | *liveness* | it is restarted | only itself, nobody else |
| Can this server take requests *now*? | *readiness* | it gets no requests for a while | only what is this server's own: are my files loaded, is my queue full? |

If the database is slow, that says nothing about *this* server, and taking it away helps nobody.

And one last precaution. If a monitor sees half of its servers die in the same minute, the most likely explanation is that something is wrong with the monitor, or with the network around it. Good load balancers have a rule for this. When too few servers look healthy, they stop believing the checks and send requests to all of them again.

### The simple list: every server reports

A load balancer *asks* its servers. Workers that nobody calls have to *report*. All it takes is a table with a name and a time, and three decisions: how often to report, after how much silence a server counts as dead, and what happens when the list itself is away.

```python
# This one stands alone.
import sqlite3

EVERY, DEAD_AFTER = 5, 15  # seconds
REPORT = """INSERT INTO servers VALUES (:name, :now)
            ON CONFLICT (name) DO UPDATE SET seen = :now"""


def alive(db: sqlite3.Connection, now: int) -> set[str]:
    question = "SELECT name FROM servers WHERE seen > ?"
    return {name for (name,) in db.execute(question, [now - DEAD_AFTER])}


def believe(answer: set[str], last: set[str], fresh: bool) -> set[str]:
    """Is the list fresh, or are half of them gone at once? Then it is the
    list, and not the servers: nobody is taken off."""
    if fresh or len(answer) < len(last) / 2:
        return last | answer
    return answer


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE servers (name PRIMARY KEY, seen)")
    plain = careful = set()
    back = 0  # since when the list can be asked
    for now in range(300):
        list_is_away = 200 <= now < 230
        for n in range(30):
            crashed = n == 7 and now >= 60
            busy = n == 9 and 100 <= now < 112
            if now % EVERY == n % EVERY and not (crashed or busy or list_is_away):
                db.execute(REPORT, {"name": f"w{n}", "now": now})
        if list_is_away:
            back = now + 1
            continue  # nobody can ask, so everybody goes on with what they know
        answer = alive(db, now)
        fresh = now - back < DEAD_AFTER  # not everybody had the time to report
        if now > 10 and answer != plain:
            print(f"second {now}: the list has {len(answer)}", end="")
            print(f", we believe {len(believe(answer, careful, fresh))}")
        plain, careful = answer, believe(answer, careful, fresh)
```

```text
second 72: the list has 29, we believe 29
second 230: the list has 6, we believe 29
second 231: the list has 12, we believe 29
second 232: the list has 17, we believe 29
second 233: the list has 23, we believe 29
second 234: the list has 29, we believe 29
```

Three things happen in these five minutes. Worker 7 crashes in second 60, and 12 seconds later it is off the list. Worker 9 is busy for 12 seconds and stays on it. It misses two reports, and only the third one in a row counts.

And from second 200 to 230, the *list* is away. When it comes back, all the old reports are older than 15 seconds. In that second, only 6 of 29 healthy workers seem to be alive. A program that starts new workers for all the dead ones would now start 23 at once, for nothing. `believe` stops that with two precautions. For 15 seconds after the list has come back, it takes nobody off, because not everybody has had the time to report yet. The same holds when the program itself has just started. (Our first version lacked this rule. In second 232 it saw 17 reports, took that for the truth, and would have replaced 12 healthy workers.) And as above: if half of them die in the same moment, doubt the list first. (If half of them really are gone, this rule holds on to the old answer for ever. So let it call a person as well.)

In a real program the time comes from the database, `now()` in PostgreSQL, and not from the servers, because [their clocks differ](/distributed-systems/time/physical-clocks/). And let each server send its report from the place that does the work, for example after each job, or after each piece of a long one. A second thread that reports every five seconds, whatever happens, says "I am here" for ever, also when the work has been stuck since Tuesday.

When do you need gossip, then? When there are many thousands of nodes, or when there is no single place that all of them can reach. If you run Cassandra or Consul, it is already in there, and now you know what you are looking at when a node is *suspect*.

### Practice: who is alive?

{% include drill.html id="ds-alive-check" %}

{% include drill.html id="ds-alive-who" %}

## Pitfalls at work

The steps above spread a table of members until everybody has the same one. This section is about two rows that are wrong on every node, with everybody in full agreement. Each heading is a question that somebody with experience asks of any list of "who is there". Ask it of your own first. Then read what it finds.

### A node starts again. Which number does it give its own row?

**It shows itself like this.** A server was restarted after a crash. It runs, it answers when you ask it directly, and it sends its gossip. The rest of the cluster lists it as dead and sends it no work. That has been so for two days.

Step 4 says that only the node itself may raise the number of its row. That makes the node the only source of news about itself, and after a restart the source has forgotten where it was.

```python
# This one stands alone.
Row = tuple[int, int]  # (the node's own number, 0 for alive or 1 for dead)
WORDS = {0: "alive", 1: "dead"}


def merge(mine: dict[str, Row], theirs: dict[str, Row]) -> None:
    """Keep the larger row: the higher number, and at the same number, dead."""
    for node, row in theirs.items():
        if node not in mine or row > mine[node]:
            mine[node] = row


if __name__ == "__main__":
    for kept_its_number in (False, True):
        others: dict[str, Row] = {"n3": (6, 1)}  # n3 died at number 6
        number = 7 if kept_its_number else 1  # n3 is started again
        merge(others, {"n3": (number, 0)})  # and says "I am alive"
        believed = WORDS[others["n3"][1]]
        print(f"n3 comes back with number {number}: the others say {believed}")
```

```text
n3 comes back with number 1: the others say dead
n3 comes back with number 7: the others say alive
```

The others hold "n3, number 6, dead". The restarted node says "n3, number 1, alive". To them that is old news, far older than its death, and the rule keeps the larger row. The node can repeat it for ever. It is the restart of the page about [Lamport clocks](/distributed-systems/time/lamport-clocks/#what-number-does-it-give-out-after-a-restart-and-after-a-restore), in a table of members.

**What to do.** A node must come back with a number above every number that it ever used. There are three ways, and real systems use the first two together.

- Save the number on the disk, and add one at every start.
- Put the time of the start in front of the counter. Then a later start is larger without any file, as long as the clock doesn't go back by more than a restart takes.
- At the start, listen first. If the node hears a row about itself, it goes one above that row before it says anything.

A machine that is replaced by an empty one under the old name has no file. It needs the second or the third way.

**The question:** "after this node starts again, is its first word about itself newer than what the others last heard?"

### When may a row be forgotten?

**It shows itself like this.** A server was taken out of service in March. In June it is on the list again, as alive, and one request in forty goes to an address where nothing answers. Somebody removes it by hand. A week later it is back.

Tables that only grow become a problem at some size, so every system tidies up: rows of nodes that are gone are deleted after a while. But "gone" is news like any other, and it has to outlive everybody who still holds the old news.

```python
# This one stands alone.
Row = tuple[int, int]  # (the node's own number, 0 for alive or 1 for gone)


def merge(mine: dict[str, Row], theirs: dict[str, Row]) -> None:
    for node, row in theirs.items():
        if node not in mine or row > mine[node]:
            mine[node] = row


def after_a_cut(forget_after_s: int) -> str:
    """Node x was switched off for good. Node c was cut off for ten
    minutes, and in its table x is still alive."""
    a: dict[str, Row] = {"x": (6, 1)}  # a has heard: x is gone
    c: dict[str, Row] = {"x": (6, 0)}
    if forget_after_s < 600:
        del a["x"]  # a has tidied up its table in the meantime
    merge(a, c)  # c is back, and tells what it knows
    return "alive" if a["x"][1] == 0 else "gone"


if __name__ == "__main__":
    for seconds in (30, 86_400):
        print(f"rows of nodes that are gone are kept for {seconds:6,} s:",
              f"x is {after_a_cut(seconds)}")
```

```text
rows of nodes that are gone are kept for     30 s: x is alive
rows of nodes that are gone are kept for 86,400 s: x is gone
```

While node a still had the row "x, number 6, gone", the late "x, number 6, alive" lost against it. After a had forgotten the row, the same late news was simply new, and a believed it. Then a told the others. One node that was away for longer than the rows are kept is enough to bring a dead member back, again and again.

You have met this on the page about [vector clocks](/distributed-systems/time/vector-clocks/#does-a-delete-survive-until-everybody-has-heard-of-it): a delete has to survive until everybody has heard of it.

**What to do.** Keep the rows of nodes that are gone for longer than any node can be away and still come back with its old table. A day is a common choice, and a week is not too much. A node that was away for longer may not merge its table. It throws it away and starts as a new member. And where addresses are used again, let every message carry the *name* of the node that is meant, so that a newcomer at an old address can say "that is not me".

**The question:** "who could still hold an older row about this node, and is my row kept for longer than they can be away?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**"Dead" decides two things. Do both need the same patience?** A storage cluster with 30 machines takes a machine for dead after 30 seconds, and then copies its 4 TB to others, so that everything has three copies again. Somebody restarts the machines one by one at night, four minutes each. The restarts take two hours, and the copying that they set off takes nearly three days.

One machine is 4 TB / 500 MB a second = 8,000 seconds of copying, 2.2 hours, for a machine that is back after 4 minutes. A longer patience, 30 minutes, cures that and makes something else worse: for half an hour, requests go to a machine that doesn't answer.

One number decides two things here, and they don't cost the same. **Stop asking it** is cheap and is taken back in a second if it was wrong: 30 seconds. **Copy its data** is expensive and hard to take back: 30 minutes. The price of the second number is that after a real death, the data has only two copies for half an hour longer, which is a good trade. Three more rules belong to it:

- Before a planned restart, tell the group: "machine 7 is away for up to 15 minutes, don't copy."
- If several machines disappear in the same moment, it is probably the network. Ten of thirty behind one broken switch are fewer than half, and the cluster would still begin to copy 40 TB for a part that is replaced in an hour. So the limit is "more than one or two at once: don't copy by yourself, call a person".
- A machine is back when it has caught up with what was written while it was away. If the next one is restarted as soon as the first one answers, some data has one good copy left.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A machine with a broken disk was replaced by a new one with the same name and address. The new one runs, and the cluster has called it dead ever since.</summary>

*Which number does it give its own row?* It began at 1, with an empty disk, and the others hold a much higher number together with "dead". Nothing that it says about itself can win. Let a node listen for its own row at the start and go one above it. Or put the start time in front of the counter. Or give the replacement a new name, which is the cleanest: it *is* a new member.

</details>

<details class="check" markdown="1">
<summary>A cluster has run in two data centers. The link between them was down for two hours. Since then there are two clusters, each of which lists only its own half, although the link has long been back.</summary>

Each half called the other one dead, and after a while it tidied those rows away. Gossip goes to members of the table. Nobody on either side has a row of the other side any more, so nobody ever tries. The two halves agree perfectly, each within itself. A table can't repair this from the inside. Keep a short fixed list of addresses from *both* data centers, and let every node try them now and then for ever, also when it believes that it knows everybody. And keep dead rows, and go on trying them, for longer than a link is ever down.

</details>

<details class="check" markdown="1">
<summary>The address of an old reporting server was given to a new billing server. Now and then the billing server gets requests for reports, and members of the old cluster show a server "reports-4" as alive.</summary>

*When may a row be forgotten?* Not while the address can still answer. The row for "reports-4" was still around on some node, a ping went to the old address, and the billing server answered it, because something answers there. So the row stayed alive. A ping must name whom it means, and the receiver must refuse a name that is not its own. Then the row dies properly, and it stays dead for as long as the rows are kept.

</details>

## Where it shows up

- **Cassandra and ScyllaDB** gossip node state and use an accrual failure detector. ScyllaDB has since moved cluster topology and schema changes onto Raft, keeping gossip for liveness.
- **Consul, Nomad and Serf** use SWIM through the memberlist library.
- **Redis Cluster** nodes gossip over a dedicated "cluster bus".
- **Amazon's Dynamo** used gossip for membership and partition maps.
- **Bitcoin and other blockchains** spread transactions and blocks by gossip between peers.

## The papers

{% include paper.html id="demers-1987" %}

{% include paper.html id="das-2002" %}

## Limits

- **Views are only eventually the same.** For some seconds, nodes can disagree about who is alive.
- **False alarms under load.** A node that is busy, or paused by garbage collection, misses its pings and is declared dead. It then comes back. This "flapping" can itself cause load.
- **Not needed for a small cluster.** For ten or fifty servers, one list in one place is simpler, quicker and always the same for everybody.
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
<summary>A team uses gossip to decide which node owns each shard (each piece of a split-up data set). What can go wrong?</summary>
<p>Two nodes with different views can both believe they own the same shard and both accept writes to it. Gossip only guarantees that views converge eventually. Ownership needs a single agreed answer at all times, which requires consensus.</p>
</details>

<details class="check">
<summary>A cluster has 1,024 nodes and one of them learns a rumour. Each round, every informed node tells one random node. What is the fewest rounds in which everyone could know, and why does it take somewhat longer in practice?</summary>
<p>The informed count can at most double each round: 1, 2, 4 and so on to 1,024 after 10 rounds. In practice, as more nodes know, more of the messages land on nodes that already know and are wasted, so the last few uninformed nodes take several extra rounds to be hit. The total stays proportional to the logarithm of the size.</p>
</details>

<details class="check">
<summary>Every node heartbeats to every other node once a second in a 1,000-node cluster. How many messages a second is that, and what does SWIM send?</summary>
<p>About 1,000 × 999, roughly a million messages a second, growing with the square of the cluster. Under SWIM each node sends one ping per period and occasionally a few indirect pings, so the total is a few thousand messages, and each node's load stays the same as the cluster grows.</p>
</details>

<details class="check">
<summary>A node's table says "node 3: number 6, dead". Then it hears "node 3: number 6, alive" and a little later "node 3: number 7, alive". What does the table say after each of them, and why?</summary>
<p>After the first one still "6, dead". At the same number, dead beats alive, because the "alive" may be old news that was on its way for long. After the second one "7, alive". Only node 3 itself can raise the number, so it must have been alive after the rumour about number 6.</p>
</details>

<details class="check">
<summary>Forty web servers have a health check that also opens a connection to the shared mail server. One evening the mail server is restarted. What happens to the web site, and how should the check look?</summary>
<p>All forty checks fail at the same time, so all forty servers are taken out, and the site is down because of a mail server that most pages don't need. The check should ask only what is this server's own business. That the mail server is gone belongs on a different alarm, and the pages that need it should say so themselves.</p>
</details>
