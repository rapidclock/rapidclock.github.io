---
title: "Raft: Electing a Leader"
description: The first half of Raft, the consensus algorithm designed to be understood. Terms, heartbeats, randomized timeouts and the voting rules that allow at most one leader at a time.
kind: concept
level: Intermediate
time: 75 min
prereqs:
  - /distributed-systems/consensus/the-problem/
next:
  - /distributed-systems/consensus/raft-log-replication/
papers:
  - ongaro-2014
---

## The problem

By 2013 [Paxos](/distributed-systems/consensus/paxos/) had been the standard answer to consensus for over a decade, and it had a reputation. Students found it baffling. Engineers who built it found that the papers stopped well short of a working system, and each team filled the gaps differently.

Diego Ongaro and John Ousterhout at Stanford set a different goal: design a consensus algorithm whose first priority is that people can **understand** it. They split the problem into three parts that can be learned one at a time:

1. **Leader election.** Choose one server to be in charge. This page.
2. **Log replication.** The leader copies its log to the others. [Next page](/distributed-systems/consensus/raft-log-replication/).
3. **Safety.** The rules that tie the two together. Also next page.

The result is **Raft**. It builds a [replicated log](/distributed-systems/consensus/replicated-log/), as Multi-Paxos does, with far fewer decisions left to the implementer.

## Building the idea

### Step 1: Three roles

Every server is in one of three states:

- **Follower.** Passive. Answers requests from leaders and candidates.
- **Candidate.** Trying to become leader.
- **Leader.** Handles all client requests and tells followers what to do.

Everyone starts as a follower. In normal operation there is one leader and the rest are followers.

### Step 2: Terms

Time is divided into **terms**, numbered 1, 2, 3 and so on. Each term starts with an election. If a candidate wins, it leads for the rest of that term. Raft guarantees **at most one leader per term**.

The term number is a [logical clock](/distributed-systems/time/lamport-clocks/). Every message carries the sender's term, and two rules apply everywhere:

- If you see a **higher** term than yours, adopt it and become a follower at once.
- If you receive a message with a **lower** term, reject it. The sender is out of date.

Those two rules are how a stale leader finds out it has been replaced.

### Step 3: Heartbeats and the election timeout

A leader sends a **heartbeat** to every follower at short intervals, for example every 50 ms. Each follower runs a countdown, the **election timeout**, and resets it whenever a heartbeat arrives.

If the countdown reaches zero, the follower concludes there is no working leader and starts an election.

The numbers have to sit in the right order.

```text
travel time   <   time between heartbeats   <<   election timeout
 1 to 20 ms          50 ms                        150 to 300 ms
```

Two or three heartbeats may get lost or be late, and the follower still stays calm. If the timeout is too close to the interval, a single late message looks like a dead leader. We let a simulated cluster run for one minute with nothing failing. With ten heartbeats a second it elected one leader. With four a second, 250 ms apart, it elected 237 of them. (Exercise 4 repeats this in ticks and counts 232. It is another run.) In the other direction there is room: the timeout only has to be short enough that people do not notice the gap when a leader really dies.

**And a machine that is far away?** Say that a heartbeat needs 100 ms to get there. You might think that the journey uses up most of the patience. It doesn't. If every heartbeat is 100 ms late, they still arrive 50 ms apart, and the follower stays calm for ever. What counts is the *gap between two arrivals*, and a long line makes gaps in two ways. Its travel time goes up and down by more. And when a packet is lost, the connection holds back everything behind it until that packet has been sent again, and that takes a fifth of a second or more. We let a small program count how often a follower with a patience of 150 to 300 ms loses it, while the leader is perfectly well:

| The way to the follower | Its patience runs out |
| --- | --- |
| 1 ms or 100 ms, always the same | never |
| 100 ms, and by chance up to 150 ms more | about once a minute |
| 100 ms, and one packet in a hundred is lost | 11 times a minute |
| any of these, with a patience of 1 to 2 seconds | never |
| any way, and a leader that waits 800 ms for its disk now and then | every time that it waits |

The last row is the one that people meet most. Sending more often doesn't help there, because a leader that is stuck sends nothing. [A program further down](#what-can-keep-a-living-leader-from-sending) counts it.

There is a second reason. A follower that has lost its patience asks for votes, and the answers need 200 ms to come back. If its patience is shorter than that, it gives up before they arrive, and begins again with a higher term. And every higher term takes the lead away from a leader that has done nothing wrong.

So for a far machine, choose the patience from the longest gap that you have measured, and not from the travel time: here, a second or two. The price is that a leader that really dies is missed for that long, and nobody can write in the meantime. You can also keep the leader and a majority close together, and let the far one only follow. [Pre-vote](/distributed-systems/consensus/raft-in-production/#step-4-stopping-disruptive-servers) then keeps one impatient machine from disturbing the others.

### Step 4: Running for election

The follower:

1. Adds one to its term.
2. Becomes a candidate and votes for itself.
3. Sends **RequestVote** to all the other servers.

Each server grants its vote under two conditions. It has **not already voted in this term**. And the candidate's log is at least as up to date as its own (explained on the next page). A server writes its vote to disk before replying, so a restart cannot make it vote twice.

### Step 5: Three ways an election ends

- **The candidate wins.** It gets votes from a majority, becomes leader, and immediately sends heartbeats so nobody else starts an election.
- **Someone else wins.** A heartbeat arrives from a leader with a term at least as high. The candidate steps back to follower.
- **Nobody wins.** Two candidates split the votes and neither has a majority. They time out and try again in a new term.

### Step 6: Randomness prevents repeated ties

If every server used the same timeout, they would all become candidates together, forever. So each server picks its timeout **at random** from a range. The paper suggests 150 to 300 ms. Usually one server times out well before the rest, wins, and sends heartbeats before anyone else wakes up. When a tie does happen, everybody picks a new random timeout for the next election, and that breaks it.

This is how Raft lives with [FLP](/distributed-systems/consensus/the-problem/): safety never depends on timing, and randomness makes endless ties practically impossible.

### Step 7: Why two leaders cannot share a term

Each server votes at most once per term. Winning needs a majority. Two candidates would need two majorities, and [any two majorities share a server](/distributed-systems/consensus/the-problem/), which would have had to vote twice.

Two leaders can exist at the same moment in **different** terms. A leader cut off by a partition does not know a new one was elected. But it cannot reach a majority, so it cannot commit anything, and the first message it sees from the newer term makes it step down.

### Step 8: One run, start to finish

Five servers with timeouts of 5, 3, 7, 4 and 6 ticks. This is the run the program below produces.

```text
tick 3     n2 has the shortest timeout and runs out of patience first.
           It starts term 1. All five vote for it. Leader.
tick 4, 5  n2 sends heartbeats. Every countdown resets.
tick 6     n2 freezes. Its machine is stopped for a while. Silence.
tick 8     n4 has the next shortest timeout. It starts term 2 and gets
           4 votes of 5 (n2 does not answer). Leader.
tick 12    n2 wakes up. For n2 no time has passed, and it goes on as
           leader of term 1. Its first heartbeat meets a server in
           term 2. It steps down.
```

Notice what did the work. Nobody decided that n2 was dead, and nobody told n2 it had been replaced. Silence triggered the election, a majority settled it, and a term number corrected the one server with an out-of-date view.

Why "freezes" and not "crashes"? A server that really crashes comes back as a follower. It reads its term and its vote from disk, and it has forgotten that it ever led. The dangerous one is the server that was only *away*: stopped by its operating system, or cut off by the network. It still believes everything it believed before.

## What people get wrong

- **"Raft guarantees one leader at a time."** It guarantees one leader per *term*. Two servers can both believe they lead at the same moment, in different terms. Only the one in the newer term can get anything committed.
- **"The election picks the best server."** It picks the first up-to-date server whose timer fires. Speed, load and location play no part unless you add them.
- **"A higher term means a more legitimate leader."** A higher term means a more recent *attempt*. A server that has been cut off can run its term up to 50 without ever winning anything. Terms order events. They do not confer authority.
- **"Randomised timeouts make split votes impossible."** They make them rare. A tie can still happen, and the cure is simply another election with fresh timeouts.
- **"A crashed server forgets everything, so restarting it is harmless."** Its term and its vote are on disk for exactly this reason. A server that forgot its vote could vote twice in one term.
- **"A candidate needs a majority of the servers that are up."** A majority of *all* servers, dead ones included. Otherwise each side of a partition would count itself as the whole cluster.

## Try it yourself

{% include viz.html type="raft" scenario="election" %}

Five servers in a ring. Each shows its role, its term and a countdown arc for its election timeout.

1. Press **Play**. Watch one timeout expire first, the vote requests go out, and a leader emerge.
2. Click the leader and choose **Crash**. Watch the followers' countdowns run out and a new term begin.
3. Choose **Restart** on the old leader. It comes back as a follower in its old term and knows nothing of the new leader. Watch what the first heartbeat from the new leader does to it.
4. Press **Force split vote** to make three timeouts expire together. Step through the failed election and the retry.
5. Use **Partition** to isolate two servers. Their terms climb as they keep failing to get elected.

## Build it by hand

You will build the election half of a Raft node and run a five-node cluster on a simulated clock: a first election, a leader that freezes, a second election, and the old leader coming back. Then an election that nobody wins. Time advances in **ticks**, one loop iteration each, so the run is the same every time.

### Build 1: What a node remembers

```python
from dataclasses import dataclass


@dataclass
class Node:
    name: str
    timeout: int  # ticks of silence before starting an election
    term: int = 0
    voted_for: str | None = None
    role: str = "follower"
    silence: int = 0
    awake: bool = True
```

`term` and `voted_for` are the two fields Raft's safety rests on, and a real node writes both to disk before answering any message. `timeout` is how many ticks of silence this node tolerates before it suspects the leader is gone, and `silence` counts the ticks since it last heard from one. Each node gets a different timeout, which stands in for Raft's randomised timers.

### Build 2: Ask for votes

A candidate has already raised its term and voted for itself. Build 5 does that. Now it asks everyone else. In a real cluster this is the `RequestVote` message and its reply. Here the candidate's loop plays both sides.

```python
def ask_for_votes(candidate: Node, nodes: list[Node], tick: int) -> None:
    votes = 1  # its own
    for peer in nodes:
        if peer is candidate or not peer.awake:
            continue
        if peer.term > candidate.term:  # somebody is further than I am
            candidate.term, candidate.role = peer.term, "follower"
            candidate.voted_for = None
            return
        if candidate.term > peer.term:  # a higher term: forget the old vote
            peer.term, peer.voted_for, peer.role = candidate.term, None, "follower"
        if peer.voted_for is None:
            peer.voted_for, peer.silence = candidate.name, 0  # one vote per term
            votes += 1
```

Three rules, in this order.

- Is the peer in a *higher* term? Then the candidate is the one who is behind. It gives up.
- Is the peer in a *lower* term? Then it adopts the new one, forgets its old vote and becomes a follower. This is how an old leader gets deposed.
- Has the peer voted in this term? If not, the candidate gets the vote. `voted_for is None` is the entire "one vote per term" rule, and it is why two leaders cannot be elected in the same term: each would need a majority, and two majorities share a node that would have had to vote twice.

Granting a vote also resets the voter's `silence`, so that it does not start a competing election a moment later.

### Build 3: Count

```python
    won = votes > len(nodes) // 2
    if won:
        candidate.role = "leader"
    result = "becomes leader" if won else "no majority"
    print(f"tick {tick:2}: {candidate.name} asks in term {candidate.term},", end=" ")
    print(f"{votes} of {len(nodes)} votes, {result}")
```

More than half of *all* nodes, counting the ones that do not answer. A candidate that can reach only two of five can never win, which is what keeps the small side of a partition from electing its own leader.

### Build 4: Heartbeats

A leader keeps its followers quiet by sending a message every tick.

```python
def send_heartbeats(leader: Node, nodes: list[Node], tick: int) -> None:
    for peer in nodes:
        if peer is leader or not peer.awake:
            continue
        if peer.term > leader.term:  # someone has moved on without me
            print(f"tick {tick:2}: {leader.name} meets term {peer.term} and steps down")
            leader.term, leader.role, leader.voted_for = peer.term, "follower", None
            return
        if peer.term < leader.term:
            peer.term, peer.voted_for = leader.term, None
        peer.role, peer.silence = "follower", 0
```

The first branch is the leader discovering it is out of date: some peer is in a later term, so an election happened without it. It steps down immediately. Otherwise the heartbeat brings the peer up to the leader's term and resets its silence counter.

### Build 5: The clock

One tick: leaders send heartbeats, and everyone else waits a little longer.

```python
def step(nodes: list[Node], tick: int) -> None:
    for node in nodes:
        if node.awake and node.role == "leader":
            send_heartbeats(node, nodes, tick)
        elif node.awake:
            node.silence += 1

    impatient = [n for n in nodes if n.awake and n.role != "leader" and n.silence >= n.timeout]
    for node in impatient:  # first, all of them vote for themselves
        node.term, node.role, node.silence = node.term + 1, "candidate", 0
        node.voted_for = node.name
    for node in impatient:  # then they ask the others
        if node.role == "candidate":
            ask_for_votes(node, nodes, tick)
```

Then come all nodes whose patience has run out in this tick. The order matters. *First* every one of them starts a new term and votes for itself, and only then do they ask each other. In a real cluster these things happen at the same time on different machines. If we let the first node finish its whole election before the second one wakes up, there could never be a tie, and the program would hide the most interesting case.

The last two lines check the promise of Step 7 after every tick.

```python
    terms = [n.term for n in nodes if n.role == "leader"]
    assert len(terms) == len(set(terms)), f"tick {tick}: two leaders in one term"
```

### Build 6: A leader that freezes

```python
nodes = [Node("n1", 5), Node("n2", 3), Node("n3", 7), Node("n4", 4), Node("n5", 6)]
n2 = nodes[1]
for tick in range(1, 14):
    if tick == 6:
        n2.awake = False
        print("tick  6: n2 freezes")
    if tick == 12:
        n2.awake = True
        print("tick 12: n2 wakes up and still believes that it leads term 1")
    step(nodes, tick)
leader = next(n for n in nodes if n.role == "leader")
print("terms now:", *(n.term for n in nodes), "leader:", leader.name)
```

`n2` has the shortest timeout and wins term 1. It freezes at tick 6. Nobody hears a heartbeat, `n4` runs out of patience first and wins term 2. At tick 12 `n2` wakes up, still a leader in its own eyes. It sends a heartbeat, meets term 2 and steps down.

### Build 7: An election that nobody wins

```python
print("three nodes with the same timeout:")
same = [Node("a", 3), Node("b", 3), Node("c", 3)]
for tick in range(1, 7):
    step(same, tick)
```

All three wake up at the same moment, vote for themselves, and find that the others have already voted. Then all three wait equally long, and it happens again. It would go on for ever. This is what the random timeouts are for, and exercise 2 lets you see them work.

### Check it

- The assertion must never fail, and `term` must never decrease on any node.
- Break it on purpose: remove the condition `if peer.voted_for is None:` so that everybody always gives their vote. The run with five nodes still looks fine, because only one node asks at a time. The run with three nodes stops with "tick 3: two leaders in one term". The rule is needed on the day when two ask at once.
- Put the rule back. `len(nodes) // 2` counts all nodes, whether they answer or not. Exercise 5 shows what happens if each side of a cut cluster counts only itself.

### Take it further

Each exercise has its result in brackets. The first four are variations of one program. The hints help you to get it started, and the solutions are below.

1. **Messages.** Replace the direct loops with messages that take a random time. A candidate now collects its votes over several ticks. Run 300 seeds. Can one term have two winners? And without the vote rule? (Never. Without the rule, in many of the runs)
2. **Chance.** Draw a new random timeout whenever `silence` goes back to 0. Compare it with equal timeouts for everybody. (With chance there is always a leader after 100 ticks. With equal ones there is none, in any of 300 runs)
3. **A cut.** Separate the leader and one follower from the other three. Who leads on which side? What happens when the cut is repaired? (The three elect a leader in a higher term. The old one stays leader in its old term and cannot do anything. Afterwards one leader is left, and it is not the old one)
4. **Too few heartbeats.** Let the timeouts be 15 to 30 ticks and send a heartbeat every 5, 10 or 25 ticks. Nothing fails. How many leaders are elected in 6,000 ticks? (One, one, and hundreds)
5. **Count wrongly.** Cut five nodes into two and three, and let each side count only the nodes that it can reach. The program of this page does that if you hand it the two sides one after the other, `step(cut[:2], tick)` and `step(cut[2:], tick)`. (Two leaders, both in term 1)

<details class="check" markdown="1">
<summary>Hints: from function calls to messages</summary>

Now a candidate does not get its answers in one go. It has to remember how many votes it has, and go on living in the meantime.

- The network is a list of letters: `(arrives at tick, to, from, kind, term, granted)`. When you send one, draw a random arrival, 1 to 3 ticks from now.
- In each tick, first deliver all letters that are due, then let the clocks run.
- There are three kinds: `ask` (please vote for me), `vote` (yes or no) and `beat` (the heartbeat). A fourth one, `late`, is the answer to a leader that is out of date.
- For *every* letter, before anything else: is its term higher than mine? Then adopt it, forget my vote, become a follower.
- A vote counts only if it is for my current term and I am still a candidate.
- A candidate that gets a heartbeat of its own term has lost. It becomes a follower.
- Whenever `silence` goes back to 0, draw a new timeout.

</details>

<details class="check" markdown="1">
<summary>Solutions 1 to 4: messages, chance, a cut, and too few heartbeats</summary>

```python
import random


class Server:
    def __init__(self, name: str) -> None:
        self.name, self.term, self.role = name, 0, "follower"
        self.voted_for: str | None = None
        self.votes: set[str] = set()
        self.silence = self.timeout = 0


class Cluster:
    def __init__(self, seed, low=10, high=20, every=3, vote_once=True) -> None:
        self.rng, self.low, self.high = random.Random(seed), low, high
        self.every, self.vote_once = every, vote_once
        self.tick, self.letters = 0, []
        self.small_side: set[str] = set()  # cut off from the others
        self.won: list[tuple[int, str]] = []  # (term, name) of every winner
        self.servers = {name: Server(name) for name in "abcde"}
        for server in self.servers.values():
            self.calm(server)

    def calm(self, server: Server) -> None:
        server.silence = 0
        server.timeout = self.rng.randint(self.low, self.high)

    def send(self, me: Server, to: str, kind: str, granted=False) -> None:
        if (me.name in self.small_side) == (to in self.small_side):
            arrival = self.tick + self.rng.randint(1, 3)
            self.letters.append((arrival, to, me.name, kind, me.term, granted))

    def tell_all(self, me: Server, kind: str) -> None:
        for name in self.servers:
            if name != me.name:
                self.send(me, name, kind)

    def receive(self, me: Server, sender: str, kind, term: int, ok) -> None:
        if term > me.term:
            me.term, me.voted_for, me.role = term, None, "follower"
        if kind == "ask":
            free = me.voted_for in (None, sender) or not self.vote_once
            granted = term == me.term and free
            if granted:
                me.voted_for = sender
                self.calm(me)
            self.send(me, sender, "vote", granted)
        elif kind == "vote" and me.role == "candidate":
            if ok and term == me.term:
                me.votes.add(sender)
            if len(me.votes) > len(self.servers) // 2:
                me.role = "leader"
                self.won.append((me.term, me.name))
                self.tell_all(me, "beat")
        elif kind == "beat" and term == me.term:
            me.role = "follower"
            self.calm(me)
        elif kind == "beat":
            self.send(me, sender, "late")  # only the term matters

    def step(self) -> None:
        self.tick += 1
        due = [x for x in self.letters if x[0] <= self.tick]
        self.letters = [x for x in self.letters if x[0] > self.tick]
        for _, to, sender, kind, term, ok in due:
            self.receive(self.servers[to], sender, kind, term, ok)
        for me in self.servers.values():
            me.silence += 1
            if me.role == "leader":
                if self.tick % self.every == 0:
                    self.tell_all(me, "beat")
            elif me.silence >= me.timeout:
                me.term, me.role = me.term + 1, "candidate"
                me.voted_for, me.votes = me.name, {me.name}
                self.calm(me)
                self.tell_all(me, "ask")

    def run(self, ticks: int) -> "Cluster":
        for _ in range(ticks):
            self.step()
        return self

    def two_in_one_term(self) -> bool:
        return len({term for term, _ in self.won}) < len(self.won)


if __name__ == "__main__":
    runs = range(300)
    good = [Cluster(seed).run(100) for seed in runs]
    bad = [Cluster(seed, vote_once=False).run(100) for seed in runs]
    same = [Cluster(seed, low=12, high=12).run(100) for seed in runs]
    print("two leaders in one term, in how many of 300 runs?")
    print("  with the vote rule:   ", sum(c.two_in_one_term() for c in good))
    print("  without the vote rule:", sum(c.two_in_one_term() for c in bad))
    print("no leader at all after 100 ticks?")
    print("  with random timeouts: ", sum(not c.won for c in good))
    print("  with equal timeouts:  ", sum(not c.won for c in same))

    cluster = Cluster(seed=1).run(50)
    term, old = cluster.won[-1]
    friend = next(name for name in cluster.servers if name != old)
    cluster.small_side = {old, friend}
    cluster.run(100)
    print(f"during the cut: {old} leads term {term}.", end=" ")
    print("The big side: term {}, {}".format(*cluster.won[-1]))
    cluster.small_side = set()
    cluster.run(60)
    roles = [f"{s.name} {s.role}" for s in cluster.servers.values()]
    print("after the cut:", ", ".join(roles))

    for every in (5, 10, 25):  # timeouts of 15 to 30 ticks
        won = len(Cluster(1, low=15, high=30, every=every).run(6000).won)
        print(f"heartbeat every {every:2} ticks, elections in 6000 ticks: {won}")
```

```text
two leaders in one term, in how many of 300 runs?
  with the vote rule:    0
  without the vote rule: 135
no leader at all after 100 ticks?
  with random timeouts:  0
  with equal timeouts:   300
during the cut: e leads term 1. The big side: term 2, d
after the cut: a follower, b follower, c follower, d leader, e follower
heartbeat every  5 ticks, elections in 6000 ticks: 1
heartbeat every 10 ticks, elections in 6000 ticks: 1
heartbeat every 25 ticks, elections in 6000 ticks: 232
```

Look at the third line. Without "one vote per term" the mistake shows up in only some of the runs.

After the cut, the old leader is still a leader in its own term. It has one friend, two votes of five, and can do nothing. When the link is back, one heartbeat with a higher term is enough.

In the last lines nothing ever fails. The only thing that changes is how often the leader speaks, and with a heartbeat every 25 ticks the cluster is busy with nothing but elections.

</details>

<details class="check" markdown="1">
<summary>Solution 5: count wrongly</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    print("cut in two, and each side counts only itself:")
    cut = [Node("n1", 3), Node("n2", 5), Node("n3", 4), Node("n4", 6), Node("n5", 7)]
    for tick in range(1, 6):
        step(cut[:2], tick)  # here len(nodes) is 2
        step(cut[2:], tick)  # and here it is 3
```

```text
cut in two, and each side counts only itself:
tick  3: n1 asks in term 1, 2 of 2 votes, becomes leader
tick  4: n3 asks in term 1, 3 of 3 votes, becomes leader
```

Both leaders are elected according to the rules, and both are in term 1. The only mistake is `len(nodes)`. That is why a majority is always counted from the nodes that *exist*, and why every node keeps a list of them. And it is why changing that list is [a chapter of its own](/distributed-systems/consensus/raft-in-production/#step-2-changing-the-members-safely).

</details>

## In code

A small deterministic simulation. Timeouts are fixed, not random, so the output is repeatable, and messages are delivered at once within a tick.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
on election timeout (follower or candidate):
    term = term + 1
    role = candidate
    voted_for = me
    send RequestVote(term, me, my last log position) to all

on RequestVote(term, candidate, last log position):
    if term > my term: my term = term; voted_for = none; role = follower
    if term == my term
       and voted_for is none or candidate      (it may ask twice,
                                               if a reply got lost)
       and candidate's log is at least as up to date as mine:
        voted_for = candidate      (write to disk first)
        reset election timeout
        grant vote
    else: refuse

candidate, on votes from a majority:
    role = leader
    send heartbeats to all, and keep sending
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass
class Node:
    name: str
    timeout: int  # ticks of silence before starting an election
    term: int = 0
    voted_for: str | None = None
    role: str = "follower"
    silence: int = 0
    awake: bool = True


def ask_for_votes(candidate: Node, nodes: list[Node], tick: int) -> None:
    votes = 1  # its own
    for peer in nodes:
        if peer is candidate or not peer.awake:
            continue
        if peer.term > candidate.term:  # somebody is further than I am
            candidate.term, candidate.role = peer.term, "follower"
            candidate.voted_for = None
            return
        if candidate.term > peer.term:  # a higher term: forget the old vote
            peer.term, peer.voted_for, peer.role = candidate.term, None, "follower"
        if peer.voted_for is None:
            peer.voted_for, peer.silence = candidate.name, 0  # one vote per term
            votes += 1
    won = votes > len(nodes) // 2
    if won:
        candidate.role = "leader"
    result = "becomes leader" if won else "no majority"
    print(f"tick {tick:2}: {candidate.name} asks in term {candidate.term},", end=" ")
    print(f"{votes} of {len(nodes)} votes, {result}")


def send_heartbeats(leader: Node, nodes: list[Node], tick: int) -> None:
    for peer in nodes:
        if peer is leader or not peer.awake:
            continue
        if peer.term > leader.term:  # someone has moved on without me
            print(f"tick {tick:2}: {leader.name} meets term {peer.term} and steps down")
            leader.term, leader.role, leader.voted_for = peer.term, "follower", None
            return
        if peer.term < leader.term:
            peer.term, peer.voted_for = leader.term, None
        peer.role, peer.silence = "follower", 0


def step(nodes: list[Node], tick: int) -> None:
    for node in nodes:
        if node.awake and node.role == "leader":
            send_heartbeats(node, nodes, tick)
        elif node.awake:
            node.silence += 1

    impatient = [n for n in nodes if n.awake and n.role != "leader" and n.silence >= n.timeout]
    for node in impatient:  # first, all of them vote for themselves
        node.term, node.role, node.silence = node.term + 1, "candidate", 0
        node.voted_for = node.name
    for node in impatient:  # then they ask the others
        if node.role == "candidate":
            ask_for_votes(node, nodes, tick)

    terms = [n.term for n in nodes if n.role == "leader"]
    assert len(terms) == len(set(terms)), f"tick {tick}: two leaders in one term"


if __name__ == "__main__":
    nodes = [Node("n1", 5), Node("n2", 3), Node("n3", 7), Node("n4", 4), Node("n5", 6)]
    n2 = nodes[1]
    for tick in range(1, 14):
        if tick == 6:
            n2.awake = False
            print("tick  6: n2 freezes")
        if tick == 12:
            n2.awake = True
            print("tick 12: n2 wakes up and still believes that it leads term 1")
        step(nodes, tick)
    leader = next(n for n in nodes if n.role == "leader")
    print("terms now:", *(n.term for n in nodes), "leader:", leader.name)

    print("three nodes with the same timeout:")
    same = [Node("a", 3), Node("b", 3), Node("c", 3)]
    for tick in range(1, 7):
        step(same, tick)
```

</div>
</div>

Output:

```text
tick  3: n2 asks in term 1, 5 of 5 votes, becomes leader
tick  6: n2 freezes
tick  8: n4 asks in term 2, 4 of 5 votes, becomes leader
tick 12: n2 wakes up and still believes that it leads term 1
tick 12: n2 meets term 2 and steps down
terms now: 2 2 2 2 2 leader: n4
three nodes with the same timeout:
tick  3: a asks in term 1, 1 of 3 votes, no majority
tick  3: b asks in term 1, 1 of 3 votes, no majority
tick  3: c asks in term 1, 1 of 3 votes, no majority
tick  6: a asks in term 2, 1 of 3 votes, no majority
tick  6: b asks in term 2, 1 of 3 votes, no majority
tick  6: c asks in term 2, 1 of 3 votes, no majority
```

## At work: your program during an election

You will use Raft every week without seeing it, inside etcd, Consul, Kafka or a database. What you notice is the moment when it has no leader. For some tenths of a second, nobody accepts a write. Your program has to get through that, and there are three different answers to handle:

- "I am not the leader. Ask n4." Go there at once.
- "I do not know who leads." An election is going on. Wait a moment, by chance a little more or less, and ask again.
- No answer. That machine is gone. Take the next one. And remember that a *write* without an answer may have happened, so it needs a [key](/distributed-systems/foundations/retries-and-idempotency/) before you send it again.

```python
import random
from collections.abc import Callable

Reply = tuple[str, str | None]  # ("ok", result) or ("not leader", who, if known)


def send(
    command: str,
    servers: list[str],
    ask: Callable[[str, str], Reply],
    sleep: Callable[[float], None],
    attempts: int = 10,
) -> str:
    """Find the leader, and be patient while there is none."""
    line = list(servers)  # who is asked next
    for attempt in range(attempts):
        target = line.pop(0)
        try:
            answer, detail = ask(target, command)
        except TimeoutError:
            answer, detail = "no answer", None
        print(f"  {target}: {answer}" + (f" ({detail})" if detail else ""))
        if answer == "ok":
            return detail
        line.append(target)  # to the end of the line
        if detail is None:  # nobody knows: wait, then ask the next one
            sleep(random.uniform(0, 0.05 * 2**attempt))
        else:  # somebody has been named, so ask there at once
            line.remove(detail)
            line.insert(0, detail)
    raise ConnectionError(f"no leader after {attempts} attempts")


if __name__ == "__main__":
    clock = 0.0

    def fake_cluster(server: str, command: str) -> Reply:
        """n1 is dead. The others are electing, and after 0.1 seconds n3 has won."""
        if server == "n1":
            raise TimeoutError
        if clock < 0.1:
            return "not leader", None
        return ("ok", f"{command} is saved") if server == "n3" else ("not leader", "n3")

    def fake_sleep(seconds: float) -> None:
        global clock
        clock += seconds

    random.seed(3)
    print(send("key 7: set x to 1", ["n1", "n2", "n3"], fake_cluster, fake_sleep))
```

```text
  n1: no answer
  n2: not leader
  n3: not leader
  n1: no answer
  n2: not leader (n3)
  n3: ok (key 7: set x to 1 is saved)
key 7: set x to 1 is saved
```

Look at the line of names. Whoever was of no use goes to its end, so every server gets its turn, even if the first two are dead for good.

The drivers of these systems do this for you. But they have a limit on the number of attempts, and it is your job to know what your program does when the limit is reached.

When you are the one who looks after such a cluster, the **term number** tells you most of what you want to know. In a healthy cluster it stands still for weeks. In etcd, `etcdctl endpoint status --cluster -w table` shows it in the column RAFT TERM. For other systems, see [Raft in Production](/distributed-systems/consensus/raft-in-production/#at-work-looking-after-a-cluster-of-three).

| What you see | What it usually means |
| --- | --- |
| The term climbs by one every few minutes, and writes pause each time | The heartbeats come too late. Nearly always a disk or a machine that is too busy, not a network that is broken. Look at how long the leader waits for its disk |
| There is no leader, and the term climbs all the time | Fewer than a majority can reach each other. Count the machines |
| The term jumped by some hundreds, and then the leader changed | A machine that had been cut off came back. That is what [pre-vote](/distributed-systems/consensus/raft-in-production/) prevents |

A longer timeout makes the first line disappear, and the cause stays. Look for the cause first.

## Pitfalls at work

The steps above show how a leader is elected when one dies. At work, most elections happen while the leader is alive, and the leader that comes out of one is not always the one you want. Each heading is a question that somebody with experience asks of a cluster that elects. Ask it of your own first. Then read what it finds.

### What can keep a living leader from sending?

**It shows itself like this.** Every night between two and three, writes stop for a second, four or five times. The network team finds nothing. The term number is 40 higher each morning.

Step 3 explained late heartbeats by the line between the machines. The table in [At work](#at-work-your-program-during-an-election) names the more common cause: the leader itself stands still. It waits for its disk, or the machine under it is busy with something else, and for that time it sends nothing at all.

```python
# This one stands alone.
def elections(every: int, patience: int, stuck: int) -> int:
    """One minute, all times in ms. A healthy leader sends a heartbeat
    at a fixed interval. Every ten seconds it waits for its disk for
    a while, and sends nothing meanwhile."""
    now, last_heard, count, next_stuck = 0, 0, 0, 10_000
    while now < 60_000:
        now += every
        if now >= next_stuck:
            now += stuck  # alive, and silent
            next_stuck += 10_000
        if now - last_heard > patience:
            count += 1  # a follower has lost its patience
        last_heard = now
    return count


if __name__ == "__main__":
    print("heartbeat every   patience   stuck for   elections in a minute")
    for every, patience, stuck in (
        (50, 300, 0), (50, 300, 800), (10, 300, 800), (50, 1000, 800),
    ):
        count = elections(every, patience, stuck)
        print(f"{every:12} ms {patience:7} ms {stuck:8} ms {count:10}")
```

```text
heartbeat every   patience   stuck for   elections in a minute
          50 ms     300 ms        0 ms          0
          50 ms     300 ms      800 ms          6
          10 ms     300 ms      800 ms          6
          50 ms    1000 ms      800 ms          0
```

The third row is the one to remember. Five times as many heartbeats change nothing, because a leader that is stuck for 800 ms sends none of them. Only two things help. More patience, as in the last row: then a leader that really dies is missed for a second, and nobody can write for that long. Or a leader that doesn't get stuck.

**What to do.** Look for what holds it up, in this order.

- **The disk.** Measure how long a write to the disk takes at its worst, and not on average. Give the cluster a disk of its own. The backup at two in the night, or another program's log, on the same disk is the usual finding.
- **The machine.** Too little memory, a neighbor on the same host that takes the processor, a pause in which a program tidies its memory.
- **Large pieces of work on the leader,** such as writing a snapshot, in the same loop that sends the heartbeats.

Then put two numbers on one screen: the changes of leader per day, and the longest disk write. If they rise together, you have the cause.

**The question:** "what is the longest time for which the leader does nothing, and is the followers' patience longer than that?"

### Which machines can win, and do I want each of them as the leader?

**It shows itself like this.** Since Tuesday's routine restart, every write takes 400 ms and used to take 4. Nothing reports an error. All three machines are healthy.

An election doesn't choose the best machine. It chooses the first one that is up to date and loses its patience. If one of three machines stands far away, it wins about one election in three.

```python
# This one stands alone.
ONE_WAY = {"ab": 1, "ac": 100, "bc": 100}  # ms. a and b share a room
CLIENT = {"a": 1, "b": 1, "c": 100}  # the web servers stand next to a and b


def write_takes(leader: str) -> int:
    """To the leader and back, and from there to the nearest other machine
    and back. With the leader itself, that one makes a majority of three."""
    others = [ms for pair, ms in ONE_WAY.items() if leader in pair]
    return 2 * CLIENT[leader] + 2 * min(others)


if __name__ == "__main__":
    for leader in "abc":
        ms = write_takes(leader)
        print(f"the leader is {leader}: a write takes {ms:3} ms")
```

```text
the leader is a: a write takes   4 ms
the leader is b: a write takes   4 ms
the leader is c: a write takes 400 ms
```

With c as the leader, every write travels the long way twice: from the client to c, and from c back to the room where the majority is. It is a hundred times slower and perfectly correct, so no alarm rings. And it stays that way until the next election, which may be weeks away.

**What to do.** Put the name of the leader on the screen, next to the time of a write. Then decide which machines should lead.

- Most systems can hand the lead to another machine with one command. Do it after every restart, by hand or by a script.
- Many let you say that a machine should not lead, or should only follow without a vote. A far machine that is there for safety is a good candidate for that.
- Don't put the machines of one cluster where the travel times differ a lot, unless you have decided what that costs. The page [Consensus After Raft](/distributed-systems/consensus/after-raft/) has the sum for it.

**The question:** "if the worst-placed machine wins the next election, what does a write cost, and who would notice?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**A longer wait: does it change the share of the time without a leader, or only the size of the pieces?** A firewall change lets machine C send, and blocks everything that others send to it. C hears no leader, raises the term and asks for votes. It can't win, because its log is old. But its higher term makes the healthy leader step down, again and again. Somebody makes all waits ten times as long, and as many requests fail as before.

Both lengths hang on the same setting: how long C waits before it disturbs again, and how long A and B wait before one of them stands. A simulation of this rule for one hour gives:

```text
wait 1 to 2 s:     1798 changes an hour, nobody leads for 67% of the time
wait 10 to 20 s:    180 changes an hour, nobody leads for 67% of the time
```

A tenth of the changes, each ten times as long. The share stays where it was, and a leader that really dies is now missed for 10 to 20 seconds. More patience helps against a signal that is *late*, as in Step 3. It does nothing against a machine that will *never* hear.

In the next five minutes, take C out: switch it off, or cut it off in both directions. A and B are two of three and work without trouble, but until C is back, neither of them may fail. Then repair the firewall. The rule that prevents it is [pre-vote](/distributed-systems/consensus/raft-in-production/): a machine asks "would you vote for me?" before it raises the term, and the others say no while they hear from a leader. And "all three are green" has to mean that each machine reaches each other one in both directions. A machine that runs and answers the dashboard has shown neither.

**Where do the leader's signs of life come from?** The leader's disk hangs. No entry is finished any more, and every client waits. The followers do nothing, because the signs of life keep arriving on time: they are sent by a part of the program that never touches the disk.

It is the mistake of the [lease that a small thread renews](/distributed-systems/consensus/locks-and-leases/#who-renews-the-lease-and-does-that-one-know-whether-the-work-goes-on), one level down. The followers can't see it, so the leader has to judge itself: it measures its own writes, and when one takes longer than a few seconds, it steps down and stops sending signs of life. Then the two others elect one of themselves.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A cluster of three changes its leader several times an hour since it was moved to cheaper machines. Somebody set the heartbeat from 100 ms to 20 ms. Nothing changed.</summary>

*What can keep a living leader from sending?* The cheaper machines have slower disks, or share them. A leader that waits for its disk sends no heartbeat, however short the interval is. Measure the longest disk write on the leader. If it is near the followers' patience, there is the cause. Give the cluster fast disks of its own. Longer patience hides it, and every write still waits for that same disk.

</details>

<details class="check" markdown="1">
<summary>To stop the false elections, a team sets the election timeout to 10 seconds. The false elections stop. A month later the leader's machine dies, and the shop takes no orders for 12 seconds. The promise to the business was 2.</summary>

Patience has a price, and Step 3 named it: a leader that really dies is missed for that long. The team removed the sign and kept the cause, and paid with the one number that the business cares about. Work backward from the promise: 2 seconds for noticing and electing leave a patience of about one second. Then the leader must never stand still for a second, and that is a demand on the disk and the machine which can be measured and bought.

</details>

<details class="check" markdown="1">
<summary>Two machines of a cluster stand in the main data center and the third in another country, "for safety". Twice a year, after maintenance, the whole application is slow for days, and then fast again after the next maintenance.</summary>

*Which machines can win?* All three, and maintenance restarts the leader, so there is an election. When the far machine wins it, every write goes abroad and back. The next maintenance brings another election, and one of the near machines wins again. Show who leads, and hand the lead back after every maintenance. Better, tell the far machine that it shall not lead. It still protects the data, and that is what it is there for.

</details>

## Where it shows up

- **etcd**, the store behind every Kubernetes cluster, is a Raft implementation.
- **HashiCorp Consul**, **Nomad** and **Vault** share one Raft library.
- **Apache Kafka** replaced ZooKeeper with KRaft, a Raft-based controller quorum. From version 4.0 in 2025 it is the only mode.
- **CockroachDB**, **TiKV** and **YugabyteDB** run thousands of Raft groups, one per range of data.
- **RabbitMQ** quorum queues, **ScyllaDB**'s cluster metadata and **Redpanda** all use Raft.

## The paper

Section 5.2 is leader election. The rest of section 5 is the next page.

{% include paper.html id="ongaro-2014" %}

The site [raft.github.io](https://raft.github.io/) has an interactive visualization by the authors and a list of implementations in dozens of languages.

## Limits

- **Timeouts need tuning.** Too short, and a slow disk or a busy network triggers pointless elections. You notice it by a term number that keeps climbing. Too long, and a real failure takes a long time to notice. The paper's guidance: the timeout should be about ten times the time a message takes to reach the others and be answered. That rule is for the votes, which have to come back before the candidate's patience is over. For the heartbeats, the rule of Step 3 counts: longer than the longest gap between two arrivals.
- **A returning server can disrupt a healthy cluster.** A server that was cut off keeps starting elections and raising its term. When it reconnects, its high term forces the working leader to step down. The **pre-vote** extension fixes this and is covered under [Raft in production](/distributed-systems/consensus/raft-in-production/).
- **No leader, no progress.** During an election, typically a few hundred milliseconds, the cluster accepts no writes.
- **Leadership is not enough.** Electing a leader says nothing yet about whose log is right. That is the [next page](/distributed-systems/consensus/raft-log-replication/).

## Check yourself

<details class="check">
<summary>A leader in term 4 is cut off from the cluster. The others elect a leader for term 5. The link is restored. What happens to the old leader, step by step?</summary>
<p>It sends a heartbeat with term 4. The receivers have term 5 and reject it, replying with their term. The old leader sees a higher term, updates to 5 and becomes a follower. It then accepts heartbeats from the term-5 leader.</p>
</details>

<details class="check">
<summary>Why must a server write its vote to disk before answering?</summary>
<p>If it voted, crashed, restarted with no memory of the vote and voted again in the same term for someone else, two candidates could each collect a majority. That would mean two leaders in one term.</p>
</details>

<details class="check">
<summary>In a five-server cluster, two candidates each receive two votes (counting their own) and the fifth server is down. What happens next?</summary>
<p>Neither has the three votes needed. Both wait out a new random election timeout. Whichever times out first starts a new term and asks for votes again. With different timeouts, one will usually win cleanly.</p>
</details>

<details class="check">
<summary>A server is cut off alone for a minute. Its election timeout is about 200 ms. Roughly what is its term when the link comes back, and has it ever been leader?</summary>
<p>It times out and starts a new election about five times a second, so its term has risen by roughly 300. It has never been leader: each time it had one vote, its own. When it reconnects, that high term will force the real leader to step down, which is the disruption that pre-vote, on a later page, exists to prevent.</p>
</details>

<details class="check">
<summary>The leader sends a heartbeat every 10 ms. Someone sets the election timeout to 15 ms to make failover fast. What goes wrong?</summary>
<p>A heartbeat that arrives 6 ms late leaves a gap of 16 ms, and that looks like a dead leader. Followers start elections against a healthy leader, terms climb, and the cluster spends its time electing instead of working. What counts is the gap between two arrivals (Step 3), and not how long the journey takes. So the timeout must be several times the interval between heartbeats, and longer than the longest gap that you have measured. The paper suggests 150 to 300 ms.</p>
</details>

<details class="check">
<summary>Six servers, split three and three by a partition. Can either side elect a leader? What does that say about even cluster sizes?</summary>
<p>No. A majority of six is four, and each side has three. A five-server cluster split three and two would still have a working side. The sixth server raised the majority without raising the number of failures survived, so it bought nothing.</p>
</details>
