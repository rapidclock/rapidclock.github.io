---
title: Lamport Clocks and Happens-Before
description: Order events across machines without any clock, using a counter and one rule. Covers the happens-before relation and the 1978 paper that started the field.
kind: concept
level: Intermediate
time: 18 min
prereqs:
  - /distributed-systems/time/physical-clocks/
next:
  - /distributed-systems/time/vector-clocks/
  - /distributed-systems/consensus/the-problem/
papers:
  - lamport-1978
---

## The problem

Alice posts a question in a group chat. Bob answers it. Carol's phone shows Bob's answer above Alice's question, because the two messages took different routes and the answer arrived first.

Sorting by wall-clock time would not fix this reliably, as the [last page](/distributed-systems/time/physical-clocks/) showed. But look at what Carol actually needs. She does not need to know *when* each message was sent. She needs **causes to come before their effects**. An answer can never come before its question.

## Building the idea

### Step 1: Define "before" without a clock

Say that event `a` **happened before** event `b`, written `a → b`, in exactly three cases:

1. Both happened on the same machine, and `a` came first there.
2. `a` is the sending of a message and `b` is the receiving of that message.
3. There is a chain: `a → c` and `c → b`.

That is the whole definition. It captures "information from `a` could have reached `b`".

### Step 2: Some events have no order

If neither `a → b` nor `b → a`, the two events are **concurrent**. Neither could have influenced the other. Alice typing on her phone and Dave typing on his, with no message between them yet, are concurrent, whatever their wristwatches say.

So happens-before is a **partial order**: some pairs are ordered, some are not. Lamport borrowed the picture from special relativity, where two events too far apart for light to connect have no agreed order either.

### Step 3: A counter that respects the order

Give every process a counter, starting at 0. A counter that orders events without reading the time of day is called a **logical clock**, and this one is the **Lamport clock**. It has three rules:

```text
before any event of your own:   counter = counter + 1
when you send a message:        attach your counter
when you receive a message:     counter = max(counter, attached) + 1
```

The receive rule is the trick. If a message arrives stamped 7 and your counter says 3, you jump to 8. You have just learned that at least 7 things happened in the world before this moment.

Run the chat through the rules. Everyone starts at 0.

```text
Alice sends the question          Alice 0 -> 1     question stamped 1
Bob receives it                   Bob   max(0, 1) + 1 = 2
Bob sends the answer              Bob   2 -> 3     answer stamped 3
Carol receives the answer first   Carol max(0, 3) + 1 = 4
Carol receives the question       Carol max(4, 1) + 1 = 5
```

The answer is stamped 3 and the question 1, whatever order they reached Carol in. Bob could not have produced a stamp below 2, because he could not answer before he had received the question, and receiving pushed his counter past it.

### Step 4: What the numbers promise

If `a → b`, then `L(a) < L(b)`. Causes always get smaller numbers than their effects.

The reverse does **not** hold. `L(a) < L(b)` does not mean `a` happened before `b`. They might be concurrent, with numbers that happen to differ. A Lamport timestamp can tell you an order that is consistent with causality. It cannot tell you whether two events were actually related.

### Step 5: From partial order to total order

Sort all events by `(counter, process id)`. Ties on the counter are broken by the id. Now every machine that sorts the same events gets the **same single list**, and that list never puts an effect before its cause.

This is a big deal. If every machine processes the same commands in the same order, they all end in the same state, with no coordinator. Lamport's paper notes this almost in passing. It is the seed of [state machine replication](/distributed-systems/consensus/replicated-log/), which the consensus stage is built on.

## What people get wrong

- **"A Lamport timestamp says when something happened."** It says nothing about when. It is a count of events known to have come before. Two machines that have never exchanged a message have counters with no relation at all.
- **"Smaller stamp, so it happened first."** Only the other direction is guaranteed: a cause has a smaller stamp than its effect. Two unrelated events also get different numbers, and those numbers mean nothing.
- **"Concurrent means at the same time."** It means neither could have known about the other. Two events an hour apart are concurrent if no message connects them.
- **"The total order is the true order."** It is *an* order that never contradicts causality, with the ties and the unrelated pairs settled arbitrarily. Its value is that everyone settles them the same way.
- **"The counter measures how busy a process is."** After one receive from a busy peer, an idle process's counter jumps to match. The number reflects what it has heard about, not what it has done.
- **"With a total order, replicas can apply operations as they arrive."** A replica must also know that nothing with a smaller stamp is still on its way. Getting that knowledge is where the hard part of replication lives, and it is what the consensus stage is about.

## Try it yourself

{% include viz.html type="spacetime" mode="lamport" %}

Three processes drawn as horizontal lines, with time running left to right and messages as diagonal arrows.

1. Step through the default scenario and predict each counter before it appears.
2. Find the receive where the counter jumps by more than one. Why?
3. Click two events. The panel says whether one happened before the other or they are concurrent, and shows their Lamport numbers. Find a concurrent pair whose numbers differ.
4. Switch on **Total order** to see the events numbered in `(counter, id)` order.

## Build it by hand

You will build a process that carries a Lamport clock, send messages between three of them, and use the stamps to put a jumbled conversation back in order. The clock itself is three lines. Type them anyway: the `max` is easy to get wrong.

### Build 1: A process with a counter

Each process needs a name, a counter that starts at zero, and somewhere to keep what it receives.

```python
class Process:
    def __init__(self, name: str) -> None:
        self.name = name
        self.clock = 0
        self.inbox: list[tuple[int, str, str]] = []  # (stamp, sender, text)
```

The counter is the entire clock. It has no connection to the time of day.

### Build 2: Sending

Sending is an event, so it advances the counter. The new value travels with the message. That stamp is how one process's sense of order reaches another.

```python
    def send(self, text: str) -> tuple[int, str, str]:
        self.clock += 1
        print(f"{self.name:5} clock {self.clock}: sends {text!r}")
        return (self.clock, self.name, text)  # the stamp travels with the message
```

A message is a tuple with the stamp first. That ordering of fields is deliberate, and Build 4 uses it.

### Build 3: Receiving

This is the line that makes it a Lamport clock. On receipt, jump to whichever is larger, your own counter or the stamp on the message, and then add one for the receive event itself.

```python
    def receive(self, message: tuple[int, str, str]) -> None:
        stamp, sender, text = message
        self.clock = max(self.clock, stamp) + 1
        self.inbox.append(message)
        print(f"{self.name:5} clock {self.clock}: receives {text!r} (stamped {stamp})")
```

`max(self.clock, stamp) + 1` guarantees that the receive gets a larger number than the send that caused it, however far behind the receiver was. Without the `max`, a slow process would hand out small numbers to events that happened after large ones.

### Build 4: Use the stamps

Deliver a question and its answer to Carol in the wrong order, then sort her inbox.

```python
alice, bob, carol = Process("Alice"), Process("Bob"), Process("Carol")

question = alice.send("Where is the meeting?")
bob.receive(question)
answer = bob.send("Room 4")

carol.receive(answer)  # the answer overtakes the question on the way to Carol
carol.receive(question)
alice.receive(answer)

print("Carol's screen, in arrival order:")
for stamp, sender, text in carol.inbox:
    print(f"  {sender}: {text}")
print("Carol's screen, sorted by (stamp, sender):")
for stamp, sender, text in sorted(carol.inbox):
    print(f"  {sender}: {text}")
```

`sorted` on tuples compares the first field, then the second on a tie. So sorting orders by stamp and breaks ties by sender name. That pair, `(stamp, sender)`, is the total order from Step 5: every process that sorts this way arrives at the same sequence.

### Check it

- Bob's answer must carry a larger stamp than Alice's question, because Bob received the question first.
- Carol's sorted view must show the question before the answer.
- Break it on purpose: change `receive` to `self.clock += 1`, without the `max`. Have a process that has done nothing receive a message stamped 9. Its next send is stamped 2, smaller than a message it has already seen. Cause now has a larger number than effect.

### Take it further

1. Add a `local_event` method and record every event with its stamp. For each pair, work out by hand whether one happened before the other, then check that happened-before always means a smaller stamp, and find a pair where a smaller stamp does *not* mean happened-before.
2. Build Lamport's [mutual exclusion](/distributed-systems/concurrency/locks-and-deadlock/) algorithm from his paper, which lets one process at a time hold a lock with no central server: processes broadcast timestamped requests for a lock, and the lowest `(stamp, name)` goes first once everyone has acknowledged.
3. Run three processes as real threads passing messages through `queue.Queue`, with random sleeps. The stamps must still order every send before its receive.

## In code

Alice sends a question to Bob and Carol. Bob replies to both. Carol's network delivers the reply first.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
on local event:
    clock = clock + 1

on send(message):
    clock = clock + 1
    send (message, clock)

on receive(message, stamp):
    clock = max(clock, stamp) + 1
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Process:
    def __init__(self, name: str) -> None:
        self.name = name
        self.clock = 0
        self.inbox: list[tuple[int, str, str]] = []  # (stamp, sender, text)

    def send(self, text: str) -> tuple[int, str, str]:
        self.clock += 1
        print(f"{self.name:5} clock {self.clock}: sends {text!r}")
        return (self.clock, self.name, text)  # the stamp travels with the message

    def receive(self, message: tuple[int, str, str]) -> None:
        stamp, sender, text = message
        self.clock = max(self.clock, stamp) + 1
        self.inbox.append(message)
        print(f"{self.name:5} clock {self.clock}: receives {text!r} (stamped {stamp})")


if __name__ == "__main__":
    alice, bob, carol = Process("Alice"), Process("Bob"), Process("Carol")

    question = alice.send("Where is the meeting?")
    bob.receive(question)
    answer = bob.send("Room 4")

    carol.receive(answer)  # the answer overtakes the question on the way to Carol
    carol.receive(question)
    alice.receive(answer)

    print("Carol's screen, in arrival order:")
    for stamp, sender, text in carol.inbox:
        print(f"  {sender}: {text}")
    print("Carol's screen, sorted by (stamp, sender):")
    for stamp, sender, text in sorted(carol.inbox):
        print(f"  {sender}: {text}")
```

</div>
</div>

Output:

```text
Alice clock 1: sends 'Where is the meeting?'
Bob   clock 2: receives 'Where is the meeting?' (stamped 1)
Bob   clock 3: sends 'Room 4'
Carol clock 4: receives 'Room 4' (stamped 3)
Carol clock 5: receives 'Where is the meeting?' (stamped 1)
Alice clock 4: receives 'Room 4' (stamped 3)
Carol's screen, in arrival order:
  Bob: Room 4
  Alice: Where is the meeting?
Carol's screen, sorted by (stamp, sender):
  Alice: Where is the meeting?
  Bob: Room 4
```

Bob's answer is stamped 3 and Alice's question is stamped 1. The answer had to get a larger number, because Bob received the question before writing it.

## Where it shows up

- **Terms and ballots.** The term number in [Raft](/distributed-systems/consensus/raft-leader-election/) and the ballot number in [Paxos](/distributed-systems/consensus/paxos/) are Lamport-style counters: carried on every message, and a node that sees a higher one adopts it.
- **CRDT libraries.** Automerge and Yjs identify every edit by `(counter, replica id)`, the same pair used for the total order above.
- **Database version numbers.** A monotonically increasing revision, such as etcd's, is a logical clock for one system.
- **Hybrid clocks.** CockroachDB and MongoDB combine a Lamport-style counter with physical time. See [hybrid clocks](/distributed-systems/time/hybrid-clocks/).

## The paper

{% include paper.html id="lamport-1978" %}

## Limits

- **Smaller number does not mean earlier.** You cannot look at two Lamport timestamps and conclude one event caused, or even preceded, the other. To detect concurrency you need [vector clocks](/distributed-systems/time/vector-clocks/).
- **The total order is arbitrary for concurrent events.** Breaking ties by process id is consistent, not fair. Process 1 always wins.
- **The numbers mean nothing to people.** "Event 48121" cannot answer "what did the data look like at noon?".
- **Counters must survive restarts.** A process that reboots and starts again from 0 will reuse timestamps. Persist the counter, or make the id include a restart count.

## Check yourself

<details class="check">
<summary>Process P has clock 4 and receives a message stamped 9. What is its clock after the receive, and what has P learned?</summary>
<p>max(4, 9) + 1 = 10. P has learned that the sender had already seen at least 9 events, so anything P does from now on must be numbered after them.</p>
</details>

<details class="check">
<summary>Event a has Lamport time 3 and event b has Lamport time 8, on different machines. Can you conclude that a happened before b?</summary>
<p>No. If a → b then L(a) < L(b), but not the other way round. The two could be concurrent, with no chain of messages linking them. All you know is that b did not happen before a.</p>
</details>

<details class="check">
<summary>Why does sorting by (counter, process id) give every machine the same list?</summary>
<p>The pair is unique for every event, because one process never reuses a counter value and ids differ between processes. A unique sort key has exactly one sorted order, so every machine sorting the same set of events gets the same result.</p>
</details>

<details class="check">
<summary>Three processes start at 0. A sends m1 to B. B then sends m2 to C. Separately, C does two local events before m2 arrives. What is every stamp, and which pairs of events are concurrent?</summary>
<p>A's send is 1. B's receive is max(0, 1) + 1 = 2 and its send of m2 is 3. C's local events are 1 and 2, and its receive of m2 is max(2, 3) + 1 = 4. C's two local events are concurrent with everything at A and B before the receive: no message reached C until then. Note that C's event 1 and A's send both carry the number 1, which is why ties need the process id.</p>
</details>

<details class="check">
<summary>A process sorts the messages it holds by (stamp, sender) and applies the first one. A minute later a message with a smaller stamp arrives. What went wrong, and what would it have needed to know?</summary>
<p>The total order is only useful over a complete set of events. The process acted before it knew that no smaller stamp was outstanding. It needed to have heard from every other process with a stamp at least as large as the one it applied, which is what Lamport's mutual exclusion algorithm requires, and why that algorithm stops if any process fails.</p>
</details>
