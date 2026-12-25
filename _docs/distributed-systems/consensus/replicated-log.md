---
title: From One Value to a Replicated Log
description: Turn single-value consensus into a fault-tolerant database by agreeing on a sequence of commands. State machine replication, Multi-Paxos with a stable leader, and what the papers leave for engineers to work out.
kind: concept
level: Advanced
time: 50 min
prereqs:
  - /distributed-systems/consensus/paxos/
next:
  - /distributed-systems/consensus/raft-leader-election/
  - /distributed-systems/consensus/locks-and-leases/
papers:
  - schneider-1990
  - chandra-2007
  - liskov-2012
---

## The problem

On Monday morning, a database and its copy do not agree about a customer's balance. The log files show that both got exactly the same 40,000 changes over the weekend. No change was lost, and none was invented. How can they differ?

Two of the changes had arrived in a different order. "Set the balance to 100" and "add 20" make 120, or 100. It depends on which one comes first.

So for a database it is not enough to agree on a value. [Paxos](/distributed-systems/consensus/paxos/) gets a group of machines to agree on one value, once. You need agreement on a whole sequence that never ends: this command first, that one second, and so on, with every replica seeing the same sequence.

## Building the idea

### Step 1: State machine replication

Think of your service as a **state machine**: it holds some state and changes it only in response to commands. If the machine is **deterministic**, the same commands in the same order always give the same state.

So put the commands in a **log**, a numbered list. Give every replica the same log. Each replica feeds the log, in order, into its own copy of the state machine. All copies stay identical.

```text
log:    1: set x 1    2: add x 5    3: set y 2

replica A: applies 1, 2, 3   ->  x = 6, y = 2
replica B: applies 1, 2, 3   ->  x = 6, y = 2
replica C: applies 1, 2      ->  x = 6          (behind, but never different)
```

The replication problem has become: **agree on what goes in each slot of the log.**

### Step 2: One consensus instance per slot

Run a separate Paxos for slot 1, another for slot 2, and so on. Each instance decides one command. This works and is slow: every command costs two round trips (prepare, then accept), and proposers can still duel.

### Step 3: Keep a stable leader

Look at phase 1 again. Its job is to establish "my ballot outranks everything before it, and here is what was already accepted". Nothing in it depends on the value being proposed.

So a proposer can run phase 1 **once, for all future slots at the same time**. After that it is the leader. For each new command it only runs phase 2: send accept, wait for a majority. **One round trip per command.** This optimization is called **Multi-Paxos**.

And the leader does not have to wait for slot 3 before it sends slot 4. It can have many slots on the way at once. That makes it fast, and it means that slot 4 may arrive somewhere while slot 3 gets lost.

The ballot number now identifies a period of leadership. Raft calls the same thing a **term**. Viewstamped Replication calls it a **view**.

### Step 4: Changing leaders

When the leader fails, another node picks a higher ballot and runs phase 1. The promises tell it about any slots where the old leader got a command accepted but did not finish. It re-proposes those, as Paxos requires, and fills any holes with a do-nothing command. Then it carries on.

```text
slot:               1        2        3        4
old leader left:    set x    add x    (none)   set y, on one acceptor
new leader makes:   set x    add x    no-op    set y
```

Slot 4 might have been chosen, for all the new leader can tell, so it must be finished with the same command. For slot 3, nobody in the majority that answered has accepted anything. So nothing can have been chosen there, because a chosen command would sit on a majority too, and the two would share a machine. But the slot cannot be left empty: a replica applies the log strictly in order and would stop at the gap for ever. A command that does nothing fills it safely.

### Step 5: Clients retry, so deduplicate

A client sends a command, the leader crashes, the client times out and resends to the new leader. The command may now be in the log twice.

This is the [retry problem](/distributed-systems/foundations/retries-and-idempotency/) again, with the same cure. Each client numbers its commands. The state machine remembers the last number it applied for each client and skips repeats. Because that memory is part of the replicated state, every replica skips the same ones.

This works only if the client does its part: it sends command 6 after it has heard the answer to command 5. If number 6 gets into the log first, the state machine takes 5 for an old repeat and drops it, and nobody is told.

### Step 6: What the papers left out

A production system needs more than the algorithm:

- **Log compaction.** The log grows forever. Take a snapshot of the state and discard the log before it.
- **Membership changes.** Replace a dead machine without ever having two majorities that do not overlap.
- **Reads.** Serving a read without writing it to the log requires proof that you are still the leader.
- **Disk faults.** A corrupted log entry must be detected and repaired from another replica.

Google's team wrote about building Chubby on Paxos: "There are significant gaps between the description of the Paxos algorithm and the needs of a real-world system." Closing those gaps with a design people could follow was the motivation for [Raft](/distributed-systems/consensus/raft-leader-election/). All four of them are explained on the page [Raft in Production](/distributed-systems/consensus/raft-in-production/). Three are built there, and the disk faults in an exercise of [Raft: Replicating the Log Safely](/distributed-systems/consensus/raft-log-replication/).

## What people get wrong

- **"Replicas agree on the state."** They agree on the *log*. The state is whatever falls out of applying it, which is why every command must be deterministic.
- **"A replica that is behind is inconsistent."** Behind is fine. It holds a prefix of the same log. What must never happen is two replicas with different commands in the same slot.
- **"Multi-Paxos is a different algorithm from Paxos."** It is Paxos with phase 1 done once for all future slots. Every safety argument is unchanged.
- **"The leader decides the order, so the leader is what makes it correct."** The leader makes it fast. If two nodes both believe they lead, ballots and majorities still allow only one command per slot.
- **"Once the algorithm is implemented, the system is done."** Compaction, membership change, reads and disk faults are each as hard as the algorithm, and the papers leave them to you.
- **"Consensus prevents duplicate commands."** It guarantees one command per slot. A retried command can legitimately occupy two slots. Only the state machine can recognise the repeat.

## Try it yourself

{% include viz.html type="replicated-log" %}

Three replicas, each with a log of slots and a small key-value state underneath.

1. Send a few commands. Watch each one fill a slot on a majority, become committed, and then be applied to each state machine.
2. Pause one replica and keep sending commands. Its state falls behind and stays correct. Resume it and watch it catch up.
3. Press **Duplicate last command** to simulate a client retry. With deduplication on, the second copy is skipped by every replica.
4. Turn on **Non-deterministic command** (it uses each replica's local clock). Watch the replicas diverge.

## Build it by hand

You will build both halves of a replicated database. First the state machine: a replica that turns a log of commands into a key-value store. Then the part that gets every replica the same log: the acceptor from the previous page, with one decision for each slot.

### Build 1: Commands and log entries

A **state machine** is anything whose next state depends only on its current state and the next input. Ours is a dictionary, and its inputs are small commands. Each log entry also records which client sent the command and that client's own running number for it.

```python
Command = tuple[str, str, int]  # (operation, key, number)
Entry = tuple[str, int, Command]  # (client id, client's sequence number, command)
```

The client id and sequence number look like bookkeeping. Build 3 shows why the design fails without them.

### Build 2: A replica

A replica holds the state, a count of how many log entries it has applied, and for each client the sequence number of the last command applied.

```python
class Replica:
    def __init__(self) -> None:
        self.state: dict[str, int] = {}
        self.applied = 0  # how many log entries have been applied
        self.last_seq: dict[str, int] = {}  # per client: last command applied
```

`applied` is a bookmark into the log. It is what lets a slow or restarted replica continue from where it stopped. A restarted one may do that only if its state and its bookmark were saved together. What happens otherwise is [further down](#were-the-state-and-the-bookmark-saved-in-one-step).

### Build 3: Apply the log, in order, once

```python
    def catch_up(self, log: list[Entry], upto: int | None = None) -> None:
        for client, seq, (op, key, n) in log[self.applied : upto]:
            if seq > self.last_seq.get(client, 0):  # skip a client's retries
                if op == "set":
                    self.state[key] = n
                elif op == "add":
                    self.state[key] = self.state.get(key, 0) + n
                self.last_seq[client] = seq
            self.applied += 1
```

`log[self.applied : upto]` is the part of the log this replica has not applied yet. Each entry is applied and the bookmark moves forward by one, so no entry is ever applied twice by the same replica.

The `if seq > ...` line handles a different kind of repeat. A client that times out sends its command again, and both copies can end up in the log as separate entries. Every replica sees both. Each skips the second, because that client's sequence number has not gone up. Without this check, bob's `add 5` would run twice everywhere: all replicas would agree, and all would be wrong.

Notice what is *not* here: no clock, no random numbers, no reading of anything outside `state` and the entry. That is the determinism requirement. Any outside input would let two replicas compute different states from the same log.

### Build 4: Three replicas, one log

```python
log: list[Entry] = [
    ("alice", 1, ("set", "x", 1)),
    ("bob", 1, ("add", "x", 5)),
    ("bob", 1, ("add", "x", 5)),  # bob timed out and sent it again
    ("alice", 2, ("set", "y", 2)),
]
a, b, c = Replica(), Replica(), Replica()
a.catch_up(log)
b.catch_up(log, upto=2)  # b is slow
print("a:", a.state, " b (behind):", b.state)
b.catch_up(log)
c.catch_up(log)  # c joins late and replays everything
print("a:", a.state, " b:", b.state, " c:", c.state)
```

Replica `b` stops after two entries and has an older but valid state. When it resumes, it reaches the same state as `a`. Replica `c` starts from nothing and replays the whole log. All three end identical.

### Build 5: Why order is everything

```python
wrong = Replica()
wrong.catch_up([log[1], log[0], log[3]])  # same commands, different order
print("same commands in another order:", wrong.state)
```

The same commands in a different order give a different state: `set x 1` after `add x 5` wipes the addition out. Agreement on the *set* of commands is not enough. Replicas must agree on the sequence, which is exactly what a log is.

### Build 6: One decision for each slot

So far the log fell from the sky. Now the acceptor from the Paxos page, with two small changes. It keeps one accepted command *for each slot*. And its promise counts for all slots at once.

```python
class Acceptor:
    """The acceptor of the Paxos page, with one accepted command for each slot."""

    def __init__(self) -> None:
        self.promised = 0
        self.accepted: dict[int, tuple[int, str]] = {}  # slot -> (ballot, command)

    def prepare(self, ballot: int) -> dict[int, tuple[int, str]] | None:
        if ballot <= self.promised:
            return None
        self.promised = ballot  # one promise for all slots at once
        return dict(self.accepted)

    def accept(self, ballot: int, slot: int, command: str) -> bool:
        if ballot < self.promised:
            return False
        self.promised = ballot
        self.accepted[slot] = (ballot, command)
        return True
```

A new leader asks a majority once. For every slot it takes the vote with the highest ballot, as Paxos demands. Where it hears nothing, and later slots are in use, it puts a `no-op`, a command that does nothing.

```python
def take_over(ballot: int, majority: list[Acceptor]) -> dict[int, str] | None:
    """A new leader finds out what it has to finish, slot by slot."""
    found: dict[int, tuple[int, str]] = {}
    for acceptor in majority:
        votes = acceptor.prepare(ballot)
        if votes is None:
            return None  # refused: take a higher number, and begin again
        for slot, vote in votes.items():
            found[slot] = max(vote, found.get(slot, vote))  # the highest ballot counts
    last = max(found, default=0)
    return {slot: found[slot][1] if slot in found else "no-op" for slot in range(1, last + 1)}
```

If one of them refuses, there is no majority behind this ballot, and the new leader may not go on. An answer "no" is not the same as "I have accepted nothing". Whoever mixes them up can decide a slot twice.

Now the story from Step 4. The leader with ballot 1 has slot 3 lost on the way and dies while slot 4 is on a single acceptor.

```python
n1, n2, n3 = Acceptor(), Acceptor(), Acceptor()
take_over(1, [n1, n2, n3])  # n1's machine leads with ballot 1
for slot, command, reached in (
    (1, "set x", [n1, n2]),
    (2, "add x", [n1, n2, n3]),
    (4, "set y", [n2]),  # slot 3 got lost, and then the leader died
):
    for acceptor in reached:
        acceptor.accept(1, slot, command)
print("the new leader must finish:", take_over(2, [n2, n3]))
print("the old one still tries slot 5:", n2.accept(1, 5, "set z"), n3.accept(1, 5, "set z"))
```

Out of one question come four answers. Slots 1 and 2 were decided, slot 4 perhaps, and slot 3 certainly not. The new leader does not have to know which is which. It sends `accept(2, …)` for all four, and then the log has no gaps. In the last line the old leader wakes up and is turned away by both, because the promise counts for slot 5 as well.

### Check it

- `a`, `b` and `c` must be equal at the end, with `x` at 6 and not 11.
- Calling `catch_up(log)` twice in a row must change nothing.
- Break it on purpose: add an operation `("stamp", key, 0)` that stores `time.time()`. Run two replicas and compare. Then fix it the way real systems do: the leader reads the clock once and puts the value into the command, so the log carries the time.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **A snapshot.** Save the state after two entries and throw these two entries away. Let a new replica start from the snapshot plus the rest of the log. Then leave `last_seq` out of the snapshot. (x is 6 with it, and 11 without it)
2. **The leader's side.** Give every replica a log of its own. `submit(entry)` appends to the leader's log and calls `replicate()`. That one copies what is missing to all replicas that are up, and lets them apply what a majority holds. That position is the **commit index**. If there is no majority, both return `False`. (Submit two entries with one of three down: ok, commit 2. A third one with two down: not ok, still 2. Both are back, and you call `replicate()` once more: 3)
3. **The same answer again.** A client wants to hear the result of its command. Bob adds 5 and hears nothing, Alice adds 10, and Bob sends his command again. What must he hear? (5, although x is 15 by now)
4. **A client that does not wait.** Bob sends number 1, "add 7", and number 2, "add 5", at once, and 2 gets into the log first. What does our replica do? Repair it. (It drops the 7, and x is 5. It should be 12)

<details class="check" markdown="1">
<summary>Solution 1: a snapshot, and the front of the log is gone</summary>

```python
# Goes below the program from "In code".
import copy


class SnapReplica(Replica):
    """`applied` counts from the beginning. The log may begin later."""

    def snapshot(self) -> "SnapReplica":
        return copy.deepcopy(self)  # state, applied and last_seq together

    def catch_up_from(self, first: int, rest: list[Entry]) -> None:
        """`first` is the number of the first entry that is left."""
        if self.applied + 1 < first:
            raise LookupError("I need older entries. Send me a snapshot")
        for entry in rest[self.applied + 1 - first :]:
            position, self.applied = self.applied, 0
            self.catch_up([entry])
            self.applied = position + 1


if __name__ == "__main__":
    log: list[Entry] = [
        ("alice", 1, ("set", "x", 1)),
        ("bob", 1, ("add", "x", 5)),
        ("bob", 1, ("add", "x", 5)),
        ("alice", 2, ("set", "y", 2)),
    ]
    old = SnapReplica()
    old.catch_up(log, upto=2)
    saved, rest = old.snapshot(), log[2:]  # entries 1 and 2 are thrown away
    new = saved.snapshot()
    new.catch_up_from(3, rest)
    print("with last_seq:   ", new.state)
    new = saved.snapshot()
    new.last_seq.clear()
    new.catch_up_from(3, rest)
    print("without last_seq:", new.state)
    try:
        SnapReplica().catch_up_from(3, rest)
    except LookupError as problem:
        print("an empty replica:", problem)
```

```text
with last_seq:    {'x': 6, 'y': 2}
without last_seq: {'x': 11, 'y': 2}
an empty replica: I need older entries. Send me a snapshot
```

Bob's first `add` is inside the snapshot, and his repeat comes after it. Without `last_seq` the new replica cannot know that it is a repeat, and `x` becomes 11 there and nowhere else. The memory of what has been done is part of the state, just like the data.

And once the front of the log is cut off, position 3 is the first element of the list. If you forget that, `log[self.applied:]` skips entries without a word.

</details>

<details class="check" markdown="1">
<summary>Solution 2: the leader's side</summary>

```python
# Goes below the program from "In code".
class Node(Replica):
    def __init__(self) -> None:
        super().__init__()
        self.log: list[Entry] = []
        self.up = True


class Leader:
    def __init__(self, nodes: list[Node]) -> None:
        self.nodes, self.log, self.commit = nodes, nodes[0].log, 0

    def submit(self, entry: Entry) -> bool:
        self.log.append(entry)
        return self.replicate()

    def replicate(self) -> bool:
        """Copy, count, and let everybody apply what a majority has."""
        for node in self.nodes:
            if node.up:
                node.log.extend(self.log[len(node.log) :])
        lengths = sorted((len(node.log) for node in self.nodes), reverse=True)
        self.commit = max(self.commit, lengths[len(self.nodes) // 2])
        for node in self.nodes:
            if node.up:
                node.catch_up(node.log, upto=self.commit)
        return self.commit == len(self.log)


if __name__ == "__main__":
    nodes = [Node(), Node(), Node()]
    leader = Leader(nodes)

    def show(what: str, ok: bool) -> None:
        x = [node.state.get("x") for node in nodes]
        print(f"{what:14} ok: {ok!s:5} commit {leader.commit}  x: {x}")

    show("all are up", leader.submit(("alice", 1, ("set", "x", 1))))
    nodes[2].up = False
    show("one is down", leader.submit(("bob", 1, ("add", "x", 5))))
    nodes[1].up = False
    show("two are down", leader.submit(("alice", 2, ("set", "y", 2))))
    nodes[1].up = nodes[2].up = True
    show("both are back", leader.replicate())
```

```text
all are up     ok: True  commit 1  x: [1, 1, 1]
one is down    ok: True  commit 2  x: [6, 6, 1]
two are down   ok: False commit 2  x: [6, 6, 1]
both are back  ok: True  commit 3  x: [6, 6, 6]
```

Sort the lengths of the logs from long to short. With three machines, the one in the middle tells you how far a majority has come. That is the whole calculation of the commit index.

With two machines down, the entry is in the leader's log, and the client gets no "ok". It is not lost and not decided. When the others return, it is finished without anybody asking again. So "no" here means "not yet", and the client has to be ready for a late yes.

</details>

<details class="check" markdown="1">
<summary>Solution 3: the same answer again</summary>

```python
# Goes below the program from "In code".
class Answering(Replica):
    def __init__(self) -> None:
        super().__init__()
        self.last_answer: dict[str, int] = {}

    def answer(self, log: list[Entry]) -> int:
        """Apply the next entry and return what the client should hear."""
        client, seq, (_, key, _) = log[self.applied]
        is_new = seq > self.last_seq.get(client, 0)
        self.catch_up(log, self.applied + 1)
        if is_new:
            self.last_answer[client] = self.state[key]
        return self.last_answer[client]


if __name__ == "__main__":
    log: list[Entry] = [
        ("bob", 1, ("add", "x", 5)),
        ("alice", 1, ("add", "x", 10)),
        ("bob", 1, ("add", "x", 5)),  # bob has not heard the answer
    ]
    replica = Answering()
    for entry in log:
        answer = replica.answer(log)
        print(entry[0], "hears", answer, "and x is", replica.state["x"])
```

```text
bob hears 5 and x is 5
alice hears 15 and x is 15
bob hears 5 and x is 15
```

Bob asked "add 5, and tell me the result". The result was 5. When he asks again, 15 would be true today, and it would be the wrong answer to his question. Remember the number *and* the answer. The page about [retries](/distributed-systems/foundations/retries-and-idempotency/) does the same with a key in a table.

</details>

<details class="check" markdown="1">
<summary>Solution 4: a client that does not wait</summary>

```python
# Goes below the program from "In code".
class Remembering(Replica):
    """Keeps all numbers it has seen, and not only the highest."""

    def __init__(self) -> None:
        super().__init__()
        self.seen: set[tuple[str, int]] = set()

    def catch_up(self, log: list[Entry], upto: int | None = None) -> None:
        for client, seq, (op, key, n) in log[self.applied : upto]:
            if (client, seq) not in self.seen:
                start = 0 if op == "set" else self.state.get(key, 0)
                self.state[key] = start + n
                self.seen.add((client, seq))
            self.applied += 1


if __name__ == "__main__":
    log: list[Entry] = [
        ("bob", 2, ("add", "x", 5)),  # sent second, arrived first
        ("bob", 1, ("add", "x", 7)),
        ("bob", 2, ("add", "x", 5)),  # a repeat
    ]
    for replica in (Replica(), Remembering()):
        replica.catch_up(log)
        print(f"{type(replica).__name__:12} {replica.state}")
```

```text
Replica      {'x': 5}
Remembering  {'x': 12}
```

The set grows for ever, so real systems let the client say "I have all answers up to number 40", and forget those. If the order of the two commands matters to Bob, no memory helps. Then he has to wait for the first answer, or send both in one command.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
new leader, once:
    ask a majority: prepare(ballot), for all slots at once
    if one of them refuses: take a higher ballot, and begin again
    for each slot up to the last one that anybody reports:
        command = the report with the highest ballot, or no-op
        send accept(ballot, slot, command) to all

leader, per client command:
    slot = next free slot
    send accept(ballot, slot, command) to all
    when a majority has accepted: the slot is committed

every replica:
    for each committed slot, in order, with no gaps:
        (client, seq, command) = log[slot]
        if seq > last_seq[client]:
            apply command to the state machine
            last_seq[client] = seq
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
Command = tuple[str, str, int]  # (operation, key, number)
Entry = tuple[str, int, Command]  # (client id, client's sequence number, command)


class Replica:
    def __init__(self) -> None:
        self.state: dict[str, int] = {}
        self.applied = 0  # how many log entries have been applied
        self.last_seq: dict[str, int] = {}  # per client: last command applied

    def catch_up(self, log: list[Entry], upto: int | None = None) -> None:
        for client, seq, (op, key, n) in log[self.applied : upto]:
            if seq > self.last_seq.get(client, 0):  # skip a client's retries
                if op == "set":
                    self.state[key] = n
                elif op == "add":
                    self.state[key] = self.state.get(key, 0) + n
                self.last_seq[client] = seq
            self.applied += 1


class Acceptor:
    """The acceptor of the Paxos page, with one accepted command for each slot."""

    def __init__(self) -> None:
        self.promised = 0
        self.accepted: dict[int, tuple[int, str]] = {}  # slot -> (ballot, command)

    def prepare(self, ballot: int) -> dict[int, tuple[int, str]] | None:
        if ballot <= self.promised:
            return None
        self.promised = ballot  # one promise for all slots at once
        return dict(self.accepted)

    def accept(self, ballot: int, slot: int, command: str) -> bool:
        if ballot < self.promised:
            return False
        self.promised = ballot
        self.accepted[slot] = (ballot, command)
        return True


def take_over(ballot: int, majority: list[Acceptor]) -> dict[int, str] | None:
    """A new leader finds out what it has to finish, slot by slot."""
    found: dict[int, tuple[int, str]] = {}
    for acceptor in majority:
        votes = acceptor.prepare(ballot)
        if votes is None:
            return None  # refused: take a higher number, and begin again
        for slot, vote in votes.items():
            found[slot] = max(vote, found.get(slot, vote))  # the highest ballot counts
    last = max(found, default=0)
    return {slot: found[slot][1] if slot in found else "no-op" for slot in range(1, last + 1)}


if __name__ == "__main__":
    log: list[Entry] = [
        ("alice", 1, ("set", "x", 1)),
        ("bob", 1, ("add", "x", 5)),
        ("bob", 1, ("add", "x", 5)),  # bob timed out and sent it again
        ("alice", 2, ("set", "y", 2)),
    ]
    a, b, c = Replica(), Replica(), Replica()
    a.catch_up(log)
    b.catch_up(log, upto=2)  # b is slow
    print("a:", a.state, " b (behind):", b.state)
    b.catch_up(log)
    c.catch_up(log)  # c joins late and replays everything
    print("a:", a.state, " b:", b.state, " c:", c.state)

    wrong = Replica()
    wrong.catch_up([log[1], log[0], log[3]])  # same commands, different order
    print("same commands in another order:", wrong.state)

    n1, n2, n3 = Acceptor(), Acceptor(), Acceptor()
    take_over(1, [n1, n2, n3])  # n1's machine leads with ballot 1
    for slot, command, reached in (
        (1, "set x", [n1, n2]),
        (2, "add x", [n1, n2, n3]),
        (4, "set y", [n2]),  # slot 3 got lost, and then the leader died
    ):
        for acceptor in reached:
            acceptor.accept(1, slot, command)
    print("the new leader must finish:", take_over(2, [n2, n3]))
    print("the old one still tries slot 5:", n2.accept(1, 5, "set z"), n3.accept(1, 5, "set z"))
```

</div>
</div>

Output:

```text
a: {'x': 6, 'y': 2}  b (behind): {'x': 6}
a: {'x': 6, 'y': 2}  b: {'x': 6, 'y': 2}  c: {'x': 6, 'y': 2}
same commands in another order: {'x': 1, 'y': 2}
the new leader must finish: {1: 'set x', 2: 'add x', 3: 'no-op', 4: 'set y'}
the old one still tries slot 5: False False
```

The last two lines are the reason why a crash of the leader does not hurt: the new one finishes what may have been decided, and the old one cannot add anything.

## At work: two copies differ

You will not build a replicated log at work. You will use many: the stream from a database to its copy, a queue that feeds a search index, a file of events from which a report is calculated. And one day two copies that got the same entries will differ. Then remember the rule: **same entries, same order, each one once, nothing from outside.** One of the four is broken.

The third one is the usual suspect. These things look harmless in a command, and each of them gives every copy a different result:

- the clock (`now()`), random numbers, new ids that each copy makes up itself
- "the first ten rows" without saying in which order
- a question to another system, which may answer differently a second later
- the order of the elements in a set, or the sum of decimal numbers in a changing order

The cure is always the same. Whoever writes the entry decides, once, and the *result* goes into the log: not "add a new id", but "add id 7f3a".

How do you find the guilty entry among 40,000? Do not compare the end results. Let both copies apply the log again, take a fingerprint of the state on the way, and look for the first place where the two differ. As with a bisection in Git, you halve the range each time.

```python
# Goes below the program from "In code".
import hashlib
import json
import random


class Copy(Replica):
    """Knows one more command, and that one looks at something outside."""

    def __init__(self, name: str) -> None:
        super().__init__()
        self.name = name

    def catch_up(self, log: list[Entry], upto: int | None = None) -> None:
        for entry in log[self.applied : upto]:
            if entry[2][0] == "draw a winner":
                self.state["winner"] = random.Random(self.name).randint(1, 1000)
                self.applied += 1
            else:
                super().catch_up(log, self.applied + 1)

    def fingerprint(self, log: list[Entry], upto: int) -> str:
        """The state after that many entries, as a short text."""
        fresh = Copy(self.name)
        fresh.catch_up(log, upto)
        text = json.dumps(fresh.state, sort_keys=True)  # same state, same text
        return hashlib.sha256(text.encode()).hexdigest()[:8]


def first_difference(a: Copy, b: Copy, log: list[Entry]) -> int:
    """After which entry do the two part? 0: playing the log again shows none."""
    good, bad = 0, len(log)  # equal after `good` entries, different after `bad`
    if a.fingerprint(log, bad) == b.fingerprint(log, bad):
        return 0  # check the claim about `bad` before you build on it
    while bad - good > 1:
        middle = (good + bad) // 2
        if a.fingerprint(log, middle) == b.fingerprint(log, middle):
            good = middle
        else:
            bad = middle
    return bad


if __name__ == "__main__":
    rng = random.Random(1)
    log: list[Entry] = [
        ("shop", i, (rng.choice(("set", "add")), rng.choice("xyz"), rng.randint(1, 9)))
        for i in range(1, 4001)
    ]
    log[2716] = ("shop", 2717, ("draw a winner", "", 0))
    one, two = Copy("berlin"), Copy("tokyo")
    print("after all entries:", one.fingerprint(log, 4000), two.fingerprint(log, 4000))
    place = first_difference(one, two, log)
    print("they part at entry", place, log[place - 1])
```

```text
after all entries: b92905ca bbce8221
they part at entry 2717 ('shop', 2717, ('draw a winner', '', 0))
```

One comparison at the end, and twelve more to find the place among 4,000 entries. (A later entry can cover up a difference again. Even then this finds a place where the two part, and that is what you want to look at.) And what if the live copies differ, but playing the log again gives the same state on both? Then the cause isn't in the log. Somebody changed a copy by hand, or an entry asked another system and got another answer that day. Or a copy applied an entry twice after a crash, or two copies ran different versions of the program. Both are [pitfalls below](#pitfalls-at-work). The search says 0 then, and doesn't name an innocent entry. Only fingerprints that were written down at the time can tell you when it happened. Systems that take this seriously do it before anybody complains: every copy writes its fingerprint down at certain positions, and a small job compares them each night.

**And how do they become equal again?** Repairing the program is not enough, because the difference is already in the state. Decide which copy is right, or repair one by hand. Then make a snapshot of it, throw away the state of the others, let them begin with this snapshot, and let them apply the rest of the log.

## Pitfalls at work

The steps above give the rule for copies that follow a log: same entries, same order, nothing from outside. This section is about copies that kept that rule and differ all the same. Each heading is a question that somebody with experience asks of anything that follows a log, a queue or a stream of changes. Ask it of your own program first. Then read what it finds.

### Were the state and the bookmark saved in one step?

**It shows itself like this.** A search index follows the queue of changes from the shop's database. After a night on which the indexing program crashed, a few products show one sale too many. Playing the queue again into an empty index gives the right numbers.

Build 2 said that `applied` is a bookmark, and that it lets a restarted replica go on where it stopped. That holds only if the bookmark and the state were saved *together*. A program that follows a log keeps two things on its disk, and a crash can fall between the two writes.

```python
# This one stands alone.
def copy_with_one_crash(order: str) -> int:
    """Ten entries "add 1". The copy crashes once, while it saves entry 6."""
    disk = {"total": 0, "applied": 0}  # what survives a crash
    crashed = False
    while disk["applied"] < 10:
        # A start reads the disk.
        total, applied = disk["total"], disk["applied"]
        while applied < 10:
            total, applied = total + 1, applied + 1  # apply the next entry
            crash_now = applied == 6 and not crashed
            if order == "both in one step":
                if not crash_now:
                    disk.update(total=total, applied=applied)
            elif order == "the state, then the bookmark":
                disk["total"] = total
                if not crash_now:
                    disk["applied"] = applied
            else:
                disk["applied"] = applied
                if not crash_now:
                    disk["total"] = total
            if crash_now:
                crashed = True
                break  # the memory is gone. Only the disk is left
    return disk["total"]


if __name__ == "__main__":
    for order in ("the state, then the bookmark",
                  "the bookmark, then the state", "both in one step"):
        total = copy_with_one_crash(order)
        print(f"{order:29} total {total:2}, and 10 is right")
```

```text
the state, then the bookmark  total 11, and 10 is right
the bookmark, then the state  total  9, and 10 is right
both in one step              total 10, and 10 is right
```

With the state saved first, the crash leaves a total that contains entry 6 and a bookmark that says 5. The restart applies entry 6 once more. With the bookmark first, it is the other way around, and entry 6 is skipped for ever. In both cases all three parts of the rule were kept: same entries, same order, nothing from outside. So the rule has a fourth part, **each entry once**, and the search of [At work](#at-work-two-copies-differ) finds nothing, because the log is innocent.

**What to do.** There are three ways, in this order of preference.

- **Save both in one step.** If the state lives in a database, write the bookmark into the same database, in the same transaction as the change. For a file, write state and bookmark into one new file and rename it. [A Complete Raft Server](/distributed-systems/consensus/raft-server/) does this with its snapshot.
- **Make every entry safe to apply twice.** "Set the total to 11" can be repeated. "Add 1" can't. Then save the state first and the bookmark second, and a repeat after a crash does no harm.
- **Let the state remember what it has seen**, such as the number of the last entry applied to each row. That is the table of Step 5 once more.

Never save the bookmark first. A repeat can be made harmless, and an entry that was skipped is gone.

**The question:** "if this program dies between its two writes, does the next start repeat an entry or skip one?"

### Do all copies give an entry the same meaning?

**It shows itself like this.** Two copies of the accounts are built from the same stream of sales. Since the week of the last release they differ by a few cents, and the difference grows slowly.

"Nothing from outside" was about the clock and random numbers. The program that applies the entries is outside the log, too. During a release, one copy runs the new version for some hours or days while another still runs the old one. If the new version computes anything differently, the same entry gives two results.

```python
# This one stands alone.
def with_tax(cents: int, rules: int) -> int:
    if rules == 1:
        return cents * 107 // 100  # the old rule cuts the half cent off
    return (cents * 107 + 50) // 100  # the new one rounds it


def replay(log: list, release_at: int, switch: str) -> int:
    """The sum of all prices with tax, as one copy computes it. The copy
    got the new release when it stood at the entry `release_at`."""
    rules, total = 1, 0
    for place, entry in enumerate(log):
        if entry == "from here on: rules 2":
            if switch == "an entry in the log":
                rules = 2
        else:
            if switch == "the release" and place >= release_at:
                rules = 2
            total += with_tax(entry, rules)
    return total


if __name__ == "__main__":
    log = [1050, 990, 2250, "from here on: rules 2", 1050, 3150, 410]
    for switch in ("the release", "an entry in the log"):
        a = replay(log, release_at=0, switch=switch)  # updated on Tuesday
        b = replay(log, release_at=2, switch=switch)  # updated on Thursday
        same = "the same" if a == b else "DIFFERENT"
        print(f"the rule changes with {switch:20} A {a}, B {b}: {same}")
```

```text
the rule changes with the release          A 9525, B 9524: DIFFERENT
the rule changes with an entry in the log  A 9523, B 9523: the same
```

In the first line, each copy switched to the new rounding when it got the release, at a different place in the log. Entry 2 was computed by the new rule on A and by the old one on B. In the second line, the release brings the new rule and leaves it turned off. An entry *in the log* turns it on. So every copy changes at the same place, whenever it was updated, and a copy that is rebuilt from the start next year changes there too.

**What to do.** A change in what an entry means goes into the log as an entry. Roll out in two steps: first a release that knows the old meaning and the new one, to all copies. Then, when no old program is left, the entry that switches. Keep the old rule in the code for as long as old entries may be played again. And compare fingerprints of the copies all the time, as the end of At work says, and not only after a complaint: then you learn of a difference in the week of the release, and not at the end of the year.

**The question:** "if I rebuilt this copy from the first entry with today's program, would I get today's state?"

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A service reads payment events from a queue and keeps each customer's balance in its own database. It writes the balance, and then tells the queue "done up to here". After a week with several restarts, some balances are too high.</summary>

*Were the state and the bookmark saved in one step?* The state is in the service's database and the bookmark is in the queue, so one step is not possible here. A crash between the two repeats the last event, and "add the amount" counts twice. Take the second or third way: store the number of the last event with the balance, in the same transaction, and skip an event whose number is not higher. The queue's own bookmark then only says where to begin reading, and it may be a little behind.

</details>

<details class="check" markdown="1">
<summary>A report is rebuilt every night from the file of all events since 2019. After a release, the totals for 2021 changed by a small amount, and the accountant asks which number is right.</summary>

*Do all copies give an entry the same meaning?* Here the two copies are last night's report and tonight's. The new release changed how an old kind of event is counted, and the rebuild applied the new rule to 2021. Both numbers follow from the same log, which is why nobody can say which is right. A rule belongs to a time: events before the switch are counted by the old rule for ever. Put the switch into the events, and keep the old code. And keep a fingerprint of each closed year, so that a rebuild that changes the past is noticed on the same night.

</details>

<details class="check" markdown="1">
<summary>A follower of a database is built by playing the leader's log of statements. One statement was "delete the 100 oldest rows of the queue table". Since then the two tables differ.</summary>

This is the rule of the page itself, "nothing from outside", in a form that is easy to miss. "The 100 oldest" depends on what each copy considers oldest when two rows have the same time. The order among equal rows is not part of the entry. The cure is the one from At work: whoever writes the entry decides, and the *result* goes into the log, here the ids of the 100 rows. Databases have this choice built in: they can log the statement, or the rows that it changed.

</details>

## Where it shows up

- **Chubby** and **Spanner** use Multi-Paxos.
- **ZooKeeper** uses Zab, a leader-based log protocol in the same family.
- **TigerBeetle** builds on Viewstamped Replication.
- **etcd**, **Consul**, **CockroachDB** and **Kafka's controller** use Raft, covered next.
- **Blockchains** are replicated logs too, with a different way of choosing who appends. See [Byzantine faults](/distributed-systems/consensus/byzantine-faults/).

## The papers

{% include paper.html id="schneider-1990" %}

{% include paper.html id="chandra-2007" %}

{% include paper.html id="liskov-2012" %}

## Limits

- **The state machine must be deterministic.** Reading the local clock, generating a random number or iterating over an unordered map inside a command makes replicas diverge. The leader must fix such values first and put the results in the log.
- **One leader orders everything.** How much the whole system can do in a second is limited by what one machine can do. Systems scale by running many independent groups, one per [partition](/distributed-systems/scaling/partitioning/) of the data.
- **The log needs pruning.** Snapshots solve it and add their own complexity.
- **A log is only as good as what goes into it.** If a bad command is in it, all replicas execute it faithfully.
- **A slow leader slows everyone.** If the leader's disk or network degrades without failing outright, the whole group suffers until something replaces it.

## Check yourself

<details class="check">
<summary>Why can a stable leader skip phase 1 for each new command?</summary>
<p>Phase 1 establishes that the leader's ballot outranks earlier ones and reveals anything accepted before. Neither depends on the command, so one phase 1 covers every future slot until some other node starts a higher ballot.</p>
</details>

<details class="check">
<summary>A command in the log is "set expires_at to now() + 60 seconds". Why is that a bug, and how do you fix it?</summary>
<p>Each replica would evaluate now() on its own clock at a different moment and store a different value. The fix is for the leader to compute the timestamp once and log "set expires_at to 17:03:20", so every replica applies the same value.</p>
</details>

<details class="check">
<summary>A client's command appears in slots 7 and 9 because of a retry. How do all replicas end up applying it once?</summary>
<p>Each entry carries the client id and the client's sequence number. The state machine records the highest sequence applied per client and skips anything not higher. That record is updated by the log itself, so every replica makes the same decision at slot 9.</p>
</details>
