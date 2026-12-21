---
title: "CRDTs: Merging Without Coordination"
description: Data types designed so that any two copies can always be merged, in any order, with the same result. Counters, sets and the ideas behind collaborative editors and local-first apps.
kind: concept
level: Intermediate
time: 16 min
as_of: 2026-12
prereqs:
  - /distributed-systems/time/vector-clocks/
  - /distributed-systems/replication/cap-and-pacelc/
next:
  - /distributed-systems/consensus/the-problem/
papers:
  - shapiro-2011
  - kleppmann-2019
---

## The problem

A notes app works offline. You edit the shopping list on your phone in a tunnel, while your partner edits the same list on a laptop at home. Later the two devices sync.

You want three things. Neither device waits for a server before accepting an edit. No edit is lost. And both devices end with the same list, without anyone resolving conflicts by hand.

[Vector clocks](/distributed-systems/time/vector-clocks/) can tell you the two versions conflict. They leave the merging to you. A **CRDT** (conflict-free replicated data type) is a data structure built so the merge is always defined and always gives the same answer.

## Building the idea

### Step 1: What makes a merge safe

Replicas sync in whatever order the network allows, sometimes twice. So the merge function must not care about any of that. It needs three properties:

- **Commutative.** `merge(a, b)` equals `merge(b, a)`. Order doesn't matter.
- **Associative.** Grouping doesn't matter.
- **Idempotent.** Merging the same thing twice changes nothing.

`max` has all three. So does set union. Addition is not idempotent, which is the first trap.

### Step 2: A counter that only goes up

Two devices each count likes. One holds 3 and the other 2. Merge by `max` and you get 3, which is wrong. Merge by adding and you get 5, but sync twice and you get 7.

The fix is to keep **one count per device**. The value is the sum. The merge is the entry-wise maximum.

```text
phone   {phone: 3}                 value 3
laptop  {laptop: 2}                value 2
merged  {phone: 3, laptop: 2}      value 5, however many times you merge
```

Each device only ever raises its own entry, so `max` always picks the latest. This is a **G-Counter** (grow-only counter).

### Step 3: Counting down

Keep two G-Counters: one for increments and one for decrements. The value is the first minus the second. This is a **PN-Counter**.

### Step 4: Sets, and the problem with removing

A set where you only add is easy: merge by union. Removal is the hard part. Your phone removes "milk". Your laptop still has it. After a union merge, the milk is back.

The **OR-Set** (observed-remove set) solves it by giving every add a unique tag.

- **Add** an item: attach a fresh tag.
- **Remove** an item: record the tags of that item *that you have seen*.
- An item is in the set if it has at least one tag that nobody removed.

If the laptop re-adds "milk" while the phone removes it, the re-add carries a new tag that the phone never saw, so it survives. **A concurrent add beats a remove.** That is a design choice, and usually the one users expect.

### Step 5: Single values

For one field there are two choices. A **last-writer-wins register** keeps the value with the highest `(timestamp, replica id)` and drops the other. A **multi-value register** keeps all concurrent values and lets the application decide. The first is simple and lossy. The second is the "siblings" idea from the vector clocks page.

### Step 6: Text

Collaborative editors need a list CRDT. The idea: give every character a unique id that never changes, and record each insert as "after the character with id X". Positions like "index 5" shift when others type. Ids don't. Deleting marks a character as removed without forgetting its id.

Making this fast and compact is an active research area. You do not need to implement one. You need to know that libraries such as Automerge and Yjs do, and that the hard parts are memory overhead and keeping two people's simultaneous typing from interleaving letter by letter.

### Step 7: Local-first software

CRDTs make a particular architecture possible. The copy on your device is the real one. The app reads and writes it instantly, online or off. Sync happens in the background, between devices or through a server that is only a relay. This is **local-first** software.

## Try it yourself

{% include viz.html type="crdt" %}

Two replicas side by side, with a sync button between them.

1. In **Counter** mode, increment each replica a few times while offline, then sync. Sync again. The total does not change.
2. Switch to **Naive counter** and do the same. Watch it lose or double counts.
3. In **Set** mode, add "milk" on both, sync, then remove it on one and re-add it on the other. Sync and see which wins.
4. Open the **internal state** panel to see the per-replica counts and the tags.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
G-Counter
    increment on replica r:   counts[r] = counts[r] + 1
    value:                    sum of all counts
    merge(other):             counts[r] = max(mine[r], other[r]) for every r

OR-Set
    add(item):      adds[item] gains a new unique tag
    remove(item):   removed gains every tag of item I have seen
    contains(item): adds[item] has a tag that is not in removed
    merge(other):   union the adds, union the removed
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class GCounter:
    def __init__(self, replica: str) -> None:
        self.replica = replica
        self.counts: dict[str, int] = {}

    def increment(self, n: int = 1) -> None:
        self.counts[self.replica] = self.counts.get(self.replica, 0) + n

    def value(self) -> int:
        return sum(self.counts.values())

    def merge(self, other: "GCounter") -> None:
        for replica, n in other.counts.items():
            self.counts[replica] = max(self.counts.get(replica, 0), n)


Tag = tuple[str, int]  # (replica, sequence number): unique for every add


class ORSet:
    def __init__(self, replica: str) -> None:
        self.replica = replica
        self.seq = 0
        self.adds: dict[str, set[Tag]] = {}
        self.removed: set[Tag] = set()

    def add(self, item: str) -> None:
        self.seq += 1
        self.adds.setdefault(item, set()).add((self.replica, self.seq))

    def remove(self, item: str) -> None:
        self.removed |= self.adds.get(item, set())  # only the tags seen here

    def items(self) -> list[str]:
        return sorted(item for item, tags in self.adds.items() if tags - self.removed)

    def merge(self, other: "ORSet") -> None:
        for item, tags in other.adds.items():
            self.adds.setdefault(item, set()).update(tags)
        self.removed |= other.removed


if __name__ == "__main__":
    phone, laptop = GCounter("phone"), GCounter("laptop")
    phone.increment(3)
    laptop.increment(2)
    phone.merge(laptop)
    laptop.merge(phone)
    phone.merge(laptop)  # a duplicate sync changes nothing
    print("counter:", phone.value(), laptop.value(), phone.counts)

    a, b = ORSet("phone"), ORSet("laptop")
    a.add("milk")
    b.merge(a)  # both now have milk
    a.remove("milk")  # the phone removes it...
    b.add("milk")  # ...while the laptop adds it again
    b.add("eggs")
    a.merge(b)
    b.merge(a)
    print("set on phone: ", a.items())
    print("set on laptop:", b.items())
```

</div>
</div>

Output:

```text
counter: 5 5 {'phone': 3, 'laptop': 2}
set on phone:  ['eggs', 'milk']
set on laptop: ['eggs', 'milk']
```

## The papers

{% include paper.html id="shapiro-2011" %}

The paper that named CRDTs and gave them a theory. Its main result: if the states of a data type can be ordered so that every update moves "up" and merge takes the least upper bound of two states, then replicas that have received the same updates are guaranteed to be equal. The authors call this **strong eventual consistency**. They then show two equivalent styles, sending whole states or sending operations. The companion technical report is a catalogue of designs, counters, sets, graphs and sequences, and is where to look before inventing your own.

{% include paper.html id="kleppmann-2019" %}

An essay from the Ink & Switch research lab arguing that cloud apps took something from users: your documents live on someone else's computer and vanish when the service does. It sets out seven ideals for software that keeps data on your own devices and still collaborates, and evaluates how far CRDTs get you. It is the reason "local-first" is a term, and a good picture of why this branch of the field matters beyond databases.

## Where it shows up

- **Automerge** and **Yjs** are the widely used CRDT libraries for documents and text. Many collaborative editors are built on one of them.
- **Redis Enterprise** uses CRDTs for active-active replication between regions.
- **Riak** offers counters, sets and maps as built-in CRDT types.
- **Figma** uses CRDT-inspired techniques with a central server deciding order, a common hybrid.
- **Sync engines.** By 2026 a group of products sync a local database with a server in the background, some using CRDTs and others a server-decided order. The local-first idea has outgrown any single technique.

## Limits

- **Automatic does not mean correct.** A CRDT guarantees that replicas converge. It does not guarantee that the merged result is what the users meant.
- **Some rules cannot be merged.** "The balance never goes below zero" or "at most one person holds this seat" needs replicas to coordinate. No CRDT can enforce it. This is the CALM principle from the [CAP page](/distributed-systems/replication/cap-and-pacelc/) seen from the other side.
- **Metadata grows.** Tags, tombstones and per-replica counts pile up. Cleaning them safely needs to know that every replica has seen them, which is itself a coordination problem.
- **Permissions and schema changes are hard.** With no central authority, removing someone's access or migrating a data format across devices that are offline for weeks is still awkward.

## Check yourself

<details class="check">
<summary>Why does a G-Counter keep one number per replica when all you want is a total?</summary>
<p>With a single number, merge has no safe rule: max loses counts and addition double-counts on repeated syncs. With one entry per replica, each replica only raises its own entry, so entry-wise max is always right and can be repeated harmlessly.</p>
</details>

<details class="check">
<summary>In an OR-Set, replica A removes "milk" while replica B, which has not heard, adds "milk" again. After they sync, is milk in the set? Why?</summary>
<p>Yes. A's remove recorded only the tags A had seen. B's new add has a fresh tag that is not among them, so the item still has a live tag after the merge.</p>
</details>

<details class="check">
<summary>A ticketing app wants to sell exactly 100 seats, with sales accepted offline on many devices. Can a CRDT enforce the limit?</summary>
<p>No. Each device can check its own copy, but two offline devices can each sell the "last" seat. Enforcing a global limit needs coordination. A common workaround is to hand each device a share of the seats in advance.</p>
</details>
