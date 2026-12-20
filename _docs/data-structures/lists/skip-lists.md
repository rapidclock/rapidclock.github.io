---
title: Skip List
description: A sorted linked list with randomly built express lanes on top. It searches, inserts and deletes in O(log n) on average, with code far simpler than a balanced tree.
level: Intermediate
time: 16 min
prereqs:
  - /data-structures/lists/linked-list/singly/
next:
  - /data-structures/trees/binary-search-tree/
  - /data-structures/trees/red-black-tree/
---

## The problem

A sorted linked list is easy to insert into once you know where the new item goes. The trouble is finding that spot. You can't binary search a linked list, because there is no way to jump to the middle, so every search walks from the front: `O(n)`.

[Balanced search trees]({{ '/data-structures/trees/red-black-tree/' | relative_url }}) solve this with `O(log n)` search, but their rebalancing rules are notoriously fiddly to implement, and harder still to make safe for many threads at once.

A skip list keeps the friendly linked list and adds a way to skip ahead.

## Building the idea

### Step 1: Think of an express train

A local train stops at every station. An express train stops at every few. To reach a far station you ride the express as far as you can without overshooting, then switch to the local for the last few stops.

### Step 2: Stack lists on top of each other

Level 0 is an ordinary sorted linked list containing every item. Level 1 contains roughly every second item, level 2 every fourth, and so on. Each item is a "tower": a node with one `next` pointer per level it appears on. A special head tower sits before everything at full height.

### Step 3: Search top-down

Start at the head on the highest level. Look at the next node on this level:

- If its key is smaller than the one you want, move right.
- Otherwise, moving right would overshoot, so drop down one level.

When you drop below level 0, the next node at level 0 is either your target or proves it is missing. Each level roughly halves the remaining distance, so search takes about `log2(n)` levels with a couple of steps each.

### Step 4: Let coin flips decide the heights

Keeping exactly every second item on level 1 would require shuffling heights on every insert. Instead, a skip list lets chance do it. A new node gets height 1, then you flip a coin: heads, it grows one level, and you flip again. About half the nodes reach level 1, a quarter reach level 2, and so on. On average that gives the same nicely spaced lanes, with no rebalancing at all.

### Step 5: Insert is search plus splicing

While searching for the new key, remember the last node you passed on each level. Those are exactly the nodes whose pointers have to change. Pick the new node's height, then on each of its levels splice it in after the remembered node, the same way you would insert into a singly linked list.

## Try it yourself

{% include viz.html type="skip-list" %}

Worth trying:

1. **Search** for 57. The path rides level 3 to 42 and only touches the bottom lane at the very end.
2. **Search** for 5, then for 60. Both are missing, and the search ends at the spot where each would go.
3. **Insert** several values and watch the coin flips. Occasionally you'll get a tall tower, and the lanes stay roughly balanced anyway.

## Operations and their cost

| Operation | Average | Worst case | Notes |
| --- | --- | --- | --- |
| Search | `O(log n)` | `O(n)` | The worst case needs absurdly bad luck: all coins landing the same way. |
| Insert | `O(log n)` | `O(n)` | Search, then splice on each level of the new tower. |
| Delete | `O(log n)` | `O(n)` | Search, then unlink on each level. |
| Iterate in order | `O(n)` | `O(n)` | Just walk level 0. |
| Range query `[a, b]` | `O(log n + k)` | | Search for `a`, then walk level 0 for `k` results. |

Space is `O(n)` on average: a node has `1 + 1/2 + 1/4 + … ≈ 2` pointers when the promotion probability is one half. Many implementations use a probability of one quarter, which uses about 1.33 pointers per node and costs slightly longer searches.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random


class Node:
    __slots__ = ("key", "next")

    def __init__(self, key, height):
        self.key = key
        self.next = [None] * height


class SkipList:
    MAX_LEVEL = 16
    P = 0.5

    def __init__(self, seed=None):
        self.head = Node(None, self.MAX_LEVEL)
        self.level = 1  # number of levels currently in use
        self.rng = random.Random(seed)

    def _random_height(self):
        h = 1
        while h < self.MAX_LEVEL and self.rng.random() < self.P:
            h += 1
        return h

    def _find_update(self, key):
        """Last node before key on every level, top to bottom."""
        update = [self.head] * self.MAX_LEVEL
        node = self.head
        for lvl in range(self.level - 1, -1, -1):
            while node.next[lvl] is not None and node.next[lvl].key < key:
                node = node.next[lvl]
            update[lvl] = node
        return update

    def contains(self, key):
        node = self._find_update(key)[0].next[0]
        return node is not None and node.key == key

    def insert(self, key):
        update = self._find_update(key)
        if update[0].next[0] is not None and update[0].next[0].key == key:
            return False  # already present
        h = self._random_height()
        self.level = max(self.level, h)
        node = Node(key, h)
        for lvl in range(h):
            node.next[lvl] = update[lvl].next[lvl]
            update[lvl].next[lvl] = node
        return True

    def delete(self, key):
        update = self._find_update(key)
        target = update[0].next[0]
        if target is None or target.key != key:
            return False
        for lvl in range(len(target.next)):
            update[lvl].next[lvl] = target.next[lvl]
        return True

    def __iter__(self):
        node = self.head.next[0]
        while node is not None:
            yield node.key
            node = node.next[0]


if __name__ == "__main__":
    s = SkipList(seed=1)
    for k in [30, 3, 57, 14, 42, 9, 66, 21]:
        s.insert(k)
    s.delete(14)
    print(list(s))                       # [3, 9, 21, 30, 42, 57, 66]
    print(s.contains(42), s.contains(5))  # True False
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

Nodes live in a `Vec` and link by index, which keeps the code safe without reference counting.

```rust
const MAX_LEVEL: usize = 16;
const NIL: usize = usize::MAX;

struct Node {
    key: i64,
    next: Vec<usize>,
}

struct SkipList {
    nodes: Vec<Node>, // nodes[0] is the head
    level: usize,
    seed: u64,
}

impl SkipList {
    fn new(seed: u64) -> Self {
        let head = Node { key: i64::MIN, next: vec![NIL; MAX_LEVEL] };
        SkipList { nodes: vec![head], level: 1, seed }
    }

    // Small xorshift generator so the example needs no external crates.
    fn coin(&mut self) -> bool {
        self.seed ^= self.seed << 13;
        self.seed ^= self.seed >> 7;
        self.seed ^= self.seed << 17;
        self.seed & 1 == 1
    }

    fn find_update(&self, key: i64) -> [usize; MAX_LEVEL] {
        let mut update = [0; MAX_LEVEL];
        let mut node = 0;
        for lvl in (0..self.level).rev() {
            loop {
                let nxt = self.nodes[node].next[lvl];
                if nxt != NIL && self.nodes[nxt].key < key {
                    node = nxt;
                } else {
                    break;
                }
            }
            update[lvl] = node;
        }
        update
    }

    fn contains(&self, key: i64) -> bool {
        let n = self.nodes[self.find_update(key)[0]].next[0];
        n != NIL && self.nodes[n].key == key
    }

    fn insert(&mut self, key: i64) -> bool {
        let update = self.find_update(key);
        let n = self.nodes[update[0]].next[0];
        if n != NIL && self.nodes[n].key == key {
            return false;
        }
        let mut h = 1;
        while h < MAX_LEVEL && self.coin() {
            h += 1;
        }
        self.level = self.level.max(h);
        let id = self.nodes.len();
        let mut next = vec![NIL; h];
        for lvl in 0..h {
            next[lvl] = self.nodes[update[lvl]].next[lvl];
        }
        self.nodes.push(Node { key, next });
        for lvl in 0..h {
            self.nodes[update[lvl]].next[lvl] = id;
        }
        true
    }

    fn keys(&self) -> Vec<i64> {
        let mut out = Vec::new();
        let mut n = self.nodes[0].next[0];
        while n != NIL {
            out.push(self.nodes[n].key);
            n = self.nodes[n].next[0];
        }
        out
    }
}

fn main() {
    let mut s = SkipList::new(0x9E37_79B9_7F4A_7C15);
    for k in [30, 3, 57, 14, 42, 9, 66, 21] {
        s.insert(k);
    }
    println!("{:?}", s.keys()); // [3, 9, 14, 21, 30, 42, 57, 66]
    println!("{} {}", s.contains(42), s.contains(5)); // true false
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"cmp"
	"fmt"
	"math/rand/v2"
)

const maxLevel = 16

type node[K cmp.Ordered] struct {
	key  K
	next []*node[K]
}

type SkipList[K cmp.Ordered] struct {
	head  *node[K]
	level int
	rng   *rand.Rand
}

func NewSkipList[K cmp.Ordered](seed uint64) *SkipList[K] {
	return &SkipList[K]{
		head:  &node[K]{next: make([]*node[K], maxLevel)},
		level: 1,
		rng:   rand.New(rand.NewPCG(seed, seed)),
	}
}

func (s *SkipList[K]) findUpdate(key K) [maxLevel]*node[K] {
	var update [maxLevel]*node[K]
	n := s.head
	for lvl := s.level - 1; lvl >= 0; lvl-- {
		for n.next[lvl] != nil && n.next[lvl].key < key {
			n = n.next[lvl]
		}
		update[lvl] = n
	}
	return update
}

func (s *SkipList[K]) Contains(key K) bool {
	n := s.findUpdate(key)[0].next[0]
	return n != nil && n.key == key
}

func (s *SkipList[K]) Insert(key K) bool {
	update := s.findUpdate(key)
	if n := update[0].next[0]; n != nil && n.key == key {
		return false
	}
	h := 1
	for h < maxLevel && s.rng.IntN(2) == 0 {
		h++
	}
	for lvl := s.level; lvl < h; lvl++ {
		update[lvl] = s.head
	}
	s.level = max(s.level, h)
	nn := &node[K]{key: key, next: make([]*node[K], h)}
	for lvl := 0; lvl < h; lvl++ {
		nn.next[lvl] = update[lvl].next[lvl]
		update[lvl].next[lvl] = nn
	}
	return true
}

func (s *SkipList[K]) Keys() []K {
	var out []K
	for n := s.head.next[0]; n != nil; n = n.next[0] {
		out = append(out, n.key)
	}
	return out
}

func main() {
	s := NewSkipList[int](42)
	for _, k := range []int{30, 3, 57, 14, 42, 9, 66, 21} {
		s.Insert(k)
	}
	fmt.Println(s.Keys())                          // [3 9 14 21 30 42 57 66]
	fmt.Println(s.Contains(42), s.Contains(5)) // true false
}
```

</div>
</div>

### Mistakes that bite

- **Unset update entries for new levels.** When a new node is taller than the list's current height, the update entries for the new levels must point at the head. The Python and Rust versions do this by starting every entry at the head; the Go version fills them in explicitly.
- **No height cap.** Without a maximum level, an unlucky run of coin flips can create a very tall node. Cap it around `log2` of the largest size you expect (16 to 32 is typical).
- **Predictable randomness.** If an attacker can predict your coin flips, they can force worst-case behavior. Use a decent generator seeded per process.

## Where it is used

- **Redis sorted sets.** Leaderboards, rate limiters and priority queues built on Redis `ZADD`/`ZRANGE` run on a skip list paired with a hash table. The skip list gives ordered range queries; the hash gives `O(1)` score lookup.
- **LSM-tree memtables.** LevelDB and RocksDB keep recent writes in memory in a skip list before flushing them to disk as sorted files. Its simple structure makes concurrent inserts practical.
- **Concurrent ordered maps.** Java's `ConcurrentSkipListMap` is the standard lock-free sorted map in the JDK, because skip lists can be updated with local compare-and-swap operations where trees would need to lock a whole rotation.
- **Search engines and databases.** Posting lists and some index structures (for example in Apache Lucene) use skip pointers to jump ahead quickly during intersections.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- You need a sorted collection with inserts, deletes and range scans.
- Many threads must update it at once.
- You want `O(log n)` behavior without writing tree rotations.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- You need a hard worst-case guarantee (real-time systems). Balanced trees guarantee `O(log n)`.
- You only look up by exact key. A hash table is `O(1)`.
- Memory per item is tight, or the data mostly sits on disk. B-trees win there.

</div>
</div>

## Drawbacks

- **Probabilistic guarantees.** Performance is excellent on average and in practice, but not guaranteed for every operation.
- **Pointer chasing.** Like any linked structure, it is slower in practice than array-backed structures with the same big-O, because of cache misses.
- **Extra pointers.** About two per node with the usual settings, more than a binary tree's two children plus parent in some designs.
- **Harder to reason about than it looks for deletion in concurrent versions.** Lock-free skip lists exist and are widely used, but writing one from scratch is expert work.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Guaranteed `O(log n)` in memory, single-threaded | [Red-black tree][red-black-tree] or [AVL tree][avl-tree] | Deterministic worst case; standard library maps use them. |
| Sorted data with excellent cache behavior | B-tree (`BTreeMap`, database indexes) | Many keys per node, far fewer cache misses. |
| Exact-key lookup only | Hash map | `O(1)` average, no ordering cost. |
| A sorted list that is mostly read | Sorted array plus binary search | Smallest and fastest to search; inserts are `O(n)`. |

## Check yourself

<details class="check">
<summary>Why does search drop a level instead of moving right when the next key equals the target?</summary>
<p>Either works for an exact search, but dropping keeps the "last node before the key" on every level, which insert and delete need, so most implementations use strictly-less-than and check equality at the bottom.</p>
</details>

<details class="check">
<summary>With promotion probability 1/2 and a million nodes, roughly how many reach level 10?</summary>
<p>About 1,000,000 / 2<sup>10</sup> ≈ 1,000.</p>
</details>

<details class="check">
<summary>Why are skip lists popular for concurrent maps?</summary>
<p>An insert only changes the pointers of a few neighboring nodes, one level at a time, so it can be done with compare-and-swap on each pointer. Tree rotations touch several nodes at once and are much harder to make lock-free.</p>
</details>

[red-black-tree]: <{{ '/data-structures/trees/red-black-tree/' | relative_url }}>
[avl-tree]: <{{ '/data-structures/trees/avl-tree/' | relative_url }}>
