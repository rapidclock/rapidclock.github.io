---
title: Queue and Ring Buffer
description: First in, first out, without moving anything. Bend an array into a ring, learn to tell full from empty, decide what happens when it fills up, and get a double-ended queue for free.
level: Beginner
time: 30 min
prereqs:
  - /data-structures/foundations/dynamic-array/
next:
  - /data-structures/lists/stack/
  - /algorithms/lists/sliding-window/
  - /algorithms/graph/traversals-bfs-dfs/
---

## The problem

Orders arrive at a kitchen and are cooked in the order they came. New ones join at the back and the cook takes from the front. That is a **queue**: first in, first out.

A [dynamic array](/data-structures/foundations/dynamic-array/) does the back perfectly. The front is another story. When the first order leaves, every other order shuffles forward one place. Here is the time to empty a queue in Python, first with a plain list and then with the structure from this page:

| Orders | `a.pop(0)` | `d.popleft()` |
| --- | --- | --- |
| 50,000 | 241 ms | 2.6 ms |
| 100,000 | 882 ms | 4.8 ms |
| 200,000 | 3,679 ms | 10.4 ms |

A [linked list](/data-structures/lists/linked-list/singly/) avoids the shuffling, but it asks for a new piece of memory for each order, and it scatters them. A sound card or a network driver cannot afford that thousands of times a second.

So: **can a queue live in one fixed block of memory, and never move anything?**

## Building the idea

We use a block with 4 slots and letters for orders.

### Step 1: Move the front, not the items

In a real queue of people, everyone steps forward. In a restaurant with a number display, nobody moves. The display just goes from "now serving 41" to "now serving 42".

Do that. Keep an index, `head`, that says where the front is. Taking an item means reading the slot at `head` and adding one to `head`.

```text
[ a  b  c  . ]     head = 0, 3 items
[ .  b  c  . ]     took a:  head = 1
[ .  .  c  . ]     took b:  head = 2
```

Nothing moved. But look at the left side. Those slots are free, and we are heading to the right, away from them. After four items in total we fall off the end of the block, even though it is nearly empty.

### Step 2: Bend the block into a ring

A clock does not run out of hours. After 12 comes 1. So after the last slot, continue at slot 0, which is free by now:

```text
[ .  .  c  d ]     push d at slot 3
[ e  .  c  d ]     push e: slot 4 does not exist, so slot 0
[ e  f  c  d ]     push f at slot 1
```

Read from `head = 2`: c, d, then round the corner, e, f. The order is right, although the block looks scrambled. The arithmetic is the remainder after division, the same one that turns 14:00 into 2 o'clock:

> The item `i` places behind the front is in slot `(head + i) % capacity`.

That one line is the ring buffer. The "ring" exists only in the arithmetic. In memory it is still a plain block.

### Step 3: Tell full from empty

It is tempting to keep two indexes, `head` for the next item to read and `tail` for the next slot to write. Now look at the last picture: the next slot to write is slot 2, and that is also `head`. And when the queue is empty, the next slot to write is again `head`. **Full and empty look the same.**

The simplest cure is to store `head` and a **count**. The next free slot is `head + count`, wrapped. Empty is `count == 0` and full is `count == capacity`. You will also meet two others: keep one slot always unused, or let both indexes grow for ever and wrap them only when touching the block.

### Step 4: Decide what "full" means

With a fixed block, sooner or later somebody pushes onto a full queue. There is no right answer in general, and there are four honest ones:

| When full | Good for | Example |
| --- | --- | --- |
| **Refuse** | Work that must not be lost, where the sender can cope | A web server answers "503, try later". |
| **Wait** | Work that must not be lost, where the sender can pause | A Go channel, a pipe between two programs. |
| **Overwrite the oldest** | Data where only recent matters | The last 1,000 log lines, the last second of sound. |
| **Grow** | When you truly cannot say how many | A general-purpose queue in a library. |

The first two push the problem back to the one who is producing too fast. This is called **backpressure**, and it is a feature. A queue that always grows hides the problem until the memory runs out.

### Step 5: Growing means unrolling

You might think growing is simple: get a block with 8 slots and copy the first 4 across. Try it on `[e f c d]` with `head = 2`:

```text
[ e  f  c  d  .  .  .  . ]     head = 2:  reads c, d, nothing, nothing
```

The order is broken. The corner used to be after slot 3, and now it is after slot 7. So copy **in queue order**, starting from `head`, and start again with `head = 0`:

```text
[ c  d  e  f  .  .  .  . ]     head = 0
```

As with a dynamic array, doubling the block each time keeps the cost per push constant on average.

### Step 6: The other two ends come free

Nothing on this ring says that you must push at the back and pop at the front. To push at the front, move `head` one step *back*, wrapping from 0 to the last slot, and write there. To pop at the back, reduce `count` and take what was in that slot.

Now both ends can do both things. That is a **double-ended queue**, or **deque** (say "deck"). It costs nothing extra, so it is what most libraries give you.

## What people get wrong

- **"`list.pop(0)` is fine, I've always used it."** For 100 items it is. The time grows with the square of the size, so it is fine right up to the day it is not.
- **"`q = q[1:]` in Go is a proper queue."** It never moves items, and it never reuses the space in front either. The slice creeps along its block, and `append` keeps moving it to new ones. Items you have popped also stay in memory until that happens.
- **"The item at the front is at index 0."** Only right after growing. Use `(head + i) % capacity`.
- **"A bigger queue fixes an overload."** If work arrives faster than it leaves, every queue fills up. A bigger one only makes everyone wait longer first.
- **"In C-like languages I can write `(head - 1) % capacity`."** In Go, Java, C and Rust, −1 % 4 is −1, not 3 (and in Rust an unsigned index cannot even go below zero). Add `capacity − 1` instead. Python's `%` gives 3.

## Try it yourself

The ring is how to think about it, and the row beside it is what is in memory.

{% include viz.html type="ring-buffer" %}

1. Press **Pop** three times. Watch `read` move while the items stay where they are.
2. Press **Push 3 more** twice. Find the moment `write` goes round the corner in the flat row.
3. Keep pushing until it is full, with **When full** set to "Reject new items". Where do `read` and `write` point? This is the riddle of Step 3.
4. Change it to "Overwrite oldest" and push once more. Both markers move, because the oldest item is lost.

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Push or pop, at either end | `O(1)` | One slot and one index. Pushing is amortised `O(1)` if the ring grows. |
| Look at the item `i` places from the front | `O(1)` | One addition and one remainder. |
| Insert or remove in the middle | `O(n)` | It is still an array, so items must shift. |
| Search | `O(n)` | |
| Memory | `capacity` slots | One block, no pointers. |

If the capacity is a power of two, the remainder can be a bitwise "and", since `x % 8` equals `x & 7`. Why? In decimal, `x % 1000` only keeps the last three digits. In [binary](/data-structures/foundations/binary-numbers/) it is the same with powers of two: `x % 8` keeps the last three binary digits, and so does `& 7`, because 7 is `111`. That is quicker than a division, so most fast implementations round the capacity up to a power of two.

## Build it by hand

You will write a deque that grows.

### Build 1: Three fields and one formula

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Deque:
    def __init__(self, capacity: int = 4) -> None:
        self.slots: list[str | None] = [None] * capacity
        self.head = 0  # index of the oldest item
        self.count = 0

    def at(self, i: int) -> int:
        """The slot of the item that is `i` places behind the front."""
        return (self.head + i) % len(self.slots)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Deque {
    slots: Vec<Option<char>>,
    head: usize, // index of the oldest item
    count: usize,
}

impl Deque {
    fn new(capacity: usize) -> Self {
        Deque {
            slots: vec![None; capacity],
            head: 0,
            count: 0,
        }
    }

    /// The slot of the item that is `i` places behind the front.
    fn at(&self, i: usize) -> usize {
        (self.head + i) % self.slots.len()
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Deque struct {
	slots []string
	head  int // index of the oldest item
	count int
}

func NewDeque(capacity int) *Deque {
	return &Deque{slots: make([]string, capacity)}
}

// at is the slot of the item that is i places behind the front.
func (d *Deque) at(i int) int {
	return (d.head + i) % len(d.slots)
}
```

</div>
</div>

`at` is Step 2. Every other function calls it, so the remainder appears in one place only.

### Build 2: The queue

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def push_back(self, item: str) -> None:
    if self.count == len(self.slots):
        self.grow()
    self.slots[self.at(self.count)] = item
    self.count += 1

def pop_front(self) -> str | None:
    if self.count == 0:
        return None
    item = self.slots[self.head]
    self.slots[self.head] = None  # do not keep the item alive
    self.head = self.at(1)
    self.count -= 1
    return item
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn push_back(&mut self, item: char) {
    if self.count == self.slots.len() {
        self.grow();
    }
    let slot = self.at(self.count);
    self.slots[slot] = Some(item);
    self.count += 1;
}

fn pop_front(&mut self) -> Option<char> {
    let item = self.slots[self.head].take()?;
    self.head = self.at(1);
    self.count -= 1;
    Some(item)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (d *Deque) PushBack(item string) {
	if d.count == len(d.slots) {
		d.grow()
	}
	d.slots[d.at(d.count)] = item
	d.count++
}

func (d *Deque) PopFront() (item string, ok bool) {
	if d.count == 0 {
		return "", false
	}
	item = d.slots[d.head]
	d.slots[d.head] = "" // do not keep the item alive
	d.head = d.at(1)
	d.count--
	return item, true
}
```

</div>
</div>

Clear the slot when an item leaves. Otherwise the block still refers to it, and in a language with a garbage collector it cannot be freed. In Rust, `take()` does both at once.

### Build 3: Grow

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def grow(self) -> None:
    bigger: list[str | None] = [None] * (2 * len(self.slots))
    for i in range(self.count):
        bigger[i] = self.slots[self.at(i)]  # in queue order, so it unrolls
    self.slots, self.head = bigger, 0
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn grow(&mut self) {
    let mut bigger = vec![None; 2 * self.slots.len()];
    for i in 0..self.count {
        let slot = self.at(i); // in queue order, so it unrolls
        bigger[i] = self.slots[slot].take();
    }
    self.slots = bigger;
    self.head = 0;
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (d *Deque) grow() {
	bigger := make([]string, 2*len(d.slots))
	for i := range d.count {
		bigger[i] = d.slots[d.at(i)] // in queue order, so it unrolls
	}
	d.slots, d.head = bigger, 0
}
```

</div>
</div>

### Build 4: The other two ends

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def push_front(self, item: str) -> None:
    if self.count == len(self.slots):
        self.grow()
    self.head = self.at(-1)  # one step back, round the corner if need be
    self.slots[self.head] = item
    self.count += 1

def pop_back(self) -> str | None:
    if self.count == 0:
        return None
    self.count -= 1
    slot = self.at(self.count)
    item, self.slots[slot] = self.slots[slot], None
    return item

def show(self, label: str) -> None:
    slots = " ".join(s or "." for s in self.slots)
    order = " ".join(self.slots[self.at(i)] or "?" for i in range(self.count))
    print(f"{label:<12} [{slots}]  head {self.head}  queue: {order}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn push_front(&mut self, item: char) {
    if self.count == self.slots.len() {
        self.grow();
    }
    self.head = self.at(self.slots.len() - 1); // one step back, round the corner
    self.slots[self.head] = Some(item);
    self.count += 1;
}

fn pop_back(&mut self) -> Option<char> {
    self.count = self.count.checked_sub(1)?;
    let slot = self.at(self.count);
    self.slots[slot].take()
}

fn show(&self, label: &str) {
    let text = |slot: &Option<char>| slot.unwrap_or('.').to_string();
    let slots: Vec<_> = self.slots.iter().map(text).collect();
    let order: Vec<_> = (0..self.count)
        .map(|i| text(&self.slots[self.at(i)]))
        .collect();
    let (slots, order) = (slots.join(" "), order.join(" "));
    println!("{label:<12} [{slots}]  head {}  queue: {order}", self.head);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (d *Deque) PushFront(item string) {
	if d.count == len(d.slots) {
		d.grow()
	}
	d.head = d.at(len(d.slots) - 1) // one step back, round the corner if need be
	d.slots[d.head] = item
	d.count++
}

func (d *Deque) PopBack() (item string, ok bool) {
	if d.count == 0 {
		return "", false
	}
	d.count--
	slot := d.at(d.count)
	item, d.slots[slot] = d.slots[slot], ""
	return item, true
}

func (d *Deque) Show(label string) {
	slots, order := make([]string, len(d.slots)), []string{}
	for i, s := range d.slots {
		slots[i] = s
		if s == "" {
			slots[i] = "."
		}
	}
	for i := range d.count {
		order = append(order, d.slots[d.at(i)])
	}
	fmt.Printf("%-12s [%s]  head %d  queue: %s\n",
		label, strings.Join(slots, " "), d.head, strings.Join(order, " "))
}
```

</div>
</div>

`show` is only there to look inside. It prints the block as it lies in memory, and next to it the queue that this block means.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
q = Deque()
for item in "abc":
    q.push_back(item)
q.show("push a b c")
q.pop_front()
q.pop_front()
q.show("pop, pop")
for item in "def":
    q.push_back(item)
q.show("push d e f")
q.push_back("g")
q.show("push g")
q.push_front("X")
q.show("push front X")
q.pop_back()
q.show("pop back")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut q = Deque::new(4);
"abc".chars().for_each(|item| q.push_back(item));
q.show("push a b c");
q.pop_front();
q.pop_front();
q.show("pop, pop");
"def".chars().for_each(|item| q.push_back(item));
q.show("push d e f");
q.push_back('g');
q.show("push g");
q.push_front('X');
q.show("push front X");
q.pop_back();
q.show("pop back");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
q := NewDeque(4)
for _, item := range []string{"a", "b", "c"} {
	q.PushBack(item)
}
q.Show("push a b c")
q.PopFront()
q.PopFront()
q.Show("pop, pop")
for _, item := range []string{"d", "e", "f"} {
	q.PushBack(item)
}
q.Show("push d e f")
q.PushBack("g")
q.Show("push g")
q.PushFront("X")
q.Show("push front X")
q.PopBack()
q.Show("pop back")
```

</div>
</div>

The left side shows the raw block and the right side the queue it means:

```text
push a b c   [a b c .]  head 0  queue: a b c
pop, pop     [. . c .]  head 2  queue: c
push d e f   [e f c d]  head 2  queue: c d e f
push g       [c d e f g . . .]  head 0  queue: c d e f g
push front X [c d e f g . . X]  head 7  queue: X c d e f g
pop back     [c d e f . . . X]  head 7  queue: X c d e f
```

Compare the third line with Step 2, and the fourth with Step 5.

**Break it on purpose.**

**Break 1: copy the block as it is.** In `grow`, copy `self.slots[i]` in place of `self.slots[self.at(i)]`, and forget that `head` was not 0.

```text
push d e f   [e f c d]  head 2  queue: c d e f
push g       [e f c d g . . .]  head 0  queue: e f c d g
```

The queue was c, d, e, f, and now e comes out first. Nothing was lost and nothing crashed. The orders are simply cooked in the wrong order, and only if the ring had wrapped before it grew. **A queue that is only ever tested from empty will pass.**

**Break 2: forget to wrap.** Return `self.head + i` from `at`.

```text
IndexError: list assignment index out of range
```

The good kind of bug: it stops the program the first time it matters.

**Break 3: skip the full check.** Delete the two lines at the top of `push_back`.

```text
push d e f   [e f c d]  head 2  queue: c d e f
push g       [e f g d]  head 2  queue: g d e f g
push front X [e X g d]  head 1  queue: X g d e X g
```

The g lands on top of the c, and `count` says 5 in a block of 4. The queue now reads g twice. If you *want* to overwrite, you must move `head` along as well.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Deque:
    def __init__(self, capacity: int = 4) -> None:
        self.slots: list[str | None] = [None] * capacity
        self.head = 0  # index of the oldest item
        self.count = 0

    def at(self, i: int) -> int:
        """The slot of the item that is `i` places behind the front."""
        return (self.head + i) % len(self.slots)

    def push_back(self, item: str) -> None:
        if self.count == len(self.slots):
            self.grow()
        self.slots[self.at(self.count)] = item
        self.count += 1

    def pop_front(self) -> str | None:
        if self.count == 0:
            return None
        item = self.slots[self.head]
        self.slots[self.head] = None  # do not keep the item alive
        self.head = self.at(1)
        self.count -= 1
        return item

    def grow(self) -> None:
        bigger: list[str | None] = [None] * (2 * len(self.slots))
        for i in range(self.count):
            bigger[i] = self.slots[self.at(i)]  # in queue order, so it unrolls
        self.slots, self.head = bigger, 0

    def push_front(self, item: str) -> None:
        if self.count == len(self.slots):
            self.grow()
        self.head = self.at(-1)  # one step back, round the corner if need be
        self.slots[self.head] = item
        self.count += 1

    def pop_back(self) -> str | None:
        if self.count == 0:
            return None
        self.count -= 1
        slot = self.at(self.count)
        item, self.slots[slot] = self.slots[slot], None
        return item

    def show(self, label: str) -> None:
        slots = " ".join(s or "." for s in self.slots)
        order = " ".join(self.slots[self.at(i)] or "?" for i in range(self.count))
        print(f"{label:<12} [{slots}]  head {self.head}  queue: {order}")


if __name__ == "__main__":
    q = Deque()
    for item in "abc":
        q.push_back(item)
    q.show("push a b c")
    q.pop_front()
    q.pop_front()
    q.show("pop, pop")
    for item in "def":
        q.push_back(item)
    q.show("push d e f")
    q.push_back("g")
    q.show("push g")
    q.push_front("X")
    q.show("push front X")
    q.pop_back()
    q.show("pop back")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Deque {
    slots: Vec<Option<char>>,
    head: usize, // index of the oldest item
    count: usize,
}

impl Deque {
    fn new(capacity: usize) -> Self {
        Deque {
            slots: vec![None; capacity],
            head: 0,
            count: 0,
        }
    }

    /// The slot of the item that is `i` places behind the front.
    fn at(&self, i: usize) -> usize {
        (self.head + i) % self.slots.len()
    }

    fn push_back(&mut self, item: char) {
        if self.count == self.slots.len() {
            self.grow();
        }
        let slot = self.at(self.count);
        self.slots[slot] = Some(item);
        self.count += 1;
    }

    fn pop_front(&mut self) -> Option<char> {
        let item = self.slots[self.head].take()?;
        self.head = self.at(1);
        self.count -= 1;
        Some(item)
    }

    fn grow(&mut self) {
        let mut bigger = vec![None; 2 * self.slots.len()];
        for i in 0..self.count {
            let slot = self.at(i); // in queue order, so it unrolls
            bigger[i] = self.slots[slot].take();
        }
        self.slots = bigger;
        self.head = 0;
    }

    fn push_front(&mut self, item: char) {
        if self.count == self.slots.len() {
            self.grow();
        }
        self.head = self.at(self.slots.len() - 1); // one step back, round the corner
        self.slots[self.head] = Some(item);
        self.count += 1;
    }

    fn pop_back(&mut self) -> Option<char> {
        self.count = self.count.checked_sub(1)?;
        let slot = self.at(self.count);
        self.slots[slot].take()
    }

    fn show(&self, label: &str) {
        let text = |slot: &Option<char>| slot.unwrap_or('.').to_string();
        let slots: Vec<_> = self.slots.iter().map(text).collect();
        let order: Vec<_> = (0..self.count)
            .map(|i| text(&self.slots[self.at(i)]))
            .collect();
        let (slots, order) = (slots.join(" "), order.join(" "));
        println!("{label:<12} [{slots}]  head {}  queue: {order}", self.head);
    }
}

fn main() {
    let mut q = Deque::new(4);
    "abc".chars().for_each(|item| q.push_back(item));
    q.show("push a b c");
    q.pop_front();
    q.pop_front();
    q.show("pop, pop");
    "def".chars().for_each(|item| q.push_back(item));
    q.show("push d e f");
    q.push_back('g');
    q.show("push g");
    q.push_front('X');
    q.show("push front X");
    q.pop_back();
    q.show("pop back");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strings"
)

type Deque struct {
	slots []string
	head  int // index of the oldest item
	count int
}

func NewDeque(capacity int) *Deque {
	return &Deque{slots: make([]string, capacity)}
}

// at is the slot of the item that is i places behind the front.
func (d *Deque) at(i int) int {
	return (d.head + i) % len(d.slots)
}

func (d *Deque) PushBack(item string) {
	if d.count == len(d.slots) {
		d.grow()
	}
	d.slots[d.at(d.count)] = item
	d.count++
}

func (d *Deque) PopFront() (item string, ok bool) {
	if d.count == 0 {
		return "", false
	}
	item = d.slots[d.head]
	d.slots[d.head] = "" // do not keep the item alive
	d.head = d.at(1)
	d.count--
	return item, true
}

func (d *Deque) grow() {
	bigger := make([]string, 2*len(d.slots))
	for i := range d.count {
		bigger[i] = d.slots[d.at(i)] // in queue order, so it unrolls
	}
	d.slots, d.head = bigger, 0
}

func (d *Deque) PushFront(item string) {
	if d.count == len(d.slots) {
		d.grow()
	}
	d.head = d.at(len(d.slots) - 1) // one step back, round the corner if need be
	d.slots[d.head] = item
	d.count++
}

func (d *Deque) PopBack() (item string, ok bool) {
	if d.count == 0 {
		return "", false
	}
	d.count--
	slot := d.at(d.count)
	item, d.slots[slot] = d.slots[slot], ""
	return item, true
}

func (d *Deque) Show(label string) {
	slots, order := make([]string, len(d.slots)), []string{}
	for i, s := range d.slots {
		slots[i] = s
		if s == "" {
			slots[i] = "."
		}
	}
	for i := range d.count {
		order = append(order, d.slots[d.at(i)])
	}
	fmt.Printf("%-12s [%s]  head %d  queue: %s\n",
		label, strings.Join(slots, " "), d.head, strings.Join(order, " "))
}

func main() {
	q := NewDeque(4)
	for _, item := range []string{"a", "b", "c"} {
		q.PushBack(item)
	}
	q.Show("push a b c")
	q.PopFront()
	q.PopFront()
	q.Show("pop, pop")
	for _, item := range []string{"d", "e", "f"} {
		q.PushBack(item)
	}
	q.Show("push d e f")
	q.PushBack("g")
	q.Show("push g")
	q.PushFront("X")
	q.Show("push front X")
	q.PopBack()
	q.Show("pop back")
}
```

</div>
</div>

## In your standard library

| | Python `collections.deque` | Rust `VecDeque` | Go |
| --- | --- | --- | --- |
| Inside | A linked list of blocks of 64 | A growing ring, as on this page | No deque in the library |
| Back | `append`, `pop` | `push_back`, `pop_back` | A slice and `append`, or your own ring |
| Front | `appendleft`, `popleft` | `push_front`, `pop_front` | |
| Item `i` | Slow in the middle | `O(1)` | |
| Fixed size | `deque(maxlen=n)` drops from the far end | Check `len()` yourself | A buffered channel: `make(chan T, n)` waits |

Things to know:

- Python's `deque` is not a ring. Reading the middle of a million-item deque took 18 µs, against 0.04 µs at the end. If you need to index, use a list or write a ring.
- Rust's `VecDeque` is one block that may be in two pieces. `as_slices()` gives you both, and `make_contiguous()` straightens it.
- A Go channel is a ring buffer with a lock. It is the right tool *between* goroutines. Inside a single one, a slice with a head index is much faster.
- To pass work between threads, use `queue.Queue` in Python and `std::sync::mpsc` in Rust. They add the waiting.

## Put it to work

### The last lines of an endless log

*Print the last three lines of a file that is too large for memory.*

You cannot know that a line is among the last three until you have read everything after it. So keep three, and let each new line push out the oldest. This is the *overwrite* policy.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


def last_lines(lines, n: int) -> list[str]:
    recent = deque(maxlen=n)  # full means: drop the oldest
    for line in lines:
        recent.append(line)
    return list(recent)


if __name__ == "__main__":
    log = (f"line {i}" for i in range(1, 1_000_001))  # never all in memory
    print(*last_lines(log, 3), sep="\n")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

fn last_lines(lines: impl Iterator<Item = String>, n: usize) -> VecDeque<String> {
    let mut recent = VecDeque::with_capacity(n);
    for line in lines {
        if recent.len() == n {
            recent.pop_front(); // full means: drop the oldest
        }
        recent.push_back(line);
    }
    recent
}

fn main() {
    let log = (1..=1_000_000).map(|i| format!("line {i}")); // never all in memory
    for line in last_lines(log, 3) {
        println!("{line}");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"iter"
)

func lastLines(lines iter.Seq[string], n int) []string {
	ring := make([]string, 0, n)
	oldest := 0
	for line := range lines {
		if len(ring) < n {
			ring = append(ring, line)
			continue
		}
		ring[oldest] = line // full means: overwrite the oldest
		oldest = (oldest + 1) % n
	}
	return append(ring[oldest:len(ring):len(ring)], ring[:oldest]...) // unroll
}

func main() {
	log := func(yield func(string) bool) { // never all in memory
		for i := 1; i <= 1_000_000 && yield(fmt.Sprintf("line %d", i)); i++ {
		}
	}
	for _, line := range lastLines(log, 3) {
		fmt.Println(line)
	}
}
```

</div>
</div>

```text
line 999998
line 999999
line 1000000
```

The Go version is the bare ring: when it is full, the oldest slot is exactly where the newest line goes. An aircraft's flight recorder works on the same principle.

### A rate limiter

*Allow each customer at most 3 requests in any 10 seconds.*

The class below looks after one customer. For many, keep one of them per customer, in a hash map from the name to the limiter.

Remember when the accepted requests happened. When a new one arrives, throw away every time that is 10 seconds old or older, then count what is left. The oldest time is always at the front, so throwing away stops at the first one that is still recent.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


class RateLimiter:
    """At most `most` requests in any stretch of `window` seconds."""

    def __init__(self, most: int, window: int) -> None:
        self.most, self.window = most, window
        self.times: deque[int] = deque()  # accepted requests, oldest first

    def allow(self, now: int) -> bool:
        while self.times and self.times[0] <= now - self.window:
            self.times.popleft()  # too old to count any more
        if len(self.times) == self.most:
            return False
        self.times.append(now)
        return True


if __name__ == "__main__":
    limiter = RateLimiter(most=3, window=10)
    for now in [0, 2, 3, 5, 9, 10, 11, 12]:
        print(f"t={now:<3}", "ok" if limiter.allow(now) else "refused")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

/// At most `most` requests in any stretch of `window` seconds.
struct RateLimiter {
    most: usize,
    window: i64,
    times: VecDeque<i64>, // accepted requests, oldest first
}

impl RateLimiter {
    fn new(most: usize, window: i64) -> Self {
        RateLimiter {
            most,
            window,
            times: VecDeque::with_capacity(most),
        }
    }

    fn allow(&mut self, now: i64) -> bool {
        while self.times.front().is_some_and(|&t| t <= now - self.window) {
            self.times.pop_front(); // too old to count any more
        }
        if self.times.len() == self.most {
            return false;
        }
        self.times.push_back(now);
        true
    }
}

fn main() {
    let mut limiter = RateLimiter::new(3, 10);
    for now in [0, 2, 3, 5, 9, 10, 11, 12] {
        println!(
            "t={now:<3} {}",
            if limiter.allow(now) { "ok" } else { "refused" }
        );
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// RateLimiter allows len(times) requests in any stretch of window seconds.
type RateLimiter struct {
	window      int
	times       []int // a ring of accepted requests
	head, count int
}

func NewRateLimiter(most, window int) *RateLimiter {
	return &RateLimiter{window: window, times: make([]int, most)}
}

func (r *RateLimiter) Allow(now int) bool {
	for r.count > 0 && r.times[r.head] <= now-r.window {
		r.head = (r.head + 1) % len(r.times) // too old to count any more
		r.count--
	}
	if r.count == len(r.times) {
		return false
	}
	r.times[(r.head+r.count)%len(r.times)] = now
	r.count++
	return true
}

func main() {
	limiter := NewRateLimiter(3, 10)
	for _, now := range []int{0, 2, 3, 5, 9, 10, 11, 12} {
		answer := "refused"
		if limiter.Allow(now) {
			answer = "ok"
		}
		fmt.Printf("t=%-3d %s\n", now, answer)
	}
}
```

</div>
</div>

```text
t=0   ok
t=2   ok
t=3   ok
t=5   refused
t=9   refused
t=10  ok
t=11  refused
t=12  ok
```

At t = 10 the request from t = 0 is no longer counted, so there is room again. Each time enters once and leaves once, so the cost per request is `O(1)` on average, however long the window is.

The Go version never needs more than 3 slots, so it uses a fixed ring. **When the queue has a natural limit, a ring is all you need.** This pattern, a queue of recent things trimmed from the front, returns in [Sliding Window](/algorithms/lists/sliding-window/).

## Where it is used

- **Between hardware and software.** A network card and its driver share a ring of packet slots. So do a sound card and the program feeding it. Neither side can wait for memory to be allocated.
- **Between two threads.** With one writer and one reader, only the writer changes the write index and only the reader changes the read index. With a little care about memory ordering, no lock is needed. Linux's `io_uring` passes requests between a program and the kernel through two rings.
- **Breadth-first search.** [BFS](/algorithms/graph/traversals-bfs-dfs/) is a queue of places to visit next.
- **Printers, job workers, keyboards.** Anywhere that things arrive faster than they are handled for a moment, and must keep their order.
- **Kernel logs.** `dmesg` shows a ring: the newest messages push out the oldest.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- First in, first out.
- Something fast hands work to something slow, and the order matters.
- You want the latest `n` of anything.
- You add and remove at both ends.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Some items are more urgent than others. That is a [heap](/data-structures/trees/heaps/).
- Items leave from the middle. That is a [doubly linked list](/data-structures/lists/linked-list/doubly/).
- You only use one end. A plain array is a [stack](/data-structures/lists/stack/) already.

</div>
</div>

## Drawbacks

- **The items are not in one straight run.** A function that wants a plain array needs a copy, or two calls.
- **A fixed size must be chosen.** Too small and you refuse work. Too large and it wastes memory, and hides overload.
- **A growing one pauses now and then** to copy everything, which matters in a sound driver and almost nowhere else.
- **A burst sets the size.** Most implementations never give memory back on their own after a busy hour.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Last in, first out | [Stack](/data-structures/lists/stack/) | A dynamic array, used at one end. |
| The most urgent first | [Heap](/data-structures/trees/heaps/) | Order by priority, not by arrival. |
| Items cancelled while waiting | [Doubly linked list](/data-structures/lists/linked-list/doubly/) and a hash map | Leave from the middle in `O(1)`. |
| The queue must survive a crash, or cross machines | A log on disk, or a message broker | Memory is lost when the power goes. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "first come, first served" | The oldest one goes next. |
| "the last 50 readings" | When a new one comes, the oldest one goes. |
| "one part is quicker than the other" | The work has to wait somewhere in between. |
| "at most five within a minute" | Only the recent ones count. The old ones leave at the other end. |

**Change one sentence.** "Print the orders as they arrive." A queue. "Print them as they arrive, but express orders first." Now it depends on something other than time, and that is a [heap](/data-structures/trees/heaps/).

**The question that decides.** Who leaves next? If it is always the one who has been inside for the longest, it is a queue.

**You have met this before.** The limit on requests returns on [Sliding Window](/algorithms/lists/sliding-window/). It is the same program, seen from another side: the queue *is* the window.

## Check yourself

<details class="check">
<summary>A ring has 8 slots, <code>head</code> is 6, and it holds 5 items. Which slots are in use, and where does the next push go?</summary>
<p>Slots 6, 7, 0, 1 and 2. The next push goes to (6 + 5) % 8 = 3.</p>
</details>

<details class="check">
<summary>Someone keeps only <code>head</code> and <code>tail</code>, and says the queue is empty when they are equal. How many items fit in 8 slots?</summary>
<p>Seven. If they allowed the eighth, <code>tail</code> would catch up with <code>head</code> and the full queue would look empty. Giving up one slot is a perfectly good solution.</p>
</details>

<details class="check">
<summary>Why does <code>grow</code> set <code>head</code> to 0?</summary>
<p>Because it copied the items in queue order to the start of the new block. The oldest item is now in slot 0.</p>
</details>

<details class="check">
<summary>A thermostat keeps the last 60 temperature readings. Which policy for "full", and which for a queue of payments?</summary>
<p>Overwrite the oldest for the readings, because an old one has no value. For payments, refuse or wait. Losing one silently is the worst outcome.</p>
</details>

<details class="check">
<summary>Why is a queue drained with <code>a.pop(0)</code> quadratic?</summary>
<p>Each pop moves all the remaining items by one place. That is <code>n</code> − 1, then <code>n</code> − 2, and so on, which adds up to about <code>n²/2</code> moves.</p>
</details>

## Practice

The expected results are in brackets.

1. **Moving average.** Return the average of the last `k` readings after each new one, in `O(1)`. (`k = 3` and the readings 4 8 6 10 2 give 4, 6, 6, 8 and 6)
2. **Queue from two stacks.** A [stack](/data-structures/lists/stack/) is a list that is only changed at its end, with `append` and `pop`. Build a queue that uses only two of them. What does each operation cost on average? (Put 1 2 3, take one, put 4, take three. They come out as 1 2 3 4, and no item is ever moved twice.)
3. **Rotate.** Rotate an array of `n` items by `k` places. How would a ring do it in `O(1)`? (`a b c d e` by 2 to the left is `c d e a b`)
4. **Round robin.** Processes need given amounts of time. Each runs for at most 10 ms, then goes to the back of the queue. In what order do they finish? (A needs 25 ms, B 5 and C 15. B is ready after 15 ms, C after 40, and A after 45.)
5. **Power of two.** Change the program to round capacities up to a power of two, and replace `%` with `&`. (A ring for 5 items has 8 slots, for 8 it has 8, and for 9 it has 16.)
6. **Overwriting log.** Many threads write to one ring, and one reader falls behind. How can the reader find out that it missed something? (The ring has 8 slots. The reader has read the messages 0 to 4, and the last one written is 19. It has missed 7, and goes on with 12.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Keep a running sum. The reading you are about to overwrite is the one to subtract.</p>
<p><strong>2.</strong> Push onto the first. To pop, take from the second, and when that is empty, pour the whole first one into it, which reverses the order. Each item is moved once, so the average is <code>O(1)</code>.</p>
<p><strong>3.</strong> If the ring is exactly full, rotating is only changing <code>head</code>.</p>
<p><strong>4.</strong> A deque of (name, time left). Pop the front, subtract, and push back if any time is left.</p>
<p><strong>5.</strong> <code>x &amp; (capacity − 1)</code>. It also makes the step backwards safe in every language.</p>
<p><strong>6.</strong> Give every message a number that only ever grows, and store it in the slot. If the ring has 1,024 slots, and the reader expects number 500 and finds 1,524 there, then 500 is gone. It has to go on with the oldest message that is still there.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from collections import deque


class MovingAverage:  # 1. a full ring gives back the reading that leaves
    def __init__(self, k: int) -> None:
        self.slots = [0] * k
        self.count = self.total = 0

    def add(self, reading: float) -> float:
        place = self.count % len(self.slots)
        self.total += reading - self.slots[place]  # an empty slot counts 0
        self.slots[place] = reading
        self.count += 1
        return self.total / min(self.count, len(self.slots))


class TwoStacks:  # 2. pouring one stack into the other turns the order round
    def __init__(self) -> None:
        self.fresh: list[int] = []
        self.ready: list[int] = []
        self.moved = 0

    def put(self, item: int) -> None:
        self.fresh.append(item)

    def take(self) -> int:
        if not self.ready:  # only then, or the order gets mixed up
            while self.fresh:
                self.ready.append(self.fresh.pop())
                self.moved += 1
        return self.ready.pop()


def rotate(ring: Deque, k: int) -> None:  # 3. the ring must be exactly full
    assert ring.count == len(ring.slots)
    ring.head = ring.at(k)


Job = tuple[str, int]


def round_robin(jobs: list[Job], turn: int) -> list[Job]:  # 4. back to the end
    waiting, clock, finished = deque(jobs), 0, []
    while waiting:
        name, left = waiting.popleft()
        runs = min(left, turn)
        clock += runs
        if left > runs:
            waiting.append((name, left - runs))
        else:
            finished.append((name, clock))
    return finished


class PowerOfTwo(Deque):  # 5. x % 8 is x & 7
    def __init__(self, wanted: int = 4) -> None:
        capacity = 1
        while capacity < wanted:
            capacity *= 2
        super().__init__(capacity)

    def at(self, i: int) -> int:
        return (self.head + i) & (len(self.slots) - 1)


# 6. the number of a message says where it is, and whether it is still there
class Log:
    def __init__(self, size: int) -> None:
        self.slots: list[tuple[int, str] | None] = [None] * size
        self.written = 0

    def write(self, text: str) -> None:
        self.slots[self.written % len(self.slots)] = (self.written, text)
        self.written += 1

    def read(self, wanted: int) -> tuple[int, int, str]:
        """How many are missed, the number of the message, and the message."""
        found, text = self.slots[wanted % len(self.slots)]
        if found == wanted:
            return 0, found, text
        oldest = self.written - len(self.slots)
        return oldest - wanted, *self.slots[oldest % len(self.slots)]


if __name__ == "__main__":
    average = MovingAverage(3)
    print([average.add(reading) for reading in (4, 8, 6, 10, 2)])
    line = TwoStacks()
    for item in (1, 2, 3):
        line.put(item)
    print(line.take(), end=" ")
    line.put(4)
    print(line.take(), line.take(), line.take(), "moved:", line.moved)
    ring = Deque(5)
    for item in "abcde":
        ring.push_back(item)
    rotate(ring, 2)
    ring.show("by 2")
    print(round_robin([("A", 25), ("B", 5), ("C", 15)], 10))
    print([len(PowerOfTwo(wanted).slots) for wanted in (5, 8, 9)])
    q = PowerOfTwo(5)
    q.push_front("x")
    q.push_back("y")
    q.show("both ends")
    log = Log(8)
    for i in range(20):
        log.write(f"message {i}")
    print(log.read(5), log.read(12))
```

In exercise 6, a real log needs one more look. Another thread may overwrite the slot *while* you read it. So the reader copies the message and then checks the number once more.

</details>
