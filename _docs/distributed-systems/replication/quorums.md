---
title: Quorums and Leaderless Replication
description: Replicate without a leader by writing to several nodes and reading from several, sized so the two sets always overlap. The Dynamo design, its repair mechanisms, and what it does not guarantee.
kind: concept
level: Intermediate
time: 70 min
prereqs:
  - /distributed-systems/replication/leader-follower/
  - /distributed-systems/replication/consistency-models/
next:
  - /distributed-systems/replication/crdts/
  - /distributed-systems/scaling/consistent-hashing/
papers:
  - decandia-2007
  - gifford-1979
---

## The problem

With a [leader](/distributed-systems/replication/leader-follower/), every write depends on one machine. When it fails, writes stop until failover finishes, and failover is the risky part.

Around 2004, Amazon decided that for the shopping cart this was unacceptable. A customer must always be able to add an item, even with disks failing and data centers unreachable. Their answer was to remove the leader. Any replica accepts writes. The question becomes: with no single source of truth, how does a reader find the latest value?

## Building the idea

### Step 1: Write to several, don't wait for all

Keep each value on **N** replicas, often three. The cluster may have a hundred machines, but each key has its own N homes among them. To write, send the value to all N and call it a success once **W** of them confirm. A slow or dead replica does not hold you up, as long as W others answer.

### Step 2: Read from several, take the newest

Each value is stored with a version. To read, ask the replicas and wait for **R** answers. Return the one with the highest version.

### Step 3: Make the sets overlap

Here is the central idea. If

```text
R + W > N
```

then any R replicas and any W replicas must share at least one member. The reader is sure to ask at least one replica that has the latest write.

Why? Put a white stone on each of the W replicas that took the write, and a black stone on each of the R replicas that you ask. If there are more stones than replicas, two stones lie on the same one. That replica has the latest write, and it is asked. A group that is large enough for this is called a **quorum**.

With `N = 3`, `W = 2`, `R = 2` there are four stones on three replicas.

### Step 4: A write begins with a read

"The highest version" only works if a later write really gets a higher number. With a leader this is easy, because the leader counts. Here nobody leads. So who gives out the number?

The writer has to ask. It asks R replicas for their versions, takes the highest one, and adds one. Then it stores the value with this number. The stones guarantee that at least one of the R replicas has seen the last confirmed write, so the new number is higher.

The obvious shortcut is wrong: ask only the replicas that you are about to write to. With `N = 5`, `W = 2`, `R = 4`, the first write lands on replicas 1 and 2 and calls itself version 1. The second write goes to 3 and 4. They have never heard of a version 1, so it calls itself version 1 as well. Now two different values carry the same number, and a reader may return the older one, although both writes were confirmed one after the other. In Build 6 this happens in 750 of 2,500 cases.

### Step 5: Tune it

| Setting (N = 3) | Effect |
| --- | --- |
| W = 2, R = 2 | Balanced. One dead replica stops neither reads nor writes. |
| W = 3, R = 1 | Fast reads. One dead replica blocks all writes. |
| W = 1, R = 3 | One dead replica blocks all reads. And it blocks all writes too, because a write begins with a read. |
| W = 1, R = 1 | Fastest. No overlap, so reads may be stale. |

So the third line makes sense only where a write doesn't have to ask. That is so when every value is written once and never changed, such as a measurement. Or a clock gives out the numbers. Cassandra does it like that: the later time wins. It saves the question, and it brings back all the trouble of the page about [clocks](/distributed-systems/time/physical-clocks/).

### Step 6: Repair the stragglers

Replicas that missed a write need to catch up. Three mechanisms do it:

- **Read repair.** A reader that sees an old version on one replica writes the newest version back to it.
- **Anti-entropy.** A background process compares replicas and copies what is missing. Hash trees (Merkle trees), which summarise a large data set as a small tree of checksums, let two replicas find their differences without sending all the data.
- **Hinted handoff.** If a replica is down, another node keeps the write for it and passes it on when the replica returns.

All three assume that a replica which was away still has what it had before. A machine that comes back with an empty disk is [another matter](#does-a-machine-that-comes-back-still-know-what-it-confirmed).

### Step 7: Concurrent writes still conflict

Two clients write the same key at the *same* time. Both ask, both hear "version 1", and both store a version 2. Asking first does not help here, because neither could know of the other. The system must either detect the conflict with [vector clocks](/distributed-systems/time/vector-clocks/) and keep both versions, or choose one of them by some fixed rule and silently drop the other. One such rule is the later timestamp, with the [clock problems](/distributed-systems/time/physical-clocks/) that brings. A rule without a clock is the writer's name: a version is the pair of number and name, and between two equal numbers the name decides. Whatever the rule is, *every replica must apply the same one*. Otherwise some replicas keep one of the two values and some the other, both under the number 2, and nothing ever brings them together.

### Step 8: Is it like one copy now?

Not yet. Here are three replicas, `N = 3`, `W = R = 2`, and a write that is still on its way. It has reached only the first one.

```text
replica 1    replica 2    replica 3
   new          old          old

Ann asks 1 and 2:   new, old    she sees "new"
Bob asks 2 and 3:   old, old    he sees "old", and he came after Ann
```

That is the history that goes [back in time](/distributed-systems/replication/consistency-models/). It becomes worse if the writer crashes at this moment. Then the value sits on one replica, and whether a reader sees it depends on whom the reader asks, until somebody repairs it.

The cure is one more step. **A read writes back.** Before Ann gets her answer, the newest value is stored on W replicas. Then it does not matter any more what happened to the writer. The new value is on two of three, and Bob cannot miss it. Read repair does the same work, but many stores do it later, in the background. It has to happen *before* the answer.

**The second hole: a message that is late.** It is easy to overlook.  Ann sets the price to 29, and Bob sets it to 35 a little later:

```text
                             replica 1    replica 2    replica 3
Ann:  number 1, 29 euros        1: 29        1: 29     (still on its way)
Bob:  number 2, 35 euros     (slow)          2: 35        2: 35
Ann's last message arrives                                1: 29
```

Both writes were confirmed by two replicas. The next reader asks 1 and 3, finds 29 on both, and even writes it back. So the third replica must not simply store what arrives. **A replica never replaces a higher number by a lower one.** You have met this before. The [leader's epoch](/distributed-systems/replication/leader-follower/) works like that, and so does the version check: a number that only goes up, and a machine that refuses the lower one.

These are the three rules: a write asks first, a read writes back, and a replica refuses what is older. "Older" must mean the same to everybody, so equal numbers are decided by the writer's name, as in Step 7. With all of this, a single value on many machines behaves exactly like one copy. No leader, no election, and it goes on working as long as a majority is alive.

We let 2,000 random runs go through the checker from the page about consistency models, with messages that sometimes get stuck. Without the last two rules, 112 were not linearizable. With the write-back alone it was even 1,189, because now the readers send late messages, too. With all three rules, it was none. Then we added a second writer who picks the same number at the same moment. With the number alone, 45 of 1,000 runs were not like one copy. With number and name, it was none again. [The program for the 2,000 runs is below](#take-it-further), in a box of its own. It has one writer. The second writer is not in it.

One more warning. A **sloppy quorum** accepts writes on stand-in machines when the real homes of the key are not reachable. That keeps writes possible, and it breaks the counting with the stones, because some of them now lie somewhere else.

### Step 9: Where quorums end

So why does anybody need more than this? Because of one kind of operation: a write that **depends on what was read**.

```text
Ann reads:    1 ticket left        Bob reads:    1 ticket left
Ann writes:   0 tickets left       Bob writes:   0 tickets left
```

Every read and every write here was perfect, and the last ticket was sold twice. "Set the price to 29" needs a quorum. "Take one, if there is one" needs the machines to agree on *who comes first*, and that is [consensus](/distributed-systems/consensus/the-problem/). When you look at a system that has no leader, ask for each write: does it depend on what somebody read before? If not, quorums are enough. Try it on these six.

{% include drill.html id="ds-quorum-enough" %}

## What people get wrong

- **"R + W > N means I always read the latest value."** It means that if a write *completed* on W replicas and nothing else is going on, a read will find it. Writes that are still on their way, writes that failed half way and sloppy quorums all get through that condition.
- **"A quorum is a majority."** A quorum is whatever sets you chose so that the overlap you need is guaranteed. `W = 3, R = 1` on three replicas has no majorities for reads and still overlaps.
- **"A failed write did not happen."** It may sit on one replica, and read repair may later copy it to the rest. A write that reported failure can become the value everyone sees.
- **"The newest version wins, so nothing is lost."** "Newest" by wall-clock timestamp silently discards a concurrent write. Whether you lose data depends on how conflicts are detected, and timestamps are the lossy option.
- **"W = 1 is a small risk for a big speed-up."** With `R = 1` as well, reads right after a write are mostly stale: on five replicas a read hits the one fresh copy one time in five. Some milliseconds later the write has reached the others too. So the risk is large for a short time, and that is just when the person who wrote looks at the page.
- **"Leaderless means no coordination problems."** It trades failover for conflicts. The work moves from the system, which no longer orders writes, to the application, which must merge them.

## Try it yourself

{% include viz.html type="quorum" %}

Five replicas in a ring, each showing its value and version. Sliders set N, W and R.

1. Set `W = 3`, `R = 3`. Write, then read. The nodes that answered both are highlighted: the overlap.
2. Set `W = 2`, `R = 2`. Press **Read** several times until the read misses every node that took the write.
3. Turn on **read repair** and watch a stale replica get fixed by a read.
4. Take two replicas down. Which settings can still write? Which can still read?

## Build it by hand

You will build a brute-force proof of the quorum rule: try every possible write set and read set and count the reads that miss the write. Then a quorum read with read repair, and in the same way the rules that make many copies behave like one. Seeing the count hit exactly zero is worth more than the algebra.

### Build 1: What a replica holds

Each replica stores a value and a version number that grows with every write. Putting the version first means Python's `max` picks the newest.

```python
from itertools import combinations, product

Replica = tuple[int, str]  # (version, value)
```

### Build 2: Enumerate every write set and read set

A write with `W = 3` out of 5 succeeds once any three replicas have it. Which three depends on timing. `combinations(range(n), w)` lists every possible choice, and the same goes for which `r` replicas answer a read.

```python
def stale_reads(n: int, w: int, r: int) -> tuple[int, int]:
    """Try every choice of W replicas for a write and R replicas for the next read."""
    stale = total = 0
    for wrote in combinations(range(n), w):
        for asked in combinations(range(n), r):
            total += 1
            if not set(wrote) & set(asked):  # nobody we asked has the new value
                stale += 1
    return stale, total
```

`set(wrote) & set(asked)` is the intersection: the replicas that took the write *and* were asked by the read. If it is empty, nobody the reader asked has the new value, and the read is stale.

### Build 3: Run the table

```python
n = 5
for w, r in [(3, 3), (4, 2), (2, 4), (2, 3), (2, 2), (1, 1)]:
    stale, total = stale_reads(n, w, r)
    rule = "R + W > N " if r + w > n else "R + W <= N"
    print(f"N={n} W={w} R={r}  {rule}  stale reads: {stale:3} of {total}")
```

Whenever `R + W > N`, the stale count is 0 out of every possible combination. Drop to `R + W = N` and stale reads appear. These are the stones from Step 3, with every possible way to lay them.

### Build 4: A quorum read

The reader asks `R` replicas and takes the answer with the highest version.

```python
def read(replicas: list[Replica], asked: tuple[int, ...], repair: bool) -> Replica:
    newest = max(replicas[i] for i in asked)
    if repair:
        for i in asked:
            replicas[i] = newest  # read repair: bring stale replicas up to date
    return newest
```

`max(replicas[i] for i in asked)` compares `(version, value)` pairs, so the version decides. The `repair` branch is **read repair**: having learned the newest value, the reader writes it back to any replica it asked that was behind. Reads slowly heal the cluster as a side effect.

### Build 5: Watch repair happen

```python
replicas: list[Replica] = [(1, "old")] * 5
for i in (0, 1, 2):
    replicas[i] = (2, "new")  # a write with W = 3 reached replicas 0, 1, 2
print("read from 2, 3, 4:", read(replicas, (2, 3, 4), repair=True))
print("replicas after read repair:", [value for _, value in replicas])
```

The write reached replicas 0, 1 and 2. The read asks 2, 3 and 4. Replica 2 is the overlap that carries the new value, and after the read, 3 and 4 hold it too.

### Build 6: Who gives out the number?

`write` asks some replicas for the highest version and stores the next one. `missed` tries every combination: where the first write lands, where the second one lands, whom the writer asks, whom the reader asks. The second write comes after the first was confirmed, so the reader must always get "apple".

```python
def write(
    replicas: list[Replica], asked: tuple[int, ...], reached: tuple[int, ...], value: str
) -> None:
    """Ask some replicas for the highest version, then store the next one."""
    version = max(replicas[i] for i in asked)[0] + 1
    for i in reached:
        replicas[i] = max(replicas[i], (version, value))  # refuse what is older


def missed(ask_first: bool) -> tuple[int, int]:
    """Two confirmed writes, one after the other, then a read. N=5, W=2, R=4."""
    pairs, fours = list(combinations(range(5), 2)), list(combinations(range(5), 4))
    bad = total = 0
    for first, second, asked, reader in product(pairs, pairs, fours, fours):
        replicas: list[Replica] = [(0, "")] * 5
        write(replicas, asked, first, "zebra")
        write(replicas, asked if ask_first else second, second, "apple")
        total += 1
        bad += read(replicas, reader, repair=False)[1] != "apple"
    return bad, total
```

```python
for ask_first, name in ((False, "asks where it writes"), (True, "asks R replicas first")):
    print(f"writer {name:21}  newest value missed:", "{} of {}".format(*missed(ask_first)))
```

`asked if ask_first else second` is the whole difference. If the writer asks only where it writes, both writes may get the same number, and `max` decides by the alphabet. That is as good as chance.

### Build 7: A read that writes back

Now the picture from Step 8. The write has arrived at none, one, two or all three of the replicas when Ann reads, and Bob reads after her.

```python
def goes_back(write_back: bool) -> tuple[int, int]:
    """A write is still on its way. Two reads, one after the other: new, then old?"""
    pairs = list(combinations(range(3), 2))
    bad = total = 0
    for arrived, ann, bob in product(range(4), pairs, pairs):
        replicas: list[Replica] = [(2, "new")] * arrived + [(1, "old")] * (3 - arrived)
        total += 1
        bad += read(replicas, ann, repair=write_back) > read(replicas, bob, repair=False)
    return bad, total
```

```python
for write_back, name in ((False, "only looks"), (True, "writes back")):
    print(f"read {name:11}  new, then old again:", "{} of {}".format(*goes_back(write_back)))
```

Only 2 of 36 cases go wrong, and only in the short moment while a write is on its way. That is why nobody finds this mistake in a test, and why the write-back is worth its price: every read becomes as expensive as a write.

### Check it

- Every row with `R + W > N` must show 0 stale reads. `W=2, R=3` must show some.
- `W=1, R=1` on five replicas: 20 of 25 reads are stale. That is the moment right after the "ok". The write is on its way to the other four as well.
- With `ask_first` and with `write_back`, the count must be exactly 0.
- Break it on purpose: store `(value, version)` with the value first. `max` now compares strings, and "old" beats "new" alphabetically. The repair then writes "old" over the one good copy that it has asked, with the best intentions.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Who survives what?** For N = 5, go through all W with the smallest R that still overlaps. Which settings can still write, and which can still read, with one dead machine and with two? Remember that a write asks R machines first. (With two dead, only W = 3, R = 3 can do both)
2. **Two writers at the same moment.** Both ask before either of them has written, so both choose version 2. Let one reach replicas 0 and 1, and the other one 1 and 2. Add the writer's name, so that all readers agree. What is lost? (Every reader gets Bob's cart. Ann's was confirmed too, and it is gone)
3. **A stand-in keeps the letter.** N = 3, W = R = 2. Two of the three homes are down, and one write is taken by the third home and a stand-in. The homes come back before the stand-in has passed the value on. What does a read of these two return? (The old value, although R + W > N)

<details class="check" markdown="1">
<summary>The 2,000 random runs of Step 8, as a program</summary>

One client writes four times and two others read four times. Most messages take 1 to 3 milliseconds, and one in four gets stuck for 40. The whole network is the list `under_way`.

```python
import random
from collections.abc import Callable, Iterator
from itertools import product
from typing import NamedTuple


class Op(NamedTuple):
    kind: str
    value: int
    start: int
    end: int


def like_one_copy(ops: list[Op], value: int = 0) -> bool:
    """The checker from the page about consistency models, in short."""
    if not ops:
        return True
    first_end = min(op.end for op in ops)
    return any(
        like_one_copy(ops[:i] + ops[i + 1 :], op.value)
        for i, op in enumerate(ops)
        if op.start <= first_end and (op.kind == "write" or op.value == value)
    )


class World:
    """Three replicas, one who writes and two who read, and slow messages."""

    def __init__(self, seed: int, write_back: bool, refuse_older: bool) -> None:
        self.rng, self.now = random.Random(seed), 0
        self.write_back, self.refuse_older = write_back, refuse_older
        self.replicas = [(0, 0)] * 3  # (number, value)
        self.under_way: list[tuple[int, Callable]] = []
        self.history: list[Op] = []

    def later(self, action: Callable) -> None:
        delay = self.rng.choice((1, 2, 3, 40))  # now and then one gets stuck
        self.under_way.append((self.now + delay, action))

    def look(self, i: int, _: tuple) -> tuple:
        return self.replicas[i]

    def store(self, i: int, new: tuple) -> tuple:
        if not self.refuse_older or new > self.replicas[i]:
            self.replicas[i] = new
        return new

    def ask_three(self, what: Callable, data: tuple = ()) -> Iterator[None]:
        """Send to all three, and go on as soon as two have answered."""
        answers: list[tuple] = []

        def arrive(i: int) -> None:
            answer = what(i, data)
            self.later(lambda: answers.append(answer))

        for i in range(3):
            self.later(lambda i=i: arrive(i))
        while len(answers) < 2:
            yield
        return max(answers)

    def client(self, kind: str) -> Iterator[None]:
        for turn in range(1, 5):
            for _ in range(self.rng.randint(1, 5)):
                yield  # a short pause
            start = self.now
            newest = yield from self.ask_three(self.look)
            if kind == "write":
                newest = (newest[0] + 1, turn)  # the next number
            if kind == "write" or self.write_back:
                yield from self.ask_three(self.store, newest)
            self.history.append(Op(kind, newest[1], start, self.now))

    def run(self) -> list[Op]:
        clients = [self.client(kind) for kind in ("write", "read", "read")]
        while clients:
            self.now += 1
            due = [m for m in self.under_way if m[0] <= self.now]
            self.under_way = [m for m in self.under_way if m[0] > self.now]
            for _, action in due:
                action()
            clients = [c for c in clients if next(c, "done") != "done"]
        return self.history


if __name__ == "__main__":
    print("read writes back   older one refused   not like one copy")
    for back, refuse in product((False, True), repeat=2):
        runs = (World(seed, back, refuse).run() for seed in range(2_000))
        bad = sum(not like_one_copy(history) for history in runs)
        print(f"{back!s:18} {refuse!s:19} {bad:4} of 2000")
```

```text
read writes back   older one refused   not like one copy
False              False                112 of 2000
False              True                  85 of 2000
True               False               1189 of 2000
True               True                   0 of 2000
```

Take one rule away and look for the smallest story that goes wrong. That is worth more than the numbers.

</details>

<details class="check" markdown="1">
<summary>Solution 1: who survives what?</summary>

```python
if __name__ == "__main__":
    n = 5
    for w in range(1, n + 1):
        r = n + 1 - w  # the smallest R that still overlaps
        line = f"W={w} R={r}"
        for dead in (1, 2):
            write = n - dead >= max(r, w)  # it asks R, and then stores on W
            read = n - dead >= r
            line += f"   {dead} dead: write {write!s:5} read {read!s:5}"
        print(line)
```

```text
W=1 R=5   1 dead: write False read False   2 dead: write False read False
W=2 R=4   1 dead: write True  read True    2 dead: write False read False
W=3 R=3   1 dead: write True  read True    2 dead: write True  read True
W=4 R=2   1 dead: write True  read True    2 dead: write False read True
W=5 R=1   1 dead: write False read True    2 dead: write False read True
```

With two dead machines, only `W = 3, R = 3` can still do both, and it is the only setting that can still write at all. And if a read has to write back, it needs W machines as well. The middle is the strongest place. That is why majorities are the usual choice, and why an odd number of replicas is: with six, a majority is four, and you survive two dead machines, exactly as with five.

</details>

<details class="check" markdown="1">
<summary>Solution 2: two writers at the same moment</summary>

```python
# Goes below the program from "In code".
Named = tuple[int, str, str]  # (version, writer, value)


def store(replicas: list[Named], reached: tuple[int, ...], new: Named) -> None:
    for i in reached:
        replicas[i] = max(replicas[i], new)  # never replace a newer one


if __name__ == "__main__":
    replicas: list[Named] = [(1, "shop", "empty cart")] * 3
    seen = max(replicas)[0]  # both ask now, and both hear version 1
    store(replicas, (0, 1), (seen + 1, "ann", "cart with a lamp"))
    store(replicas, (1, 2), (seen + 1, "bob", "cart with a pen"))
    for asked in combinations(range(3), 2):
        print("asking", asked, "gives", max(replicas[i] for i in asked))
```

```text
asking (0, 1) gives (2, 'bob', 'cart with a pen')
asking (0, 2) gives (2, 'bob', 'cart with a pen')
asking (1, 2) gives (2, 'bob', 'cart with a pen')
```

Without the writer's name, two different values could carry the same number, and which of them wins would depend on whom you ask. With the name the order is clear to everybody. It is the pair of number and name from the page about [Lamport clocks](/distributed-systems/time/lamport-clocks/).

But look at the reader who asks 0 and 1. The lamp was confirmed to Ann, and it is gone. Nobody was told. If that hurts, a number is not enough, and the store has to keep both. How it finds out that the two are side by side is Build 7 of the page on [vector clocks](/distributed-systems/time/vector-clocks/).

</details>

<details class="check" markdown="1">
<summary>Solution 3: a stand-in keeps the letter</summary>

```python
if __name__ == "__main__":
    homes = {0: (1, "old"), 1: (1, "old"), 2: (1, "old")}
    hints = []  # the stand-ins 3 and 4: (for whom, what)

    print("homes 0 and 1 are down. A write needs W = 2.")
    homes[2] = (2, "new")
    hints.append((0, (2, "new")))  # stand-in 3 takes it for home 0
    print("confirmed by home 2 and one stand-in")

    print("0 and 1 are back. A read asks them:", max(homes[0], homes[1]))
    for home, version in hints:
        homes[home] = max(homes[home], version)
    print("after the hint has been delivered: ", max(homes[0], homes[1]))
```

```text
homes 0 and 1 are down. A write needs W = 2.
confirmed by home 2 and one stand-in
0 and 1 are back. A read asks them: (1, 'old')
after the hint has been delivered:  (2, 'new')
```

`W + R > N` was true the whole time, and the read was old. One of the two white stones lay on a stand-in that no reader ever asks. So a sloppy quorum is not a quorum. It is a promise that the value is *somewhere* and will arrive.

</details>

## In code

Try every possible choice of write set and read set, and count how often the reader misses the latest write.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
write(key, value):
    ask all N replicas for their version, wait for R answers
    version = (the highest number + 1, my name)
    send (value, version) to all N replicas
    succeed when W have confirmed

replica, when (value, version) arrives:
    store it only if version is higher than mine    (equal numbers: by name)
    confirm it in any case

read(key):
    ask all N replicas, wait for R answers
    newest = the answer with the highest version
    send newest to the replicas, wait until W have it    (write back)
    return newest
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations, product

Replica = tuple[int, str]  # (version, value)


def stale_reads(n: int, w: int, r: int) -> tuple[int, int]:
    """Try every choice of W replicas for a write and R replicas for the next read."""
    stale = total = 0
    for wrote in combinations(range(n), w):
        for asked in combinations(range(n), r):
            total += 1
            if not set(wrote) & set(asked):  # nobody we asked has the new value
                stale += 1
    return stale, total


def read(replicas: list[Replica], asked: tuple[int, ...], repair: bool) -> Replica:
    newest = max(replicas[i] for i in asked)
    if repair:
        for i in asked:
            replicas[i] = newest  # read repair: bring stale replicas up to date
    return newest


def write(
    replicas: list[Replica], asked: tuple[int, ...], reached: tuple[int, ...], value: str
) -> None:
    """Ask some replicas for the highest version, then store the next one."""
    version = max(replicas[i] for i in asked)[0] + 1
    for i in reached:
        replicas[i] = max(replicas[i], (version, value))  # refuse what is older


def missed(ask_first: bool) -> tuple[int, int]:
    """Two confirmed writes, one after the other, then a read. N=5, W=2, R=4."""
    pairs, fours = list(combinations(range(5), 2)), list(combinations(range(5), 4))
    bad = total = 0
    for first, second, asked, reader in product(pairs, pairs, fours, fours):
        replicas: list[Replica] = [(0, "")] * 5
        write(replicas, asked, first, "zebra")
        write(replicas, asked if ask_first else second, second, "apple")
        total += 1
        bad += read(replicas, reader, repair=False)[1] != "apple"
    return bad, total


def goes_back(write_back: bool) -> tuple[int, int]:
    """A write is still on its way. Two reads, one after the other: new, then old?"""
    pairs = list(combinations(range(3), 2))
    bad = total = 0
    for arrived, ann, bob in product(range(4), pairs, pairs):
        replicas: list[Replica] = [(2, "new")] * arrived + [(1, "old")] * (3 - arrived)
        total += 1
        bad += read(replicas, ann, repair=write_back) > read(replicas, bob, repair=False)
    return bad, total


if __name__ == "__main__":
    n = 5
    for w, r in [(3, 3), (4, 2), (2, 4), (2, 3), (2, 2), (1, 1)]:
        stale, total = stale_reads(n, w, r)
        rule = "R + W > N " if r + w > n else "R + W <= N"
        print(f"N={n} W={w} R={r}  {rule}  stale reads: {stale:3} of {total}")

    replicas: list[Replica] = [(1, "old")] * 5
    for i in (0, 1, 2):
        replicas[i] = (2, "new")  # a write with W = 3 reached replicas 0, 1, 2
    print("read from 2, 3, 4:", read(replicas, (2, 3, 4), repair=True))
    print("replicas after read repair:", [value for _, value in replicas])

    for ask_first, name in ((False, "asks where it writes"), (True, "asks R replicas first")):
        print(f"writer {name:21}  newest value missed:", "{} of {}".format(*missed(ask_first)))
    for write_back, name in ((False, "only looks"), (True, "writes back")):
        print(f"read {name:11}  new, then old again:", "{} of {}".format(*goes_back(write_back)))
```

</div>
</div>

Output:

```text
N=5 W=3 R=3  R + W > N   stale reads:   0 of 100
N=5 W=4 R=2  R + W > N   stale reads:   0 of 50
N=5 W=2 R=4  R + W > N   stale reads:   0 of 50
N=5 W=2 R=3  R + W <= N  stale reads:  10 of 100
N=5 W=2 R=2  R + W <= N  stale reads:  30 of 100
N=5 W=1 R=1  R + W <= N  stale reads:  20 of 25
read from 2, 3, 4: (2, 'new')
replicas after read repair: ['new', 'new', 'new', 'new', 'new']
writer asks where it writes   newest value missed: 750 of 2500
writer asks R replicas first  newest value missed: 0 of 2500
read only looks   new, then old again: 2 of 36
read writes back  new, then old again: 0 of 36
```

Whenever `R + W > N` there is no way to choose the sets that produces a stale read. Below that, some choices do. The last four lines are two of the three rules, each time without it and with it.

## At work: ask five, take the first three

The counting has a pleasant side effect that you can use far beyond databases. If three answers of five are enough, then the two slowest machines do not matter, and neither do two dead ones. In Python the pattern is `asyncio.as_completed`: it hands you the answers in the order in which they arrive.

```python
import asyncio


async def ask(name: str, delay: float, version: int) -> tuple[int, str]:
    """Stands for a request over the network."""
    await asyncio.sleep(delay)
    if version == 0:
        raise ConnectionError(f"{name} is down")
    return version, name


async def first_answers(requests: list, needed: int, timeout: float) -> list:
    """Send all requests at once and return the first `needed` good answers."""
    tasks = [asyncio.create_task(request) for request in requests]
    answers = []
    try:
        for next_one in asyncio.as_completed(tasks, timeout=timeout):
            try:
                answers.append(await next_one)
            except ConnectionError as problem:
                print("  ", problem)
            if len(answers) == needed:
                return answers
        raise ConnectionError(f"only {len(answers)} of {needed} answered")
    finally:
        for task in tasks:
            task.cancel()  # nobody waits for the slow ones any more


async def main() -> None:
    def replicas() -> list:
        return [
            ask("a", 0.01, version=1),
            ask("b", 0.02, version=0),
            ask("c", 0.03, version=2),
            ask("d", 0.04, version=2),
            ask("e", 60, version=2),
        ]

    answers = await first_answers(replicas(), needed=3, timeout=1)
    print("three answers:", answers, "the newest:", max(answers)[0])
    try:
        await first_answers(replicas(), needed=4, timeout=0.2)
    except (ConnectionError, TimeoutError) as problem:
        print("four answers:  not possible,", type(problem).__name__)


if __name__ == "__main__":
    asyncio.run(main())
```

```text
   b is down
three answers: [(1, 'a'), (2, 'c'), (2, 'd')] the newest: 2
   b is down
four answers:  not possible, TimeoutError
```

Replica b is dead and e needs a minute, and the reader notices neither of them. With four needed, the slowest machine is back in the game, and so is the timeout.

**When do you want a store like this?** Cassandra, ScyllaDB and Riak are built on this page. They fit when writes must never stop, when a value is written as a whole and not calculated from the last one, and when there is a lot of it: carts, messages, measurements, events, what somebody has watched. They fit badly for whatever has to be unique, limited or counted down. In Cassandra you choose for each query:

| Setting | What it means | Good for |
| --- | --- | --- |
| `ONE` | The first replica that answers | Things that may be old, and data that is written once and never changed |
| `QUORUM` for writes and reads | The rule of this page | What a user reads back |
| `LOCAL_QUORUM` | A majority in this data center only. Fast, and the other data center may be behind | The usual choice with several data centers |
| `INSERT … IF NOT EXISTS` | Real agreement among the replicas (Paxos), several trips over the network | The few writes that depend on a read |

## Pitfalls at work

The steps above count stones: R + W > N, and every read meets every confirmed write. The counting assumes three things that are never said aloud: a machine remembers what it confirmed, machines fail one at a time, and "failed" means "didn't happen". This section takes them one by one. Each heading is a question that somebody with experience asks of a store with quorums. Ask it of your own first. Then read what it finds.

### Does a machine that comes back still know what it confirmed?

**It shows itself like this.** A machine's disk broke on Tuesday. It got a new one and was started again under its old name. Since then, a few customers a day see an address that they changed last week in its old form, and after a reload it is right.

"Confirmed by W" means that W machines *have* the write. A machine with a new disk has nothing. If it answers reads at once, it counts as one of the R, and it brings an empty hand.

```python
# This one stands alone.
from itertools import combinations


def old_reads(copy_first: bool) -> tuple[int, int]:
    """N = 3, W = R = 2. A write is confirmed by two. Then one of the two
    gets a new, empty disk, comes back under its old name and answers."""
    bad = total = 0
    for wrote in combinations(range(3), 2):
        for lost in wrote:
            replicas = [(1, "old")] * 3
            for i in wrote:
                replicas[i] = (2, "new")
            replicas[lost] = (0, "")
            if copy_first:  # ask R others before the first answer
                replicas[lost] = max(replicas[i] for i in range(3) if i != lost)
            for asked in combinations(range(3), 2):
                total += 1
                bad += max(replicas[i] for i in asked)[1] != "new"
    return bad, total


if __name__ == "__main__":
    for copy_first in (False, True):
        bad, total = old_reads(copy_first)
        name = "copies first" if copy_first else "answers at once"
        print(f"the empty machine {name:16} {bad} of {total} reads are old")
```

```text
the empty machine answers at once  6 of 18 reads are old
the empty machine copies first     0 of 18 reads are old
```

The write was on two of three. After the new disk, it is on one of three, and a read of the other two can't find it. R + W > N was true all the time. It counts machines that confirmed, and one of them has forgotten.

**What to do.** A machine that has lost its disk comes back as a *new* machine. It takes no part in reads until it has copied everything from the others, with a read that asks R of them for each key. Stores with quorums have a command for exactly this, and it is not the same as "start". And replace one machine at a time. If a second one loses its disk before the first has finished copying, a write that was confirmed by those two is gone for good.

The same holds for a machine that is restored from last week's backup. It remembers something, and not what it confirmed since.

**The question:** "is this machine coming back with everything that it ever said yes to?"

### Which machines fail together?

**It shows itself like this.** Seven machines, and any three may fail: that was the plan. Then the power of one room failed, the store stopped, and after the repair some orders of the last minutes were gone.

The counting treats machines as if each failed by itself. They don't. Machines in one room share the power and the cooling. Machines in one rack share a switch. Machines with the same software get the same update on the same afternoon. So count the *groups* that fail together.

```python
# This one stands alone.
def one_room_burns(rooms: list[int]) -> tuple[int, str, str]:
    """Machines stand in rooms. A write needs W of them, a majority."""
    n = sum(rooms)
    w = n // 2 + 1
    goes_on = "yes" if n - max(rooms) >= w else "no"
    write_lost = "yes" if max(rooms) >= w else "no"
    return w, goes_on, write_lost


if __name__ == "__main__":
    print("machines in rooms   W   goes on after a fire   a confirmed write")
    print("                        in any one room        can burn with it")
    for rooms in ([3], [2, 1], [1, 1, 1], [3, 2], [2, 2, 1], [4, 3], [3, 2, 2]):
        w, goes_on, write_lost = one_room_burns(rooms)
        layout = " + ".join(map(str, rooms))
        print(f"{layout:19} {w}   {goes_on:22} {write_lost}")
```

```text
machines in rooms   W   goes on after a fire   a confirmed write
                        in any one room        can burn with it
3                   2   no                     yes
2 + 1               2   no                     yes
1 + 1 + 1           2   yes                    no
3 + 2               3   no                     yes
2 + 2 + 1           3   yes                    no
4 + 3               4   no                     yes
3 + 2 + 2           4   yes                    no
```

Two things in this table are worth remembering.

- **Two rooms never work.** One of them holds at least half of the machines, and when it burns, no majority is left. It takes three places. The third one may be small.
- **The last column is the worse one.** If one room holds W machines, a write can be confirmed by that room alone. It will be, because the machines next to the writer answer first. Then the room burns with the only copies of a write that a customer was told is safe. With 3 + 2 + 2 and W = 4, every confirmed write lies in at least two rooms.

**What to do.** Draw the machines in the groups that fail together: rooms, racks, zones of a cloud, and also "all that get an update at once". Then check both columns for your N and W. Tell the store about the groups. Most have a setting for it, so that the copies of each key are spread over them. And roll out an update to one group, wait, and then to the next.

**The question:** "what is the largest group of machines that one event can take, and are W machines left without it?"

### What does my program do after "failed"?

**It shows itself like this.** Ann changes her address, and the app says "could not be saved". She shrugs and phones the office instead. Two days later, her account shows the new address after all. For a while it had shown the old one or the new one, depending on the moment.

The page says that a failed write may have happened. Here is what that looks like from outside.

```python
# This one stands alone.
Replica = tuple[int, str]  # (version, value)


def read(replicas: list[Replica], asked: tuple[int, int]) -> str:
    newest = max(replicas[i] for i in asked)
    for i in asked:
        replicas[i] = newest  # a read writes back
    return newest[1]


if __name__ == "__main__":
    replicas: list[Replica] = [(1, "Hill Road 5")] * 3
    # Ann saves a new address with W = 2. Only replica 0 gets it in time.
    replicas[0] = (2, "New Street 9")
    print('Ann is told: "not saved"')
    print("a read of replicas 1 and 2:", read(replicas, (1, 2)))
    print("a read of replicas 0 and 1:", read(replicas, (0, 1)))
    print("a read of replicas 1 and 2:", read(replicas, (1, 2)))
```

```text
Ann is told: "not saved"
a read of replicas 1 and 2: Hill Road 5
a read of replicas 0 and 1: New Street 9
a read of replicas 1 and 2: New Street 9
```

One replica had the write. The first read didn't ask it. The second did, saw a newer version and wrote it back, as a careful read should. From then on it is everywhere. Nobody decided that. Which reader came by decided it.

**What to do.** Treat "failed" as "[I don't know](/distributed-systems/foundations/partial-failure/)", and finish the write one way or the other.

- **To make it happen:** send the same write again, with the same version, until W have confirmed. A replica that has it already just says yes.
- **To take it back:** write the *old* value again as a new, higher version. A write can't be removed. It can only be beaten by a later one.
- **On the screen:** never "not saved". Say "we can't tell yet", and show the result when you know.

**The question:** "after this error, on how many machines can the write be, and who brings it to none or to all?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**N has changed. With which W was the old data written?** A store with three machines writes to two and reads from two. Two machines are added, and the settings become "write 3, read 3 of 5". The same afternoon, some users find their profile empty.

The rule R + W > N holds for writes that were made *with these settings*. The old profiles were written to two of the three old machines, and the new machines have nothing.

```python
# This one stands alone.
from itertools import combinations

OLD, NEW = ["A", "B", "C"], ["D", "E"]
profile_is_on = {"A", "B"}  # written with W = 2 while N was 3

if __name__ == "__main__":
    for r in (3, 4):
        groups = list(combinations(OLD + NEW, r))
        blind = [g for g in groups if not profile_is_on & set(g)]
        miss = f"{len(blind)} of {len(groups)} read groups miss it"
        print(f"R = {r}: {miss}", blind)
```

```text
R = 3: 1 of 10 read groups miss it [('C', 'D', 'E')]
R = 4: 0 of 5 read groups miss it []
```

One read in ten of such a profile finds nothing. That alone would pass, once the copying has caught up. What makes it a loss is the code that follows the read: "not found, so create an empty profile". The empty one has the newest time, wins everywhere, and the copy job spreads it. A new profile is made when a user signs up, never because a read found nothing.

Going back at once is no cure either. A write since noon counts with three of five machines, and those may be the two new ones and a single old one. A read of two old machines then misses it in one case of three.

So change N in an order in which the data arrives before anybody counts on it. Add the machines so that they receive new writes, while reads and the counting of writes still lean on the old three. Copy everything. Compare. Only then switch. For the time between, the output shows a bridge: with W = 2 behind you and N = 5, read from 4, because 2 + 4 is more than 5. It costs something: reads then bear only one dead machine.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A store with N = 3 runs in two data centers, two machines in the first and one in the second, "so that we survive the loss of a data center". The first one loses its power. The store refuses all writes.</summary>

*Which machines fail together?* Two of three, and W = 2. The one machine that is left is not a majority, so it refuses, and it is right to. Had the *second* data center failed, nobody would have noticed. So this layout survives the loss of the smaller room only. Two places can't do better, however the machines are spread. A third place with one machine does it: 1 + 1 + 1.

</details>

<details class="check" markdown="1">
<summary>To save time, a team replaces the old disks of its three machines over one weekend: stop a machine, put in the new disk, start it, go on to the next. On Monday, most of the data is gone.</summary>

*Does a machine that comes back still know what it confirmed?* None of them did. Each machine came back empty and was counted as healthy. When the second one was emptied, every write that was held by the first two alone was gone. The third round took everything else that had not been copied back in the hours between. Read repair fills an empty machine only with what somebody happens to read, and the comparing in the background takes days for a large store. Replace one machine, let it copy everything, check that it has finished, and only then touch the next.

</details>

<details class="check" markdown="1">
<summary>A shop writes the stock of an article with W = 2 of 3. During a bad hour for the network, many writes time out, and the program shows "please try again". Customers press the button again. Afterward the stock of several articles is lower than the orders explain.</summary>

*What does my program do after "failed"?* It lets a person repeat a write that may have happened. And "take one from the stock" is a write that depends on what was there before, so the repeat takes a second one. Two things are wrong, and each has its own page. A repeat needs a [key](/distributed-systems/foundations/retries-and-idempotency/), so that it is recognized. And counting down is a decision that quorums alone can't make, as [Step 9](#step-9-where-quorums-end) says.

</details>

## Where it shows up

- **Apache Cassandra** and **ScyllaDB** let you choose the consistency level per query: `ONE`, `QUORUM`, `ALL`.
- **Riak** follows the Dynamo paper most closely, siblings included.
- **Amazon Aurora** stores six copies of your data across three zones and writes with a quorum of four. See [object storage](/distributed-systems/frontier/object-storage/).
- **Consensus protocols** use the same overlap argument, with majorities. See [the consensus problem](/distributed-systems/consensus/the-problem/).

## The papers

{% include paper.html id="decandia-2007" %}

One trap: **Amazon DynamoDB is not Dynamo.** The cloud service launched in 2012 shares the name and little else. Its 2022 paper describes a leader per partition, kept in agreement with [Multi-Paxos](/distributed-systems/consensus/replicated-log/), a consensus protocol from later in this track.

{% include paper.html id="gifford-1979" %}

## Limits

- **Not linearizable without the write-back**, and many stores do not wait for it, or let you switch it off. Ask before you rely on it.
- **No decisions.** Whatever depends on the value before it, such as counting down or claiming a name, needs [consensus](/distributed-systems/consensus/the-problem/) or one leader.
- **Timestamps decide conflicts in most deployments.** Cassandra keeps the write with the highest timestamp, so a server with a fast clock wins arguments it should lose.
- **Deletes can come back.** A deleted value must be remembered as a "tombstone" until every replica has heard. Drop the tombstone too early and an out-of-date replica brings the value back.
- **Tail latency**, the time taken by the slowest few requests. Waiting for the R-th or W-th fastest answer is good. But a request needing 3 of 3 is as slow as the slowest replica.

## Check yourself

<details class="check">
<summary>N = 5 and you want writes to survive two dead replicas. What is the largest W, and what R keeps reads up to date?</summary>
<p>With two replicas dead, three can confirm, so W is at most 3. For overlap you need R + W > 5, so R must be at least 3.</p>
</details>

<details class="check">
<summary>With N = 3, W = 2, R = 2, a write is confirmed by replicas A and B. A read asks B and C. Which value does it return, and what does read repair then do?</summary>
<p>B has the new version and C has the old one. The reader returns the newer value from B, then writes that value to C so that C is no longer stale.</p>
</details>

<details class="check">
<summary>A write is sent with W = 2 but only one replica confirms before the client times out. The client reports failure. Is the write gone?</summary>
<p>No. One replica has it. A later read that includes that replica will return it, and read repair may spread it to the others. A "failed" quorum write can still take effect. That is allowed, even for a store that behaves like one copy: the client never heard "done", so the write may count at any later moment, or never. What the client must do is look again, or repeat the same write.</p>
</details>

<details class="check">
<summary>Two clients write the same key at the same moment with N = 3, W = 2. Client 1's write lands on A and B. Client 2's lands on B and C. Both report success. What is stored where, and what does a reader need in order to notice?</summary>
<p>A holds client 1's value, C holds client 2's, and B holds whichever arrived second, or both. Both writes met their quorum. A reader asking any two replicas can receive two different values. With version vectors it sees that they are concurrent and keeps both for merging. With timestamps it keeps the larger and one client's acknowledged write is gone.</p>
</details>
