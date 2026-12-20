---
title: Binary Search Tree
description: A binary tree with one ordering rule, smaller keys to the left and larger to the right, that turns every comparison into a chance to discard half the remaining data.
level: Beginner
time: 18 min
prereqs:
  - /data-structures/trees/binary-tree/
next:
  - /data-structures/trees/avl-tree/
  - /data-structures/trees/red-black-tree/
  - /algorithms/tree/lowest-common-ancestor/
---

## The problem

You keep a collection of keys that changes all the time: usernames, prices, timestamps. You need to look keys up quickly, add and remove them, and sometimes list them in order or ask for everything between two values.

A sorted array gives fast lookup with binary search, but every insert shifts half the array on average. A hash table gives fast lookup and insert but has no idea about order, so "everything between 10:00 and 10:15" means scanning the whole table.

A binary search tree (BST) aims to have both: the order of a sorted array and the cheap inserts of a linked structure.

## Building the idea

### Step 1: Add one rule to a binary tree

For every node, all keys in its left subtree are smaller than its key, and all keys in its right subtree are larger. That is the **BST property**. It has to hold for whole subtrees, not just direct children: a key deep in the left subtree of the root must still be smaller than the root.

### Step 2: Search by discarding half

To find `x`, start at the root and compare:

- Equal: found.
- Smaller: if `x` is anywhere, it is in the left subtree. Go left and forget the right side entirely.
- Larger: go right.

This is binary search, but on a linked structure. The number of steps equals the depth you reach, at most the height of the tree.

### Step 3: Insert where search fails

Searching for a key that isn't there ends by falling off the tree at an empty child slot. That slot is exactly where the key belongs. Put a new leaf there and nothing else has to move.

### Step 4: Delete has three cases

1. **Leaf**: remove it.
2. **One child**: let the child take its place. The child's whole subtree is already on the correct side of the parent.
3. **Two children**: you can't lift both up. Instead find the **in-order successor**, the smallest key in the right subtree (go right once, then left until you can't). Copy its key into the node you're deleting, then delete the successor, which is guaranteed to have no left child and so falls into case 1 or 2. Using the largest key of the left subtree works just as well.

### Step 5: In-order traversal gives sorted output

Visiting left subtree, then node, then right subtree visits every key in ascending order. Range queries work the same way: walk only into subtrees that can contain keys in the range.

### Step 6: Notice what can go wrong

All of this costs `O(height)`. With random insertion order, the height stays around `2.99 · log2(n)` on average, which is fine. But insert keys in sorted order and every new key goes right; the tree degenerates into a linked list and every operation becomes `O(n)`. Real data is often sorted or nearly sorted (timestamps, auto-increment IDs), so this is not a rare corner case.

## Try it yourself

{% include viz.html type="bst" %}

Worth trying:

1. **Search** for 65 and count how many nodes are never looked at.
2. **Insert** 37. It travels down the same path a search would and lands in the empty slot.
3. **Delete** 20 (one child), then 30 (two children). Watch the successor step in for 30.
4. **Rebuild from sorted input** to see the degenerate case. This is the reason the next two pages exist.

## Operations and their cost

| Operation | Balanced | Degenerate | Notes |
| --- | --- | --- | --- |
| Search | `O(log n)` | `O(n)` | Cost is the depth reached. |
| Insert | `O(log n)` | `O(n)` | Search, then attach a leaf. |
| Delete | `O(log n)` | `O(n)` | Search, plus a walk to the successor. |
| Min or max | `O(log n)` | `O(n)` | Follow left (or right) pointers to the end. |
| In-order traversal | `O(n)` | `O(n)` | Produces sorted output. |
| Range query returning `k` keys | `O(log n + k)` | `O(n)` | |

Space is `O(n)`, with two child pointers per node.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Node:
    __slots__ = ("key", "left", "right")

    def __init__(self, key):
        self.key = key
        self.left = self.right = None


class BST:
    def __init__(self):
        self.root = None

    def contains(self, key):
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
            return
        node = self.root
        while True:
            if key == node.key:
                return  # keep keys unique
            side = "left" if key < node.key else "right"
            child = getattr(node, side)
            if child is None:
                setattr(node, side, Node(key))
                return
            node = child

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right  # zero or one child
            if node.right is None:
                return node.left
            succ = node.right  # two children: smallest in right subtree
            while succ.left is not None:
                succ = succ.left
            node.key = succ.key
            node.right = self._delete(node.right, succ.key)
        return node

    def range(self, lo, hi):
        """Keys in [lo, hi], in order, skipping subtrees that can't match."""
        out = []

        def walk(node):
            if node is None:
                return
            if lo < node.key:
                walk(node.left)
            if lo <= node.key <= hi:
                out.append(node.key)
            if node.key < hi:
                walk(node.right)

        walk(self.root)
        return out


if __name__ == "__main__":
    t = BST()
    for k in [50, 30, 70, 20, 40, 60, 80, 35, 65]:
        t.insert(k)
    t.delete(30)
    print(t.contains(35), t.contains(30))  # True False
    print(t.range(33, 66))                  # [35, 40, 50, 60, 65]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Link = Option<Box<Node>>;

struct Node {
    key: i32,
    left: Link,
    right: Link,
}

#[derive(Default)]
struct Bst {
    root: Link,
}

impl Bst {
    fn contains(&self, key: i32) -> bool {
        let mut cur = &self.root;
        while let Some(n) = cur {
            if key == n.key {
                return true;
            }
            cur = if key < n.key { &n.left } else { &n.right };
        }
        false
    }

    fn insert(&mut self, key: i32) {
        let mut cur = &mut self.root;
        while let Some(n) = cur {
            if key == n.key {
                return;
            }
            cur = if key < n.key { &mut n.left } else { &mut n.right };
        }
        *cur = Some(Box::new(Node { key, left: None, right: None }));
    }

    fn delete(&mut self, key: i32) {
        self.root = Self::delete_at(self.root.take(), key);
    }

    fn delete_at(link: Link, key: i32) -> Link {
        let mut node = link?;
        if key < node.key {
            node.left = Self::delete_at(node.left.take(), key);
        } else if key > node.key {
            node.right = Self::delete_at(node.right.take(), key);
        } else {
            match (node.left.take(), node.right.take()) {
                (None, right) => return right,
                (left, None) => return left,
                (left, Some(right)) => {
                    // Two children: pull out the smallest key on the right.
                    let mut succ = &right;
                    while let Some(l) = &succ.left {
                        succ = l;
                    }
                    let succ_key = succ.key;
                    node.key = succ_key;
                    node.left = left;
                    node.right = Self::delete_at(Some(right), succ_key);
                }
            }
        }
        Some(node)
    }

    fn in_order(&self) -> Vec<i32> {
        fn walk(link: &Link, out: &mut Vec<i32>) {
            if let Some(n) = link {
                walk(&n.left, out);
                out.push(n.key);
                walk(&n.right, out);
            }
        }
        let mut out = Vec::new();
        walk(&self.root, &mut out);
        out
    }
}

fn main() {
    let mut t = Bst::default();
    for k in [50, 30, 70, 20, 40, 60, 80, 35, 65] {
        t.insert(k);
    }
    t.delete(30);
    println!("{} {}", t.contains(35), t.contains(30)); // true false
    println!("{:?}", t.in_order()); // [20, 35, 40, 50, 60, 65, 70, 80]

    // In real code: BTreeMap/BTreeSet are ordered and always balanced.
    let set: std::collections::BTreeSet<i32> = t.in_order().into_iter().collect();
    println!("{:?}", set.range(33..=66).collect::<Vec<_>>()); // [35, 40, 50, 60, 65]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type node struct {
	key         int
	left, right *node
}

type BST struct{ root *node }

func (t *BST) Contains(key int) bool {
	for n := t.root; n != nil; {
		switch {
		case key == n.key:
			return true
		case key < n.key:
			n = n.left
		default:
			n = n.right
		}
	}
	return false
}

func (t *BST) Insert(key int) {
	link := &t.root // pointer to the slot we may fill
	for *link != nil {
		n := *link
		if key == n.key {
			return
		}
		if key < n.key {
			link = &n.left
		} else {
			link = &n.right
		}
	}
	*link = &node{key: key}
}

func (t *BST) Delete(key int) { t.root = deleteAt(t.root, key) }

func deleteAt(n *node, key int) *node {
	if n == nil {
		return nil
	}
	switch {
	case key < n.key:
		n.left = deleteAt(n.left, key)
	case key > n.key:
		n.right = deleteAt(n.right, key)
	default:
		if n.left == nil {
			return n.right
		}
		if n.right == nil {
			return n.left
		}
		succ := n.right
		for succ.left != nil {
			succ = succ.left
		}
		n.key = succ.key
		n.right = deleteAt(n.right, succ.key)
	}
	return n
}

func (t *BST) Range(lo, hi int) []int {
	var out []int
	var walk func(*node)
	walk = func(n *node) {
		if n == nil {
			return
		}
		if lo < n.key {
			walk(n.left)
		}
		if lo <= n.key && n.key <= hi {
			out = append(out, n.key)
		}
		if n.key < hi {
			walk(n.right)
		}
	}
	walk(t.root)
	return out
}

func main() {
	var t BST
	for _, k := range []int{50, 30, 70, 20, 40, 60, 80, 35, 65} {
		t.Insert(k)
	}
	t.Delete(30)
	fmt.Println(t.Contains(35), t.Contains(30)) // true false
	fmt.Println(t.Range(33, 66))                // [35 40 50 60 65]
}
```

</div>
</div>

### Mistakes that bite

- **Checking only direct children when validating.** `5 → left 3 → right 7` passes "left child smaller, right child larger" at every node, yet 7 sits in 5's left subtree. A correct validator passes down the allowed `(low, high)` range.
- **Duplicate keys.** Decide up front: reject them, count them in the node, or consistently send them one way. Mixing policies corrupts searches.
- **Forgetting to return the new subtree root** in recursive delete. The parent's pointer must be updated with whatever the recursive call returns.
- **Trusting input order.** Sorted or nearly sorted inserts are common in practice and produce a degenerate tree. If you can't guarantee random order, use a balanced tree.

## Where it is used

Plain, unbalanced BSTs are rare in production precisely because of the degenerate case. What you meet everywhere is the same idea with balancing added:

- **Ordered maps in standard libraries.** C++ `std::map` and `std::set`, Java `TreeMap`, and the Linux kernel's `rbtree` are [red-black trees]({{ '/data-structures/trees/red-black-tree/' | relative_url }}). Rust's `BTreeMap` uses a B-tree, the many-keys-per-node cousin.
- **Schedulers.** Linux's CFS scheduler kept runnable tasks in a red-black tree ordered by virtual runtime, so "who runs next" is the leftmost node. Its successor, EEVDF (Linux 6.6+), still uses one.
- **Databases and file systems.** B-trees and B+ trees, the disk-friendly generalization, index almost every relational database table and many file systems.
- **Interval and order-statistic trees.** BSTs augmented with extra data per node answer "which meetings overlap 3pm?" or "what is the 100th smallest key?" in `O(log n)`.
- **Teaching and quick prototypes.** When inputs are known to be random and small, a plain BST is the simplest ordered structure that works.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- You need ordered keys with inserts, deletes and range queries.
- You need floor, ceiling, predecessor or successor lookups.
- You plan to augment nodes with extra data (subtree sizes, interval maxima).
- In practice: reach for the balanced version your language provides.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- You only need exact-key lookup. A hash map is faster.
- Input order is sorted or adversarial and you are writing a plain BST yourself.
- The data is built once and only read. A sorted array is smaller and faster.

</div>
</div>

## Drawbacks

- **No guarantee on height.** An unbalanced BST can degrade to `O(n)` per operation.
- **Pointer-heavy and cache-unfriendly** compared with sorted arrays or B-trees.
- **Deletion is the fiddly part**, and bugs there often go unnoticed until a later search fails.
- **Recursive implementations can overflow** on degenerate trees.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Guaranteed `O(log n)` | [AVL tree][avl-tree] or [red-black tree][red-black-tree] | Rebalance on every change so the height stays logarithmic. |
| Ordered data on disk or at large scale | B-tree / B+ tree | Shallow and wide, so few disk pages or cache lines per lookup. |
| Exact lookups only | Hash map | `O(1)` average. |
| A sorted set you build once | Sorted array + binary search | Compact, cache friendly, `O(log n)` search. |
| An ordered structure that's easy to make concurrent | [Skip list][skip-lists] | Updates touch only nearby pointers. |

## Check yourself

<details class="check">
<summary>Insert 5, 3, 8, 1, 4 into an empty BST. What does in-order traversal print?</summary>
<p>1, 3, 4, 5, 8. In-order traversal of any valid BST is sorted, regardless of insertion order.</p>
</details>

<details class="check">
<summary>Why is the in-order successor of a node with two children guaranteed to have no left child?</summary>
<p>It is the leftmost node in the right subtree. If it had a left child, that child would be smaller and still in the right subtree, so it would be the successor instead.</p>
</details>

<details class="check">
<summary>What insertion order of 1 to 7 gives a perfectly balanced tree?</summary>
<p>Insert the middle first, then the middles of each half: 4, 2, 6, 1, 3, 5, 7.</p>
</details>

[avl-tree]: <{{ '/data-structures/trees/avl-tree/' | relative_url }}>
[red-black-tree]: <{{ '/data-structures/trees/red-black-tree/' | relative_url }}>
[skip-lists]: <{{ '/data-structures/lists/skip-lists/' | relative_url }}>
