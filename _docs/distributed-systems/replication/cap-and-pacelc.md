---
title: CAP and PACELC
description: During a network partition a replicated system must either refuse some requests or let its copies disagree. What the CAP theorem really says, what people wrongly think it says, and the latency trade that applies every day.
kind: concept
level: Intermediate
time: 65 min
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

As long as the link is down, there is no third option for this account. That is the whole of the CAP theorem. The rest of this page states it carefully, because it is the most misquoted result in the field. Then it turns to the part that you will need at work: what you can do *before* the link breaks, so that the choice hurts less.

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

The last column is the one you feel in normal operation. A strongly consistent write across regions costs a cross-region round trip every time, partition or not.

### Step 6: Four ways to make the choice hurt less

The theorem speaks about two sides that must decide about the same thing, right now. Good designs avoid that sentence.

Ask one question before all others: **does the other side ever decide about this thing at all?** A ferry is cut off from the shore for six hours on every crossing. A passenger loses the key card of a cabin. Only the ship has these doors, and nobody on the shore will ever open or lock them. So the ship is the [home](/distributed-systems/replication/leader-follower/#step-7-several-leaders-at-once) of its doors. It makes the new card and blocks the old one, alone, and tells the shore later. There is nothing to choose here, because there are not two sides. The same holds for the number of people on board, and for the doors of a hospital that has its own servers.

For the things that both sides really decide about, there are four ways.

1. **Collect, and never take back.** If a program only ever adds things to a set, the order in which they arrive cannot change the result. Both sides go on, and in the end all copies are the same. What a reader may *not* conclude from such a set while the link is down is a [pitfall of its own](#a-list-that-only-grows-is-safe-to-merge-is-it-safe-to-read-no-from-it). This is the **CALM** principle: whatever only grows needs no coordination. It is the theory behind [CRDTs](/distributed-systems/replication/crdts/), and it fits carts, likes and notes.
2. **Share it out beforehand.** 100 seats are for sale in two cities. Give 60 of them to one side and 40 to the other. Each side decides about its own seats alone, whether the link is up or not. While it is up, they can lend each other some.
3. **Accept the request, and decide later.** "We have received your order" is something that one side can know alone. "Your order is confirmed" is not. Many shops say the first at once, and send the second by mail when it is certain.
4. **Accept up to a limit, and make up for mistakes.** A cash machine without a connection may still pay out a small amount. Now and then an account goes below zero, and the bank sends a letter. That is a decision about money and risk, so somebody from the business has to make it, and not you.

And when none of the four fits, refuse, and say it clearly. "Who may open the vault" is not a question that you want two answers to.

Look twice, though. *Giving* somebody a right over a thing that both sides decide about needs both sides. *Taking one away* fits the first way: "stolen cards" is a list that only grows, so each side can accept the report alone.

## What people get wrong

- **"Pick two of three."** Partitions are not optional, so the only choice is what to do when one happens: answer with possibly stale data, or do not answer.
- **"A CP system is down during a partition."** Its majority side carries on. Only clients that can reach nothing but the minority get errors, and often they can be redirected.
- **"An AP system is always available, so it never fails."** Availability in CAP means every working node answers. It says nothing about the answer being useful, and nothing about a node that is overloaded or crashed.
- **"CAP's consistency is the C in ACID."** In CAP it means linearizability, a property of replicated single operations. In ACID, a list of four promises that databases make about transactions, it means your data obeys its rules. They share a word.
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

In CP mode `n3` refuses twice, and the two nodes that answer agree. In AP mode every request succeeds, and when the partition ends the nodes hold blue, blue and green.

### Build 6: The cut moves

Is our CP mode really consistent? Networks do not break once and stay that way. Cut `n3` off, write blue, and then let the break wander, so that `n1` is alone.

```python
c = Cluster("CP")
c.partition({"n1", "n2"}, {"n3"})
print(f"write blue at n1 -> {c.write('n1', 'blue')}")
c.partition({"n1"}, {"n2", "n3"})  # the cut moves
print(f"read at n3       -> {c.read('n3')}")
```

`n3` is on the majority side now, so it may answer, and it answers red. The write of blue was confirmed, and a later read does not see it. That is not consistent.

The mistake is in `read`. It asks "can I reach a majority?" and then trusts *its own copy*. It should ask the majority what *they* have. At least one of them was there when blue was written. How a node recognises the newest of several answers is the first exercise, and the whole of the [next page](/distributed-systems/replication/quorums/).

### Build 7: Share it out

A hundred seats, two sides, no link. 90 people want one in the west and 70 in the east.

```python
def sell(plan: str) -> None:
    """100 seats, the link is cut, and people want to buy on both sides."""
    wanted = {"west": 90, "east": 70}
    may_sell = {
        "both sides sell": {"west": 100, "east": 100},
        "only the west sells": {"west": 100, "east": 0},
        "shared out 60 to 40": {"west": 60, "east": 40},
    }[plan]
    sold = sum(min(wanted[side], may_sell[side]) for side in wanted)
    print(f"{plan:20} {sold:3} of 100 seats sold, {max(0, sold - 100):2} twice")
```

```python
for plan in ("both sides sell", "only the west sells", "shared out 60 to 40"):
    sell(plan)
```

In the first plan 60 people will stand at the door with a ticket and without a seat. In the second one 10 seats stay empty, although 70 people wanted one. The third one gives up nothing on this day, and it needs no link at all. The work was done before, on a calm day. It gave up nothing because 90 and 70 people happened to fit the shares. [On another day](#what-does-sharing-out-cost-on-a-day-when-the-demand-doesnt-fit-the-shares) its price shows: a "no" that comes too early.

### Check it

- CP in Build 5: one "ok" and two "refused". Final data has no green in it.
- AP: no "refused". Final data has two different values.
- Partition into three groups of one in CP mode. Every write must be refused.
- Break it on purpose: change `>` to `>=` in `has_majority` and split four nodes two and two. Both halves think they are a majority, both accept writes, and CP mode has silently become AP.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Repair the read.** Give every copy a number that goes up with each write. A read asks all the nodes it can reach and takes the value with the highest number. Then repeat Build 6. (`n3` answers blue)
2. **The link is back.** Write `heal()`, which makes all copies equal again. In CP mode the small side copies the big one. In AP mode, try "the newest wins" and "keep both". (For "the newest", let one clock count for both sides, 1, 2, 3 and so on. The numbers from exercise 1 won't do. Both sides would call their write number 1, and nobody could say which one is newer.) (CP: three times blue. AP: three times green, or "blue or green" everywhere)
3. **The everyday trade.** No partition now. `n2` is 45 ms away from `n1`, and `n3` 110 ms, one way. A write either waits until all have answered, or returns after 1 ms. Somebody reads from a random node between 0 and 200 ms after the "ok". How long does a write take, and how often is the answer old? (220 ms and never, or 1 ms and in 25% of the cases)
4. **An honest old answer.** Let the small side of a CP cluster answer reads, but with the words "possibly old". Many real systems offer this as an option for each request. (`red (possibly old)`, and writes are still refused)

<details class="check" markdown="1">
<summary>Solution 1: a read that asks the others</summary>

```python
# Goes below the program from "In code".
class Numbered(Cluster):
    """Every copy has a number next to it. The highest number is the newest."""

    def __init__(self, mode: str) -> None:
        super().__init__(mode)
        self.number = {node: 0 for node in self.data}

    def newest(self, node: str) -> str:
        return max(self.group_of(node), key=lambda peer: self.number[peer])

    def write(self, node: str, value: str) -> str:
        number = self.number[self.newest(node)] + 1
        answer = super().write(node, value)
        if answer == "ok":
            for peer in self.group_of(node):
                self.number[peer] = number
        return answer

    def read(self, node: str) -> str:
        if self.mode == "CP" and not self.has_majority(node):
            return "refused"
        return self.data[self.newest(node)]


if __name__ == "__main__":
    c = Numbered("CP")
    c.partition({"n1", "n2"}, {"n3"})
    print("write blue at n1  ->", c.write("n1", "blue"))
    c.partition({"n1"}, {"n2", "n3"})  # the cut moves
    print("read at n3        ->", c.read("n3"))
    print("write green at n3 ->", c.write("n3", "green"), c.number)
```

```text
write blue at n1  -> ok
read at n3        -> blue
write green at n3 -> ok {'n1': 1, 'n2': 2, 'n3': 2}
```

`n3` still holds red. But it asks `n2` first, and `n2` was there when blue was written. Any two majorities have at least one node in common, and that node carries the news from one to the other.

Look at `write` too. It takes the highest number in the group and adds one. If it only added one to its own number, green would get number 1, the same as blue.

</details>

<details class="check" markdown="1">
<summary>Solution 2: the link is back</summary>

```python
# Goes below the program from "In code".
class Healing(Cluster):
    def __init__(self, mode: str, rule: str) -> None:
        super().__init__(mode)
        self.rule, self.clock = rule, 0
        self.written_at = {node: 0 for node in self.data}

    def write(self, node: str, value: str) -> str:
        answer = super().write(node, value)
        if answer == "ok":
            self.clock += 1
            for peer in self.group_of(node):
                self.written_at[peer] = self.clock
        return answer

    def heal(self) -> None:
        if self.rule == "keep both":  # everything that changed during the cut
            changed = {self.data[n] for n, at in self.written_at.items() if at}
            result = " or ".join(sorted(changed))
        else:
            result = self.data[max(self.data, key=lambda n: self.written_at[n])]
        self.partition(set(self.data))
        self.data = {node: result for node in self.data}


if __name__ == "__main__":
    for mode, rule in (("CP", "newest"), ("AP", "newest"), ("AP", "keep both")):
        c = Healing(mode, rule)
        c.partition({"n1", "n2"}, {"n3"})
        c.write("n1", "blue")
        c.write("n3", "green")
        c.heal()
        print(mode, f"{rule:10}", list(c.data.values()))
```

```text
CP newest     ['blue', 'blue', 'blue']
AP newest     ['green', 'green', 'green']
AP keep both  ['blue or green', 'blue or green', 'blue or green']
```

In CP mode there is nothing to decide, because only one side could write. In AP mode "newest" throws away blue, a write that was confirmed. And "newest" is easy to say here, where one `clock` counts for everybody. In real life the two sides have two clocks. "Keep both" loses nothing, and leaves the decision to somebody else. To know which values really are side by side, and which one is only old, you need [vector clocks](/distributed-systems/time/vector-clocks/).

</details>

<details class="check" markdown="1">
<summary>Solution 3: the everyday trade</summary>

```python
import random

ONE_WAY = {"n1": 0, "n2": 45, "n3": 110}  # ms from n1


def run(wait_for_all: bool, rng: random.Random) -> tuple[int, bool]:
    latency = 2 * max(ONE_WAY.values()) if wait_for_all else 1
    read_at = latency + rng.uniform(0, 200)  # somebody reads soon after the ok
    return latency, read_at < ONE_WAY[rng.choice(list(ONE_WAY))]


if __name__ == "__main__":
    rng = random.Random(1)
    for wait_for_all in (True, False):
        runs = [run(wait_for_all, rng) for _ in range(10_000)]
        old = sum(is_old for _, is_old in runs) / len(runs)
        print("wait for all  " if wait_for_all else "return at once", end=" ")
        print(f"{runs[0][0]:3} ms per write, {old:4.0%} of the reads are old")
```

```text
wait for all   220 ms per write,   0% of the reads are old
return at once   1 ms per write,  25% of the reads are old
```

No link is broken here. This is an ordinary Tuesday. You pay with 220 ms on every write, or with a quarter of the reads that come within 200 ms of it. Which of the two is cheaper depends on who reads, and on what they do with it.

</details>

<details class="check" markdown="1">
<summary>Solution 4: an honest old answer</summary>

```python
# Goes below the program from "In code".
class Honest(Cluster):
    def read(self, node: str) -> str:
        answer = super().read(node)
        if answer == "refused":
            return f"{self.data[node]} (possibly old)"
        return answer


if __name__ == "__main__":
    c = Honest("CP")
    c.partition({"n1", "n2"}, {"n3"})
    c.write("n1", "blue")
    print("read at n1: ", c.read("n1"))
    print("read at n3: ", c.read("n3"))
    print("write at n3:", c.write("n3", "green"))
```

```text
read at n1:  blue
read at n3:  red (possibly old)
write at n3: refused
```

Two words change everything. The system does not lie, and the reader can decide what the answer is good for. A map with yesterday's traffic is still a map. Writes stay refused, because a write that is "possibly saved" helps nobody.

</details>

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

on read at a node:
    if mode is CP and group is not a majority:
        refuse
    else:
        answer with my own copy        (not enough, see exercise 1)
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


def sell(plan: str) -> None:
    """100 seats, the link is cut, and people want to buy on both sides."""
    wanted = {"west": 90, "east": 70}
    may_sell = {
        "both sides sell": {"west": 100, "east": 100},
        "only the west sells": {"west": 100, "east": 0},
        "shared out 60 to 40": {"west": 60, "east": 40},
    }[plan]
    sold = sum(min(wanted[side], may_sell[side]) for side in wanted)
    print(f"{plan:20} {sold:3} of 100 seats sold, {max(0, sold - 100):2} twice")


if __name__ == "__main__":
    for mode in ("CP", "AP"):
        c = Cluster(mode)
        c.partition({"n1", "n2"}, {"n3"})
        print(f"{mode}: write blue at n1  -> {c.write('n1', 'blue')}")
        print(f"{mode}: write green at n3 -> {c.write('n3', 'green')}")
        print(f"{mode}: read at n3        -> {c.read('n3')}")
        print(f"{mode}: after the partition, data = {c.data}")

    c = Cluster("CP")
    c.partition({"n1", "n2"}, {"n3"})
    print(f"write blue at n1 -> {c.write('n1', 'blue')}")
    c.partition({"n1"}, {"n2", "n3"})  # the cut moves
    print(f"read at n3       -> {c.read('n3')}")

    for plan in ("both sides sell", "only the west sells", "shared out 60 to 40"):
        sell(plan)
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
write blue at n1 -> ok
read at n3       -> red
both sides sell      160 of 100 seats sold, 60 twice
only the west sells   90 of 100 seats sold,  0 twice
shared out 60 to 40  100 of 100 seats sold,  0 twice
```

In CP mode the lone node refuses, and all three copies can be brought back in line once the network heals. In AP mode every request succeeded, and the cluster now holds two different answers. The line "read at n3 -> red" is the hole in our CP mode, and the last three lines show what a little preparation is worth.

## At work: the choice is in the `except` branch

Nobody will send your program a message that says "this is a partition". What it gets is a timeout. So in real code, CAP is decided in a place that is often written in a hurry: the branch that says what to do when the other side does not answer.

```python
def ask_leader(question: str) -> str:
    raise TimeoutError  # today nobody answers


OLD_COPY = {"price of the lamp": ("29 euros", "12:04")}


def show_price(product: str) -> str:
    try:
        return ask_leader(f"price of the {product}")
    except TimeoutError:  # answer all the same
        price, seen = OLD_COPY[f"price of the {product}"]
        return f"{price} (as of {seen})"


def change_password(user: str) -> str:
    try:
        return ask_leader(f"new password for {user}")
    except TimeoutError:  # do not pretend
        return "We can't tell whether this was saved. Please try again in a minute."


def order(key: str, product: str, inbox: list[tuple[str, str]]) -> str:
    try:
        return ask_leader(f"{key}: order {product}")
    except TimeoutError:  # keep it safe, and promise only what is certain
        inbox.append((key, product))  # it may have arrived! So keep its name
        return "We have received your order. The confirmation comes by mail."


if __name__ == "__main__":
    inbox: list[tuple[str, str]] = []
    print("price:   ", show_price("lamp"))
    print("password:", change_password("ann"))
    print("order:   ", order("order-17", "lamp", inbox))
    print("inbox:   ", inbox)
```

```text
price:    29 euros (as of 12:04)
password: We can't tell whether this was saved. Please try again in a minute.
order:    We have received your order. The confirmation comes by mail.
inbox:    [('order-17', 'lamp')]
```

Two of the three answers are careful about the same thing. After a timeout you don't know whether the leader has done it. So the password page doesn't say "not saved". And the order goes into the inbox together with its [key](/distributed-systems/foundations/retries-and-idempotency/), chosen before the first attempt. If the leader did get it, it recognizes the key when the inbox is sent on, and the customer gets one lamp and not two.

The inbox is a Python list here, to keep the program short. At work it is a table in your own database, and the row is written *before* the customer reads "We have received your order". A list in memory is gone after a restart, and with it the orders of people who were told that you have them.

Three operations, three different branches, in one program. That is what "the choice is per operation" looks like. An `except` branch that treats all three alike, or that only writes a line into a log file, has made the choice too. Nobody knows which one.

Go through the `except` branches of a program that you know, and write down for each one: what may this side do alone? What does the customer see? How do the two sides come together afterwards? Then practice on these four. The answers to choose from are the same each time.

{% include drill.html id="ds-cut-rights" %}

{% include drill.html id="ds-cut-stolen" %}

{% include drill.html id="ds-cut-doses" %}

{% include drill.html id="ds-cut-couch" %}

## Pitfalls at work

The steps above show the choice when a link is cut, and four ways to make it hurt less. This section is about what each of those ways leaves open. Each heading is a question that somebody with experience asks of a design that must live through a cut. Ask it of your own first. Then read what it finds.

### How old may an answer be before this copy should stop giving it?

**It shows itself like this.** A stolen card was blocked at 14:00. The log of the back door shows that it opened the door at 14:25. The door had lost its link at 13:59, and nobody had noticed, because the door went on working.

The page offers two answers for the side that hears nothing: answer from the old copy, or refuse. At work, a third answer is asked for most often: *old is fine, but never older than a minute*. The copy keeps the time at which it last heard from the center. When that is too long ago, it falls silent by itself. Nobody has to reach it to tell it so, and nobody could.

```python
# This one stands alone.
def door(rule: str, cut_from: int, cut_until: int) -> tuple[int, int]:
    """One door for an hour. The center sends its list of blocked cards
    every second. A stolen card is blocked at the center in second 1000."""
    heard_at, knows_of_the_block = 0, False
    thief, shut = 0, 0  # seconds: the stolen card works / nobody gets in
    for now in range(3600):
        if not cut_from <= now < cut_until:  # the link works
            heard_at, knows_of_the_block = now, now >= 1000
        age = now - heard_at  # how old the door's list is
        answers = {
            "trust the old list": True,
            "refuse without the link": age == 0,
            "old, but at most 60 s": age <= 60,
        }[rule]
        if answers and now >= 1000 and not knows_of_the_block:
            thief += 1
        if not answers:
            shut += 1
    return thief, shut


if __name__ == "__main__":
    print(f"{'':25}{'a flicker of 5 s':>20}{'a cut of 30 minutes':>24}")
    print(f"{'':25}{'thief':>10}{'shut':>10}{'thief':>14}{'shut':>10}")
    for rule in ("trust the old list", "refuse without the link",
                 "old, but at most 60 s"):
        flicker, long_cut = door(rule, 500, 505), door(rule, 990, 2790)
        print(f"{rule:25}{flicker[0]:8} s{flicker[1]:8} s"
              f"{long_cut[0]:12} s{long_cut[1]:8} s")
```

```text
                             a flicker of 5 s     a cut of 30 minutes
                              thief      shut         thief      shut
trust the old list              0 s       0 s        1790 s       0 s
refuse without the link         0 s       5 s           0 s    1800 s
old, but at most 60 s           0 s       0 s          50 s    1740 s
```

Read the rows as three characters. The first never shuts, and it gave a thief half an hour. The second is safe, and every flicker of the network closes the building. The third rides out the flicker, and after one minute it becomes the second.

It still has to choose during a long cut. What it adds is a promise that the center can make *alone*: "this card opens no door later than 60 seconds from now." The center doesn't need to reach the door for that. It only needs to know the door's rule, and to wait a minute before it tells the owner "blocked everywhere". Add a little for clocks that run at different speeds. The same idea, with a time limit that ends by itself, is the lease on the page about [locks](/distributed-systems/consensus/locks-and-leases/).

**What to do.** For every copy that answers alone, write down three things: how old its answer may be, what it does when it is older, and who decides that. For a vault, "shut" is right. For a fire door, it is "open". For a price, "show it, with its time". An engineer can build each of them, and the business has to choose.

**The question:** "when did this copy last hear from the source, and at which age does it stop answering?"

### A list that only grows is safe to merge. Is it safe to read "no" from it?

**It shows itself like this.** A patient got a dose twice. Both wards recorded it correctly, and after the link came back the merged list was complete and right.

The first of the four ways says: let both sides collect, and merge later. That is sound for *adding*. But somebody reads the list in the meantime, and the dangerous answer is the one that isn't in it.

```python
# This one stands alone.
class Tablet:
    """One ward's list of doses that were given. It only ever grows."""

    def __init__(self) -> None:
        self.given: set[tuple[str, str]] = set()
        self.other_known_until = "00:00"

    def sync(self, other: "Tablet", now: str) -> None:
        both = self.given | other.given
        self.given, other.given = set(both), set(both)
        self.other_known_until = other.other_known_until = now

    def had_it_v1(self, patient: str, dose: str) -> str:
        return "yes" if (patient, dose) in self.given else "no"

    def had_it_v2(self, patient: str, dose: str) -> str:
        if (patient, dose) in self.given:
            return "yes"
        return f"not up to {self.other_known_until}. After that: unknown"


if __name__ == "__main__":
    ward_a, ward_b = Tablet(), Tablet()
    ward_a.sync(ward_b, "13:40")  # the last time that the link worked
    ward_a.given.add(("bed 12", "the dose of 14:00"))  # given at 14:05
    print("14:20, ward B, v1:", ward_b.had_it_v1("bed 12", "the dose of 14:00"))
    print("14:20, ward B, v2:", ward_b.had_it_v2("bed 12", "the dose of 14:00"))
    ward_a.sync(ward_b, "15:10")
    print("15:10, ward B, v2:", ward_b.had_it_v2("bed 12", "the dose of 14:00"))
```

```text
14:20, ward B, v1: no
14:20, ward B, v2: not up to 13:40. After that: unknown
15:10, ward B, v2: yes
```

Ward B's list has no entry, and `v1` turns that into "no". But ward B hasn't heard from ward A since 13:40, and the dose was given at 14:05. "It is in my list" is a fact, whenever you read it. "It is not in my list" says something only about the time up to which you have heard from everybody.

**What to do.** Keep, next to every merged list, the time up to which each other side is known. Show it wherever somebody may act on a "no": "no dose recorded. Ward A is known only up to 13:40." Then the nurse picks up the phone. It is one more line on the screen, and without it the list shows the same on both days.

**The question:** "who acts on something being *absent* here, and up to when do they really know?"

### What does sharing out cost on a day when the demand doesn't fit the shares?

**It shows itself like this.** "Sold out," says the shop in the west at ten in the morning. In the evening, 30 seats are empty.

[Build 7](#build-7-share-it-out) shared 100 seats 60 to 40, and it worked, because 90 and 70 people wanted them. Here is the same sum on another day.

```python
# This one stands alone.
def sold(wanted: dict[str, int], shares: dict[str, int]) -> int:
    """100 seats, no link. Each side sells from its own share only."""
    return sum(min(wanted[side], shares[side]) for side in wanted)


if __name__ == "__main__":
    plans = {
        "shared out 60 to 40": {"west": 60, "east": 40},
        "only the west sells": {"west": 100, "east": 0},
        "shared out 90 to 10": {"west": 90, "east": 10},
    }
    for wanted in ({"west": 90, "east": 70}, {"west": 90, "east": 10}):
        west, east = wanted["west"], wanted["east"]
        print(f"wanted: {west} in the west, {east} in the east")
        for name, shares in plans.items():
            print(f"   {name}: {sold(wanted, shares):3} of 100 seats sold")
```

```text
wanted: 90 in the west, 70 in the east
   shared out 60 to 40: 100 of 100 seats sold
   only the west sells:  90 of 100 seats sold
   shared out 90 to 10: 100 of 100 seats sold
wanted: 90 in the west, 10 in the east
   shared out 60 to 40:  70 of 100 seats sold
   only the west sells:  90 of 100 seats sold
   shared out 90 to 10: 100 of 100 seats sold
```

With 90 people in the west and 10 in the east, 60 to 40 sells 70 seats. Thirty people hear "no" while thirty seats lie unsold on the other side. A share is a promise to one side, and what one side holds the other can't sell. So sharing does have a price: **a "no" that comes too early.** It is still much better than a "yes" that is wrong.

**What to do.**

- Set the shares by yesterday's demand, and not half and half.
- While the link works, move seats to where they run low, long before a side is empty. A side that asks only when it has nothing left asks at the worst moment.
- Don't share out everything. Keep a part that is sold only while the link works, so that it can go wherever the demand is.
- When a side is empty and the link is down, say "none here at the moment", and not "sold out".

**The question:** "what happens on the side whose share runs out first, while the other side still has plenty?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**The list is suddenly empty. Do I believe it?** Gateways ask a directory for the addresses of 40 servers. A line to the directory is cut for two minutes, and the whole site is down, although every server is fine and every gateway can reach them. When the line is back, the site stays down for a little longer.

Two pieces of code did the same thing. The gateway turned "no answer" into "there are no servers". And the directory, which had heard from no server for 30 seconds, deleted all 40, and then answered "none" until they had reported again. More machines for the directory would not have helped. It had not failed. It could not be reached.

For a question like "where are the servers?", an old answer is nearly always almost right, and no answer is the worst one. So:

- **No answer:** keep the last list, go on with it, and raise an alarm.
- **A sudden 0, or a list that loses a large part at once:** don't believe it. It is far more likely that the one who answers has a problem than that 40 servers died in the same second. Keep the old list, try the servers directly, and tell a person. The directory can have the same rule: if nearly all reports stop at once, the fault is probably its own line, so it deletes nothing.

The price is small. If one of 40 servers really is dead, one request in 40 goes to a dead address first, notices, and tries another.

The choice is made for each question, not for the directory as a whole. "Who may run the billing?" gets the opposite rule: an old answer there can mean that two servers run it, so without a fresh answer nobody starts, and whoever is running stops when their permission has run out.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>Each cash register of a supermarket keeps a copy of the prices, so that it can go on selling when the link to the office is down. In January, one store sold at December's sale prices for nine days.</summary>

*How old may an answer be?* Nobody had said. The register's link had broken, it went on with its copy, as designed, and nothing told a person that the copy was nine days old. For prices, "go on with the old copy" is the right choice for an hour, and perhaps for a day. Give the copy an age limit and a behavior beyond it: after a day, the screen shows "prices as of 2 January" to the cashier and raises an alarm in the office. A register that stops selling would be worse here. A copy that gets older without a word is the fault.

</details>

<details class="check" markdown="1">
<summary>Two offices of a bank collect "accounts that must be frozen" and merge their lists. During a cut, a clerk in office B looks up an account, sees that it is not on the list, and pays out. Office A had frozen it ten minutes before.</summary>

*Is it safe to read "no" from it?* The list only grows, and taking a right away needs nobody's agreement, as the page says. So office A did the right thing. The mistake is on the reading side: "not on my list" was read as "not frozen", although office B had not heard from A for an hour. The screen has to show up to when A is known. And for paying out a large sum, the rule can be stricter: no payout above a limit while any office is unknown for more than a few minutes. That is the first question again, about the age of an answer.

</details>

<details class="check" markdown="1">
<summary>A team of two warehouses shares the stock of each article half and half, so that both can sell when the link is down. The link is almost never down. Customers in the north often see "out of stock" for articles of which the south has hundreds.</summary>

*What does sharing cost when the demand doesn't fit?* The shares are fixed, and nobody moves them. The design is paying the price of a cut every day, although cuts are rare. Move stock between the shares all the time while the link works, so that both sides always have some days of their own demand. Or share out only a small part for the day of the cut, and sell the rest from one place while the link is there. The seats of Build 7 could "lend each other some". Here nobody built that half.

</details>

## Where it shows up

- **Choosing a database.** "Is it CP or AP?" is too coarse a question. Ask "what does *this* operation do when the link is down, and what does it cost when the link is up?"
- **Multi-region design.** A CP system spanning regions pays cross-region latency on every write. An AP system is fast everywhere and needs conflict handling.
- **Mixed designs.** Many applications keep a CP core for passwords and rights, and an AP edge for carts, feeds and counters.
- **Cash machines, airlines and warehouses** have lived with this for longer than computers have been connected: limits, overbooking, shares for each shop, and letters of apology.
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
