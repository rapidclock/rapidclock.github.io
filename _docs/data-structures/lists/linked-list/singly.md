---
title: Singly Linked List
description: Values joined by arrows instead of by position. Learn to change arrows in the right order, why inserting is free only when you are already there, and how sharing a tail gives you undo.
level: Beginner
time: 35 min
prereqs:
  - /data-structures/foundations/dynamic-array/
next:
  - /data-structures/lists/linked-list/doubly/
  - /data-structures/hashing/hash-table/
---

## The problem

A [dynamic array](/data-structures/foundations/dynamic-array/) finds item number 500 at once, because every item sits right after the one before. That same rule has a price. Put something in the middle and everything behind it has to move along by one.

Suppose you are editing a list of 200,000 items, and your cursor is parked in the middle. You type 20,000 new items there, one at a time. The array moves about 100,000 items for each one. In Python that took 400 ms. The structure on this page did the same job in 5 ms, because it moved nothing at all.

So the question is: **what if the items did not have to sit next to each other?** Then nothing would need to move. But something else has to say which item comes next.

## Building the idea

We carry one small list through every step: `3 → 8 → 5`.

### Step 1: Write the next address beside each value

Think of a treasure hunt. Each clue tells you where the next clue is hidden. The clues can be anywhere in town, in any order, and you still read them in the right sequence.

Do the same with memory. Store each value together with the address of the one after it. The pair is called a **node**, and the stored address is called a **pointer** (or a reference, or a link). Here are our three nodes, wherever the computer happened to find room:

| Address | Value | Next |
| --- | --- | --- |
| 4096 | 8 | 7200 |
| 5120 | 3 | 4096 |
| 7200 | 5 | none |

Read from the 3: it says "next is 4096", which holds the 8, which says "next is 7200", which holds the 5, which says "none". The order lives in the arrows and nowhere else.

In Rust and Go you can see from the type that something is an address. In Python you cannot, and it matters all the more: **a Python variable never contains a node. It contains the address of one.**

```python
a = Node(3)
b = a           # copies the address, not the node
b.value = 4
print(a.value)  # 4, because there is only one node
```

So when the code below says `self.next = next`, nothing is copied but an address. From here on we draw a list like this, and forget the numbers:

```text
head → [3] → [8] → [5] → none
```

You need one more thing: where to start. That one variable is the **head**. Lose it and you have lost the whole list, because no node knows how to find the ones before it.

### Step 2: Walking is the only way to get anywhere

Where is the third item? In an array you calculate the answer. Here there is nothing to calculate, since the third node can be at any address. You stand at the head and follow two arrows.

So reaching position `i` takes `i` steps, and finding a value takes up to `n`. This is what you traded away. Keep it in mind, because it decides when a linked list is any use.

### Step 3: Push front, and the order of two writes

Put a 1 at the front. Two arrows change: the new node must point at the 3, and the head must point at the new node. Does the order matter?

Try the wrong order. Move the head first: `head → [1]`. Now, where is the 3? Its address was stored in `head`, and you have just overwritten it. The rest of the list still exists, and nobody can reach it.

The right order is:

1. Aim the new node at the old first node.
2. Then move the head to the new node.

```text
[1] → [3] → [8] → [5]        first: the newcomer points into the list
 ↑
head                         then: the list starts at the newcomer
```

Remember it as one rule, and it will carry you through every pointer problem: **never overwrite the only copy of an address you still need.**

### Step 4: Insert and delete in the middle

You are holding the node with the 3, and you want a 4 after it. It is the same two steps as before: aim the 4 at the 8, then aim the 3 at the 4. Two writes, whether the list has three items or three million.

Now delete the 8 from `3 → 8 → 5`. You do not remove the node so much as go round it: the 3's arrow is changed to point at the 5.

```text
[3] ──────────→ [5]
      [8] ────→            nothing points at the 8 any more
```

Look at which arrow changed. Not one belonging to the 8, but the one belonging to **the node before it**. And a node does not know who is before it. That is why a search that ends in a delete keeps two variables, one step apart: `node`, where you are, and `before`, where you just were.

### Step 5: Think about arrows, not nodes

What if the item to delete is the very first one? There is no node before it. The arrow to change is `head` itself, so the code grows an extra `if`.

There is a neater way to see it. Every node in the list, including the first, has exactly one arrow pointing at it. For the first node that arrow is `head`. For the others it is some node's `next`. So do not look for a *node* to delete. Look for the **arrow that points at it**, and change that. The head stops being special, because it is just an arrow like the rest.

Languages offer this in different ways:

- **Rust and C** can hold a reference to an arrow (`&mut Option<Box<Node>>`, `Node **`), so one loop covers every case. The Rust code below does this.
- **Python and Go** programs often put a fake node, called a **dummy** or **sentinel**, in front of the list. Then every real node has a node before it, and the special case is gone. The merge problem below uses one.

### Step 6: Remember the end

Adding at the back means walking to the last node. If you do that often, keep a second variable, `tail`, pointing at the last node. Now push back is two writes.

The cost is a promise: **every** operation that might change the last node must also fix `tail`. There are more of those than you would think. Pushing onto an empty list, popping the only item, deleting the last item, and reversing all count. Forgetting one is the most common bug in hand-written lists.

And the tail does not help you *remove* the last item. For that you need the node before the last, and its address is not stored anywhere. That gap is what the [doubly linked list](/data-structures/lists/linked-list/doubly/) fills.

### Step 7: Reverse it, with three fingers

Turn `3 → 8 → 5` into `5 → 8 → 3` without making new nodes. Every arrow must flip to point at the node before. The danger is Step 3's again: the moment you flip a node's arrow, you lose the way to the rest. So save the way forward first.

Three variables do it. `done` is the part already reversed, `node` is the one in your hand, and `rest` is what is left.

| `done` | `node` | `rest` |
| --- | --- | --- |
| none | 3 → 8 → 5 | |
| none | 3 | 8 → 5 |
| 3 | 8 | 5 |
| 8 → 3 | 5 | none |
| 5 → 8 → 3 | none | |

Each row moves one node from the front of the remaining part to the front of the finished part. In other words, reversing is popping from one list and pushing onto another, and pushing always puts the newest first.

### Step 8: Two walkers at different speeds

A list does not know its own length, so where is the middle? You could walk it once to count and again to stop halfway. Or send two walkers together, one taking one step at a time and one taking two. When the fast one runs out of list, the slow one is halfway.

The same trick answers a stranger question. Suppose a bug made some node point *back* into the list, so that a walk never ends. How would you notice, without writing down every node you have seen?

Send the two walkers again. If the list ends, the fast one finds the end. If it loops, both walkers end up going round the loop, and from then on the fast one gains exactly one step on the slow one per turn. A gap that shrinks by one each time must reach zero: it cannot jump over. So they meet. This is **Floyd's cycle detection**, and it needs two variables, however long the list is.

## What people get wrong

- **"Inserting into a linked list is `O(1)`."** Only if you are already holding the node to insert after. If you have to find the place first, the walk is `O(n)`, and in practice walking is slower than an array's shifting. Always ask: how did I get here?
- **"Linked lists are faster than arrays for lots of inserts and deletes."** Often they are not. Moving 1,000 numbers along in an array is one quick block copy. Following 1,000 arrows can mean 1,000 trips to different places in memory.
- **"Deleting a node needs only that node."** The arrow that changes belongs to the node before it.
- **"With a tail pointer, both ends are fast."** Three of the four are. Removing the *last* item still needs a walk.
- **"The list knows its length."** Not unless you count. Keep a counter if you need one, and update it wherever you update the tail.

## Try it yourself

The drawing keeps the nodes in a row. In real memory they could be anywhere, so watch the arrows and not the positions.

{% include viz.html type="linked-list" %}

1. Press **Push front** and watch the two steps of Step 3. Say which arrow is written first and why.
2. Press **Push back**. With a tail arrow, nothing is walked.
3. Press **Pop back**. Now it has to walk nearly the whole list, tail or no tail, to find the node before the last.
4. Press **Delete** for a value in the middle and find the two variables one step apart.
5. Press **Reverse** and follow it with the table in Step 7.

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Push front, pop front | `O(1)` | One or two arrows, and `head` tells you where. |
| Push back | `O(1)` with a tail, `O(n)` without | The tail is the last node's address. |
| Pop back | `O(n)` | The new last node has to be found by walking. |
| Insert or delete after a node you hold | `O(1)` | Two arrows, nothing moves. |
| Insert or delete by value or by position | `O(n)` | The walk to get there. |
| Read item `i` | `O(i)` | There is nothing to calculate, only arrows to follow. |
| Reverse, find the middle, find a loop | `O(n)` time, `O(1)` extra space | One pass, two or three variables. |

Each node spends memory on its arrow, plus whatever the language adds to every separate object. A Python node with `__slots__` takes 48 bytes, where a list slot takes 8. In Go and Rust a number and its pointer take 16 bytes, where an array slot takes 4 or 8.

## Build it by hand

### Build 1: A node and a list

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("value", "next")

    def __init__(self, value: int, next: Node | None = None) -> None:
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None
        self.tail: Node | None = None  # so that adding at the end needs no walk
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Node {
    value: i32,
    next: Link,
}

type Link = Option<Box<Node>>; // an arrow: to a node, or to nothing

#[derive(Default)]
struct LinkedList {
    head: Link, // each node owns the next, so there is no safe place for a tail arrow
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Node struct {
	value int
	next  *Node
}

type LinkedList struct {
	head *Node
	tail *Node // so that adding at the end needs no walk
}
```

</div>
</div>

(In Python, the import on the first line lets the class `Node` mention itself in a type hint. You will see it on many pages.)

The three languages already disagree about something interesting: **who owns a node?** In Python and Go, nodes are kept alive by whoever points at them, and the garbage collector removes the ones nobody can reach. In Rust, each node *owns* the next one, like nested boxes. One owner each means no garbage collector is needed, and also that a second arrow to the last node is not allowed. So the Rust version has no tail.

### Build 2: Walk through it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def values(self) -> list[int]:
    out, node = [], self.head
    while node is not None:
        out.append(node.value)
        node = node.next
    return out

def find(self, value: int) -> Node | None:
    node = self.head
    while node is not None and node.value != value:
        node = node.next
    return node
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn values(&self) -> Vec<i32> {
    std::iter::successors(self.head.as_deref(), |node| node.next.as_deref())
        .map(|node| node.value)
        .collect()
}

fn find(&mut self, value: i32) -> Option<&mut Node> {
    let mut node = self.head.as_deref_mut();
    while let Some(n) = node {
        if n.value == value {
            return Some(n);
        }
        node = n.next.as_deref_mut();
    }
    None
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (l *LinkedList) Values() []int {
	var out []int
	for node := l.head; node != nil; node = node.next {
		out = append(out, node.value)
	}
	return out
}

func (l *LinkedList) Find(value int) *Node {
	node := l.head
	for node != nil && node.value != value {
		node = node.next
	}
	return node
}
```

</div>
</div>

Learn this loop by heart: **start at the head, and while there is a node, do something and take its arrow.** Nearly everything below is this loop with a line more or less. `values` collects what it passes, so that we can print a list. `find` stops early and hands you the node itself, not its value, because a node is what you need for changing arrows.

### Build 3: Push front and pop front

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def push_front(self, value: int) -> None:
    self.head = Node(value, self.head)  # aim at the old first node, THEN become first
    if self.tail is None:
        self.tail = self.head

def pop_front(self) -> int | None:
    if self.head is None:
        return None
    node = self.head
    self.head = node.next
    if self.head is None:  # that was the only one
        self.tail = None
    return node.value
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn push_front(&mut self, value: i32) {
    let old = self.head.take(); // aim at the old first node, THEN become first
    self.head = Some(Box::new(Node { value, next: old }));
}

fn pop_front(&mut self) -> Option<i32> {
    let node = self.head.take()?;
    self.head = node.next;
    Some(node.value)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (l *LinkedList) PushFront(value int) {
	l.head = &Node{value, l.head} // aim at the old first node, THEN become first
	if l.tail == nil {
		l.tail = l.head
	}
}

func (l *LinkedList) PopFront() (value int, ok bool) {
	if l.head == nil {
		return 0, false
	}
	node := l.head
	l.head = node.next
	if l.head == nil { // that was the only one
		l.tail = nil
	}
	return node.value, true
}
```

</div>
</div>

In Python the right-hand side, `Node(value, self.head)`, is worked out before `self.head` is changed, so the safe order of Step 3 comes for free on one line.

### Build 4: Push back

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def push_back(self, value: int) -> None:
    node = Node(value)
    if self.tail is None:
        self.head = node
    else:
        self.tail.next = node
    self.tail = node
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn push_back(&mut self, value: i32) {
    let mut link = &mut self.head;
    while let Some(node) = link {
        link = &mut node.next; // no tail arrow, so walk to the last one
    }
    *link = Some(Box::new(Node { value, next: None }));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (l *LinkedList) PushBack(value int) {
	node := &Node{value: value}
	if l.tail == nil {
		l.head = node
	} else {
		l.tail.next = node
	}
	l.tail = node
}
```

</div>
</div>

### Build 5: Insert where you are

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def insert_after(self, node: Node, value: int) -> Node:
    """Put a value behind a node that you hold, and return the new node."""
    node.next = Node(value, node.next)  # aim the newcomer first, then the 3
    if node is self.tail:
        self.tail = node.next
    return node.next
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Put a value behind a node that you hold, and return the new node.
fn insert_after(&mut self, value: i32) -> &mut Node {
    let rest = self.next.take(); // aim the newcomer first, then the 3
    self.next.insert(Box::new(Node { value, next: rest }))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// InsertAfter puts a value behind a node that you hold, and returns the new node.
func (l *LinkedList) InsertAfter(node *Node, value int) *Node {
	node.next = &Node{value, node.next} // aim the newcomer first, then the 3
	if node == l.tail {
		l.tail = node.next
	}
	return node.next
}
```

</div>
</div>

This is the cursor from the beginning of the page. You hold a node, and the new value goes behind it. Two arrows change, no loop is in sight, and it does not matter how long the list is. The function returns the new node, so the cursor can move on to it and the next value goes behind that one.

### Build 6: Delete a value

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def delete(self, value: int) -> bool:
    """Remove the first node holding `value`."""
    before, node = None, self.head
    while node is not None and node.value != value:
        before, node = node, node.next  # `before` follows one step behind
    if node is None:
        return False
    if before is None:
        self.head = node.next  # the arrow to change is `head` itself
    else:
        before.next = node.next
    if node is self.tail:
        self.tail = before
    return True
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Remove the first node holding `value`.
fn delete(&mut self, value: i32) -> bool {
    let mut link = &mut self.head; // the arrow we may have to change
    while link.as_ref().is_some_and(|node| node.value != value) {
        link = &mut link.as_mut().unwrap().next;
    }
    match link.take() {
        None => false,
        Some(node) => {
            *link = node.next; // the same line for the head and for the middle
            true
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Delete removes the first node holding value.
func (l *LinkedList) Delete(value int) bool {
	var before *Node
	node := l.head
	for node != nil && node.value != value {
		before, node = node, node.next // before follows one step behind
	}
	if node == nil {
		return false
	}
	if before == nil {
		l.head = node.next // the arrow to change is head itself
	} else {
		before.next = node.next
	}
	if node == l.tail {
		l.tail = before
	}
	return true
}
```

</div>
</div>

Compare the languages here. Python and Go carry `before` and need an `if` for the head. Rust carries `link`, the arrow itself, and has a single line for both cases. That is Step 5 in code.

### Build 7: Reverse

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def reverse(self) -> None:
    done, node = None, self.head
    self.tail = self.head
    while node is not None:
        rest = node.next  # save the way forward before cutting it
        node.next = done
        done, node = node, rest
    self.head = done
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn reverse(&mut self) {
    let mut done = None;
    let mut todo = self.head.take();
    while let Some(mut node) = todo {
        todo = node.next.take(); // save the way forward before cutting it
        node.next = done;
        done = Some(node);
    }
    self.head = done;
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (l *LinkedList) Reverse() {
	var done *Node
	node := l.head
	l.tail = l.head
	for node != nil {
		rest := node.next // save the way forward before cutting it
		node.next = done
		done, node = node, rest
	}
	l.head = done
}
```

</div>
</div>

### Build 8: Find the middle

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def middle(self) -> int | None:
    slow = fast = self.head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow.value if slow else None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn middle(&self) -> Option<i32> {
    let (mut slow, mut fast) = (&self.head, &self.head);
    while let Some(next) = fast.as_ref().and_then(|node| node.next.as_ref()) {
        slow = &slow.as_ref().unwrap().next;
        fast = &next.next;
    }
    slow.as_ref().map(|node| node.value)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (l *LinkedList) Middle() int {
	slow, fast := l.head, l.head
	for fast != nil && fast.next != nil {
		slow = slow.next
		fast = fast.next.next
	}
	return slow.value // panics on an empty list
}
```

</div>
</div>

With an even number of items there are two middles, and this version stops at the second. If you want the first, start `fast` one step ahead.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
xs = LinkedList()
for v in [3, 8, 5]:
    xs.push_back(v)
xs.push_front(1)
print("built:     ", xs.values())
print("middle:    ", xs.middle())
print("delete 8:  ", xs.delete(8), xs.values())
print("delete 1:  ", xs.delete(1), xs.values())
print("delete 9:  ", xs.delete(9), xs.values())
cursor = xs.find(3)  # one walk to get there
for v in [4, 6]:
    cursor = xs.insert_after(cursor, v)  # and then nothing moves
print("typed 4, 6:", xs.values())
xs.reverse()
print("reversed:  ", xs.values())
xs.push_back(7)
print("push_back: ", xs.values())
print("pop_front: ", xs.pop_front(), xs.values())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut xs = LinkedList::default();
for v in [3, 8, 5] {
    xs.push_back(v);
}
xs.push_front(1);
println!("built:      {:?}", xs.values());
println!("middle:     {}", xs.middle().unwrap());
println!("delete 8:   {} {:?}", yes(xs.delete(8)), xs.values());
println!("delete 1:   {} {:?}", yes(xs.delete(1)), xs.values());
println!("delete 9:   {} {:?}", yes(xs.delete(9)), xs.values());
let mut cursor = xs.find(3).unwrap(); // one walk to get there
for v in [4, 6] {
    cursor = cursor.insert_after(v); // and then nothing moves
}
println!("typed 4, 6: {:?}", xs.values());
xs.reverse();
println!("reversed:   {:?}", xs.values());
xs.push_back(7);
println!("push_back:  {:?}", xs.values());
println!("pop_front:  {} {:?}", xs.pop_front().unwrap(), xs.values());
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
xs := &LinkedList{}
for _, v := range []int{3, 8, 5} {
	xs.PushBack(v)
}
xs.PushFront(1)
fmt.Println("built:     ", xs.Values())
fmt.Println("middle:    ", xs.Middle())
fmt.Println("delete 8:  ", yes(xs.Delete(8)), xs.Values())
fmt.Println("delete 1:  ", yes(xs.Delete(1)), xs.Values())
fmt.Println("delete 9:  ", yes(xs.Delete(9)), xs.Values())
cursor := xs.Find(3) // one walk to get there
for _, v := range []int{4, 6} {
	cursor = xs.InsertAfter(cursor, v) // and then nothing moves
}
fmt.Println("typed 4, 6:", xs.Values())
xs.Reverse()
fmt.Println("reversed:  ", xs.Values())
xs.PushBack(7)
fmt.Println("push_back: ", xs.Values())
first, _ := xs.PopFront()
fmt.Println("pop_front: ", first, xs.Values())
```

</div>
</div>

```text
built:      [1, 3, 8, 5]
middle:     8
delete 8:   True [1, 3, 5]
delete 1:   True [3, 5]
delete 9:   False [3, 5]
typed 4, 6: [3, 4, 6, 5]
reversed:   [5, 6, 4, 3]
push_back:  [5, 6, 4, 3, 7]
pop_front:  5 [6, 4, 3, 7]
```

Look at the second-to-last line. A `push_back` right after a `reverse` lands at the correct end only if `reverse` fixed the tail.

**Break it on purpose.** These are the three classic mistakes.

**Break 1: forget the tail in `reverse`.** Delete the line that sets it.

```text
reversed:   [5, 6, 4, 3]
push_back:  [5, 7]
```

The reversed list itself looks perfect. The damage shows only at the next `push_back`, which hangs the 7 on the old last node, now the *first*, and cuts off everything after it. Bugs like this one get blamed on the wrong function.

**Break 2: flip the arrow before saving the way forward.** Swap the first two lines of the loop in `reverse`.

```text
reversed:   [3]
push_back:  [3, 7]
```

After one round, `rest` is what has been done and not what is left, so the walk stops at once. Everything after the first node is unreachable.

**Break 3: forget the tail in `delete`.** Remove the last `if`. In the example it changes nothing, since no deleted value was ever last. Now delete the 5 instead of the 8, and push a 4 to the back right after that: it is attached to a node that is no longer in the list, and it vanishes. **A test that never touches the ends of a list has not tested it.**

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("value", "next")

    def __init__(self, value: int, next: Node | None = None) -> None:
        self.value = value
        self.next = next


class LinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None
        self.tail: Node | None = None  # so that adding at the end needs no walk

    def push_front(self, value: int) -> None:
        self.head = Node(value, self.head)  # aim at the old first node, THEN become first
        if self.tail is None:
            self.tail = self.head

    def pop_front(self) -> int | None:
        if self.head is None:
            return None
        node = self.head
        self.head = node.next
        if self.head is None:  # that was the only one
            self.tail = None
        return node.value

    def push_back(self, value: int) -> None:
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def insert_after(self, node: Node, value: int) -> Node:
        """Put a value behind a node that you hold, and return the new node."""
        node.next = Node(value, node.next)  # aim the newcomer first, then the 3
        if node is self.tail:
            self.tail = node.next
        return node.next

    def delete(self, value: int) -> bool:
        """Remove the first node holding `value`."""
        before, node = None, self.head
        while node is not None and node.value != value:
            before, node = node, node.next  # `before` follows one step behind
        if node is None:
            return False
        if before is None:
            self.head = node.next  # the arrow to change is `head` itself
        else:
            before.next = node.next
        if node is self.tail:
            self.tail = before
        return True

    def reverse(self) -> None:
        done, node = None, self.head
        self.tail = self.head
        while node is not None:
            rest = node.next  # save the way forward before cutting it
            node.next = done
            done, node = node, rest
        self.head = done

    def middle(self) -> int | None:
        slow = fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow.value if slow else None

    def values(self) -> list[int]:
        out, node = [], self.head
        while node is not None:
            out.append(node.value)
            node = node.next
        return out

    def find(self, value: int) -> Node | None:
        node = self.head
        while node is not None and node.value != value:
            node = node.next
        return node


if __name__ == "__main__":
    xs = LinkedList()
    for v in [3, 8, 5]:
        xs.push_back(v)
    xs.push_front(1)
    print("built:     ", xs.values())
    print("middle:    ", xs.middle())
    print("delete 8:  ", xs.delete(8), xs.values())
    print("delete 1:  ", xs.delete(1), xs.values())
    print("delete 9:  ", xs.delete(9), xs.values())
    cursor = xs.find(3)  # one walk to get there
    for v in [4, 6]:
        cursor = xs.insert_after(cursor, v)  # and then nothing moves
    print("typed 4, 6:", xs.values())
    xs.reverse()
    print("reversed:  ", xs.values())
    xs.push_back(7)
    print("push_back: ", xs.values())
    print("pop_front: ", xs.pop_front(), xs.values())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Node {
    value: i32,
    next: Link,
}

type Link = Option<Box<Node>>; // an arrow: to a node, or to nothing

impl Node {
    /// Put a value behind a node that you hold, and return the new node.
    fn insert_after(&mut self, value: i32) -> &mut Node {
        let rest = self.next.take(); // aim the newcomer first, then the 3
        self.next.insert(Box::new(Node { value, next: rest }))
    }
}

#[derive(Default)]
struct LinkedList {
    head: Link, // each node owns the next, so there is no safe place for a tail arrow
}

impl LinkedList {
    fn push_front(&mut self, value: i32) {
        let old = self.head.take(); // aim at the old first node, THEN become first
        self.head = Some(Box::new(Node { value, next: old }));
    }

    fn pop_front(&mut self) -> Option<i32> {
        let node = self.head.take()?;
        self.head = node.next;
        Some(node.value)
    }

    fn push_back(&mut self, value: i32) {
        let mut link = &mut self.head;
        while let Some(node) = link {
            link = &mut node.next; // no tail arrow, so walk to the last one
        }
        *link = Some(Box::new(Node { value, next: None }));
    }

    /// Remove the first node holding `value`.
    fn delete(&mut self, value: i32) -> bool {
        let mut link = &mut self.head; // the arrow we may have to change
        while link.as_ref().is_some_and(|node| node.value != value) {
            link = &mut link.as_mut().unwrap().next;
        }
        match link.take() {
            None => false,
            Some(node) => {
                *link = node.next; // the same line for the head and for the middle
                true
            }
        }
    }

    fn reverse(&mut self) {
        let mut done = None;
        let mut todo = self.head.take();
        while let Some(mut node) = todo {
            todo = node.next.take(); // save the way forward before cutting it
            node.next = done;
            done = Some(node);
        }
        self.head = done;
    }

    fn middle(&self) -> Option<i32> {
        let (mut slow, mut fast) = (&self.head, &self.head);
        while let Some(next) = fast.as_ref().and_then(|node| node.next.as_ref()) {
            slow = &slow.as_ref().unwrap().next;
            fast = &next.next;
        }
        slow.as_ref().map(|node| node.value)
    }

    fn values(&self) -> Vec<i32> {
        std::iter::successors(self.head.as_deref(), |node| node.next.as_deref())
            .map(|node| node.value)
            .collect()
    }

    fn find(&mut self, value: i32) -> Option<&mut Node> {
        let mut node = self.head.as_deref_mut();
        while let Some(n) = node {
            if n.value == value {
                return Some(n);
            }
            node = n.next.as_deref_mut();
        }
        None
    }
}

// Freeing a node frees the next one from inside that call, and so on: a list
// of a million nodes would overflow the stack. Take the chain apart in a loop.
impl Drop for LinkedList {
    fn drop(&mut self) {
        while self.pop_front().is_some() {}
    }
}

fn main() {
    let mut xs = LinkedList::default();
    for v in [3, 8, 5] {
        xs.push_back(v);
    }
    xs.push_front(1);
    println!("built:      {:?}", xs.values());
    println!("middle:     {}", xs.middle().unwrap());
    println!("delete 8:   {} {:?}", yes(xs.delete(8)), xs.values());
    println!("delete 1:   {} {:?}", yes(xs.delete(1)), xs.values());
    println!("delete 9:   {} {:?}", yes(xs.delete(9)), xs.values());
    let mut cursor = xs.find(3).unwrap(); // one walk to get there
    for v in [4, 6] {
        cursor = cursor.insert_after(v); // and then nothing moves
    }
    println!("typed 4, 6: {:?}", xs.values());
    xs.reverse();
    println!("reversed:   {:?}", xs.values());
    xs.push_back(7);
    println!("push_back:  {:?}", xs.values());
    println!("pop_front:  {} {:?}", xs.pop_front().unwrap(), xs.values());
}

fn yes(b: bool) -> &'static str {
    ["False", "True"][b as usize]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Node struct {
	value int
	next  *Node
}

type LinkedList struct {
	head *Node
	tail *Node // so that adding at the end needs no walk
}

func (l *LinkedList) PushFront(value int) {
	l.head = &Node{value, l.head} // aim at the old first node, THEN become first
	if l.tail == nil {
		l.tail = l.head
	}
}

func (l *LinkedList) PopFront() (value int, ok bool) {
	if l.head == nil {
		return 0, false
	}
	node := l.head
	l.head = node.next
	if l.head == nil { // that was the only one
		l.tail = nil
	}
	return node.value, true
}

func (l *LinkedList) PushBack(value int) {
	node := &Node{value: value}
	if l.tail == nil {
		l.head = node
	} else {
		l.tail.next = node
	}
	l.tail = node
}

// InsertAfter puts a value behind a node that you hold, and returns the new node.
func (l *LinkedList) InsertAfter(node *Node, value int) *Node {
	node.next = &Node{value, node.next} // aim the newcomer first, then the 3
	if node == l.tail {
		l.tail = node.next
	}
	return node.next
}

// Delete removes the first node holding value.
func (l *LinkedList) Delete(value int) bool {
	var before *Node
	node := l.head
	for node != nil && node.value != value {
		before, node = node, node.next // before follows one step behind
	}
	if node == nil {
		return false
	}
	if before == nil {
		l.head = node.next // the arrow to change is head itself
	} else {
		before.next = node.next
	}
	if node == l.tail {
		l.tail = before
	}
	return true
}

func (l *LinkedList) Reverse() {
	var done *Node
	node := l.head
	l.tail = l.head
	for node != nil {
		rest := node.next // save the way forward before cutting it
		node.next = done
		done, node = node, rest
	}
	l.head = done
}

func (l *LinkedList) Middle() int {
	slow, fast := l.head, l.head
	for fast != nil && fast.next != nil {
		slow = slow.next
		fast = fast.next.next
	}
	return slow.value // panics on an empty list
}

func (l *LinkedList) Values() []int {
	var out []int
	for node := l.head; node != nil; node = node.next {
		out = append(out, node.value)
	}
	return out
}

func (l *LinkedList) Find(value int) *Node {
	node := l.head
	for node != nil && node.value != value {
		node = node.next
	}
	return node
}

func yes(b bool) string {
	if b {
		return "True"
	}
	return "False"
}

func main() {
	xs := &LinkedList{}
	for _, v := range []int{3, 8, 5} {
		xs.PushBack(v)
	}
	xs.PushFront(1)
	fmt.Println("built:     ", xs.Values())
	fmt.Println("middle:    ", xs.Middle())
	fmt.Println("delete 8:  ", yes(xs.Delete(8)), xs.Values())
	fmt.Println("delete 1:  ", yes(xs.Delete(1)), xs.Values())
	fmt.Println("delete 9:  ", yes(xs.Delete(9)), xs.Values())
	cursor := xs.Find(3) // one walk to get there
	for _, v := range []int{4, 6} {
		cursor = xs.InsertAfter(cursor, v) // and then nothing moves
	}
	fmt.Println("typed 4, 6:", xs.Values())
	xs.Reverse()
	fmt.Println("reversed:  ", xs.Values())
	xs.PushBack(7)
	fmt.Println("push_back: ", xs.Values())
	first, _ := xs.PopFront()
	fmt.Println("pop_front: ", first, xs.Values())
}
```

</div>
</div>

Notice the `Drop` in the Rust version. Without it, a long list crashes when it goes out of scope, because freeing the first box frees the next from inside, and so on, a million calls deep.

## In your standard library

None of the three languages gives you a singly linked list, and that tells you something. When people need one, it is usually as a part inside something else, and then it takes ten lines to write.

| | What there is instead |
| --- | --- |
| Python | `collections.deque`. Fast at both ends. Inside, it is a linked list of blocks that hold 64 items each. |
| Rust | `std::collections::LinkedList`, doubly linked. Its own documentation says that `Vec` or `VecDeque` is almost always better. |
| Go | `container/list`, doubly linked. |

## Put it to work

### Find a redirect loop

*A website has a table of redirects: `/old` goes to `/home`, `/home` goes to `/index`. Someone has created a loop by mistake. Given a starting page, does it ever arrive?*

There is no list here in the code, and there is one in the problem. **Anything with exactly one "next" is a linked list**: redirects, forwarding addresses, "duplicate of" links between bug reports. So the two walkers work on it unchanged.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def loops(redirects: dict[str, str], start: str) -> bool:
    slow = fast = start
    while fast in redirects and redirects[fast] in redirects:
        slow = redirects[slow]  # one step
        fast = redirects[redirects[fast]]  # two steps
        if slow == fast:
            return True
    return False  # the fast one reached a page that does not redirect


if __name__ == "__main__":
    redirects = {
        "/old": "/home",
        "/home": "/index",
        "/a": "/b",
        "/b": "/c",
        "/c": "/d",
        "/d": "/b",  # back into the middle, never past /a again
    }
    print("/old loops:", loops(redirects, "/old"))
    print("/a loops:", loops(redirects, "/a"))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn loops(redirects: &HashMap<&str, &str>, start: &str) -> bool {
    let next = |page: &str| redirects.get(page).copied();
    let (mut slow, mut fast) = (start, start);
    while let Some(two_on) = next(fast).and_then(next) {
        slow = redirects[slow]; // one step
        fast = two_on; // two steps
        if slow == fast {
            return true;
        }
    }
    false // the fast one reached a page that does not redirect
}

fn main() {
    let redirects = HashMap::from([
        ("/old", "/home"),
        ("/home", "/index"),
        ("/a", "/b"),
        ("/b", "/c"),
        ("/c", "/d"),
        ("/d", "/b"), // back into the middle, never past /a again
    ]);
    for start in ["/old", "/a"] {
        println!(
            "{start} loops: {}",
            if loops(&redirects, start) {
                "True"
            } else {
                "False"
            }
        );
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func loops(redirects map[string]string, start string) bool {
	slow, fast := start, start
	for {
		for range 2 { // the fast one takes two steps
			next, ok := redirects[fast]
			if !ok {
				return false // it reached a page that does not redirect
			}
			fast = next
		}
		slow = redirects[slow] // the slow one takes one
		if slow == fast {
			return true
		}
	}
}

func main() {
	redirects := map[string]string{
		"/old":  "/home",
		"/home": "/index",
		"/a":    "/b",
		"/b":    "/c",
		"/c":    "/d",
		"/d":    "/b", // back into the middle, never past /a again
	}
	for _, start := range []string{"/old", "/a"} {
		answer := "False"
		if loops(redirects, start) {
			answer = "True"
		}
		fmt.Printf("%s loops: %s\n", start, answer)
	}
}
```

</div>
</div>

```text
/old loops: False
/a loops: True
```

A set of pages already seen would also work, and costs memory for every page visited. The walkers cost two variables.

### Merge two sorted lists

*Two lists are each sorted. Join them into one sorted list without making any new nodes.*

Look at the two front nodes, take the smaller one, and repeat. The awkward part is the start, because there is no result yet to attach the first node to. So make a dummy node, attach everything to that, and throw it away at the end.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    def __init__(self, value: int, next: Node | None = None) -> None:
        self.value = value
        self.next = next


def merge(a: Node | None, b: Node | None) -> Node | None:
    dummy = last = Node(0)
    while a is not None and b is not None:
        if a.value <= b.value:  # on a tie take from `a`, so equal items keep their order
            last.next, a = a, a.next
        else:
            last.next, b = b, b.next
        last = last.next
    last.next = a if a is not None else b  # the rest is already sorted
    return dummy.next


if __name__ == "__main__":
    node = merge(Node(2, Node(5, Node(9))), Node(1, Node(5, Node(6, Node(12)))))
    while node is not None:
        print(node.value, end=" ")
        node = node.next
    print()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Node {
    value: i32,
    next: Link,
}

type Link = Option<Box<Node>>;

fn merge(mut a: Link, mut b: Link) -> Link {
    let mut head = None;
    let mut last = &mut head; // the arrow to fill in next, so no dummy is needed
    while let (Some(x), Some(y)) = (&a, &b) {
        // on a tie take from `a`, so equal items keep their order
        let from = if x.value <= y.value { &mut a } else { &mut b };
        let mut node = from.take().unwrap();
        *from = node.next.take();
        last = &mut last.insert(node).next;
    }
    *last = a.or(b); // the rest is already sorted
    head
}

fn list(values: &[i32]) -> Link {
    values
        .iter()
        .rev()
        .fold(None, |next, &value| Some(Box::new(Node { value, next })))
}

fn main() {
    let mut node = &merge(list(&[2, 5, 9]), list(&[1, 5, 6, 12]));
    while let Some(n) = node {
        print!("{} ", n.value);
        node = &n.next;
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
	value int
	next  *Node
}

func merge(a, b *Node) *Node {
	dummy := &Node{}
	last := dummy
	for a != nil && b != nil {
		if a.value <= b.value { // on a tie take from a, so equal items keep their order
			last.next, a = a, a.next
		} else {
			last.next, b = b, b.next
		}
		last = last.next
	}
	if a != nil { // the rest is already sorted
		last.next = a
	} else {
		last.next = b
	}
	return dummy.next
}

func main() {
	a := &Node{2, &Node{5, &Node{9, nil}}}
	b := &Node{1, &Node{5, &Node{6, &Node{12, nil}}}}
	for node := merge(a, b); node != nil; node = node.next {
		fmt.Print(node.value, " ")
	}
	fmt.Println()
}
```

</div>
</div>

```text
1 2 5 5 6 9 12 
```

When one list runs out, the other is attached whole with a single write, however long it is. This is the heart of merge sort on linked lists, which needs no spare array. (On arrays it does: see [Merge Sort](/algorithms/searching/merge-sort/).)

### Undo, by sharing

*A text editor keeps every version of a document so that you can undo. You undo twice, then type something new. Keep both histories.*

So far we have always changed arrows. What if we never do? A new version is a new node that points at the version before it. Nobody's arrow changes, so two versions can share everything that came before them.

```text
[Hello world!] → [Hello world] → [Hello] → none
                                    ↑
               [Hello everyone] ────┘
```

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)  # a node never changes, so anyone may share it
class Version:
    text: str
    before: Version | None = None


def history(v: Version | None) -> list[str]:
    out = []
    while v is not None:
        out.append(v.text)
        v = v.before
    return out


if __name__ == "__main__":
    v1 = Version("Hello")
    v2 = Version("Hello world", v1)
    v3 = Version("Hello world!", v2)
    other = Version("Hello everyone", v3.before.before)  # undo twice, then type again
    print(history(v3))
    print(history(other))
    print("same first version:", v2.before is other.before)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::rc::Rc;

struct Version {
    text: &'static str,
    before: Option<Rc<Version>>, // Rc counts how many versions share a node
}

fn version(text: &'static str, before: Option<&Rc<Version>>) -> Rc<Version> {
    Rc::new(Version {
        text,
        before: before.cloned(),
    }) // copies the arrow, not the text
}

fn history(v: &Version) -> Vec<&'static str> {
    std::iter::successors(Some(v), |v| v.before.as_deref())
        .map(|v| v.text)
        .collect()
}

fn main() {
    let v1 = version("Hello", None);
    let v2 = version("Hello world", Some(&v1));
    let v3 = version("Hello world!", Some(&v2));
    let undone_twice = v3.before.as_ref().and_then(|v| v.before.as_ref());
    let other = version("Hello everyone", undone_twice);
    println!("{:?}", history(&v3));
    println!("{:?}", history(&other));
    let same = Rc::ptr_eq(v2.before.as_ref().unwrap(), other.before.as_ref().unwrap());
    println!(
        "same first version: {}",
        if same { "True" } else { "False" }
    );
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

// Version is never changed after it is made, so anyone may share it.
type Version struct {
	text   string
	before *Version
}

func history(v *Version) string {
	var out []string
	for ; v != nil; v = v.before {
		out = append(out, v.text)
	}
	return "['" + strings.Join(out, "', '") + "']"
}

func main() {
	v1 := &Version{"Hello", nil}
	v2 := &Version{"Hello world", v1}
	v3 := &Version{"Hello world!", v2}
	other := &Version{"Hello everyone", v3.before.before} // undo twice, then type again
	fmt.Println(history(v3))
	fmt.Println(history(other))
	same := "False"
	if v2.before == other.before {
		same = "True"
	}
	fmt.Println("same first version:", same)
}
```

</div>
</div>

```text
['Hello world!', 'Hello world', 'Hello']
['Hello everyone', 'Hello']
same first version: True
```

Making a version costs one node, whatever the length of the history. A structure in which old versions stay valid after a change is called **persistent**, and this is the simplest one. Git works like this: a commit points at its parent, and two branches share all the commits before they split.

This only works in one direction. Many arrows can point *at* a node, but each node has just one arrow out. That is why sharing is easy at the tail and impossible at the head, and why a doubly linked list cannot do it at all.

## Where it is used

- **Inside hash tables.** When two keys land in the same slot, a common fix is a short list hanging off that slot: see [Hash Table](/data-structures/hashing/hash-table/). Java's `HashMap` does this.
- **Memory allocators.** The free blocks of memory are linked together, and the arrow is stored *inside the free block itself*. The list costs nothing, because the space is unused anyway.
- **Functional languages.** The basic list in Haskell, OCaml, Clojure and Lisp is a singly linked list that never changes, so sharing is always safe.
- **Version control and blockchains.** Every commit or block points at the one before.
- **Lock-free stacks.** Pushing changes one arrow, `head`. Processors can compare and swap a single address in one step, so many threads can push without a lock.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- You add and remove at the front only.
- You already hold the node next to where the change happens.
- Several lists should share the same ending.
- The things being linked already exist and must not move, so you only add an arrow to each.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- You read by position, search or sort.
- You mostly walk the whole thing. An array is many times faster.
- You remove from the back, or from the middle holding only the node itself.

</div>
</div>

## Drawbacks

- **Slow to walk.** A processor fetches memory in blocks and guesses that you will want the next one. Arrays make that guess right. Summing 5 million numbers in Rust took 7 ms in a `Vec`, 27 ms in a freshly built linked list whose nodes happened to lie in order, and 625 ms once the nodes were scattered. Same `O(n)`, and about 90 times slower.
- **More memory.** An arrow per item, plus the overhead of one allocation per item.
- **Easy to get wrong.** Every operation has edge cases at the empty list, the single item and the two ends.
- **No way back.** You cannot step to the previous item.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| A general list of things | [Dynamic array](/data-structures/foundations/dynamic-array/) | Faster to walk, to index and to add at the end. This is the default. |
| Last in, first out | [Stack](/data-structures/lists/stack/) on an array | The same `O(1)`, without an allocation per item. |
| Add at one end, remove at the other | [Ring buffer](/data-structures/lists/linked-list/circular-ring-buffer/) | A queue in one block of memory. |
| Remove an item from the middle, given only the item | [Doubly linked list](/data-structures/lists/linked-list/doubly/) | Each node knows the one before it. |
| Keep items sorted and find them fast | [Skip list](/data-structures/lists/skip-lists/) or a [balanced tree](/data-structures/trees/red-black-tree/) | `O(log n)` where a sorted list needs a walk. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "each one only knows the next one" | A treasure hunt, or a row of redirects. The chain is there already, and you follow it. |
| "several versions with the same past" | Several lists that share their ending. |
| "without a second list", and you are given nodes | You may only turn arrows round. |

**Change one sentence.** "Each runner knows who runs after them." That is this list. "Runners give up in the middle of the race, and the two around them must find each other." Now each one has to know the one *before* as well: a [doubly linked list](/data-structures/lists/linked-list/doubly/).

**The question that decides.** Do I always *hold* the node next to the change already? If you have to look for it first, the search costs far more than the arrow saves, and an array is better.

**You have met this before.** Merging two sorted lists comes back on [Merge Sort](/algorithms/searching/merge-sort/). There it uses places in an array, and here it uses arrows. The step in the middle is the same.

## Check yourself

<details class="check">
<summary>You run <code>head = Node(1)</code> and then <code>head.next = head</code>. What happened to the old list, and what do you have now?</summary>
<p>The old list is lost, because its only address was in <code>head</code>. What you have now is one node that points at itself, and any walk over it never ends.</p>
</details>

<details class="check">
<summary>Why does having a tail pointer not make <em>pop back</em> fast?</summary>
<p>After removing the last node, the tail has to point at the one before it. No arrow leads there from the last node, so you must walk from the head.</p>
</details>

<details class="check">
<summary>You hold a node in the middle, but not the one before it. Can you still delete its <em>value</em> in <code>O(1)</code>?</summary>
<p>Usually, with a trick: copy the next node's value into this one, then delete the next node, whose predecessor you do hold. It fails for the last node, and it breaks any other code that was holding a pointer to the next node.</p>
</details>

<details class="check">
<summary>In cycle detection, why does the fast walker take two steps and not three?</summary>
<p>With two steps, the gap closes by exactly one each turn, so it must hit zero. With three it closes by two, and could jump from one ahead to one behind. It turns out they still meet in the end, but the argument is harder and nothing is gained.</p>
</details>

<details class="check">
<summary>A program inserts each new item into its sorted position in a linked list. What does it cost to add <code>n</code> items?</summary>
<p><code>O(n²)</code>. Each insertion is two writes, after a walk of up to <code>n</code> steps to find the place.</p>
</details>

## Practice

The expected results are in brackets.

1. **Nth from the end.** Find the third-to-last item in one pass, without knowing the length. (in `1 2 3 4 5 6 7` it is the 5, and in `1 2` there is none)
2. **Remove duplicates** from a sorted list. (`1 1 2 3 3 3 5` becomes `1 2 3 5`)
3. **Palindrome.** Does the list read the same in both directions? *Use `O(1)` extra space.* (`1 2 3 2 1` and `1 2 2 1` do, `1 2 3 1` does not)
4. **Where does the loop start?** The two walkers tell you there is a loop. Find the node where it begins. (In `1 2 3 4 5 6`, let the 6 point back to the 3. The answer is 3.)
5. **Meeting point.** Two lists share a tail, like the two histories above. Find the first shared node. (Put 1 2 3 and 4 in front of the same two nodes 7 8. The answer is the node 7. Two separate lists with the same values share nothing.)
6. **Reverse in groups.** Reverse every block of `k` nodes: with `k = 2`, `1 → 2 → 3 → 4 → 5` becomes `2 → 1 → 4 → 3 → 5`. (With `k = 3`, `1 2 3 4 5 6 7 8` becomes `3 2 1 6 5 4 7 8`)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Two walkers at the same speed, one starting three steps ahead. When the first falls off the end, the second is in place.</p>
<p><strong>2.</strong> Equal values are neighbours. While the next node has the same value, go round it. Only move on when it differs.</p>
<p><strong>3.</strong> Find the middle, reverse the second half, and walk both halves together. Reverse it back afterwards if the list is not yours.</p>
<p><strong>4.</strong> After they meet, put one walker back at the head and move both one step at a time. They meet again at the start of the loop. To see why, write down how far each has walked. The fast one has gone twice as far as the slow one, and the difference is a whole number of rounds. So <strong>the slow one itself has walked a whole number of rounds</strong>, counted from the head. Now let another walker start at the head while the slow one goes on. The slow one is always a whole number of rounds ahead, which means in the same place as soon as both are in the loop. The first such place is where the loop starts.</p>
<p><strong>5.</strong> Measure both lengths, move ahead in the longer list by the difference, then walk together until the two nodes are the same node (not just equal values).</p>
<p><strong>6.</strong> Put a dummy in front. For each group, check that <code>k</code> nodes remain, reverse them with the loop you have, and reconnect both ends of the group before moving on.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from __future__ import annotations


class Node:
    def __init__(self, value: int, next: Node | None = None) -> None:
        self.value = value
        self.next = next


def chain(values: list[int], tail: Node | None = None) -> Node | None:
    for value in reversed(values):
        tail = Node(value, tail)
    return tail


def values(node: Node | None) -> list[int]:
    out = []
    while node is not None:
        out.append(node.value)
        node = node.next
    return out


def turn_round(node: Node | None) -> Node | None:  # the loop from the page
    done = None
    while node is not None:
        rest = node.next
        node.next = done
        done, node = node, rest
    return done


def from_the_end(head: Node | None, n: int) -> Node | None:  # 1. n steps ahead
    ahead = head
    for _ in range(n):
        if ahead is None:
            return None  # the list is too short
        ahead = ahead.next
    while ahead is not None:
        head, ahead = head.next, ahead.next
    return head


def without_doubles(head: Node | None) -> None:  # 2. go round equal neighbours
    node = head
    while node is not None and node.next is not None:
        if node.next.value == node.value:
            # stay here: the next one may be equal too
            node.next = node.next.next
        else:
            node = node.next


def is_palindrome(head: Node | None) -> bool:  # 3. compare with the turned half
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow, fast = slow.next, fast.next.next
    second = back = turn_round(slow)
    same = True
    while second is not None:
        same = same and head.value == second.value
        head, second = head.next, second.next
    turn_round(back)  # leave the list as you found it
    return same


def loop_start(head: Node | None) -> Node | None:  # 4. meet, then start again
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            while head is not slow:
                head, slow = head.next, slow.next
            return head
    return None


def length(node: Node | None) -> int:
    return len(values(node))


# 5. same rest
def meeting_point(a: Node | None, b: Node | None) -> Node | None:
    longer, shorter = (a, b) if length(a) >= length(b) else (b, a)
    for _ in range(length(longer) - length(shorter)):
        longer = longer.next
    while longer is not shorter:  # `is`, and not equal values
        longer, shorter = longer.next, shorter.next
    return longer  # None if they share nothing


# 6. one block at a time
def in_groups(head: Node | None, k: int) -> Node | None:
    dummy = Node(0, head)
    before = dummy
    while True:
        end = before
        for _ in range(k):
            end = end.next
            if end is None:
                return dummy.next  # fewer than k are left, and they stay
        first, rest = before.next, end.next
        end.next = None  # cut the block out
        before.next = turn_round(first)
        first.next = rest  # the first one is the last one now
        before = first


if __name__ == "__main__":
    print(from_the_end(chain([1, 2, 3, 4, 5, 6, 7]), 3).value, end=" ")
    print(from_the_end(chain([1, 2]), 3))
    doubles = chain([1, 1, 2, 3, 3, 3, 5])
    without_doubles(doubles)
    print(values(doubles))
    for test in ([1, 2, 3, 2, 1], [1, 2, 2, 1], [1, 2, 3, 1]):
        print(is_palindrome(chain(test)), end=" ")
    print()
    ring = chain([1, 2, 3, 4, 5, 6])
    ring.next.next.next.next.next.next = ring.next.next
    print(loop_start(ring).value)
    shared = chain([7, 8])
    a, b = chain([1, 2, 3], shared), chain([4], shared)
    print(meeting_point(a, b).value, end=" ")
    print(meeting_point(chain([7, 8]), chain([7, 8])))
    print(values(in_groups(chain([1, 2, 3, 4, 5]), 2)), end=" ")
    print(values(in_groups(chain([1, 2, 3, 4, 5, 6, 7, 8]), 3)))
```

</details>
