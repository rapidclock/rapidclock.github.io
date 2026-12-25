---
title: Leader and Follower Replication
description: Keep copies of your data on several machines by sending every change through one leader. Covers synchronous and asynchronous replication, replication lag, failover, and the ways failover goes wrong.
kind: concept
level: Beginner
time: 80 min
prereqs:
  - /distributed-systems/foundations/retries-and-idempotency/
next:
  - /distributed-systems/replication/consistency-models/
  - /distributed-systems/scaling/partitioning/
papers:
  - vanrenesse-2004
---

## The problem

Your database lives on one server. If its disk dies, the data is gone. If it reboots, the application is down. If reads pile up, there is nowhere to send them.

The cure is to keep the same data on several machines. Each copy, and the machine that holds it, is called a **replica**. Copying data that never changes is easy. The whole difficulty of **replication** is keeping the copies the same while the data keeps changing and machines keep failing.

## Building the idea

### Step 1: One writer, many copies

Pick one machine to be the **leader**. All writes go to it. The leader records each change in an ordered **log** and sends that log to the other machines, the **followers**. Each follower applies the same changes in the same order.

Same starting point, same changes, same order: the copies end up identical. Reads can go to any copy.

### Step 2: When do you tell the client "done"?

- **Synchronous.** The leader waits until followers confirm they have the change, then answers. Nothing acknowledged is ever lost. But writes are as slow as the slowest follower, and one dead follower blocks every write.
- **Asynchronous.** The leader answers at once and ships the change in the background. Fast, and unaffected by slow followers. But if the leader dies, recent writes that were acknowledged may exist nowhere else.
- **Semi-synchronous.** Wait for one follower, not all. One other copy is always current. This is the common middle ground.

Which one? Any one that answers. Do not name a fixed follower to wait for, or its death stops every write, exactly as if you waited for all. After a crash you look for the follower with the longest log, and that one has everything that was ever confirmed. As long as there is only one leader, a write can only be lost if the leader and that follower are both lost at the same time. That is less rare than it sounds. The follower that answers first is the one next door, in the same room, on the same power supply. A fire or a power cut takes both. So if a write must survive that, one of the copies that you wait for has to stand somewhere else. (What happens with two leaders is the subject of Step 5.)

### Step 3: Followers lag, and readers notice

With asynchronous shipping, a follower is always slightly behind. Usually by milliseconds. Under load, by seconds or minutes. Reading from followers then produces oddities:

- **You don't see your own write.** You post a comment, the page reloads from a follower, and the comment is missing.
- **Time goes backwards.** One read hits an up-to-date follower and the next hits a lagging one. A comment appears, then disappears.

There are three cures, and they do not all help against both. In the log every entry has a **position**: 1, 2, 3 and so on. The third cure uses it.

| Cure | Own write missing? | Time goes backwards? | What it costs |
| --- | --- | --- | --- |
| **Pin** each user to one follower | Still happens | Cured | Nothing, until that follower dies |
| **Read your own from the leader**: for some seconds after you wrote something, or always for your own profile | Cured | Cured for your own things | The leader gets some of the reads back |
| **Remember the position**: "ok, that was entry 48,121". The next read says "at least 48,121, please", and a follower that is not there yet waits, or sends you on | Cured | Cured, if you also remember the position of what you have *read* | The number has to travel with the user, in a cookie or a session |

You will measure this in Build 5. Pinning is the cure that people reach for first. It does nothing against a missing comment. Whoever is pinned to a slow follower misses it on every look.

### Step 4: The leader dies

**Failover** has three parts:

1. **Detect.** Followers stop hearing from the leader for some timeout.
2. **Promote.** Choose the follower with the most complete log as the new leader.
3. **Redirect.** Tell clients and the other followers where the leader now is.

How do the clients find the new one? There are three usual ways. A name such as `db.internal` always points to the leader, and failover changes where it points. Or a small program stands in front of the database, a **proxy**, and asks every machine again and again "are you the leader?". Or every client has the list of all machines and asks around itself. In all three ways some clients will talk to the wrong machine for a few seconds. So a follower must *refuse* writes, and not try to be helpful.

And what if the old leader comes back? It has to come back as a follower. Its log may hold entries that it never sent to anybody, and the new leader has written other things in the meantime. So the old one goes back to the last entry that both logs share, throws away the rest, and copies from there. What it throws away may include writes that a client was told were safe. A careful system puts them into a file, so that a person can look at them. [What that person does with each entry](#what-did-the-old-leader-promise-that-the-new-one-has-never-heard-of) is further down.

### Step 5: How failover goes wrong

- **Lost writes.** With asynchronous replication, the new leader may be missing the old leader's last writes. Clients were told those writes succeeded. And everything that counts falls back with them. If the last order was number 1,020 and the new leader knows only 1,000, it hands out 1,001 a second time. Two customers then have the same order number, and the first sign of it may come days later.
- **Split brain.** The old leader was not dead, only slow or cut off. It comes back still believing it is the leader. Now two machines accept writes and the copies diverge.
- **False alarms.** A timeout is a guess. A short one triggers failovers during every network hiccup. A long one means long outages.

### Step 6: Shut out the old leader

The old leader does not know that it is old. Nobody can tell it, because the network between you and it is broken. So the *others* must stop listening to it, and it must be able to *notice*. That takes two things together.

**A number that only goes up.** Every time a leader is chosen, the number goes up by one. It is called the **epoch**. The leader puts it on everything it sends. A follower remembers the highest epoch it has seen, and refuses anything with a lower one. When the old leader returns with epoch 1 and the followers are at 2, they turn it away.

**Waiting for a majority.** The number alone is not enough. A leader that says "ok" without waiting for anybody will never find out that it was refused. A leader that waits for *one* follower can still be fooled, if that one follower has not heard of the new leader either. So the leader waits until **more than half of all machines**, itself included, have the entry. The new leader was also chosen by more than half. Two groups of more than half always share at least one machine, and that machine has seen the higher number. The old leader can no longer finish a single write.

With three machines this is the same as "wait for one follower" from Step 2: the leader and one follower are two of three. With five machines it is not. One follower makes two of five, and a majority needs three.

```text
five machines:       a    b    c    d    e
old leader a, epoch 1, reaches c:             a and c. Two of five, no "ok"
new leader b, epoch 2, reaches d and e:       b, d and e. Three of five, "ok"
```

**The voters look at the logs.** Number and majority stop the old leader *after* the choice. They don't protect what it finished *before*. Suppose that `a` had three of five for a write, and said "ok", rightly, because at that moment it was the leader. If the machines then choose a new leader that has never seen this write, it is gone, although it was confirmed. So a machine gives its vote only to somebody whose log is at least as far as its own. Nobody may lead who is missing something that a voter has. The last point of [Check it](#check-it) plays this through.

**And with one main database and one copy?** That is what most teams have, often with a small watchdog program that makes the copy the main database when the main one has been silent for three seconds. The watchdog can't tell "dead" from "I can't reach it", and so one day both databases take orders, each from a part of the shops. Ten seconds in place of three make that rarer, and every real failure longer. It stays possible.

Count, and you see why. More than half of two machines is two. With two machines, you can either stand still as soon as one is missing, or risk two leaders. There is no third choice, so you need a *third machine*, in a third place. It doesn't have to hold the data. It holds one small fact, "who leads, in which epoch", and it has a vote. Then the three parts from above fit this setup, too:

- The main database may take writes only while it holds a permission with a time limit, a [lease](/distributed-systems/consensus/locks-and-leases/), that it renews at the third place. If it is cut off, the permission runs out, and it stops by itself.
- The watchdog may *propose* a new leader. Two of the three decide.
- The copy takes over only when it has everything that was confirmed, and the shops turn away a database with a lower epoch.

You don't write this yourself. Programs such as etcd keep that small fact on three machines, and tools such as Patroni use them to run PostgreSQL in exactly this way.

One question is left. Who decides that b is the new leader, and what if d is chosen at the same moment? The machines have to **agree**. How a group of machines agrees on one fact, despite failures, is called [consensus](/distributed-systems/consensus/the-problem/), and it has a stage of this track to itself. You have just met its two main ideas, the number and the majority.

### Step 7: Several leaders at once

One leader is one place. If your users live in Europe and in America, half of them wait for a trip across the ocean on every write. And if the cable breaks, half of them cannot write at all.

So some systems have a leader in each region, and each leader sends its changes to the others. This is called **multi-leader** replication. A calendar on your phone works like that too: the phone is a leader that is often offline.

The price is that two leaders can change the same thing at the same moment, and nobody has put the changes in an order. You need [a way to notice it](/distributed-systems/time/vector-clocks/) and a way to [merge](/distributed-systems/replication/crdts/). Before you go there, try the simpler design: give every record a **home**. The account of a customer in Berlin is only ever changed in Europe, and America sends such writes over. Then there are two leaders, and still only one for each record.

### Step 8: A variation worth knowing

**Chain replication** arranges the copies in a line. Writes enter at the head and pass down the chain. Reads are served by the tail, which only ever holds changes every node has seen. So a read always returns the newest confirmed value, and the logic stays simple. The cost is a write latency that grows with the chain.

### Step 9: The wrong command is copied, too

Somebody wants to delete customer 17, and presses Enter too early: `DELETE FROM customers`. The leader deletes all of them. Less than a second later, so have the followers. They do what they are there for. How should they know that it wasn't meant like this?

Copies help when a *machine* breaks. When a *command* was wrong, you need something from before: a **backup**. It is from last night, so you also need the log of everything that has happened since then. Load the backup onto a new machine. Then play the log up to the moment just before the mistake, and stop. This is called **point-in-time recovery**, and [further down](#at-work-back-to-1609), you do it with a real database.

Two numbers tell you how good a backup is:

- **How much is lost?** If the log is saved to another place every five minutes, then it's the last five minutes.
- **How long does it take?** For a large database, it may be hours. If nobody has ever tried it, nobody knows this number. And nobody knows whether it works at all.

In January 2017, an engineer at GitLab deleted the data of the main database, in the belief that it was another machine. 4.5 of 300 gigabytes were left. Then it turned out that the nightly backups had been failing, and that nobody had noticed. What saved the company was a copy that somebody had made by hand, [six hours earlier](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/). The changes of these six hours were gone.

So let a program load last night's backup onto an empty machine, once a week, and count the customers. And keep the backup where nobody can delete it with the same password as the database.

## What people get wrong

- **"Ok" means the data is safe.** It means whatever the replication mode says it means. With asynchronous shipping, "ok" is a statement about one machine's disk.
- **"Replication is a backup."** A replica faithfully copies everything, including the `DELETE` someone ran by mistake, within milliseconds. Backups protect against bad changes. Replicas protect against dead machines. You need both (Step 9).
- **"Read replicas are free capacity."** They move reads off the leader and hand the application stale data. Every read sent to a follower is a decision about how out of date an answer may be.
- **"Synchronous replication is the safe setting."** Waiting for *all* followers makes every write depend on every machine, so the system is less available than a single server. Waiting for one, or for a majority, is the setting people actually run.
- **"Failover is automatic, so it is solved."** Automatic failover acts on a timeout, and a timeout cannot tell dead from slow. Without agreement on who leads and a way to shut out the old leader, automation only makes split brain happen faster.
- **"The new leader has everything the old one had."** It has everything the old one *shipped*. The difference is exactly the acknowledged writes that asynchronous replication loses.

## Try it yourself

{% include viz.html type="replication" %}

A leader and two followers, each showing its log. A client sends numbered writes.

1. In **asynchronous** mode, send a few writes and watch the followers trail behind. Use the **lag** slider.
2. Read from a lagging follower right after a write. That is the missing-comment bug.
3. Press **Crash leader** while a follower is behind. See which acknowledged writes are gone after promotion.
4. Switch to **semi-synchronous** and repeat. Nothing acknowledged is lost.
5. Press **Revive old leader** without telling it about the failover. Two leaders, two histories.

## Build it by hand

You will build a leader with two followers as three Python lists, write five entries, kill the leader, and count which acknowledged writes survive. One parameter, how many followers the leader waits for, decides everything. Then you will measure the three cures for stale reads, and shut out an old leader.

### Build 1: Three logs

A replica's state here is only its log, the ordered list of writes it has stored. The leader has one and each follower has one.

```python
def scenario(wait_for: int) -> None:
    """wait_for is how many followers must confirm before the client hears ok."""
    leader: list[str] = []
    followers: dict[str, list[str]] = {"n2": [], "n3": []}
    lag = {"n2": 2, "n3": 3}  # how many entries each follower trails by when not waited for
    acknowledged: list[str] = []
```

`lag` says how many entries each follower trails by when the leader does not wait for it. `acknowledged` records every write the client was told had succeeded. That list is the promise we will hold the system to.

### Build 2: Write and replicate

For each write, the leader appends to its own log, then each follower copies the leader's log up to wherever its lag allows. Only then is the client told "ok".

```python
    for i in range(1, 6):
        entry = f"w{i}"
        leader.append(entry)
        for rank, (name, log) in enumerate(followers.items()):
            behind = 0 if rank < wait_for else lag[name]
            log[:] = leader[: max(0, len(leader) - behind)]
        acknowledged.append(entry)  # the client is told ok
```

The decision is in one line: `behind = 0 if rank < wait_for else lag[name]`. The first `wait_for` followers are **synchronous**: the leader waits for them, so they have everything. The rest are **asynchronous**: they catch up when they can. With `wait_for=0` nobody is waited for. (To keep the program short, it always waits for the same follower. A real leader waits for any one, see exercise 4.)

`log[:] = ...` replaces the contents of the follower's list in place, which stands in for the follower receiving and storing entries.

### Build 3: Fail over

The leader dies. Promote the follower with the longest log, then compare what the client was promised with what the new leader actually has.

```python
    # The leader's disk dies here. Promote the follower with the longest log.
    new_leader = max(followers, key=lambda name: len(followers[name]))
    lost = [w for w in acknowledged if w not in followers[new_leader]]
    mode = "asynchronous" if wait_for == 0 else f"wait for {wait_for} follower"
    print(f"{mode:20} new leader {new_leader} has {followers[new_leader]}, lost {lost}")
```

`lost` is the bug report: writes that were acknowledged and are now gone.

### Build 4: Run both modes

```python
scenario(wait_for=0)
scenario(wait_for=1)
```

With no waiting, the best follower was two entries behind, so two acknowledged writes vanish. Waiting for one follower costs latency on every write and loses nothing.

### Build 5: Which cure for which symptom?

Somebody saves a comment and looks at the page four times within the next second. Four followers serve the page, and they are 20, 80, 300 and 900 ms behind.

```python
import random


LAG = [20, 80, 300, 900]  # four followers, and how many ms each one is behind


def visit(cure: str, seed: int) -> tuple[bool, bool]:
    """Save a comment, then look at the page four times within a second."""
    rng = random.Random(seed)
    pinned = rng.choice(LAG)
    seen = []
    for time in sorted(rng.uniform(30, 1000) for _ in range(4)):
        lag = pinned if cure == "pin to one follower" else rng.choice(LAG)
        if cure == "read from the leader":
            lag = 0
        if cure == "remember the position":
            time = max(time, lag)  # the follower waits until it has the entry
        seen.append(time >= lag)
    missing = not all(seen)
    backwards = any(before and not after for before, after in zip(seen, seen[1:]))
    return missing, backwards
```

`seen` holds one answer per look at the page: is the comment there? If any look misses it, that is the first symptom. If it was there and then was not, that is the second.

```python
print("of 2000 visits:            own comment missing   there, then gone")
for cure in ("nothing", "pin to one follower", "read from the leader", "remember the position"):
    visits = [visit(cure, seed) for seed in range(2000)]
    missing, backwards = (sum(column) for column in zip(*visits))
    print(f"{cure:24} {missing:14} {backwards:18}")
```

Without a cure, three of four visits show the page without the new comment at least once. Pinning cures the jumping back and forth, as it should. But half of all visits still miss the comment at least once. If you are pinned to a slow follower, you miss it again and again, where before the next look might have reached a quicker one.

(`zip(*visits)` turns the list of pairs into two columns: all the first answers, and all the second ones.)

### Build 6: Shut out the old leader

Now five machines, each with an epoch and a log.

```python
class Replica:
    def __init__(self) -> None:
        self.epoch = 1
        self.log: list[str] = []

    def receive(self, epoch: int, log: list[str]) -> bool:
        """A leader sends its log. A leader from an older epoch is refused."""
        if epoch < self.epoch:
            return False
        self.epoch, self.log = epoch, list(log)
        return True
```

`write` is the leader's side. It counts who has the entry, itself included, and says "ok" only if that is enough.

```python
def write(leader: Replica, reachable: list[Replica], entry: str, needed: int) -> bool:
    """May the client be told ok? The leader itself counts as one."""
    leader.log.append(entry)
    have_it = 1 + sum(r.receive(leader.epoch, leader.log) for r in reachable)
    return have_it >= needed
```

Then the accident. The network breaks in two. The old leader `a` still reaches `c`. On the other side `b`, `d` and `e` choose `b`, so these three know epoch 2. Both sides have clients.

```python
def split_brain(needed: int) -> None:
    a, b, c, d, e = (Replica() for _ in range(5))
    # a leads. The network breaks: a and c here, b, d and e there.
    for voter in (b, d, e):  # three of five make b the leader
        voter.epoch = 2
    old_ok = write(a, [c], "old", needed)
    new_ok = write(b, [d, e], "new", needed)
    write(b, [a, c, d, e], "later", needed)  # the network is back
    lost = [w for w, ok in (("old", old_ok), ("new", new_ok)) if ok and w not in b.log]
    print(f"needs {needed} of 5: old leader says ok: {old_ok!s:5} confirmed and lost: {lost}")
```

```python
for needed in (1, 2, 3):
    split_brain(needed)
```

With 1 or 2 the old leader confirms a write that nobody will ever see again. With 3 of 5 it cannot, and its client gets an error, which is the honest answer. Look at the epoch check in `receive` as well: when the network is back, `b` with its higher number overwrites what `a` and `c` had. Without the number, the last one to speak would win.

### Check it

- `wait_for=0` must lose `w4` and `w5`. `wait_for=1` must lose nothing.
- Break it on purpose: promote the follower with the *shortest* log. More writes are lost, and even `wait_for=1` now loses data. Choosing which follower to promote is part of the protocol, not an operational detail.
- In Build 6, only the last line may show an empty list. Then let the old leader reach `[c, d]` in place of `[c]`. The last line does not change: `d` has taken part in the choice, so it knows epoch 2 and refuses. Now take the two lines of the epoch check out of `receive`, and run it again. The last line says "ok: True", and "old" is confirmed and lost. That is what the number is for.
- Now move the line with `old_ok` above the choice, still with `[c, d]`. `a` has three of five, says ok, and rightly so, because at that moment it *is* the leader. Then `b` is chosen, and "old" is lost. The numbers cannot help here. The choice was wrong: `b` took over although `d` held an entry that `b` had never seen. So the voters must also look at the logs. Nobody may lead who is missing something that a voter has.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Followers that pull.** Real followers are not pushed. They ask the leader for "everything after position 2". Write a class with a log and a method `pull_from(leader)`. Let n3 pull only one entry on every second write. (After five writes n3 has 2 entries. One pull brings the other 3, and the logs are equal)
2. **Read your writes.** Write a client that remembers the position of its last write and does not accept an answer from a copy that is behind it. Alice writes five times, and Bob never. The copies are at 2 and 3. (Bob gets `c2` from the first copy. Alice is sent on twice and gets `c5` from the leader)
3. **The old leader comes back.** Its log is `w1 w2 w3 w4 w5`. The new leader has `w1 w2 w3 x4 x5 x6`. Write the function that decides what the old leader keeps and what it must put aside. (It puts aside `w4` and `w5`)
4. **Any one, not a fixed one.** The first follower is dead. How many of five writes are confirmed if the leader waits for that one, and how many if it waits for any one? What does this change about the choice of the next leader? (0 and 5. You have to ask all of them before you choose)
5. **Two web servers.** Take the `Router` from [At work](#at-work-reads-after-writes). Alice's write goes through web server 1, and the next request reaches web server 2, which has a `Router` of its own. Where does it send her? Repair it without letting the two servers talk to each other. (To a follower, so she misses her comment. With the time of her last write in a cookie, to the leader)

<details class="check" markdown="1">
<summary>Solution 1: followers that pull</summary>

```python
class Copy:
    def __init__(self) -> None:
        self.log: list[str] = []

    def entries_after(self, position: int) -> list[str]:
        return self.log[position:]

    def pull_from(self, leader: "Copy", at_most: int | None = None) -> int:
        """Ask for everything after my own position. Returns how many came."""
        new = leader.entries_after(len(self.log))[:at_most]
        self.log.extend(new)
        return len(new)


if __name__ == "__main__":
    leader, n2, n3 = Copy(), Copy(), Copy()
    for i in range(1, 6):
        leader.log.append(f"w{i}")
        n2.pull_from(leader)
        if i % 2 == 0:
            n3.pull_from(leader, at_most=1)  # slow
    print("leader", len(leader.log), " n2", len(n2.log), " n3", len(n3.log))
    print("n3 catches up on", n3.pull_from(leader), "entries")
    print("equal:", n3.log == leader.log)
```

```text
leader 5  n2 5  n3 2
n3 catches up on 3 entries
equal: True
```

The follower's position is the length of its own log, and it is the only thing the two have to talk about. A follower that was switched off for an hour needs no special treatment. It asks for everything after its position, like always. PostgreSQL, MySQL and Kafka work like this.

</details>

<details class="check" markdown="1">
<summary>Solution 2: read your writes</summary>

```python
class Client:
    def __init__(self, leader: list[str]) -> None:
        self.leader, self.position = leader, 0

    def write(self, value: str) -> None:
        self.leader.append(value)
        self.position = len(self.leader)

    def read(self, copies: dict[str, list[str]]) -> str:
        for name, log in copies.items():
            if len(log) >= self.position:
                self.position = len(log)  # from now on, nothing older than this
                return f"{name} answers {log[-1]}"
            print(f"  {name} is at {len(log)}, I need {self.position}")
        self.position = len(self.leader)
        return f"the leader answers {self.leader[-1]}"


if __name__ == "__main__":
    log = []
    alice, bob = Client(log), Client(log)
    for i in range(1, 6):
        alice.write(f"c{i}")
    copies = {"n3": log[:2], "n2": log[:3]}
    print("bob: ", bob.read(copies))
    print("alice:", alice.read(copies))
```

```text
bob:  n3 answers c2
  n3 is at 2, I need 5
  n2 is at 3, I need 5
alice: the leader answers c5
```

Bob has written nothing, so any copy is good enough for him. Alice needs position 5. Both followers are behind, and she ends up at the leader.

The lines that set the position on a *read* cure the second symptom. Bob has now seen entry 2, and no later read will show him less than that. Don't forget the second of them, for an answer from the leader. Without it, Bob reads `c5` there, and may get `c3` from a follower a moment later.

</details>

<details class="check" markdown="1">
<summary>Solution 3: the old leader comes back</summary>

```python
def rejoin(old: list[str], new: list[str]) -> tuple[list[str], list[str]]:
    """Returns the log it goes on with, and the entries it has to give up."""
    same = 0
    while same < min(len(old), len(new)) and old[same] == new[same]:
        same += 1
    return list(new), old[same:]


if __name__ == "__main__":
    old = ["w1", "w2", "w3", "w4", "w5"]
    new = ["w1", "w2", "w3", "x4", "x5", "x6"]
    log, set_aside = rejoin(old, new)
    print("goes on with ", log)
    print("puts aside   ", set_aside)
```

```text
goes on with  ['w1', 'w2', 'w3', 'x4', 'x5', 'x6']
puts aside    ['w4', 'w5']
```

The two logs are alike up to `w3`. After that, both have an entry number 4, and they are different entries. So the length of a log is not enough to compare two logs. You have to know *where they part*. Raft, later in this track, solves this by writing the epoch next to every entry.

`w4` and `w5` were confirmed to a client. MongoDB writes such entries into a file and calls it a rollback. Somebody has to read that file. After its accident in 2018, GitHub had such a list too, and had to find out for each write whether it could still be applied or whether a customer had to be told.

</details>

<details class="check" markdown="1">
<summary>Solution 4: any one, not a fixed one</summary>

```python
def confirmed(answers: dict[str, bool], rule: str) -> bool:
    if rule == "n2 must answer":
        return answers["n2"]
    return any(answers.values())


if __name__ == "__main__":
    n2_is_dead = {"n2": False, "n3": True}
    for rule in ("n2 must answer", "any one must answer"):
        ok = sum(confirmed(n2_is_dead, rule) for _ in range(5))
        print(f"{rule:20} {ok} of 5 writes are confirmed")
```

```text
n2 must answer       0 of 5 writes are confirmed
any one must answer  5 of 5 writes are confirmed
```

And after a crash of the leader? With "any one" you do not know beforehand who has everything. It may be n2 for one write and n3 for the next. But one follower received its entries in order, like all the others, so the one with the longest log has all the earlier entries too. You have to ask *every* follower that could have the longest log before you promote one. If one of them does not answer, you cannot be sure.

</details>

<details class="check" markdown="1">
<summary>Solution 5: two web servers</summary>

```python
import time


class CookieRouter:
    """Remembers nothing itself. What it needs travels with the user."""

    def for_write(self, cookie: dict[str, str]) -> str:
        cookie["last_write"] = str(time.time())
        return "leader"

    def for_read(self, cookie: dict[str, str]) -> str:
        last_write = float(cookie.get("last_write", 0))
        return "leader" if time.time() - last_write < 5 else "follower"


if __name__ == "__main__":
    web1, web2 = CookieRouter(), CookieRouter()
    alices_browser: dict[str, str] = {}
    bobs_browser: dict[str, str] = {}
    print("web1, Alice writes:", web1.for_write(alices_browser))
    print("web2, Alice reads: ", web2.for_read(alices_browser))
    print("web2, Bob reads:   ", web2.for_read(bobs_browser))
```

```text
web1, Alice writes: leader
web2, Alice reads:  leader
web2, Bob reads:    follower
```

The browser sends the cookie along with every request, so it doesn't matter which server gets it. Here the time of day is right, although it can be wrong: two machines have to compare, so the monotonic clock is of no use, and a clock that is off by a second only makes the five seconds a little shorter or longer. Put the *position* of the write into the cookie, and you need no clock at all.

</details>

## In code

Five writes are acknowledged to the client, then the leader's disk dies and the most up-to-date follower is promoted.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
leader, on write(change):
    append change to my log
    send change to every follower
    wait for `wait_for` followers to confirm     (0 = asynchronous)
    reply "ok" to the client

failover:
    new leader = follower with the longest log
    lost = acknowledged writes missing from its log
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random


def scenario(wait_for: int) -> None:
    """wait_for is how many followers must confirm before the client hears ok."""
    leader: list[str] = []
    followers: dict[str, list[str]] = {"n2": [], "n3": []}
    lag = {"n2": 2, "n3": 3}  # how many entries each follower trails by when not waited for
    acknowledged: list[str] = []

    for i in range(1, 6):
        entry = f"w{i}"
        leader.append(entry)
        for rank, (name, log) in enumerate(followers.items()):
            behind = 0 if rank < wait_for else lag[name]
            log[:] = leader[: max(0, len(leader) - behind)]
        acknowledged.append(entry)  # the client is told ok

    # The leader's disk dies here. Promote the follower with the longest log.
    new_leader = max(followers, key=lambda name: len(followers[name]))
    lost = [w for w in acknowledged if w not in followers[new_leader]]
    mode = "asynchronous" if wait_for == 0 else f"wait for {wait_for} follower"
    print(f"{mode:20} new leader {new_leader} has {followers[new_leader]}, lost {lost}")


LAG = [20, 80, 300, 900]  # four followers, and how many ms each one is behind


def visit(cure: str, seed: int) -> tuple[bool, bool]:
    """Save a comment, then look at the page four times within a second."""
    rng = random.Random(seed)
    pinned = rng.choice(LAG)
    seen = []
    for time in sorted(rng.uniform(30, 1000) for _ in range(4)):
        lag = pinned if cure == "pin to one follower" else rng.choice(LAG)
        if cure == "read from the leader":
            lag = 0
        if cure == "remember the position":
            time = max(time, lag)  # the follower waits until it has the entry
        seen.append(time >= lag)
    missing = not all(seen)
    backwards = any(before and not after for before, after in zip(seen, seen[1:]))
    return missing, backwards


class Replica:
    def __init__(self) -> None:
        self.epoch = 1
        self.log: list[str] = []

    def receive(self, epoch: int, log: list[str]) -> bool:
        """A leader sends its log. A leader from an older epoch is refused."""
        if epoch < self.epoch:
            return False
        self.epoch, self.log = epoch, list(log)
        return True


def write(leader: Replica, reachable: list[Replica], entry: str, needed: int) -> bool:
    """May the client be told ok? The leader itself counts as one."""
    leader.log.append(entry)
    have_it = 1 + sum(r.receive(leader.epoch, leader.log) for r in reachable)
    return have_it >= needed


def split_brain(needed: int) -> None:
    a, b, c, d, e = (Replica() for _ in range(5))
    # a leads. The network breaks: a and c here, b, d and e there.
    for voter in (b, d, e):  # three of five make b the leader
        voter.epoch = 2
    old_ok = write(a, [c], "old", needed)
    new_ok = write(b, [d, e], "new", needed)
    write(b, [a, c, d, e], "later", needed)  # the network is back
    lost = [w for w, ok in (("old", old_ok), ("new", new_ok)) if ok and w not in b.log]
    print(f"needs {needed} of 5: old leader says ok: {old_ok!s:5} confirmed and lost: {lost}")


if __name__ == "__main__":
    scenario(wait_for=0)
    scenario(wait_for=1)

    print("of 2000 visits:            own comment missing   there, then gone")
    for cure in ("nothing", "pin to one follower", "read from the leader", "remember the position"):
        visits = [visit(cure, seed) for seed in range(2000)]
        missing, backwards = (sum(column) for column in zip(*visits))
        print(f"{cure:24} {missing:14} {backwards:18}")

    for needed in (1, 2, 3):
        split_brain(needed)
```

</div>
</div>

Output:

```text
asynchronous         new leader n2 has ['w1', 'w2', 'w3'], lost ['w4', 'w5']
wait for 1 follower  new leader n2 has ['w1', 'w2', 'w3', 'w4', 'w5'], lost []
of 2000 visits:            own comment missing   there, then gone
nothing                            1550                874
pin to one follower                 956                  0
read from the leader                  0                  0
remember the position                 0                  0
needs 1 of 5: old leader says ok: True  confirmed and lost: ['old']
needs 2 of 5: old leader says ok: True  confirmed and lost: ['old']
needs 3 of 5: old leader says ok: False confirmed and lost: []
```

## At work: reads after writes

In your own program, the cure usually sits in one small place: the code that decides which database connection a query gets. Here it is with the second cure. Everybody reads from the followers, except those who have just written something.

```python
import time
from collections.abc import Callable


class Router:
    """Decides which copy a query goes to."""

    def __init__(self, stick: float = 5.0, clock: Callable[[], float] = time.monotonic) -> None:
        self.stick, self.clock = stick, clock
        self.last_write: dict[str, float] = {}

    def for_write(self, user: str) -> str:
        self.last_write[user] = self.clock()
        return "leader"

    def for_read(self, user: str, before_a_write: bool = False) -> str:
        just_wrote = self.clock() - self.last_write.get(user, float("-inf")) < self.stick
        return "leader" if before_a_write or just_wrote else "follower"


if __name__ == "__main__":
    now = [100.0]
    router = Router(clock=lambda: now[0])
    print("alice reads:                    ", router.for_read("alice"))
    print("alice saves a comment:          ", router.for_write("alice"))
    now[0] += 1
    print("alice reloads the page:         ", router.for_read("alice"))
    print("bob reloads the page:           ", router.for_read("bob"))
    now[0] += 10
    print("alice reads, ten seconds later: ", router.for_read("alice"))
    print("bob reads his balance to pay:   ", router.for_read("bob", before_a_write=True))
```

```text
alice reads:                     follower
alice saves a comment:           leader
alice reloads the page:          leader
bob reloads the page:            follower
alice reads, ten seconds later:  follower
bob reads his balance to pay:    leader
```

The five seconds are a guess about the lag. They hold only while every follower is less than five seconds behind, so the lag has to be on a screen, and a follower that is further behind should get no reads at all.

Web frameworks have this built in. Ruby on Rails, for example, sends a user's reads to the leader for two seconds after a write, unless you choose another time. With several web servers, `last_write` has to travel with the user, in the session or in a cookie, because the next request may reach another server.

The last line of the program is the rule that is forgotten most often. **Never base a write on a read from a follower.** "Read the balance, subtract 50, write it back" needs the newest balance. Take it from the leader, or let the write check a version, as on the page about [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/).

Now decide for these six.

{% include drill.html id="ds-lag-where" %}

And this is what the settings of this page are called when you meet them:

| System | "Wait for one more" or "for a majority" |
| --- | --- |
| PostgreSQL | `synchronous_standby_names = 'ANY 1 (n2, n3)'`. Without it, it waits for nobody. |
| MySQL | the "semisynchronous replication" plugin |
| MongoDB | `writeConcern: { w: "majority" }`, the default since version 5 |
| Kafka | the producer sends with `acks=all`, and the topic has `min.insync.replicas=2` |
| Redis | `WAIT 1 100` after a write: wait for one replica, but at most 100 ms. It only tells you how many have it, and takes nothing back. |

Whatever you use, put the lag of every follower on a screen, in seconds, and let it raise an alarm. Every cure of Step 3 gets worse with it, and so does the pile of writes that a crash would cost you.

## At work: back to 16:09

It is 16:20, and three machines agree that there is only one customer. This program gets the others back:

```python
import sqlite3


class Shop:
    """A leader, two copies, and the log of all changes, each one with its time."""

    def __init__(self):
        self.machines = [sqlite3.connect(":memory:", isolation_level=None) for _ in range(3)]
        self.log = []

    def change(self, time, command, *values):
        self.log.append((time, command, values))
        for machine in self.machines:
            machine.execute(command, values)


def count(machine):
    return machine.execute("SELECT count(*) FROM customers").fetchone()[0]


def back_to(time, backup, position, log):
    """A new machine gets last night's backup, and then the log up to this time."""
    machine = sqlite3.connect(":memory:", isolation_level=None)
    backup.backup(machine)
    for when, command, values in log[position:]:
        if when >= time:
            break
        machine.execute(command, values)
    return machine


if __name__ == "__main__":
    shop, new = Shop(), "INSERT INTO customers VALUES (?, ?)"
    shop.change("00:00", "CREATE TABLE customers (id INTEGER PRIMARY KEY, city TEXT)")
    for number in range(1, 1_001):
        shop.change("00:00", new, number, "Berlin")

    backup, position = sqlite3.connect(":memory:", isolation_level=None), len(shop.log)
    shop.machines[0].backup(backup)  # at two in the morning, onto another machine

    shop.change("09:30", new, 1_001, "Zurich")
    shop.change("11:15", "UPDATE customers SET city = 'Rome' WHERE id = 4")
    shop.change("14:40", new, 1_002, "Oslo")
    print("16:09", [count(machine) for machine in shop.machines])
    shop.change("16:10", "DELETE FROM customers")  # it was meant to end with: WHERE id = 17
    shop.change("16:12", new, 1_003, "Paris")
    print("16:20", [count(machine) for machine in shop.machines])

    old = back_to("16:10", backup, position, shop.log)
    print("on the new machine, just before 16:10:", count(old))
    missing = old.execute("SELECT * FROM customers WHERE id <> 17").fetchall()
    for customer in missing:
        shop.change("16:45", "INSERT OR IGNORE INTO customers VALUES (?, ?)", *customer)
    print("16:45", [count(machine) for machine in shop.machines])
    for number in (4, 17, 1_002, 1_003):
        row = shop.machines[1].execute("SELECT city FROM customers WHERE id = ?", [number])
        print(f"  customer {number}:", *(row.fetchone() or ["not there"]))
```

Output:

```text
16:09 [1002, 1002, 1002]
16:20 [1, 1, 1]
on the new machine, just before 16:10: 1002
16:45 [1002, 1002, 1002]
  customer 4: Rome
  customer 17: not there
  customer 1002: Oslo
  customer 1003: Paris
```

- **It works on a new machine.** The real one goes on. While you were looking for the backup, a customer from Paris has signed up. If you put everything back to 16:09, this one is lost.
- **So only what is missing comes back.** `INSERT OR IGNORE` leaves those alone who are there. And customer 17 stays away, because that was the wish in the first place.
- **The moves of the day are there.** Customer 4 has gone from Berlin to Rome at 11:15. Last night's backup alone doesn't know that. It is in the log.

In PostgreSQL, the log is called WAL. You let the server copy it to another place all the time (`archive_command`), and when you restore, `recovery_target_time` says where to stop. If you rent your database in a cloud, there is a button for it. Press it once before you need it, and look at the clock.

There is one more trick. A follower can be told to stay behind on purpose, for example by an hour (`recovery_min_apply_delay`). If somebody notices the mistake within this hour, the data is still there, and nothing has to be loaded at all.

## Carry it through: the reads move

This is practice in [carrying a repair through](/distributed-systems/foundations/carrying-it-through/). The repair comes from this page. The work is in the three looks.

> A forum. One database does everything, and at eight in the evening it is at its limit, with 4,000 reads and 200 writes a second. Two more machines have been bought. From Monday they are followers, and the reads go to them through the `Router` from [above](#at-work-reads-after-writes): after a write, a user's reads stay on the leader for five seconds. Somebody who has just written loads about one page a second.

**The repair is decided.** Write down what each of the three looks finds. One of them finds less than usual, and two sums are waiting. Then open the boxes.

<details class="check" markdown="1">
<summary>What is here already?</summary>

**What is already wrong?** Nothing. No row is false, and nothing has to be marked. You know that because you asked.

**What can't I change, at least not by Monday?** The code that is there. The `Router` knows who has written in the last five seconds. It doesn't know which reads are the first half of a write. "Read the number of posts, add one, write it back" is somewhere in the old code, perhaps in 300 places, and nobody has a list. Each of them will read from a follower on Monday, and will write a number that is a few posts behind.

So don't look for the 300 places. Change the default, in the one place where connections are given out: **whoever has a transaction open reads from the leader.** Then a forgotten place is slow, and not wrong.

And who else reads? The search index, the nightly report, the app. Each of them is a reader that never writes, so it will never be "stuck" to the leader. That is fine for the report. Ask for each of the others whether it shows people their own posts.

</details>

<details class="check" markdown="1">
<summary>How do I get there?</summary>

**A new follower knows nothing.** It begins with a copy from last night and then reads the leader's log until it has caught up. On the page about [carrying it through](/distributed-systems/foundations/carrying-it-through/) this was the empty table of keys: something new that has to know the past is filled from the past, before anybody trusts it. So the first step ends with a number, "lag under one second", and not with "the machine is running".

**Then a little at a time.** The share of reads that go to the followers is one number in the settings: 1%, then 10%, then half, then all. After each step, look at the lag and at the complaints for an hour.

**And the way back?** Set the number to 0, and all reads are on the leader again. Now look at the clock. At eight in the evening the leader can't carry them, which is why you are doing all this. So the way back exists in the morning and not in the evening. Take each step in the morning, and decide before the evening whether it stays.

</details>

<details class="check" markdown="1">
<summary>What happens to it at work?</summary>

**What does it lean on?** "The lag stays under five seconds." On a good day it is 20 ms. Then somebody loads 2 million rows at once, and for two minutes the followers are two minutes behind. A user posts, waits six seconds, reloads, and the post is gone. Some post it again. Five seconds were a guess about the lag, and nobody watches the guess. So the lag of each follower goes on a screen and raises an alarm. And a follower that is more than a few seconds behind gets no reads until it has caught up. The cure without a guess is the third row of the table in [Step 3](#step-3-followers-lag-and-readers-notice): the user carries the position.

**The first sum: what stays on the leader?** Everybody who writes then reads from the leader for five seconds. If such a user loads one page a second, 200 writes a second keep 200 × 5 = 1,000 reads a second on the leader. So it goes from 4,000 reads to 1,000, and the repair holds. With a `stick` of 60 seconds "to be safe", it would be 12,000, which is more than all the reads there are. So nearly every read would stay on the leader, and the two new machines would stand idle.

**The second sum: one follower dies.** The two followers share 3,000 reads a second, 1,500 each. One of them dies, and the other gets 3,000. If it can carry 2,000, it falls over as well, and all reads come back to a leader that can't carry them. So ask what *one* follower can carry, and don't ask what both do together. With machines for 2,000 each, you need three.

**Attack it: let one fall asleep.** A follower that stands still for a minute doesn't know it. It answers every read, quickly and with confidence, from a world that is a minute old. Slow is easy to notice, and stale is not. Only the lag on the screen shows it.

</details>

## Pitfalls at work

The steps above show what replication does and how a failover goes. This section is about the morning after a failover, and about the numbers on the screen that were supposed to warn you. Each heading is a question that somebody with experience asks of a database with followers. Ask it of your own first. Then read what it finds.

### What did the old leader promise that the new one has never heard of?

**It shows itself like this.** Two days after a failover that "went fine", a customer writes: "I got a mail that my sofa has shipped. I ordered three cups."

[Step 5](#step-5-how-failover-goes-wrong) named the damage: confirmed writes are missing, and order numbers are given out twice. Somebody has to clean that up, and this is how. The old leader comes back with its log. Before it throws its last entries away, compare.

```python
# This one stands alone.
old_leader = {  # what the old leader holds when it comes back
    1017: ("key-a7", "Ann, 2 chairs"),
    1018: ("key-b2", "Ben, 1 lamp"),
    1019: ("key-c9", "Cid, 1 desk"),
    1020: ("key-d4", "Dee, 3 cups"),
}
new_leader = {  # it took over when it knew 1017, and went on selling
    1017: ("key-a7", "Ann, 2 chairs"),
    1018: ("key-x1", "Eve, 1 sofa"),
    1019: ("key-y5", "Fay, 2 rugs"),
}


def bring_in(old: dict, new: dict) -> list[str]:
    """Copy the orders that only the old leader has. Safe to start twice."""
    report, known = [], {key for key, _ in new.values()}
    fresh = max(max(old), max(new))  # above all that either side gave out
    for number, (key, what) in sorted(old.items()):
        if key in known:
            continue  # the new leader has this order
        fresh += 1
        new[fresh] = (key, what)
        report.append(f"{what}: was {number}, is now {fresh}")
        if number in new:
            report[-1] += f", and {number} is also {new[number][1]}"
    return report


if __name__ == "__main__":
    for line in bring_in(old_leader, new_leader):
        print(line)
    print("a second start:", bring_in(old_leader, new_leader))
```

```text
Ben, 1 lamp: was 1018, is now 1021, and 1018 is also Eve, 1 sofa
Cid, 1 desk: was 1019, is now 1022, and 1019 is also Fay, 2 rugs
Dee, 3 cups: was 1020, is now 1023
a second start: []
```

Three things in it are easy to get wrong.

- **Compare by a key that the client chose, not by the number.** The number 1018 means Ben on one side and Eve on the other. The key from [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/) names the order itself. It also makes a second start harmless.
- **The fresh numbers begin above everything that *either* side gave out.** If Ben had got the next free number of the new leader, 1020, he would now share it with Dee's confirmation mail.
- **The numbers have left the database.** Mails carry them, the warehouse has printed them, and the payment company may have got "order 1018" as the key of a payment. Then it takes Eve's payment for a repeat of Ben's and answers "already done". Each pair in the report is a list of places to check.

Copying an order back in is the easy case. For each entry of the file, a person or a rule decides among three:

| The lost write | What to do |
| --- | --- |
| It can still be done: an order, a new address. | Bring it in under a fresh number, and tell the customer the new one. |
| Somebody else has taken it in the meantime: the last seat, a user name. | It can't be brought in. Tell the first customer, who was told "done". |
| It has moved something outside: money was taken, a parcel was sent. | Follow it outside first. The database is corrected to fit the world, not the other way around. |

**What to do before it happens.** Wait for one follower before you say "done" ([Step 2](#step-2-when-do-you-tell-the-client-done)). Then no confirmed write is lost. Where that is too slow, make the numbers safe at least: put the leader's number of [Step 6](#step-6-shut-out-the-old-leader) in front of the counter, as in 7-1018 and 8-1018, or use a random key. And never build the key for a payment from a number that the database hands out.

**The question:** "which answers did the old leader give in its last seconds, and who is still acting on them?"

### How is "behind" measured, and what does the number show when the copying has stopped?

**It shows itself like this.** Users complain all morning that new posts don't appear. The screen that this page told you to build says: lag of every follower, 0 seconds.

"Put the lag on a screen" is half of the advice. The other half is where the number comes from. There are three common ways, and two of them fail in a way that matters.

```python
# This one stands alone.
def three_ways(writes: list[float], broke_at: float) -> tuple:
    """What three ways of measuring say about one follower, after an hour."""
    now, apply_takes = 3600.0, 2.0  # the follower needs 2 s to apply an entry
    beats = [float(second) for second in range(3600)]  # the leader's heartbeat

    def applied(times: list[float]) -> list[float]:
        return [t for t in times if t < broke_at and t + apply_takes <= now]

    arrived = [t for t in writes if t < broke_at]
    waiting = len(arrived) - len(applied(writes))
    own_view = now - applied(writes)[-1] if waiting else 0.0
    last_write = now - applied(writes)[-1]
    heartbeat = now - applied(beats)[-1]
    return own_view, last_write, heartbeat


if __name__ == "__main__":
    all_day = [n / 2 for n in range(7200)]  # a write every half second
    evening_only = [n / 2 for n in range(1200)]  # nothing after ten minutes
    print(f"{'':32}{'own view':>9}{'last write':>12}{'heartbeat':>11}")
    for name, writes, broke in (
        ("busy and healthy", all_day, float("inf")),
        ("a quiet night, healthy", evening_only, float("inf")),
        ("busy, link broken for 10 min", all_day, 3000.0),
    ):
        own, last, beat = three_ways(writes, broke)
        print(f"{name:32}{own:8.1f}s{last:11.1f}s{beat:10.1f}s")
```

```text
                                 own view  last write  heartbeat
busy and healthy                     2.0s        2.0s       2.0s
a quiet night, healthy               0.0s     3000.5s       2.0s
busy, link broken for 10 min         0.0s      600.5s     601.0s
```

- **The follower's own view** compares what it has received with what it has applied. When the link is broken, nothing is received, nothing waits, and the answer is a calm 0. This number can't see the one fault that you need it for. MySQL's `Seconds_Behind_Source` is of this kind.
- **The time since the last applied write** sees the broken link. It also grows all night when nobody writes anything, so the alarm rings every night, and after a week somebody turns it off.
- **A heartbeat** is a write that the leader makes every second, on purpose: its own time, into one row. On the follower, "now minus that row" is the lag. A quiet night shows 2 seconds, and a broken link shows 601 and climbs.

**What to do.** Measure with a heartbeat row, and alarm on it. Then test the alarm: stop one follower on purpose, and see whether the screen turns red. A number that has never been seen to move proves little.

**The question:** "if this follower heard nothing at all from now on, which number would change, and who would see it?"

### What does a follower that is away cost the leader?

**It shows itself like this.** On Monday morning the leader refuses every write: its disk is full. Nothing happened at the weekend, apart from one follower that was switched off for maintenance on Friday and forgotten.

A follower that comes back needs the log from where it stopped. So the leader keeps it. At 2,000 writes a second of 500 bytes each, that is 1 MB every second, 3.6 GB every hour, and 86 GB every day. With 200 GB free on Friday at six, the disk is full on Sunday night. A machine that nobody needed has stopped the one that everybody needs.

There are two settings for this, and both cost something:

- **Keep without limit.** The follower can always catch up, and the leader's disk is the price. PostgreSQL does this for a follower with a replication slot, unless you set `max_slot_wal_keep_size`.
- **Keep up to a limit.** The leader is safe. A follower that was away for longer can't catch up any more. It has to be filled again from a full copy, which takes hours for a large database.

Choose the limit, because a follower can be rebuilt and a full disk on the leader stops everything. Then watch two numbers: how much log the leader is holding back for each follower, and how full its disk is.

The same question has a second answer if the leader *waits* for a follower before it says "done". If it waits for one named follower and that one is away, every write hangs. Wait for "any one of two", as the table above shows for PostgreSQL.

**The question:** "what does the leader do for this follower while it is away, and for how long can it afford that?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**The follower is gone for good. Does the leader know?** The cure for the full disk above is one line, and people reach for three other things first. A restart changes nothing, because the setting and the kept log are still there. More disk buys the same number of hours once more. Deleting the log files by hand is dangerous: the database needs its own files to start again after a crash, and a healthy follower may still need the newest ones.

Tell the leader to forget the follower. In PostgreSQL that is `SELECT pg_drop_replication_slot('trial');`, and the view `pg_replication_slots` shows every follower that the leader is keeping log for. The leader then removes the kept log by itself. So taking a machine out of service has one more step than switching it off: take it off the leader's list. And the alarm belongs on "how much is kept for each follower", in GB or minutes. "Disk 90% full" comes when there are hours left.

**How much of each copy is used up by the changes alone?** A database has one leader and three copies for reading. Each machine can do 10,000 operations a second. The reads grow from 15,000 to 20,000 a second, and without any error, users begin to see data that is minutes old.

A copy has to carry out every change that the leader carries out, before it can serve a single read. With 4,000 changes a second, each copy has 6,000 left. At 15,000 reads, each copy does 4,000 + 5,000 = 9,000. At 20,000 reads it would be 4,000 + 6,667 = 10,667, which it can't. The reads take their 6,667, the changes get 3,333 of the 4,000 that arrive, and each copy falls behind by 667 changes a second. Turn that into time: after half an hour it is 1.2 million changes, which is 300 seconds of changes. The data is five minutes old and gets older.

The leader, meanwhile, is at 40%. So the quick relief is to send part of the reads there, and the lasting one is more copies: with five, each does 4,000 + 4,000 = 8,000, and 9,000 when one of them is lost. Always count with one copy lost, or the loss of one tips the others over.

**More copies add room for reads, never for changes.** At 8,000 changes a second, each copy has 2,000 left for reads, and 20,000 reads need ten copies. Beyond 10,000 changes, no number of copies helps, because the leader alone can't do it either. Then the changes have to become fewer or cheaper, the machines stronger, or the data has to be split, which is [partitioning](/distributed-systems/scaling/partitioning/).

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>After a failover at night, the search page of a shop shows three products that give "not found" when you click them. A week later they are still there.</summary>

*What did the old leader promise that the new one has never heard of?* Three products were created on the old leader in its last seconds. The search index heard of them, and the new leader didn't. The database lost three writes, and another system still holds what followed from them. The same goes for caches, for mails and for every service that listens to changes. After a failover, compare what left the database in the minute before it with what the new leader has. And build things that follow the database so that they can be filled again from it.

</details>

<details class="check" markdown="1">
<summary>A team reads the lag of its followers as "seconds since the last change was applied" and alarms at 60. The alarm rang every night between two and five, so it was set to 6 hours. Last Tuesday, a follower served pages that were five hours old all afternoon.</summary>

*How is "behind" measured?* By a number that can't tell "nothing was written" from "nothing arrives". The team cured the false alarms by making the alarm deaf, and the real fault fitted under the new limit. Let the leader write a heartbeat row every second. Then a quiet night shows a lag of a second or two, the alarm can go back to 60 seconds, and Tuesday afternoon would have rung after one minute.

</details>

<details class="check" markdown="1">
<summary>A database waits for its one follower before it confirms a write, "so that nothing is ever lost". On Thursday the follower's disk broke, and the shop stood still for 50 minutes although the leader was healthy.</summary>

*What does a follower that is away cost the leader?* Here, everything: the leader waited for a machine that could not answer. Two machines of which both must be up fail about twice as often as one. This is the sum from [Why Distributed](/distributed-systems/foundations/why-distributed/). Either add a second follower and wait for any one of the two. Or decide, and write it down, that the leader goes on alone after some seconds without its follower, and that a crash of the leader in that time loses confirmed writes. Both are honest. To wait for ever for one machine helps nobody.

</details>

## Where it shows up

- **PostgreSQL** streams its write-ahead log to standbys, asynchronously by default and synchronously on request.
- **MySQL**, **MongoDB** replica sets and **Redis** all use one writer with followers.
- **Kafka** gives every partition a leader and a set of in-sync replicas. See [the log](/distributed-systems/scaling/the-log/).
- **Chain replication** and its descendants run inside Microsoft Azure Storage and several other large stores.
- **Calendars, notes and mail on your phone** are multi-leader replication. The phone accepts changes while it is offline, and sends them later.

## The paper

Leader and follower replication grew out of practice in the 1970s and has no single founding paper. This one is the clearest short paper in the family.

{% include paper.html id="vanrenesse-2004" %}

## Limits

- **One writer.** Every write goes through one machine, so the number of writes per second does not grow by adding followers. To scale writes you [partition](/distributed-systems/scaling/partitioning/).
- **Asynchronous replication can lose acknowledged data.** This is a property, not a bug, and it surprises people at the worst moment.
- **Failover is the dangerous part.** In October 2018, GitHub's automatic failover promoted a database in another region after a 43-second network fault. The old and new leaders each held writes the other lacked. Untangling them took more than 24 hours.
- **Automatic failover needs agreement.** Without [consensus](/distributed-systems/consensus/the-problem/) on who the leader is, two leaders are always possible. Some teams keep failover manual for that reason.

## Check yourself

<details class="check">
<summary>With asynchronous replication, a client gets "ok" for a write and the leader crashes one millisecond later. Is the write safe?</summary>
<p>Not necessarily. "Ok" only meant the leader had it. If no follower received it before the crash, the promoted follower's log does not contain it, and the write is gone despite being acknowledged.</p>
</details>

<details class="check">
<summary>A user updates their profile and immediately sees the old one. Nothing was lost. What happened, and name one fix.</summary>
<p>The read went to a follower that had not yet applied the write. Fixes: read a user's own recent changes from the leader, or have the client pass the log position of its write so the follower can wait until it has caught up.</p>
</details>

<details class="check">
<summary>Why does making the failure timeout shorter not solve split brain?</summary>
<p>Split brain comes from the old leader being alive but unreachable, which no timeout can distinguish from dead. A shorter timeout makes that mistake more often. The fix is agreement on who leads, plus a way to reject the old leader's writes.</p>
</details>

<details class="check">
<summary>A leader acknowledges 2,000 writes a second and ships them asynchronously. A follower is 150 ms behind when the leader's disk dies. Roughly how many acknowledged writes are lost on failover, and what setting would have made that zero?</summary>
<p>About 2,000 × 0.15 = 300 writes that clients were told had succeeded. Waiting for one follower before acknowledging (semi-synchronous) would have made it zero, provided that follower is the one promoted, at the price of adding one network round trip to every write.</p>
</details>

<details class="check">
<summary>A leader waits for all four of its followers before acknowledging. Each machine is up 99.9% of the time. Roughly how often can the system accept writes, compared with a single server?</summary>
<p>All five machines must be up: 0.999 to the fifth power is about 0.995. That is roughly 44 hours of write unavailability a year against about 9 for one server. Fully synchronous replication made durability better and availability worse.</p>
</details>
