---
title: Raft in Production
description: What a real Raft system adds to the one-page algorithm. Snapshots, safe membership changes, reads that are never stale, pre-vote, and running thousands of Raft groups side by side.
kind: concept
level: Advanced
time: 80 min
as_of: 2026-12
prereqs:
  - /distributed-systems/consensus/raft-log-replication/
next:
  - /distributed-systems/consensus/raft-server/
  - /distributed-systems/consensus/locks-and-leases/
  - /distributed-systems/consensus/after-raft/
  - /distributed-systems/transactions/distributed-sql/
papers:
  - ongaro-thesis-2014
  - howard-2020
---

## The problem

The core of Raft, [election](/distributed-systems/consensus/raft-leader-election/) plus [log replication](/distributed-systems/consensus/raft-log-replication/), fits on one page. Run only that for a year and you hit four walls:

- The log has grown until the disk is full.
- A machine died for good and you cannot replace it.
- A client read a value that had already been overwritten.
- A server with a flaky network keeps knocking the leader over.

Each has a standard answer. Together they are the difference between a consensus algorithm and a system you can operate.

## Building the idea

### Step 1: Snapshots keep the log short

Once entries are applied, the state machine already contains their effect. So periodically each server writes its whole state to disk as a **snapshot**, tagged with the index and term of the last entry it covers, and throws away the log up to that point.

Why keep the index and the term of that last entry? Because the entries after it still need a neighbor. The [consistency check](/distributed-systems/consensus/raft-log-replication/) for entry 9 asks "do you have entry 8, with term 3?", and entry 8 is gone.

**What goes into the file?** Everything that a server could otherwise only learn from the entries that are about to go:

1. the state itself, for example the table of all keys,
2. the index and the term of the last entry that it covers,
3. the note about each client's last request, which keeps a repeated command from being carried out twice ([The Replicated Log](/distributed-systems/consensus/replicated-log/#step-5-clients-retry-so-deduplicate)),
4. the list of members as it was at that entry. A change of the members is a log entry, as you will see in Step 2, so it goes away with the front of the log. A server that starts from a snapshot without the list doesn't know who may vote.

**And when may the log be cut?** Only up to an entry that is committed and carried out, and only after the file is safely on the disk: written under a new name, forced to the disk, and then renamed, as on [the page before](/distributed-systems/consensus/raft-log-replication/#at-work-what-saved-really-means). If you cut first and the machine stops while it writes the file, both are gone. Many systems keep some thousand entries behind the snapshot as well, so that a follower that is a little behind gets entries and not the whole file. How many to keep is a sum, and a wrong answer gives a follower that [never arrives](#can-a-follower-that-is-behind-ever-arrive).

Two things follow. A server that restarts begins with the snapshot, so its commit index starts there and not at 0. And a follower that is so far behind that the leader has already thrown away the entries it needs is sent the snapshot itself, then the entries after it.

### Step 2: Changing the members safely

You want to go from servers {A, B, C} to {A, B, D}. It looks like one small change: C out, D in. But the servers do not all learn about it at the same moment. For a while, some use the old list and some the new one. A and C are a majority of the old list. B and D are a majority of the new one. They have no server in common, so each pair can elect a leader, and both in the same term.

The fix in common use is to **add or remove one server at a time**, and never to do both in one step. {A, B, C} becomes {A, B, C, D}, and then {A, B, D}. Now the two lists differ by a single server, and you can count why that is safe. A majority of three is 2 votes. A majority of four is 3 votes. That makes 5 votes, and there are only four servers, so somebody has voted in both.

The change itself is a log entry, replicated and committed like any command. The next change waits until the last one is committed.

Which comes first, adding or removing? That depends on the old machine.

- **It still works, and you want to replace it.** Add the new one, then remove the old one.
- **It is dead for good.** Remove it first. If you add first, there are four servers on the list, and a majority is three: A, B *and* the newcomer. If the newcomer does not start because somebody mistyped an address, nothing can be committed any more. Not even its removal.

**And if all three have to go,** because the machines are old or the building closes? Then do it one by one, and never stand still: add D, remove A, add E, remove B, add F, remove C. Each step waits until the one before it is committed and the newcomer has caught up. Before the last old machine goes, give all clients the new addresses, or they will be looking for servers that are no longer there.

Don't take the short cut of copying a disk to the new machine while the old one goes on. A copy knows an older state of affairs. It may have forgotten a vote that it gave in the meantime, and give a second one. And if both run under one name, one server has two votes. Start new servers empty, and let the leader send them what they need.

A new server starts with an empty log. If it counted towards the majority right away, the cluster would be one slow member away from stalling. So it first joins as a **learner**: it receives the log and does not vote. It is promoted once it has caught up.

### Step 3: Reads that are never stale

A leader could answer a read from its own state without touching the log. That is fast and wrong. The leader may have been replaced without knowing, and a newer leader may have committed newer writes. The client gets a stale value, which breaks [linearizability](/distributed-systems/replication/consistency-models/).

Three ways to be safe:

- **Put the read in the log.** Correct, and it costs a full write for every read.
- **ReadIndex.** The leader notes its commit index (the last log position known to be safe on a majority), sends a round of heartbeats, and answers once a majority has replied. That proves it was still leader when the read arrived. No disk write.
- **Leader lease.** Followers promise not to elect anyone else for a set time after each heartbeat. Within that window the leader answers at once. Fastest, and it relies on [clocks](/distributed-systems/time/physical-clocks/) not drifting too far. The window is counted from the moment the leader *sent* the heartbeats, not from the moment the answers came back: the followers started to count somewhere in between.

ReadIndex has a trap for a leader that has *just* been elected. It can be a perfectly good leader and still answer with an old value.

```text
A leads term 1. It writes v2, B stores it: two of three, committed.
A tells its client "v2 is saved", and dies.
B wins term 2. It has v2 in its log. But nobody has ever told B
that v2 is committed. As far as B knows, that is v1.
A client reads from B. All heartbeats are confirmed. B says: v1.
```

B was right to lead, and it was right about what it knew. It knew too little. The cure is one you have already seen on the last page: a new leader first writes an empty entry of its own. Once that one is committed, everything before it is committed too, and now B knows.

This one rule has come up three times, so give it a name: **first an entry of your own**. Before that, a new leader may not

- count old entries as committed (the five servers on the [last page](/distributed-systems/consensus/raft-log-replication/)),
- answer reads,
- change the list of members. Exercise 4 shows what goes wrong otherwise.

### Step 4: Stopping disruptive servers

A server cut off from the rest keeps timing out and raising its term. When it reconnects, its higher term forces the healthy leader to step down, for no benefit.

**Pre-vote** prevents this. Before raising its term, a would-be candidate asks: "would you vote for me?". Servers that are hearing from a working leader say no. The isolated server never raises its term and rejoins quietly.

The case is not as rare as it sounds, because a network can also break *in part*. In 2020 a half-broken switch at Cloudflare cut one etcd member off from the leader, but not from the third member. It called for one election after the other, and [nobody could write](https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/) until the switch had recovered.

Sometimes you *want* the leader to go, for example before you restart its machine. Then it should not simply vanish and leave the others to wait for a timeout. It can **hand over the lead**: it stops taking new commands, brings one follower up to date and tells it "start an election now". That takes a few milliseconds.

### Step 5: Many groups, not one big one

A single Raft group has one leader, so one machine handles every write. To scale, systems cut the data into ranges and give each range **its own Raft group**, typically three or five replicas. One cluster may run hundreds of thousands of groups, with leaders spread across machines. This is **Multi-Raft**. It combines consensus with [partitioning](/distributed-systems/scaling/partitioning/), and it is the base of [distributed SQL databases](/distributed-systems/transactions/distributed-sql/).

### Step 6: Disks lie too

The papers assume a disk either works or stops. Real disks also return corrupted data, or report a write as saved when it is not. Production systems checksum every log entry, and a server that finds a damaged entry repairs it from its peers. It must not treat the damage as "the log ends here", because that can silently discard committed data.

But a crash in the middle of writing also leaves a broken entry behind, and there the log *does* end. How does the server tell the two apart? By the place. Each entry is safe on the disk before the next one is begun, so only the very last one can be half written. A broken entry with good ones behind it is damage. (The page on [replicating the log](/distributed-systems/consensus/raft-log-replication/#take-it-further) builds this in exercise 4.)

## What people get wrong

- **"A snapshot is a backup."** It is a replacement for the front of the log. It lives on the same machine and exists so the log can be cut. Backups are a separate job. And a backup brings back a whole cluster. A single member is never started from one: it comes back empty, as a new member.
- **"Adding a server makes the cluster safer straight away."** Going from three voters to four raises the majority from two to three and tolerates the same single failure. Until the new server has caught up, the cluster is *more* fragile, which is what learners are for.
- **"The leader knows it is the leader."** It knows it *was*, at the time of the last majority reply. Every safe read is some way of closing that gap: a log entry, a round of heartbeats, or a lease backed by clocks.
- **"Reads are harmless, so any replica can serve them."** A follower may be seconds behind, and a deposed leader may be behind without knowing. Serving reads from them is a deliberate choice of a weaker [consistency model](/distributed-systems/replication/consistency-models/), not a free speed-up.
- **"One big Raft group scales by adding servers."** More servers mean more copies and slower commits, with still one leader taking every write. Capacity comes from more groups.
- **"A checksum failure means the log ends there."** The entry may be committed and intact on the other servers. Truncating at the damage and carrying on can turn one bad disk block into lost data.
- **"To change the members, edit the list in the settings and restart."** The list of members is data that the cluster agrees on. A change to it is an entry in the log, made with the store's own command, for one member at a time. Machines that read different lists from their settings files count different majorities, and that is how two leaders come about.

## Try it yourself

{% include viz.html type="raft" scenario="stale-read" %}

Three servers, with a client attached to the old leader.

1. Press **Partition leader**. The other two elect a new leader and commit a new value.
2. Press **Read (local)** on the old leader. It answers with the old value. That is the stale read.
3. Press **Read (ReadIndex)**. The old leader tries its heartbeat round, gets no majority and refuses.
4. Switch to the **Membership** scenario. Try to swap two servers at once and find the moment with two disjoint majorities. Then do it one server at a time.
5. In the **Disruptive server** scenario, compare a rejoining server with pre-vote off and on.

## Build it by hand

You will build a small model of each of the four walls, and what gets you over it: a log that loses its front, a check for two lists of members, a read that proves itself, and a server that asks before it disturbs. Each is only a few lines long.

### Build 1: A log without a front

```python
from dataclasses import dataclass
from itertools import combinations

Entry = tuple[int, str | None]  # (term, command). The command None does nothing


# Wall 1: the log grows for ever
class Log:
    """Entries count from 1, and the oldest ones may be gone."""

    def __init__(self) -> None:
        self.entries: list[Entry] = []
        self.base, self.base_term = 0, 0  # the last entry inside the snapshot
        self.snapshot: dict[str, str] = {}

    def term_at(self, index: int) -> int:
        if index == self.base:
            return self.base_term
        return self.entries[index - self.base - 1][0]
```

The oldest entries may be gone. `base` is the index of the last entry that the snapshot covers. From now on, entry number `index` no longer sits at `entries[index - 1]`, but `base` places further to the front. Most mistakes with snapshots are this one subtraction, forgotten in one place. So put it into one function and use only that.

```python
    def cut(self, upto: int, state: dict[str, str]) -> None:
        """Keep the state, and drop the entries that led to it."""
        self.base_term = self.term_at(upto)
        del self.entries[: upto - self.base]
        self.base, self.snapshot = upto, dict(state)
```

`cut` replaces entries by the state they produced. Look at the order. It asks for the term of the last entry *before* it throws that entry away.

### Build 2: What does a follower get?

```python
    def message_for(self, next_index: int) -> str:
        """What the leader sends to a follower that needs next_index first."""
        if next_index <= self.base:
            return f"the snapshot up to {self.base} (term {self.base_term})"
        prev = next_index - 1
        more = self.entries[prev - self.base :]
        return f"{len(more)} entries, after {prev} (term {self.term_at(prev)})"

print("1. the log")
log, state = Log(), {}
for number in range(1, 11):
    log.entries.append((1, f"x={number}"))
    state["x"] = str(number)
    if number == 8:
        log.cut(8, state)
print(f"   snapshot {log.snapshot}, and {len(log.entries)} entries after it")
print("   a follower that needs entry 10 gets", log.message_for(10))
print("   a follower that needs entry 4 gets", log.message_for(4))
```

Ten commands were written, and after the eighth the log was cut. The snapshot holds one number where eight entries used to be. A follower that is only a little behind gets entries. One that needs entry 4 can no longer have it. It gets the snapshot, and after that the entries from 9 on.

### Build 3: Two lists, two majorities

```python
# Wall 2: a machine must be replaced
def split(old: str, new: str) -> str:
    """Can one majority of each list win, without a common server?"""
    for a in combinations(old, len(old) // 2 + 1):
        for b in combinations(new, len(new) // 2 + 1):
            if not set(a) & set(b):
                return f"two leaders possible: {'+'.join(a)} and {'+'.join(b)}"
    return "always a common server"

print("2. the members")
for old, new in [("ABC", "ABD"), ("ABC", "ABCD"), ("ABCD", "ABD")]:
    print(f"   {old:4} to {new:4}: {split(old, new)}")
```

The function tries every majority of the old list against every majority of the new one. For the swap it finds the pair of Step 2. Adding first and then removing is safe at both steps.

### Build 4: The read that trusts itself, and the read that asks

Each server has a term, a log and a commit index. The commit index is not the truth. It is what this server *knows* about the truth.

```python
# Wall 3: a read returns something old
@dataclass
class Server:
    name: str
    term: int
    log: list[Entry]
    commit: int  # up to here I KNOW that the log is committed

    def value(self) -> str:
        return [command for _, command in self.log[: self.commit] if command][-1]


def read_local(leader: Server) -> str:
    return leader.value()  # trusts that it is still the leader
```

`read_local` is correct for as long as the server really is the leader. The function does not check, and cannot. ReadIndex checks both things that can be wrong.

```python
class NotReady(Exception):
    pass


def read_index(leader: Server, reachable: list[Server], cluster_size: int) -> str:
    """Prove two things first: I know what is committed, and I still lead."""
    if leader.log[leader.commit - 1][0] != leader.term:
        raise NotReady(f"nothing committed in term {leader.term} yet")
    acks = 1 + sum(peer.term <= leader.term for peer in reachable)
    if acks <= cluster_size // 2:
        raise NotReady(f"confirmed by {acks} of {cluster_size}")
    return leader.value()


def ask(leader: Server, reachable: list[Server]) -> str:
    try:
        return read_index(leader, reachable, cluster_size=3)
    except NotReady as reason:
        return f"no answer, {reason}"
```

First: "have I committed anything in my own term?" If not, the leader does not know yet how far the log is committed. Second: do enough others still accept my term? `acks` starts at 1 for the leader itself. A peer whose term is higher does not count. It has moved on.

This costs one network round trip per read, or per batch of reads, and no disk write. That is much cheaper than putting every read through the log.

```python
print("3. the reads")
a = Server("A", 1, [(1, "v1"), (1, "v2")], commit=2)  # A told a client: v2 is safe
b = Server("B", 1, [(1, "v1"), (1, "v2")], commit=1)  # B has it, and has not heard that
c = Server("C", 1, [(1, "v1")], commit=1)
b.term = c.term = 2  # A is cut off, and B is elected
print("   B is new. It says:", ask(b, [c]))
b.log.append((2, None))  # its first own entry reaches C
c.log, b.commit = b.log[:], 3
print("   after its first own entry:", ask(b, [c]))
b.log.append((2, "v3"))
b.commit = 4
print("   v3 is written. A, local read:", read_local(a), " <- old")
print("   A, ReadIndex:", ask(a, []))
print("   B, ReadIndex:", ask(b, [c]))
```

The first two lines set up the trap of Step 3. `A` has told a client that `v2` is safe. `B` has `v2` in its log and does not know that it is committed. As a new leader, `B` first refuses to answer. After its own first entry it says `v2`. Then `v3` is written. `A`, cut off all the time, still believes in itself and would answer `v2`. Asked properly, it reaches nobody, counts 1 of 3 and refuses.

### Build 5: Ask before you disturb

```python
# Wall 4: a server that was away disturbs the others
PATIENCE = 10  # heartbeats


@dataclass
class Member:
    name: str
    entries: int  # length of its log
    term: int = 1
    role: str = "follower"
    silence: int = 0  # since I last heard from a leader


def stand(me: Member, reachable: list[Member], size: int, prevote: bool) -> None:
    """The patience of `me` has run out."""
    if prevote:
        yes = 1 + sum(peer.silence >= PATIENCE for peer in reachable)
        if yes <= size // 2:
            return  # the others have a leader. My term stays as it is
    me.term += 1
    votes = 1
    for peer in reachable:
        if me.term > peer.term:
            peer.term, peer.role = me.term, "follower"
            votes += me.entries >= peer.entries
    if votes > size // 2:
        me.role = "leader"
```

Without pre-vote, the first thing that happens is `me.term += 1`, and every server that hears of it becomes a follower, the leader included. With pre-vote there is a question first. "Would you vote for me?" means "have you lost your leader too?" Only if a majority says yes does the term go up.

```python
print("4. the server that was away")
for prevote in (False, True):
    a, b, c, d, e = members = [Member(name, 100) for name in "abcde"]
    a.role, e.entries = "leader", 40
    for _ in range(66):
        stand(e, [], 5, prevote)  # alone, again and again
    stand(e, [a, b, c, d], 5, prevote)  # back, before the first heartbeat
    word = "with pre-vote:   " if prevote else "without pre-vote:"
    print(f"   {word} e comes back in term {e.term}, and a is now a {a.role}")
```

Server `e` runs out of patience 66 times while it is alone. It comes back with a term of 68, and the leader has to go. `e` does not even win, because its log is too short. With pre-vote, its term has not moved, and nothing happens.

### Check it

- In part 3, `B` must refuse, then say `v2`, then `v3`. `A` must refuse at the end.
- Let `A` reach `C`: put `print(ask(a, [c]))` at the end of part 3. (Part 4 uses the same letters for other servers.) `C` is in term 2, higher than `A`'s term 1, so it does not count, and `A` must still refuse.
- Break it on purpose: remove the first `if` in `read_index`. Now `B` answers the first question with `v1`, although a client was told that `v2` is safe. Every heartbeat was confirmed, and the answer is still wrong.
- Break it again: count every reachable peer, whatever its term. `ask(a, [c])` now says `v2`. An answer is not the same thing as agreement.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Known, and not yet done.** A real leader carries out committed entries in a separate thread, and may be behind. Give the server a number `applied` that is lower than its commit index, and let `value()` look only at entries that have been carried out. What is missing in `read_index`? (Without waiting the answer is `v1`, although `v3` is committed. The leader has to wait until it has carried out everything up to the commit index it noted when the read arrived)
2. **A lease on paper.** A leader sends heartbeats at time 0. The followers hear them at 5 ms and promise not to elect anybody for 150 ms. After that, a new leader needs 10 ms to be elected and to write. The replies come back at 60 ms. The leader answers reads for 140 ms by its own clock. How long does it answer if it counts from sending, if it counts from the replies, and if it counts from sending with a clock on which 10 seconds take 12 real ones? (Until 140, 200 and 168 ms. The rival may write at 165)
3. **Start again from a snapshot.** Write 100 random commands, cut the log at every possible place, and let the server start again. Is the state always the same? Then forget to load the snapshot. (It is, for all 100 cuts. Without the snapshot, some of the cuts still look right. Which ones, and why is that bad news for your tests?)
4. **Two changes that are each safe.** Two leaders, one after the other, each start one single change from the same list, and neither knows of the other's. Use `split` on every such pair, for lists of three, four and five servers. (Three and five: no pair is dangerous. Four: every pair is)
5. **Cut off from the leader only.** Five members, and only the link between `a`, the leader, and `e` is broken. Let it run for 1,000 ticks and count the new leaders, with and without pre-vote. (Dozens without, and none with it)

<details class="check" markdown="1">
<summary>Hint for exercise 5</summary>

Write `connected(x, y)`, which is false only for `a` and `e`. In each tick, find the leader with the highest term. Everybody who is connected to it resets its silence, follows it and takes over its term. Everybody else counts one more tick. Whoever reaches `PATIENCE` (give each server a slightly different one) calls `stand` with the members it can reach. Count how often somebody becomes leader.

</details>

<details class="check" markdown="1">
<summary>Solution 1: known, and not yet done</summary>

```python
# Goes below the program from "In code".
@dataclass
class Busy(Server):
    applied: int = 1  # so far, only the first entry has been carried out

    def value(self) -> str:
        return self.log[self.applied - 1][1]


def read_and_wait(leader: Busy, reachable: list[Server]) -> str:
    wanted = leader.commit  # note it when the question arrives
    read_index(leader, reachable, 3)  # raises NotReady if it does not lead
    while leader.applied < wanted:
        leader.applied += 1  # a real server waits here for another thread
    return leader.value()


if __name__ == "__main__":
    leader = Busy("B", 2, [(2, "v1"), (2, "v2"), (2, "v3")], commit=3)
    friend = Server("C", 2, [], 0)
    print("without waiting:", read_index(leader, [friend], 3))
    print("with waiting:   ", read_and_wait(leader, [friend]))
```

```text
without waiting: v1
with waiting:    v3
```

Knowing that something is committed and having done it are two different things. Note `wanted` at the beginning. If the loop looked at `leader.commit` again and again, a busy leader would never be finished.

</details>

<details class="check" markdown="1">
<summary>Solution 2: how long may the old leader answer?</summary>

```python
def answers_until(replies_at: float, from_sending: bool, speed: float) -> float:
    """The real time in ms at which the old leader stops answering."""
    begin = 0 if from_sending else replies_at
    return begin + 140 / speed  # it counts 140 ms on its own clock


if __name__ == "__main__":
    rival = 5 + 150 + 10  # heard, promise ends, new leader has written
    print("a rival may have written something new at", rival)
    for label, replies_at, from_sending, speed in [
        ("counted from sending", 60, True, 1),
        ("counted from the replies", 60, False, 1),
        ("counted from sending, slow clock", 60, True, 10 / 12),
    ]:
        until = answers_until(replies_at, from_sending, speed)
        verdict = "fine" if until <= rival else "an old answer is possible"
        print(f"{label:33} until {until:3.0f}: {verdict}")
```

```text
a rival may have written something new at 165
counted from sending              until 140: fine
counted from the replies          until 200: an old answer is possible
counted from sending, slow clock  until 168: an old answer is possible
```

Two different mistakes, and the same result. The second one happens with perfect clocks. It is the reason why the time has to be taken *before* the messages go out. You will need exactly this again for [locks and leases](/distributed-systems/consensus/locks-and-leases/).

</details>

<details class="check" markdown="1">
<summary>Solution 3: start again from a snapshot</summary>

```python
# Goes below the program from "In code".
import random


def carry_out(state: dict[str, str], command: str) -> None:
    name, value = command.split("=")
    state[name] = value


def restart(log: Log, use_snapshot: bool = True) -> dict[str, str]:
    """After a crash: begin with the snapshot, then carry out the rest."""
    state = dict(log.snapshot) if use_snapshot else {}
    for _, command in log.entries:
        carry_out(state, command)
    return state


if __name__ == "__main__":
    rng = random.Random(1)
    commands = [f"{rng.choice('abcdefgh')}={number}" for number in range(100)]
    whole = Log()
    whole.entries = [(1, command) for command in commands]
    expected = restart(whole)

    good = without = 0
    for cut in range(1, 101):
        log, state = Log(), {}
        log.entries = whole.entries[:]
        for command in commands[:cut]:
            carry_out(state, command)
        log.cut(cut, state)
        good += restart(log) == expected
        without += restart(log, use_snapshot=False) == expected
    print("the same state after a restart, for how many of 100 cuts?", good)
    print("and if the server forgets to load the snapshot?", without)
```

```text
the same state after a restart, for how many of 100 cuts? 100
and if the server forgets to load the snapshot? 60
```

The last line is not 0, and that is the nasty part. If the log was cut early, the entries after it happen to write every name again, and nobody notices that the snapshot was never loaded. A test that tries one single place would have said "works".

</details>

<details class="check" markdown="1">
<summary>Solution 4: two changes that are each safe</summary>

```python
# Goes below the program from "In code".
def changes(members: str, newcomers: str = "XY") -> list[str]:
    """All lists that you can reach by adding or removing one server."""
    fewer = [members.replace(name, "") for name in members]
    return fewer + [members + name for name in newcomers]


def dangerous(pairs: list[tuple[str, str]]) -> list[tuple[str, str]]:
    return [(x, y) for x, y in pairs if split(x, y) != "always a common server"]


if __name__ == "__main__":
    for members in ("ABC", "ABCD", "ABCDE"):
        lists = changes(members)
        single = [(members, new) for new in lists]
        pairs = list(combinations(lists, 2))
        print(f"from {members}, dangerous:", end=" ")
        print(f"{len(dangerous(single))} of {len(single)} single changes,", end=" ")
        print(f"{len(dangerous(pairs))} of {len(pairs)} pairs")
        for x, y in dangerous(pairs)[-1:]:
            print(f"   for example {x} and {y}: {split(x, y)}")
```

```text
from ABC, dangerous: 0 of 5 single changes, 0 of 10 pairs
from ABCD, dangerous: 0 of 6 single changes, 15 of 15 pairs
   for example ABCDX and ABCDY: two leaders possible: A+B+X and C+D+Y
from ABCDE, dangerous: 0 of 7 single changes, 0 of 21 pairs
```

How do two different changes come to be under way at the same time? Leader S1 adds a server and is cut off before the change is on a majority. S2 is elected, knows nothing of it, and removes another server. Then S1 comes back with its list. Each change alone was safe, and together they allow two leaders.

"First an entry of your own" closes the gap. To get that entry committed, S2 needs a majority of the *old* list. All of those servers then have a newer entry than S1 has. None of them votes for S1 any more, so S1 cannot win with its list. This mistake was in Raft's own description of the method, and was found [a year later](https://groups.google.com/g/raft-dev/c/t4xj6dJTP6E).

</details>

<details class="check" markdown="1">
<summary>Solution 5: cut off from the leader only</summary>

```python
# Goes below the program from "In code".
def connected(x: Member, y: Member) -> bool:
    return {x.name, y.name} != {"a", "e"}  # only this link is broken


def new_leaders(prevote: bool, ticks: int = 1000) -> int:
    members = [Member(name, 100) for name in "abcde"]
    members[0].role = "leader"
    elected = 0
    for _ in range(ticks):
        leaders = [m for m in members if m.role == "leader"]
        leader = max(leaders, key=lambda m: m.term)
        for number, me in enumerate(members):
            if me is leader or connected(me, leader):
                me.silence = 0
                if me is not leader:
                    me.role, me.term = "follower", leader.term
                continue
            me.silence += 1
            if me.silence >= PATIENCE + number:  # not all equally patient
                me.silence = 0
                stand(me, [m for m in members if connected(me, m)], 5, prevote)
                elected += me.role == "leader"
    return elected


if __name__ == "__main__":
    print("new leaders in 1000 ticks without pre-vote:", new_leaders(False))
    print("new leaders in 1000 ticks with pre-vote:   ", new_leaders(True))
```

```text
new leaders in 1000 ticks without pre-vote: 83
new leaders in 1000 ticks with pre-vote:    0
```

Without pre-vote, `a` and `e` take the lead from each other for as long as the link is broken, and each change costs the whole cluster a pause. With pre-vote, the other three say "no, we have a leader", and `a` stays. Server `e` does not get any new entries meanwhile. One server suffers, not five.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
leader, on read (ReadIndex):
    wait until an entry of my own term is committed
    read_index = commit_index
    send a heartbeat to all followers
    if fewer than a majority acknowledge my term:
        refuse: "not the leader"
    wait until last_applied >= read_index
    answer from the state machine

leader, on read (lease):
    if now < time when the last confirmed round was SENT + lease length:
        answer from the state machine
    else:
        fall back to ReadIndex
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass
from itertools import combinations

Entry = tuple[int, str | None]  # (term, command). The command None does nothing


# Wall 1: the log grows for ever
class Log:
    """Entries count from 1, and the oldest ones may be gone."""

    def __init__(self) -> None:
        self.entries: list[Entry] = []
        self.base, self.base_term = 0, 0  # the last entry inside the snapshot
        self.snapshot: dict[str, str] = {}

    def term_at(self, index: int) -> int:
        if index == self.base:
            return self.base_term
        return self.entries[index - self.base - 1][0]

    def cut(self, upto: int, state: dict[str, str]) -> None:
        """Keep the state, and drop the entries that led to it."""
        self.base_term = self.term_at(upto)
        del self.entries[: upto - self.base]
        self.base, self.snapshot = upto, dict(state)

    def message_for(self, next_index: int) -> str:
        """What the leader sends to a follower that needs next_index first."""
        if next_index <= self.base:
            return f"the snapshot up to {self.base} (term {self.base_term})"
        prev = next_index - 1
        more = self.entries[prev - self.base :]
        return f"{len(more)} entries, after {prev} (term {self.term_at(prev)})"


# Wall 2: a machine must be replaced
def split(old: str, new: str) -> str:
    """Can one majority of each list win, without a common server?"""
    for a in combinations(old, len(old) // 2 + 1):
        for b in combinations(new, len(new) // 2 + 1):
            if not set(a) & set(b):
                return f"two leaders possible: {'+'.join(a)} and {'+'.join(b)}"
    return "always a common server"


# Wall 3: a read returns something old
@dataclass
class Server:
    name: str
    term: int
    log: list[Entry]
    commit: int  # up to here I KNOW that the log is committed

    def value(self) -> str:
        return [command for _, command in self.log[: self.commit] if command][-1]


def read_local(leader: Server) -> str:
    return leader.value()  # trusts that it is still the leader


class NotReady(Exception):
    pass


def read_index(leader: Server, reachable: list[Server], cluster_size: int) -> str:
    """Prove two things first: I know what is committed, and I still lead."""
    if leader.log[leader.commit - 1][0] != leader.term:
        raise NotReady(f"nothing committed in term {leader.term} yet")
    acks = 1 + sum(peer.term <= leader.term for peer in reachable)
    if acks <= cluster_size // 2:
        raise NotReady(f"confirmed by {acks} of {cluster_size}")
    return leader.value()


def ask(leader: Server, reachable: list[Server]) -> str:
    try:
        return read_index(leader, reachable, cluster_size=3)
    except NotReady as reason:
        return f"no answer, {reason}"


# Wall 4: a server that was away disturbs the others
PATIENCE = 10  # heartbeats


@dataclass
class Member:
    name: str
    entries: int  # length of its log
    term: int = 1
    role: str = "follower"
    silence: int = 0  # since I last heard from a leader


def stand(me: Member, reachable: list[Member], size: int, prevote: bool) -> None:
    """The patience of `me` has run out."""
    if prevote:
        yes = 1 + sum(peer.silence >= PATIENCE for peer in reachable)
        if yes <= size // 2:
            return  # the others have a leader. My term stays as it is
    me.term += 1
    votes = 1
    for peer in reachable:
        if me.term > peer.term:
            peer.term, peer.role = me.term, "follower"
            votes += me.entries >= peer.entries
    if votes > size // 2:
        me.role = "leader"


if __name__ == "__main__":
    print("1. the log")
    log, state = Log(), {}
    for number in range(1, 11):
        log.entries.append((1, f"x={number}"))
        state["x"] = str(number)
        if number == 8:
            log.cut(8, state)
    print(f"   snapshot {log.snapshot}, and {len(log.entries)} entries after it")
    print("   a follower that needs entry 10 gets", log.message_for(10))
    print("   a follower that needs entry 4 gets", log.message_for(4))

    print("2. the members")
    for old, new in [("ABC", "ABD"), ("ABC", "ABCD"), ("ABCD", "ABD")]:
        print(f"   {old:4} to {new:4}: {split(old, new)}")

    print("3. the reads")
    a = Server("A", 1, [(1, "v1"), (1, "v2")], commit=2)  # A told a client: v2 is safe
    b = Server("B", 1, [(1, "v1"), (1, "v2")], commit=1)  # B has it, and has not heard that
    c = Server("C", 1, [(1, "v1")], commit=1)
    b.term = c.term = 2  # A is cut off, and B is elected
    print("   B is new. It says:", ask(b, [c]))
    b.log.append((2, None))  # its first own entry reaches C
    c.log, b.commit = b.log[:], 3
    print("   after its first own entry:", ask(b, [c]))
    b.log.append((2, "v3"))
    b.commit = 4
    print("   v3 is written. A, local read:", read_local(a), " <- old")
    print("   A, ReadIndex:", ask(a, []))
    print("   B, ReadIndex:", ask(b, [c]))

    print("4. the server that was away")
    for prevote in (False, True):
        a, b, c, d, e = members = [Member(name, 100) for name in "abcde"]
        a.role, e.entries = "leader", 40
        for _ in range(66):
            stand(e, [], 5, prevote)  # alone, again and again
        stand(e, [a, b, c, d], 5, prevote)  # back, before the first heartbeat
        word = "with pre-vote:   " if prevote else "without pre-vote:"
        print(f"   {word} e comes back in term {e.term}, and a is now a {a.role}")
```

</div>
</div>

Output:

```text
1. the log
   snapshot {'x': '8'}, and 2 entries after it
   a follower that needs entry 10 gets 1 entries, after 9 (term 1)
   a follower that needs entry 4 gets the snapshot up to 8 (term 1)
2. the members
   ABC  to ABD : two leaders possible: A+C and B+D
   ABC  to ABCD: always a common server
   ABCD to ABD : always a common server
3. the reads
   B is new. It says: no answer, nothing committed in term 2 yet
   after its first own entry: v2
   v3 is written. A, local read: v2  <- old
   A, ReadIndex: no answer, confirmed by 1 of 3
   B, ReadIndex: v3
4. the server that was away
   without pre-vote: e comes back in term 68, and a is now a follower
   with pre-vote:    e comes back in term 1, and a is now a leader
```

## At work: looking after a cluster of three

Few people write a Raft server. Many look after one, because it sits inside etcd, Consul, a Kafka controller or a database. These rules follow directly from the page.

- **Three machines or five, not four.** With four, a majority is three, so you can still lose only one. The fourth costs money and time, and buys nothing.
- **Three different places.** Two of three machines on the same power supply or in the same rack means that one accident takes your majority. For whole buildings, see [below](#two-buildings-are-not-enough).
- **A fast disk of its own.** Every write waits for a disk. If the disk is busy with something else, heartbeats come late, and the lead moves around for no reason.
- **One machine at a time.** For an update, stop one, start it, wait until it has *caught up*, and only then go on to the next. The leader comes last, after it has handed over the lead.
- **A dead machine: remove, then add. A living one: add, then remove.**
- **A snapshot is not a backup.** If somebody deletes the wrong key, all three machines agree that it is gone. Copy a snapshot to another place every day, and try to restore it now and then.

The fourth rule is the one that people break when they are in a hurry, because "is it running?" is easy to see, and "has it caught up?" is not. A script can ask for you.

```python
from dataclasses import dataclass


@dataclass
class Status:  # what each server reports about itself
    name: str
    up: bool
    index: int  # how far its log reaches
    leads: bool = False


def may_stop(name: str, cluster: list[Status], lag: int = 100) -> str:
    """May I take this machine down now?"""
    if not any(server.leads for server in cluster):
        return "no. Nobody leads at the moment, so wait"
    newest = max(server.index for server in cluster)
    others = [server for server in cluster if server.name != name]
    ready = [s.name for s in others if s.up and s.index >= newest - lag]
    needed = len(cluster) // 2 + 1
    if len(ready) < needed:
        return f"no. Ready without it: {len(ready)}, needed: {needed}"
    if not any(server.leads for server in others):
        return f"yes, after it has handed the lead to {ready[0]}"
    return "yes"


if __name__ == "__main__":
    n1, n2, n3 = cluster = [
        Status("n1", up=True, index=52_000, leads=True),
        Status("n2", up=True, index=51_990),
        Status("n3", up=True, index=51_998),
    ]
    print("everything is fine")
    for server in cluster:
        print(f"  stop {server.name}?", may_stop(server.name, cluster))
    n3.index = 31_400
    print("n3 is running again after its update, and still catching up")
    print("  stop n2?", may_stop("n2", cluster))
```

```text
everything is fine
  stop n1? yes, after it has handed the lead to n2
  stop n2? yes
  stop n3? yes
n3 is running again after its update, and still catching up
  stop n2? no. Ready without it: 1, needed: 2
```

If you had stopped `n2` at that moment, `n1` would have been alone with a server that does not have the last 20,600 entries. Nothing is lost, but nobody can write until `n3` has copied them all.

Where do the numbers come from? Every one of these systems tells you:

| System | Command | Look at |
| --- | --- | --- |
| etcd | `etcdctl endpoint status --cluster -w table` | IS LEADER, RAFT TERM and RAFT INDEX of every server |
| Consul | `consul operator raft list-peers`, and `consul info` for the term | State, Commit Index, and how far each one trails the leader |
| Kafka (KRaft) | `kafka-metadata-quorum.sh --bootstrap-server … describe --status` | LeaderEpoch, which is the term, and MaxFollowerLag |

Run it on a good day, and write down what it says. On a bad day you will want to know what is normal.

The same question, "is the one I updated really ready?", comes back in [Changing a Running System](/distributed-systems/operations/changing-a-running-system/).

Decide also, for every *read* in your program, whether it may be old. These systems let you choose, and the fast setting is the one that may be old. In etcd it is called `serializable`, in Consul `stale`. A page that shows a list of servers can live with that. A program that decides something cannot.

### Two buildings are not enough

A whole building should be allowed to burn down, and you have two of them. How do you spread five machines? Three here and two there? If the *larger* place is gone, two of five are left, and that isn't a majority. Three in each? Three of six isn't one either. Whatever you do, one of two places always holds at least half of the votes, and without it, everything stands still.

| Where they stand | The largest place is gone |
| --- | --- |
| 3 + 2 | 2 of 5, stands still |
| 3 + 3 | 3 of 6, stands still |
| 2 + 1 | 1 of 3, stands still |
| **2 + 2 + 1** | 3 of 5, goes on |
| **1 + 1 + 1** | 2 of 3, goes on |

So you need a *third* place. It may be a small one, with a single machine that votes and keeps the log, but not the data. Such a machine is often called a *witness*. It leads only in an emergency, for a moment, when it is the only one left that has the newest entries. It must be allowed to do that, or the group [can get stuck](/distributed-systems/consensus/after-raft/#step-3-cheaper-replicas). It also decides what happens if both buildings stand and only the cable between them is cut. The one that still reaches the third place goes on, and the other one stops.

It costs time. From now on, every write waits for an answer from another building. In the same city, that is a millisecond or two. Across an ocean it is [seventy or more](/distributed-systems/transactions/distributed-sql/#step-7-count-the-journeys).

### The majority is gone

A store runs on five machines, A to E. In March, D and E broke and went to the workshop. Nobody took them off the list. In May, C lost its power supply, and since then the store takes no writes. The team says: "Two of the three that we had left are healthy. That is a majority."

It isn't. **A majority is counted from the list of members, and not from the machines that happen to run.** Five members need three votes, whoever is in the workshop. That is on purpose. A and B can't know whether C, D and E are dead, or alive behind a cut cable and taking writes of their own. So since March, this store has run with three of five and no reserve at all.

*What should they have done in March?* Remove the dead ones, one at a time, while three were still running. Without D, there are four members, a majority is three, and A, B and C can still commit that. Without E, there are three members, and a majority is two. Then the store would have lived through May.

*And now?* There are three ways, and you take them in this order.

1. **Bring a member back with its own disk.** A dead power supply is not a dead disk. Put C's disk into another machine, give it C's name, and three of five run again. Nothing is lost. After that, repair the list as in March.
2. **Don't try to remove the dead ones now.** It can't work. A removal is a log entry, and it needs a majority of the *old* list, which is what you don't have.
3. **Force a new list.** This is a step outside the protocol. You stop everything, and tell A and B by hand: "From now on, the members are you two." etcd has `--force-new-cluster` for it, and Consul a file called `peers.json`. Begin with the one whose log is further on: the higher term in its last entry, and if they are equal, the longer log.

Forcing has three risks, and you should be able to name them before you do it.

- **A confirmed entry may be gone.** With five members, a confirmed entry is on three of them. In general, these can be exactly the three that you have lost. (In this story, you are lucky. Since March, every confirmed entry needed all three machines that were running, so A and B have them all.)
- **An entry that was never confirmed may now count.** If A holds an entry that was on its way when C died, the forced store keeps it. A client that was told "I don't know" finds its write carried out.
- **The lost machines must never start again with their old list.** C, D and E are three of the old five. If the workshop sends D and E back, and somebody puts a new power supply into C, the three find each other, elect a leader, and take writes. Now there are two stores with one name. So wipe their disks before they are switched on, and add them as new, empty members.

Whichever way it was, write down afterwards how the list and the real machines could differ for two months. A check that compares the list of members with the machines that answer, every day, would have said so in March.

## Pitfalls at work

The steps above add what a Raft cluster needs in order to run for years. This section is about three things that go wrong in those years although every step was followed. Each heading is a question that somebody with experience asks when they look after such a cluster. Ask it of your own first. Then read what it finds.

### Can a follower that is behind ever arrive?

**It shows itself like this.** A member was away for an hour and has been "catching up" since yesterday. The leader's line is full, its disk is busy, and the screen shows the same follower receiving one snapshot after another.

Step 1 says that a follower which is too far behind gets a snapshot and then the entries after it. That ends well only if those entries are still there when the snapshot has arrived. While it travels, the leader goes on writing, and it goes on cutting its log.

```python
# This one stands alone.
def catch_up(kept: int, per_second: int, gb: int, mb_per_s: int) -> str:
    """A follower was away for an hour. The leader keeps `kept` entries of
    its log behind the newest snapshot, which has `gb` gigabytes. Does the
    follower ever arrive?"""
    send_s = gb * 1000 / mb_per_s  # seconds to send one snapshot
    reach_s = kept / per_second  # how far back the leader's log goes
    behind_s, snapshots = 3600.0, 0
    while behind_s > reach_s and snapshots < 5:
        snapshots += 1
        behind_s = send_s  # when it has arrived, it is this old
    if behind_s > reach_s:
        end = "a snapshot, and another, for ever"
    else:
        end = f"1 snapshot, then {behind_s * per_second:,.0f} entries"
    return f"{send_s:7.0f} s {reach_s:13.0f} s     {end}"


if __name__ == "__main__":
    print("to send it   the log reaches   what happens")
    for kept, gb, mb_per_s in (
        (1_000_000, 40, 50),
        (2_000_000, 40, 50),  # keep more of the log
        (1_000_000, 40, 200),  # a faster line
        (1_000_000, 8, 50),  # a smaller state
    ):
        print(catch_up(kept, 2000, gb, mb_per_s))
```

```text
to send it   the log reaches   what happens
    800 s           500 s     a snapshot, and another, for ever
    800 s          1000 s     1 snapshot, then 1,600,000 entries
    200 s           500 s     1 snapshot, then 400,000 entries
    160 s           500 s     1 snapshot, then 320,000 entries
```

In the first row, sending 40 GB at 50 MB a second takes 800 seconds. The leader writes 2,000 entries a second and keeps a million, so its log reaches back 500 seconds. When the snapshot has arrived, it is 800 seconds old, and the entries that should follow it were cut 300 seconds ago. So the leader sends the next snapshot, which is too old again when it arrives. The cluster runs with one member fewer than you think, and it spends its line and its disk on that for nothing.

**What to do.** The condition is one line:

```text
entries kept  /  entries per second   >   seconds to send one snapshot
```

Work it out for your busiest hour, and leave room, because the follower also needs time to load what it got. The other rows show the three ways to meet it: keep more of the log, send faster, or keep the state small by splitting it into several groups, as in Step 5. And raise an alarm when the same follower gets a second snapshot within an hour.

**The question:** "how long does the snapshot travel, and is the log behind it longer than that?"

### All members hold the same data. What happens when it no longer fits?

**It shows itself like this.** On a Tuesday afternoon, every write to the store fails with "database space exceeded". All three members say the same. Nothing was changed that day.

Three machines protect you from the loss of one. They don't protect you from anything that depends on the *data*, because the data is the same on all three. A store that grows reaches its limit on every member within the same minute. The same holds for a command that makes the program crash: all three apply it, and all three crash.

etcd is the example that most people meet. It keeps every old version of every key until it is told to throw them away, and when its file passes a limit (2 GB, unless you set another) it accepts only reads and deletes. A program that rewrites one small key ten times a second fills that in a few weeks, with a store that "holds almost nothing".

**What to do.**

- Put the size of the store on a screen next to its limit, and alarm at half. A disk that is 80% full can wait a day. A store at its limit has stopped.
- Find out who throws old versions away, and how often. In etcd it is called compaction, and it can be set to run by itself. Kubernetes does it for its own etcd. A store that you set up yourself does not, unless you say so.
- Know the way back before you need it: throw away old versions, then let each member tidy its file, one member at a time and the leader last, and only then clear the alarm. Clearing the alarm first does nothing.
- Ask what writes the most. It is usually one program that uses the store for something it was not made for, such as a counter or a heartbeat.

**The question:** "which limit do all members reach at the same moment, and who is watching it?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**The list names a member that doesn't exist. Is there a mild way out?** Somebody added the new machine before removing the dead one, and mistyped its address. Now the list has four members, three are needed, and only A and B are there. Even taking the wrong entry off is a change that needs three of four, so it hangs.

Before you force a new list, as described under [The majority is gone](#the-majority-is-gone), try to **make the wrong address true**. Start the new machine at exactly the address that is on the list, or point that name to it. Then three of four are there, the store decides again, and the dead member can be removed in the proper way. Only if no machine can have that address is the rough way left, with its two dangers: an entry that was confirmed may be on only one of the two machines that remain, and a machine that is started later with its old list can become a second store.

And four members bear one missing machine, the same as three. The fourth adds nothing to that, and it is one more that can fail.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>One of three members had a broken disk. The team restored that machine from last night's backup of the same machine and started it. The cluster looked healthy. Days later, two members hold different values for some keys.</summary>

A backup is a picture of a whole store at one moment. A single member that is started from it comes back with last night's log under its old name, and it has forgotten every entry and every vote since. That is the server that [may not vote](/distributed-systems/consensus/raft-log-replication/#a-server-has-forgotten-something-that-it-confirmed-may-it-still-vote). A member with a lost disk is removed from the list and added again, empty, and the leader fills it. The backup is for the day on which the *whole* cluster is gone, or on which somebody has deleted the wrong key on all three.

</details>

<details class="check" markdown="1">
<summary>To go from three members to five, a team writes the five names into the settings file of all machines and restarts them one after the other. During the restarts, the store had two leaders for a short time.</summary>

For a while, some machines counted a majority of three and others a majority of five. That is the situation of [Step 2](#step-2-changing-the-members-safely), made by hand: two groups that don't overlap can each elect. The list of members is not a setting. It is data that the cluster agrees on, and a change to it is an entry in the log, made with the store's own command, one member at a time: add the fourth as a learner, wait until it has caught up, let it vote, and then the same for the fifth.

</details>

<details class="check" markdown="1">
<summary>A member of a busy cluster is replaced. The new, empty machine has been "joining" for six hours. In that time the leader has sent it the full state eleven times.</summary>

*Can a follower that is behind ever arrive?* Not with these numbers. Each snapshot is older, when it has arrived and is loaded, than the leader's log reaches back. Measure the three numbers of the condition: the size of the state and the speed of the line give the seconds, and the entries kept and the entries per second give the reach. Then raise what the leader keeps, for the time of the join if the store allows that, or join in a quiet hour of the night, when fewer entries are written each second.

</details>

## Where it shows up

- **etcd** uses learners, pre-vote, ReadIndex and optional lease reads. Its slow-disk warnings are among the most searched Kubernetes messages, because disk sync time feeds directly into heartbeats.
- **CockroachDB**, **TiKV** and **YugabyteDB** are Multi-Raft systems with a Raft group per range.
- **Apache Kafka** from 4.0 runs its metadata on KRaft only. ZooKeeper support was removed in 2025.
- **Consul** exposes the read choice directly: `consistent`, `default` (lease-based) and `stale`.

## The papers

{% include paper.html id="ongaro-thesis-2014" %}

{% include paper.html id="howard-2020" %}

## Limits

- **Every extension is a new source of bugs.** Membership changes and snapshots are where real implementations fail. Use a library that has been tested hard. See [testing](/distributed-systems/operations/testing/).
- **Lease reads depend on clocks.** A clock that jumps can make a deposed leader believe its lease is still valid.
- **Snapshots are heavy.** Writing and shipping a multi-gigabyte snapshot competes with normal traffic. Keeping groups small is one reason for Multi-Raft.
- **Disk speed is cluster health.** Every write waits for a disk sync on a majority. A slow disk on the leader looks like a slow cluster, and a very slow one triggers elections.
- **Losing a majority needs manual repair.** If two of three members are lost for good, no automatic procedure can safely recover. An operator has to force a new list of members, and accept that data may be lost. [The majority is gone](#the-majority-is-gone) goes through it.

## Check yourself

<details class="check">
<summary>Going from {A, B, C} to {A, B, D} in one step is unsafe, although only one machine changes. Why, and what is the safe way?</summary>
<p>It is two changes in one: C leaves and D joins. The old majority {A, C} and the new majority {B, D} share no server, so each pair could elect a leader. Add D first and remove C afterwards, or the other way round. Then the two lists differ by a single server at each step, and every old majority overlaps every new one.</p>
</details>

<details class="check">
<summary>A leader answers a read from local state without checking anything. Describe a sequence where the client sees stale data.</summary>
<p>The leader is partitioned from the others. They elect a new leader, which commits a write. The old leader has not yet noticed and still believes it leads. A client connected to it reads and gets the value from before that write.</p>
</details>

<details class="check">
<summary>What does a learner protect against?</summary>
<p>A brand-new server has an empty log. As a voting member it would count towards the majority size without being able to help commit anything until it caught up, so one more slow or failed server could stall the cluster. A learner catches up first and only then gets a vote.</p>
</details>

<details class="check">
<summary>A leader uses a 10-second lease for reads. Its clock runs slow, so 10 seconds on its clock is 12 real seconds. What can go wrong in the last 2 seconds?</summary>
<p>The followers' promise not to elect anyone else expires after 10 real seconds. They may elect a new leader, which commits a write. The old leader still believes its lease is valid and answers a read from its own state: a stale read. Leases are safe only while clock rates stay within the margin the system assumed.</p>
</details>

<details class="check">
<summary>One of your three servers has burned down. A colleague wants to add the new one first, "so that we are never without a spare", and then remove the dead one. What can go wrong?</summary>
<p>With the newcomer there are four on the list, and a majority is three. Two old servers and the newcomer: all of them have to work. If the newcomer does not start, nothing can be committed any more, not even its removal. Remove the dead one first. Then two of two are needed for a moment, both of which are known to work, and after that you add the new one.</p>
</details>

<details class="check">
<summary>A server was isolated for an hour and comes back with a term in the thousands. Without pre-vote, what happens to the healthy leader, and what does pre-vote change?</summary>
<p>Without it, the returning server's first message carries a higher term, so the leader steps down and the cluster holds an election it did not need. The returning server cannot even win it, since its log is behind. With pre-vote, the isolated server never raised its term: each time it asked "would you vote for me?" nobody answered, so it stayed in its old term and rejoins as an ordinary follower.</p>
</details>

<details class="check">
<summary>A cluster keeps the last 10,000 log entries after each snapshot. A follower is offline while 50,000 commands commit. How does it catch up?</summary>
<p>The leader no longer has the entries the follower needs next, so it sends the latest snapshot in place of them. The follower installs it, replacing its state and log up to the snapshot's index, and then receives the entries after it in the normal way.</p>
</details>
