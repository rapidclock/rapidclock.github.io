---
title: "Raft: Replicating the Log Safely"
description: The second half of Raft. How a leader copies its log to followers, repairs logs that have diverged, decides when an entry is committed, and why a newly elected leader can never lose committed data.
kind: concept
level: Advanced
time: 80 min
prereqs:
  - /distributed-systems/consensus/raft-leader-election/
next:
  - /distributed-systems/consensus/raft-in-production/
  - /distributed-systems/consensus/raft-server/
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

This one check has a strong consequence. If two logs have an entry with the same index and the same term, then **the two logs are identical up to that point**. The paper calls it the Log Matching Property.

It rests on two simple facts. First, a term has only one leader, and that leader writes each index only once. So the pair (index, term) names exactly one command in the whole cluster. Second, an entry is only accepted when the entry *before* it matches. That one was accepted under the same condition, and so was the one before it, all the way back to the beginning.

If you use Git, you know this already. Every commit names the commit before it. So when you and a colleague both have the commit `3f2a91c`, you both have the same history behind it, and nobody has to compare the files. And Git refuses your push when the server has a commit that you do not know. That is the refusal of the follower.

### Step 3: Repairing a follower

When a follower refuses, the leader steps back one entry and tries again, offering the entry before. It keeps stepping back until the follower accepts. That is the last point where the two logs agree.

A refusal is no reason to become nervous. The follower has just heard from its leader, so it resets its silence as with any other heartbeat. Without that, a follower that is far behind would start an election before the leader has found the right place.

From there the leader sends everything after. The follower **deletes** its entries that conflict and takes the leader's.

In the picture above, follower B's entries at indexes 4 and 5 are from term 2. They are removed and replaced with the leader's term-3 entries. Is that safe? Yes. Those entries were never committed, or they would be in the leader's log. The next step shows why.

### Step 4: Only an up-to-date server may lead

Here is the rule from the election page that was postponed. A server refuses its vote to a candidate whose log is **less up to date** than its own. Compare the last entries: the higher term wins, and if the terms are equal, the longer log wins.

Why this is enough: a committed entry is on a majority. A candidate needs votes from a majority. The two majorities share at least one server. That server holds the committed entry and will refuse any candidate that lacks it. So **every elected leader already holds every committed entry**. The paper calls this Leader Completeness.

Stop for a moment, because something is missing. The voter compares only the *last* entries. How can that tell it anything about an entry in the middle? Say the voter has the committed entry and gives its vote. There are two cases.

- *Both last entries have the same term.* Then both logs were written by the same leader, and the longer one contains the shorter one. The candidate's log is at least as long, so it has the entry too.
- *The candidate's last entry has a higher term.* Then a later leader wrote it. That leader had been elected by this same rule, so it already had the committed entry. (If there were several leaders in between, this is a chain: the first leader after the commit had the entry by this argument, the next one got it from a voter in the same way, and so on, one after the other.) And by Step 2, whoever has its last entry has everything before it.

This is the same guarantee as the "adopt the highest-ballot value" rule in [Paxos](/distributed-systems/consensus/paxos/). Paxos lets anyone win and then makes the winner learn what it missed. Raft stops anyone who missed something from winning. The effect is that in Raft, data only ever flows from leader to follower.

### Step 5: The subtle rule about old terms

An entry from an **earlier** term can sit on a majority and still be overwritten. This is the part of Raft that surprises people, so here is the sequence, which is Figure 8 of the paper. Five servers. Each column is a log index and each number is the term of the entry there.

```text
(a) S1 leads term 2. It gets one entry onto S2, then crashes.
    S1  1 2          S2  1 2          S3  1      S4  1      S5  1

(b) S5 wins term 3 with votes from S3 and S4, who have nothing newer.
    It takes a different command at index 2, then crashes too.
    S5  1 3

(c) S1 restarts and wins term 4 with votes from S2, S3 and S4. It
    writes a first entry of its own at index 3. Nobody else has that
    one yet. But its old term-2 entry now reaches S3.
    S1  1 2 4        S2  1 2          S3  1 2    S4  1      S5  1 3
```

Look at index 2 in (c). The term-2 entry is on S1, S2 and S3: three of five. Is it committed? Suppose the leader says yes and tells the client.

```text
(d) S1 crashes. S5 stands for term 5. Its last entry has term 3.
    S2, S3 and S4 end in term 2, 2 and 1, so all three vote for it.
    S5 leads and overwrites index 2 everywhere with its term-3 entry.
```

A "committed" entry has been erased, and every step obeyed the rules so far. The voting restriction did not help, because S5's log really was more up to date by the test of the last entry's term. The second case of Step 4 does not hold here: S5 wrote its term-3 entry without ever having seen the term-2 entry, because at that time only two servers had it.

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
- **"A follower's log is never rewritten."** Its *uncommitted* tail can be deleted and replaced by the leader's. What is never rewritten is anything at or below *its own* commit index.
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

You will build the pieces of Raft's log machinery as four functions: the follower's check that accepts or rejects new entries, the leader's loop that walks back until a follower agrees, and two rules for how far an entry counts as committed, one for the leader and one for the followers. A log is a plain list of `(term, command)` pairs.

### Build 1: Represent the log

```python
Entry = tuple[int, str]  # (term, command)
```

The term stored in each entry is what lets two servers compare histories cheaply. Comparing one entry is as good as comparing everything before it.

The paper numbers log positions from 1. A Python list numbers from 0. The code keeps the paper's numbering for messages and subtracts 1 when it touches the list. Off-by-one errors are the most common bug in hand-written Raft, so write the convention down before you start.

### Build 2: The follower's consistency check

The leader never sends entries on their own. It also says which entry comes immediately before them: its index and its term. The follower accepts only if it has that exact entry.

```python
def append_entries(
    log: list[Entry], prev_index: int, prev_term: int, entries: list[Entry]
) -> bool:
    """Follower side. Indexes count from 1, as in the paper. 0 is 'before the log'."""
    if prev_index > len(log):
        return False  # a gap: I am missing entries before these
    if prev_index > 0 and log[prev_index - 1][0] != prev_term:
        return False  # same index, different term: our histories differ
```

Two ways to fail. The follower's log is too short to contain the previous entry, or it has an entry at that position from a different term, which means the two histories split at or before that point. Either way the follower answers "no" and leaves its log alone.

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

If the follower has the *same* entry there already, neither branch fires and nothing happens. That makes the handler safe to call twice with the same message, which matters because leaders send again when an answer is missing.

### Build 4: The leader walks back

The leader does not know where a follower's log parts from its own, so it guesses optimistically and steps back on each refusal.

```python
def replicate(leader: list[Entry], follower: list[Entry]) -> int:
    """Leader side: step back until the follower accepts. Returns the tries."""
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
def leader_commit(
    match_index: list[int], log: list[Entry], term: int, commit: int
) -> int:
    """The new commit index: on a majority, and written in the leader's own term."""
    on_majority = sorted(match_index, reverse=True)[len(match_index) // 2]
    if on_majority > commit and log[on_majority - 1][0] == term:
        return on_majority
    return commit  # nothing new
```

Sort the positions from highest to lowest and take the one in the middle. With five servers that is the third highest, and at least three servers hold everything up to it.

The condition after it is the subtle rule from Step 5. The leader only counts an entry as committed this way if the entry is from its own current term. Older entries become committed indirectly, when an entry of the current term after them commits. If there is nothing new, the old value stays. A commit index never goes back.

### Build 6: How far may a follower apply?

With every message, the leader also tells the followers how far its log is committed. A follower must not simply believe that number.

```python
def follower_commit(commit: int, told: int, prev_index: int, sent: int) -> int:
    """How far a follower may apply, after it accepted `sent` entries."""
    return max(commit, min(told, prev_index + sent))
```

Imagine a follower that still has an old entry at index 4, from a leader that failed. It gets a heartbeat with no entries in it: "the entry before is number 3, and we are committed up to 4." The check at index 3 succeeds. But the follower's own entry 4 is not the one that is committed. All it knows is that its log agrees with the leader's *up to what this message checked*, which is `prev_index + sent`. So it takes the smaller of the two numbers.

### Build 7: Repair two broken followers

```python
def terms(log: list[Entry]) -> str:
    return " ".join(str(term) for term, _ in log)

leader = [(1, "a"), (1, "b"), (2, "c"), (3, "d"), (3, "e")]
short = [(1, "a"), (1, "b")]
diverged = [(1, "a"), (1, "b"), (2, "c"), (2, "x"), (2, "y")]
print("leader   ", terms(leader))
for name, follower in [("short", short), ("diverged", diverged)]:
    before = terms(follower)
    tries = replicate(leader, follower)
    print(f"{name:9} {before:9} -> {terms(follower)}", end="   ")
    print(f"tries: {tries}, same as the leader: {follower == leader}")

print("the leader's commit index, so far 2")
for stored in ([5, 4, 4, 2, 1], [5, 3, 3, 2, 1]):  # one number per server
    print(f"  stored up to {stored}: {leader_commit(stored, leader, 3, 2)}")

print("a follower with an old entry at 4 gets a heartbeat: 'committed up to 4'")
print("  it checked up to 3, so it applies up to", follower_commit(2, 4, 3, 0))
```

The short follower needs 4 tries: the leader steps back from index 5 to index 2 before the check passes. The diverged one needs 3: the check passes at index 3, and its two entries from term 2 are thrown away. On `[5, 4, 4, 2, 1]` index 4 is on three servers and is from term 3, so it commits. On `[5, 3, 3, 2, 1]` the majority position is index 3, a term-2 entry, so the commit index stays at 2.

### Check it

- Both followers must end exactly equal to the leader.
- Calling `replicate` a second time must take 1 try and change nothing.
- An entry at or below a follower's *own* commit index must never be deleted. Pass that number into `append_entries` and write `assert slot >= commit` in front of the `del`.
- Break it on purpose: delete the term comparison in the consistency check, so that only the length counts. The program now says `diverged  1 1 2 2 2 -> 1 1 2 2 2   tries: 1, same as the leader: False`. The follower says yes at the first try and keeps `x` and `y` for ever. Two servers hold different commands at the same index, and nobody notices.
- Break it once more: let `follower_commit` return `told`. The last line says 4, and the follower carries out a command that the cluster has thrown away.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Walk back faster.** On a refusal, let the follower say where the leader should try next: at the first entry of its own wrong term, or right after its last entry if its log is too short. Try it with 3 common entries and 200 new ones, once for a follower that is only short and once for one with 140 wrong entries from two old terms. (201 tries become 2 for the short one, and 201 become 4 for the other)
2. **Who may lead?** Write `up_to_date(my_log, last_index, last_term)` and let the servers of Step 5 vote for S5 in (d). Then give S2 and S3 the term-4 entry and vote again. (First S2, S3, S4 and S5 itself, which is enough. Afterwards only S4 and S5)
3. **Break a promise.** Play the five servers of Step 5 with the functions of this page. Once S1 counts copies of an old entry, once it does not. What did it tell its client, and what do all servers hold at the end? (Counting old entries, S1 promises something that nobody has afterwards. With the rule, it promises nothing)
4. **A log in a file.** Rewriting a long log for every entry is too slow. Append one line per entry instead. Now the last line may be cut off anywhere. Put a checksum in front of each line, and write a function that reads all finished lines and removes the rest. What must it do if a line in the *middle* doesn't fit? (Cut the file after every possible number of bytes: you always get exactly the finished entries back, and can go on writing. With a damaged line in the middle, it stops and cuts nothing)

Now you have two halves of a server: the [election](/distributed-systems/consensus/raft-leader-election/) and the log. Joining them is a project of its own, and there are five decisions on the way that no paper makes for you. [A Complete Raft Server](/distributed-systems/consensus/raft-server/) does it step by step.

<details class="check" markdown="1">
<summary>Hint for exercise 3</summary>

You do not need messages, terms or elections. Take five lists and let `replicate(leader, follower)` do the copying. The story of Step 5 is five lines: S1 appends and copies to S2, S5 appends, S1 copies to S3, S1 appends its own entry, S5 copies to everybody.

Between the fourth and the fifth line, ask `leader_commit` what S1 may promise. For the wrong version, take the majority position without looking at the term.

</details>

<details class="check" markdown="1">
<summary>Solution 1: a whole term in one step</summary>

```python
# Goes below the program from "In code".
def append_or_hint(log, prev_index, prev_term, entries) -> int | None:
    """None if accepted. Otherwise the index to try next."""
    if prev_index > len(log):
        return len(log) + 1  # my log is too short: continue right after it
    if append_entries(log, prev_index, prev_term, entries):
        return None
    bad_term = log[prev_index - 1][0]
    first = prev_index
    while first > 1 and log[first - 2][0] == bad_term:
        first -= 1
    return first  # my whole term `bad_term` may be wrong


def replicate_fast(leader: list[Entry], follower: list[Entry]) -> int:
    next_index, tries = len(leader) + 1, 0
    while next_index is not None:
        tries += 1
        prev = next_index - 1
        prev_term = leader[prev - 1][0] if prev > 0 else 0
        next_index = append_or_hint(follower, prev, prev_term, leader[prev:])
    return tries


if __name__ == "__main__":
    old = [(1, "a")] * 3
    leader = old + [(5, "new")] * 200
    diverged = old + [(2, "x")] * 60 + [(3, "y")] * 80
    for name, follower in [("too short", old), ("diverged", diverged)]:
        slow, fast = follower[:], follower[:]
        print(f"{name:9} one by one: {replicate(leader, slow)} tries,", end=" ")
        print(f"by term: {replicate_fast(leader, fast)}", end=", ")
        print("both repaired:", slow == fast == leader)
```

```text
too short one by one: 201 tries, by term: 2, both repaired: True
diverged  one by one: 201 tries, by term: 4, both repaired: True
```

A follower whose log is too short has no wrong term to report. It reports its length. If you forget that case, the program breaks at the first follower that was away for a while.

</details>

<details class="check" markdown="1">
<summary>Solution 2: who may lead</summary>

```python
# Goes below the program from "In code".
def up_to_date(mine: list[Entry], last_index: int, last_term: int) -> bool:
    """Is a candidate with this last entry at least as far as I am?"""
    my_last_term = mine[-1][0] if mine else 0
    return (last_term, last_index) >= (my_last_term, len(mine))


def voters(logs: dict[str, list[Entry]], candidate: str) -> list[str]:
    index, term = len(logs[candidate]), logs[candidate][-1][0]
    return [name for name, log in logs.items() if up_to_date(log, index, term)]


if __name__ == "__main__":
    picture = {"S1": "124", "S2": "12", "S3": "12", "S4": "1", "S5": "13"}
    logs = {name: [(int(t), "?") for t in row] for name, row in picture.items()}
    print("in (d), S5 gets votes from", *voters(logs, "S5"))
    for name in ("S2", "S3"):
        logs[name].append((4, "?"))
    print("with the term-4 entry on S1, S2 and S3:", *voters(logs, "S5"))
```

```text
in (d), S5 gets votes from S2 S3 S4 S5
with the term-4 entry on S1, S2 and S3: S4 S5
```

Python compares pairs from left to right: first the terms, and only if they are equal the lengths. That is exactly the rule. S5 votes for itself, so in (d) it has four votes of five.

</details>

<details class="check" markdown="1">
<summary>Solution 3: the five servers as a program</summary>

```python
# Goes below the program from "In code".
def five_servers(count_old_entries: bool) -> None:
    s1, s2, s3, s4, s5 = logs = [[(1, "start")] for _ in range(5)]
    s1.append((2, "pay the rent"))  # (a) S1 leads term 2
    replicate(s1, s2)
    s5.append((3, "buy a boat"))  # (b) S5 leads term 3
    replicate(s1, s3)  # (c) S1 leads term 4 and goes on copying
    s1.append((4, "first entry of term 4"))

    stored = [3, 2, 2, 1, 1]  # how far each log agrees with the leader's
    commit = leader_commit(stored, s1, 4, 1)
    if count_old_entries:
        commit = sorted(stored, reverse=True)[2]
    promised = [command for _, command in s1[1:commit]]
    print("  S1 tells the clients that this is safe:", promised)

    for log in logs:  # (d) S5 leads term 5
        replicate(s5, log)
    kept = [command for _, command in s2]
    print("  after S5 took over, every server has:", kept)
    print("  a promise is broken:", not set(promised) <= set(kept))


if __name__ == "__main__":
    print("counting entries of old terms:")
    five_servers(count_old_entries=True)
    print("counting only entries of the own term:")
    five_servers(count_old_entries=False)
```

```text
counting entries of old terms:
  S1 tells the clients that this is safe: ['pay the rent']
  after S5 took over, every server has: ['start', 'buy a boat']
  a promise is broken: True
counting only entries of the own term:
  S1 tells the clients that this is safe: []
  after S5 took over, every server has: ['start', 'buy a boat']
  a promise is broken: False
```

In the second run the rent is lost as well! But nobody was told that it was paid. The client of S1 got no answer, asks the next leader, and the command is written again. Raft does not promise to keep everything. It promises to keep what it has confirmed.

</details>

<details class="check" markdown="1">
<summary>Solution 4: a log file that survives a cut at any place</summary>

```python
# Goes below the program from "In code".
import json
import os
import tempfile
import zlib
from pathlib import Path


def add_line(path: Path, entry: Entry) -> None:
    text = json.dumps(entry).encode()
    with open(path, "ab") as file:
        file.write(b"%08x %s\n" % (zlib.crc32(text), text))
        file.flush()
        os.fsync(file.fileno())


def open_log(path: Path) -> list[Entry]:
    """Read all finished lines, and cut off what a crash left behind."""
    log, good = [], 0
    lines = path.read_bytes().splitlines(keepends=True)
    for number, line in enumerate(lines, start=1):
        checksum, _, text = line.partition(b" ")
        fits = checksum == b"%08x" % zlib.crc32(text[:-1])
        if not fits or not line.endswith(b"\n"):
            if number < len(lines):  # a crash can't do this
                raise OSError(f"line {number} is damaged. Cut nothing!")
            break
        log.append(tuple(json.loads(text)))
        good += len(line)
    os.truncate(path, good)
    return log


if __name__ == "__main__":
    entries = [(1, "set x to 1"), (1, "set y to 2"), (3, "delete x")]
    extra = (4, "go on")
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "log"
        ends = [0]
        for entry in entries:
            add_line(path, entry)
            ends.append(path.stat().st_size)
        whole, right = path.read_bytes(), 0
        for cut in range(len(whole) + 1):  # the power fails after `cut` bytes
            path.write_bytes(whole[:cut])
            finished = entries[: sum(end <= cut for end in ends) - 1]
            survived = open_log(path) == finished
            add_line(path, extra)
            right += survived and open_log(path) == finished + [extra]
        print(f"{right} of {len(whole) + 1} cuts survived")

        path.write_bytes(whole.replace(b"set y", b"set z"))  # line 2 rots
        try:
            open_log(path)
        except OSError as error:
            print(error)
```

```text
80 of 80 cuts survived
line 2 is damaged. Cut nothing!
```

The checksum is a short number computed from the text. If the line was only half written, the number does not fit. Note `os.truncate`. Without it, the next entry is glued to the broken half of the last one, and is lost with it.

And note when it does *not* cut. Each line is safe on the disk before the next one is begun, so a crash can leave only the *last* line unfinished. If a line in the middle doesn't fit, the disk has damaged something that was safe, and good entries follow behind it. Whoever cuts there throws away entries that were confirmed to clients. The server has to stop, and get a copy from another one. Databases keep their logs in the same way, and make the same distinction.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
follower, on AppendEntries(term, prev_index, prev_term, entries, leader_commit):
    if term < my term: refuse
    silence = 0            (a refusal below still counts as a heartbeat)
    if my log has no entry at prev_index with term prev_term: refuse
    for each new entry:
        if I have a different entry at that index:
            delete it and everything after it
        append the entry if I don't have it
    checked = prev_index + number of entries
    commit_index = max(commit_index, min(leader_commit, checked))
    accept, and say that I agree up to `checked`

leader, for each follower:
    send entries starting at next_index[follower]
    on refuse:  next_index[follower] = next_index[follower] - 1, try again
    on accept:  match_index[follower] = the index that the answer names

leader, to advance the commit index:
    N = the highest index stored on a majority
    if N > commit_index and log[N].term == my term: commit_index = N
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
Entry = tuple[int, str]  # (term, command)


def append_entries(
    log: list[Entry], prev_index: int, prev_term: int, entries: list[Entry]
) -> bool:
    """Follower side. Indexes count from 1, as in the paper. 0 is 'before the log'."""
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
    """Leader side: step back until the follower accepts. Returns the tries."""
    next_index = len(leader) + 1
    tries = 0
    while True:
        tries += 1
        prev = next_index - 1
        prev_term = leader[prev - 1][0] if prev > 0 else 0
        if append_entries(follower, prev, prev_term, leader[prev:]):
            return tries
        next_index -= 1


def leader_commit(
    match_index: list[int], log: list[Entry], term: int, commit: int
) -> int:
    """The new commit index: on a majority, and written in the leader's own term."""
    on_majority = sorted(match_index, reverse=True)[len(match_index) // 2]
    if on_majority > commit and log[on_majority - 1][0] == term:
        return on_majority
    return commit  # nothing new


def follower_commit(commit: int, told: int, prev_index: int, sent: int) -> int:
    """How far a follower may apply, after it accepted `sent` entries."""
    return max(commit, min(told, prev_index + sent))


def terms(log: list[Entry]) -> str:
    return " ".join(str(term) for term, _ in log)


if __name__ == "__main__":
    leader = [(1, "a"), (1, "b"), (2, "c"), (3, "d"), (3, "e")]
    short = [(1, "a"), (1, "b")]
    diverged = [(1, "a"), (1, "b"), (2, "c"), (2, "x"), (2, "y")]
    print("leader   ", terms(leader))
    for name, follower in [("short", short), ("diverged", diverged)]:
        before = terms(follower)
        tries = replicate(leader, follower)
        print(f"{name:9} {before:9} -> {terms(follower)}", end="   ")
        print(f"tries: {tries}, same as the leader: {follower == leader}")

    print("the leader's commit index, so far 2")
    for stored in ([5, 4, 4, 2, 1], [5, 3, 3, 2, 1]):  # one number per server
        print(f"  stored up to {stored}: {leader_commit(stored, leader, 3, 2)}")

    print("a follower with an old entry at 4 gets a heartbeat: 'committed up to 4'")
    print("  it checked up to 3, so it applies up to", follower_commit(2, 4, 3, 0))
```

</div>
</div>

Output:

```text
leader    1 1 2 3 3
short     1 1       -> 1 1 2 3 3   tries: 4, same as the leader: True
diverged  1 1 2 2 2 -> 1 1 2 3 3   tries: 3, same as the leader: True
the leader's commit index, so far 2
  stored up to [5, 4, 4, 2, 1]: 4
  stored up to [5, 3, 3, 2, 1]: 2
a follower with an old entry at 4 gets a heartbeat: 'committed up to 4'
  it checked up to 3, so it applies up to 3
```

Look at the second number of the commit index. Entry 3 is on a majority, but it is from term 2 and the leader is in term 3. The leader does not commit it by counting. It will be committed when an entry of term 3 after it is.

## At work: what "saved" really means

Raft depends on one small sentence in its fine print: a server saves its term, its vote and its log *before it answers*. That sounds easy. Two things about it go wrong in ordinary programs every day, also in programs that have never heard of Raft.

**Saving a small file.** Any program that keeps a bit of state in a file has this problem. The obvious way first empties the old file and then writes the new content. If the machine stops in between, both are gone.

```python
import json
import os
import tempfile
from pathlib import Path


class PowerCut(Exception):
    pass


def save_badly(path: Path, state: dict, cut: bool = False) -> None:
    text = json.dumps(state)
    with open(path, "w") as file:  # "w" empties the old file at once
        if cut:
            file.write(text[: len(text) // 2])
            raise PowerCut
        file.write(text)


def save(path: Path, state: dict, cut: bool = False) -> None:
    text = json.dumps(state)
    new = path.with_suffix(".new")
    with open(new, "w") as file:  # the old file is not touched
        if cut:
            file.write(text[: len(text) // 2])
            raise PowerCut
        file.write(text)
        file.flush()  # from this program to the operating system
        os.fsync(file.fileno())  # from the operating system to the disk
    os.replace(new, path)  # the new file takes over the name, in one step


def load(path: Path) -> str:
    try:
        return str(json.loads(path.read_text()))
    except json.JSONDecodeError:
        return "cannot be read"


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        for way in (save_badly, save):
            path = Path(folder) / f"{way.__name__}.json"
            way(path, {"term": 7, "voted_for": "n2"})
            try:
                way(path, {"term": 8, "voted_for": "n4"}, cut=True)
            except PowerCut:
                pass
            print(f"{way.__name__:10} after the power cut: {load(path)}")
```

```text
save_badly after the power cut: cannot be read
save       after the power cut: {'term': 7, 'voted_for': 'n2'}
```

This is not a rare accident. We let a program save its state all the time and killed it at 60 random moments. Saved the first way, the file could not be read after 56 of them. Saved the second way, it was fine every time. Remember the three steps: *write a new file, `fsync` it, rename it*. (Whoever wants to be completely safe also calls `os.fsync` on the folder afterwards, so that the new name is on the disk too.) Better still, let [SQLite](https://docs.python.org/3/library/sqlite3.html) do it.

**Knowing what an OK is worth.** Every system says "saved", and they do not mean the same thing.

| You get an OK from | At that moment your data is |
| --- | --- |
| `file.write(...)` | in the memory of your own program. It is gone when the program is killed |
| `file.flush()` | in the memory of the operating system. It survives the end of your program, but not a power cut |
| `os.fsync(...)`, and a `COMMIT` in PostgreSQL or SQLite | on this disk. It survives a power cut, but not the loss of the disk |
| etcd and other stores built on Raft | on the disks of a majority |
| Kafka with `acks=all` | in the *memory* of all replicas that keep up. It relies on them not losing power at the same moment |
| Redis with its log file turned on | in the memory of one machine. It goes to the disk once a second |

These are the normal settings, and most of them can be changed. None of them is wrong. The mistake is not to know which one you have. In December 2025 a test of the message system NATS showed that it confirmed every message at once and wrote it to the disk [only every two minutes](https://jepsen.io/analyses/nats-2.12.1). So ask of every OK: which disaster does it survive? The end of a program, a power cut, the loss of a machine, the loss of a building?

## At work: a client that comes back

The other idea of this page is useful whenever *somebody copies a list and was away for a while*: a phone that shows your orders, a browser that listens to a chat, a job that reads events. It comes back and says "I have everything up to number 4". Is that enough?

Think of follower B at the top of the page. It also had entries 4 and 5, but the wrong ones. A number says how *many* you have, not *which*. Raft writes the term next to it. In an ordinary program, give the whole list a name, which changes whenever the list may have been started again: after a restore from a backup, after a move to another server.

```python
class Feed:
    """The server's side of a list that clients follow."""

    def __init__(self, epoch: str, events: list[str]) -> None:
        self.epoch, self.events = epoch, events

    def since(self, epoch: str, have: int) -> tuple[str, list[str]]:
        """The client has `have` events of the list `epoch`. What does it need?"""
        if epoch == self.epoch:
            return "add", self.events[have:]
        return "start over", self.events[:]


class Phone:
    def __init__(self) -> None:
        self.epoch, self.events = "", []

    def catch_up(self, feed: Feed) -> None:
        answer, events = feed.since(self.epoch, len(self.events))
        if answer == "start over":
            self.epoch, self.events = feed.epoch, []
        self.events += events
        print(f"  {answer:10} -> orders {' '.join(self.events)}")


if __name__ == "__main__":
    phone = Phone()
    monday = Feed("monday", ["1", "2", "3"])
    phone.catch_up(monday)
    monday.events.append("4")
    phone.catch_up(monday)
    print("the server breaks, and comes back with a backup that ends at order 2")
    tuesday = Feed("tuesday", ["1", "2", "5", "6", "7"])
    phone.catch_up(tuesday)
    print("with the number alone, the phone would show orders 1 2 3 4", *tuesday.events[4:])
```

```text
  start over -> orders 1 2 3
  add        -> orders 1 2 3 4
the server breaks, and comes back with a backup that ends at order 2
  start over -> orders 1 2 5 6 7
with the number alone, the phone would show orders 1 2 3 4 7
```

With the number alone, the phone shows two orders that no longer exist, misses two that do, and never finds out. With the name, it notices at once. Raft then walks back to the last common entry. For a list on a phone, starting over is simpler and good enough.

You will meet both numbers under other names. A browser that reconnects to a [stream of server-sent events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) sends the id of the last event it saw, and what you write into that id is up to you: put the epoch in. Kafka's replicas compare the *leader epoch* of their last entry before they go on copying.

## Pitfalls at work

The steps above prove that a committed entry is never lost. The proof leans on two things that the program must really do: every server remembers what it said yes to, and the leader counts the right answers. This section is about both. Each heading is a question that somebody with experience asks of anything that waits for "a majority has it". Ask it of your own system first. Then read what it finds.

### A server has forgotten something that it confirmed. May it still vote?

**It shows itself like this.** After a power cut in the server room, the cluster comes back by itself within a minute. A week later, a customer proves with a screenshot that a payment was confirmed. No server has it.

Limits says that a follower which answers before its entry is on the disk can lose it. Here is what follows from that on the next morning, and what to do with such a machine.

```python
# This one stands alone.
def after_the_power_cut(s2_saved_first: bool, s2_votes: bool) -> str:
    """Three servers. "pay 50" is on s1 and s2, and the client was told
    that it is saved. Then the power fails in the whole room."""
    logs = {"s1": ["a", "b", "pay 50"], "s2": ["a", "b", "pay 50"],
            "s3": ["a", "b"]}
    if not s2_saved_first:
        logs["s2"].pop()  # it was in memory only
    # s1 checks its disk for ten minutes. s2 and s3 are up at once.
    up = ["s2", "s3"] if s2_votes else ["s3"]
    if len(up) < 2:
        up.append("s1")  # no majority: nothing happens until s1 is back
    leader = max(up, key=lambda name: len(logs[name]))
    if len(logs[leader]) < 3:
        logs[leader].append("pay 70")  # the next client's command
    for name in logs:  # the leader repairs the others, as in Step 3
        logs[name] = list(logs[leader])
    return f"{leader} leads, and place 3 holds {logs['s1'][2]!r}"


if __name__ == "__main__":
    print("s2 saved before it answered:    ", after_the_power_cut(True, True))
    print("s2 answered first, and votes:   ", after_the_power_cut(False, True))
    print("s2 answered first, has no vote: ", after_the_power_cut(False, False))
```

```text
s2 saved before it answered:     s2 leads, and place 3 holds 'pay 50'
s2 answered first, and votes:    s2 leads, and place 3 holds 'pay 70'
s2 answered first, has no vote:  s1 leads, and place 3 holds 'pay 50'
```

In the second run, s2 had said yes to "pay 50" while the entry was still in memory. After the cut it came back without it, with the same name and the same right to vote. It and s3 are a majority, both logs end at "b", and the rule of Step 4 has nothing to object to. The new leader put another command at place 3. When s1 returned with the only copy of "pay 50", the leader removed it, as Step 3 says it must. Every rule was kept. One of the servers had broken its word.

In the third run, s2 has no vote. Then one server is not a majority, the cluster stands still for ten minutes until s1 is back, and nothing is lost.

**What to do.**

- **A server that may have lost anything comes back as a new member.** That means after a disk was replaced, after a restore from a backup, after a start from an older picture of a virtual machine, and whenever you can't be sure. Take it out of the list of members, empty it, and add it as new. It gets a new name, it is filled from the leader, and it votes only when it has caught up. [Raft in Production](/distributed-systems/consensus/raft-in-production/) shows the steps.
- **Never start a member under its old name with older data.** The cluster has no way to see it.
- **Test what your disk does.** [At work](#at-work-what-saved-really-means) has the table of what an OK is worth. A disk in a cheap machine or in a cloud may report "written" before it is. Cut the power in a test and compare.

**The question:** "can this machine come back with less than it had when it last said yes?"

### Whose yes did I count, and to what?

**It shows itself like this.** A home-made copy of this scheme, "the leader waits for two of the other four", loses a confirmed entry about once a month, always on a day with a bad network.

"More than half have it" sounds like counting to three. But answers arrive late, twice, and from an earlier time, and a plain count takes them all.

```python
# This one stands alone.
Yes = tuple[str, int, int]  # (who says yes, in which term, up to which place)


def committed_v1(answers: list[Yes]) -> bool:
    return len(answers) >= 2  # the leader itself and two more are three of five


def committed_v2(answers: list[Yes], term: int, place: int) -> bool:
    others = {who for who, t, up_to in answers if t == term and up_to >= place}
    return len(others) >= 2  # different servers, this term, this place


if __name__ == "__main__":
    # Five servers. The leader of term 5 has just written place 8, and waits.
    cases = {
        "b and c say yes to place 8": [("b", 5, 8), ("c", 5, 8)],
        "b's yes arrives twice": [("b", 5, 8), ("b", 5, 8)],
        "b, and a late yes of c from term 3": [("b", 5, 8), ("c", 3, 8)],
        "b, and c says yes to place 7": [("b", 5, 8), ("c", 5, 7)],
    }
    for name, answers in cases.items():
        v1, v2 = committed_v1(answers), committed_v2(answers, term=5, place=8)
        print(f"{name:36} v1: {v1!s:5}  v2: {v2}")
```

```text
b and c say yes to place 8           v1: True   v2: True
b's yes arrives twice                v1: True   v2: False
b, and a late yes of c from term 3   v1: True   v2: False
b, and c says yes to place 7         v1: True   v2: False
```

Each of the last three rows is two messages, and `v1` sees the number two. One server answered twice, because its first answer seemed lost and it sent it again. One answer is from term 3 and speaks of what stood at place 8 *then*, which was another entry. One says yes up to place 7 only. In all three, one other server has the entry, and the leader tells the client that three do.

The page said it in another place: a number says how *many* you have, not *which*. That holds for answers as well as for entries.

**What to do.** Count *who*, and not how many messages: keep, for each other server, the highest place that it has confirmed in the *current* term, and compute the majority from that table. Throw away any answer that carries an older term. This is not only Raft. "Two managers must approve" has the same three traps: the same manager clicks twice, an approval is for the old version of the document, an approval is for another document.

**The question:** "if every answer came twice and one came from last week, what would my count say?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**One entry for each trip to the disks. How many entries fit into one trip?** A shop needs 5,000 orders a second from a store with three machines. Each order takes 1 ms on the way and 2 ms on the follower's disk, and the store manages 333 a second.

One order after the other is 1,000 / 3 = 333 a second, and the usual three proposals don't get there. Five machines: still 333, since every order still goes to all of them, and now two answers are needed. Disks that are twice as fast: 1 + 1 = 2 ms, so 500. Answering before the disk has finished: 1,000, and the promise is gone, because after a power cut orders are missing that customers saw as "saved".

The disk needs about as long for 15 KB as for 1 KB. So put many entries into one trip: **whatever came in while the last trip was under way goes out together**, as one message and one write. At 5,000 orders a second, 15 arrive in 3 ms. With 100 in a trip there is room for about 33,000 a second. An order waits for the end of the trip that is under way and then for its own: about 6 ms.

Don't add a timer for this ("collect for 50 ms, then send"). In quiet hours every order would wait 50 ms for nothing. The trip that is under way is the timer. When it ends, take what is there, even if it is a single order.

The promise stays what it was. "Saved" is said when the trip that holds this order is on two of three disks, and then to all customers of that trip. If the leader dies in the middle, the next leader has all of the trip, the first part of it, or nothing, and none of these customers has heard "saved". They ask again with the same order number.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A cluster of three runs in containers. To "repair" a member that misbehaves, the team deletes its container and its disk, and the platform starts a fresh one with the same name. After the second such repair in one week, some keys have old values.</summary>

*May it still vote?* Each fresh container came back empty under its old name and voted. After the first repair, every entry was still on the two others. The second repair emptied one of those two before the first had caught up. Then an entry that was held by exactly those two was gone, and an empty server with a vote helped elect a leader without it. Remove the member from the list first, and add the new container as a new member. And repair one at a time, and only when all three are in step.

</details>

<details class="check" markdown="1">
<summary>A team turns off "sync to disk on every write" on its three database servers, "because a majority has every entry anyway, so one machine may lose its memory". The servers stand in one rack. After a short power failure, the last two seconds of orders are gone.</summary>

A majority had each entry in *memory*. The table in At work has this line: it relies on the machines not losing power at the same moment, and machines in one rack do. After the cut, all three came back with less than they had confirmed, so there was nobody to ask. Either each server saves before it answers. Or the copies stand where one event can't take a majority of them, as on the page about [quorums](/distributed-systems/replication/quorums/#which-machines-fail-together). The team had neither.

</details>

<details class="check" markdown="1">
<summary>A release needs "approval by two reviewers". The tool counts the rows in the table of approvals. A release went out that only one person had looked at.</summary>

*Whose yes did I count, and to what?* The reviewer pressed the button, the page hung, and they pressed again. That makes two rows from one person. Or the second row was an approval of last week's version, and the code had changed since. Count different people, and only approvals that carry the id of exactly this version. A unique rule on (release, version, reviewer) stops the double click where it is written.

</details>

## Where it shows up

A write to **etcd** follows this page. The leader appends the entry, sends AppendEntries, waits until a majority has it on disk, advances its commit index, applies the change to its key-value store and answers the client. One detail is faster than here: the leader sends the entry [while its own disk is still writing](https://github.com/etcd-io/raft), and counts itself only when that is done. The same path runs inside CockroachDB, TiKV, Consul and Kafka's controller.

## The paper

Sections 5.3 and 5.4 cover this page. The notes on the card say which figures to spend time on.

{% include paper.html id="ongaro-2014" %}

## Limits

- **Disk sync before reply, on every server.** A follower that acknowledges an entry before it is durably on disk can lose it in a power failure, and with it an entry the leader counted as committed. Independent testing has found exactly this bug in real systems more than once. What to do with such a machine afterward is a [pitfall above](#a-server-has-forgotten-something-that-it-confirmed-may-it-still-vote): it does not vote under its old name again.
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
<summary>A follower has 9 entries, and its own commit index is 7. After a leader change, which of its entries might be deleted, and which never?</summary>
<p>Entries 8 and 9 might be: they are not known to be committed, and a new leader may hold different entries there. Entries 1 to 7 never: every possible leader holds them, so the consistency check will match at or after index 7. This is about the follower's <em>own</em> commit index. If only the leader's is 7, the follower may still be full of entries from an old leader, and may lose entries long before number 7.</p>
</details>

<details class="check">
<summary>Your service keeps its settings in a JSON file and rewrites it whenever something changes. Once or twice a year it does not start, because the file is empty. What happened, and what do you change?</summary>
<p>The machine or the program stopped between emptying the old file and finishing the new content. Write a second file, call <code>flush</code> and <code>os.fsync</code>, and then <code>os.replace</code> it over the old one. After a crash you then find either the old settings or the new ones, and both can be read.</p>
</details>
