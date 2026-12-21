---
title: Vector Clocks and Detecting Conflicts
description: Tell whether two versions of the same data are old-and-new or genuinely in conflict, by keeping one counter per machine instead of one counter overall.
kind: concept
level: Intermediate
time: 14 min
prereqs:
  - /distributed-systems/time/lamport-clocks/
next:
  - /distributed-systems/time/hybrid-clocks/
  - /distributed-systems/replication/crdts/
papers:
  - fidge-1988
  - mattern-1989
---

## The problem

A shopping cart is stored on two servers, X and Y. The cart holds a book. From her laptop Alice adds a lamp, and the request lands on X. At the same moment, on her phone, she adds a pen, and that request lands on Y.

When X and Y sync, each sees a version different from its own. Two cases look alike:

- The other version is simply **newer**. Overwrite mine with it.
- The two were made **independently**. Overwriting either one loses an item.

A [Lamport clock](/distributed-systems/time/lamport-clocks/) gives each version a number, and the numbers will differ, but that tells you nothing about which case you are in. You need a clock that can say "these two are concurrent".

## Building the idea

### Step 1: Keep a counter for every machine

Instead of one number, carry a small table: one counter per machine. This is a **vector clock**. `{X: 2, Y: 1}` means "this includes the first two events from X and the first event from Y".

### Step 2: The rules

```text
before an event of your own:   bump your own entry
when you send:                 attach the whole vector
when you receive:              take the larger value for each entry,
                               then bump your own entry
```

Compared with Lamport's rule, the only change is "larger value for each entry" in place of "larger value". The vector remembers *whose* events you have seen, not only how many.

### Step 3: Comparing two vectors

`V` is **before** `W` when every entry of `V` is less than or equal to the matching entry of `W`, and they are not equal. Everything `V` knew, `W` also knows.

If `V` has a larger entry somewhere and `W` has a larger entry somewhere else, each knows something the other does not. They are **concurrent**.

```text
{X: 1}        vs  {X: 2}          before      (safe to overwrite)
{X: 2}        vs  {X: 1, Y: 1}    concurrent  (X is ahead on X, behind on Y)
{X: 2, Y: 1}  vs  {X: 2, Y: 1}    equal
```

Unlike Lamport clocks, this works in both directions: `a` happened before `b` **exactly when** `V(a)` is before `V(b)`.

### Step 4: Version vectors for stored data

Attach a vector to each stored value. A server bumps its own entry when it accepts a write. When two servers sync:

- One vector is before the other: keep the later version.
- They are concurrent: **keep both**. These are called **siblings**. Hand them to the application, or to the user, to merge.

For a shopping cart the merge is easy: take the union of the items. The merged cart gets a vector that is the entry-wise maximum of the two, so it is now "after" both.

### Step 5: The cost

The vector has one entry per machine that ever wrote. With three servers, that is nothing. With a counter per client device, it grows without limit, and systems have to prune old entries and accept occasional false conflicts. Practical designs count per server, not per client, and use a refinement called dotted version vectors to keep that correct.

## Try it yourself

{% include viz.html type="spacetime" mode="vector" %}

The same space-time diagram as on the Lamport page, now with a vector beside every event.

1. Step through and predict each vector before it appears.
2. Click two events on different processes. The panel compares the vectors entry by entry and names the result: before, after or concurrent.
3. Find two concurrent events. Then add a message from one process to the other and watch later events stop being concurrent.
4. Switch between **Lamport** and **Vector** mode on the same run. Find a pair that Lamport orders but that is really concurrent.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
compare(V, W):
    if V == W:                      equal
    if every V[i] <= W[i]:          V is before W
    if every W[i] <= V[i]:          V is after W
    otherwise:                      concurrent

merge(V, W):
    for each machine i: result[i] = max(V[i], W[i])
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
Clock = dict[str, int]


def bump(clock: Clock, node: str) -> Clock:
    return {**clock, node: clock.get(node, 0) + 1}


def merge(a: Clock, b: Clock) -> Clock:
    return {node: max(a.get(node, 0), b.get(node, 0)) for node in sorted(a.keys() | b.keys())}


def leq(a: Clock, b: Clock) -> bool:
    return all(count <= b.get(node, 0) for node, count in a.items())


def compare(a: Clock, b: Clock) -> str:
    if leq(a, b) and leq(b, a):
        return "equal"
    if leq(a, b):
        return "before"
    if leq(b, a):
        return "after"
    return "concurrent"


if __name__ == "__main__":
    # The cart with a book, written through server X and copied to Y.
    base_items, base_clock = {"book"}, bump({}, "X")

    # Laptop adds a lamp through X. Phone adds a pen through Y. Neither saw the other.
    laptop_items, laptop_clock = base_items | {"lamp"}, bump(base_clock, "X")
    phone_items, phone_clock = base_items | {"pen"}, bump(base_clock, "Y")

    print("base   ", base_clock, sorted(base_items))
    print("laptop ", laptop_clock, sorted(laptop_items))
    print("phone  ", phone_clock, sorted(phone_items))
    print("base vs laptop: ", compare(base_clock, laptop_clock))
    print("laptop vs phone:", compare(laptop_clock, phone_clock))

    # Concurrent, so keep both and merge: union the items, join the clocks.
    merged_items = laptop_items | phone_items
    merged_clock = bump(merge(laptop_clock, phone_clock), "X")
    print("merged ", merged_clock, sorted(merged_items))
    print("phone vs merged:", compare(phone_clock, merged_clock))
```

</div>
</div>

Output:

```text
base    {'X': 1} ['book']
laptop  {'X': 2} ['book', 'lamp']
phone   {'X': 1, 'Y': 1} ['book', 'pen']
base vs laptop:  before
laptop vs phone: concurrent
merged  {'X': 3, 'Y': 1} ['book', 'lamp', 'pen']
phone vs merged: before
```

## The papers

{% include paper.html id="fidge-1988" %}

{% include paper.html id="mattern-1989" %}

Colin Fidge in Australia and Friedemann Mattern in Germany published the same idea within months of each other, which is why the two papers are always cited together. Both start from the gap in Lamport's clocks: the numbers are consistent with causality but cannot reveal it. Mattern's paper is the more enjoyable read. It frames the vector as each process's best knowledge of every other process's time, and proves that you cannot do better with fewer than one entry per process. That lower bound is the reason vector clocks get expensive, and there is no clever way around it.

## Where it shows up

- **Amazon's Dynamo** used vector clocks on shopping carts in the way this page describes, returning siblings to the application to merge. See [quorums](/distributed-systems/replication/quorums/).
- **Riak** exposes siblings to clients and uses dotted version vectors.
- **Git** answers the same question with a different structure. "Is commit A an ancestor of commit B?" is happens-before, and two branches that both moved are concurrent and need a merge.
- **CRDTs** carry version vectors to know which updates a replica has already seen. See [CRDTs](/distributed-systems/replication/crdts/).

## Limits

- **Size.** One entry per writer. Thousands of writers means thousands of entries on every value.
- **Pruning causes false conflicts.** Dropping an old entry can make an ancestor look concurrent with its descendant. You get a harmless but annoying sibling.
- **Siblings have to be merged by someone.** A cart can take the union. A bank balance cannot. If the application has no sensible merge, detecting the conflict has only moved the problem.
- **Deletes are subtle.** With a union merge, an item removed on one device comes back from the other. Dynamo's paper admits deleted cart items could resurface. Fixing that properly leads to [CRDTs](/distributed-systems/replication/crdts/).

## Check yourself

<details class="check">
<summary>Compare {X: 3, Y: 1} with {X: 2, Y: 4}. What is the relation, and what should a database do with the two values?</summary>
<p>Concurrent. The first is ahead on X (3 > 2) and behind on Y (1 < 4). Neither includes the other, so the database must keep both as siblings and let the application merge them.</p>
</details>

<details class="check">
<summary>After merging those two siblings on server X, what vector does the merged value get?</summary>
<p>Take the larger entry for each machine, {X: 3, Y: 4}, then bump the server doing the write: {X: 4, Y: 4}. That vector is after both originals, so the merged value can safely replace them everywhere.</p>
</details>

<details class="check">
<summary>Why can a vector clock detect concurrency when a Lamport clock cannot?</summary>
<p>A Lamport clock squeezes everything into one number, so two unrelated events still get comparable values. A vector keeps a separate count per machine, so it can show that each side has seen events the other has not.</p>
</details>
