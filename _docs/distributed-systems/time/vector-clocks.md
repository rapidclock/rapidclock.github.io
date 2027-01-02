---
title: Vector Clocks and Detecting Conflicts
description: Tell whether two versions of the same data are old-and-new or genuinely in conflict, by keeping one counter per machine instead of one counter overall.
kind: concept
level: Intermediate
time: 62 min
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

A [Lamport clock](/distributed-systems/time/lamport-clocks/) gives each version a number, and if the numbers differ, that tells you nothing about which case you are in. You need a clock that can say "these two are concurrent".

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
left              right
{X: 1}        vs  {X: 2}         before      (overwrite the left one)
{X: 2}        vs  {X: 1, Y: 1}   concurrent  (left knows more of X,
                                              right knows more of Y)
{X: 2, Y: 1}  vs  {X: 2, Y: 1}   equal
```

Unlike Lamport clocks, this works in both directions: `a` happened before `b` **exactly when** `V(a)` is before `V(b)`.

### Step 4: Version vectors for stored data

Attach a vector to each stored value. A server bumps its own entry when it accepts a write. When two servers sync:

- One vector is before the other: keep the later version.
- They are concurrent: **keep both**. These are called **siblings**. Hand them to the application, or to the user, to merge.

Taking over a later version is not a write, so nobody bumps anything. The version keeps the vector that it came with. That is the difference between a **version vector** and the vector clock of Step 2. A version vector counts only the writes. A vector clock counts every event, and there a receive is an event too. Both are compared in the same way.

For a shopping cart the merge is easy: take the union of the items. The merged cart gets the larger value for each entry of the two vectors, **and one more** on the entry of the server that does the merging. The merge is a new write, so it needs a number of its own. Suppose X and Y both merged without it, and one of them kept an item that the other dropped. Then two different carts would carry the same vector, and nobody would ever notice.

### Step 5: Do you need a vector at all?

A vector is for one situation: several places accept writes *without asking each other*. Look at your system before you reach for one.

| Who accepts the writes? | What you need |
| --- | --- |
| One place: a single database, or one [leader](/distributed-systems/replication/leader-follower/) | A plain version number. The second writer is refused and has to look again, as on the page about [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/). |
| Phones that work without a connection, and all of them save to *one* server later | Still a version number. The phone remembers which version it started from and what was in it, and sends both along. If the server has moved on, it merges, as [below](#at-work-merging-without-bringing-things-back). The server that checks the number and gives out the next one is Build 5 of [Physical Clocks](/distributed-systems/time/physical-clocks/#build-5-repair-it-without-a-clock). |
| Several places that all accept writes: two data centers that must both go on working, phones that exchange data with each other | A vector to notice the conflict, and a rule for merging. |

And if a merge comes too late? Two withdrawals made in two places can be added up afterwards, but by then more money may be gone than there was. For a rule like "never below zero", do not accept writes in several places. Let one place decide, or give each place a share in advance that it may use up on its own.

### Step 6: Two devices, one server

There is a trap in "one counter per server". Alice's laptop and her phone both show the cart `{X: 1}`. The laptop adds a lamp, and the write goes through X. The phone, which has not looked again, adds a pen, and its write goes through X as well.

```text
laptop saves, based on {X: 1}     X bumps its entry     {X: 2}   book, lamp
phone saves,  based on {X: 1}     X bumps its entry     {X: 2}   book, pen
```

Why does the phone's cart get {X: 2}, when X has just given out its 2? Because X adds one to the vector that came *with the write*. Counting on to {X: 3} would be even worse. It would say "I have seen number 2", so the phone's cart would count as the newer one, and replace the lamp everywhere.

The two vectors are equal, and the carts are not. Server Y, which receives both, keeps one and drops the other. The lamp or the pen is gone, and no alarm goes off.

What went wrong? The vector has two jobs here. It is the *name* of this write, and it says what the writer *had seen*. The fix is to keep the two apart:

- the **dot**: the name of this one write, "number 3 from X". The server gives each write a fresh one.
- the **context**: what the writer had seen when it wrote, "everything from X up to number 1". The client got it with its last read, and sends it back.

```text
laptop:  dot X2, context {X: 1}      phone:  dot X3, context {X: 1}
```

Now the rule is easy to say. A version may be thrown away only if somebody has *seen* it and written something new: if its dot lies inside the context of another version. X2 is not inside `{X: 1}`, and neither is X3. So both stay, as siblings. This is what the name **dotted version vectors** stands for, and the database Riak works like this.

### Step 7: The cost

A vector has one entry per machine that ever wrote. With three servers, that is nothing. With a counter for every phone and laptop, it grows without limit, and systems would have to prune old entries and accept some false conflicts. This is why practical designs count per server, and why they need the dots.

There is another way out for thousands of small devices. If you only need to know what a message *answers*, let it carry the names of the messages that it directly follows, as on the last page. That is one or two names, however many devices there are. Git does this: each commit carries the names of its parents, and everything else can be found by walking back.

## What people get wrong

- **"A vector clock picks the winner."** It only classifies: before, after, equal or concurrent. When the answer is concurrent it has told you there is a conflict. Resolving it is someone else's job.
- **"Concurrent versions are an error."** They are an accurate report that two writers did not know about each other. The error would be to hide that by discarding one.
- **"Compare the sums, or the largest entry."** The sum is a Lamport clock again: it grows from cause to effect, and it can't tell you that two events are unrelated. `{X: 3}` and `{X: 1, Y: 1}` have the sums 3 and 2, and they are concurrent. The largest entry is worse still. `{X: 2, Y: 1}` comes before `{X: 2, Y: 2}`, and the largest entry of both is 2.
- **"The entries count all writes to this key."** Each entry counts events at one machine that this version has *seen*. Its meaning is "I include the first n events from X".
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

You will build vector clocks as four small functions on plain dictionaries, then use them to detect that two edits of a shopping cart conflict, and to merge them. Then you will build a small store that also survives two devices behind one server.

### Build 1: Choose a representation

A vector clock is one counter per node. A dictionary from node name to count does it, and a missing name counts as zero, so new nodes cost nothing.

```python
from typing import NamedTuple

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

### Build 6: Versions with dots

```python
class Version(NamedTuple):
    items: frozenset[str]
    dot: tuple[str, int]  # the name of this write: which server, and its number there
    context: Clock  # what the writer had seen


def seen(dot: tuple[str, int], context: Clock) -> bool:
    server, number = dot
    return number <= context.get(server, 0)
```

A `Version` keeps the name of the write apart from what its writer had seen. `seen` answers the only question that matters: does this context include that write?

### Build 7: A store that loses nothing

```python
class Store:
    """One server. It keeps every version that nobody has knowingly replaced."""

    def __init__(self, name: str) -> None:
        self.name, self.count = name, 0
        self.versions: list[Version] = []

    def get(self) -> tuple[list[frozenset[str]], Clock]:
        context: Clock = {}
        for v in self.versions:
            context = merge(merge(context, v.context), dict([v.dot]))
        return [v.items for v in self.versions], context

    def put(self, items: set[str], context: Clock) -> None:
        self.count = max(self.count, context.get(self.name, 0)) + 1
        self.versions = [v for v in self.versions if not seen(v.dot, context)]
        self.versions.append(Version(frozenset(items), (self.name, self.count), context))

    def sync(self, other: "Store") -> None:
        both = {v.dot: v for v in self.versions + other.versions}.values()
        kept = [v for v in both if not any(seen(v.dot, w.context) for w in both)]
        self.versions, other.versions = list(kept), list(kept)
```

- **`get`** returns all the current versions, and one context that includes all of them. The client keeps the context and hands it back with its next `put`. (`dict([v.dot])` turns the pair `("X", 3)` into `{"X": 3}`.)
- **`put`** gives the write a fresh number. Then it throws away exactly the versions that the client had seen, and keeps the others.
- **`sync`** puts the versions of two servers together, and drops each one that somebody has seen and replaced.

```python
print("both through X: ", compare(bump(base_clock, "X"), bump(base_clock, "X")))
x, y = Store("X"), Store("Y")
x.put({"book"}, {})
_, context = x.get()  # laptop and phone both read the cart here
x.put({"book", "lamp"}, context)
x.put({"book", "pen"}, context)
x.sync(y)
carts, context = y.get()
print("with dots, Y has:", [sorted(cart) for cart in carts], context)
y.put(set().union(*carts), context)
print("after the merge: ", [sorted(cart) for cart in y.get()[0]], y.get()[1])
```

Laptop and phone sent the same context, and neither version is inside it. So both survive, even the way to server Y. The next one who reads the cart gets both, merges them, and writes the result with a context that covers both. Then there is one version again.

### Check it

- `compare(c, c)` is "equal" for any clock. If `compare(a, b)` is "before" then `compare(b, a)` must be "after".
- `base vs laptop` is "before". `laptop vs phone` is "concurrent". `phone vs merged` is "before".
- In the last part, both carts must arrive at Y, and the merged cart must hold three things.
- Break it on purpose: in `Store.put`, keep nothing of the old versions, `self.versions = []`. That is last write wins. The phone's write replaces the laptop's, and the lamp is gone.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Two thousand random runs.** Write a second store that uses plain vectors, with one entry per server and no dots. Then let three devices read and write at random, twelve steps in each run, through two servers that sync now and then. Each device adds one item at a time to the cart that it last saw. Keep a list of everything that was ever added, and look at the end whether the merged cart has it all. In how many runs is something missing? (With plain vectors in more than nine of ten runs. With dots never)
2. **A form with three fields.** Two people change the same customer record. One changes the city and the phone number, the other the name and the phone number. Merge field by field, with the help of the version that both started from. (City and name are both taken over, and the phone number is reported as a conflict)
3. **Fifty servers, and pruning.** Bump a clock 1,000 times through 50 random servers and count the entries. Then keep only the 10 entries that were used last. What does `compare` say about an old version and its pruned successor? Then let the next write go through a server whose entry was cut. (50 entries. "Before" becomes "concurrent". And the newest version of all looks *older* than the one before it)
4. **Who can have caused it?** So far you have only stored versions. Now follow the rules for *messages* in Step 2. Write a class `Machine` with `local`, `send` and `receive`, and let it note each event with its vector. Then play this: `web` deploys and sends to `shop`. `bank` changes its settings. `shop` receives, writes a price, and sends to `bank`. `web` clears its cache. `bank` receives, and then has an error. Which events can have caused the error, and which cannot? (All but one: clearing the cache is concurrent with it)

<details class="check" markdown="1">
<summary>Solution 1: two thousand random runs</summary>

```python
# Goes below the program from "In code".
import random


class PlainStore:
    """Vector clocks without dots: the name and the context are one."""

    def __init__(self, name: str) -> None:
        self.name, self.versions = name, []  # [(items, clock)]

    def get(self) -> tuple[list[frozenset[str]], Clock]:
        context: Clock = {}
        for _, clock in self.versions:
            context = merge(context, clock)
        return [items for items, _ in self.versions], context

    def put(self, items: set[str], context: Clock) -> None:
        self.add(frozenset(items), bump(context, self.name))

    def add(self, items: frozenset[str], clock: Clock) -> None:
        if any(leq(clock, other) for _, other in self.versions):
            return  # old, or "equal"
        kept = [(i, c) for i, c in self.versions if not leq(c, clock)]
        self.versions = kept + [(items, clock)]

    def sync(self, other: "PlainStore") -> None:
        for items, clock in list(self.versions):
            other.add(items, clock)
        for items, clock in list(other.versions):
            self.add(items, clock)


def loses_something(kind: type, seed: int) -> bool:
    rng, stores, added = random.Random(seed), [kind("X"), kind("Y")], set()
    devices = {name: (set(), {}) for name in ("laptop", "phone", "tablet")}
    for n in range(12):
        device, store = rng.choice(list(devices)), rng.choice(stores)
        if rng.random() < 0.5:
            carts, context = store.get()  # look at the cart
            devices[device] = (set().union(*carts), context)
        else:
            cart, context = devices[device]
            added.add(f"item {n}")
            cart = cart | {f"item {n}"}
            store.put(cart, context)  # and add one thing
            devices[device] = (cart, context)
        if rng.random() < 0.3:
            stores[0].sync(stores[1])
    stores[0].sync(stores[1])
    left = set().union(*stores[0].get()[0])
    return not added <= left


if __name__ == "__main__":
    for kind in (PlainStore, Store):
        lost = sum(loses_something(kind, seed) for seed in range(2000))
        print(f"{kind.__name__:10} lost an item in {lost} of 2000 runs")
```

```text
PlainStore lost an item in 1880 of 2000 runs
Store      lost an item in 0 of 2000 runs
```

Three devices, two servers, twelve steps, and nothing ever crashes. That is an ordinary afternoon for a shopping cart. (Did you find only about two of three runs? Then you have looked for the items that the devices show at the end. A device that has looked again no longer shows the lost item either. That is what makes such a loss so quiet.) The plain vectors work well as long as each server has one client, and that is the trouble with such a bug: the first test always passes.

</details>

<details class="check" markdown="1">
<summary>Solution 2: a form with three fields</summary>

```python
def merge_form(base: dict, mine: dict, theirs: dict) -> tuple[dict, list[str]]:
    """Returns the merged form, and the fields that a person must look at."""
    result, conflicts = {}, []
    for field in base:
        if mine[field] == theirs[field] or mine[field] == base[field]:
            result[field] = theirs[field]  # the same, or only they changed it
        elif theirs[field] == base[field]:
            result[field] = mine[field]  # only I changed it
        else:
            result[field] = theirs[field]
            conflicts.append(field)
    return result, conflicts


if __name__ == "__main__":
    base = {"name": "Ann Lee", "city": "Bonn", "phone": "123"}
    laptop = base | {"city": "Berlin", "phone": "456"}
    phone = base | {"name": "Ann Lee-Moore", "phone": "789"}
    print(merge_form(base, laptop, phone))
```

```text
({'name': 'Ann Lee-Moore', 'city': 'Berlin', 'phone': '789'}, ['phone'])
```

The new city and the new name do not disturb each other, and both survive. Only the phone number needs a person. Without the base you could not tell a field that was *changed* from one that was only *different*, and everything would look like a conflict.

</details>

<details class="check" markdown="1">
<summary>Solution 3: fifty servers, and pruning</summary>

```python
# Goes below the program from "In code".
import random


def prune(clock: Clock, last_used: dict[str, int], keep: int) -> Clock:
    """Keep only the entries that were bumped most recently."""
    recent = sorted(clock, key=last_used.get)[-keep:]
    return {node: clock[node] for node in recent}


if __name__ == "__main__":
    rng = random.Random(1)
    clock: Clock = {}
    last_used: dict[str, int] = {}
    for step in range(1_000):
        node = f"n{rng.randrange(50)}"
        clock, last_used[node] = bump(clock, node), step
    print(len(clock), "entries, sum", sum(clock.values()))

    newer = bump(clock, "n7")
    last_used["n7"] = 1_000
    print("old against new:             ", compare(clock, newer))
    small = prune(newer, last_used, keep=10)
    print("old against the pruned new:  ", compare(clock, small))

    cut = next(node for node in newer if node not in small)
    newest = bump(small, cut)  # the next write goes through a forgotten server
    print("newest against the one before:", compare(newest, newer))
    newest = {**small, cut: newer[cut] + 1}  # the server knows its own number
    print("... if it knows its number:  ", compare(newest, newer))
```

```text
50 entries, sum 1000
old against new:              before
old against the pruned new:   concurrent
newest against the one before: before
... if it knows its number:   concurrent
```

The old version knows of forty servers that the pruned one has forgotten. So the new version no longer looks newer, and the store keeps both. That is a false conflict. It costs a merge, and nothing is lost.

The third line is worse. The server that was cut starts again at 1. The newest version of all now looks *older* than the one it replaces, and the next sync throws it away. So there is a condition: a server must keep its own number in a safe place, and never take it from the vector alone. Then the only mistake that is left is the harmless one, and that is why systems dare to prune.

</details>

<details class="check" markdown="1">
<summary>Solution 4: who can have caused it?</summary>

```python
# Goes below the program from "In code".
class Machine:
    log: list[tuple[str, Clock]] = []  # one list for all machines

    def __init__(self, name: str) -> None:
        self.name, self.clock = name, {}

    def local(self, what: str) -> Clock:
        self.clock = bump(self.clock, self.name)
        Machine.log.append((f"{self.name}: {what}", self.clock))
        return self.clock

    def send(self) -> Clock:
        return self.local("sends")  # the whole vector travels along

    def receive(self, clock: Clock) -> None:
        self.clock = merge(self.clock, clock)
        self.local("receives")


if __name__ == "__main__":
    web, shop, bank = Machine("web"), Machine("shop"), Machine("bank")
    web.local("deploys")
    to_shop = web.send()
    bank.local("changes its settings")
    shop.receive(to_shop)
    shop.local("writes a price")
    to_bank = shop.send()
    web.local("clears its cache")
    bank.receive(to_bank)
    error = bank.local("ERROR")
    for what, clock in Machine.log[:-1]:
        print(f"{what:27} {compare(clock, error)}")
```

```text
web: deploys                before
web: sends                  before
bank: changes its settings  before
shop: receives              before
shop: writes a price        before
shop: sends                 before
web: clears its cache       concurrent
bank: receives              before
```

This is how you use vectors when you look for a fault: they don't tell you the cause, but they tell you what *cannot* have been the cause. The cache is out, however close the two lines stand in the log. All the others are still in, the deploy on another machine included.

</details>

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

put(value, context), on server X:
    drop every stored version whose dot is inside context
    store (value, dot = next number of X, context)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from typing import NamedTuple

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


class Version(NamedTuple):
    items: frozenset[str]
    dot: tuple[str, int]  # the name of this write: which server, and its number there
    context: Clock  # what the writer had seen


def seen(dot: tuple[str, int], context: Clock) -> bool:
    server, number = dot
    return number <= context.get(server, 0)


class Store:
    """One server. It keeps every version that nobody has knowingly replaced."""

    def __init__(self, name: str) -> None:
        self.name, self.count = name, 0
        self.versions: list[Version] = []

    def get(self) -> tuple[list[frozenset[str]], Clock]:
        context: Clock = {}
        for v in self.versions:
            context = merge(merge(context, v.context), dict([v.dot]))
        return [v.items for v in self.versions], context

    def put(self, items: set[str], context: Clock) -> None:
        self.count = max(self.count, context.get(self.name, 0)) + 1
        self.versions = [v for v in self.versions if not seen(v.dot, context)]
        self.versions.append(Version(frozenset(items), (self.name, self.count), context))

    def sync(self, other: "Store") -> None:
        both = {v.dot: v for v in self.versions + other.versions}.values()
        kept = [v for v in both if not any(seen(v.dot, w.context) for w in both)]
        self.versions, other.versions = list(kept), list(kept)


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

    # The same story, but both devices write through X.
    print("both through X: ", compare(bump(base_clock, "X"), bump(base_clock, "X")))
    x, y = Store("X"), Store("Y")
    x.put({"book"}, {})
    _, context = x.get()  # laptop and phone both read the cart here
    x.put({"book", "lamp"}, context)
    x.put({"book", "pen"}, context)
    x.sync(y)
    carts, context = y.get()
    print("with dots, Y has:", [sorted(cart) for cart in carts], context)
    y.put(set().union(*carts), context)
    print("after the merge: ", [sorted(cart) for cart in y.get()[0]], y.get()[1])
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
both through X:  equal
with dots, Y has: [['book', 'lamp'], ['book', 'pen']] {'X': 3}
after the merge:  [['book', 'lamp', 'pen']] {'X': 3, 'Y': 1}
```

"Both through X" says "equal", and that is the trap of Step 6: two different carts, and vectors that call them the same. With dots, both reach Y, and the merge finds them.

## At work: merging without bringing things back

A union never forgets. Alice removes the lamp on her laptop, her phone adds a pen, and the union of the two carts holds the lamp again. There is a better merge, and you have used it if you have ever used Git. Remember the version that both changes started from, the **base**. Then you can tell what each side *did*, and not only what it has.

```python
def three_way_merge(base: set[str], mine: set[str], theirs: set[str]) -> set[str]:
    """Take what the others have now, and repeat on it what I did."""
    added, removed = mine - base, base - mine
    return (theirs | added) - removed


if __name__ == "__main__":
    base = {"book", "lamp"}
    laptop = {"book"}  # removed the lamp
    phone = {"book", "lamp", "pen"}  # added a pen
    print("union:    ", sorted(laptop | phone))
    print("three-way:", sorted(three_way_merge(base, laptop, phone)))
    print("other way:", sorted(three_way_merge(base, phone, laptop)))
```

```text
union:     ['book', 'lamp', 'pen']
three-way: ['book', 'pen']
other way: ['book', 'pen']
```

It works for sets, for the fields of a form, and for the lines of a text file. If both sides changed the *same* field or the same line, no rule can know what is meant, and a person has to look. That is what Git calls a merge conflict.

This is also the right repair when a single database refuses your save because of a version number. Do not just load the new text and save the old screen again. Repeat your *change* on the new version.

Before you choose a database, ask what it does when two places accept a write at the same moment:

| System | What happens to two concurrent writes |
| --- | --- |
| PostgreSQL, MySQL or MongoDB with one leader | It cannot happen. The leader puts them in order. |
| Cassandra, and by default DynamoDB with several regions | Last write wins, by timestamp. One of them is dropped without a word. |
| CouchDB | Both are kept. One is shown, and the other is marked as a conflict that you can look up. |
| Riak | Both are handed to you as siblings, in every bucket type that you create. In the built-in default type, the later time wins, as in the second row. |
| Git | Both are kept, and you merge. |

The second row is the one to know about. Nobody gets an error there.

## Carry it through: from the clock to a number

This is practice in [carrying a repair through](/distributed-systems/foundations/carrying-it-through/). The repair comes from this stage. The work is in the three looks.

> A notes app. Each note lives on the phone and on the server. A save sends the text and the time on the phone's clock, and the server keeps the save with the later time. Three servers run this program, for 300,000 phones and four million notes. Last month somebody's phone had its clock in the year 2031. Since then, one family can't change its shopping list any more, because every new save is "older". Support has heard of 40 such notes.

**The repair is decided.** No clock decides any more. Each note gets a version number. The phone sends the number that its text is based on, and the server saves only if this is still the note's number. If it isn't, the app shows both texts. That is the second row of the table in [Step 5](#step-5-do-you-need-a-vector-at-all).

Write down what each of the three looks finds. Then open the boxes.

<details class="check" markdown="1">
<summary>What is here already?</summary>

**What can't I change?** Begin with this one here, because the other answers depend on it. The old apps stay. For months, saves will arrive with a time and without a number, and the server can't know what they were based on. For those it decides as today, with one cheap improvement: it never believes a time that lies in the future. It takes the earlier one of the phone's time and its own. Count the old apps every week, and set a day for the last of them.

**Already wrong, the kind that you can find.** Notes with a time from the future: `saved_at` later than now. For a new app, these notes are free on the day of the change, because the new rule doesn't ask for the time. For an old app they are not. It is still judged by the time, and the stored time still says 2031. So the family with the old app stays locked out, and the plan needs one more step: set every time from the future back to now, once. Count these notes before and after, so that you know it and don't just hope. Support has heard of 40. The count will be higher, because most people don't write to support.

**Already wrong, the kind that you can't find.** The saves that were thrown away because a wrong clock called them older. The server has kept nothing of them, so no question to the database brings them back. But somebody else was watching: each phone still has its own text. So the new app compares its text with the server's on its first start, and where they differ, it shows both.

</details>

<details class="check" markdown="1">
<summary>How do I get there?</summary>

The plan that comes to mind first: add the column, then the new server, on one machine after the other. Write down the state in between, in which an old server stands next to one that trusts the number.

```python
# This one stands alone.
class Note:
    def __init__(self) -> None:
        self.text, self.version, self.saved_at = "milk", 3, 1000

    def save_v1(self, text: str, saved_at: int) -> str:
        """Today's server. The later clock wins."""
        if saved_at > self.saved_at:
            self.text, self.saved_at = text, saved_at
        return f"version {self.version}"

    def save_v2(self, text: str, saved_at: int, now: int) -> str:
        """Decides like today's server, and counts each change."""
        saved_at = min(saved_at, now)  # no time from the future
        if saved_at > self.saved_at:
            self.text, self.saved_at = text, saved_at
            self.version += 1
        return f"version {self.version}"

    def save_v3(self, text: str, based_on: int, now: int) -> str:
        """Trusts the number, and keeps the time for the old apps."""
        if text == self.text:
            return f"saved, version {self.version}"  # it came twice
        if based_on != self.version:
            return "refused: somebody else has changed it"
        self.text, self.version = text, self.version + 1
        self.saved_at = now  # old apps are still judged by this
        return f"saved, version {self.version}"


def in_between(old_server: str) -> None:
    note = Note()  # phone A and phone B both show "milk", version 3
    if old_server == "save_v1":
        answer = note.save_v1("milk, eggs", saved_at=2000)
    else:
        answer = note.save_v2("milk, eggs", saved_at=2000, now=2000)
    print(f"B saves through {old_server}: {answer}")
    print("   A saves, based on 3:", note.save_v3("milk, bread", 3, 2001))
    print("   A's app asks again: ", note.save_v3("milk, bread", 3, 2002))
    print(f"   the note says {note.text!r}")


if __name__ == "__main__":
    in_between("save_v1")
    in_between("save_v2")
```

```text
B saves through save_v1: version 3
   A saves, based on 3: saved, version 4
   A's app asks again:  saved, version 4
   the note says 'milk, bread'
B saves through save_v2: version 4
   A saves, based on 3: refused: somebody else has changed it
   A's app asks again:  refused: somebody else has changed it
   the note says 'milk, eggs'
```

Look at the first four lines. B's save went through an old server, which changed the text and didn't count. So the number still said 3, A's save was taken, and the eggs are gone. Nobody was told. The old trouble lost a save when a clock was wrong. This state in between loses one whenever two people write, which is far more often.

So there is a release in between, `save_v2`. It decides as today, and it counts every change. **First all of them keep the number up to date. Then one of them trusts it.**

| Step | The way back |
| --- | --- |
| 1. the column `version`, with 1 in every row | none needed |
| 2. `save_v2` on all three servers | the old server. But then the numbers stand still again, and step 4 has to wait until `save_v2` has been everywhere once more |
| 3. set every `saved_at` from the future back to now, in one statement | none. Keep the list of these notes and their old times |
| 4. `save_v3` on all three. It trusts the number if a phone sends one, and otherwise works like `save_v2` | `save_v2` |
| 5. the new app | none. Nobody takes an app back from 300,000 phones. So it goes last |

Step 3 comes after step 2 and not before it. As long as one server still believes any time it is given, a phone with a wrong clock can lock a note again one minute after you have cleaned up.

The way back from step 4 to the old server leads through step 2, and never past it.

</details>

<details class="check" markdown="1">
<summary>What happens to it at work?</summary>

**Do it twice.** A's save is taken, the answer gets lost, and the app sends it again, "based on 3". By now the note is at 4, and the change is A's own. Without the first two lines of `save_v3`, the app would show A a conflict with A's own text. Take those two lines out and run it. And look at what `save_v3` answers: the new number. The phone needs it, because A's next save has to be based on 4.

**Two rules side by side.** For months, the old apps are judged by the time and the new ones by the number. Then every save has to keep *both* up to date, whichever of the two it was judged by. `save_v2` counts, for those who trust the number. And `save_v3` writes the time, for those who are judged by it. The first half is the table above. The second half is one line that is easy to forget:

```python
# Goes below the program from "Carry it through: from the clock to a number".
if __name__ == "__main__":
    note = Note()
    print("new app, at 3000:", note.save_v3("milk, bread", 3, now=3000))
    # An old app was offline. It wrote at 2000 and comes online at 4000.
    print("old app, from 2000:", note.save_v2("milk", 2000, now=4000))
    print(f"   the note says {note.text!r}")

    locked = Note()
    locked.saved_at = 9000  # from a phone whose clock was far ahead
    print("old app, locked note:", locked.save_v2("tea", 5000, now=5000))
    locked.saved_at = min(locked.saved_at, 5000)  # set back, once
    print("after the one repair:", locked.save_v2("tea", 5001, now=5001))
```

```text
new app, at 3000: saved, version 4
old app, from 2000: version 4
   the note says 'milk, bread'
old app, locked note: version 3
after the one repair: version 4
```

The old app's text from 2000 is dropped, as it is today, because the note was saved at 3000. Now take the line `self.saved_at = now` out of `save_v3` and run it again. The note says `'milk'`. The stored time still said 1000, so a text from 2000 looked newer than the one from 3000, and it replaced it without a word. The last two lines are step 3 of the table: the locked note, before and after the one repair.

The question to ask whenever an old rule and a new rule live side by side: **what does each rule read, and does everybody who writes keep it true?**

**Let two come at once.** Two phones, both based on 3, on two servers. Looking at the number and changing it must be one statement: `UPDATE note SET text = ?, version = version + 1 WHERE id = ? AND version = ?`. Then the server asks how many rows were changed. That is the compare-and-swap of [this page](/distributed-systems/concurrency/atomics-and-cas/), done by the database.

**What does it lean on?** This works as long as *every* change counts. Who else writes notes? The tool that brings in notes from another app, and the tool with which support repairs a note by hand. A single writer that doesn't count brings the silent loss back. So put the counting where nobody can forget it: one function that every program has to use, or a trigger, which is a small program inside the database that runs with every change.

**Which number decides?** How often will people see "somebody else has changed it"? Today the rule hides these cases. From step 4 on, each one is a screen. Nobody can work this number out at a desk, so let `save_v2` measure it: for one week, it counts how often a note gets saves from two devices within a minute. If that happens 30 times a day, a plain screen with both texts will do. If it happens 30,000 times, the app needs the [three-way merge](#at-work-merging-without-bringing-things-back) before step 4, or support will not sleep.

</details>

## Pitfalls at work

The steps above show the vectors while every machine keeps its memory. This section is about the days when one of them doesn't. Each heading is a question that somebody with experience asks of a system in which several places accept writes. Ask it of your own system first. Then read what it finds.

### A machine came back from a backup. Whose number does it write with?

**It shows itself like this.** A server's disk dies on Friday, and it is restored from Sunday's backup. Everything looks healthy. But for a few days, some changes that people make through this server are gone a minute later, without an error.

Exercise 3 has the condition in one sentence: a server must keep its own number in a safe place. After a restore, the safe place itself is a week old. The server goes on counting at Sunday's number, and the other servers have long seen higher numbers from it. To them, its new writes are old news.

```python
# This one stands alone.
def newer(a: dict[str, int], b: dict[str, int]) -> bool:
    """True if version a has seen everything that b has, and more."""
    names = set(a) | set(b)
    return a != b and all(a.get(n, 0) >= b.get(n, 0) for n in names)


class Server:
    def __init__(self, name: str) -> None:
        self.name, self.own = name, 0  # its own number, kept on its disk
        self.value, self.vector = "", {}

    def write(self, value: str) -> None:
        self.own += 1
        self.value = value
        self.vector = {**self.vector, self.name: self.own}

    def sync_from(self, other: "Server") -> str:
        if newer(other.vector, self.vector):
            self.value, self.vector = other.value, dict(other.vector)
            return "takes it"
        if newer(self.vector, other.vector) or self.vector == other.vector:
            return "throws it away as old"
        return "keeps both: a conflict"


if __name__ == "__main__":
    for new_name in (False, True):
        x, y = Server("X"), Server("Y")
        for text in ("milk", "milk, eggs"):
            x.write(text)
        backup = (x.value, dict(x.vector), x.own)  # Sunday night
        for text in ("milk, eggs, tea", "milk, eggs, tea, salt"):
            x.write(text)
        y.sync_from(x)  # Y has everything up to X: 4
        x.value, x.vector, x.own = backup  # Friday: the disk died
        if new_name:
            x.name, x.own = "X2", 0  # a restored machine is a new writer
        x.write("milk, eggs, candles")
        what = y.sync_from(x)
        print(f"restored as {x.name:2}: writes {x.vector}, and Y {what}")
```

```text
restored as X : writes {'X': 3}, and Y throws it away as old
restored as X2: writes {'X': 2, 'X2': 1}, and Y keeps both: a conflict
```

Restored under its old name, X wrote its third change. Y had already seen four changes from X, so "X: 3" could only be something old, and Y threw the candles away. This is the rule of [Step 3](#step-3-comparing-two-vectors) doing its work on a number that was given out twice.

**What to do.** A machine that comes back from a backup is **a new writer and gets a new name**, here X2. Then its first change says "I have seen X up to 2, and this is the first from X2". Y compares, finds that neither has seen everything of the other, and reports a conflict, which is the truth: two lists grew apart. The price of the new name is one more entry in every vector, for ever. That is why the name changes only after a restore, and not at every restart. For a plain restart, the number on the disk is still right.

The same holds for a phone that is set up again from an old backup, and for a server that is replaced by an empty machine with the old name.

**The question:** "can a writer ever come back with less memory than it had?" If yes, how does it learn that it must not use its old name?

### Does a delete survive until everybody has heard of it?

**It shows itself like this.** A contact that was deleted in spring is back in summer. Nobody typed it in again.

The page showed that a union brings deleted things back, and the three-way merge needs a base to repair it. Many systems do something simpler: a delete leaves a small note, "this was deleted" (often called a tombstone), and the note wins over any copy that still has the entry. That works as long as the note is still there when the last old copy turns up. But the notes pile up, so somebody adds a job that throws away notes older than 30 days.

```python
# This one stands alone.
class Device:
    def __init__(self, name: str) -> None:
        self.name = name
        self.contacts: set[str] = set()
        self.removed: set[str] = set()  # notes: "this one was deleted"

    def delete(self, who: str) -> None:
        self.contacts.discard(who)
        self.removed.add(who)

    def sync(self, other: "Device") -> None:
        removed = self.removed | other.removed
        both = (self.contacts | other.contacts) - removed
        for device in (self, other):
            device.contacts, device.removed = set(both), set(removed)


if __name__ == "__main__":
    for clean_up_before_the_tablet_is_back in (False, True):
        phone, laptop, tablet = Device("phone"), Device("laptop"), Device("t")
        for device in (phone, laptop, tablet):
            device.contacts = {"ann", "ben", "old landlord"}
        phone.delete("old landlord")
        phone.sync(laptop)  # the tablet lies in a drawer
        if clean_up_before_the_tablet_is_back:
            phone.removed.clear()  # "these notes are 30 days old"
            laptop.removed.clear()
        tablet.sync(phone)  # two months later
        print("notes cleaned up early:", clean_up_before_the_tablet_is_back)
        print("   the phone now has", sorted(phone.contacts))
```

```text
notes cleaned up early: False
   the phone now has ['ann', 'ben']
notes cleaned up early: True
   the phone now has ['ann', 'ben', 'old landlord']
```

While the note exists, the tablet learns from it and drops the landlord. After the cleanup, there is nothing to learn from. The tablet's old copy and the phone's silence look exactly like "the tablet has a contact that the phone has never heard of", and the sync dutifully hands it over to every device.

**What to do.** A note may go only when every copy has seen it. So the system has to know its copies:

- Keep a list of the devices, with the time of each one's last sync. Clean up notes older than the *oldest* of those times, and never by the calendar alone.
- A device that has been away for longer than you keep notes may not merge. It throws its own data away and takes a full copy from the others. Say so on the screen, because something that was typed only there is lost.

Databases meet this too. Cassandra keeps such notes for ten days by default (`gc_grace_seconds`), and a server that was down for longer must be emptied and filled again before it rejoins.

**The question:** "how long can a copy be away, and what do we do with one that was away for longer?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**An old client sends no list of what it has seen. What may the server assume for it?** A game saves its state from a web page and from an old tablet app. Loading takes longer every day, and after two weeks it takes 50 seconds. The tablet's saves say "I have seen nothing", so the store can't know that a save replaces the one before it, and keeps them all: 720 saves of 5 KB in two hours of play are 3.6 MB.

Two repairs suggest themselves, and both turn a slow load into a silent loss. "The last save wins" throws away what was reached on the web while the tablet was on a train. "Treat the tablet as if it had seen everything" does the same, and says so with the server's authority. The store kept too much, but it never lost anything.

The safe assumption is the smallest one that is certainly true: **a device has seen its own earlier saves.** For an empty list, the server fills in exactly the versions that this device saved before, and nothing else. Then at most one version for each device is left, and what the other device did stays as a sibling to be merged.

The pile that is there already is cleaned by doing what a good client does: load all versions, merge them, and save with the list of exactly those versions that were read. A save that comes in meanwhile is not on the list and stays. Don't delete "everything older than a day": the only version from the web could be among it. And clean after the server is repaired, or the pile grows again.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A store keeps both versions when two writes are concurrent and hands both to the next reader, who merges them and writes the result back with the vectors it was given. A nightly script sets the price of 500 articles with plain writes, without reading first. After a month, some articles have 30 versions, and reading them is slow.</summary>

The script writes without saying what it has seen. So each of its writes is concurrent with everything that is there, and the store keeps it as one more sibling, as [Step 4](#step-4-version-vectors-for-stored-data) says it must. Nobody merges them, because the script never reads. Every writer has to hand back the vector of what it read, also a script that "only sets a value". Let it read first, merge, and write with that context. And watch the number of siblings for each key, with an alarm at three.

</details>

<details class="check" markdown="1">
<summary>A team replaces a broken server with a new, empty machine and gives it the old name and address, so that no settings have to change. The cluster looks fine. Over the next days, users of that server report edits that vanish.</summary>

*Whose number does it write with?* The new machine begins its own count at 1, under a name whose numbers the others have seen up to, say, 80,000. Each of its writes looks ancient and is thrown away, until its count has passed 80,000. An empty machine is the hardest case of a writer that comes back with less memory. Give it a new name, or let it ask the others "what is the highest number you have seen from me?" before it accepts its first write.

</details>

<details class="check" markdown="1">
<summary>A notes app syncs between devices and keeps a note "deleted" for each removed entry for 90 days. A user finds an old phone in a box after half a year, switches it on, and the next morning has 40 notes back that were deleted long ago.</summary>

*Does a delete survive until everybody has heard of it?* It survived for 90 days, and the phone was away for 180. Its 40 notes look like notes that the other devices have never seen. The server knows when each device last synced. One that was away for longer than the notes are kept must not merge: it gets a full copy, after the user was asked whether anything on it should be kept. And the cleanup should go by the oldest device that is still on the list. A device that has not been seen for a year can be taken off the list, and then it falls under the first rule.

</details>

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
- **Pruning causes false conflicts.** Dropping an old entry can make an ancestor look concurrent with its descendant. You get a harmless but annoying sibling, as long as every server remembers its own number (exercise 3).
- **Siblings have to be merged by someone.** A cart can take the union. A bank balance cannot. If the application has no sensible merge, detecting the conflict has only moved the problem.
- **Deletes are subtle.** With a union merge, an item removed on one device comes back from the other. Dynamo's paper admits deleted cart items could resurface. A three-way merge avoids it as long as you know the common base. Without one, you need [CRDTs](/distributed-systems/replication/crdts/).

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
