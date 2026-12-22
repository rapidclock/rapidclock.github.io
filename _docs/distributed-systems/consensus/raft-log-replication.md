---
title: "Raft: Replicating the Log Safely"
description: The second half of Raft. How a leader copies its log to followers, repairs logs that have diverged, decides when an entry is committed, and why a newly elected leader can never lose committed data.
kind: concept
level: Advanced
time: 26 min
prereqs:
  - /distributed-systems/consensus/raft-leader-election/
next:
  - /distributed-systems/consensus/raft-in-production/
  - /distributed-systems/consensus/locks-and-leases/
papers:
  - ongaro-2014
---

## The problem

You have [a leader](/distributed-systems/consensus/raft-leader-election/). Clients send it commands. Its job is to get every server to hold the same log, in the same order, so that every [state machine](/distributed-systems/consensus/replicated-log/) ends in the same state.

Leaders crash at awkward moments, though. An old leader may have written entries that reached nobody. A follower may have missed a stretch. After several crashes the logs can look like this:

```text
index:      1  2  3  4  5
leader:     1  1  2  3  3      (the number is the term of each entry)
follower A: 1  1
follower B: 1  1  2  2  2
```

Follower A is short. Follower B has entries from a leader that failed in term 2 before finishing. Raft must repair both without ever losing an entry that a client was told is safe.

## Building the idea

### Step 1: The normal path

1. A client sends a command to the leader.
2. The leader appends it to its own log as a new **entry**, labelled with the current term.
3. The leader sends the entry to every follower in an **AppendEntries** message.
4. When a majority of servers have the entry, it is **committed**. The leader applies it to its state machine and answers the client.
5. Later AppendEntries messages tell followers how far the log is committed, and they apply up to that point.

A committed entry is permanent. That is the promise everything else protects.

### Step 2: The consistency check

Each AppendEntries message says: "here are new entries, and they come right after the entry at index `i`, which has term `t`".

The follower looks at its own log at index `i`.

- It has an entry there with term `t`: accept the new entries.
- It has nothing there, or an entry with a different term: **refuse**.

This one check has a strong consequence. If two logs have an entry with the same index and the same term, then **the two logs are identical up to that point**. The paper calls it the Log Matching Property. Each accepted append extends a prefix that already matched, so by induction the whole prefix matches.

### Step 3: Repairing a follower

When a follower refuses, the leader steps back one entry and tries again, offering the entry before. It keeps stepping back until the follower accepts. That is the last point where the two logs agree.

From there the leader sends everything after. The follower **deletes** its entries that conflict and takes the leader's.

In the picture above, follower B's entries at indexes 4 and 5 are from term 2. They are removed and replaced with the leader's term-3 entries. Is that safe? Yes: those entries were never committed, or they would be in the leader's log. The next step is why.

### Step 4: Only an up-to-date server may lead

Here is the rule from the election page that was postponed. A server refuses its vote to a candidate whose log is **less up to date** than its own. Compare the last entries: the higher term wins, and if the terms are equal, the longer log wins.

Why this is enough: a committed entry is on a majority. A candidate needs votes from a majority. The two majorities share at least one server. That server holds the committed entry and will refuse any candidate that lacks it. So **every elected leader already holds every committed entry**. The paper calls this Leader Completeness.

This is the same guarantee as the "adopt the highest-ballot value" rule in [Paxos](/distributed-systems/consensus/paxos/). Paxos lets anyone win and then makes the winner learn what it missed. Raft stops anyone who missed something from winning. The effect is that in Raft, data only ever flows from leader to follower.

### Step 5: The subtle rule about old terms

An entry from an **earlier** term can sit on a majority and still be overwritten. This is the part of Raft that surprises people, so here is the sequence, which is Figure 8 of the paper. Five servers. Each column is a log index and each number is the term of the entry there.

```text
(a) S1 leads term 2. It gets one entry onto S2, then crashes.
    S1  1 2          S2  1 2          S3  1      S4  1      S5  1

(b) S5 wins term 3 with votes from S3 and S4, who have nothing newer.
    It takes a different command at index 2, then crashes too.
    S5  1 3

(c) S1 restarts and wins term 4. It carries on replicating its old
    term-2 entry, which now reaches S3.
    S1  1 2 4        S2  1 2          S3  1 2    S4  1      S5  1 3
```

Look at index 2 in (c). The term-2 entry is on S1, S2 and S3: three of five. Is it committed? Suppose the leader says yes and tells the client.

```text
(d) S1 crashes. S5 stands for term 5. Its last entry has term 3.
    S2, S3 and S4 end in term 2, 2 and 1, so all three vote for it.
    S5 leads and overwrites index 2 everywhere with its term-3 entry.
```

A "committed" entry has been erased, and every step obeyed the rules so far. The voting restriction did not help, because S5's log really was more up to date by the test of the last entry's term.

Raft's answer: a leader never counts replicas to commit an entry from an earlier term. It only commits entries from **its own term** that way. Once one of its own entries is committed, everything before it is committed too, by the Log Matching Property.

Run (c) again with that rule. S1 does not announce anything when the term-2 entry reaches S3. It waits until its own term-4 entry at index 3 is on a majority, say S1, S2 and S3. Now S5 cannot win: those three end in term 4, which beats its term 3, and it cannot reach a majority without one of them.

In practice a new leader appends an empty entry at the start of its term. Committing that one commits everything it inherited.

### Step 6: The whole safety argument in four lines

- At most one leader per term. (One vote per server per term.)
- A leader never overwrites its own log. It only appends.
- Same index and term means identical logs up to there. (The consistency check.)
- A new leader holds all committed entries. (The voting restriction.)

So once an entry is committed at some index, no server will ever apply a different entry at that index.

## What people get wrong

- **"On a majority means committed."** Only for an entry from the leader's current term. An older entry on a majority can still be erased, as the five-server sequence in Step 5 shows.
- **"Committed means every server has it."** It means a majority has it and no future leader can lack it. Slow followers catch up later.
- **"A follower's log is never rewritten."** Its *uncommitted* tail can be deleted and replaced by the leader's. What is never rewritten is anything at or below the commit index.
- **"The longest log is the most up to date."** The log whose last entry has the highest term is. A long log may be a long record of a deposed leader talking to nobody.
- **"The leader commits, then tells the followers to write."** The order is the other way round. Followers write first, the leader counts, and commitment is a consequence of the count.
- **"A client that got no reply can assume the command failed."** The command may be committed with the reply lost. The client must retry with the same request id and let the state machine discard the duplicate, as on the [replicated log](/distributed-systems/consensus/replicated-log/) page.

## Try it yourself

{% include viz.html type="raft" scenario="replication" %}

Five servers, each showing its log as a row of cells coloured by term, with a marker at the commit index.

1. Send a command. Watch the entry reach followers and turn teal once a majority has it.
2. Crash two followers and send more commands. Entries still commit. Crash a third, and they stop.
3. Load **Diverged logs**, the situation from the top of this page. Step through the repair and watch the leader walk back to the matching point.
4. Load **Figure 8**. Follow the entry that reaches a majority and is still overwritten, then see how the current-term rule prevents the same thing from happening to a committed entry.
5. Crash the leader and check that only servers with complete logs can win the election.

## Build it by hand

You will build the three pieces of Raft's log machinery as three functions: the follower's check that accepts or rejects new entries, the leader's loop that walks back until a follower agrees, and the rule for when an entry counts as committed. A log is a plain list of `(term, command)` pairs.

### Build 1: Represent the log

```python
Entry = tuple[int, str]  # (term, command)
```

The term stored in each entry is what lets two servers compare histories cheaply. Raft guarantees that if two logs hold an entry with the same index and the same term, the logs are identical up to that point. So comparing one entry is as good as comparing everything before it.

The paper numbers log positions from 1. A Python list numbers from 0. The code keeps the paper's numbering for messages and subtracts 1 when it touches the list. Off-by-one errors are the most common bug in hand-written Raft, so write the convention down before you start.

### Build 2: The follower's consistency check

The leader never sends entries on their own. It also says which entry comes immediately before them: its index and its term. The follower accepts only if it has that exact entry.

```python
def append_entries(log: list[Entry], prev_index: int, prev_term: int, entries: list[Entry]) -> bool:
    """Follower side. Indexes are 1-based, as in the paper. Index 0 is 'before the log'."""
    if prev_index > len(log):
        return False  # a gap: I am missing entries before these
    if prev_index > 0 and log[prev_index - 1][0] != prev_term:
        return False  # same index, different term: our histories differ
```

Two ways to fail. The follower's log is too short to contain the previous entry, or it has an entry at that position from a different term, which means the two histories split at or before that point. Either way the follower answers "no" and changes nothing.

### Build 3: Accept, and overwrite what conflicts

Past the check, the logs agree up to `prev_index`. Now each new entry goes into its slot.

```python
    for i, entry in enumerate(entries):
        slot = prev_index + i  # position in the Python list
        if slot < len(log) and log[slot][0] != entry[0]:
            del log[slot:]  # conflict: drop this entry and all after it
        if slot >= len(log):
            log.append(entry)
    return True
```

Read the two `if`s as two cases. If the follower already has something in the slot from a different term, that entry and everything after it came from a leader that failed, and it is deleted. Then, if the slot is empty, the new entry is appended.

If the follower has the *same* entry there already, neither branch fires and nothing happens. That makes the handler safe to call twice with the same message, which matters because leaders retry.

### Build 4: The leader walks back

The leader does not know where a follower's log parts from its own, so it guesses optimistically and steps back on each refusal.

```python
def replicate(leader: list[Entry], follower: list[Entry]) -> int:
    """Leader side: step next_index back until the follower accepts. Returns the tries."""
    next_index = len(leader) + 1
    tries = 0
    while True:
        tries += 1
        prev = next_index - 1
        prev_term = leader[prev - 1][0] if prev > 0 else 0
        if append_entries(follower, prev, prev_term, leader[prev:]):
            return tries
        next_index -= 1
```

`next_index` is the leader's guess at the first entry the follower needs. It starts just past the leader's own last entry. Each refusal moves it back by one. When the follower finally accepts, `leader[prev:]` carries everything from that point on, and Build 3 overwrites whatever differed.

### Build 5: When is an entry committed?

The leader tracks `match_index`, the highest entry it knows each server holds. An entry on a majority is safe, with one condition.

```python
def commit_index(match_index: list[int], log: list[Entry], current_term: int) -> int:
    """The highest index on a majority, counted only if it is from the current term."""
    on_majority = sorted(match_index, reverse=True)[len(match_index) // 2]
    return on_majority if on_majority > 0 and log[on_majority - 1][0] == current_term else 0
```

Sort the positions from highest to lowest and take the one in the middle. With five servers that is the third highest, and at least three servers hold everything up to it.

The condition after it is the subtle rule from Step 5. The leader only counts an entry as committed this way if the entry is from its own current term. An older entry on a majority can still be overwritten, as Figure 8 in the paper shows. Older entries become committed indirectly, when a current-term entry after them commits.

### Build 6: Repair two broken followers

```python
def terms(log: list[Entry]) -> str:
    return " ".join(str(term) for term, _ in log)

leader = [(1, "a"), (1, "b"), (2, "c"), (3, "d"), (3, "e")]
short = [(1, "a"), (1, "b")]
diverged = [(1, "a"), (1, "b"), (2, "c"), (2, "x"), (2, "y")]
print("leader terms:    ", terms(leader))
for name, follower in [("short", short), ("diverged", diverged)]:
    before = terms(follower)
    tries = replicate(leader, follower)
    print(f"{name:9} {before:9} -> {terms(follower)}   in {tries} tries, matches leader: {follower == leader}")

# match_index: the highest entry known to be on each of the five servers
print("commit index, stored on [5, 4, 4, 2, 1]:", commit_index([5, 4, 4, 2, 1], leader, current_term=3))
print("commit index, stored on [5, 3, 3, 2, 1]:", commit_index([5, 3, 3, 2, 1], leader, current_term=3))
```

The short follower needs 4 tries: the leader steps back from index 5 to index 2 before the check passes. The diverged one needs 3: the check passes at index 3, and its two entries from term 2 are thrown away. On `[5, 4, 4, 2, 1]` index 4 is on three servers and is from term 3, so it commits. On `[5, 3, 3, 2, 1]` the majority position is index 3, a term-2 entry, so nothing new commits yet.

### Check it

- Both followers must end exactly equal to the leader.
- Calling `replicate` a second time must take 1 try and change nothing.
- An entry at or below the commit index must never be deleted. Add an assertion for that inside `append_entries` by passing the follower's commit index in.
- Break it on purpose: delete the term comparison in the consistency check, keeping only the length test. The diverged follower now accepts at once and keeps `x` in slot 4 forever. Two servers hold different commands at the same index.

### Take it further

1. Speed up the walk back. On a refusal, have the follower return the term of its conflicting entry and the first index of that term, so the leader can skip a whole term per round trip.
2. Add the election restriction: a function `at_least_as_up_to_date(my_log, candidate_last_index, candidate_last_term)` that compares last terms first and lengths second. Use it in the vote from the [previous page](/distributed-systems/consensus/raft-leader-election/).
3. Join the two halves into one node. Do it in this order, running your tests after each step:
   - one `Node` class holding `term`, `voted_for`, `log`, `commit_index`, `role`, and for leaders `next_index` and `match_index` per peer;
   - two message handlers, `on_request_vote` and `on_append_entries`, each starting with the same rule: a higher term in any message means adopt it and become a follower;
   - a tick function: followers count silence and start elections, leaders send `AppendEntries` (empty ones are the heartbeats);
   - a simulated network that can delay, drop and partition, driven by a seed;
   - two assertions checked after every event: at most one leader per term, and no two nodes ever disagree about a committed entry.
4. When that survives ten thousand seeds, write `term`, `voted_for` and the log to a file before replying to any message, and move the nodes onto real sockets. MIT's 6.5840 course publishes a test suite you can run it against.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
follower, on AppendEntries(term, prev_index, prev_term, entries, leader_commit):
    if term < my term: refuse
    if my log has no entry at prev_index with term prev_term: refuse
    for each new entry:
        if I have a different entry at that index:
            delete it and everything after it
        append the entry if I don't have it
    commit_index = min(leader_commit, index of my last new entry)
    accept

leader, for each follower:
    send entries starting at next_index[follower]
    on refuse:  next_index[follower] = next_index[follower] - 1, try again
    on accept:  match_index[follower] = last index sent

leader, to advance the commit index:
    N = the highest index stored on a majority
    if log[N].term == my term: commit_index = N
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
Entry = tuple[int, str]  # (term, command)


def append_entries(log: list[Entry], prev_index: int, prev_term: int, entries: list[Entry]) -> bool:
    """Follower side. Indexes are 1-based, as in the paper. Index 0 is 'before the log'."""
    if prev_index > len(log):
        return False  # a gap: I am missing entries before these
    if prev_index > 0 and log[prev_index - 1][0] != prev_term:
        return False  # same index, different term: our histories differ
    for i, entry in enumerate(entries):
        slot = prev_index + i  # position in the Python list
        if slot < len(log) and log[slot][0] != entry[0]:
            del log[slot:]  # conflict: drop this entry and all after it
        if slot >= len(log):
            log.append(entry)
    return True


def replicate(leader: list[Entry], follower: list[Entry]) -> int:
    """Leader side: step next_index back until the follower accepts. Returns the tries."""
    next_index = len(leader) + 1
    tries = 0
    while True:
        tries += 1
        prev = next_index - 1
        prev_term = leader[prev - 1][0] if prev > 0 else 0
        if append_entries(follower, prev, prev_term, leader[prev:]):
            return tries
        next_index -= 1


def commit_index(match_index: list[int], log: list[Entry], current_term: int) -> int:
    """The highest index on a majority, counted only if it is from the current term."""
    on_majority = sorted(match_index, reverse=True)[len(match_index) // 2]
    return on_majority if on_majority > 0 and log[on_majority - 1][0] == current_term else 0


def terms(log: list[Entry]) -> str:
    return " ".join(str(term) for term, _ in log)


if __name__ == "__main__":
    leader = [(1, "a"), (1, "b"), (2, "c"), (3, "d"), (3, "e")]
    short = [(1, "a"), (1, "b")]
    diverged = [(1, "a"), (1, "b"), (2, "c"), (2, "x"), (2, "y")]
    print("leader terms:    ", terms(leader))
    for name, follower in [("short", short), ("diverged", diverged)]:
        before = terms(follower)
        tries = replicate(leader, follower)
        print(f"{name:9} {before:9} -> {terms(follower)}   in {tries} tries, matches leader: {follower == leader}")

    # match_index: the highest entry known to be on each of the five servers
    print("commit index, stored on [5, 4, 4, 2, 1]:", commit_index([5, 4, 4, 2, 1], leader, current_term=3))
    print("commit index, stored on [5, 3, 3, 2, 1]:", commit_index([5, 3, 3, 2, 1], leader, current_term=3))
```

</div>
</div>

Output:

```text
leader terms:     1 1 2 3 3
short     1 1       -> 1 1 2 3 3   in 4 tries, matches leader: True
diverged  1 1 2 2 2 -> 1 1 2 3 3   in 3 tries, matches leader: True
commit index, stored on [5, 4, 4, 2, 1]: 4
commit index, stored on [5, 3, 3, 2, 1]: 0
```

In the last line, index 3 is on a majority, but it is an entry from term 2 and the leader is in term 3. The leader does not commit it by counting. It will be committed when a term-3 entry after it is.

## Where it shows up

A write to **etcd** follows this page exactly. The leader appends the entry and syncs it to disk, sends AppendEntries, waits for a majority, advances its commit index, applies the change to its key-value store and answers the client. The same path runs inside CockroachDB, TiKV, Consul and Kafka's controller.

## The paper

Sections 5.3 and 5.4 cover this page. The notes on the card say which figures to spend time on.

{% include paper.html id="ongaro-2014" %}

## Limits

- **Disk sync before reply, on every server.** A follower that acknowledges an entry before it is durably on disk can lose it in a power failure, and with it an entry the leader counted as committed. Independent testing has found exactly this bug in real systems more than once.
- **Stepping back one entry at a time is slow.** A follower that is far behind needs many round trips. Implementations have the follower report where the conflict is, so the leader can jump back in one go.
- **Leader and majority set the pace.** Every write waits for the leader's disk and for the fastest majority. One slow follower is harmless. A slow leader hurts everyone.
- **Applying is separate from committing.** A server must never apply an entry before it is committed, and must apply entries strictly in order. Getting either wrong breaks the state machine quietly.

## Check yourself

<details class="check">
<summary>A follower's log has terms [1, 1, 2]. It receives AppendEntries with prev_index = 3, prev_term = 3. What does it reply, and what does the leader do next?</summary>
<p>It refuses: its entry at index 3 has term 2, not 3. The leader steps back and retries with prev_index = 2 and the term of its own entry there. If that matches, the follower deletes its index 3 and takes the leader's entries from 3 onward.</p>
</details>

<details class="check">
<summary>Why is it safe for a leader to delete entries from a follower's log?</summary>
<p>The leader holds every committed entry, because servers refuse to vote for a candidate with a less up-to-date log. Anything in a follower's log that conflicts with the leader's was therefore never committed, and no client was ever told it was safe.</p>
</details>

<details class="check">
<summary>Two candidates have logs with terms [1, 1, 2] and [1, 1, 1, 1]. Which is more up to date, and why is length not the test?</summary>
<p>The first, because its last entry has the higher term. A later term means it heard from a more recent leader. The longer log may be full of entries from an old leader that were never committed.</p>
</details>

<details class="check">
<summary>A new leader in term 5 finds an entry from term 4 on three of five servers. May it tell the client that entry is committed?</summary>
<p>Not yet. Raft never commits an entry from an earlier term by counting copies, because such an entry can still be overwritten (Figure 8). The leader appends and replicates an entry of term 5. When that is on a majority, the term-4 entry is committed along with it.</p>
</details>

<details class="check">
<summary>In the five-server sequence of Step 5, the leader of term 4 has its term-2 entry on three servers. Which server could still erase it, and which votes would it get?</summary>
<p>S5, whose log ends with a term-3 entry. S2 and S3 end in term 2 and S4 in term 1, so all three would grant their votes: by the last-entry test S5 is more up to date than each of them. With its own vote that is four of five.</p>
</details>

<details class="check">
<summary>A leader's commit index is 7. A follower has 9 entries. After a leader change, which of the follower's entries might be deleted, and which never?</summary>
<p>Entries 8 and 9 might be: they are not known to be committed, and a new leader may hold different entries there. Entries 1 to 7 never: every possible leader holds them, so the consistency check will match at or after index 7.</p>
</details>
