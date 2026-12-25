---
title: "CRDTs: Merging Without Coordination"
description: Data types designed so that any two copies can always be merged, in any order, with the same result. Counters, sets and the ideas behind collaborative editors and local-first apps.
kind: concept
level: Intermediate
time: 50 min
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

Keep two G-Counters: one for increments and one for decrements. The value is the first minus the second. This is a **PN-Counter**. Such a counter can be below zero for a while, when a device has heard of the decrements before the increments. So don't raise an alarm at a negative number before the devices have met.

### Step 4: Sets, and the problem with removing

A set where you only add is easy: merge by union. Removal is the hard part. Your phone removes "milk". Your laptop still has it. After a union merge, the milk is back.

The **OR-Set** (observed-remove set) solves it by giving every add a unique tag.

- **Add** an item: attach a fresh tag.
- **Remove** an item: record the tags of that item *that you have seen*.
- An item is in the set if it has at least one tag that nobody removed.

If the laptop re-adds "milk" while the phone removes it, the re-add carries a new tag that the phone never saw, so it survives. **A concurrent add beats a remove.** That is a design choice, and usually the one users expect.

### Step 5: Something that belongs to an entry

A real shopping list has more than names. Somebody ticks "milk" in the shop. At the same moment somebody at home adds "milk" again, because a cake needs a second bottle. After the sync, is there milk to buy?

If you store "milk is ticked", the new bottle appears as bought, and nobody brings it. The mistake is the same as with removing: the tick was put on a *name*, and it was meant for *one entry*, the one that the person in the shop had seen. So the cure is the same too. **Tick the tags that you have seen.** The second bottle has a new tag, and nobody has ticked that one.

For a quantity, ask first what two changes at the same time should mean. "One more" here and "one more" there should give two more, so that is a counter for each entry. "Make it 3" and "make it 5" cannot both be true, so that is a single value, and one of the two will lose.

### Step 6: Single values

For one field there are two choices. A **last-writer-wins register** keeps the value with the highest `(timestamp, replica id)` and drops the other. A **multi-value register** keeps all concurrent values and lets the application decide. The first is simple and lossy. The second is the "siblings" idea from the vector clocks page.

### Step 7: Text

Collaborative editors need a list CRDT. The idea: give every character a unique id that never changes, and record each insert as "after the character with id X". Positions like "index 5" shift when others type. Ids don't. Deleting marks a character as removed without forgetting its id.

Making this fast and compact is an active research area. You do not need to implement one. You need to know that libraries such as Automerge and Yjs do, and that the hard parts are memory overhead and keeping two people's simultaneous typing from interleaving letter by letter.

### Step 8: A rule about the whole

"At most 100 seats." Two phones without a connection each sell the last one. No merge can repair that afterwards, because both sales were confirmed. A rule about the total needs somebody who knows the total.

Unless you change the question. Give each phone a **share** beforehand: 60 seats here, 40 there. Now "may I sell one?" is a question about the phone's *own* number, and it needs nobody else. As long as every phone stays within its share, the total cannot go wrong. When two phones meet, one can pass some of its share on. You will build this in exercise 5.

### Step 9: Which type for what?

| What you have | What two changes at the same time should do | Take |
| --- | --- | --- |
| How often something happened | both count | A counter with one number for each device |
| A collection of things | both stay. You remove only what you have seen | An OR-Set |
| A tick, a star, "done" | it belongs to the entry that was seen | A set of tags |
| One field: a title, a color | one of them wins, the other is dropped | A last-writer-wins register |
| One field, and no change may be lost | keep both, and ask a person | A multi-value register |
| A text that several people write | everything stays, in its place | A list CRDT, from a library |
| A limit on the total | cannot be merged | Shares, or one place that decides |

A real document is a mixture. Go through it field by field, and ask the question in the middle column each time.

For a tick or a star, ask one more thing. Ann marks the entry "rope" with a star, while Ben removes it. With tags, the entry disappears together with its star, because Ben had seen the tag that Ann has marked. If the star is to win, let the star also be a new add. Then "rope" gets a fresh tag that Ben cannot know of.

{% include drill.html id="ds-crdt-fields" %}

### Step 10: Local-first software

CRDTs make a particular architecture possible. The copy on your device is the real one. The app reads and writes it instantly, online or off. Sync happens in the background, between devices or through a server that is only a relay. This is **local-first** software.

## What people get wrong

- **"CRDTs resolve conflicts correctly."** They resolve them *deterministically*. Every replica gets the same answer. Whether that answer is what the users wanted is a design decision someone made in advance, such as "add beats remove".
- **"No edit is lost."** No edit is lost by the *sync*. A last-writer-wins register is a CRDT and throws away one of two concurrent values by design. Read which type you are using.
- **"A CRDT is a kind of database."** It is a data type with a merge function. Storage, networking and deciding who may edit are all still yours to build.
- **"Deleting something frees its space."** A removed item usually leaves a marker behind, so that a replica that has not heard of the removal cannot bring the item back. Those markers accumulate, and reclaiming them safely needs to know that every replica has seen them.
- **"With CRDTs I no longer need coordination."** For anything that only accumulates, true. A rule about the whole, such as "at most 100 seats" or "balance never below zero", cannot be kept by replicas that do not talk, unless each of them got a share beforehand.
- **"Strong eventual consistency is nearly strong consistency."** It promises that replicas which have seen the same updates are equal. It promises nothing about what you read before they have.

## Try it yourself

{% include viz.html type="crdt" %}

Two replicas side by side, with a sync button between them.

1. In **Counter** mode, increment each replica a few times while offline, then sync. Sync again. The total does not change.
2. Switch to **Naive counter** and do the same. Watch it lose or double counts.
3. In **Set** mode, add "milk" on both, sync, then remove it on one and re-add it on the other. Sync and see which wins.
4. Open the **internal state** panel to see the per-replica counts and the tags.

## Build it by hand

You will build three CRDTs from scratch: a counter that never loses an increment, a set where adding and removing can happen on different devices at once, and a shopping list with ticks. Each is a class with a `merge` method, and the craft is entirely in choosing state for which merging is safe.

### Build 1: A counter that knows who counted

A single shared number cannot be merged: given 3 and 2, is the answer 3, 5, or something else? Keep one count per replica and the question disappears.

```python
class GCounter:
    def __init__(self, replica: str) -> None:
        self.replica = replica
        self.counts: dict[str, int] = {}

    def increment(self, n: int = 1) -> None:
        self.counts[self.replica] = self.counts.get(self.replica, 0) + n

    def value(self) -> int:
        return sum(self.counts.values())
```

A replica only ever raises its own entry. The value everyone sees is the sum.

### Build 2: Merge by taking the larger

Each entry only grows, so for any entry the larger number is the more recent one.

```python
    def merge(self, other: "GCounter") -> None:
        for replica, n in other.counts.items():
            self.counts[replica] = max(self.counts.get(replica, 0), n)
```

Because the merge is "take the maximum", it has the three properties from Step 1 for free. Order does not matter, grouping does not matter, and merging the same state twice changes nothing.

### Build 3: A set, and why removal is hard

For a set that only grows, union is a perfect merge. Removal breaks it: if one replica removes milk while another adds milk, should the merged set contain it? Storing only "milk is absent" cannot tell "removed" apart from "never heard of it".

The fix is to give every add a unique **tag**, here the replica's name and a sequence number.

```python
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
```

`adds` maps each item to all the tags it was ever added with. `removed` collects tags that have been cancelled. Such a record of deleted things is called a **tombstone**.

A tag is unique only while `seq` never goes back and the name belongs to one device. An app that is installed again begins at 0, and what happens then is a [pitfall further down](#is-every-replicas-name-used-by-one-writer-only-for-ever).

### Build 4: Remove only what you have seen

```python
    def remove(self, item: str) -> None:
        self.removed |= self.adds.get(item, set())  # only the tags seen here

    def items(self) -> list[str]:
        return sorted(item for item, tags in self.adds.items() if tags - self.removed)
```

`remove` cancels the tags this replica currently knows for the item, and no others. An add that happened elsewhere, with a tag this replica has never seen, is untouched. An item is present if it has at least one tag that has not been cancelled: `tags - self.removed` is the set difference.

This is where the name comes from. OR-Set stands for observed-remove set: you can only remove what you have observed.

### Build 5: Merge the set

Both pieces of state only grow, so both merge by union.

```python
    def merge(self, other: "ORSet") -> None:
        for item, tags in other.adds.items():
            self.adds.setdefault(item, set()).update(tags)
        self.removed |= other.removed
```

### Build 6: Try the hard cases

```python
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

The counter is synced three times, once redundantly, and both sides read 5. In the set, the phone removes milk while the laptop adds it again with a fresh tag. After merging both ways, both hold eggs and milk: the concurrent add wins, and both replicas agree.

### Build 7: Ticks

The shopping list from Step 5. It is an OR-Set with one more set of tags.

```python
class ShoppingList(ORSet):
    """The same trick once more: tick the tags that you have seen."""

    def __init__(self, replica: str) -> None:
        super().__init__(replica)
        self.ticked: set[Tag] = set()

    def tick(self, item: str) -> None:
        self.ticked |= self.adds.get(item, set())

    def to_buy(self) -> list[str]:
        done = self.removed | self.ticked
        return sorted(item for item, tags in self.adds.items() if tags - done)

    def merge(self, other: "ShoppingList") -> None:
        super().merge(other)
        self.ticked |= other.ticked
```

`tick` looks exactly like `remove`. It collects the tags that this device knows. `to_buy` leaves out what is removed or ticked. And `merge` is one more union.

```python
shop, home = ShoppingList("shop"), ShoppingList("home")
home.add("milk")
shop.merge(home)
shop.tick("milk")  # bought...
home.add("milk")  # ...while somebody at home needs a second one
print("shop, before the sync:", shop.to_buy())
shop.merge(home)
home.merge(shop)
print("shop and home, after: ", shop.to_buy(), home.to_buy())
```

The person in the shop has nothing left to buy, until the next sync brings a milk with a new tag. If `ticked` were a set of names, the second bottle would have come with the tick already on it.

### Check it

- Merge in a different order, and merge extra times. The final values must not change.
- After `a.merge(b); b.merge(a)`, the two replicas' `items()` must be equal.
- Break it on purpose: make `GCounter.merge` add the counts. The duplicate sync now inflates the total.
- Then make `ORSet.remove` delete the item from `adds`, and take out the line where the laptop adds milk again. The set still holds milk on both devices, although it was removed and nobody added it again. The laptop still had the tag, and nothing recorded that it was cancelled. With the right `remove`, both show only eggs.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **A counter that can go down.** Build it from two `GCounter`s. Three devices do +4, then +3 and −2, then +5. Merge them in any order, some of them twice. (10 on all three. If you lower your own entry instead, a merge raises it again)
2. **The last writer wins.** Build a register that keeps the value with the highest `(time, device)`. The phone's clock is 80 ms ahead, and the laptop's change comes 20 ms after the phone's. (Both show the phone's value. The newer one is dropped)
3. **Two checks, not one.** Test the set with 2,000 random histories on three replicas. Do they all agree after a full sync? And if milk is then removed by one of them, is it gone after the next sync? Test the broken `remove` as well. (Both sets always agree. In the broken one, the milk nearly always comes back)
4. **A late letter.** Tombstones grow for ever. Everybody has seen the removal, so you forget the tag. Then a sync message arrives that was sent before the removal. (The milk is back)
5. **Shares that can be lent.** 100 seats, 60 for the west and 40 for the east. Each side sells only from its own share, and can pass on some of it when they meet. 30 people want a seat in the west and 70 in the east. After that, the west lends 20 to the east, they meet, and those who are still waiting in the east try again. The message about the loan may arrive twice. (The east gets 40, then 20 more. 10 seats stay unsold in the west. Never more than 100 are sold)

<details class="check" markdown="1">
<summary>Hint for 5</summary>

Who may raise which number? "20 less for me, 20 more for you" are two steps, and a step that arrives twice counts twice. Write down totals. "The west has given the east 20 seats so far" is a number that only the west raises, and it only goes up. Each side can work out from such numbers what it has left.

</details>

<details class="check" markdown="1">
<summary>Solution 1: a counter that can go down</summary>

```python
# Goes below the program from "In code".
class PNCounter:
    def __init__(self, replica: str) -> None:
        self.up, self.down = GCounter(replica), GCounter(replica)

    def add(self, n: int) -> None:
        (self.up if n > 0 else self.down).increment(abs(n))

    def value(self) -> int:
        return self.up.value() - self.down.value()

    def merge(self, other: "PNCounter") -> None:
        self.up.merge(other.up)
        self.down.merge(other.down)


if __name__ == "__main__":
    a, b, c = PNCounter("a"), PNCounter("b"), PNCounter("c")
    a.add(4)
    b.add(3)
    b.add(-2)
    c.add(5)
    for one in (a, b, c, a):  # everything twice, in a funny order
        for other in (c, a, b):
            one.merge(other)
    print(a.value(), b.value(), c.value())
```

```text
10 10 10
```

Why not simply lower your own entry? Because `max` would undo it. Entry 3, then lowered to 2, then a merge with a copy that still says 3: it is 3 again. Everything in this page's merges rests on numbers and sets that only grow. If something has to shrink, let the *evidence* that it shrank grow.

</details>

<details class="check" markdown="1">
<summary>Solution 2: the last writer wins</summary>

```python
from typing import NamedTuple


class Written(NamedTuple):
    time: int
    device: str
    value: str


def later(a: Written, b: Written) -> Written:
    return max(a, b)


if __name__ == "__main__":
    # The phone's clock is 80 ms ahead of the laptop's.
    phone = Written(1_000 + 80, "phone", "Milk 1 l")
    laptop = Written(1_020, "laptop", "Milk 2 l")  # really 20 ms later
    print("both devices show:", later(phone, laptop).value)
    print("the other order:  ", later(laptop, phone).value)
```

```text
both devices show: Milk 1 l
the other order:   Milk 1 l
```

It is a perfect CRDT. Both devices agree, in any order. And the newer change is gone, on both, without a word. A [hybrid clock](/distributed-systems/time/hybrid-clocks/) helps only if one device had *heard* of the other's change before it made its own. Here it had not, so the clocks decide.

</details>

<details class="check" markdown="1">
<summary>Solution 3: two checks, not one</summary>

```python
# Goes below the program from "In code".
import random


class BrokenSet(ORSet):
    def remove(self, item: str) -> None:
        self.adds.pop(item, None)  # nothing remembers the removal


def sync(replicas: list[ORSet]) -> None:
    for _ in range(2):
        for a in replicas:
            for b in replicas:
                a.merge(b)


def test(kind: type[ORSet], seed: int) -> tuple[bool, bool]:
    rng, replicas = random.Random(seed), [kind(name) for name in "abc"]
    for _ in range(15):
        one, other = rng.sample(replicas, 2)
        action = rng.choice(("add", "remove", "merge"))
        if action == "merge":
            one.merge(other)
        else:
            getattr(one, action)(rng.choice(("milk", "eggs")))
    sync(replicas)
    equal = replicas[0].items() == replicas[1].items() == replicas[2].items()
    rng.choice(replicas).remove("milk")  # everybody knows it, and one removes it
    sync(replicas)
    return equal, all("milk" not in r.items() for r in replicas)


if __name__ == "__main__":
    for kind in (ORSet, BrokenSet):
        equal, gone = zip(*(test(kind, seed) for seed in range(2000)))
        print(f"{kind.__name__:9} all equal: {sum(equal)}", end=", ")
        print(f"milk stays removed: {sum(gone)}")
```

```text
ORSet     all equal: 2000, milk stays removed: 2000
BrokenSet all equal: 2000, milk stays removed: 296
```

The broken set passes the first check in every single run. All replicas agree, and they agree on something wrong. "All copies are equal" is what makes a type a CRDT. Whether it does what the user wanted is another question, and it needs a check of its own. (Milk stays removed in the few runs where nobody had added any.)

</details>

<details class="check" markdown="1">
<summary>Solution 4: a late letter</summary>

```python
# Goes below the program from "In code".
import copy

if __name__ == "__main__":
    phone, laptop = ORSet("phone"), ORSet("laptop")
    phone.add("milk")
    letter = copy.deepcopy(phone)  # a sync message that gets stuck on the way
    laptop.merge(phone)
    laptop.remove("milk")
    phone.merge(laptop)
    print("both know of the removal:", phone.items(), laptop.items())

    for device in (phone, laptop):  # "everybody has seen it, so forget the tag"
        device.adds.clear()
        device.removed.clear()
    laptop.merge(letter)
    print("then the old letter arrives:", laptop.items())
```

```text
both know of the removal: [] []
then the old letter arrives: ['milk']
```

Two conditions, then. Every device must have seen the removal, **and** no older message may still be on the way. The first needs a list of all devices, and one phone in a drawer blocks it for months. So real systems choose a time limit: "after 30 days we forget, and a device that has been away for longer must start afresh with a full copy".

</details>

<details class="check" markdown="1">
<summary>Solution 5: shares that can be lent</summary>

```python
class Seats:
    """Every number in here is only ever raised by one device."""

    def __init__(self, device: str, shares: dict[str, int]) -> None:
        self.device, self.shares = device, shares
        self.sold: dict[str, int] = {}
        self.given: dict[tuple[str, str], int] = {}  # (from, to): how many

    def left(self) -> int:
        me, given = self.device, self.given.items()
        came = sum(n for (_, to), n in given if to == me)
        went = sum(n for (giver, _), n in given if giver == me)
        return self.shares[me] + came - went - self.sold.get(me, 0)

    def sell(self, n: int) -> int:
        n = min(n, self.left())
        self.sold[self.device] = self.sold.get(self.device, 0) + n
        return n

    def give(self, to: str, n: int) -> None:
        pair = (self.device, to)
        self.given[pair] = self.given.get(pair, 0) + min(n, self.left())

    def merge(self, other: "Seats") -> None:
        for name in ("sold", "given"):
            mine, theirs = getattr(self, name), getattr(other, name)
            for key, n in theirs.items():
                mine[key] = max(mine.get(key, 0), n)


if __name__ == "__main__":
    shares = {"west": 60, "east": 40}
    west, east = Seats("west", shares), Seats("east", shares)
    print("30 want a seat in the west, and get", west.sell(30))
    print("70 want a seat in the east, and get", east.sell(70))
    west.give("east", 20)
    east.merge(west)  # they meet
    east.merge(west)  # and the message arrives twice
    print("30 are still waiting in the east, and get", east.sell(30))
    west.merge(east)
    print("sold:", sum(west.sold.values()), " left in the west:", west.left())
```

```text
30 want a seat in the west, and get 30
70 want a seat in the east, and get 40
30 are still waiting in the east, and get 20
sold: 90  left in the west: 10
```

In the east, 10 people go home without a seat, although the west has 10 left. That is the price: somebody may be refused while there are seats elsewhere. What can never happen is seat number 101. Notice that all the state only grows, and that each number has one owner. So the merge is `max` again.

</details>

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

Shopping list, an OR-Set and
    tick(item):     ticked gains every tag of item I have seen
    to buy:         items with a tag that is neither removed nor ticked
    merge(other):   the same, and union the ticked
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


class ShoppingList(ORSet):
    """The same trick once more: tick the tags that you have seen."""

    def __init__(self, replica: str) -> None:
        super().__init__(replica)
        self.ticked: set[Tag] = set()

    def tick(self, item: str) -> None:
        self.ticked |= self.adds.get(item, set())

    def to_buy(self) -> list[str]:
        done = self.removed | self.ticked
        return sorted(item for item, tags in self.adds.items() if tags - done)

    def merge(self, other: "ShoppingList") -> None:
        super().merge(other)
        self.ticked |= other.ticked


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

    shop, home = ShoppingList("shop"), ShoppingList("home")
    home.add("milk")
    shop.merge(home)
    shop.tick("milk")  # bought...
    home.add("milk")  # ...while somebody at home needs a second one
    print("shop, before the sync:", shop.to_buy())
    shop.merge(home)
    home.merge(shop)
    print("shop and home, after: ", shop.to_buy(), home.to_buy())
```

</div>
</div>

Output:

```text
counter: 5 5 {'phone': 3, 'laptop': 2}
set on phone:  ['eggs', 'milk']
set on laptop: ['eggs', 'milk']
shop, before the sync: []
shop and home, after:  ['milk'] ['milk']
```

## At work: send totals, not steps

You do not need a library to use the idea of this page. Here is the most useful piece of it, in an ordinary database.

Ten web servers count how often an article was read. Every few seconds each server tells the database. The obvious message is a step: "12 more". But messages get lost, arrive twice when somebody repeats them after a timeout, and overtake each other. A step that arrives twice counts twice.

So let each server keep its own total since it was started, and send *that*: "I am at 371". The table has one row for each server, and the larger number wins.

```python
import random
import sqlite3


def receive(db: sqlite3.Connection, server: str, step: int, total: int) -> None:
    db.execute("UPDATE steps SET n = n + ?", (step,))
    db.execute(
        "INSERT INTO totals VALUES (?, ?)"
        " ON CONFLICT (server) DO UPDATE SET n = max(n, excluded.n)",
        (server, total),
    )


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE steps (n INTEGER)")
    db.execute("INSERT INTO steps VALUES (0)")
    db.execute("CREATE TABLE totals (server TEXT PRIMARY KEY, n INTEGER)")
    rng, reports, truth = random.Random(1), [], 0
    for server in ("web1", "web2", "web3"):
        total = 0
        for _ in range(100):
            step = rng.randint(1, 20)
            total += step
            reports.append((server, step, total))
        truth += total
    network = [r for r in reports if rng.random() > 0.1]  # one in ten is lost
    network += rng.sample(reports, 40)  # some arrive twice
    rng.shuffle(network)  # and nobody keeps the order
    network += [reports[99], reports[199], reports[299]]  # sent until answered
    for report in network:
        receive(db, *report)
    print("really read:   ", truth)
    print("adding steps:  ", db.execute("SELECT n FROM steps").fetchone()[0])
    print("largest totals:", db.execute("SELECT sum(n) FROM totals").fetchone()[0])
```

```text
really read:    3219
adding steps:   3356
largest totals: 3219
```

As long as the *last* report of each server arrives at some time, the sum is exact. All the others may be lost, doubled or late. That is a G-Counter, and the merge is the word `max` in one line of SQL. Read the line once more: insert the row. If there is one for this server already, keep the larger of the two, where `excluded.n` is the number that we have just tried to insert. (In PostgreSQL, write `greatest(totals.n, excluded.n)`, because `max` means something else there.) (If a server is restarted, it begins at 0 again. So give it a new name on every start, for example `web1-2026-12-24T08:00`.)

The same thinking helps with everything that has to be synchronized with a phone. Never delete a row that others may still have. Set a column `deleted_at`, so that the removal can travel as well. That column is a tombstone.

For whole documents and texts, take a library. Yjs and Automerge have done the hard parts, and years of work are in them.

## Pitfalls at work

The steps above build types that merge by themselves, and every merge on this page gives all devices the same result. This section is about results on which all devices agree and which are wrong all the same. Each heading is a question that somebody with experience asks of data that merges. Ask it of your own first. Then read what it finds.

### Is every replica's name used by one writer only, for ever?

**It shows itself like this.** A user gets a new tablet and sets it up from the backup of their phone. Since then, the monthly count of the two devices is the same on both, and it is too low. Another user installs the app again and adds "milk" to a list. It never appears.

Every type on this page leans on names. A counter keeps one number for each replica, and a tag is a replica's name with a number. Both are right only as long as a name belongs to one writer, whose own number never goes back.

```python
# Goes below the program from "In code".
def copied_device() -> None:
    phone = GCounter("phone")
    phone.increment(40)  # 40 glasses of water so far this month
    tablet = GCounter("phone")  # set up from the phone's backup, name and all
    tablet.counts = dict(phone.counts)
    phone.increment(3)
    tablet.increment(2)
    phone.merge(tablet)
    tablet.merge(phone)
    print("a copied device:", phone.value(), "on both. 45 were counted")


def installed_again(new_name: bool) -> None:
    server, phone = ORSet("server"), ORSet("phone")
    phone.add("milk")  # its tag is (phone, 1)
    phone.remove("milk")  # bought
    server.merge(phone)
    # The app is installed again.
    phone = ORSet("phone-2" if new_name else "phone")
    phone.merge(server)
    phone.add("milk")  # needed again, weeks later
    print(f"installed again as {phone.replica}: the list shows", phone.items())


if __name__ == "__main__":
    copied_device()
    installed_again(new_name=False)
    installed_again(new_name=True)
```

```text
a copied device: 43 on both. 45 were counted
installed again as phone: the list shows []
installed again as phone-2: the list shows ['milk']
```

The tablet took over the name "phone" with the backup. Both devices counted under that name, one to 43 and one to 42, and `max` kept 43. Two glasses are gone, and both devices agree on it. In the second run, the app began its tags at 1 again. The tag `(phone, 1)` was on the list of removed tags from weeks ago, so the new milk was removed before anybody saw it.

**What to do.** A replica's name is made new, at random, at every installation and after every restore. It must not come from the account, from the device's model or from a backup. The price is one more entry in every counter for each name that ever existed, and that is why Limits says that metadata grows. A device that is restored keeps what it *knows* and gets a new name for what it *does* from now on.

**The question:** "can two writers ever use this name, or one writer use it twice from the start?"

### Which fields only make sense together?

**It shows itself like this.** A meeting is booked for 14:00 in room B. Another team sits there. Nobody chose this: Ann changed the room, and Ben changed the hour.

Step 9 says to go through the data field by field and to choose a type for each. That is right, and it has an edge. Each field gets a merge that is sound by itself. The *pair* was checked by nobody.

```python
# This one stands alone.
def merge_by_field(a: dict, b: dict) -> dict:
    """Each field is a register of its own: (time, device, value)."""
    return {name: max(a[name], b[name]) for name in a}


def merge_as_one(a: dict, b: dict) -> dict:
    """The whole meeting is one register. The later change takes it all."""
    return max(a, b, key=lambda meeting: max(meeting.values()))


if __name__ == "__main__":
    taken = {(14, "room B")}  # another team meets there
    meeting = {"hour": (1, "ann", 10), "room": (1, "ann", "room A")}
    ann = {**meeting, "room": (2, "ann", "room B")}  # A is too small
    ben = {**meeting, "hour": (3, "ben", 14)}  # he can't come at 10
    for merge in (merge_by_field, merge_as_one):
        merged = merge(ann, ben)
        hour, room = merged["hour"][2], merged["room"][2]
        free = "free" if (hour, room) not in taken else "TAKEN"
        print(f"{merge.__name__:15} {hour}:00 in {room}, which is {free}")
```

```text
merge_by_field  14:00 in room B, which is TAKEN
merge_as_one    14:00 in room A, which is free
```

Ann looked: room B is free at 10. Ben looked: room A is free at 14. Each change was fine when it was made. Merged by field, the meeting has Ben's hour and Ann's room, a pair that neither of them ever saw. This is a rule about the whole, as in Step 8, hidden inside one record.

Merged as one value, Ben's later change takes the whole meeting, and it is a state that a person chose. Ann's room is lost. She has to be told, because she saw "saved".

**What to do.** Before you choose types, draw a line around the fields that are checked together: hour and room, amount and currency, street and town. Each such group is *one* register. Fields outside it may merge by themselves. And where a group throws a change away, keep the loser and show it: "Ben moved this meeting while you were changing the room."

**The question:** "is there a pair of values here that each person would refuse, although each field alone is fine?"

### What tag does data get that was there before?

**It shows itself like this.** The new sync goes live. In the first week, users report that entries which they deleted come back, and only old entries do.

A tag is made when an entry is added. The entries of last year were added before tags existed. On the day of the change, every device gives its old entries tags. If each device makes its own, the same old entry gets a different tag on each of them.

```python
# Goes below the program from "In code".
def old_list(same_tag: bool) -> list[str]:
    """Both devices hold "milk" from the days before the new app."""
    phone, laptop = ORSet("phone"), ORSet("laptop")
    for device in (phone, laptop):
        if same_tag:
            device.adds["milk"] = {("old list", 1)}  # named after the entry
        else:
            device.add("milk")  # each device makes a tag of its own
    phone.remove("milk")  # bought, before the first sync
    phone.merge(laptop)
    laptop.merge(phone)
    return phone.items()


if __name__ == "__main__":
    print("each device tags the old entries itself:", old_list(same_tag=False))
    print("the tag comes from the old entry:       ", old_list(same_tag=True))
```

```text
each device tags the old entries itself: ['milk']
the tag comes from the old entry:        []
```

The phone removed the only tag that it knew. The laptop's tag for the same milk was another one, and it survived. On the page about [carrying it through](/distributed-systems/foundations/carrying-it-through/), this was the question "what is here already?".

**What to do.** Derive the tag of an old entry from the entry itself, in the same way on every device: its old id, or a hash of its text and date. Then all devices give the same entry the same tag without talking to each other. Test it with two devices that both hold the old data and sync for the first time.

**The question:** "on the first day, do two devices that hold the same old thing call it by the same name?"

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A team keeps "likes" in a counter of this page, with one entry for each web server. The servers run in containers that are called web-1 to web-8 and are replaced at every release. After each release, the number of likes on popular posts stands still for a while and then goes on.</summary>

*Is every name used by one writer only?* web-3 after the release is a new writer with the old name, and its own number begins at 0. The merge keeps the larger number, which is the old one, so every like that the new web-3 counts is thrown away until it has passed the old value. [At work](#at-work-send-totals-not-steps) says it for exactly this case: give a server a new name on every start. The old names stay in the counter as numbers that no longer move.

</details>

<details class="check" markdown="1">
<summary>A team has two administrators and a set of this page that holds them. One evening, each of the two removes the other, at the same minute, on a phone without a connection. In the morning the team has no administrator, and nobody can add one.</summary>

Both removals were valid when they were made, and the set merged them as it should. "At least one administrator" is a rule about the whole, and [Step 8](#step-8-a-rule-about-the-whole) says that no merge can keep such a rule. A removal of an administrator needs somebody who knows the whole: it goes through the server, and a phone without a connection can't do it. Or change the question, as Step 8 does: the founder of the team can't be removed at all.

</details>

<details class="check" markdown="1">
<summary>An invoice has the fields "amount" and "currency", each merged with "the later one wins". After a busy day, one invoice says 110 USD. One clerk had corrected 100 EUR to 110 EUR. Another one had changed the same invoice to 108 USD.</summary>

*Which fields only make sense together?* The first clerk's amount was the later one, and the second clerk's currency was the only change to that field. So the merge took 110 from one and USD from the other, a pair that no person ever saw. An amount without its currency means nothing. The two are one value and need one register. And for money, a silent merge is the wrong tool anyway: keep both versions, and let a person choose.

</details>

## Where it shows up

- **Automerge** and **Yjs** are the widely used CRDT libraries for documents and text. Many collaborative editors are built on one of them.
- **Redis Enterprise** uses CRDTs for active-active replication between regions.
- **Riak** offers counters, sets and maps as built-in CRDT types.
- **Figma** uses CRDT-inspired techniques with a central server deciding order, a common hybrid.
- **Sync engines.** By 2026 a group of products sync a local database with a server in the background, some using CRDTs and others a server-decided order. The local-first idea has outgrown any single technique.

## The papers

{% include paper.html id="shapiro-2011" %}

{% include paper.html id="kleppmann-2019" %}

## Limits

- **Automatic does not mean correct.** A CRDT guarantees that replicas converge. It does not guarantee that the merged result is what the users meant.
- **Some rules cannot be merged.** "The balance never goes below zero" or "at most one person holds this seat" needs replicas to coordinate. No merge can enforce it. Shares can, at the price of saying no too early. This is the CALM principle from the [CAP page](/distributed-systems/replication/cap-and-pacelc/) seen from the other side.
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

<details class="check">
<summary>Three devices hold PN-Counters. The increment maps are {a: 4, b: 1}, {a: 2, b: 3} and {c: 5}. One decrement map is {b: 2} and the others are empty. What value do all three show after full sync?</summary>
<p>Take the entry-wise maximum of the increment maps: {a: 4, b: 3, c: 5}, which sums to 12. The decrement maps merge to {b: 2}, which sums to 2. The value is 12 − 2 = 10, and it is the same in whatever order, and however often, the devices sync.</p>
</details>

<details class="check">
<summary>Why is "merge by adding the two counts" wrong even though addition is commutative and associative?</summary>
<p>It is not idempotent. Networks deliver the same state more than once, and a replica cannot always know whether it has already merged something. Adding would count the same increments again on every repeat. Entry-wise maximum gives the same result however many times it is applied.</p>
</details>
