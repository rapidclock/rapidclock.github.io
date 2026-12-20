---
title: Singly Linked List
description: A chain of nodes where each one points to the next. Adding or removing at the front is instant, but finding anything means walking from the start.
level: Beginner
time: 15 min
next:
  - /data-structures/lists/linked-list/doubly/
  - /data-structures/lists/linked-list/circular-ring-buffer/
  - /data-structures/trees/binary-tree/
---

## The problem

An array stores its items side by side in one block of memory. That makes "give me item 500" instant: the computer multiplies 500 by the item size and jumps there. But it makes "insert something at the front" expensive, because every existing item has to shuffle one slot to the right. With a million items, that is a million moves.

Sometimes you mostly add and remove at one end, or you already hold a reference to the spot where the change happens, and you rarely need item number 500. For that pattern, paying to keep everything contiguous is wasted work.

A linked list stops keeping items next to each other. Each item lives wherever memory happens to be free, and carries a note saying where the next one is.

## Building the idea

### Step 1: A node is a value plus a pointer

The building block is a **node**: a small object with two fields, the value and a reference (`next`) to another node. The last node's `next` is null, which marks the end.

### Step 2: The list only remembers the start

The list object itself holds a single pointer, `head`, to the first node. Everything else is reached by following `next` pointers one hop at a time. Many implementations also keep a `tail` pointer to the last node so they can append without walking, and a `size` counter so they don't have to count.

### Step 3: Changes are pointer rewiring

To add a node at the front, you create it, point its `next` at the current head, then move `head` to the new node. No existing node moves in memory. It costs the same whether the list has two items or two billion.

To remove a node, you make the node *before* it point to the node *after* it. The removed node is no longer reachable, so the garbage collector (or your `free`) reclaims it. Notice the catch: you need the node before. In a singly linked list you can only walk forwards, so getting to "the one before" usually means walking from the head.

### Step 4: Accept that indexing is a walk

There is no formula to find node number 500. You start at head and follow 499 pointers. That is the price paid for cheap insertion, and it is the reason linked lists are less common in everyday code than you might expect.

## Try it yourself

{% include viz.html type="linked-list" %}

Worth trying:

1. **Push front** a few times. Each one is the same three steps, no matter how long the list gets.
2. **Find** a value near the end, then one that isn't there. Count the hops.
3. **Delete** a value in the middle. The node before it is what changes.
4. **Reverse**. Watch why `nxt` has to be saved before the arrow is flipped.
5. **Pop back**. Even with a tail pointer, you still walk to find the node before the tail. Compare this with the [doubly linked list]({{ '/data-structures/lists/linked-list/doubly/' | relative_url }}).

## Operations and their cost

| Operation | Time | Notes |
| --- | --- | --- |
| Push or pop at the front | `O(1)` | Only `head` changes. |
| Push at the back | `O(1)` with a tail pointer | `O(n)` without one. |
| Pop at the back | `O(n)` | You must find the second-to-last node. |
| Insert or delete after a node you hold | `O(1)` | Rewire two pointers. |
| Find by value or by position | `O(n)` | Walk from the head. |
| Reverse | `O(n)`, `O(1)` extra space | One pass with three pointers. |

Space is `O(n)`, but each node also stores a pointer (8 bytes on a 64-bit machine) and usually allocator overhead, so a list of small integers can use several times the memory of an array.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Node:
    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def push_front(self, value):
        self.head = Node(value, self.head)
        if self.tail is None:
            self.tail = self.head
        self.size += 1

    def push_back(self, value):
        node = Node(value)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def pop_front(self):
        if self.head is None:
            raise IndexError("pop from empty list")
        node = self.head
        self.head = node.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return node.value

    def delete(self, value):
        """Remove the first node holding value. Returns True if found."""
        prev, cur = None, self.head
        while cur is not None and cur.value != value:
            prev, cur = cur, cur.next
        if cur is None:
            return False
        if prev is None:
            self.head = cur.next
        else:
            prev.next = cur.next
        if cur is self.tail:
            self.tail = prev
        self.size -= 1
        return True

    def reverse(self):
        prev, cur = None, self.head
        self.tail = self.head
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev, cur = cur, nxt
        self.head = prev

    def __iter__(self):
        cur = self.head
        while cur is not None:
            yield cur.value
            cur = cur.next


if __name__ == "__main__":
    xs = SinglyLinkedList()
    for v in (3, 8, 5):
        xs.push_back(v)
    xs.push_front(1)
    xs.delete(8)
    xs.reverse()
    print(list(xs), "size", xs.size)  # [5, 3, 1] size 3
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

Safe Rust makes a singly linked list with `Option<Box<Node>>` straightforward as long as you only work at the front. A tail pointer would need shared ownership or `unsafe`, so this version leaves it out, which is also what most Rust stack-like lists do.

```rust
struct Node<T> {
    value: T,
    next: Option<Box<Node<T>>>,
}

pub struct List<T> {
    head: Option<Box<Node<T>>>,
    len: usize,
}

impl<T: PartialEq> List<T> {
    pub fn new() -> Self {
        List { head: None, len: 0 }
    }

    pub fn push_front(&mut self, value: T) {
        let old = self.head.take();
        self.head = Some(Box::new(Node { value, next: old }));
        self.len += 1;
    }

    pub fn pop_front(&mut self) -> Option<T> {
        self.head.take().map(|node| {
            self.head = node.next;
            self.len -= 1;
            node.value
        })
    }

    /// Remove the first node holding `value`.
    pub fn delete(&mut self, value: &T) -> bool {
        // `link` is the pointer we may need to rewrite: head, or some node's next.
        let mut link = &mut self.head;
        loop {
            match link {
                None => return false,
                Some(node) if node.value == *value => {
                    *link = node.next.take();
                    self.len -= 1;
                    return true;
                }
                Some(node) => link = &mut node.next,
            }
        }
    }

    pub fn reverse(&mut self) {
        let mut prev: Option<Box<Node<T>>> = None;
        let mut cur = self.head.take();
        while let Some(mut node) = cur {
            cur = node.next.take();
            node.next = prev;
            prev = Some(node);
        }
        self.head = prev;
    }

    pub fn iter(&self) -> impl Iterator<Item = &T> {
        let mut cur = self.head.as_deref();
        std::iter::from_fn(move || {
            let node = cur?;
            cur = node.next.as_deref();
            Some(&node.value)
        })
    }
}

fn main() {
    let mut xs = List::new();
    for v in [5, 8, 3, 1] {
        xs.push_front(v);
    }
    xs.delete(&8);
    xs.reverse();
    let items: Vec<_> = xs.iter().collect();
    println!("{:?} len {}", items, xs.len); // [5, 3, 1] len 3
    println!("{:?}", xs.pop_front()); // Some(5)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type node[T comparable] struct {
	value T
	next  *node[T]
}

type List[T comparable] struct {
	head, tail *node[T]
	size       int
}

func (l *List[T]) PushFront(v T) {
	l.head = &node[T]{value: v, next: l.head}
	if l.tail == nil {
		l.tail = l.head
	}
	l.size++
}

func (l *List[T]) PushBack(v T) {
	n := &node[T]{value: v}
	if l.tail == nil {
		l.head, l.tail = n, n
	} else {
		l.tail.next = n
		l.tail = n
	}
	l.size++
}

func (l *List[T]) Delete(v T) bool {
	var prev *node[T]
	cur := l.head
	for cur != nil && cur.value != v {
		prev, cur = cur, cur.next
	}
	if cur == nil {
		return false
	}
	if prev == nil {
		l.head = cur.next
	} else {
		prev.next = cur.next
	}
	if cur == l.tail {
		l.tail = prev
	}
	l.size--
	return true
}

func (l *List[T]) Reverse() {
	var prev *node[T]
	cur := l.head
	l.tail = l.head
	for cur != nil {
		next := cur.next
		cur.next = prev
		prev, cur = cur, next
	}
	l.head = prev
}

func (l *List[T]) Values() []T {
	var out []T
	for n := l.head; n != nil; n = n.next {
		out = append(out, n.value)
	}
	return out
}

func main() {
	var xs List[int]
	for _, v := range []int{3, 8, 5} {
		xs.PushBack(v)
	}
	xs.PushFront(1)
	xs.Delete(8)
	xs.Reverse()
	fmt.Println(xs.Values(), "size", xs.size) // [5 3 1] size 3
}
```

</div>
</div>

### Mistakes that bite

- **Losing the rest of the list.** If you write `cur.next = prev` before saving `cur.next`, everything after `cur` is gone. Always save the next pointer first.
- **Forgetting the tail.** When you delete the last node or reverse the list, the tail pointer must be updated too. Stale tails cause appends to vanish into nodes that are no longer in the list.
- **The empty and one-node cases.** Most bugs live here. Test pushing onto an empty list, deleting the only node, and reversing a single node.
- **Accidental cycles.** Pointing a node's `next` at an earlier node creates a loop, and any traversal then runs forever. If cycles are possible, Floyd's tortoise-and-hare check finds them in `O(n)` time and `O(1)` space.

## Where it is used

- **The Linux kernel and other C systems.** The kernel's `list_head` and `hlist` (whose bucket heads hold a single pointer to keep hash tables small) thread lists through structs that already exist, so adding an item to a list allocates nothing.
- **Hash table buckets.** Classic separate-chaining hash tables, including Java's `HashMap` before a bucket grows large, keep colliding entries in a short singly linked list.
- **Immutable lists in functional languages.** Lisp, Haskell, Elixir and Scala lists are singly linked. Prepending creates a new head that *shares* the entire old list, so many versions of a list can coexist cheaply.
- **Free lists in memory allocators.** Allocators keep unused blocks chained through their own first bytes. Allocating pops the head; freeing pushes onto it.
- **Lock-free stacks.** A stack that only touches the head can be updated with a single compare-and-swap, which makes the singly linked list a standard base for concurrent stacks (the Treiber stack).

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- You add and remove at the front (a stack) and never index.
- You need many lists to share a common tail (persistent data).
- Items are already allocated and you want to chain them without copying (intrusive lists).
- You must guarantee `O(1)` insertion with no occasional resize spike.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- You read by position, or search by value often.
- You iterate over everything frequently and speed matters.
- You need to remove from the back, or from the middle without already holding the previous node.
- Memory is tight and the values are small.

</div>
</div>

## Drawbacks

- **Slow to traverse in practice.** Nodes are scattered across memory, so each hop is likely a cache miss. Iterating a linked list can be 10 times slower or worse than iterating an array of the same length, even though both are `O(n)`.
- **Memory overhead.** A pointer plus allocator bookkeeping per item. For an `int`, the overhead can be several times the data.
- **No random access and no backwards movement.** Many algorithms, such as binary search, simply don't work.
- **Allocation per insert.** Every push calls the allocator, which can dominate the cost in garbage-collected languages.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| A general-purpose sequence | Dynamic array (`list`, `Vec`, slice) | Contiguous memory is far faster to iterate, and amortized append is `O(1)`. This is the right default. |
| Fast add and remove at both ends | Ring-buffer deque (`collections.deque`, `VecDeque`) | `O(1)` at both ends with array-like cache behavior. See [ring buffers][circular-ring-buffer]. |
| Removing from the middle or back given a node | [Doubly linked list][doubly] | The `prev` pointer makes those `O(1)`. |
| Sorted order with fast search | [Skip list][skip-lists] or [balanced BST][red-black-tree] | `O(log n)` search instead of `O(n)`. |
| A stack | Dynamic array | Push and pop at the end are `O(1)` and much more cache friendly. |

## Check yourself

<details class="check">
<summary>Why is deleting a node <code>O(1)</code> "if you already have the previous node", but <code>O(n)</code> otherwise?</summary>
<p>The change happens in the previous node's <code>next</code> field. Rewriting it is constant time. Finding that previous node in a singly linked list means walking from the head.</p>
</details>

<details class="check">
<summary>You keep a tail pointer. Does that make <code>pop_back</code> fast?</summary>
<p>No. The tail tells you which node to remove, but you still need the node before it to set its <code>next</code> to null, and only a walk from the head finds that.</p>
</details>

<details class="check">
<summary>How do you find the middle node in one pass?</summary>
<p>Move two pointers from the head: one by one step, one by two steps. When the fast one reaches the end, the slow one is in the middle.</p>
</details>

[circular-ring-buffer]: <{{ '/data-structures/lists/linked-list/circular-ring-buffer/' | relative_url }}>
[doubly]: <{{ '/data-structures/lists/linked-list/doubly/' | relative_url }}>
[skip-lists]: <{{ '/data-structures/lists/skip-lists/' | relative_url }}>
[red-black-tree]: <{{ '/data-structures/trees/red-black-tree/' | relative_url }}>
