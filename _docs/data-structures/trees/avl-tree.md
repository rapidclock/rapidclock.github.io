---
title: AVL Tree
description: A binary search tree that checks its balance after every change and fixes it with small rotations, so lookups never cost more than about 1.44 log n steps.
level: Intermediate
time: 18 min
prereqs:
  - /data-structures/trees/binary-search-tree/
next:
  - /data-structures/trees/red-black-tree/
  - /data-structures/trees/segment-tree/
---

## The problem

A [binary search tree]({{ '/data-structures/trees/binary-search-tree/' | relative_url }}) is only fast while it stays bushy. Feed it keys in sorted order, which happens constantly with timestamps and IDs, and it degenerates into a linked list where every operation is `O(n)`.

We want a BST that repairs itself as it goes, cheaply, so that no insertion order can make it lopsided. The AVL tree, published by Adelson-Velsky and Landis in 1962, was the first structure to do this.

## Building the idea

### Step 1: Define "balanced" locally

Checking the whole tree's shape after every insert would be expensive. AVL trees use a rule that can be checked at each node on its own:

> At every node, the heights of the left and right subtrees differ by at most one.

The difference, left height minus right height, is the node's **balance factor**. It must be −1, 0 or +1. Each node stores its own height so the factor can be computed in `O(1)`.

This local rule is enough to keep the whole tree shallow: an AVL tree with `n` nodes never has height more than about `1.44 · log2(n)`.

### Step 2: Only the insertion path can go out of balance

Inserting a leaf changes the heights of its ancestors and nothing else. So after the normal BST insert, walk back up the path toward the root, updating each node's height and checking its balance factor. The first node you meet with a factor of ±2 is the one to fix.

### Step 3: Fix it with a rotation

A **rotation** rearranges three nodes and their subtrees so that a different node becomes the local root, while keeping the left-smaller, right-larger order intact. A right rotation at `z` lifts its left child `y` up: `y` takes `z`'s place, `z` becomes `y`'s right child, and `y`'s old right subtree becomes `z`'s new left subtree. It's two pointer changes, plus height updates.

### Step 4: Pick the rotation from the shape

Call the unbalanced node `z`, its taller child `y`, and `y`'s taller child `x` (the one the new key went into). There are four cases, two pairs of mirror images:

| Case | Shape | Fix |
| --- | --- | --- |
| Left-left | new key went left, then left | Rotate `z` right |
| Right-right | right, then right | Rotate `z` left |
| Left-right | left, then right (a zig-zag) | Rotate `y` left, then `z` right |
| Right-left | right, then left | Rotate `y` right, then `z` left |

The zig-zag cases need two rotations because a single rotation would just move the bulge to the other side. The first rotation straightens the zig-zag into a line; the second one then works.

### Step 5: One fix per insert is enough

After the rotation, the repaired subtree has exactly the height it had before the insert. Its ancestors therefore see no change, and the walk up can stop. Insertion does at most one single or double rotation. Deletion is similar, but a fix can shrink a subtree's height, so it may need a rotation at several ancestors, still at most `O(log n)` of them.

## Try it yourself

{% include viz.html type="avl" %}

Worth trying:

1. Insert **5**: the left-left case and a single right rotation at 20.
2. Reset and insert **15**. It goes left at 20, then right at 10: a zig-zag. Watch the first rotation straighten it before the second one fixes it.
3. Press **Insert 1 to 7 in order**. The same input that wrecks a plain BST produces a perfect tree here.

## Operations and their cost

| Operation | Time | Notes |
| --- | --- | --- |
| Search | `O(log n)` | Height is at most about `1.44 log2 n`. |
| Insert | `O(log n)` | At most one single or double rotation. |
| Delete | `O(log n)` | Up to `O(log n)` rotations on the way up. |
| Min, max, successor, range | `O(log n)` (+ `k` results) | Same as any BST. |

Space is `O(n)`: two child pointers plus a small height field per node. Some implementations store just the two-bit balance factor.

## Implementation

The examples implement insert and search. Delete follows the same "fix on the way back up" pattern, applying the BST delete first.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Node:
    __slots__ = ("key", "left", "right", "height")

    def __init__(self, key):
        self.key = key
        self.left = self.right = None
        self.height = 1


def h(n):
    return n.height if n else 0


def update(n):
    n.height = 1 + max(h(n.left), h(n.right))


def balance(n):
    return h(n.left) - h(n.right)


def rotate_right(z):
    y = z.left
    z.left, y.right = y.right, z
    update(z)
    update(y)
    return y


def rotate_left(z):
    y = z.right
    z.right, y.left = y.left, z
    update(z)
    update(y)
    return y


def insert(node, key):
    """Insert key and return the (possibly new) root of this subtree."""
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        return node  # ignore duplicates

    update(node)
    b = balance(node)
    if b > 1:
        if key > node.left.key:          # left-right: straighten first
            node.left = rotate_left(node.left)
        return rotate_right(node)        # left-left
    if b < -1:
        if key < node.right.key:         # right-left
            node.right = rotate_right(node.right)
        return rotate_left(node)         # right-right
    return node


def in_order(n):
    return in_order(n.left) + [n.key] + in_order(n.right) if n else []


if __name__ == "__main__":
    root = None
    for k in range(1, 16):  # sorted input: the worst case for a plain BST
        root = insert(root, k)
    print("height", h(root))   # 4, the minimum possible for 15 keys
    print(in_order(root)[:5])  # [1, 2, 3, 4, 5]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Link = Option<Box<Node>>;

struct Node {
    key: i32,
    height: i32,
    left: Link,
    right: Link,
}

fn h(n: &Link) -> i32 {
    n.as_ref().map_or(0, |n| n.height)
}

fn update(n: &mut Node) {
    n.height = 1 + h(&n.left).max(h(&n.right));
}

fn balance(n: &Node) -> i32 {
    h(&n.left) - h(&n.right)
}

fn rotate_right(mut z: Box<Node>) -> Box<Node> {
    let mut y = z.left.take().expect("rotate_right needs a left child");
    z.left = y.right.take();
    update(&mut z);
    y.right = Some(z);
    update(&mut y);
    y
}

fn rotate_left(mut z: Box<Node>) -> Box<Node> {
    let mut y = z.right.take().expect("rotate_left needs a right child");
    z.right = y.left.take();
    update(&mut z);
    y.left = Some(z);
    update(&mut y);
    y
}

fn insert(link: Link, key: i32) -> Box<Node> {
    let mut node = match link {
        None => return Box::new(Node { key, height: 1, left: None, right: None }),
        Some(n) => n,
    };
    if key < node.key {
        node.left = Some(insert(node.left.take(), key));
    } else if key > node.key {
        node.right = Some(insert(node.right.take(), key));
    } else {
        return node;
    }
    update(&mut node);
    let b = balance(&node);
    if b > 1 {
        if key > node.left.as_ref().unwrap().key {
            node.left = Some(rotate_left(node.left.take().unwrap()));
        }
        return rotate_right(node);
    }
    if b < -1 {
        if key < node.right.as_ref().unwrap().key {
            node.right = Some(rotate_right(node.right.take().unwrap()));
        }
        return rotate_left(node);
    }
    node
}

fn contains(mut link: &Link, key: i32) -> bool {
    while let Some(n) = link {
        if key == n.key {
            return true;
        }
        link = if key < n.key { &n.left } else { &n.right };
    }
    false
}

fn main() {
    let mut root: Link = None;
    for k in 1..=15 {
        root = Some(insert(root, k));
    }
    println!("height {}", h(&root)); // 4
    println!("{} {}", contains(&root, 9), contains(&root, 99)); // true false
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type node struct {
	key, height int
	left, right *node
}

func h(n *node) int {
	if n == nil {
		return 0
	}
	return n.height
}

func update(n *node)      { n.height = 1 + max(h(n.left), h(n.right)) }
func balance(n *node) int { return h(n.left) - h(n.right) }

func rotateRight(z *node) *node {
	y := z.left
	z.left, y.right = y.right, z
	update(z)
	update(y)
	return y
}

func rotateLeft(z *node) *node {
	y := z.right
	z.right, y.left = y.left, z
	update(z)
	update(y)
	return y
}

func insert(n *node, key int) *node {
	if n == nil {
		return &node{key: key, height: 1}
	}
	switch {
	case key < n.key:
		n.left = insert(n.left, key)
	case key > n.key:
		n.right = insert(n.right, key)
	default:
		return n
	}
	update(n)
	if b := balance(n); b > 1 {
		if key > n.left.key {
			n.left = rotateLeft(n.left)
		}
		return rotateRight(n)
	} else if b < -1 {
		if key < n.right.key {
			n.right = rotateRight(n.right)
		}
		return rotateLeft(n)
	}
	return n
}

func inOrder(n *node, out []int) []int {
	if n == nil {
		return out
	}
	out = inOrder(n.left, out)
	out = append(out, n.key)
	return inOrder(n.right, out)
}

func main() {
	var root *node
	for k := 1; k <= 15; k++ {
		root = insert(root, k)
	}
	fmt.Println("height", h(root))       // 4
	fmt.Println(inOrder(root, nil)[:5]) // [1 2 3 4 5]
}
```

</div>
</div>

### Mistakes that bite

- **Updating heights in the wrong order during a rotation.** The node that moves down must be updated first, because the node that moves up depends on it.
- **Choosing the case from balance factors of the wrong node.** For insert you can compare the new key with the child's key, as above. For delete you must look at the child's balance factor instead, since there is no "new key".
- **Forgetting to reattach the rotated subtree.** A rotation returns a new subtree root; the parent's pointer must be updated to it.
- **Recomputing heights recursively.** Height must be stored in each node. Computing it on demand turns every insert into `O(n)`.

## Where it is used

AVL trees are less common in standard libraries than red-black trees, but show up where reads dominate or where a simple, strict invariant is valuable:

- **Windows.** The kernel runtime library exposes AVL-based generic tables (`RtlInsertElementGenericTableAvl`), and Windows has used AVL trees to track each process's virtual memory regions.
- **Functional languages.** OCaml's standard `Map` and `Set` are height-balanced trees in the AVL family (with a slightly relaxed tolerance). The rule is easy to maintain when every update builds new nodes instead of modifying old ones.
- **Read-heavy in-memory indexes.** The tighter height bound means fewer comparisons per lookup than a red-black tree, which pays off when lookups vastly outnumber updates.
- **Teaching and testing.** AVL is the standard first example of self-balancing because the invariant is easy to state and to check in a test.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- Lookups heavily outnumber inserts and deletes.
- You need guaranteed `O(log n)` and the shallowest practical tree.
- You want a balanced tree whose invariant is easy to test.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- Writes are frequent. Red-black trees do fewer rotations per update.
- Data lives on disk or the tree is very large. B-trees touch far fewer pages.
- Your language already provides a balanced ordered map. Use it.

</div>
</div>

## Drawbacks

- **More rotations on updates** than red-black trees, especially on delete, which can rotate at every level on the way up.
- **Per-node height or balance field**, though this is small.
- **More complex delete** than insert, and easy to get subtly wrong.
- **Still pointer-based**, with the usual cache-miss costs.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Balanced BST with cheaper updates | [Red-black tree][red-black-tree] | Looser balance, at most two or three rotations per update. |
| Ordered map in production code | Standard library (`TreeMap`, `std::map`, `BTreeMap`, `sortedcontainers`) | Tested, tuned, and often faster in practice. |
| Very large or disk-resident data | B-tree / B+ tree | Shallow and wide; fewer cache misses and disk reads. |
| Simpler code with expected `O(log n)` | Treap or [skip list][skip-lists] | Randomization replaces careful case analysis. |
| Frequently accessed keys to be fast | Splay tree | Recently used keys move to the root; amortized `O(log n)`. |

## Check yourself

<details class="check">
<summary>A node has a left subtree of height 3 and a right subtree of height 1. Is the tree a valid AVL tree?</summary>
<p>No. The balance factor is +2. A rotation is needed at this node.</p>
</details>

<details class="check">
<summary>Why does a zig-zag (left-right) case need two rotations?</summary>
<p>A single right rotation would move the middle key's subtree to the other side and leave the tree just as unbalanced, mirrored. Rotating the child first turns the zig-zag into a straight line, which one rotation can fix.</p>
</details>

<details class="check">
<summary>What is the most rotations a single AVL insert can trigger?</summary>
<p>One single rotation or one double rotation. After it, the subtree's height is what it was before the insert, so no ancestor changes.</p>
</details>

[red-black-tree]: <{{ '/data-structures/trees/red-black-tree/' | relative_url }}>
[skip-lists]: <{{ '/data-structures/lists/skip-lists/' | relative_url }}>
