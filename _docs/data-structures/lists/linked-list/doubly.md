---
title: Doubly Linked List
description: Give every node an arrow back as well as forward, and an item can remove itself from a line of any length. Build it as a ring with one dummy node, and every special case disappears.
level: Intermediate
time: 30 min
prereqs:
  - /data-structures/lists/linked-list/singly/
next:
  - /data-structures/hashing/lru-cache/
  - /data-structures/lists/linked-list/circular-ring-buffer/
---

## The problem

A music app shows the songs that will play next. There is a small × beside every song. You press the × beside song 300 of 1,000, and it goes away.

The app knows exactly which song you pressed: it is holding that node. In a [singly linked list](/data-structures/lists/linked-list/singly/) that is not enough. The arrow that must change belongs to song **299**, and song 300 has no idea who that is. So the app walks from the top, 299 steps, to find a neighbour that is right next door.

The fix is short to say: **let each node also remember who is before it.** What this page is really about is how to pay for that second arrow without drowning in special cases.

## Building the idea

Our example is three songs, `A ⇄ B ⇄ C`.

### Step 1: An item that can remove itself

Think of people holding hands in a line. If the person in the middle wants to leave, they put their two neighbours' hands together and walk away. They do not need to know how long the line is, or who is at the front.

A node with two arrows can do exactly that:

```text
before:   A ⇄ B ⇄ C        B knows A (prev) and C (next)

A.next = C                 "your next is now my next"
C.prev = A                 "your prev is now my prev"

after:    A ⇄ C
```

Two writes, no walking. This is the reason doubly linked lists exist. Everything else they do, something else does better.

### Step 2: Four cases, and how to have only one

What if B is the first song? Then there is no `A.next` to change, and `head` must change instead. If it is the last song, there is no `C.prev`, and `tail` must change. If it is the only song, both. So removing has four cases: middle, first, last, only. Inserting has four of its own. Real programs get at least one of these wrong.

Here is a way to have only one case. Add one extra node that holds no song, and join the ends to it, so that the list is a **ring**:

```text
      ┌───────────────────────────┐
      ↓                           ↓
   [ring] ⇄ [A] ⇄ [B] ⇄ [C] ⇄ (back to ring)
```

This extra node is called a **sentinel**. It is before the first song and after the last one. Now look at what happened:

- Every real node has a node on both sides, always. The two writes of Step 1 work for the first song, the last song and the only song.
- The first song is `ring.next`. The last one is `ring.prev`. There is no `head` or `tail` to keep up to date.
- An empty list is the ring pointing at itself, both ways.

One wasted node removes every `if`. **When a structure is full of special cases at the edges, ask whether you can add something so that there are no edges.**

### Step 3: One way in, one way out

With the ring, two small functions do all the work.

- `unlink(node)`: join its neighbours to each other.
- `link_after(spot, node)`: put a node between `spot` and whatever follows it.

Inserting changes four arrows: two on the newcomer, one on each neighbour. The rule from the singly linked list still decides the order. Never overwrite the only copy of an address you still need. So first set the newcomer's own arrows, which copies `spot.next` somewhere safe, then fix the right neighbour, and change `spot.next` last.

Now every operation is a sentence:

| Operation | In terms of the two |
| --- | --- |
| Push front | `link_after(ring, node)` |
| Push back | `link_after(ring.prev, node)` |
| Pop front, pop back | `unlink(ring.next)`, `unlink(ring.prev)` |
| Move to front | `unlink(node)`, then `link_after(ring, node)` |

The last one deserves a second look. Moving any item to the front, from anywhere in a list of any length, costs six writes. That one operation is what makes an [LRU cache](/data-structures/hashing/lru-cache/) possible.

### Step 4: Hand out the node

To remove a song in `O(1)`, somebody has to be *holding its node*. So `push_back` returns the node it made, and the caller keeps it: in the button that draws the ×, or in a hash map from song id to node. Such a kept reference is called a **handle**.

This is the part people forget. A doubly linked list on its own cannot find anything quickly. It nearly always comes with a **partner that finds the node**, usually a [hash map](/data-structures/hashing/hash-table/), while the list keeps the order. In Python, that partner is an ordinary `dict`: the key is the name of the song, and the value is its node.

Handles bring one danger. After a song is removed, someone may still hold its node and remove it again. The node's old arrows still point at its old neighbours, which may have changed since, and the second removal quietly damages the list. A cheap defence is to point a removed node at itself. Then unlinking it again only joins it to itself.

### Step 5: Who owns the nodes?

Each node now has two arrows pointing at it. In Python and Go the garbage collector does not mind. In Rust, where every value has one owner, "two nodes both own me" is not allowed.

The answer is worth knowing in any language. Put all the nodes in one array, and let the arrows be **positions in that array**, plain numbers. The array owns the nodes, and numbers own nothing. This is called an **arena**. It also puts the nodes side by side in memory, and an arrow can be a 4-byte number where a pointer takes 8.

## What people get wrong

- **"Deleting from a doubly linked list is `O(1)`."** It is, if you hold the node. "Delete the song called B" still starts with a search.
- **"Doubly linked is just the better singly linked."** It costs a second arrow per item and twice the writes, and it gives up sharing: two lists cannot share a tail, because the first shared node has only one `prev`.
- **"I'll loop over the list and remove some items as I go."** Removing a node changes its `next`. Save the next node *before* you remove the current one.
- **"A sentinel is a hack."** It is how it is done. The lists in the Linux kernel, in the C++ standard libraries and in Go's `container/list` are rings with a dummy node.

## Try it yourself

{% include viz.html type="linked-list" variant="doubly" %}

This drawing uses a separate head and tail, not a ring, so you can see the special cases that the ring removes.

1. Press **Delete** for a value in the middle. Count the arrows that change.
2. Delete the first value, then the last. Watch `head` and `tail` change instead.
3. Press **Pop back**. In the singly linked list this walked the whole way. Here it does not.
4. Press **Push front** and count four arrows.

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Push or pop at either end | `O(1)` | The ring's two arrows are the two ends. |
| Remove a node you hold | `O(1)` | It knows both neighbours. |
| Insert before or after a node you hold | `O(1)` | Four writes. |
| Move a node you hold to either end | `O(1)` | One unlink and one link. |
| Move a whole run of nodes | `O(1)` | Only the ends of the run change. See [below](#cut-and-paste-a-block). |
| Find a value, or item `i` | `O(n)` | A walk. From the nearer end, at most half the list. |

Every item pays for two arrows. That is 16 bytes on a 64-bit machine, on top of whatever each separate allocation costs.

## Build it by hand

### Build 1: The node and the ring

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("value", "prev", "next")

    def __init__(self, value: str | None) -> None:
        self.value = value
        self.prev = self.next = self  # alone, a node is a ring of one


class Playlist:
    def __init__(self) -> None:
        self.ring = Node(None)  # the sentinel: before the first and after the last
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Node {
    value: &'static str,
    prev: usize, // positions in `nodes`, not pointers
    next: usize,
}

struct Playlist {
    nodes: Vec<Node>, // the list owns every node; arrows are plain numbers
}

const RING: usize = 0; // the sentinel: before the first and after the last

impl Playlist {
    fn new() -> Self {
        Playlist {
            nodes: vec![Node {
                value: "",
                prev: RING,
                next: RING,
            }],
        }
    }

    fn node(&mut self, value: &'static str) -> usize {
        let id = self.nodes.len();
        self.nodes.push(Node {
            value,
            prev: id,
            next: id,
        }); // alone, a ring of one
        id
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Node struct {
	value      string
	prev, next *Node
}

func newNode(value string) *Node {
	n := &Node{value: value}
	n.prev, n.next = n, n // alone, a node is a ring of one
	return n
}

type Playlist struct {
	ring *Node // the sentinel: before the first and after the last
}

func NewPlaylist() *Playlist { return &Playlist{ring: newNode("")} }
```

</div>
</div>

A new node points at itself, which means "a ring of one". The empty list is the same thing: a sentinel on its own.

### Build 2: Link and unlink

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def link_after(self, spot: Node, node: Node) -> None:
    """Put `node` between `spot` and whatever follows it."""
    node.prev, node.next = spot, spot.next  # the newcomer's own arrows first
    spot.next.prev = node
    spot.next = node

def unlink(self, node: Node) -> None:
    node.prev.next = node.next
    node.next.prev = node.prev
    node.prev = node.next = node  # so a second unlink does no harm
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Put `node` between `spot` and whatever follows it.
fn link_after(&mut self, spot: usize, node: usize) {
    let after = self.nodes[spot].next;
    self.nodes[node].prev = spot; // the newcomer's own arrows first
    self.nodes[node].next = after;
    self.nodes[after].prev = node;
    self.nodes[spot].next = node;
}

fn unlink(&mut self, node: usize) {
    let Node { prev, next, .. } = self.nodes[node];
    self.nodes[prev].next = next;
    self.nodes[next].prev = prev;
    self.nodes[node].prev = node; // so a second unlink does no harm
    self.nodes[node].next = node;
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// LinkAfter puts node between spot and whatever follows it.
func (p *Playlist) LinkAfter(spot, node *Node) {
	node.prev, node.next = spot, spot.next // the newcomer's own arrows first
	spot.next.prev = node
	spot.next = node
}

func (p *Playlist) Unlink(node *Node) {
	node.prev.next = node.next
	node.next.prev = node.prev
	node.prev, node.next = node, node // so a second unlink does no harm
}
```

</div>
</div>

These few lines are the whole data structure. There is no `if` in either function, and there never needs to be.

### Build 3: Everything else

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def push_front(self, value: str) -> Node:
    node = Node(value)
    self.link_after(self.ring, node)
    return node  # the caller keeps this, to come back to the item later

def push_back(self, value: str) -> Node:
    node = Node(value)
    self.link_after(self.ring.prev, node)
    return node

def move_to_front(self, node: Node) -> None:
    self.unlink(node)
    self.link_after(self.ring, node)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn push_front(&mut self, value: &'static str) -> usize {
    let node = self.node(value);
    self.link_after(RING, node);
    node // the caller keeps this, to come back to the item later
}

fn push_back(&mut self, value: &'static str) -> usize {
    let node = self.node(value);
    self.link_after(self.nodes[RING].prev, node);
    node
}

fn move_to_front(&mut self, node: usize) {
    self.unlink(node);
    self.link_after(RING, node);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (p *Playlist) PushFront(value string) *Node {
	node := newNode(value)
	p.LinkAfter(p.ring, node)
	return node // the caller keeps this, to come back to the item later
}

func (p *Playlist) PushBack(value string) *Node {
	node := newNode(value)
	p.LinkAfter(p.ring.prev, node)
	return node
}

func (p *Playlist) MoveToFront(node *Node) {
	p.Unlink(node)
	p.LinkAfter(p.ring, node)
}
```

</div>
</div>

### Build 4: Walk in both directions

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def forward(self) -> str:
    out, node = [], self.ring.next
    while node is not self.ring:
        out.append(node.value)
        node = node.next
    return " ".join(out)

def backward(self) -> str:
    out, node = [], self.ring.prev
    while node is not self.ring:
        out.append(node.value)
        node = node.prev
    return " ".join(out)

def show(self, label: str) -> None:
    print(f"{label:<14} {self.forward():<10} back: {self.backward()}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn walk(&self, step: impl Fn(&Node) -> usize) -> String {
    let mut out = Vec::new();
    let mut at = step(&self.nodes[RING]);
    while at != RING {
        out.push(self.nodes[at].value);
        at = step(&self.nodes[at]);
    }
    out.join(" ")
}

fn forward(&self) -> String {
    self.walk(|node| node.next)
}

fn backward(&self) -> String {
    self.walk(|node| node.prev)
}

fn show(&self, label: &str) {
    println!(
        "{label:<14} {:<10} back: {}",
        self.forward(),
        self.backward()
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (p *Playlist) Forward() string {
	var out []string
	for node := p.ring.next; node != p.ring; node = node.next {
		out = append(out, node.value)
	}
	return strings.Join(out, " ")
}

func (p *Playlist) Backward() string {
	var out []string
	for node := p.ring.prev; node != p.ring; node = node.prev {
		out = append(out, node.value)
	}
	return strings.Join(out, " ")
}

func (p *Playlist) Show(label string) {
	fmt.Printf("%-14s %-10s back: %s\n", label, p.Forward(), p.Backward())
}
```

</div>
</div>

Stop when you arrive back at the ring. `show` prints both readings side by side, because walking backward is the best **test** you have: if the forward and backward readings disagree, some arrow is wrong.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
songs = Playlist()
a, b, c = (songs.push_back(title) for title in "ABC")
songs.show("built")
songs.unlink(b)
songs.show("remove B")
songs.link_after(a, Node("X"))
songs.show("X after A")
songs.move_to_front(c)
songs.show("C to front")
songs.unlink(b)
songs.show("remove B again")
songs.push_front("D")
songs.show("push front D")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut songs = Playlist::new();
let [a, b, c] = ["A", "B", "C"].map(|title| songs.push_back(title));
songs.show("built");
songs.unlink(b);
songs.show("remove B");
let x = songs.node("X");
songs.link_after(a, x);
songs.show("X after A");
songs.move_to_front(c);
songs.show("C to front");
songs.unlink(b);
songs.show("remove B again");
songs.push_front("D");
songs.show("push front D");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
songs := NewPlaylist()
a, b, c := songs.PushBack("A"), songs.PushBack("B"), songs.PushBack("C")
songs.Show("built")
songs.Unlink(b)
songs.Show("remove B")
songs.LinkAfter(a, newNode("X"))
songs.Show("X after A")
songs.MoveToFront(c)
songs.Show("C to front")
songs.Unlink(b)
songs.Show("remove B again")
songs.PushFront("D")
songs.Show("push front D")
```

</div>
</div>

```text
built          A B C      back: C B A
remove B       A C        back: C A
X after A      A X C      back: C X A
C to front     C A X      back: X A C
remove B again C A X      back: X A C
push front D   D C A X    back: X A C D
```

**Break it on purpose.** Broken arrows can form a circle that never comes back to the ring, and then the walk never ends. So first give both walks a limit: `while node is not self.ring and len(out) < 5`.

**Break 1: change `spot.next` first.** Move the last line of `link_after` to the top.

```text
built          C C C C C  back: 
remove B       C C C C C  back: 
```

The address of the old neighbour is gone before anyone copied it. So the newcomer takes *itself* as its next, and the walk forward goes round and round on one song.

**Break 2: forget one back arrow.** Remove `node.next.prev = node.prev` from `unlink`.

```text
built          A B C      back: C B A
remove B       A C        back: C B B B B
X after A      A X C      back: C X A
```

Read forward, everything looks right. Read backward, B is still there after it was removed. Half of all users would never notice, until someone presses "previous".

**Break 3: do not reset the removed node.** Remove the last line of `unlink`.

```text
C to front     C A X      back: X A C
remove B again C A C A C  back: X A C A C
push front D   D C A C A  back: X A C D
```

Removing B a second time brings back its old idea of the world, in which A and C are neighbours. C has moved to the front since, so now A leads back to C and C to A, and a walk goes round between the two for ever. Forwards, X cannot be reached any more. Backwards, it is still there. Two readings that disagree always mean a broken arrow.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("value", "prev", "next")

    def __init__(self, value: str | None) -> None:
        self.value = value
        self.prev = self.next = self  # alone, a node is a ring of one


class Playlist:
    def __init__(self) -> None:
        self.ring = Node(None)  # the sentinel: before the first and after the last

    def link_after(self, spot: Node, node: Node) -> None:
        """Put `node` between `spot` and whatever follows it."""
        node.prev, node.next = spot, spot.next  # the newcomer's own arrows first
        spot.next.prev = node
        spot.next = node

    def unlink(self, node: Node) -> None:
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = node.next = node  # so a second unlink does no harm

    def push_front(self, value: str) -> Node:
        node = Node(value)
        self.link_after(self.ring, node)
        return node  # the caller keeps this, to come back to the item later

    def push_back(self, value: str) -> Node:
        node = Node(value)
        self.link_after(self.ring.prev, node)
        return node

    def move_to_front(self, node: Node) -> None:
        self.unlink(node)
        self.link_after(self.ring, node)

    def forward(self) -> str:
        out, node = [], self.ring.next
        while node is not self.ring:
            out.append(node.value)
            node = node.next
        return " ".join(out)

    def backward(self) -> str:
        out, node = [], self.ring.prev
        while node is not self.ring:
            out.append(node.value)
            node = node.prev
        return " ".join(out)

    def show(self, label: str) -> None:
        print(f"{label:<14} {self.forward():<10} back: {self.backward()}")


if __name__ == "__main__":
    songs = Playlist()
    a, b, c = (songs.push_back(title) for title in "ABC")
    songs.show("built")
    songs.unlink(b)
    songs.show("remove B")
    songs.link_after(a, Node("X"))
    songs.show("X after A")
    songs.move_to_front(c)
    songs.show("C to front")
    songs.unlink(b)
    songs.show("remove B again")
    songs.push_front("D")
    songs.show("push front D")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Node {
    value: &'static str,
    prev: usize, // positions in `nodes`, not pointers
    next: usize,
}

struct Playlist {
    nodes: Vec<Node>, // the list owns every node; arrows are plain numbers
}

const RING: usize = 0; // the sentinel: before the first and after the last

impl Playlist {
    fn new() -> Self {
        Playlist {
            nodes: vec![Node {
                value: "",
                prev: RING,
                next: RING,
            }],
        }
    }

    fn node(&mut self, value: &'static str) -> usize {
        let id = self.nodes.len();
        self.nodes.push(Node {
            value,
            prev: id,
            next: id,
        }); // alone, a ring of one
        id
    }

    /// Put `node` between `spot` and whatever follows it.
    fn link_after(&mut self, spot: usize, node: usize) {
        let after = self.nodes[spot].next;
        self.nodes[node].prev = spot; // the newcomer's own arrows first
        self.nodes[node].next = after;
        self.nodes[after].prev = node;
        self.nodes[spot].next = node;
    }

    fn unlink(&mut self, node: usize) {
        let Node { prev, next, .. } = self.nodes[node];
        self.nodes[prev].next = next;
        self.nodes[next].prev = prev;
        self.nodes[node].prev = node; // so a second unlink does no harm
        self.nodes[node].next = node;
    }

    fn push_front(&mut self, value: &'static str) -> usize {
        let node = self.node(value);
        self.link_after(RING, node);
        node // the caller keeps this, to come back to the item later
    }

    fn push_back(&mut self, value: &'static str) -> usize {
        let node = self.node(value);
        self.link_after(self.nodes[RING].prev, node);
        node
    }

    fn move_to_front(&mut self, node: usize) {
        self.unlink(node);
        self.link_after(RING, node);
    }

    fn walk(&self, step: impl Fn(&Node) -> usize) -> String {
        let mut out = Vec::new();
        let mut at = step(&self.nodes[RING]);
        while at != RING {
            out.push(self.nodes[at].value);
            at = step(&self.nodes[at]);
        }
        out.join(" ")
    }

    fn forward(&self) -> String {
        self.walk(|node| node.next)
    }

    fn backward(&self) -> String {
        self.walk(|node| node.prev)
    }

    fn show(&self, label: &str) {
        println!(
            "{label:<14} {:<10} back: {}",
            self.forward(),
            self.backward()
        );
    }
}

fn main() {
    let mut songs = Playlist::new();
    let [a, b, c] = ["A", "B", "C"].map(|title| songs.push_back(title));
    songs.show("built");
    songs.unlink(b);
    songs.show("remove B");
    let x = songs.node("X");
    songs.link_after(a, x);
    songs.show("X after A");
    songs.move_to_front(c);
    songs.show("C to front");
    songs.unlink(b);
    songs.show("remove B again");
    songs.push_front("D");
    songs.show("push front D");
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

type Node struct {
	value      string
	prev, next *Node
}

func newNode(value string) *Node {
	n := &Node{value: value}
	n.prev, n.next = n, n // alone, a node is a ring of one
	return n
}

type Playlist struct {
	ring *Node // the sentinel: before the first and after the last
}

func NewPlaylist() *Playlist { return &Playlist{ring: newNode("")} }

// LinkAfter puts node between spot and whatever follows it.
func (p *Playlist) LinkAfter(spot, node *Node) {
	node.prev, node.next = spot, spot.next // the newcomer's own arrows first
	spot.next.prev = node
	spot.next = node
}

func (p *Playlist) Unlink(node *Node) {
	node.prev.next = node.next
	node.next.prev = node.prev
	node.prev, node.next = node, node // so a second unlink does no harm
}

func (p *Playlist) PushFront(value string) *Node {
	node := newNode(value)
	p.LinkAfter(p.ring, node)
	return node // the caller keeps this, to come back to the item later
}

func (p *Playlist) PushBack(value string) *Node {
	node := newNode(value)
	p.LinkAfter(p.ring.prev, node)
	return node
}

func (p *Playlist) MoveToFront(node *Node) {
	p.Unlink(node)
	p.LinkAfter(p.ring, node)
}

func (p *Playlist) Forward() string {
	var out []string
	for node := p.ring.next; node != p.ring; node = node.next {
		out = append(out, node.value)
	}
	return strings.Join(out, " ")
}

func (p *Playlist) Backward() string {
	var out []string
	for node := p.ring.prev; node != p.ring; node = node.prev {
		out = append(out, node.value)
	}
	return strings.Join(out, " ")
}

func (p *Playlist) Show(label string) {
	fmt.Printf("%-14s %-10s back: %s\n", label, p.Forward(), p.Backward())
}

func main() {
	songs := NewPlaylist()
	a, b, c := songs.PushBack("A"), songs.PushBack("B"), songs.PushBack("C")
	songs.Show("built")
	songs.Unlink(b)
	songs.Show("remove B")
	songs.LinkAfter(a, newNode("X"))
	songs.Show("X after A")
	songs.MoveToFront(c)
	songs.Show("C to front")
	songs.Unlink(b)
	songs.Show("remove B again")
	songs.PushFront("D")
	songs.Show("push front D")
}
```

</div>
</div>

The Rust version never reuses the slot of a removed node. A real one keeps the empty slots in a list of their own (a **free list**) and takes from there first. The [LRU cache](/data-structures/hashing/lru-cache/) does this.

## In your standard library

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Type | `collections.OrderedDict` | `std::collections::LinkedList` | `container/list` |
| What it is | Hash map and doubly linked list in one | Doubly linked list | Doubly linked ring with a sentinel |
| The handle | The key | None in stable Rust | `*list.Element` |
| Remove from the middle | `del d[key]` | Not in `O(1)` | `l.Remove(e)` |
| Move to an end | `d.move_to_end(key)` | Not available | `l.MoveToFront(e)`, `l.MoveToBack(e)` |

Rust's list is missing the one thing that makes a linked list worth having. The *cursors* that would allow it exist, and are still marked unstable in Rust 1.97. In practice, people use an arena as above, or a crate built that way.

An ordinary Python `dict` also remembers the order of insertion, and yet it is not a linked list. It has no cheap way to move a key to the front. And taking out the oldest entry again and again is slow, because the holes at the front stay: with 50,000 entries it took 4 µs a time, where an `OrderedDict` needed 0.2.

## Put it to work

### Close idle connections

*A server closes any connection that has been silent for 30 seconds. There are a hundred thousand of them, and each one may speak at any moment.*

Checking every connection each second is a hundred thousand checks to close perhaps five. Keep them **in order of last activity** instead. When a connection speaks, it becomes the most recent, so it moves to the back. The one silent for longest is then always at the front. Look at the front, close it if it is too old, and stop at the first that is not, because everyone behind it spoke later.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import OrderedDict


class IdleTimeout:
    def __init__(self, limit: int) -> None:
        self.limit = limit
        self.last: OrderedDict[str, int] = OrderedDict()  # longest idle first

    def active(self, client: str, now: int) -> None:
        self.last[client] = now
        self.last.move_to_end(client)  # unlink, then link at the back

    def close_idle(self, now: int) -> list[str]:
        closed = []
        while self.last:
            client, seen = next(iter(self.last.items()))  # the first entry, without a loop
            if now - seen < self.limit:
                break  # everyone behind was active even more recently
            del self.last[client]
            closed.append(client)
        return closed


if __name__ == "__main__":
    server = IdleTimeout(limit=30)
    for now, client in [(0, "ann"), (5, "bob"), (10, "cat"), (25, "ann")]:
        server.active(client, now)
    print("at 36:", *server.close_idle(36))
    print("at 60:", *server.close_idle(60))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, HashMap};

/// The standard library's linked list cannot remove an item by handle, so this
/// keeps the order in a tree instead: O(log n) where a linked list needs O(1).
struct IdleTimeout {
    limit: u64,
    clock: u64,
    turn_of: HashMap<String, u64>,
    order: BTreeMap<u64, (String, u64)>, // turn -> (client, last seen); longest idle first
}

impl IdleTimeout {
    fn new(limit: u64) -> Self {
        IdleTimeout {
            limit,
            clock: 0,
            turn_of: HashMap::new(),
            order: BTreeMap::new(),
        }
    }

    fn active(&mut self, client: &str, now: u64) {
        self.clock += 1; // a fresh, larger turn puts the client at the back
        if let Some(old) = self.turn_of.insert(client.to_string(), self.clock) {
            self.order.remove(&old);
        }
        self.order.insert(self.clock, (client.to_string(), now));
    }

    fn close_idle(&mut self, now: u64) -> Vec<String> {
        let mut closed = Vec::new();
        while let Some(entry) = self.order.first_entry() {
            if now - entry.get().1 < self.limit {
                break; // everyone behind was active even more recently
            }
            let (client, _) = entry.remove();
            self.turn_of.remove(&client);
            closed.push(client);
        }
        closed
    }
}

fn main() {
    let mut server = IdleTimeout::new(30);
    for (now, client) in [(0, "ann"), (5, "bob"), (10, "cat"), (25, "ann")] {
        server.active(client, now);
    }
    println!("at 36: {}", server.close_idle(36).join(" "));
    println!("at 60: {}", server.close_idle(60).join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/list"
	"fmt"
	"strings"
)

type visit struct {
	client string
	seen   int
}

type IdleTimeout struct {
	limit int
	order *list.List // of visit; longest idle first
	where map[string]*list.Element
}

func NewIdleTimeout(limit int) *IdleTimeout {
	return &IdleTimeout{limit, list.New(), map[string]*list.Element{}}
}

func (s *IdleTimeout) Active(client string, now int) {
	if e, ok := s.where[client]; ok {
		e.Value = visit{client, now}
		s.order.MoveToBack(e) // unlink, then link at the back
		return
	}
	s.where[client] = s.order.PushBack(visit{client, now})
}

func (s *IdleTimeout) CloseIdle(now int) string {
	var closed []string
	for e := s.order.Front(); e != nil; e = s.order.Front() {
		v := e.Value.(visit)
		if now-v.seen < s.limit {
			break // everyone behind was active even more recently
		}
		s.order.Remove(e)
		delete(s.where, v.client)
		closed = append(closed, v.client)
	}
	return strings.Join(closed, " ")
}

func main() {
	server := NewIdleTimeout(30)
	for _, v := range []visit{{"ann", 0}, {"bob", 5}, {"cat", 10}, {"ann", 25}} {
		server.Active(v.client, v.seen)
	}
	fmt.Println("at 36:", server.CloseIdle(36))
	fmt.Println("at 60:", server.CloseIdle(60))
}
```

</div>
</div>
{% endraw %}

```text
at 36: bob
at 60: cat ann
```

Ann connected first, then spoke again at 25, so at 36 only Bob has been silent for 30 seconds.

The hash map finds the node and the list keeps the order. This pairing is the most common use of a doubly linked list by far. The Rust version shows what to do when your library has no such list: give each activity a growing number and keep the numbers in a sorted map. It is `O(log n)` where the list is `O(1)`, it is simpler, and it is fast enough for almost everyone.

### Cut and paste a block

*In a list of a million lines, select lines B to D and move them after line F.*

An array has to shift everything between the old place and the new one. A linked list changes only the ends of the block: close the gap it leaves, then connect both of its ends in the new place. That is six arrows, whether the block has three lines or half a million.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    def __init__(self, value: str) -> None:
        self.value = value
        self.prev = self.next = self


def join(a: Node, b: Node) -> None:
    a.next, b.prev = b, a


def splice(first: Node, last: Node, spot: Node) -> None:
    """Move the run first..last so that it follows `spot`."""
    join(first.prev, last.next)  # close the gap it leaves
    after = spot.next
    join(spot, first)
    join(last, after)


if __name__ == "__main__":
    ring = Node("|")
    lines = [Node(name) for name in "ABCDEFG"]
    for a, b in zip([ring] + lines, lines + [ring]):
        join(a, b)
    splice(first=lines[1], last=lines[3], spot=lines[5])  # cut B..D, paste after F
    node = ring.next
    while node is not ring:
        print(node.value, end=" ")
        node = node.next
    print()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Lines {
    name: Vec<char>, // index 0 is the sentinel
    prev: Vec<usize>,
    next: Vec<usize>,
}

impl Lines {
    fn join(&mut self, a: usize, b: usize) {
        self.next[a] = b;
        self.prev[b] = a;
    }

    /// Move the run first..last so that it follows `spot`.
    fn splice(&mut self, first: usize, last: usize, spot: usize) {
        self.join(self.prev[first], self.next[last]); // close the gap it leaves
        let after = self.next[spot];
        self.join(spot, first);
        self.join(last, after);
    }
}

fn main() {
    let name: Vec<char> = "|ABCDEFG".chars().collect();
    let n = name.len();
    let mut lines = Lines {
        name,
        prev: vec![0; n],
        next: vec![0; n],
    };
    for i in 0..n {
        lines.join(i, (i + 1) % n);
    }
    lines.splice(2, 4, 6); // cut B..D, paste after F
    let mut at = lines.next[0];
    while at != 0 {
        print!("{} ", lines.name[at]);
        at = lines.next[at];
    }
    println!();
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Node struct {
	value      string
	prev, next *Node
}

func join(a, b *Node) { a.next, b.prev = b, a }

// splice moves the run first..last so that it follows spot.
func splice(first, last, spot *Node) {
	join(first.prev, last.next) // close the gap it leaves
	after := spot.next
	join(spot, first)
	join(last, after)
}

func main() {
	nodes := []*Node{{value: "|"}} // the sentinel
	for _, name := range "ABCDEFG" {
		nodes = append(nodes, &Node{value: string(name)})
	}
	for i, node := range nodes {
		join(node, nodes[(i+1)%len(nodes)])
	}
	splice(nodes[2], nodes[4], nodes[6]) // cut B..D, paste after F
	for node := nodes[0].next; node != nodes[0]; node = node.next {
		fmt.Print(node.value, " ")
	}
	fmt.Println()
}
```

</div>
</div>
{% endraw %}

```text
A E F B C D G 
```

Writing it with a helper that joins two nodes in *both* directions is a good habit. Then no arrow can ever be set without its partner.

There is one trap: `spot` must not be inside the block you are moving. Pasting a block into itself has no meaning, and this code would tie a knot.

## Where it is used

- **Caches.** Nearly every "throw out the least recently used" cache is a hash map and one of these: see [LRU Cache](/data-structures/hashing/lru-cache/).
- **The Linux kernel.** Tasks, open files and memory pages sit in rings of `struct list_head`. There the two arrows are stored *inside the object itself*, so linking needs no allocation, and one object can be in several lists at once. This is called an **intrusive** list.
- **Python's garbage collector.** Every container object is on such a list, so that an object can take itself off in `O(1)` when it dies.
- **Memory allocators.** When a block is freed next to another free block, the neighbour is taken out of the middle of its list so that the two can be merged.
- **Redis.** Its list type is a doubly linked list of small arrays, which keeps the cheap ends and loses most of the pointers.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Items must leave from the middle, and you will be holding them when they do.
- Items must jump to the front or back when they are used.
- You move whole blocks around.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- You only add and remove at the ends. A ring buffer is smaller and faster.
- You find items by position or by value.
- Removals are rare. Marking an item as deleted in an array is simpler.

</div>
</div>

## Drawbacks

- **Two arrows per item**, and a separate allocation for each one unless you use an arena.
- **Twice the bookkeeping.** Every change must leave both directions in agreement, and a mistake may show up only when someone walks the other way.
- **Slow to walk**, for the same reason as every linked list: the next node can be anywhere in memory.
- **Hard to share between threads.** A change touches three nodes at once, so a lock normally covers the whole list. Under heavy use, that lock becomes the bottleneck of the cache it serves.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Only the ends matter | [Ring buffer](/data-structures/lists/linked-list/circular-ring-buffer/) | Same cost, no pointers. |
| Remove by key, order does not matter | [Hash table](/data-structures/hashing/hash-table/) | You do not need the list at all. |
| Order is by some value, not by arrival or use | [Balanced tree](/data-structures/trees/red-black-tree/) or a [skip list](/data-structures/lists/skip-lists/) | They keep the order for you. |
| Order matters and removals are rare | Array with a "deleted" mark | Skip the marked ones, and rebuild when half are marked. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "whoever is used moves to the front" | Somebody jumps out of the middle, all the time. |
| "can leave at any moment", and has a ticket | The ticket can be the node itself. |
| "the one that has been quiet for the longest" | An order by last use, and not by arrival. |
| "cut this part out and put it in there" | Four arrows, however long the part is. |

**Change one sentence.** "Close the connection that was *opened* first." Nobody ever leaves the middle, so a [queue](/data-structures/lists/linked-list/circular-ring-buffer/) is enough. "Close the connection that has been *quiet* for the longest." Every message moves one from the middle to the end, and that is this list.

**The question that decides.** When something leaves, am I holding it already? If not, you need a [hash table](/data-structures/hashing/hash-table/) next to the list that tells you where it is.

## Check yourself

<details class="check">
<summary>In a ring with a sentinel, what do <code>ring.next</code> and <code>ring.prev</code> point at when the list is empty?</summary>
<p>Both point at the ring itself. That is why <code>link_after(ring, node)</code> works on an empty list without a special case: the ring's neighbour is the ring.</p>
</details>

<details class="check">
<summary>How many arrows change when you insert a node in the middle? When you remove one?</summary>
<p>Four for an insert: two on the new node and one on each neighbour. Two for a removal: one on each neighbour. (Resetting the removed node is a safety measure and not part of the removal.)</p>
</details>

<details class="check">
<summary>You remove every odd number while walking the list with <code>node = node.next</code>. With the <code>unlink</code> on this page, what goes wrong?</summary>
<p>After <code>unlink(node)</code>, the node points at itself, so <code>node.next</code> is the same node again and the loop never ends. Save <code>node.next</code> before unlinking.</p>
</details>

<details class="check">
<summary>Why does the idle-connection server need a hash map as well as the list?</summary>
<p>A message arrives with a client name, not with a node. Without the map, finding that client's node is a walk through the whole list.</p>
</details>

<details class="check">
<summary>In Rust, why is a <code>Vec</code> of nodes with number links allowed when a pointer version is not?</summary>
<p>The <code>Vec</code> is the single owner of every node. A number is only a position and owns nothing, so any amount of them can refer to the same node. The price is that the compiler no longer checks whether a number still refers to a live node.</p>
</details>

## Practice

The expected results are in brackets.

1. **Swap neighbours.** Swap a node with the one after it, using only `unlink` and `link_after`. (swapping B in `A B C D` gives `A C B D`. The last one has nobody to swap with)
2. **Remove while walking.** Delete every song by one artist in a single pass. (From `abba-1 queen-1 abba-2 abba-3 queen-2`, only the two by Queen are left.)
3. **Browser history.** Support `visit(page)`, `back()` and `forward()`. Visiting a page after going back discards the pages ahead. (Visit a, b and c. Go back twice, forward once, and visit d. Now `forward` stays at d, and `back` leads to b.)
4. **Free list.** Write the ring as in Step 5, with three lists `value`, `prev` and `next`, in which arrows are plain numbers. Then use the slots of removed nodes again. (Add A, B, C and D. Remove B and C. Add E and F. The order is `A D E F`, and the lists still have only 5 places.)
5. **Two lists at once.** A song belongs to the "up next" list and to a "recently added" list. Removing it must take it out of both in `O(1)`. (Up next `A B C`, recently added `C B A`. Without B: `A C` and `C A`.)
6. **Least *frequently* used.** Design a structure that can always throw out the item used the fewest times, with every operation `O(1)`. (With room for two: put a, put b, use a, put c. That throws out b. With room for one: put a, use a, put b. That throws out a.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Unlink the node, then link it after the one that used to follow it. Save that one first.</p>
<p><strong>2.</strong> Keep two variables, the current node and the saved next.</p>
<p><strong>3.</strong> A list and a "current" node. Visiting cuts the list after the current node by joining it to the ring. An array and an index also work: which is simpler?</p>
<p><strong>4.</strong> The ring is number 0. Everything else stays as it is, only that <code>node.next</code> becomes <code>next[node]</code>. For the slots, keep a fourth list of free positions: removing a node adds its number, and a new node takes a number from there before it asks for a new slot. The complete Rust program above is built like this, without the fourth list.</p>
<p><strong>5.</strong> Two pairs of arrows in one node. This is what an intrusive list gives you.</p>
<p><strong>6.</strong> A list of lists: one inner list per use count, kept in order of count. Using an item moves it from its list to the next one along, creating that list if it is missing. <strong>A list that has become empty must be taken out</strong>, or one day the first list has nobody to throw out. The victim is the oldest in the first list.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from collections import OrderedDict


def swap_with_next(songs: Playlist, node: Node) -> None:  # 1. out, and in again
    after = node.next
    if after is not songs.ring:  # the last one has nobody behind it
        songs.unlink(node)
        songs.link_after(after, node)


# 2. first save the next
def remove_artist(songs: Playlist, artist: str) -> None:
    node = songs.ring.next
    while node is not songs.ring:
        after = node.next
        if node.value.startswith(artist + "-"):
            songs.unlink(node)
        node = after


class History:  # 3. a list and a finger are enough here
    def __init__(self) -> None:
        self.pages: list[str] = []
        self.now = -1

    def visit(self, page: str) -> str:
        # what was ahead is gone
        self.pages = self.pages[: self.now + 1] + [page]
        self.now += 1
        return page

    def back(self) -> str:
        self.now = max(self.now - 1, 0)
        return self.pages[self.now]

    def forward(self) -> str:
        self.now = min(self.now + 1, len(self.pages) - 1)
        return self.pages[self.now]


class Slots:  # 4. arrows are numbers, and number 0 is the ring
    def __init__(self) -> None:
        self.value: list[str | None] = [None]
        self.prev, self.next = [0], [0]
        self.free: list[int] = []

    def push_back(self, value: str) -> int:
        if self.free:
            new = self.free.pop()  # an old slot
        else:
            new = len(self.value)  # a new one
            for column in (self.value, self.prev, self.next):
                column.append(None)
        last = self.prev[0]
        self.value[new], self.prev[new], self.next[new] = value, last, 0
        self.next[last] = self.prev[0] = new
        return new

    def remove(self, node: int) -> None:
        self.next[self.prev[node]] = self.next[node]
        self.prev[self.next[node]] = self.prev[node]
        self.free.append(node)

    def order(self) -> str:
        out, node = [], self.next[0]
        while node != 0:
            out.append(self.value[node])
            node = self.next[node]
        return " ".join(out)


UP_NEXT, RECENT = 0, 1


class Song:  # 5. two pairs of arrows in one node
    def __init__(self, title: str) -> None:
        self.title = title
        self.prev, self.next = [self, self], [self, self]


class Player:
    def __init__(self) -> None:
        self.ring = Song("")  # one sentinel, and it is in both rings, too

    def put(self, which: int, spot: Song, song: Song) -> None:
        song.prev[which], song.next[which] = spot, spot.next[which]
        spot.next[which].prev[which] = song
        spot.next[which] = song

    def add(self, title: str) -> Song:
        song = Song(title)
        self.put(UP_NEXT, self.ring.prev[UP_NEXT], song)  # at the end
        self.put(RECENT, self.ring, song)  # at the front
        return song

    def remove(self, song: Song) -> None:
        for which in (UP_NEXT, RECENT):
            song.prev[which].next[which] = song.next[which]
            song.next[which].prev[which] = song.prev[which]

    def order(self, which: int) -> str:
        out, song = [], self.ring.next[which]
        while song is not self.ring:
            out.append(song.title)
            song = song.next[which]
        return " ".join(out)


class LeastFrequent:  # 6. one list for each count
    def __init__(self, room: int) -> None:
        self.room = room
        self.uses: dict[str, int] = {}
        self.lists: dict[int, OrderedDict[str, None]] = {}  # oldest first
        self.lowest = 1

    def move(self, item: str, count: int) -> None:
        self.uses[item] = count
        self.lists.setdefault(count, OrderedDict())[item] = None

    def use(self, item: str) -> None:
        count = self.uses[item]
        del self.lists[count][item]
        if not self.lists[count]:  # an empty list must go
            del self.lists[count]
            if self.lowest == count:
                self.lowest += 1  # the item itself will be there in a moment
        self.move(item, count + 1)

    def put(self, item: str) -> str | None:
        victim = None
        if len(self.uses) == self.room:
            victim, _ = self.lists[self.lowest].popitem(last=False)
            del self.uses[victim]
        self.move(item, 1)
        self.lowest = 1  # nobody can be below a new item
        return victim


if __name__ == "__main__":
    songs = Playlist()
    a, b, c, d = (songs.push_back(title) for title in "ABCD")
    swap_with_next(songs, b)
    swap_with_next(songs, d)
    print(songs.forward(), "and back:", songs.backward())

    songs = Playlist()
    for title in ("abba-1", "queen-1", "abba-2", "abba-3", "queen-2"):
        songs.push_back(title)
    remove_artist(songs, "abba")
    print(songs.forward())

    history = History()
    for page in "abc":
        history.visit(page)
    print(history.back(), history.back(), history.forward(), end=" ")
    print(history.visit("d"), history.forward(), history.back())

    slots = Slots()
    numbers = [slots.push_back(title) for title in "ABCD"]
    slots.remove(numbers[1])
    slots.remove(numbers[2])
    slots.push_back("E")
    slots.push_back("F")
    print(slots.order(), len(slots.value))

    player = Player()
    a, b, c = (player.add(title) for title in "ABC")
    print(player.order(UP_NEXT), "|", player.order(RECENT), end=" | ")
    player.remove(b)
    print(player.order(UP_NEXT), "|", player.order(RECENT))

    two = LeastFrequent(2)
    two.put("a")
    two.put("b")
    two.use("a")
    print("out:", two.put("c"), end=", ")
    one = LeastFrequent(1)
    one.put("a")
    one.use("a")
    print("out:", one.put("b"))
```

Exercise 3 is one of the cases in which the linked list is *not* the better choice: a list and an index are shorter, and nobody ever needs to remove a page from the middle.

In exercise 6, `OrderedDict` is a hash map with a doubly linked list through its items, so it is what this page builds. `lowest` never has to be searched for. If the lowest list becomes empty, its last item has just moved to the next count, so that is the lowest one now. And a new item always starts at 1.

</details>
