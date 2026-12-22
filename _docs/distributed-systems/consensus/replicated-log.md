---
title: From One Value to a Replicated Log
description: Turn single-value consensus into a fault-tolerant database by agreeing on a sequence of commands. State machine replication, Multi-Paxos with a stable leader, and what the papers leave for engineers to work out.
kind: concept
level: Advanced
time: 19 min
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

[Paxos](/distributed-systems/consensus/paxos/) gets a group of machines to agree on one value, once. A database processes millions of commands. You need agreement on an unbounded, ordered sequence: this command first, that one second, and so on, with every replica seeing the same sequence.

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

The ballot number now identifies a period of leadership. Raft calls the same thing a **term**. Viewstamped Replication calls it a **view**.

### Step 4: Changing leaders

When the leader fails, another node picks a higher ballot and runs phase 1. The promises tell it about any slots where the old leader got a command accepted but did not finish. It re-proposes those, as Paxos requires, and fills any holes with a do-nothing command. Then it carries on.

```text
slot:               1        2        3        4
old leader left:    set x    add x    (none)   set y, on one acceptor
new leader makes:   set x    add x    no-op    set y
```

Slot 4 might have been chosen, for all the new leader can tell, so it must be finished with the same command. Slot 3 was never accepted anywhere, so nothing can have been chosen there, but it cannot be left empty: a replica applies the log strictly in order and would stop at the gap for ever. A command that does nothing fills it safely.

### Step 5: Clients retry, so deduplicate

A client sends a command, the leader crashes, the client times out and resends to the new leader. The command may now be in the log twice.

This is the [retry problem](/distributed-systems/foundations/retries-and-idempotency/) again, with the same cure. Each client numbers its commands. The state machine remembers the last number it applied for each client and skips repeats. Because that memory is part of the replicated state, every replica skips the same ones.

### Step 6: What the papers left out

A production system needs more than the algorithm:

- **Log compaction.** The log grows forever. Take a snapshot of the state and discard the log before it.
- **Membership changes.** Replace a dead machine without ever having two majorities that do not overlap.
- **Reads.** Serving a read without writing it to the log requires proof that you are still the leader.
- **Disk faults.** A corrupted log entry must be detected and repaired from another replica.

Google's team wrote about building Chubby on Paxos: "There are significant gaps between the description of the Paxos algorithm and the needs of a real-world system." Closing those gaps with a design people could follow was the motivation for [Raft](/distributed-systems/consensus/raft-leader-election/).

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

You will build the state machine half of a replicated database: a replica that turns a log of commands into a key-value store. Consensus, from the previous page, is what gets every replica the same log. This is what they do with it.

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

`applied` is a bookmark into the log. It is what lets a slow or restarted replica continue from where it stopped.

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
wrong.catch_up([log[1], log[0], log[3]])  # same commands, different order
print("same commands in another order:", wrong.state)
```

The same commands in a different order give a different state: `set x 1` after `add x 5` wipes the addition out. Agreement on the *set* of commands is not enough. Replicas must agree on the sequence, which is exactly what a log is.

### Check it

- `a`, `b` and `c` must be equal at the end, with `x` at 6 and not 11.
- Calling `catch_up(log)` twice in a row must change nothing.
- Break it on purpose: add an operation `("stamp", key, 0)` that stores `time.time()`. Run two replicas and compare. Then fix it the way real systems do: the leader reads the clock once and puts the value into the command, so the log carries the time.

### Take it further

1. Add snapshots: save `state`, `applied` and `last_seq` together, and let a new replica start from a snapshot plus the log entries after it. Explain why `last_seq` has to be in the snapshot.
2. Add the leader's side: `submit(command)` appends to the leader's log, waits until a majority of replicas hold the entry, and only then lets replicas apply it. That waiting point is the **commit index**.
3. Return results to clients. Store each client's last reply next to `last_seq`, so that a retry gets the original answer back.
4. Replace the single shared `log` list with one log per replica and build the leader's replication loop. You have then started the [Raft log replication page](/distributed-systems/consensus/raft-log-replication/).

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
leader, once per term:
    run phase 1 for all slots; re-propose anything left unfinished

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
```

</div>
</div>

Output:

```text
a: {'x': 6, 'y': 2}  b (behind): {'x': 6}
a: {'x': 6, 'y': 2}  b: {'x': 6, 'y': 2}  c: {'x': 6, 'y': 2}
same commands in another order: {'x': 1, 'y': 2}
```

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
- **One leader orders everything.** Throughput is limited by one machine and one round trip to a majority. Systems scale by running many independent groups, one per [partition](/distributed-systems/scaling/partitioning/) of the data.
- **The log needs pruning.** Snapshots solve it and add their own complexity.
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
