---
title: Choosing a Data Structure
description: How to get from a problem to a structure. Write down the questions, multiply how often each is asked by the number of items, and take the simplest thing that is fast enough. With one example that changes its requirements five times, measurements that show when a plain list wins, exercises that answer back, and a table to look things up in.
kind: guide
level: Intermediate
time: 45 min
prereqs:
  - /data-structures/foundations/cost/
  - /data-structures/hashing/hash-table/
next:
  - /data-structures/field-test/
---

<p class="drill-score"></p>

## Why it matters

You have seen some twenty structures by now, and each of them is the best at something. In real work, nobody tells you which page to open. The task says "show the ten best players" or "do not send the same mail twice", and not "use a heap".

Choosing badly rarely gives wrong results. It gives a program that is fine with test data and stops working in front of customers. Or the opposite: 300 lines of clever tree, where a list of 40 names would have done. **Both mistakes come from the same place: starting with the structure instead of with the questions.**

## The mental model

A data structure is **a set of questions it answers quickly**, paid for with memory and with work on every change. So choosing goes in this order.

### Step 1: Write down the questions

Not the data. The *questions*, in plain words, and every change as well:

```text
Is this address already on the list?          1,000 times per second
Add an address.                               10 times per second
Remove an address.                            a few times per day
Show all addresses, sorted.                   once per month
```

Two things are already clear. The first question decides everything. And the last one may be slow. Sort once a month, and do not keep anything sorted for it.

### Step 2: Ask how many

This is the question that people leave out. Here is a measurement. How long does it take to find out whether a number is in a collection? On the left, looking through a plain list. On the right, a hash set. Times are in billionths of a second.

| Items | Python: list / set | Go: slice / map | Rust: `Vec` / `HashSet` |
| --- | --- | --- | --- |
| 4 | 77 / 63 | 3 / 5 | 2 / 9 |
| 16 | 125 / 65 | 6 / 8 | 3 / 10 |
| 64 | 327 / 71 | 20 / 7 | 10 / 10 |
| 256 | 1,059 / 67 | 83 / 7 | 38 / 10 |
| 1,024 | 4,136 / 69 | 280 / 8 | 163 / 10 |

(Measured once on one computer, with half of the numbers in the collection and half not. Yours will show other values, but the same picture.)

In Rust, the plain list is as good as the hash set **up to about 64 items**, and in Go up to about 20. In Python the set always wins, because Python's own steps cost so much more than the lookup. With a thousand items, the list has lost everywhere, and clearly.

So: below a few dozen, take what is easiest to read. Above a thousand, one lookup in the list is clearly slower. Whether that *matters* is the next question.

### Step 3: Multiply

Steps 1 and 2 gave you two numbers for each question: how often it is asked, and how many items there are. Multiply them. That is the work of the plainest way, which looks at everything each time:

> items × questions per second = steps per second

Now compare it with what a computer can do. Python manages perhaps 10 million simple steps per second, and Rust and Go ten times as many or more. ([Counting the Cost](/data-structures/foundations/cost/) has the measurements.)

| Task | Items | Questions | Steps per second | |
| --- | --- | --- | --- | --- |
| Name of a product category | 200 | 50 per second | 10,000 | Nothing to do. A plain list. |
| Nearest of all taxis | 5,000 | 10 per second | 50,000 | Nothing to do. Measure all of them. |
| Is this address blocked? | 1 million | 1,000 per second | 1 billion | The plain way is hopeless. A hash table. |
| Yearly total for each customer | 100,000 | Once a month | Next to none | Nothing to do, however slow it is. |

**Five thousand sounds like a lot, and a million sounds like a lot more. Neither says anything without the second number.** As long as the product stays below a million, take what is easiest to read. When it gets close to what your language can do, the plain way loses, and you need a structure that does not look at everything.

One more thing to check: who is waiting? If a person sits in front of the screen, a single question should not take longer than about a tenth of a second, even if it is asked only once per hour.

### Step 4: Start with the array, and let it lose

Take the simplest structure and look for the question that it answers badly. Only then move on, and only as far as you have to:

1. **A list in order of arrival.** Good for: going through everything, adding at the end, looking up by position.
2. "I have to find things by a name or number." → **Hash table.**
3. "I need them in order, or the nearest, or all from here to there." → **Sorted array** if it hardly changes, or a **balanced tree** if it does.
4. "I only ever need the smallest." → **Heap.**
5. "The oldest first", or "the newest first". → **Queue** or **stack.**
6. "Everything that begins with …" → **Trie**, or a sorted array.
7. "What is connected to what?" → **Graph.** And if only "are they connected?" → **Union-find.**
8. "It does not fit into memory", or "it must survive a power cut". → **A database.** Inside, it is a B-tree or an LSM tree.

For most programs, the first three lines are enough. That is no reason to be ashamed. **A hash table and a sorted list, used well, solve the greater part of everyday problems.**

### Step 5: If one is not enough, take two

No structure is good at everything. But two of them can hold the same items, each for the questions it is good at. You have seen this before: the [LRU cache](/data-structures/hashing/lru-cache/) is a hash table and a linked list together.

The price is that **every change has to be made in both**, and that they can disagree if you forget one. So put both behind one class, and let nobody touch the parts.

## One example, five requirements

A doctor's practice wants a waiting list on a screen. Watch how each new wish changes the structure.

**"Who came first is next."** Add at one end, take at the other. That is a [queue](/data-structures/lists/linked-list/circular-ring-buffer/). In Python it is `deque`, in Rust `VecDeque`, and in Go a slice.

**"People sometimes leave without telling anyone. Then the receptionist takes them off."** Now somebody has to be removed from the middle. In a queue, that means looking for them. With 30 people in the room that takes a microsecond, so **nothing changes**. Look, take them out, done.

**"We will use it for the whole hospital, with 50,000 numbers per day."** That sounds like the moment for something clever. Multiply first. 50,000 per day is one every two seconds. Even if all 50,000 were waiting at the same time, looking for one of them in a plain queue takes less than half a millisecond in Python. Half a millisecond of work every two seconds is nothing. So **nothing changes**, again.

**"Emergencies go first."** Now something does. The order is no longer the order of arrival, so the queue becomes a [heap](/data-structures/trees/heaps/). And a heap gives you the first one and nothing else. You cannot take somebody out of its middle, because nobody knows where they are, and the libraries have no function for it.

The trick is to *not* take them out. Keep a second structure, a hash table of everyone who is **really** waiting. Whoever leaves is only removed there. When their entry comes to the top of the heap, it is no longer in the table, and is thrown away. This is called **lazy deletion**, and you will need it again and again.

One more detail. What is the key of the hash table? Not the name. Two people called Ana may be waiting at the same time, and the second would overwrite the first. Everyone gets a ticket with a number, and **the number is the key**.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


class WaitingList:
    def __init__(self) -> None:
        self.waiting: dict[int, str] = {}  # the ticket and the name of everyone who is here
        self.order: list[tuple[bool, int]] = []  # a heap of tickets: urgent first
        self.last = 0

    def arrive(self, name: str, urgent: bool = False) -> int:
        self.last += 1
        self.waiting[self.last] = name
        heapq.heappush(self.order, (not urgent, self.last))  # False comes before True
        return self.last

    def leave(self, ticket: int) -> None:
        self.waiting.pop(ticket, None)  # the entry in the heap stays, and is worth nothing

    def next(self) -> str | None:
        while self.order:
            _, ticket = heapq.heappop(self.order)
            if ticket in self.waiting:  # otherwise this person has left
                return self.waiting.pop(ticket)
        return None


if __name__ == "__main__":
    room = WaitingList()
    ana = room.arrive("ana")
    ben = room.arrive("ben")
    room.arrive("cy")
    room.arrive("ana")  # somebody else with the same name
    room.arrive("eli", urgent=True)
    room.leave(ana)
    room.leave(ben)
    while name := room.next():
        print(name)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap};

#[derive(Default)]
struct WaitingList {
    waiting: HashMap<u32, String>, // the ticket and the name of everyone who is here
    order: BinaryHeap<(bool, Reverse<u32>)>, // tickets: urgent first, then the smallest
    last: u32,
}

impl WaitingList {
    fn arrive(&mut self, name: &str, urgent: bool) -> u32 {
        self.last += 1;
        self.waiting.insert(self.last, name.to_string());
        self.order.push((urgent, Reverse(self.last)));
        self.last
    }

    fn leave(&mut self, ticket: u32) {
        self.waiting.remove(&ticket); // the entry in the heap stays, and is worth nothing
    }

    fn next(&mut self) -> Option<String> {
        while let Some((_, Reverse(ticket))) = self.order.pop() {
            if let Some(name) = self.waiting.remove(&ticket) {
                return Some(name);
            } // otherwise this person has left
        }
        None
    }
}

fn main() {
    let mut room = WaitingList::default();
    let ana = room.arrive("ana", false);
    let ben = room.arrive("ben", false);
    room.arrive("cy", false);
    room.arrive("ana", false); // somebody else with the same name
    room.arrive("eli", true);
    room.leave(ana);
    room.leave(ben);
    while let Some(name) = room.next() {
        println!("{name}");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/heap"
	"fmt"
)

type Entry struct {
	urgent bool
	ticket int
}

// Entries is a heap of tickets: urgent first, then the smallest.
type Entries []Entry

func (e Entries) Len() int { return len(e) }
func (e Entries) Less(i, j int) bool {
	if e[i].urgent != e[j].urgent {
		return e[i].urgent
	}
	return e[i].ticket < e[j].ticket
}
func (e Entries) Swap(i, j int) { e[i], e[j] = e[j], e[i] }
func (e *Entries) Push(x any)   { *e = append(*e, x.(Entry)) }
func (e *Entries) Pop() any {
	last := (*e)[len(*e)-1]
	*e = (*e)[:len(*e)-1]
	return last
}

type WaitingList struct {
	waiting map[int]string // the ticket and the name of everyone who is here
	order   Entries
	last    int
}

func (w *WaitingList) arrive(name string, urgent bool) int {
	w.last++
	w.waiting[w.last] = name
	heap.Push(&w.order, Entry{urgent, w.last})
	return w.last
}

// leave: the entry in the heap stays, and is worth nothing.
func (w *WaitingList) leave(ticket int) { delete(w.waiting, ticket) }

func (w *WaitingList) next() (string, bool) {
	for w.order.Len() > 0 {
		ticket := heap.Pop(&w.order).(Entry).ticket
		if name, here := w.waiting[ticket]; here { // otherwise this person has left
			delete(w.waiting, ticket)
			return name, true
		}
	}
	return "", false
}

func main() {
	room := &WaitingList{waiting: map[int]string{}}
	ana := room.arrive("ana", false)
	ben := room.arrive("ben", false)
	room.arrive("cy", false)
	room.arrive("ana", false) // somebody else with the same name
	room.arrive("eli", true)
	room.leave(ana)
	room.leave(ben)
	for name, ok := room.next(); ok; name, ok = room.next() {
		fmt.Println(name)
	}
}
```

</div>
</div>

```text
eli
cy
ana
```

Eli is an emergency and goes first. Ben left, and so did the first Ana. Their entries were still in the heap, and were thrown away when they came up. The second Ana kept her place. With names as keys, one of the two would have disappeared.

**"I want to see how many people are before me."** That is a new question, and neither structure can answer it. A heap does not know what is before what. So multiply again:

- **One screen per hospital** asks every second. Count everyone with a smaller ticket: 50,000 steps per second. Done, with a plain loop.
- **Everybody sees it on their own phone**, and each phone asks every ten seconds. That is 5,000 questions per second, and 250 million steps. Too much. Now you need a structure that counts without looking at everyone: a [Fenwick tree](/data-structures/trees/fenwick-tree/) over the ticket numbers, with a 1 for everyone who is waiting. Emergencies get their own.

Five requirements, and only two of them needed a new structure, or three if everyone has a phone. **The structure follows from the questions, from how often they are asked, and from the number of items. It never follows from the topic.** There is no "structure for waiting lists".

## Practise choosing

Eight tasks with numbers. **Decide before you read the four answers**: which question is asked, how often, and among how many? Multiply, and only then choose. In some of them, the plainest thing is right, and every wrong answer tells you what is wrong with it.

### The sign at the bus stop

{% include drill.html id="ds-bus" %}

### Logging in

{% include drill.html id="ds-login" %}

### The alarm for a share

{% include drill.html id="ds-alarm" %}

### Stolen cars

{% include drill.html id="ds-plates" %}

### The last million

{% include drill.html id="ds-sensor" %}

### Drones

{% include drill.html id="ds-drones" %}

### Water pipes

{% include drill.html id="ds-pipes" %}

### Place names

{% include drill.html id="ds-places" %}

Were they easy? Then go on to the [field test](/data-structures/field-test/), where nobody gives you four answers.

## Look it up

What do you need to be fast? `n` is the number of items.

| Question | Structure | Cost | Give up |
| --- | --- | --- | --- |
| The item at position `i` | [Dynamic array](/data-structures/foundations/dynamic-array/) | `O(1)` | Quick inserting at the front |
| Is `x` in it? What belongs to `x`? | [Hash table](/data-structures/hashing/hash-table/) | `O(1)` | Order |
| The next larger one, or all from `a` to `b` | Sorted array, or a [balanced tree](/data-structures/trees/red-black-tree/) | `O(log n)` | Some speed for `x` itself |
| Who is number `k`? Which place is `x` in? | [Balanced tree](/data-structures/trees/avl-tree/) with sizes, or a [Fenwick tree](/data-structures/trees/fenwick-tree/) if the keys are small whole numbers | `O(log n)` | Simple code. Without changes, a sorted array does it. |
| The smallest | [Heap](/data-structures/trees/heaps/) | `O(1)`, taking it out `O(log n)` | Finding anything else |
| Newest first | [Stack](/data-structures/lists/stack/) | `O(1)` | Everything else |
| Oldest first | [Queue](/data-structures/lists/linked-list/circular-ring-buffer/) | `O(1)` | Everything else |
| Taking out of the middle, with a hand on the item | [Doubly linked list](/data-structures/lists/linked-list/doubly/) | `O(1)` | Positions, and memory |
| What was used longest ago? | [LRU cache](/data-structures/hashing/lru-cache/) | `O(1)` | Memory for two structures |
| All that begin with "pre" | [Trie](/data-structures/trees/trie/) | Length of the word | Memory |
| Is it in it? With very little memory | [Bloom filter](/data-structures/hashing/bloom-filter/) | `O(1)` | Certainty |
| Many yes/no values, compared in bulk | [Bitset](/data-structures/hashing/bitset/) | `n / 64` | Only small whole numbers |
| Sum from `a` to `b`, with changes | [Fenwick tree](/data-structures/trees/fenwick-tree/) | `O(log n)` | Only sums and the like |
| Largest from `a` to `b`, with changes | [Segment tree](/data-structures/trees/segment-tree/) | `O(log n)` | Simple code |
| Sum from `a` to `b`, no changes | [Prefix sums](/algorithms/lists/prefix-sums/) | `O(1)` | Changing anything |
| The nearest point on a map | [k-d tree](/data-structures/trees/k-d-tree/), or a grid | About `O(log n)` | Quick changes |
| Are `a` and `b` in one group? | [Union-find](/data-structures/misc/union-find/) | About 1 step | Separating again |
| Who is connected to `a`? | [Graph](/data-structures/graphs/) | Number of neighbours | |
| Sorted, on a disk, mostly reading | [B-tree](/data-structures/storage/b-tree/) | 3 to 4 blocks | Speed of writing |
| Sorted, on a disk, mostly writing | [LSM tree](/data-structures/storage/lsm-tree/) | Writing in passing | Speed of reading |

And which of these does your language bring along?

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Array | `list` | `Vec` | slice |
| Hash table | `dict`, `set` | `HashMap`, `HashSet` | `map` |
| Queue | `collections.deque` | `VecDeque` | slice, or a channel between goroutines |
| Heap | `heapq` | `BinaryHeap` (largest first) | `container/heap` |
| Sorted, with changes | None. `bisect` on a list goes far | `BTreeMap`, `BTreeSet` | None. `slices.BinarySearch` on a slice |
| Linked list | None (hidden in `OrderedDict`) | `LinkedList` | `container/list` |

## Mistakes that bite

- **Choosing by name.** "A *phone book*, so a dictionary." If the question is "who lives in this street?", the dictionary is no help.
- **Forgetting the changes.** A sorted array answers wonderfully. But if you sort it again after every new item, you have the slowest program of all.
- **Optimising the rare question.** The monthly report may take a second.
- **Choosing by size alone.** "50,000 items, so a tree." Multiply first. With one question per second, a loop is enough.
- **A name as a key.** Names repeat. Give things a number.
- **Two structures, changed in only one of them.** The most common bug with pairs. One class, one place that changes both, and a test that compares them after random operations.
- **Believing in `O(1)` without looking at the memory.** A hash table with ten million entries needs perhaps a gigabyte in Python. A sorted array of numbers needs 80 megabytes.
- **Building it yourself.** You have built all of these by hand in order to understand them. In your work, take the one from the library, and be glad that someone else has found the bugs.
- **Never questioning it again.** The practice became a hospital, and nobody told the program.

## Check yourself

For each case, name the questions first, and then the structure.

<details class="check">
<summary>A game has a million players. After each match, a player's points change. Every player sees the top ten, and their own rank.</summary>
<p>Points by player: a hash table. The top ten: a sorted structure. A small list of ten that is updated would do only if points never fall. If one of the ten loses points, number eleven has to move up, and the small list does not know who that is. "My rank" means "how many have more than I do", which is a Fenwick tree over the points. In practice, many games use Redis, whose sorted set is a hash table and a skip list together.</p>
</details>

<details class="check">
<summary>A program reads a 50 GB log file and is to print the 100 slowest requests.</summary>
<p>A heap with 100 entries, with the fastest of them on top. Each new line is compared with that one. No sorting, and next to no memory.</p>
</details>

<details class="check">
<summary>A text editor should undo steps, and also redo them.</summary>
<p>Two stacks. Undo moves a step from one to the other. A new change empties the second.</p>
</details>

<details class="check">
<summary>An online shop has 200 product categories, and looks up the name for a number on each page.</summary>
<p>Whatever you like. A map reads best. With 200 entries, it is not worth thinking about, and the time is better spent on the database query.</p>
</details>

<details class="check">
<summary>Meetings are entered into a calendar, one after the other, and each one has to be checked against those already there. Two must not overlap.</summary>
<p>Sorted by start. A new meeting can only collide with the one before it and the one after it. In Rust a <code>BTreeMap</code>, in Python and Go a sorted list. A calendar with a few thousand entries will never notice that inserting moves some of them.</p>
</details>

<details class="check">
<summary>A web crawler has seen 5 billion addresses and must not visit any of them twice. The computer has 32 GB of memory.</summary>
<p>A hash set would need several hundred gigabytes. A Bloom filter with 10 bits for each takes about 6 GB, and wrongly skips about one new address in a hundred. If that is not acceptable, ask a database on disk whenever the filter says "perhaps".</p>
</details>
