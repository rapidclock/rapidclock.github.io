---
title: Red-Black Tree
description: A self-balancing binary search tree that tolerates a little unevenness in exchange for cheap updates. It is the ordered map inside C++, Java and the Linux kernel.
level: Advanced
time: 22 min
prereqs:
  - /data-structures/trees/binary-search-tree/
  - /data-structures/trees/avl-tree/
next:
  - /data-structures/trees/segment-tree/
  - /data-structures/lists/skip-lists/
---

## The problem

The [AVL tree]({{ '/data-structures/trees/avl-tree/' | relative_url }}) keeps a binary search tree almost perfectly balanced, but it pays for that with frequent rotations, especially on delete, where a fix can ripple all the way to the root.

For a general-purpose ordered map, where inserts and deletes are as common as lookups, it is better to accept a slightly taller tree if each update does less work. The red-black tree makes exactly that trade: its height can reach about `2 · log2(n)` instead of AVL's `1.44 · log2(n)`, but every insert or delete needs at most a handful of rotations.

## Building the idea

### Step 1: Paint every node red or black

Each node carries one extra bit, its color. The colors are not meaningful on their own; they are bookkeeping that lets four simple rules guarantee balance:

1. Every node is red or black.
2. The root is black.
3. A red node never has a red child.
4. Every path from a node down to an empty child slot passes through the same number of black nodes (its **black height**).

### Step 2: See why the rules keep it shallow

Rule 4 says every root-to-leaf path has the same number of black nodes, say `b`. Rule 3 says reds can't be stacked, so at most every other node on a path is red. The shortest possible path is all black (`b` nodes); the longest alternates black and red (`2b` nodes). So **no path is more than twice as long as any other**, and that is enough to keep the height `O(log n)`.

### Step 3: Insert red, then repair

Insert the key as in a normal BST and color it red. A red node doesn't change any black height, so rule 4 still holds. Only rule 3 might break, if the new node's parent is also red. If the parent is black, you're done, which is the common case.

### Step 4: Look at the uncle

When the parent is red, the repair depends on the parent's sibling, the **uncle**:

- **Uncle is red: recolor.** Make the parent and uncle black and the grandparent red. Each path through the grandparent still has the same black count. The grandparent may now clash with *its* parent, so repeat the check two levels up. This only recolors; nothing moves.
- **Uncle is black and the new node is an inner child (zig-zag): rotate the parent** to turn it into a straight line, then continue with the next case.
- **Uncle is black and the nodes form a straight line: rotate the grandparent** toward the uncle's side and swap the colors of the old parent and grandparent. The red-red conflict is gone, black heights are unchanged, and the repair is finished.

At most two rotations happen per insert. Recoloring can climb the tree, but it is cheap.

### Step 5: Finally, paint the root black

If recoloring climbed all the way up and left the root red, paint it black. That adds one black node to every path equally, so rule 4 still holds.

Deletion follows the same spirit with more cases (removing a black node creates a "double black" debt that is paid off by recoloring or rotating), and needs at most three rotations.

## Try it yourself

{% include viz.html type="rb-tree" %}

Worth trying:

1. Insert **15**. Its parent 10 is black, so nothing happens. That is the common case.
2. Reset, insert **1**, then **2**. You'll see a recolor, then a rotation.
3. Press **Insert 1 to 10 in order**, the worst case for a plain BST, and compare the final height with an [AVL tree]({{ '/data-structures/trees/avl-tree/' | relative_url }}#try-it-yourself) on similar input. The red-black tree may be a level taller, having done fewer rotations to get there.

## Operations and their cost

| Operation | Time | Rotations | Notes |
| --- | --- | --- | --- |
| Search | `O(log n)` | 0 | Height at most `2 log2(n + 1)`. |
| Insert | `O(log n)` | at most 2 | Recoloring may climb, but it is constant work per level. |
| Delete | `O(log n)` | at most 3 | The most intricate part of the structure. |
| Min, max, successor, range | `O(log n)` (+ `k`) | 0 | Same as any BST. |

The color needs only one bit, and real implementations hide it in the low bit of a pointer (the Linux kernel does this), so the memory cost over a plain BST is effectively zero.

## Implementation

Writing a red-black tree by hand is rarely the right call, because every mainstream language ships one or an equivalent. The examples first show the standard-library ordered map you should use, then a compact insert-only red-black tree to make the rules concrete. Python's standard library has no balanced tree; `sortedcontainers` is the usual choice there.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
RED, BLACK = True, False


class Node:
    __slots__ = ("key", "color", "left", "right", "parent")

    def __init__(self, key, parent=None):
        self.key, self.color, self.parent = key, RED, parent
        self.left = self.right = None


class RedBlackTree:
    def __init__(self):
        self.root = None

    def _rotate(self, x, left):
        y = x.right if left else x.left
        inner = y.left if left else y.right
        if left:
            x.right = inner
        else:
            x.left = inner
        if inner:
            inner.parent = x
        y.parent = x.parent
        if x.parent is None:
            self.root = y
        elif x is x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y
        if left:
            y.left = x
        else:
            y.right = x
        x.parent = y

    def insert(self, key):
        parent, node = None, self.root
        while node:
            if key == node.key:
                return
            parent, node = node, (node.left if key < node.key else node.right)
        z = Node(key, parent)
        if parent is None:
            self.root = z
        elif key < parent.key:
            parent.left = z
        else:
            parent.right = z

        while z.parent and z.parent.color == RED:
            p, g = z.parent, z.parent.parent
            p_is_left = p is g.left
            uncle = g.right if p_is_left else g.left
            if uncle and uncle.color == RED:           # recolor and move up
                p.color = uncle.color = BLACK
                g.color = RED
                z = g
                continue
            if z is (p.right if p_is_left else p.left):  # zig-zag: straighten
                self._rotate(p, left=p_is_left)
                z, p = p, z
            self._rotate(g, left=not p_is_left)          # straight line
            p.color, g.color = BLACK, RED
            break
        self.root.color = BLACK

    def black_height(self, node=None, first=True):
        """Checks rule 4 and returns the black height (raises if violated)."""
        if first:
            node = self.root
        if node is None:
            return 1
        lh = self.black_height(node.left, False)
        rh = self.black_height(node.right, False)
        assert lh == rh, "unequal black heights"
        assert not (node.color == RED and any(
            c and c.color == RED for c in (node.left, node.right))), "red-red"
        return lh + (node.color == BLACK)


if __name__ == "__main__":
    t = RedBlackTree()
    for k in range(1, 101):
        t.insert(k)
    print("black height", t.black_height())  # rules hold after 100 sorted inserts
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

Rust's standard ordered map is a B-tree rather than a red-black tree, for better cache behavior. It offers the same operations.

```rust
use std::collections::BTreeMap;
use std::ops::Bound::{Excluded, Unbounded};

fn main() {
    let mut prices: BTreeMap<u32, &str> = BTreeMap::new();
    for (t, label) in [(900, "open"), (1030, "news"), (1200, "lunch"), (1600, "close")] {
        prices.insert(t, label);
    }

    // Ordered iteration, range queries, floor and ceiling: all O(log n).
    let morning: Vec<_> = prices.range(900..1200).collect();
    println!("{:?}", morning); // [(900, "open"), (1030, "news")]

    let floor = prices.range(..=1100).next_back(); // largest key <= 1100
    let ceiling = prices.range((Excluded(1100), Unbounded)).next(); // smallest key > 1100
    println!("{:?} {:?}", floor, ceiling); // Some((1030, "news")) Some((1200, "lunch"))

    println!("first {:?}, last {:?}", prices.first_key_value(), prices.last_key_value());
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

Go has no ordered map in the standard library. This is a compact insert-only red-black tree with a rules checker.

```go
package main

import "fmt"

const (
	red   = true
	black = false
)

type node struct {
	key                 int
	color               bool
	left, right, parent *node
}

type RBTree struct{ root *node }

func (t *RBTree) rotate(x *node, left bool) {
	var y, inner *node
	if left {
		y = x.right
		inner = y.left
		x.right = inner
	} else {
		y = x.left
		inner = y.right
		x.left = inner
	}
	if inner != nil {
		inner.parent = x
	}
	y.parent = x.parent
	switch {
	case x.parent == nil:
		t.root = y
	case x == x.parent.left:
		x.parent.left = y
	default:
		x.parent.right = y
	}
	if left {
		y.left = x
	} else {
		y.right = x
	}
	x.parent = y
}

func (t *RBTree) Insert(key int) {
	var parent *node
	for n := t.root; n != nil; {
		if key == n.key {
			return
		}
		parent = n
		if key < n.key {
			n = n.left
		} else {
			n = n.right
		}
	}
	z := &node{key: key, color: red, parent: parent}
	switch {
	case parent == nil:
		t.root = z
	case key < parent.key:
		parent.left = z
	default:
		parent.right = z
	}

	for z.parent != nil && z.parent.color == red {
		p, g := z.parent, z.parent.parent
		pIsLeft := p == g.left
		uncle := g.left
		if pIsLeft {
			uncle = g.right
		}
		if uncle != nil && uncle.color == red { // recolor and move up
			p.color, uncle.color, g.color = black, black, red
			z = g
			continue
		}
		if (pIsLeft && z == p.right) || (!pIsLeft && z == p.left) { // zig-zag
			t.rotate(p, pIsLeft)
			z, p = p, z
		}
		t.rotate(g, !pIsLeft) // straight line
		p.color, g.color = black, red
		break
	}
	t.root.color = black
}

// blackHeight returns -1 if any rule is broken.
func blackHeight(n *node) int {
	if n == nil {
		return 1
	}
	if n.color == red && ((n.left != nil && n.left.color == red) || (n.right != nil && n.right.color == red)) {
		return -1
	}
	l, r := blackHeight(n.left), blackHeight(n.right)
	if l < 0 || l != r {
		return -1
	}
	if n.color == black {
		return l + 1
	}
	return l
}

func main() {
	var t RBTree
	for k := 1; k <= 100; k++ {
		t.Insert(k)
	}
	fmt.Println("black height", blackHeight(t.root)) // positive means every rule holds
}
```

</div>
</div>

### Mistakes that bite

- **Forgetting parent pointers during rotation.** A rotation touches up to six links (three child pointers and three parent pointers). Missing one corrupts the tree in ways that only show up later.
- **Treating empty children as red.** Missing children count as black. Code that dereferences a null uncle to check its color will crash.
- **Not repainting the root.** After recoloring climbs to the top, the root can be red; rule 2 requires painting it black.
- **Testing only lookups.** Write a checker for all four rules, as the examples do, and run it after randomized inserts and deletes. Red-black bugs rarely cause wrong lookups straight away.

## Where it is used

- **Standard library ordered containers.** C++ `std::map`, `std::set` and `std::multimap` (in libstdc++ and libc++), and Java's `TreeMap` and `TreeSet`.
- **Java's `HashMap`.** When one bucket collects 8 or more colliding entries, it is converted from a linked list to a red-black tree so a flood of collisions costs `O(log n)` instead of `O(n)`.
- **The Linux kernel.** `lib/rbtree.c` is used all over the kernel: the CPU scheduler's run queue (CFS, and EEVDF since 6.6), virtual memory areas, epoll's set of watched file descriptors, and high-resolution timers.
- **Memory allocators and networking stacks** use them to keep free regions or timers sorted for fast best-fit and expiry lookups.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- You need an ordered map or set with a mix of reads and writes.
- You need guaranteed worst-case `O(log n)` per operation.
- You need ordered queries: floor, ceiling, ranges, iteration in order.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- Exact-key lookups only. A hash map is faster.
- Very large data or data on disk. A B-tree reads far fewer blocks.
- Read-mostly workloads where an AVL tree or a sorted array would be shallower or more compact.

</div>
</div>

## Drawbacks

- **Complicated to implement correctly**, especially delete. Use a library unless you have a strong reason.
- **Taller than an AVL tree** in the worst case, so slightly more comparisons per lookup.
- **Pointer-heavy and cache-unfriendly** next to B-trees, which is why Rust's standard library chose a B-tree instead.
- **Hard to make concurrent.** Rotations change several nodes at once; concurrent ordered maps usually use [skip lists]({{ '/data-structures/lists/skip-lists/' | relative_url }}) instead.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Faster lookups, fewer updates | [AVL tree][avl-tree] | Stricter balance, shallower tree. |
| Better cache behavior in memory | B-tree (`BTreeMap`) | Many keys per node; fewer cache misses. |
| An ordered map shared between threads | [Skip list][skip-lists] (`ConcurrentSkipListMap`) | Lock-free updates are practical. |
| Exact lookups only | Hash map | `O(1)` average. |
| Sorted container in Python | `sortedcontainers.SortedList` | A list of sorted lists; fast in practice and pure Python. |

## Check yourself

<details class="check">
<summary>Why is a new node colored red rather than black?</summary>
<p>A black node would add one to the black count of every path through it, breaking rule 4 immediately. A red node changes no black counts, so at worst it breaks rule 3, which is local and easier to fix.</p>
</details>

<details class="check">
<summary>The parent of a new node is black. What fix is needed?</summary>
<p>None. No rule is broken. Many inserts end here, which is part of why red-black trees are fast in practice.</p>
</details>

<details class="check">
<summary>Why can the longest path be at most twice the shortest?</summary>
<p>All paths contain the same number of black nodes, and red nodes can't be adjacent, so the longest path can at most alternate black and red. That doubles the length of an all-black path and no more.</p>
</details>

[avl-tree]: <{{ '/data-structures/trees/avl-tree/' | relative_url }}>
[skip-lists]: <{{ '/data-structures/lists/skip-lists/' | relative_url }}>
