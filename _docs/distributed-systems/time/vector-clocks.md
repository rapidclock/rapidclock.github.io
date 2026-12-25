---
title: Vector Clocks and Detecting Conflicts
description: Tell whether two versions of the same data are old-and-new or genuinely in conflict, by keeping one counter per machine instead of one counter overall.
kind: concept
level: Intermediate
time: 18 min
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

## What people get wrong

- **"A vector clock picks the winner."** It only classifies: before, after, equal or concurrent. When the answer is concurrent it has told you there is a conflict. Resolving it is someone else's job.
- **"Concurrent versions are an error."** They are an accurate report that two writers did not know about each other. The error would be to hide that by discarding one.
- **"Compare the sums, or the largest entry."** Any single number derived from the vector is a Lamport clock again. `{X: 2}` and `{X: 1, Y: 1}` have the same sum and are concurrent.
- **"The entries count writes to this key."** Each entry counts events at one machine that this version has *seen*. Its meaning is "I include the first n events from X".
- **"One entry per client is more precise, so better."** Every browser tab and phone that ever wrote becomes a permanent entry. The vector grows with the number of writers for ever, which is why systems count per server.
- **"Keeping both siblings solves the conflict."** It preserves the information. If nothing ever merges them, siblings pile up and every read gets slower. The merge rule is part of the design, and [CRDTs](/distributed-systems/replication/crdts/) are what you get when you build it into the data type.

## Try it yourself

{% include viz.html type="spacetime" mode="vector" %}

The same space-time diagram as on the Lamport page, now with a vector beside every event.

1. Step through and predict each vector before it appears.
2. Click two events on different processes. The panel compares the vectors entry by entry and names the result: before, after or concurrent.
3. Find two concurrent events. Then add a message from one process to the other and watch later events stop being concurrent.
4. Switch between **Lamport** and **Vector** mode on the same run. Find a pair that Lamport orders but that is really concurrent.

## Build it by hand

You will build vector clocks as four small functions on plain dictionaries, then use them to detect that two edits of a shopping cart conflict, and to merge them.

### Build 1: Choose a representation

A vector clock is one counter per node. A dictionary from node name to count does it, and a missing name counts as zero, so new nodes cost nothing.

```python
Clock = dict[str, int]
```

### Build 2: Advance your own entry

When a node handles a write, it adds one to its own entry and leaves the rest alone.

```python
def bump(clock: Clock, node: str) -> Clock:
    return {**clock, node: clock.get(node, 0) + 1}
```

`{**clock, node: ...}` builds a new dictionary: a copy of `clock` with one entry replaced. The original is untouched. That matters here because several versions of the cart will share a common ancestor, and changing a clock in place would corrupt its siblings.

### Build 3: Combine two clocks

When a node learns of another version, it takes the larger count for every node. The result means "I have seen everything either of these has seen".

```python
def merge(a: Clock, b: Clock) -> Clock:
    return {node: max(a.get(node, 0), b.get(node, 0)) for node in sorted(a.keys() | b.keys())}
```

`a.keys() | b.keys()` is the union of the two sets of names, so a node known to only one side is kept.

### Build 4: Compare

One clock is at or before another if every one of its counts is less than or equal to the other's.

```python
def leq(a: Clock, b: Clock) -> bool:
    return all(count <= b.get(node, 0) for node, count in a.items())
```

From that single test you get all four possible answers.

```python
def compare(a: Clock, b: Clock) -> str:
    if leq(a, b) and leq(b, a):
        return "equal"
    if leq(a, b):
        return "before"
    if leq(b, a):
        return "after"
    return "concurrent"
```

The last line is the reason vector clocks exist. If neither is at or before the other, each has seen something the other has not. They are **concurrent**, and no rule about time can pick a winner.

### Build 5: Detect a conflict and resolve it

Start from one cart, edit it in two places that cannot see each other, and compare.

```python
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

`laptop vs phone` comes out concurrent, so the program keeps both edits: it unions the items and merges the clocks. The extra `bump` after the merge records that the merge was itself a new write. Afterwards the merged clock is after both parents, so any replica holding either one can safely replace it.

### Check it

- `compare(c, c)` is "equal" for any clock. If `compare(a, b)` is "before" then `compare(b, a)` must be "after".
- `base vs laptop` is "before". `laptop vs phone` is "concurrent". `phone vs merged` is "before".
- Break it on purpose: make `merge` return `b` when `b` has the larger total count. It now looks like last-write-wins, and the lamp or the pen disappears.

### Take it further

1. Wrap it in a small store: `put(key, value, context)` and `get(key)` that returns all current versions with their clocks. A `put` whose context is before an existing version must not overwrite it. This is the shape of the Dynamo API.
2. Remove an item in one branch and see it come back after the merge. That is the problem the [CRDT page](/distributed-systems/replication/crdts/) solves.
3. Count entries after a thousand writes through fifty different nodes. Then implement pruning of the oldest entries and find a case where pruning turns "before" into a false "concurrent".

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

## Where it shows up

- **Amazon's Dynamo** used vector clocks on shopping carts in the way this page describes, returning siblings to the application to merge. See [quorums](/distributed-systems/replication/quorums/).
- **Riak** exposes siblings to clients and uses dotted version vectors.
- **Git** answers the same question with a different structure. "Is commit A an ancestor of commit B?" is happens-before, and two branches that both moved are concurrent and need a merge.
- **CRDTs** carry version vectors to know which updates a replica has already seen. See [CRDTs](/distributed-systems/replication/crdts/).

## The papers

Colin Fidge in Australia and Friedemann Mattern in Germany published the same idea within months of each other, which is why the two papers are always cited together.

{% include paper.html id="fidge-1988" %}

{% include paper.html id="mattern-1989" %}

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

<details class="check">
<summary>Three versions of a key carry {X: 2, Y: 1}, {X: 1, Y: 1} and {X: 1, Y: 2}. Which can be discarded, and what remains?</summary>
<p>{X: 1, Y: 1} is before both of the others, since every entry is less than or equal, so it can be discarded. The other two are concurrent: the first is ahead on X, the last on Y. Both remain as siblings until something merges them into {X: 2, Y: 2} plus a bump for the server doing the merge.</p>
</details>

<details class="check">
<summary>A store keeps one vector entry per client device. After a year a popular key has been written by 40,000 devices. What has happened to that key's metadata, and what do real systems do?</summary>
<p>Its vector has 40,000 entries, far larger than the value, and it is sent and compared on every read and write. Real systems keep one entry per server and let the server stand in for its clients, with a refinement such as dotted version vectors to keep that exact, or they prune old entries and accept an occasional false conflict.</p>
</details>
