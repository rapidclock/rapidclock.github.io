---
title: Two-Phase Commit
description: How several databases commit or abort one transaction together, why the protocol can get stuck when its coordinator fails, and how consensus removes that weakness.
kind: concept
level: Intermediate
time: 80 min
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

A bank has cut its accounts into pieces, called [shards](/distributed-systems/scaling/partitioning/), and put them on different machines. Alice's account is on shard 1, and Bob's is on shard 2. A transfer has to change both.

On a single machine, you know how to change two things at once. You write everything into a [journal](/distributed-systems/transactions/isolation/#step-2-all-or-nothing-even-if-the-power-fails), and one word, "done", makes it valid. But here are two machines, so there are two journals, and two words. Between them there is always a moment in which one is written and the other is not.

Two obvious attempts:

- **First shard 1, then shard 2.** Shard 1 commits. Shard 2 refuses, because Bob's account has been closed, or it crashes. The money has left Alice and never reaches Bob.
- **If shard 2 refuses, undo shard 1.** But a commit can't be taken back. Others have already seen it, and have acted on it. (You can book the money *back* later. That is a different promise, and it has [its own page](/distributed-systems/transactions/sagas/).)

What you need is called **atomic commit** across machines. Either all of them commit, or none does.

## Building the idea

### Step 1: Ask before you tell

Think of a wedding. The registrar asks one of the two: "Do you want to marry?" "Yes." Then the other one. "Yes." Only then comes the sentence: "You are now married." At no moment is one of them married and the other one not. Until they have answered, both can still say no, and nothing has happened. But you can't say yes and then leave the room before the sentence is spoken.

**Two-phase commit**, often written 2PC, works the same way. The registrar is called the **coordinator**, and the machines are the **participants**.

**Phase 1, prepare.** The coordinator asks everybody: "Can you commit this?" Each participant does all of the work, short of the last step. It checks its rules, takes its locks, and writes the changes to disk in such a way that it can still go in both directions. Then it votes **yes** or **no**.

A yes is a promise: "I will be able to commit this, whatever happens from now on. Even if I crash and restart."

**Phase 2, commit or abort.** If all have said yes, the coordinator decides **commit**. If one says no, or doesn't answer in time, it decides **abort**. It writes the decision to its own disk and tells everybody.

```text
coordinator            shard 1            shard 2
    |---- prepare ------->|                  |
    |---- prepare -------------------------->|
    |<--- yes ------------|                  |
    |<--- yes -------------------------------|
    |
    |  writes "commit" to its disk
    |
    |---- commit -------->|                  |
    |---- commit --------------------------->|
```

### Step 2: One word, in one place

Three machines, three journals. But the word that counts is in only one of them: the "commit" on the disk of the coordinator. This is the **commit point**. Before it, everything can still be called off. After it, the transaction *is* committed, although no participant knows about it yet. What follows is only the delivery of the news, repeated until everybody has heard it.

So the trick from the single machine still works. Many changes hang on a single write.

### Step 3: Who may crash, and when?

| Who crashes, and when | What happens |
| --- | --- |
| A participant, before its vote | No vote counts as a no. The coordinator aborts |
| A participant, after its yes | It restarts, finds "prepared" on its disk, and asks the coordinator what was decided |
| The coordinator, before its decision | It restarts, finds nothing in its log, and aborts. Nobody can have heard "commit" |
| The coordinator, after its decision | It restarts, finds the decision, and tells everybody again |

In all four cases, everything comes right in the end. The trouble is the time until then.

### Step 4: In doubt

You are shard 1. You said yes a minute ago, and since then the coordinator has been silent. What do you do?

- **Abort?** The coordinator may have decided to commit, and shard 2 may have done so already.
- **Commit?** Shard 2 may have voted no.

You are **in doubt**. All that is left is to wait, and while you wait, you **hold your locks**. If the coordinator is away for an hour, the rows stay locked for an hour.

Did the coordinator crash before its decision, or after it? It makes no difference to you. Both look exactly the same from where you stand: silence. But one ends with "abort", and the other with "commit". This is the whole problem of the protocol, and because of it, 2PC is called a **blocking** protocol.

### Step 5: Ask the others

There is one more thing you can try. The coordinator is silent, but shard 2 is not. Ask it.

| Another participant says | Then |
| --- | --- |
| "I have committed" | So that was the decision. Commit as well |
| "I have aborted", or "I have not voted yet" | Nobody can have been told to commit. All abort. (Whoever has not voted has to say no from now on) |
| All say: "I voted yes, and I have heard nothing" | Nobody can know. Wait |

Why not commit in the last case? All have said yes! But were all votes *heard*? Perhaps the last one came too late, and the coordinator had already decided to abort. Only its log knows.

You will build this below, and let the coordinator crash at every possible moment. Here is the result.

| The coordinator dies when | shard 1 | shard 2 | together they find out | when it is back |
| --- | --- | --- | --- | --- |
| nobody has been asked | working | working | abort | abort |
| shard 1 has voted | prepared | working | abort | abort |
| shard 2 has voted | prepared | prepared | **nothing** | **abort** |
| the decision is on the disk | prepared | prepared | **nothing** | **commit** |
| shard 1 has been told | committed | prepared | commit | commit |
| shard 2 has been told | committed | committed | commit | commit |

Look at the two lines in the middle. Everything that the shards can see is the same. The end is not.

A version with three phases avoids the waiting, but only if messages always arrive within a known time. In real networks, they don't.

### Step 6: What the customers notice

We left a transfer in doubt on a PostgreSQL 16, and tried to use Alice's row.

| Somebody else wants to | What happens |
| --- | --- |
| read the balance | gets the old value, at once |
| change the balance | waits |
| `SELECT … FOR UPDATE` | waits |

Reading works, because a [snapshot](/distributed-systems/transactions/isolation/) waits for nobody. So at first, everything looks fine. The website shows the balance. Then a withdrawal hangs. While it hangs, it holds a lock on another account, and the next transfer hangs on that one. In exercise 4, a single stuck transfer turns into five hundred.

### Step 7: A decision that can't get lost

The weak spot is that a single machine knows the decision. So let a group know it. The coordinator writes its log through [Raft or Paxos](/distributed-systems/consensus/raft-log-replication/). If its machine dies, another one has the log and finishes the job.

Here is a trap. The other one, the **standby**, looks into the log and finds no decision. May it tell everybody to abort? Not yet! The old coordinator is perhaps not dead, only slow, and writes "commit" in the next moment. So the standby must not only *read* that there is nothing. It has to *write* "abort", in one step that works only if nothing is there yet. That is a [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/). From then on, the old one comes too late, whatever it does (exercise 3).

And there is a second trap. "No decision in the log" means no only as long as it is *the same log*. If the disk has burned, and a new machine with an empty log takes over, that log is silent about everything. It would call transactions aborted that have long been committed on one shard. So keep the log in several places, and if it is lost all the same, stop every program that cleans up by itself, before you do anything else. "At work" shows how to find out what has happened then.

All large distributed databases work like this. Each participant is a group with a majority, and so is the coordinator. To block it, you would have to lose the majority of a group.

### Step 8: Atomic commit is not consensus

The two get confused because both end with "everyone agrees".

- **Consensus:** agree on any one of the proposed values. A **majority** is enough.
- **Atomic commit:** commit only if **every** participant says yes. A single no forces abort.

Atomic commit asks for unanimity because the participants hold different data. Shard 2 cannot vote on shard 1's behalf.

### Step 9: Do you need it at all?

The best two-phase commit is the one that you can avoid. Go through this list from the top.

1. **Can both rows live on the same machine?** Then an ordinary transaction is enough. Choose the [key](/distributed-systems/scaling/partitioning/) so that things that change together lie together.
2. **Are both in one database that spans many machines?** Then write `BEGIN` and `COMMIT`. It does everything on this page [for you](/distributed-systems/transactions/distributed-sql/).
3. **Is the second thing a message, a mail, an entry in a search index?** Then write it down in the first database, and deliver it later. That is the [outbox](/distributed-systems/transactions/sagas/).
4. **Does the second one belong to somebody else?** They will not keep their rows locked until your server is back. Do one after the other, and undo what went wrong: a [saga](/distributed-systems/transactions/sagas/).
5. **Two databases of your own, a transfer must never *end* half, and booking back later is not allowed?** This is the case for two-phase commit.

Read number 5 closely. Two-phase commit promises something about the *end*. It doesn't hide the way there. In the moment after shard 1 has been told and before shard 2 has, one is changed and the other is not, and whoever adds up both sees a wrong sum. If nobody may ever see that, the two belong into one database. A [distributed SQL database](/distributed-systems/transactions/distributed-sql/) is one, too, and there you will see what it does about this moment.

You have met a polite relative of it in a hotel. When you arrive, the hotel *reserves* 200 on your card. The bank has said yes, and has set the money aside. When you leave, the hotel takes it, or lets it go. This is a prepare, with one difference: the reservation ends by itself after some days. A promise with an end never blocks anybody for ever. In return, you can't rely on it for ever, either.

## What people get wrong

- **"Prepare is a status check."** A yes vote is the most expensive message in the protocol. The participant has given up its right to abort and must hold its locks until told the outcome, however long that takes.
- **"The transaction commits when the participants commit."** It commits when the coordinator's decision reaches its disk. The participants committing is the news spreading.
- **"A participant that hears nothing should time out and abort."** Before it has voted, yes. After voting yes, that is the one thing it must never do. It may only ask.
- **"If all have voted yes, they can commit without the coordinator."** Perhaps the coordinator gave up waiting for the last vote. Only its log knows.
- **"Two-phase commit is slow, and that is its problem."** Two round trips and a few disk writes are affordable. The problem is that a coordinator failure at the wrong moment leaves locks held with nobody able to release them.
- **"Two-phase commit and consensus are the same thing."** Consensus needs a majority to agree on any value. Atomic commit needs every participant to say yes. Modern databases use both: consensus to make each party unable to forget, and two-phase commit across the parties.
- **"Two-phase commit and two-phase locking are related."** Only by name. Two-phase locking is about [isolation](/distributed-systems/transactions/isolation/) on one database: take locks, then release them. Two-phase commit is about atomicity across several.

## Try it yourself

{% include viz.html type="two-phase-commit" %}

A coordinator and three participants. The hatched bars show how long the rows are locked.

1. Press **Run**. Where is the commit point?
2. Choose **Participant 2 votes no**, and run it again. When are the locks of participant 2 free?
3. **Reset**, then **Crash coordinator**, then **Run**. Everybody is prepared. Now let another client read, and then write.
4. Press **Let them ask each other**. Does it help? Then **Recover coordinator**.
5. **Reset**. Choose the crash point **After logging the decision** and do the same. Compare the two endings.
6. Try the other two crash points with **Let them ask each other**.
7. Switch to **Replicated coordinator**, and crash it. How long are the rows locked now?

<details class="check" markdown="1">
<summary>What you should see</summary>

1. At the third step. The word "commit" appears in the log at the top, while all three participants still show "prepared".
2. As soon as it has voted no. Whoever says no has nothing to wait for.
3. The reader gets the old value at once. The writer waits.
4. It does not help. All three have voted yes, and nobody has heard a decision. The coordinator comes back and aborts.
5. Up to the restart, the two pictures are the same. This time, it ends with commit.
6. In both cases it helps. After asking only participant 1, the others have not voted yet, so all abort. After telling only participant 1, that one has committed, so all commit.
7. For about 15 ms after the crash, until the standby has noticed it.

</details>

## Build it by hand

You will build a shard that keeps its promises, a coordinator with a log, and the talk between shards that have lost their coordinator. Then you let the coordinator die at every possible moment and print the table of Step 5.

### Build 1: A shard, and what its yes means

```python
from collections.abc import Iterator


class Shard:
    def __init__(self, name: str, can_commit: bool = True) -> None:
        self.name, self.can_commit = name, can_commit
        self.state = "working"  # all of this is on the disk of the shard

    def prepare(self) -> bool:
        """The vote. A yes is a promise: changes and locks are safe on the disk."""
        if self.state == "working":
            self.state = "prepared" if self.can_commit else "aborted"
        return self.state == "prepared"

    def finish(self, decision: str) -> None:
        if self.state in ("working", "prepared"):
            self.state = decision  # and the locks are free
```

`can_commit` stands for all the reasons that a shard may have to refuse: the account is closed, the balance is too low, the disk is full.

`state` is the most important variable of the page, and it is on the disk. In `prepare`, the shard goes from "working" to "prepared". From now on, it has given its word. Look at who may leave this state: only `finish`, called with a decision from outside.

A shard that votes no aborts at once. Saying no is free.

### Build 2: The coordinator

```python
class Coordinator:
    def __init__(self, shards: list[Shard]) -> None:
        self.shards = shards
        self.log: str | None = None  # the decision, once it is on the disk

    def run(self) -> Iterator[str]:
        """Each yield is a moment at which the coordinator may die."""
        yield "nobody asked yet"
        votes = []
        for shard in self.shards:
            votes.append(shard.prepare())
            yield f"{shard.name} has voted"
        self.log = "committed" if all(votes) else "aborted"  # the commit point
        yield "decision on the disk"
        for shard in self.shards:
            shard.finish(self.log)
            yield f"{shard.name} has been told"
```

`run` is written as a generator. Each `yield` is a moment at which we can stop, and never go on. That is a crash. What was in `votes` is gone, because it was only in memory. What is in `self.log` stays, because that is the disk.

Find the commit point: it is the line that writes `self.log`. The loop after it only delivers the news.

Look at what you have so far. Without a crash, this happens:

```python
# Try what you have so far.
coordinator = Coordinator([Shard("shard-1"), Shard("shard-2")])
for moment in coordinator.run():
    states = [shard.state for shard in coordinator.shards]
    print(f"{moment:22} {states}  log: {coordinator.log}")
```

```text
nobody asked yet       ['working', 'working']  log: None
shard-1 has voted      ['prepared', 'working']  log: None
shard-2 has voted      ['prepared', 'prepared']  log: None
decision on the disk   ['prepared', 'prepared']  log: committed
shard-1 has been told  ['committed', 'prepared']  log: committed
shard-2 has been told  ['committed', 'committed']  log: committed
```

Go down the lines and ask at each one: who could still say no here?

### Build 3: The coordinator comes back

The next method belongs to the class `Coordinator`, so keep its indentation, and put it into the class, above the lines that try things out. If you paste it at the end, it silently becomes part of the loop that stands there, and Build 6 stops with an `AttributeError`.

```python
    def recover(self) -> str:
        """It is back. The votes are forgotten, the log is not."""
        if self.log is None:
            self.log = "aborted"  # nobody can have heard anything else
        for shard in self.shards:
            shard.finish(self.log)
        return self.log
```

If a decision is in the log, it is carried out. Some shards may hear it for the second time, and `finish` doesn't mind.

If the log is empty, nobody can have been told to commit, because the log is written *before* anybody is told. So "aborted" is safe. This order of two lines, first the log, then the news, is what the whole protocol rests on.

### Build 4: Without the coordinator

```python
def ask_each_other(shards: list[Shard]) -> str:
    """The coordinator is silent. What can the shards find out without it?"""
    states = {shard.state for shard in shards}
    if "committed" in states:
        decision = "committed"  # so that was the decision
    elif "aborted" in states or "working" in states:
        decision = "aborted"  # one has not said yes, so nobody can have committed
    else:
        return "nobody knows"
    for shard in shards:
        shard.finish(decision)
    return decision
```

These are the three lines of the table in Step 5. Look at what happens to a shard that is still "working". `finish("aborted")` puts it into the state "aborted". If the coordinator was only slow and asks for its vote later, `prepare` answers no. That makes it safe.

### Build 5: Die at a given moment

```python
def crash(moment: int, can_commit: bool = True) -> tuple[str, Coordinator]:
    """Runs the protocol up to this moment, and no further."""
    coordinator = Coordinator([Shard("shard-1"), Shard("shard-2", can_commit)])
    for n, name in enumerate(coordinator.run()):
        if n == moment:
            break
    return name, coordinator
```

### Build 6: Die at every moment

```python
print("the coordinator dies when  shard-1    shard-2    together      it is back")
for moment in range(6):
    name, coordinator = crash(moment)
    states = [shard.state for shard in coordinator.shards]
    together = ask_each_other(crash(moment)[1].shards)
    end = coordinator.recover()
    assert {shard.state for shard in coordinator.shards} == {end}  # never half
    print(f"{name:27}{states[0]:11}{states[1]:11}{together:14}{end}")
```

There are six moments. For each of them, we run the protocol twice up to this point. Once we let the shards help themselves, and once we wait until the coordinator is back.

The line with `assert` is the promise of the protocol. Never may one shard be committed and the other one aborted.

### Check it

- The words "nobody knows" appear exactly twice, and the two lines end differently.
- Call `crash(moment, can_commit=False)`, so that shard 2 votes no. Now "nobody knows" never appears. A single no sets everybody free.
- Break it on purpose: in `run`, tell the shards first and write the log afterwards. (Move the line with `self.log` behind the loop, and use `decision = ...` for what you send.) If the coordinator dies in between, it comes back to an empty log and says "aborted", while shard 1 has committed. The `assert` finds it.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Impatience.** Shard 2 is prepared, hears nothing for a minute, and aborts by itself. Then the coordinator comes back. At which moments of the crash does this end in half a transfer? (At 2 of the 6: when the decision is on the disk, and when shard 1 has been told)
2. **The third answer.** Now shards crash as well. A shard that restarts and finds itself prepared asks the coordinator: "What was decided?" But the coordinator may still be collecting votes. Let it answer "aborted" in that case, in 20,000 random runs with three shards. A shard that is down at the moment when its vote is asked for counts as a no. If it is back before that moment, it votes like the others. After each step of the coordinator, each shard goes down with a chance of 15%, and one that is down comes back with a chance of 50%. Then repair it. (About 2,600 runs end half. With the answer "not decided yet": 0)
3. **Read, or claim?** Put the decision into a register that a standby can see. The coordinator is not dead, only slow. At each of the six moments, the standby steps in, tells shard 1 the outcome, and then the old coordinator goes on. (If the standby only reads: half a transfer at 2 of 6 moments. If it claims: never)
4. **How one stuck transfer spreads.** 1,000 accounts, and in each tick one new transfer between two of them. It locks the first account, then the second, and is done in the third tick, if nobody is in its way. Two accounts belong to a transfer in doubt. How many transfers are stuck after 1,000, 2,000, 3,000, 4,000 and 5,000 ticks? The runs differ a lot, so take the average of 20. What if each one gives up after 20 ticks? (About 8, 30, 84, 216, 505. With giving up: none)

<details class="check" markdown="1">
<summary>Hints for exercises 2 and 3</summary>

- **2:** Give the shard a switch `up`. If it is down, `prepare` returns `False`, and `finish` does nothing. At each `yield` of the coordinator, roll the dice for each shard: does it go down, or come back? In the end, let all of them come back and ask.
- **3:** You need one method, `claim(wish)`: write my wish if nothing is there, and return what is there. Both coordinators use it. `next(steps)` lets the generator go on by one step, so you can stop the old coordinator, do something else, and let it go on.

</details>

<details class="check" markdown="1">
<summary>Solution 1: impatience</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    for moment in range(6):
        name, coordinator = crash(moment)
        one, two = coordinator.shards
        if two.state == "prepared":
            two.finish("aborted")  # "a minute is long enough"
        coordinator.recover()
        half = one.state != two.state
        print(f"{name:27}{one.state:11}{two.state:11}{'HALF' if half else ''}")
```

```text
nobody asked yet           aborted    aborted
shard-1 has voted          aborted    aborted
shard-2 has voted          aborted    aborted
decision on the disk       committed  aborted    HALF
shard-1 has been told      committed  aborted    HALF
shard-2 has been told      committed  committed
```

In four of the six cases, nothing goes wrong. That is what makes it dangerous. The timeout works in every test in which the coordinator dies early, and after a year somebody finds the first missing 100.

</details>

<details class="check" markdown="1">
<summary>Solution 2: the third answer</summary>

```python
# Goes below the program from "In code".
import random
from collections import Counter


class Fragile(Shard):
    up = True

    def prepare(self) -> bool:
        return self.up and super().prepare()  # no answer counts as a no

    def finish(self, decision: str) -> None:
        if self.up:
            super().finish(decision)

    def ask(self, coordinator: Coordinator, hasty: bool) -> None:
        """I am prepared, and I have missed the news. What was decided?"""
        answer = coordinator.log
        if answer is None and hasty:
            answer = "aborted"  # "nothing decided, so it is no commit"
        if self.state == "prepared" and answer is not None:
            self.finish(answer)


def one_day(rng: random.Random, hasty: bool) -> str:
    shards = [Fragile(f"shard-{n}") for n in range(3)]
    coordinator = Coordinator(shards)
    for _ in coordinator.run():
        for shard in shards:
            if shard.up and rng.random() < 0.15:
                shard.up = False
            elif not shard.up and rng.random() < 0.5:
                shard.up = True
                shard.ask(coordinator, hasty)
    for shard in shards:  # in the end, all are back
        shard.up = True
        shard.ask(coordinator, hasty)
        if shard.state == "working":
            shard.finish("aborted")  # it has never voted
    ends = {shard.state for shard in shards}
    return "half" if len(ends) > 1 else ends.pop()


if __name__ == "__main__":
    for hasty in (True, False):
        rng = random.Random(1)
        ends = Counter(one_day(rng, hasty) for _ in range(20_000))
        print("it says 'aborted'    " if hasty else "it says 'not decided'", dict(ends))
```

```text
it says 'aborted'     {'aborted': 9428, 'committed': 7998, 'half': 2574}
it says 'not decided' {'aborted': 9428, 'committed': 10572}
```

Where is the mistake in the hasty answer? The coordinator is in the middle of phase 1. It says "aborted" to one shard, doesn't write that down, collects the last yes, and decides "committed". Two answers to the same question. In `recover`, the same reasoning was right, because there it *writes* "aborted" into the log before it tells anybody.

</details>

<details class="check" markdown="1">
<summary>Solution 3: read, or claim?</summary>

```python
# Goes below the program from "In code".
class Register:
    """Holds the decision. A consensus group keeps it safe."""
    value: str | None = None

    def claim(self, wish: str) -> str:
        """In one step: write my wish if nothing is there. Return what is there."""
        if self.value is None:
            self.value = wish
        return self.value


class Slow(Coordinator):
    """The same as before, but the decision lies in the register."""

    def __init__(self, shards: list[Shard], register: Register) -> None:
        super().__init__(shards)
        self.register = register

    def run(self) -> Iterator[str]:
        yield "nobody asked yet"
        votes = []
        for shard in self.shards:
            votes.append(shard.prepare())
            yield f"{shard.name} has voted"
        decision = self.register.claim("committed" if all(votes) else "aborted")
        yield "decision on the disk"
        for shard in self.shards:
            shard.finish(decision)
            yield f"{shard.name} has been told"


if __name__ == "__main__":
    for claims in (False, True):
        half = []
        for moment in range(6):
            register, shards = Register(), [Shard("shard-1"), Shard("shard-2")]
            steps = Slow(shards, register).run()
            for _ in range(moment + 1):
                name = next(steps)
            # The coordinator is slow. The standby steps in and tells shard-1.
            if claims:
                shards[0].finish(register.claim("aborted"))
            else:
                shards[0].finish(register.value or "aborted")
            # Now the old coordinator wakes up and goes on.
            for _ in steps:
                pass
            if shards[0].state != shards[1].state:
                half.append(name)
        print("the standby claims:" if claims else "the standby reads: ", half)
```

```text
the standby reads:  ['shard-1 has voted', 'shard-2 has voted']
the standby claims: []
```

This is the same mistake as in exercise 2, made by another machine. To look and find nothing is not enough. Between your look and your action, somebody else may write. You know this from [seat 14C](/distributed-systems/transactions/isolation/), and from the very first page of this track.

</details>

<details class="check" markdown="1">
<summary>Solution 4: how one stuck transfer spreads</summary>

```python
# This one stands alone.
import random


def bank(ticks: int, patience: float, seed: int) -> int:
    """One new transfer in each tick. How many are stuck in the end?"""
    rng = random.Random(seed)
    locked = {0, 1}  # these two accounts belong to the transfer in doubt
    waiting, running = [], []
    for now in range(ticks):
        for transfer in [t for t in running if t["until"] <= now]:
            running.remove(transfer)
            locked -= {transfer["first"], transfer["second"]}
        first, second = rng.sample(range(1000), 2)
        waiting.append({"first": first, "second": second, "since": now, "one": False})
        for t in list(waiting):
            if not t["one"] and t["first"] not in locked:
                locked.add(t["first"])
                t["one"] = True  # it has the first lock
            if t["one"] and t["second"] not in locked:
                locked.add(t["second"])
                waiting.remove(t)
                running.append(t | {"until": now + 3})
            elif now - t["since"] > patience:  # give up
                waiting.remove(t)
                if t["one"]:
                    locked.remove(t["first"])
    return len(waiting)


if __name__ == "__main__":
    for patience in (float("inf"), 20):
        stuck = []
        for ticks in (1000, 2000, 3000, 4000, 5000):
            runs = [bank(ticks, patience, seed) for seed in range(20)]
            stuck.append(round(sum(runs) / len(runs)))
        print(f"wait for up to {patience:>3} ticks: {stuck}")
```

```text
wait for up to inf ticks: [8, 30, 84, 216, 505]
wait for up to  20 ticks: [0, 0, 0, 0, 0]
```

The number of stuck transfers grows like a disease. Each one that hangs on its second account holds its first one, and infects whoever needs that. So give every wait for a lock an end (`SET lock_timeout = '2s'` in PostgreSQL). A participant that has *not voted yet* may always give up. Only the two accounts of the prepared transfer have to stay locked, and those you must repair at the root.

</details>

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
    ask the coordinator, and ask the others
    one has committed:                   commit
    one has aborted or not voted yet:    abort
    otherwise keep the locks, and ask again
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Iterator


class Shard:
    def __init__(self, name: str, can_commit: bool = True) -> None:
        self.name, self.can_commit = name, can_commit
        self.state = "working"  # all of this is on the disk of the shard

    def prepare(self) -> bool:
        """The vote. A yes is a promise: changes and locks are safe on the disk."""
        if self.state == "working":
            self.state = "prepared" if self.can_commit else "aborted"
        return self.state == "prepared"

    def finish(self, decision: str) -> None:
        if self.state in ("working", "prepared"):
            self.state = decision  # and the locks are free


class Coordinator:
    def __init__(self, shards: list[Shard]) -> None:
        self.shards = shards
        self.log: str | None = None  # the decision, once it is on the disk

    def run(self) -> Iterator[str]:
        """Each yield is a moment at which the coordinator may die."""
        yield "nobody asked yet"
        votes = []
        for shard in self.shards:
            votes.append(shard.prepare())
            yield f"{shard.name} has voted"
        self.log = "committed" if all(votes) else "aborted"  # the commit point
        yield "decision on the disk"
        for shard in self.shards:
            shard.finish(self.log)
            yield f"{shard.name} has been told"

    def recover(self) -> str:
        """It is back. The votes are forgotten, the log is not."""
        if self.log is None:
            self.log = "aborted"  # nobody can have heard anything else
        for shard in self.shards:
            shard.finish(self.log)
        return self.log


def ask_each_other(shards: list[Shard]) -> str:
    """The coordinator is silent. What can the shards find out without it?"""
    states = {shard.state for shard in shards}
    if "committed" in states:
        decision = "committed"  # so that was the decision
    elif "aborted" in states or "working" in states:
        decision = "aborted"  # one has not said yes, so nobody can have committed
    else:
        return "nobody knows"
    for shard in shards:
        shard.finish(decision)
    return decision


def crash(moment: int, can_commit: bool = True) -> tuple[str, Coordinator]:
    """Runs the protocol up to this moment, and no further."""
    coordinator = Coordinator([Shard("shard-1"), Shard("shard-2", can_commit)])
    for n, name in enumerate(coordinator.run()):
        if n == moment:
            break
    return name, coordinator


if __name__ == "__main__":
    print("the coordinator dies when  shard-1    shard-2    together      it is back")
    for moment in range(6):
        name, coordinator = crash(moment)
        states = [shard.state for shard in coordinator.shards]
        together = ask_each_other(crash(moment)[1].shards)
        end = coordinator.recover()
        assert {shard.state for shard in coordinator.shards} == {end}  # never half
        print(f"{name:27}{states[0]:11}{states[1]:11}{together:14}{end}")
```

</div>
</div>

Output:

```text
the coordinator dies when  shard-1    shard-2    together      it is back
nobody asked yet           working    working    aborted       aborted
shard-1 has voted          prepared   working    aborted       aborted
shard-2 has voted          prepared   prepared   nobody knows  aborted
decision on the disk       prepared   prepared   nobody knows  committed
shard-1 has been told      committed  prepared   committed     committed
shard-2 has been told      committed  committed  committed     committed
```

## At work: two real databases

PostgreSQL knows the part of the participant. `PREPARE TRANSACTION 'name'` is the yes. After it, the transaction belongs to nobody. It survives a crash of your program and a restart of the database, and any connection can end it, with `COMMIT PREPARED 'name'` or `ROLLBACK PREPARED 'name'`.

What you have to bring yourself is the coordinator. Here it is, with the library `psycopg`. The decision goes into a table on the first database, `CREATE TABLE decision (name TEXT PRIMARY KEY, outcome TEXT)`. The words `PRIMARY KEY` are important. They are what makes sure that there is only *one* decision for each name. Each of the two databases also gets a table `done (name TEXT PRIMARY KEY)`, in which every half leaves its own trace.

```python
import psycopg
from psycopg.errors import UndefinedObject


def decide(one: psycopg.Connection, name: str, wish: str) -> str:
    """Writes my wish if nobody has decided yet. Returns what has been decided."""
    one.execute(
        "INSERT INTO decision VALUES (%s, %s) ON CONFLICT DO NOTHING", (name, wish)
    )
    return one.execute(
        "SELECT outcome FROM decision WHERE name = %s", (name,)
    ).fetchone()[0]


def end(db: psycopg.Connection, outcome: str, gid: str) -> None:
    """Ends one half as decided. If it is gone, finds out which way it went."""
    try:
        db.execute(f"{outcome} PREPARED '{gid}'")
    except UndefinedObject:  # somebody has ended it before me
        trace = db.execute("SELECT 1 FROM done WHERE name = %s", (gid,))
        was = "COMMIT" if trace.fetchone() else "ROLLBACK"
        if was != outcome:
            raise RuntimeError(f"{gid} ended with {was}, decided was {outcome}")


def transfer(one, two, name: str, amount: int) -> None:
    prepared, wish = [], "COMMIT"
    for db, change in ((one, -amount), (two, amount)):
        gid = f"{name}/{db.info.dbname}"
        try:
            db.execute("BEGIN")
            db.execute("UPDATE account SET balance = balance + %s", (change,))
            db.execute("INSERT INTO done VALUES (%s)", (gid,))  # my own trace
            db.execute(f"PREPARE TRANSACTION '{gid}'")  # yes
            prepared.append((db, gid))
        except psycopg.Error:  # this one says no
            db.execute("ROLLBACK")
            wish = "ROLLBACK"
            break
    outcome = decide(one, name, wish)  # the commit point
    for db, gid in prepared:
        end(db, outcome, gid)


def clean_up(one, two, older_than: str = "1 minute") -> None:
    """For transactions whose coordinator does not come back."""
    for db in (one, two):
        found = db.execute(
            "SELECT gid FROM pg_prepared_xacts WHERE database = current_database()"
            " AND prepared < now() - %s::interval", (older_than,)
        )
        for (gid,) in found.fetchall():
            outcome = decide(one, gid.split("/")[0], "ROLLBACK")
            end(db, outcome, gid)
```

The two connections are opened with `autocommit=True`. That sounds like the opposite of a transaction, and it only means: each statement counts by itself, *until I write `BEGIN`*. Without it, `psycopg` writes a `BEGIN` of its own, and the two get in each other's way. And both servers need `max_prepared_transactions` above 0. It is 0 unless you change it, and that is a hint. The [manual](https://www.postgresql.org/docs/current/sql-prepare-transaction.html) says: unless you're writing a transaction manager, you probably shouldn't use this command.

We killed the program in three places, with 90 on the first account and 10 on the second, in the middle of a transfer of 10.

| The program dies | The balances | Another `UPDATE` | After `clean_up` |
| --- | --- | --- | --- |
| before `decide` | 90 and 10 | waits | 90 and 10 |
| right after `decide` | 90 and 10 | waits | 80 and 20 |
| after the first `COMMIT PREPARED` | **80 and 10** | waits on the second one | 80 and 20 |

The last line is the moment from Step 9. Until `clean_up` comes by, everybody can see that ten are missing.

You can see the whole page in these lines:

- **`decide` is the only place where anything is decided.** The coordinator calls it with "COMMIT", the cleaner with "ROLLBACK". Whoever comes first wins, and the other one gets the same answer. So the cleaner may run while a coordinator is only slow. It is the compare-and-swap of Step 7. We tried that: the cleaner rolled back the first half while the coordinator was still preparing the second. The coordinator asked for "COMMIT", got "ROLLBACK" back, found its first half gone already, and rolled back the second. The balances were 90 and 10.
- **A no is an outcome, too.** If the second database refuses, for example because a balance would fall below zero, the first one is prepared already and holds its lock. So the `except` writes "ROLLBACK" as the decision, and the loop below it ends the first half at once. If a connection breaks during a `PREPARE`, the program can't know whether that half is prepared. It decides "ROLLBACK" as well, and `clean_up` finds the half later and ends it in the same way.
- **`end` doesn't take "it is gone" for "it is done".** PostgreSQL gives the same error for a half that was committed, one that was rolled back, and one that never existed. The trace in `done` tells them apart, because it is written inside the half and lives or dies with it. The [first pitfall](#it-is-gone-from-the-list-which-way-did-it-go) below shows what happens without it.
- **Nothing in the table means: not committed.** That is called **presumed abort**. Therefore the coordinator has to write only its commits, and a crash before that leaves nothing behind.
- **Somebody has to call `clean_up`.** Every minute, for transactions that are older than a minute. A prepared transaction that everybody has forgotten keeps its locks until the end of days, and stops the database from [sweeping up old versions](/distributed-systems/transactions/isolation/#take-it-further). Let an alarm look at `pg_prepared_xacts`.

**And if the table `decision` is lost?** We deleted it after the first `COMMIT PREPARED`, and let `clean_up` run. It found no decision, wrote "ROLLBACK", and undid the second half: 80 and 10, for ever. So this is the one time when `clean_up` must be switched off first. Then you have to find out what the other database has done. `pg_prepared_xacts` doesn't tell you. A transaction that is no longer in there may have been committed or rolled back. This is the second use of the trace that every half leaves in `done`. If the name is there, that half was committed.

### Practice: in doubt

{% include drill.html id="ds-2pc-allyes" %}

{% include drill.html id="ds-2pc-notasked" %}

{% include drill.html id="ds-2pc-morning" %}

{% include drill.html id="ds-2pc-need" %}

## Pitfalls at work

The steps above keep two halves together as long as everybody follows the protocol. This section is about the day when somebody doesn't: a person with a command line, a restored backup, or a program that guesses. Each heading is a question that somebody with experience asks of any commit over two systems. Ask it of your own first. Then read what it finds.

### It is gone from the list. Which way did it go?

**It shows itself like this.** After a night with a bad network, the books of two banks differ by ten euros. Nothing is prepared anywhere, and no program has reported an error. The log of the coordinator has one line that looked harmless at the time: "t7/two is finished already."

A coordinator that comes back goes through its list and ends each half as it was decided. Sometimes a half is not there any more. PostgreSQL then says the following, and it says it three times in the same words:

```text
COMMIT PREPARED 't1/one';   -- it was committed last week
ERROR:  prepared transaction with identifier "t1/one" does not exist
COMMIT PREPARED 't2/one';   -- somebody has rolled it back by hand
ERROR:  prepared transaction with identifier "t2/one" does not exist
COMMIT PREPARED 't3/one';   -- there never was one
ERROR:  prepared transaction with identifier "t3/one" does not exist
```

Most programs meet the first case first, when a coordinator repeats itself after a crash. So somebody writes the line that makes the error go away:

```python
def end_by_guessing(db: psycopg.Connection, outcome: str, gid: str) -> None:
    try:
        db.execute(f"{outcome} PREPARED '{gid}'")
    except UndefinedObject:
        pass  # it is gone, so somebody has done it already
```

We tried it on PostgreSQL 16. A transfer of 10 was decided as "COMMIT", and its first half was committed. Then the coordinator died. On the second database, somebody lost patience with a lock and typed `ROLLBACK PREPARED 't7/two'`. Then the coordinator came back.

| The coordinator ends with | `t7/one` | `t7/two` | Balances |
| --- | --- | --- | --- |
| the guess | "gone, so it is done" | "gone, so it is done" | 80 and 10 |
| [`end`](#at-work-two-real-databases), which reads `done` | ended before, in the same way | **ended with ROLLBACK, decided was COMMIT** | 80 and 10 |

The money is wrong in both lines. No program can bring back a half that a person has thrown away. The difference is that in the second line somebody knows it, one minute later and with the name of the transfer. In the first, the bank learns it from a customer.

**What to do.** Treat "I don't know this transaction" as an answer that needs a reason, and never as a yes. Let every half leave a trace that lives or dies with it, as `done` does here. And count as a participant everything that can *forget*: a database that was restored from last night's backup has also lost the halves that it had promised. It will answer "does not exist" to every one of them.

**The question:** "when the other side says that it doesn't know this transaction, which of three things does that mean, and how do I find out?"

### Both halves are prepared, and the decision can't be read. What may a person do?

**It shows itself like this.** The first database is in a data center that has been cut off since six in the morning. It holds the table of decisions. On the second database, forty transfers are prepared. Their accounts can't be changed, and more requests queue behind them every minute. At nine, the manager asks why nobody simply ends those forty.

[Step 5](#step-5-ask-the-others) has the answer of the protocol: all that can be asked have said yes, nobody has heard a decision, so nobody can know. The protocol has no fourth line for "and now it is nine o'clock". People have one, and it helps to know its price before the day comes.

| What you can still find out | Then |
| --- | --- |
| The decision can be read after all, from a copy or a backup that is newer than the transfer | Follow it. Use the same function as the cleaner, so that it is written where the coordinator will look |
| Another participant has committed its half, or rolled it back | Then that was the decision. Do the same |
| Nothing | You are choosing between two kinds of damage |

**Waiting** costs what is locked: the accounts of these forty transfers, everybody who queues behind them, and old row versions that can't be swept up. It grows by the hour, and it ends by itself with nothing to repair.

**Guessing** frees the locks now. A guess of this kind has a name in the manuals, a *heuristic* decision, and the name is a warning. Some of the forty may have been decided the other way, and the first database may already have carried that out. If you guess, do it so that the mistake can be found:

1. **One end for all, with the owner of the other side.** Not this half so and that half so, by two people in two offices.
2. **Write down each one**: which name, which way, who, when. On paper if you must.
3. **When the decisions can be read again, compare** before any program runs. Where a decision says the opposite of what you did, the books are wrong by a known amount. Repair that with a new booking that says why, and don't edit the old one.
4. **Let the returning coordinator find your work.** It will try to end the same forty. With the guess from above it would say "done already" forty times. With `end` it raises forty alarms, and that is the list for step 3.

And then ask why the decision was in one place. [Step 7](#step-7-a-decision-that-cant-get-lost) puts it where a majority keeps it, and then this morning doesn't happen.

**The question:** "if the place of the decision is out of reach for a day, what is locked, who may end it by hand, and how would we find a wrong guess afterward?"

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A shop writes orders to its database and a message to a broker in one two-phase commit. On Tuesday the broker was restored from Monday night's backup. Since then, forty orders exist whose messages never arrived, and the log of the shop has forty warnings "unknown transaction, ignored".</summary>

*Which way did it go?* Neither. The broker has forgotten. It had said yes to forty halves, and the backup is from before those promises. When the shop came to commit them, the broker knew nothing, and the library took that for "done already". A restore makes a participant break its word without knowing it. After every restore of a participant, go through the coordinator's decisions since the time of the backup, and send again what was decided. And turn that warning into an alarm.

</details>

<details class="check" markdown="1">
<summary>A transfer service tells the customer "failed, please try again" whenever a call to one of the two banks times out. Some customers have sent the same money twice.</summary>

Look at *which* call timed out. Before the decision is written, "failed" is true: nothing has been decided, and the cleaner will roll back what is prepared. After the decision, the transfer has happened, whatever the calls behind it do. They only carry the news, and the cleaner will carry it if the service doesn't. So the answer to the customer comes from the decision and not from the last call: "done" if it says commit, also when the second bank hasn't heard yet. And give each transfer a name that the customer's second try carries again, so that a repeat is found.

</details>

<details class="check" markdown="1">
<summary>The disk of a database grows by a few gigabytes every week, although the amount of data stays the same. The sweeper runs every night and frees almost nothing. Nobody has changed anything since March.</summary>

Ask the database for its prepared transactions, with their age: `SELECT gid, prepared FROM pg_prepared_xacts`. One from March is enough. A half that everybody has forgotten keeps its locks, and it keeps the sweeper from removing any row version that was still in use when it began, in every table. Nothing fails, so nobody looks. Find its decision and end it as decided. If no decision exists and no other participant knows the name, nobody can have committed, and it can be rolled back. Then put an alarm on the age of the oldest prepared transaction, with a limit of minutes.

</details>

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
- **Deadlocks that nobody sees.** Two transfers in opposite directions can lock each other out, each holding one shard. Neither shard sees a [circle](/distributed-systems/concurrency/locks-and-deadlock/). So waiting for a lock needs a time limit, and that is allowed as long as you have not voted.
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
<summary>A coordinator crashes after writing "commit" to its disk and before sending anything. Shard 1 and shard 2 have both voted yes. A customer looks at Alice's balance on shard 1, and then wants to withdraw money. What happens, and for how long?</summary>
<p>The balance is shown at once, and it is the old one, because a reader gets the last committed version. The withdrawal waits for the lock on Alice's row. That lasts until the coordinator restarts, finds "commit" in its log and sends it again. Asking shard 2 does not help, because both have voted yes and neither has heard a decision. If the coordinator's disk is gone, somebody has to end it by hand, and in the same way on both shards.</p>
</details>

<details class="check">
<summary>A transfer touches three shards. Each one independently has a 1% chance of voting no. Roughly how often does the transfer abort, and what does that say about transactions that span many participants?</summary>
<p>It commits only if all three say yes: 0.99 × 0.99 × 0.99 is about 0.97, so about 3% abort. With 20 participants it would be about 18%. Unanimity makes every extra participant another way to fail, which is why systems work hard to keep transactions on as few shards as possible.</p>
</details>

<details class="check">
<summary>The coordinator is silent. You are prepared, and shard 3 tells you that it has aborted. What do you do, and why can that not be wrong?</summary>
<p>Abort, and free your locks. Shard 3 has aborted because it voted no, or because it heard "abort". In both cases, nobody can have been told to commit, now or later.</p>
</details>

<details class="check">
<summary>A shop wants to use two-phase commit between its own database and a payment company. What do you say?</summary>
<p>That the company would have to promise something and then hold it until your coordinator is back, for hours if need be. It won't do that for every shop in the world. What it may offer is a reservation that ends after some days. Use that, or book first and refund if something goes wrong. That is a saga.</p>
</details>
