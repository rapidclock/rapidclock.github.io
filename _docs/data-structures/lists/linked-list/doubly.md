---
title: Doubly Linked List
description: A linked list where every node also points back to the one before it. That extra pointer makes removing any node you are holding an O(1) operation, which is exactly what LRU caches need.
level: Beginner
time: 14 min
prereqs:
  - /data-structures/lists/linked-list/singly/
next:
  - /data-structures/lists/linked-list/circular-ring-buffer/
  - /data-structures/lists/skip-lists/
---

## The problem

The [singly linked list]({{ '/data-structures/lists/linked-list/singly/' | relative_url }}) has one awkward gap. To remove a node, you must change the node *before* it, and the only way to find that node is to walk from the head. So even when you are holding a reference to the exact node you want gone, removal costs `O(n)`.

That gap matters more than it sounds. Picture a cache that keeps recently used items in order. Every time an item is used, it must jump from wherever it is to the front. You can find the item instantly through a hash map, but you still have to unhook it from the middle of the list. A walk on every cache hit would defeat the point of having a cache.

## Building the idea

### Step 1: Add a pointer backwards

Give each node a second pointer, `prev`, aimed at the node before it. The head's `prev` is null, just as the tail's `next` is null. Now every node can see both neighbors.

### Step 2: Unlinking becomes local

To remove node `x`, you no longer need to search. Its neighbors are `x.prev` and `x.next`, so:

1. Point `x.prev.next` at `x.next`.
2. Point `x.next.prev` at `x.prev`.

Two pointer writes, regardless of the list's length. If `x` was the head or tail, update `head` or `tail` instead of the missing neighbor.

### Step 3: Both ends are symmetric

With a tail pointer and `prev` links, popping from the back is as cheap as popping from the front. The list now works as a stack, a queue, or a double-ended queue.

### Step 4 (optional): Use a sentinel to delete the special cases

Most bugs in linked list code are about the first and last node. A common trick is a single dummy node, the **sentinel**, that sits before the head and after the tail, making the list circular. Every real node then always has a non-null `prev` and `next`, and insert and delete need no `if` statements. Python's `OrderedDict` and the Linux kernel's `list_head` both use this design. The Python example below does too.

## Try it yourself

{% include viz.html type="linked-list" variant="doubly" title="Doubly linked list playground" %}

Worth trying:

1. **Delete** a node in the middle. Both neighbors are rewired, and there is no search for the previous node.
2. **Pop back** and compare it with the same button on the [singly linked list]({{ '/data-structures/lists/linked-list/singly/' | relative_url }}#try-it-yourself). That difference is the whole reason this structure exists.
3. **Push front** on an empty list, then delete that only node. Both `head` and `tail` have to change.

## Operations and their cost

| Operation | Time | Notes |
| --- | --- | --- |
| Push or pop at either end | `O(1)` | Uses `head` or `tail`. |
| Remove a node you hold a reference to | `O(1)` | Rewire the two neighbors. |
| Insert before or after a node you hold | `O(1)` | Four pointer writes. |
| Find by value or position | `O(n)` | Still a walk. You can start from whichever end is closer to a known index. |

Each node carries two pointers, so the per-item overhead is about double that of a singly linked list.

## Implementation

The examples build the classic pairing: a hash map for `O(1)` lookup plus a doubly linked list for `O(1)` reordering. Together they form an **LRU cache**, the single most common reason to write a doubly linked list by hand.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key, self.value = key, value
        self.prev = self.next = self  # a lone node is a circle of one


class LRUCache:
    """Least-recently-used cache: a dict for lookup, a circular list for order."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.map = {}
        self.root = Node()  # sentinel: root.next is newest, root.prev is oldest

    def _unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _push_front(self, node):
        node.prev, node.next = self.root, self.root.next
        self.root.next.prev = node
        self.root.next = node

    def get(self, key):
        node = self.map.get(key)
        if node is None:
            return None
        self._unlink(node)      # O(1): no search for the previous node
        self._push_front(node)  # mark as most recently used
        return node.value

    def put(self, key, value):
        if key in self.map:
            node = self.map[key]
            node.value = value
            self._unlink(node)
        else:
            if len(self.map) == self.capacity:
                oldest = self.root.prev
                self._unlink(oldest)
                del self.map[oldest.key]
            node = Node(key, value)
            self.map[key] = node
        self._push_front(node)

    def keys_newest_first(self):
        out, cur = [], self.root.next
        while cur is not self.root:
            out.append(cur.key)
            cur = cur.next
        return out


if __name__ == "__main__":
    cache = LRUCache(3)
    for k in "abc":
        cache.put(k, k.upper())
    cache.get("a")          # a becomes newest
    cache.put("d", "D")     # evicts b, the least recently used
    print(cache.keys_newest_first())  # ['d', 'a', 'c']
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

Two-way pointers clash with Rust's ownership rules, so idiomatic Rust stores nodes in a `Vec` and links them by index. This "arena" approach is safe, fast, and is how most Rust graph and list crates work internally.

```rust
use std::collections::HashMap;

const NIL: usize = usize::MAX;

struct Node {
    key: String,
    value: i32,
    prev: usize,
    next: usize,
}

struct LruCache {
    capacity: usize,
    map: HashMap<String, usize>,
    nodes: Vec<Node>,
    head: usize, // newest
    tail: usize, // oldest
}

impl LruCache {
    fn new(capacity: usize) -> Self {
        LruCache { capacity, map: HashMap::new(), nodes: Vec::new(), head: NIL, tail: NIL }
    }

    fn unlink(&mut self, i: usize) {
        let (p, n) = (self.nodes[i].prev, self.nodes[i].next);
        if p != NIL { self.nodes[p].next = n } else { self.head = n }
        if n != NIL { self.nodes[n].prev = p } else { self.tail = p }
    }

    fn push_front(&mut self, i: usize) {
        self.nodes[i].prev = NIL;
        self.nodes[i].next = self.head;
        if self.head != NIL { self.nodes[self.head].prev = i } else { self.tail = i }
        self.head = i;
    }

    fn get(&mut self, key: &str) -> Option<i32> {
        let i = *self.map.get(key)?;
        self.unlink(i);
        self.push_front(i);
        Some(self.nodes[i].value)
    }

    fn put(&mut self, key: &str, value: i32) {
        if let Some(&i) = self.map.get(key) {
            self.nodes[i].value = value;
            self.unlink(i);
            self.push_front(i);
            return;
        }
        let i = if self.map.len() == self.capacity {
            // Reuse the oldest node's slot.
            let old = self.tail;
            self.unlink(old);
            self.map.remove(&self.nodes[old].key);
            self.nodes[old].key = key.to_string();
            self.nodes[old].value = value;
            old
        } else {
            self.nodes.push(Node { key: key.to_string(), value, prev: NIL, next: NIL });
            self.nodes.len() - 1
        };
        self.map.insert(key.to_string(), i);
        self.push_front(i);
    }

    fn keys_newest_first(&self) -> Vec<&str> {
        let mut out = Vec::new();
        let mut cur = self.head;
        while cur != NIL {
            out.push(self.nodes[cur].key.as_str());
            cur = self.nodes[cur].next;
        }
        out
    }
}

fn main() {
    let mut cache = LruCache::new(3);
    cache.put("a", 1);
    cache.put("b", 2);
    cache.put("c", 3);
    cache.get("a");
    cache.put("d", 4); // evicts b
    println!("{:?}", cache.keys_newest_first()); // ["d", "a", "c"]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

Go ships a doubly linked list in `container/list`, with a sentinel root just like the Python version. You keep the `*list.Element` in a map and call `MoveToFront` and `Remove`, both `O(1)`.

```go
package main

import (
	"container/list"
	"fmt"
)

type entry struct {
	key   string
	value int
}

type LRUCache struct {
	capacity int
	order    *list.List // front = newest
	items    map[string]*list.Element
}

func NewLRU(capacity int) *LRUCache {
	return &LRUCache{capacity: capacity, order: list.New(), items: map[string]*list.Element{}}
}

func (c *LRUCache) Get(key string) (int, bool) {
	el, ok := c.items[key]
	if !ok {
		return 0, false
	}
	c.order.MoveToFront(el) // O(1) thanks to prev pointers
	return el.Value.(*entry).value, true
}

func (c *LRUCache) Put(key string, value int) {
	if el, ok := c.items[key]; ok {
		el.Value.(*entry).value = value
		c.order.MoveToFront(el)
		return
	}
	if c.order.Len() == c.capacity {
		oldest := c.order.Back()
		c.order.Remove(oldest)
		delete(c.items, oldest.Value.(*entry).key)
	}
	c.items[key] = c.order.PushFront(&entry{key, value})
}

func (c *LRUCache) KeysNewestFirst() []string {
	var out []string
	for el := c.order.Front(); el != nil; el = el.Next() {
		out = append(out, el.Value.(*entry).key)
	}
	return out
}

func main() {
	c := NewLRU(3)
	c.Put("a", 1)
	c.Put("b", 2)
	c.Put("c", 3)
	c.Get("a")
	c.Put("d", 4) // evicts b
	fmt.Println(c.KeysNewestFirst()) // [d a c]
}
```

</div>
</div>

### Mistakes that bite

- **Updating one direction only.** Every insert or delete must fix both `next` and `prev`. Forget one and the list looks fine walking forwards but is broken walking backwards, which can hide for a long time.
- **Order of writes during insert.** When inserting `x` after `a`, set `x.next = a.next` and `x.prev = a` *before* changing `a.next`, or you lose the reference to `a`'s old neighbor.
- **Dangling references after removal.** If code elsewhere still holds the removed node, it can still follow its stale pointers. Clear them, or make sure nothing outside keeps the node.

## Where it is used

- **LRU caches everywhere.** Python's `functools.lru_cache`, Memcached's item lists, database buffer pools, and CDN edge caches all use the hash-map-plus-doubly-linked-list pairing shown above.
- **Ordered dictionaries.** Python's `OrderedDict` keeps a doubly linked list of keys so that `move_to_end` and deletions are `O(1)`.
- **Operating system kernels.** Linux's `list_head` is a circular doubly linked list embedded in structs for processes, open files, timers and more. Removing a process from a run queue is two pointer writes.
- **Editors and undo history.** Browser back and forward history and some text editors' line lists move in both directions.
- **Deques in some standard libraries.** Java's `LinkedList` implements `Deque` this way, though `ArrayDeque` is usually faster.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- You hold references to nodes (usually via a hash map) and need to remove or move them in `O(1)`.
- You need to walk forwards and backwards.
- You splice whole chains between lists without copying.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- You only push and pop at the ends. A ring-buffer deque is faster and smaller.
- You search by value or index.
- Memory per item matters. Two pointers per node add up.

</div>
</div>

## Drawbacks

- **Twice the pointer overhead** of a singly linked list, on top of allocator overhead per node.
- **Poor cache behavior.** Like every pointer-chasing structure, iteration is much slower than over an array.
- **More invariants to keep correct.** Every operation touches more pointers, so there are more ways to get one wrong.
- **Hard in languages with strict ownership.** Rust needs indexes, `Rc<RefCell<…>>`, or `unsafe` to express two-way links.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| A queue or deque | Ring buffer (`collections.deque`, `VecDeque`, `ArrayDeque`) | Same `O(1)` ends, contiguous memory, no per-item allocation. |
| Only forward traversal and front operations | [Singly linked list][singly] | Half the pointers. |
| An LRU-like cache without writing it | Library caches (`functools.lru_cache`, `lru` crate, `hashicorp/golang-lru`) | Correct, tested, and often sharded for concurrency. |
| Sorted order with fast search | [Skip list][skip-lists] or [balanced tree][red-black-tree] | `O(log n)` search, still supports ordered walking. |
| Lots of inserts in the middle of a long text | Gap buffer or rope | Used by text editors; better cache behavior and fast indexed access. |

## Check yourself

<details class="check">
<summary>An LRU cache uses a hash map from key to node. Why not a hash map from key to index in an array?</summary>
<p>Moving an item to the front of an array shifts every item in between, which is <code>O(n)</code>, and invalidates the stored indexes. A linked list moves it with a few pointer writes and every other node stays where it is.</p>
</details>

<details class="check">
<summary>How many pointer writes does it take to remove a middle node?</summary>
<p>Two: the previous node's <code>next</code> and the following node's <code>prev</code>. Clearing the removed node's own pointers is optional tidying.</p>
</details>

<details class="check">
<summary>What does a sentinel node buy you?</summary>
<p>It guarantees every real node has a non-null neighbor on both sides, so insert and delete need no special cases for the head, tail, or an empty list.</p>
</details>

[singly]: <{{ '/data-structures/lists/linked-list/singly/' | relative_url }}>
[skip-lists]: <{{ '/data-structures/lists/skip-lists/' | relative_url }}>
[red-black-tree]: <{{ '/data-structures/trees/red-black-tree/' | relative_url }}>
