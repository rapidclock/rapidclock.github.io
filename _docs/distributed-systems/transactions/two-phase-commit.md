---
title: Two-Phase Commit
description: How several databases commit or abort one transaction together, why the protocol can get stuck when its coordinator fails, and how consensus removes that weakness.
kind: concept
level: Intermediate
time: 19 min
prereqs:
  - /distributed-systems/transactions/isolation/
  - /distributed-systems/foundations/partial-failure/
next:
  - /distributed-systems/transactions/sagas/
  - /distributed-systems/transactions/distributed-sql/
papers:
  - gray-1978
  - gray-2006
---

## The problem

A bank has split its accounts across several databases, each piece called a shard. Alice's account is on shard 1 and Bob's is on shard 2. A transfer must subtract from one and add to the other. Each shard can run a local [transaction](/distributed-systems/transactions/isolation/), but they are separate machines.

Tell both "commit". Shard 1 commits. Shard 2 discovers a constraint violation, or crashes, and aborts. The money has left Alice and never reached Bob, and shard 1's commit cannot be taken back.

You need **atomic commit** across machines: either every participant commits, or none does.

## Building the idea

### Step 1: Ask before you tell

Add a **coordinator**. The single "commit" message becomes two rounds, which gives the protocol its name: **two-phase commit**, often written 2PC.

**Phase 1, prepare.** The coordinator asks every participant: "can you commit this?". Each participant does all the work short of committing. It checks constraints, takes its locks and writes the changes to disk in a form it can still either commit or undo. Then it votes **yes** or **no**.

A yes vote is a promise: "I will be able to commit this whatever happens next, even if I crash and restart."

**Phase 2, commit or abort.** If every vote is yes, the coordinator decides **commit**. If any vote is no or is missing, it decides **abort**. It writes the decision to its own disk and tells every participant.

```text
coordinator          shard 1         shard 2
    |--- prepare ------->|               |
    |--- prepare ----------------------->|
    |<-- yes ------------|               |
    |<-- yes ----------------------------|
    |  write "commit" to disk  <- the moment of no return
    |--- commit -------->|               |
    |--- commit ------------------------>|
```

### Step 2: The commit point

The transaction is committed at the instant the coordinator's decision reaches its disk. Before that, anyone may still abort. After it, the outcome is fixed, and the coordinator keeps resending the decision until every participant has acted on it.

### Step 3: What each failure does

- **A participant crashes before voting.** No vote arrives. The coordinator aborts.
- **A participant crashes after voting yes.** It restarts, finds a prepared transaction in its log and asks the coordinator what was decided.
- **The coordinator crashes before deciding.** Nothing was committed. On restart it aborts.
- **The coordinator crashes after deciding, before telling anyone.** This is the bad case.

### Step 4: The blocking problem

A participant voted yes and now hears nothing. Look at its position:

- It cannot **abort**. The coordinator may have decided commit, and another participant may already have committed.
- It cannot **commit**. Another participant may have voted no.

It is **in doubt**. It must wait for the coordinator to come back, and while it waits it **holds its locks**. Other transactions that need those rows queue behind it. One dead coordinator can freeze part of every database it was talking to.

This is why two-phase commit is called a **blocking** protocol. A three-phase version exists that avoids blocking, but only if message delays are bounded, which real networks do not promise.

### Step 5: The fix is to make the coordinator unable to die

The weakness is that one machine holds the decision. So store the decision in a [consensus group](/distributed-systems/consensus/raft-log-replication/). The coordinator's log is replicated with Raft or Paxos. If the coordinator machine fails, another replica has the decision and finishes the job.

Modern distributed databases do exactly this. Every participant is a consensus group, and so is the coordinator. Blocking now needs a majority of a group to fail, not one machine.

### Step 6: Atomic commit is not consensus

The two get confused because both end with "everyone agrees".

- **Consensus:** agree on any one of the proposed values. A **majority** is enough.
- **Atomic commit:** commit only if **every** participant says yes. A single no forces abort.

Atomic commit asks for unanimity because the participants hold different data. Shard 2 cannot vote on shard 1's behalf.

## What people get wrong

- **"Prepare is a status check."** A yes vote is the most expensive message in the protocol. The participant has given up its right to abort and must hold its locks until told the outcome, however long that takes.
- **"The transaction commits when the participants commit."** It commits when the coordinator's decision reaches its disk. The participants committing is the news spreading.
- **"A participant that hears nothing should time out and abort."** Before it has voted, yes. After voting yes, that is the one thing it must never do, because another participant may already have committed.
- **"Two-phase commit is slow, and that is its problem."** Two round trips and a few disk writes are affordable. The problem is that a coordinator failure at the wrong moment leaves locks held with nobody able to release them.
- **"Two-phase commit and consensus are the same thing."** Consensus needs a majority to agree on any value. Atomic commit needs every participant to say yes. Modern databases use both: consensus to make each party unable to forget, and two-phase commit across the parties.
- **"Two-phase commit and two-phase locking are related."** Only by name. Two-phase locking is about [isolation](/distributed-systems/transactions/isolation/) on one database: take locks, then release them. Two-phase commit is about atomicity across several.

## Try it yourself

{% include viz.html type="two-phase-commit" %}

A coordinator and three participants on a message timeline, each showing its state.

1. Run the **happy path**. Watch prepare, the votes, the decision written to disk, and commit.
2. Make one participant vote **no**. Everyone aborts.
3. Press **Reset**, then **Crash coordinator**, then **Run**. The coordinator dies right after the votes come in. The participants sit in "prepared", holding locks. Press **Try another transaction** to write one of the same rows.
4. Press **Recover coordinator**. It reads its log and finishes. Change **Crash point** to "After logging the decision" and repeat: this time the log holds a decision, and recovery carries it out.
5. Switch on **Replicated coordinator** and crash it again. A standby takes over and nobody waits.

## Build it by hand

You will build two-phase commit as two small classes: participants that vote and then obey, and a coordinator that collects votes and decides. Then you will crash the coordinator at the one moment that leaves everyone stuck.

### Build 1: A participant with three states

```python
class Participant:
    def __init__(self, name: str, can_commit: bool = True) -> None:
        self.name = name
        self.can_commit = can_commit
        self.state = "working"
```

`can_commit` stands for whether this participant is able to do its part: it might be out of disk, or the change might violate a constraint. `state` starts as "working".

### Build 2: Phase 1, the vote

```python
    def prepare(self) -> bool:
        # "prepared" is a durable promise: changes are on disk and locks are held
        self.state = "prepared" if self.can_commit else "aborted"
        return self.can_commit
```

Voting yes is a serious act. A participant that moves to "prepared" has promised that it *will* commit if told to, whatever happens next, including its own crash and restart. To keep that promise it must have written the changes to disk and must keep its locks. From this moment it has given up the right to decide alone.

Voting no is free: the participant aborts immediately and has nothing more to do.

### Build 3: Phase 2, the outcome

```python
    def finish(self, decision: str) -> None:
        if self.state == "prepared":
            self.state = decision  # locks are released here
```

Only a prepared participant acts on the decision. One that already aborted ignores it.

### Build 4: The coordinator

```python
class Coordinator:
    def __init__(self) -> None:
        self.log: str | None = None  # the decision, once it is on disk

    def run(self, participants: list[Participant], crash_before_deciding: bool = False) -> None:
        votes = [p.prepare() for p in participants]  # phase 1
        if crash_before_deciding:
            return  # the coordinator dies with the votes in memory
        self.log = "committed" if all(votes) else "aborted"  # the commit point
        for p in participants:  # phase 2
            p.finish(self.log)
```

Phase 1 asks everyone. The line that sets `self.log` is the **commit point**: the instant the decision is written to the coordinator's disk. Before it, the transaction can still abort. After it, the outcome is fixed even if nobody has been told. Phase 2 only delivers the news.

`crash_before_deciding` makes the coordinator die between the two phases, having heard the votes and recorded nothing.

### Build 5: Recovery

```python
    def recover(self, participants: list[Participant]) -> None:
        if self.log is None:
            self.log = "aborted"  # nothing was decided, so abort is safe
        for p in participants:
            p.finish(self.log)
```

A restarted coordinator reads its log. If a decision is there, it delivers it again, which is safe because `finish` does nothing the second time. If the log is empty, nobody can have been told to commit, so abort is safe.

### Build 6: Three runs

```python
def states(participants: list[Participant]) -> str:
    return ", ".join(f"{p.name}: {p.state}" for p in participants)

shards = [Participant("shard-1"), Participant("shard-2")]
Coordinator().run(shards)
print("all vote yes:         ", states(shards))

shards = [Participant("shard-1"), Participant("shard-2", can_commit=False)]
Coordinator().run(shards)
print("one votes no:         ", states(shards))

shards = [Participant("shard-1"), Participant("shard-2")]
coordinator = Coordinator()
coordinator.run(shards, crash_before_deciding=True)
print("coordinator crashes:  ", states(shards), " <- in doubt, holding locks")
coordinator.recover(shards)
print("coordinator recovers: ", states(shards))
```

The third run is the one to study. After the crash both shards are "prepared". Neither can commit, since the other may have voted no. Neither can abort, since the coordinator may have decided to commit just before dying. They hold their locks and wait. Any other transaction touching those rows waits too. This is the **blocking problem**, and it lasts until the coordinator comes back.

### Check it

- All yes: both committed. One no: both aborted. Crash: both prepared, then both aborted after recovery.
- No run may ever end with one participant committed and another aborted. Assert that after every scenario.
- Break it on purpose: let a prepared participant give up after a timeout and abort by itself. Then crash the coordinator *after* it logs "committed" and has told only shard-1. Shard-1 commits, shard-2 times out and aborts. Half a transaction, which is exactly what the protocol exists to prevent.

### Take it further

1. Add the crash you just used as a proper scenario: the coordinator logs its decision, tells one participant and dies. Check that `recover` finishes the job from the log.
2. Let participants crash and restart too. A restarted participant that finds itself "prepared" must ask the coordinator for the outcome. Add that query.
3. Add locks. Give each participant a set of locked keys, taken at prepare and released at finish, and measure how long keys stay locked when the coordinator is slow to recover.
4. Remove the blocking: store the coordinator's decision in the compare-and-swap register from the [after Raft page](/distributed-systems/consensus/after-raft/), so that any standby can read it and finish. You have built the core of what Spanner and CockroachDB do.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
coordinator:
    send prepare to all participants
    if every vote is yes:  decision = commit
    else:                  decision = abort
    write decision to disk                  <- commit point
    send decision to all, and retry until each one acknowledges

participant, on prepare:
    do the work, take locks, write changes and "prepared" to disk
    vote yes        (or vote no and abort locally)

participant, on decision:
    commit or abort, then release locks

participant, prepared and hearing nothing:
    keep the locks and keep asking the coordinator
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Participant:
    def __init__(self, name: str, can_commit: bool = True) -> None:
        self.name = name
        self.can_commit = can_commit
        self.state = "working"

    def prepare(self) -> bool:
        # "prepared" is a durable promise: changes are on disk and locks are held
        self.state = "prepared" if self.can_commit else "aborted"
        return self.can_commit

    def finish(self, decision: str) -> None:
        if self.state == "prepared":
            self.state = decision  # locks are released here


class Coordinator:
    def __init__(self) -> None:
        self.log: str | None = None  # the decision, once it is on disk

    def run(self, participants: list[Participant], crash_before_deciding: bool = False) -> None:
        votes = [p.prepare() for p in participants]  # phase 1
        if crash_before_deciding:
            return  # the coordinator dies with the votes in memory
        self.log = "committed" if all(votes) else "aborted"  # the commit point
        for p in participants:  # phase 2
            p.finish(self.log)

    def recover(self, participants: list[Participant]) -> None:
        if self.log is None:
            self.log = "aborted"  # nothing was decided, so abort is safe
        for p in participants:
            p.finish(self.log)


def states(participants: list[Participant]) -> str:
    return ", ".join(f"{p.name}: {p.state}" for p in participants)


if __name__ == "__main__":
    shards = [Participant("shard-1"), Participant("shard-2")]
    Coordinator().run(shards)
    print("all vote yes:         ", states(shards))

    shards = [Participant("shard-1"), Participant("shard-2", can_commit=False)]
    Coordinator().run(shards)
    print("one votes no:         ", states(shards))

    shards = [Participant("shard-1"), Participant("shard-2")]
    coordinator = Coordinator()
    coordinator.run(shards, crash_before_deciding=True)
    print("coordinator crashes:  ", states(shards), " <- in doubt, holding locks")
    coordinator.recover(shards)
    print("coordinator recovers: ", states(shards))
```

</div>
</div>

Output:

```text
all vote yes:          shard-1: committed, shard-2: committed
one votes no:          shard-1: aborted, shard-2: aborted
coordinator crashes:   shard-1: prepared, shard-2: prepared  <- in doubt, holding locks
coordinator recovers:  shard-1: aborted, shard-2: aborted
```

## Where it shows up

- **XA transactions.** A standard interface that lets one transaction span, for example, two databases and a message queue. Widely supported and widely avoided.
- **PostgreSQL** exposes the participant's side as `PREPARE TRANSACTION` and `COMMIT PREPARED`.
- **Spanner, CockroachDB, TiDB and YugabyteDB** run two-phase commit across shards, with every shard a consensus group.
- **Apache Kafka** transactions use a transaction coordinator that follows the same two-phase shape.

## The papers

{% include paper.html id="gray-1978" %}

{% include paper.html id="gray-2006" %}

## Limits

- **In-doubt transactions block.** With an unreplicated coordinator, a crash leaves locks held until someone repairs it. Forgotten prepared transactions in PostgreSQL also stop the database from cleaning up old row versions.
- **Latency adds up.** Two rounds of messages and several forced disk writes. The transaction is as slow as its slowest participant.
- **Availability multiplies down.** Every participant must be up for anything to commit. Five participants at 99.9% each give 99.5% together.
- **Mixed systems are painful.** Two-phase commit across different vendors' products, through XA, tends to fail in ways that need manual clean-up.
- **Some participants cannot take part at all.** A third-party payment API has no "prepare" call. For those you need [sagas](/distributed-systems/transactions/sagas/).

## Check yourself

<details class="check">
<summary>A participant has voted yes and then loses contact with the coordinator. Why can it neither commit nor abort by itself?</summary>
<p>If it commits, another participant may have voted no and the decision may be abort. If it aborts, the coordinator may have decided commit and others may already have committed. Either unilateral choice could break atomicity, so it must wait.</p>
</details>

<details class="check">
<summary>At what exact moment is a two-phase commit transaction committed?</summary>
<p>When the coordinator's commit decision is durably written to its log. Before that, an abort is still possible. After it, the decision stands even if every machine then crashes, and recovery will carry it out.</p>
</details>

<details class="check">
<summary>Why is a majority enough for consensus but not for atomic commit?</summary>
<p>In consensus the nodes hold copies of the same data, so any majority can speak for all. In atomic commit each participant holds different data and has its own reasons to refuse, such as a local constraint. Nobody else can vote for it, so every participant must say yes.</p>
</details>

<details class="check">
<summary>A coordinator crashes after writing "commit" to its disk and before sending anything. Shard 1 and shard 2 have both voted yes. A customer reads Alice's balance on shard 1. What happens, and for how long?</summary>
<p>The read waits, or fails, because shard 1 holds a lock on Alice's row for a transaction whose outcome it does not know. That lasts until the coordinator restarts, reads "commit" from its log and resends the decision. If the coordinator's disk is gone, it lasts until a human resolves the transaction by hand. This is the blocking problem.</p>
</details>

<details class="check">
<summary>A transfer touches three shards. Each one independently has a 1% chance of voting no. Roughly how often does the transfer abort, and what does that say about transactions that span many participants?</summary>
<p>It commits only if all three say yes: 0.99 × 0.99 × 0.99 is about 0.97, so about 3% abort. With 20 participants it would be about 18%. Unanimity makes every extra participant another way to fail, which is why systems work hard to keep transactions on as few shards as possible.</p>
</details>
