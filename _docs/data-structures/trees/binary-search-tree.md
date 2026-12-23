---
title: Binary Search Tree
description: One rule about left and right turns a tree into something you can search by halving, while still letting you insert anywhere. Learn the rule, the three kinds of deletion, and the ordinary input that ruins it.
level: Beginner
time: 40 min
prereqs:
  - /data-structures/trees/binary-tree/
next:
  - /data-structures/trees/avl-tree/
  - /data-structures/trees/red-black-tree/
  - /data-structures/storage/b-tree/
---

## The problem

A doctor sees each patient for 30 minutes. Bookings come in all day, in any order. Someone asks for 10:40. Is that possible?

You must look at the two **neighbours in time**: the last appointment before 10:40, and the first one after. If one of them is less than 30 minutes away, the answer is no. If there is room, the new appointment goes in between.

A [hash table](/data-structures/hashing/hash-table/) can tell you whether 10:40 itself is booked, and nothing about what is near it. A sorted array finds neighbours by halving, in 20 steps for a million, and then shifts half a million entries to make room. A linked list makes room at once, and must be walked to find the place.

So we want both: **the halving of a sorted array, and the easy insertion of a linked list.** The trick is to store the halving itself.

## Building the idea

Here are nine keys, to be used throughout: 20, 30, 35, 40, 50, 60, 65, 70, 80.

### Step 1: Freeze the halving

How do you search a sorted array? Look at the middle, 50. Looking for 65? It is larger, so forget the left half. Look at the middle of the right half, 70. Smaller, so go left. Then 60, then 65.

The interesting thing is that **the same middles are looked at every time**. First always 50, then always 30 or 70. (Four keys have two middles. Take either, as long as it is always the same.) So why keep the array at all? Write down just the middles, with an arrow to the next middle on each side:

```text
             50
          /      \
        30        70
       /  \      /  \
     20    40  60    80
          /      \
        35        65
```

That is a [binary tree](/data-structures/trees/binary-tree/) with one rule:

> Everything in the left tree of a node is smaller than the node, and everything in the right tree is larger.

Read "everything" slowly. It is not about the two children. It is about *all* nodes below, however deep. That is what lets a search throw away half of the tree with a single comparison.

### Step 2: Search

Start at the root. Equal? Found. Smaller? Go left. Larger? Go right. If you fall off the tree, it is not there.

Looking for 65: 50, right, 70, left, 60, right, 65. Four looks among nine keys. You need at most as many looks as the tree is tall.

### Step 3: Insert where the search falls off

Where should 55 go? Search for it: 50, right, 70, left, 60, left, and there is nothing. **That empty place is exactly where 55 belongs.** Anyone who looks for 55 later will take the same turns and arrive there. So hang it there. Nothing else moves. No shifting at all.

### Step 4: Nearest neighbours

The doctor's question was: what is the first appointment at or after 55?

Search for 55 again and watch the turns. At 50 you go right: too small, not a candidate. At 70 you go left: 70 is a candidate, but there may be a smaller one. At 60 you go left again: 60 is better. Then you fall off. The best candidate was **the last node where you turned left**. So 60.

A search that fails is not wasted. It passes right between the two neighbours, and you only have to remember them.

### Step 5: In order, for free

Visit the left tree, then the node, then the right tree. Everything smaller comes first, then the node, then everything larger. So the keys come out sorted: 20, 30, 35, 40, 50, 60, 65, 70, 80. No sorting was needed, because the order was built in all along.

For a range such as 35 to 65, do the same walk and skip any side that cannot contain anything useful. At 30, everything on the left is smaller than 30, so do not go there.

### Step 6: Delete, in three cases

**No children** (20). Just take it off.

**One child** (60, whose only child is 65). Let the child move up into its place. Is that allowed? The whole tree around 65 was already inside "less than 70 and more than 50", so it fits.

**Two children** (50). Now there are two trees to keep and only one place. We need a new key for this spot that is larger than everything on the left and smaller than everything on the right. Only two keys can do that: the largest one on the left, or the **smallest one on the right**. Take the second. Go right once, then left as far as possible: 70, 60. So 60 moves to the root.

And who fills the hole that 60 leaves? It was the leftmost, so it has no left child. That makes its removal one of the two easy cases. **The hard case is turned into an easy one by swapping it with its neighbour in order.**

### Step 7: The input that ruins it

The steps so far cost as much as the tree is tall. How tall does it get? That depends entirely on the **order in which the keys arrive**.

Insert 1, 2, 3, 4, 5 in that order. Each is larger than all before, so each goes to the right of the last. You have built a linked list with extra steps. Our program tries both orders:

```text
1,000 shuffled keys: height 26
  500 sorted keys:   height 500
```

A thousand keys in random order gave a height of 26, and the best possible is 10. That is fine. Half as many in sorted order gave 500. And sorted input is not a rare accident. Times, dates, order numbers and names from a file are all sorted, or nearly.

So a plain search tree is a promise that depends on luck. [AVL trees](/data-structures/trees/avl-tree/) and [red-black trees](/data-structures/trees/red-black-tree/) repair their shape as they grow, and turn it into a guarantee. All of them keep the rule from Step 1, and searching is the same in every one.

## What people get wrong

- **"I check that each left child is smaller and each right child is larger, so the tree is valid."** This is the classic mistake. In the tree with root 50, left child 30, and 30's right child 60, every parent and child look fine. But 60 is on the left side of 50. Each node must fit between limits that come from *all* nodes above it.
- **"Search takes `log n` steps."** It takes *height* steps. Those are the same only while the tree is balanced.
- **"To delete a node with two children, move one of the children up."** Then what about that child's own second tree? There is no room for it.
- **"Duplicates go left."** Or right, or are refused, or are counted. Decide once. If insertion and search do not agree, keys get lost. The simplest is to keep a counter in the node.

## Try it yourself

This is the tree from the text.

{% include viz.html type="bst" %}

1. Set **Value** to 65 and press **Search**. Then search for 55, and see where it falls off.
2. **Insert** 55. Did anything move?
3. **Delete** 60, then 50. Before each, say which case it is and which key will move.
4. Press **Rebuild from sorted input**. Then search for 70, and count.

## Operations and their cost

`h` is the height: two to three times `log₂ n` for keys in random order, and `n` in the worst case.

| Operation | Random order | Worst | Why |
| --- | --- | --- | --- |
| Search, insert, delete | `O(log n)` | `O(n)` | One way down. |
| Smallest, largest | `O(log n)` | `O(n)` | Always left, or always right. |
| Next key at or above `x` | `O(log n)` | `O(n)` | One way down, with a note of the last left turn. |
| All keys in order | `O(n)` | `O(n)` | Each node once. |
| `k` keys in a range | `O(log n + k)` | `O(n)` | Down to the edges of the range, then everything between them. |

## Build it by hand

### Build 1: The node

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("key", "left", "right")

    def __init__(self, key: int) -> None:
        self.key = key
        self.left: Node | None = None
        self.right: Node | None = None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Tree = Option<Box<Node>>;

struct Node {
    key: i64,
    left: Tree,
    right: Tree,
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Node struct {
	key         int
	left, right *Node
}
```

</div>
</div>

### Build 2: Insert

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def insert(node: Node | None, key: int) -> Node:
    """Returns the tree with `key` in it."""
    if node is None:
        return Node(key)  # fell off the tree: this is where it belongs
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    return node
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn insert(tree: &mut Tree, key: i64) {
    match tree {
        // fell off the tree: this is where it belongs
        None => {
            *tree = Some(Box::new(Node {
                key,
                left: None,
                right: None,
            }))
        }
        Some(node) if key < node.key => insert(&mut node.left, key),
        Some(node) if key > node.key => insert(&mut node.right, key),
        Some(_) => {} // already there
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// insert returns the tree with key in it.
func insert(n *Node, key int) *Node {
	switch {
	case n == nil:
		return &Node{key: key} // fell off the tree: this is where it belongs
	case key < n.key:
		n.left = insert(n.left, key)
	case key > n.key:
		n.right = insert(n.right, key)
	}
	return n
}
```

</div>
</div>

The function calls itself on the smaller tree to one side, as in [Recursion from Zero](/data-structures/foundations/recursion/). In Python and Go, it *returns the tree*, and the parent stores what comes back. When we fall off the tree, the new node is returned and gets hung in the right place, without needing to know the parent. In Rust the function gets a reference to the place itself, as with the arrows in [Singly Linked List](/data-structures/lists/linked-list/singly/).

### Build 3: Find, and find the next one

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def contains(node: Node | None, key: int) -> bool:
    while node is not None and node.key != key:
        node = node.left if key < node.key else node.right
    return node is not None


def at_least(node: Node | None, key: int) -> int | None:
    """The smallest key that is not less than `key`."""
    best = None
    while node is not None:
        if node.key >= key:
            best = node.key  # good enough, but is there a smaller one?
            node = node.left
        else:
            node = node.right
    return best
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn contains(mut tree: &Tree, key: i64) -> bool {
    while let Some(node) = tree {
        if key == node.key {
            return true;
        }
        tree = if key < node.key {
            &node.left
        } else {
            &node.right
        };
    }
    false
}

/// The smallest key that is not less than `key`.
fn at_least(mut tree: &Tree, key: i64) -> Option<i64> {
    let mut best = None;
    while let Some(node) = tree {
        if node.key >= key {
            best = Some(node.key); // good enough, but is there a smaller one?
            tree = &node.left;
        } else {
            tree = &node.right;
        }
    }
    best
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func contains(n *Node, key int) bool {
	for n != nil && n.key != key {
		if key < n.key {
			n = n.left
		} else {
			n = n.right
		}
	}
	return n != nil
}

// atLeast is the smallest key that is not less than key.
func atLeast(n *Node, key int) (best int, ok bool) {
	for n != nil {
		if n.key >= key {
			best, ok = n.key, true // good enough, but is there a smaller one?
			n = n.left
		} else {
			n = n.right
		}
	}
	return best, ok
}
```

</div>
</div>

`contains` needs no recursion, since it only ever goes one way.

### Build 4: In order, and in a range

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def in_order(node: Node | None) -> list[int]:
    if node is None:
        return []
    return in_order(node.left) + [node.key] + in_order(node.right)


def between(node: Node | None, low: int, high: int) -> list[int]:
    if node is None:
        return []
    out = []
    if low < node.key:
        out += between(node.left, low, high)
    if low <= node.key <= high:
        out.append(node.key)
    if node.key < high:
        out += between(node.right, low, high)
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn in_order(tree: &Tree, out: &mut Vec<i64>) {
    if let Some(node) = tree {
        in_order(&node.left, out);
        out.push(node.key);
        in_order(&node.right, out);
    }
}

fn between(tree: &Tree, low: i64, high: i64, out: &mut Vec<i64>) {
    let Some(node) = tree else { return };
    if low < node.key {
        between(&node.left, low, high, out);
    }
    if (low..=high).contains(&node.key) {
        out.push(node.key);
    }
    if node.key < high {
        between(&node.right, low, high, out);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func inOrder(n *Node) []int {
	if n == nil {
		return nil
	}
	return append(append(inOrder(n.left), n.key), inOrder(n.right)...)
}

func between(n *Node, low, high int) (out []int) {
	if n == nil {
		return nil
	}
	if low < n.key {
		out = append(out, between(n.left, low, high)...)
	}
	if low <= n.key && n.key <= high {
		out = append(out, n.key)
	}
	if n.key < high {
		out = append(out, between(n.right, low, high)...)
	}
	return out
}
```

</div>
</div>

### Build 5: Delete

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def delete(node: Node | None, key: int) -> Node | None:
    """Returns the tree without `key`."""
    if node is None:
        return None
    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    elif node.left is None:
        return node.right  # no child, or only the right one: it moves up
    elif node.right is None:
        return node.left
    else:
        next_up = node.right
        while next_up.left is not None:
            next_up = next_up.left  # the smallest key that is larger
        node.key = next_up.key
        node.right = delete(node.right, next_up.key)
    return node
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn delete(tree: &mut Tree, key: i64) {
    let Some(node) = tree else { return };
    if key < node.key {
        delete(&mut node.left, key);
    } else if key > node.key {
        delete(&mut node.right, key);
    } else if node.left.is_none() {
        *tree = node.right.take(); // no child, or only the right one: it moves up
    } else if node.right.is_none() {
        *tree = node.left.take();
    } else {
        node.key = take_smallest(&mut node.right); // the smallest key that is larger
    }
}

fn take_smallest(tree: &mut Tree) -> i64 {
    let node = tree.as_mut().expect("the tree is not empty");
    if node.left.is_some() {
        return take_smallest(&mut node.left);
    }
    let key = node.key;
    *tree = node.right.take();
    key
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// remove returns the tree without key.
func remove(n *Node, key int) *Node {
	switch {
	case n == nil:
		return nil
	case key < n.key:
		n.left = remove(n.left, key)
	case key > n.key:
		n.right = remove(n.right, key)
	case n.left == nil:
		return n.right // no child, or only the right one: it moves up
	case n.right == nil:
		return n.left
	default:
		nextUp := n.right
		for nextUp.left != nil {
			nextUp = nextUp.left // the smallest key that is larger
		}
		n.key = nextUp.key
		n.right = remove(n.right, nextUp.key)
	}
	return n
}
```

</div>
</div>

The two easy cases take two lines, and the case with no children is covered by the first of them: the right side is empty, so "nothing" moves up.

### Build 6: A checker

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
INF = float("inf")


def is_search_tree(node: Node | None, low: float = -INF, high: float = INF) -> bool:
    if node is None:
        return True
    return (
        low < node.key < high
        and is_search_tree(node.left, low, node.key)
        and is_search_tree(node.right, node.key, high)
    )


def height(node: Node | None) -> int:
    return 0 if node is None else 1 + max(height(node.left), height(node.right))

def build(keys: list[int]) -> Node | None:
    root = None
    for key in keys:
        root = insert(root, key)
    return root
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn is_search_tree(tree: &Tree, low: i64, high: i64) -> bool {
    match tree {
        None => true,
        Some(node) => {
            low < node.key
                && node.key < high
                && is_search_tree(&node.left, low, node.key)
                && is_search_tree(&node.right, node.key, high)
        }
    }
}

fn height(tree: &Tree) -> usize {
    tree.as_ref()
        .map_or(0, |node| 1 + height(&node.left).max(height(&node.right)))
}

fn build(keys: &[i64]) -> Tree {
    let mut root = None;
    keys.iter().for_each(|&key| insert(&mut root, key));
    root
}

fn show(keys: &[i64]) -> String {
    keys.iter()
        .map(i64::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}

fn sorted(tree: &Tree) -> String {
    let mut keys = Vec::new();
    in_order(tree, &mut keys);
    show(&keys)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func isSearchTree(n *Node, low, high int) bool {
	return n == nil || low < n.key && n.key < high &&
		isSearchTree(n.left, low, n.key) && isSearchTree(n.right, n.key, high)
}

func height(n *Node) int {
	if n == nil {
		return 0
	}
	return 1 + max(height(n.left), height(n.right))
}

func build(keys []int) (root *Node) {
	for _, key := range keys {
		root = insert(root, key)
	}
	return root
}

func show(keys []int) string { return strings.Trim(fmt.Sprint(keys), "[]") }

func orNone(key int, ok bool) string {
	if !ok {
		return "None"
	}
	return fmt.Sprint(key)
}
```

</div>
</div>

The limits travel **down**. Going left, the node becomes the new upper limit. Going right, it becomes the new lower limit. `build` only inserts a list of keys, one after another.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
root = build([50, 30, 70, 20, 40, 60, 80, 35, 65])
print("in order:   ", *in_order(root), " height", height(root))
print("has 60:     ", contains(root, 60), " has 55:", contains(root, 55))
print("at least 55:", at_least(root, 55), " at least 81:", at_least(root, 81))
print("35 to 65:   ", *between(root, 35, 65))
for key in (20, 60, 50):
    root = delete(root, key)
    ok = is_search_tree(root)
    print(f"delete {key}:  ", *in_order(root), " top", root.key, " valid", ok)

keys, x = [], 1
for _ in range(1_000):
    x = x * 48271 % 2147483647  # looks random, and is the same every time
    keys.append(x)
print("1,000 shuffled keys: height", height(build(keys)))
print("  500 sorted keys:   height", height(build(sorted(keys)[:500])))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let yes = |b| if b { "True" } else { "False" };
let or_none = |key: Option<i64>| key.map_or("None".to_string(), |key| key.to_string());
let mut root = build(&[50, 30, 70, 20, 40, 60, 80, 35, 65]);
println!("in order:    {}  height {}", sorted(&root), height(&root));
println!(
    "has 60:      {}  has 55: {}",
    yes(contains(&root, 60)),
    yes(contains(&root, 55))
);
let (a, b) = (or_none(at_least(&root, 55)), or_none(at_least(&root, 81)));
println!("at least 55: {a}  at least 81: {b}");
let mut some = Vec::new();
between(&root, 35, 65, &mut some);
println!("35 to 65:    {}", show(&some));
for key in [20, 60, 50] {
    delete(&mut root, key);
    let ok = yes(is_search_tree(&root, i64::MIN, i64::MAX));
    let top = root.as_ref().unwrap().key;
    println!("delete {key}:   {}  top {top}  valid {ok}", sorted(&root));
}

let (mut keys, mut x) = (Vec::new(), 1);
for _ in 0..1_000 {
    x = x * 48271 % 2147483647; // looks random, and is the same every time
    keys.push(x);
}
println!("1,000 shuffled keys: height {}", height(&build(&keys)));
keys.sort();
println!(
    "  500 sorted keys:   height {}",
    height(&build(&keys[..500]))
);
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
yes := map[bool]string{true: "True", false: "False"}
root := build([]int{50, 30, 70, 20, 40, 60, 80, 35, 65})
fmt.Println("in order:   ", show(inOrder(root)), " height", height(root))
fmt.Println("has 60:     ", yes[contains(root, 60)], " has 55:", yes[contains(root, 55)])
fmt.Println("at least 55:", orNone(atLeast(root, 55)), " at least 81:", orNone(atLeast(root, 81)))
fmt.Println("35 to 65:   ", show(between(root, 35, 65)))
for _, key := range []int{20, 60, 50} {
	root = remove(root, key)
	ok := yes[isSearchTree(root, math.MinInt, math.MaxInt)]
	fmt.Printf("delete %d:   %s  top %d  valid %s\n", key, show(inOrder(root)), root.key, ok)
}

keys, x := []int{}, 1
for range 1_000 {
	x = x * 48271 % 2147483647 // looks random, and is the same every time
	keys = append(keys, x)
}
fmt.Println("1,000 shuffled keys: height", height(build(keys)))
slices.Sort(keys)
fmt.Println("  500 sorted keys:   height", height(build(keys[:500])))
```

</div>
</div>

```text
in order:    20 30 35 40 50 60 65 70 80  height 4
has 60:      True  has 55: False
at least 55: 60  at least 81: None
35 to 65:    35 40 50 60 65
delete 20:   30 35 40 50 60 65 70 80  top 50  valid True
delete 60:   30 35 40 50 65 70 80  top 50  valid True
delete 50:   30 35 40 65 70 80  top 65  valid True
1,000 shuffled keys: height 26
  500 sorted keys:   height 500
```

Follow the deletions with Step 6: 20 has no children, 60 has one, and 50 has two and is replaced by 65. (By then 60 is gone.)

**Break it on purpose.**

**Break 1: check only the children.** Write the checker the tempting way, and hang a second 60 under the 40 by force, as its right child.

```text
delete 20:   30 35 40 60 50 60 65 70 80  top 50  valid True
delete 60:   30 35 40 60 50 65 70 80  top 50  valid True
delete 50:   30 35 40 60 65 70 80  top 65  valid True
```

It says "valid" while the keys are plainly not in order. Searching for that 60 goes right at the root and never sees it.

**Break 2: lift up a child.** For a node with two children, let the right child simply move up.

```text
delete 50:   65 70 80  top 70  valid True
```

We asked for one key to go, and four are gone. And the tree that is left is perfectly valid, so the checker is happy. **Check the contents as well as the rule**: after each deletion, count.

**Break 3: forget to store what comes back.** In `insert`, write `insert(node.left, key)` without assigning the result.

```text
in order:    50  height 1
has 60:      False  has 55: False
```

Every new node is made correctly and then dropped, because nobody holds on to it.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("key", "left", "right")

    def __init__(self, key: int) -> None:
        self.key = key
        self.left: Node | None = None
        self.right: Node | None = None


def insert(node: Node | None, key: int) -> Node:
    """Returns the tree with `key` in it."""
    if node is None:
        return Node(key)  # fell off the tree: this is where it belongs
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    return node


def contains(node: Node | None, key: int) -> bool:
    while node is not None and node.key != key:
        node = node.left if key < node.key else node.right
    return node is not None


def at_least(node: Node | None, key: int) -> int | None:
    """The smallest key that is not less than `key`."""
    best = None
    while node is not None:
        if node.key >= key:
            best = node.key  # good enough, but is there a smaller one?
            node = node.left
        else:
            node = node.right
    return best


def in_order(node: Node | None) -> list[int]:
    if node is None:
        return []
    return in_order(node.left) + [node.key] + in_order(node.right)


def between(node: Node | None, low: int, high: int) -> list[int]:
    if node is None:
        return []
    out = []
    if low < node.key:
        out += between(node.left, low, high)
    if low <= node.key <= high:
        out.append(node.key)
    if node.key < high:
        out += between(node.right, low, high)
    return out


def delete(node: Node | None, key: int) -> Node | None:
    """Returns the tree without `key`."""
    if node is None:
        return None
    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    elif node.left is None:
        return node.right  # no child, or only the right one: it moves up
    elif node.right is None:
        return node.left
    else:
        next_up = node.right
        while next_up.left is not None:
            next_up = next_up.left  # the smallest key that is larger
        node.key = next_up.key
        node.right = delete(node.right, next_up.key)
    return node


INF = float("inf")


def is_search_tree(node: Node | None, low: float = -INF, high: float = INF) -> bool:
    if node is None:
        return True
    return (
        low < node.key < high
        and is_search_tree(node.left, low, node.key)
        and is_search_tree(node.right, node.key, high)
    )


def height(node: Node | None) -> int:
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


def build(keys: list[int]) -> Node | None:
    root = None
    for key in keys:
        root = insert(root, key)
    return root


if __name__ == "__main__":
    root = build([50, 30, 70, 20, 40, 60, 80, 35, 65])
    print("in order:   ", *in_order(root), " height", height(root))
    print("has 60:     ", contains(root, 60), " has 55:", contains(root, 55))
    print("at least 55:", at_least(root, 55), " at least 81:", at_least(root, 81))
    print("35 to 65:   ", *between(root, 35, 65))
    for key in (20, 60, 50):
        root = delete(root, key)
        ok = is_search_tree(root)
        print(f"delete {key}:  ", *in_order(root), " top", root.key, " valid", ok)

    keys, x = [], 1
    for _ in range(1_000):
        x = x * 48271 % 2147483647  # looks random, and is the same every time
        keys.append(x)
    print("1,000 shuffled keys: height", height(build(keys)))
    print("  500 sorted keys:   height", height(build(sorted(keys)[:500])))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Tree = Option<Box<Node>>;

struct Node {
    key: i64,
    left: Tree,
    right: Tree,
}

fn insert(tree: &mut Tree, key: i64) {
    match tree {
        // fell off the tree: this is where it belongs
        None => {
            *tree = Some(Box::new(Node {
                key,
                left: None,
                right: None,
            }))
        }
        Some(node) if key < node.key => insert(&mut node.left, key),
        Some(node) if key > node.key => insert(&mut node.right, key),
        Some(_) => {} // already there
    }
}

fn contains(mut tree: &Tree, key: i64) -> bool {
    while let Some(node) = tree {
        if key == node.key {
            return true;
        }
        tree = if key < node.key {
            &node.left
        } else {
            &node.right
        };
    }
    false
}

/// The smallest key that is not less than `key`.
fn at_least(mut tree: &Tree, key: i64) -> Option<i64> {
    let mut best = None;
    while let Some(node) = tree {
        if node.key >= key {
            best = Some(node.key); // good enough, but is there a smaller one?
            tree = &node.left;
        } else {
            tree = &node.right;
        }
    }
    best
}

fn in_order(tree: &Tree, out: &mut Vec<i64>) {
    if let Some(node) = tree {
        in_order(&node.left, out);
        out.push(node.key);
        in_order(&node.right, out);
    }
}

fn between(tree: &Tree, low: i64, high: i64, out: &mut Vec<i64>) {
    let Some(node) = tree else { return };
    if low < node.key {
        between(&node.left, low, high, out);
    }
    if (low..=high).contains(&node.key) {
        out.push(node.key);
    }
    if node.key < high {
        between(&node.right, low, high, out);
    }
}

fn delete(tree: &mut Tree, key: i64) {
    let Some(node) = tree else { return };
    if key < node.key {
        delete(&mut node.left, key);
    } else if key > node.key {
        delete(&mut node.right, key);
    } else if node.left.is_none() {
        *tree = node.right.take(); // no child, or only the right one: it moves up
    } else if node.right.is_none() {
        *tree = node.left.take();
    } else {
        node.key = take_smallest(&mut node.right); // the smallest key that is larger
    }
}

fn take_smallest(tree: &mut Tree) -> i64 {
    let node = tree.as_mut().expect("the tree is not empty");
    if node.left.is_some() {
        return take_smallest(&mut node.left);
    }
    let key = node.key;
    *tree = node.right.take();
    key
}

fn is_search_tree(tree: &Tree, low: i64, high: i64) -> bool {
    match tree {
        None => true,
        Some(node) => {
            low < node.key
                && node.key < high
                && is_search_tree(&node.left, low, node.key)
                && is_search_tree(&node.right, node.key, high)
        }
    }
}

fn height(tree: &Tree) -> usize {
    tree.as_ref()
        .map_or(0, |node| 1 + height(&node.left).max(height(&node.right)))
}

fn build(keys: &[i64]) -> Tree {
    let mut root = None;
    keys.iter().for_each(|&key| insert(&mut root, key));
    root
}

fn show(keys: &[i64]) -> String {
    keys.iter()
        .map(i64::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}

fn sorted(tree: &Tree) -> String {
    let mut keys = Vec::new();
    in_order(tree, &mut keys);
    show(&keys)
}

fn main() {
    let yes = |b| if b { "True" } else { "False" };
    let or_none = |key: Option<i64>| key.map_or("None".to_string(), |key| key.to_string());
    let mut root = build(&[50, 30, 70, 20, 40, 60, 80, 35, 65]);
    println!("in order:    {}  height {}", sorted(&root), height(&root));
    println!(
        "has 60:      {}  has 55: {}",
        yes(contains(&root, 60)),
        yes(contains(&root, 55))
    );
    let (a, b) = (or_none(at_least(&root, 55)), or_none(at_least(&root, 81)));
    println!("at least 55: {a}  at least 81: {b}");
    let mut some = Vec::new();
    between(&root, 35, 65, &mut some);
    println!("35 to 65:    {}", show(&some));
    for key in [20, 60, 50] {
        delete(&mut root, key);
        let ok = yes(is_search_tree(&root, i64::MIN, i64::MAX));
        let top = root.as_ref().unwrap().key;
        println!("delete {key}:   {}  top {top}  valid {ok}", sorted(&root));
    }

    let (mut keys, mut x) = (Vec::new(), 1);
    for _ in 0..1_000 {
        x = x * 48271 % 2147483647; // looks random, and is the same every time
        keys.push(x);
    }
    println!("1,000 shuffled keys: height {}", height(&build(&keys)));
    keys.sort();
    println!(
        "  500 sorted keys:   height {}",
        height(&build(&keys[..500]))
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"slices"
	"strings"
)

type Node struct {
	key         int
	left, right *Node
}

// insert returns the tree with key in it.
func insert(n *Node, key int) *Node {
	switch {
	case n == nil:
		return &Node{key: key} // fell off the tree: this is where it belongs
	case key < n.key:
		n.left = insert(n.left, key)
	case key > n.key:
		n.right = insert(n.right, key)
	}
	return n
}

func contains(n *Node, key int) bool {
	for n != nil && n.key != key {
		if key < n.key {
			n = n.left
		} else {
			n = n.right
		}
	}
	return n != nil
}

// atLeast is the smallest key that is not less than key.
func atLeast(n *Node, key int) (best int, ok bool) {
	for n != nil {
		if n.key >= key {
			best, ok = n.key, true // good enough, but is there a smaller one?
			n = n.left
		} else {
			n = n.right
		}
	}
	return best, ok
}

func inOrder(n *Node) []int {
	if n == nil {
		return nil
	}
	return append(append(inOrder(n.left), n.key), inOrder(n.right)...)
}

func between(n *Node, low, high int) (out []int) {
	if n == nil {
		return nil
	}
	if low < n.key {
		out = append(out, between(n.left, low, high)...)
	}
	if low <= n.key && n.key <= high {
		out = append(out, n.key)
	}
	if n.key < high {
		out = append(out, between(n.right, low, high)...)
	}
	return out
}

// remove returns the tree without key.
func remove(n *Node, key int) *Node {
	switch {
	case n == nil:
		return nil
	case key < n.key:
		n.left = remove(n.left, key)
	case key > n.key:
		n.right = remove(n.right, key)
	case n.left == nil:
		return n.right // no child, or only the right one: it moves up
	case n.right == nil:
		return n.left
	default:
		nextUp := n.right
		for nextUp.left != nil {
			nextUp = nextUp.left // the smallest key that is larger
		}
		n.key = nextUp.key
		n.right = remove(n.right, nextUp.key)
	}
	return n
}

func isSearchTree(n *Node, low, high int) bool {
	return n == nil || low < n.key && n.key < high &&
		isSearchTree(n.left, low, n.key) && isSearchTree(n.right, n.key, high)
}

func height(n *Node) int {
	if n == nil {
		return 0
	}
	return 1 + max(height(n.left), height(n.right))
}

func build(keys []int) (root *Node) {
	for _, key := range keys {
		root = insert(root, key)
	}
	return root
}

func show(keys []int) string { return strings.Trim(fmt.Sprint(keys), "[]") }

func orNone(key int, ok bool) string {
	if !ok {
		return "None"
	}
	return fmt.Sprint(key)
}

func main() {
	yes := map[bool]string{true: "True", false: "False"}
	root := build([]int{50, 30, 70, 20, 40, 60, 80, 35, 65})
	fmt.Println("in order:   ", show(inOrder(root)), " height", height(root))
	fmt.Println("has 60:     ", yes[contains(root, 60)], " has 55:", yes[contains(root, 55)])
	fmt.Println("at least 55:", orNone(atLeast(root, 55)), " at least 81:", orNone(atLeast(root, 81)))
	fmt.Println("35 to 65:   ", show(between(root, 35, 65)))
	for _, key := range []int{20, 60, 50} {
		root = remove(root, key)
		ok := yes[isSearchTree(root, math.MinInt, math.MaxInt)]
		fmt.Printf("delete %d:   %s  top %d  valid %s\n", key, show(inOrder(root)), root.key, ok)
	}

	keys, x := []int{}, 1
	for range 1_000 {
		x = x * 48271 % 2147483647 // looks random, and is the same every time
		keys = append(keys, x)
	}
	fmt.Println("1,000 shuffled keys: height", height(build(keys)))
	slices.Sort(keys)
	fmt.Println("  500 sorted keys:   height", height(build(keys[:500])))
}
```

</div>
</div>

## In your standard library

| | Ordered structure | Next key at or above `x` | Range |
| --- | --- | --- | --- |
| Python | None. Use a sorted list with `bisect`. | `a[i]` with `i = bisect_left(a, x)`, if `i < len(a)` | A slice between two bisections |
| Rust | `BTreeMap`, `BTreeSet` | `s.range(x..).next()` | `s.range(low..=high)` |
| Go | None. Use a sorted slice. | `slices.BinarySearch(a, x)` | A slice between two searches |

Rust's is a [B-tree](/data-structures/storage/b-tree/), which answers the same questions as a search tree with fewer trips to memory. C++ (`std::map`) and Java (`TreeMap`) use [red-black trees](/data-structures/trees/red-black-tree/).

The sorted lists in Python and Go shift items on each insertion. As the [skip list page](/data-structures/lists/skip-lists/) shows, that is fine up to about 100,000 items.

## Put it to work

### The doctor's calendar

*Accept an appointment only if it is at least 30 minutes away from every other one.*

Only two others can be in the way: the one just before and the one just after. For everything further away, those two are in between.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from bisect import bisect_left


class Calendar:
    """Appointments of 30 minutes, given as minutes after midnight."""

    def __init__(self) -> None:
        self.starts: list[int] = []  # always sorted

    def book(self, start: int) -> bool:
        i = bisect_left(self.starts, start)  # the first one not before `start`
        if i < len(self.starts) and self.starts[i] < start + 30:
            return False  # the next patient comes before we are done
        if i > 0 and self.starts[i - 1] > start - 30:
            return False  # the previous one is still here
        self.starts.insert(i, start)
        return True


if __name__ == "__main__":
    day = Calendar()
    for clock in ["10:00", "11:00", "10:40", "10:30", "09:30", "10:15"]:
        hours, minutes = map(int, clock.split(":"))
        print(clock, "booked" if day.book(60 * hours + minutes) else "no")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeSet;

/// Appointments of 30 minutes, given as minutes after midnight.
#[derive(Default)]
struct Calendar {
    starts: BTreeSet<i32>,
}

impl Calendar {
    fn book(&mut self, start: i32) -> bool {
        // anyone who starts less than 30 minutes before or after us is in the way
        if self.starts.range(start - 29..start + 30).next().is_some() {
            return false;
        }
        self.starts.insert(start)
    }
}

fn main() {
    let mut day = Calendar::default();
    for clock in ["10:00", "11:00", "10:40", "10:30", "09:30", "10:15"] {
        let (hours, minutes) = clock.split_once(':').unwrap();
        let start = 60 * hours.parse::<i32>().unwrap() + minutes.parse::<i32>().unwrap();
        println!("{clock} {}", if day.book(start) { "booked" } else { "no" });
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
)

// Calendar holds appointments of 30 minutes, given as minutes after midnight.
type Calendar struct {
	starts []int // always sorted
}

func (c *Calendar) Book(start int) bool {
	i, _ := slices.BinarySearch(c.starts, start) // the first one not before start
	if i < len(c.starts) && c.starts[i] < start+30 {
		return false // the next patient comes before we are done
	}
	if i > 0 && c.starts[i-1] > start-30 {
		return false // the previous one is still here
	}
	c.starts = slices.Insert(c.starts, i, start)
	return true
}

func main() {
	day := &Calendar{}
	for _, clock := range []string{"10:00", "11:00", "10:40", "10:30", "09:30", "10:15"} {
		var hours, minutes int
		fmt.Sscanf(clock, "%d:%d", &hours, &minutes)
		if day.Book(60*hours + minutes) {
			fmt.Println(clock, "booked")
		} else {
			fmt.Println(clock, "no")
		}
	}
}
```

</div>
</div>

```text
10:00 booked
11:00 booked
10:40 no
10:30 booked
09:30 booked
10:15 no
```

This is written with the library. With the tree on this page, it is `at_least(root, start)` and its mirror image, "at most". The code is short, and what matters is seeing that the question is about **neighbours in order**. The same pattern gives the best price at or below your limit, the last backup before a certain moment, and the server that is next on a ring.

### Where does this value stand?

*Response times come in all the time. At any moment, tell the value that 99 percent of the requests stay under.*

That is the value at position 99 percent in sorted order: find *the k-th smallest*. In a sorted array, it is simply `a[k]`. In a tree, you do not know how many are on the left. Unless you write it down.

Give each node a **size**: how many values are in its whole tree. Then at each node you know the position of the node itself. Is `k` within the left side? Go left. Otherwise subtract what you skipped, and go right.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    def __init__(self, key: int) -> None:
        self.key, self.copies = key, 1
        self.size = 1  # how many values are in this tree, this node included
        self.left: Node | None = None
        self.right: Node | None = None


def size(node: Node | None) -> int:
    return node.size if node else 0


def insert(node: Node | None, key: int) -> Node:
    if node is None:
        return Node(key)
    node.size += 1  # it will end up somewhere in here
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    else:
        node.copies += 1
    return node


def kth(node: Node, k: int) -> int:
    """The k-th smallest value, counting from 1."""
    smaller = size(node.left)
    if k <= smaller:
        return kth(node.left, k)
    if k <= smaller + node.copies:
        return node.key
    return kth(node.right, k - smaller - node.copies)


def below(node: Node | None, key: int) -> int:
    """How many values are smaller than `key`?"""
    if node is None:
        return 0
    if key <= node.key:
        return below(node.left, key)
    return size(node.left) + node.copies + below(node.right, key)


if __name__ == "__main__":
    times, x = None, 1
    for _ in range(20_000):
        x = x * 48271 % 2147483647
        times = insert(times, 5 + x % 100 * (x % 7 == 0) * 9 + x % 40)  # mostly quick
    for percent in (50, 95, 99):
        print(f"{percent}% of requests took at most {kth(times, 20_000 * percent // 100)} ms")
    print(f"under 100 ms: {below(times, 100) / 20_000:.1%}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Default)]
struct Node {
    key: u64,
    copies: usize,
    size: usize, // how many values are in this tree, this node included
    left: Tree,
    right: Tree,
}

type Tree = Option<Box<Node>>;

fn size(tree: &Tree) -> usize {
    tree.as_ref().map_or(0, |node| node.size)
}

fn insert(tree: &mut Tree, key: u64) {
    let node = tree.get_or_insert_with(|| {
        Box::new(Node {
            key,
            ..Node::default()
        })
    });
    node.size += 1; // it will end up somewhere in here
    match key.cmp(&node.key) {
        std::cmp::Ordering::Less => insert(&mut node.left, key),
        std::cmp::Ordering::Greater => insert(&mut node.right, key),
        std::cmp::Ordering::Equal => node.copies += 1,
    }
}

/// The k-th smallest value, counting from 1.
fn kth(tree: &Tree, k: usize) -> Option<u64> {
    let node = tree.as_ref()?;
    let smaller = size(&node.left);
    if k <= smaller {
        kth(&node.left, k)
    } else if k <= smaller + node.copies {
        Some(node.key)
    } else {
        kth(&node.right, k - smaller - node.copies)
    }
}

/// How many values are smaller than `key`?
fn below(tree: &Tree, key: u64) -> usize {
    match tree {
        None => 0,
        Some(node) if key <= node.key => below(&node.left, key),
        Some(node) => size(&node.left) + node.copies + below(&node.right, key),
    }
}

fn main() {
    let (mut times, mut x) = (None, 1_u64);
    for _ in 0..20_000 {
        x = x * 48271 % 2147483647;
        let slow = if x % 7 == 0 { x % 100 * 9 } else { 0 }; // mostly quick
        insert(&mut times, 5 + slow + x % 40);
    }
    for percent in [50, 95, 99] {
        let ms = kth(&times, 20_000 * percent / 100).unwrap();
        println!("{percent}% of requests took at most {ms} ms");
    }
    println!("under 100 ms: {:.1}%", below(&times, 100) as f64 / 200.0);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Node struct {
	key, copies int
	size        int // how many values are in this tree, this node included
	left, right *Node
}

func size(n *Node) int {
	if n == nil {
		return 0
	}
	return n.size
}

func insert(n *Node, key int) *Node {
	if n == nil {
		return &Node{key: key, copies: 1, size: 1}
	}
	n.size++ // it will end up somewhere in here
	switch {
	case key < n.key:
		n.left = insert(n.left, key)
	case key > n.key:
		n.right = insert(n.right, key)
	default:
		n.copies++
	}
	return n
}

// kth is the k-th smallest value, counting from 1.
func kth(n *Node, k int) int {
	smaller := size(n.left)
	switch {
	case k <= smaller:
		return kth(n.left, k)
	case k <= smaller+n.copies:
		return n.key
	default:
		return kth(n.right, k-smaller-n.copies)
	}
}

// below: how many values are smaller than key?
func below(n *Node, key int) int {
	switch {
	case n == nil:
		return 0
	case key <= n.key:
		return below(n.left, key)
	default:
		return size(n.left) + n.copies + below(n.right, key)
	}
}

func main() {
	var times *Node
	x := 1
	for range 20_000 {
		x = x * 48271 % 2147483647
		slow := 0
		if x%7 == 0 {
			slow = x % 100 * 9 // mostly quick
		}
		times = insert(times, 5+slow+x%40)
	}
	for _, percent := range []int{50, 95, 99} {
		fmt.Printf("%d%% of requests took at most %d ms\n", percent, kth(times, 20_000*percent/100))
	}
	fmt.Printf("under 100 ms: %.1f%%\n", float64(below(times, 100))/200)
}
```

</div>
</div>

```text
50% of requests took at most 28 ms
95% of requests took at most 595 ms
99% of requests took at most 855 ms
under 100 ms: 86.7%
```

Half of the requests take less than 28 ms, and one in a hundred takes more than 855. That is why people do not trust averages.

The size is easy to maintain, since an insertion adds one to each node it passes. This is a general recipe, called an **augmented tree**: store in each node a fact about everything below it, provided you can compute it from the two children. Sums, largest values and counts all work. The [segment tree](/data-structures/trees/segment-tree/) is built on that alone.

## Where it is used

Plain search trees are rare in practice, because of Step 7. Their descendants are everywhere:

- **Ordered maps** in C++, Java and Rust.
- **Database indexes**, which are the same idea with hundreds of keys in each node: [B-trees](/data-structures/storage/b-tree/).
- **Linux** keeps its running tasks in a tree ordered by how much time they have had, and each process's areas of memory in a tree ordered by address.
- **Order books.** An exchange keeps the prices on offer sorted, to match the best one first.
- **Games** use a tree over space, not over numbers, to decide what to draw: a relative of the [k-d tree](/data-structures/trees/k-d-tree/).

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Keys arrive all the time, and you need order: neighbours, ranges, the smallest, the k-th.
- You need to attach extra information to parts of the order.
- You learn the balanced trees. Every one of them starts from here.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- You only ask "is it there?". Use a hash table.
- All data is there before the first question. Sort an array.
- Input may be sorted, and nobody balances the tree.

</div>
</div>

## Drawbacks

- **No guarantee.** Sorted input makes it a linked list, and anyone who controls the input can do that on purpose.
- **Memory.** Two arrows and an allocation for each key.
- **Slow steps.** Each step follows an arrow to a different place in memory. A sorted array with the same number of steps is faster.
- **Many deletions make it lopsided.** Always taking the replacement from the right side wears the right side down.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Any real program that needs order | [Red-black tree](/data-structures/trees/red-black-tree/), [B-tree](/data-structures/storage/b-tree/) or [skip list](/data-structures/lists/skip-lists/) | The same operations, always `O(log n)`. |
| Only exact lookups | [Hash table](/data-structures/hashing/hash-table/) | `O(1)`. |
| Data that never changes | Sorted array and [binary search](/algorithms/searching/binary-search/) | Smaller, and faster to search. |
| Only ever the smallest | [Heap](/data-structures/trees/heaps/) | Less order to maintain, and no pointers. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "the next larger one", "the last one before" | Neighbours in an order. |
| "everything between two dates" | A piece of the order. |
| One of these, and "new ones keep coming" | You cannot simply sort once. |

**Change one sentence.** "Print all names in order, at the end of the day." Collect them and sort. "Show all names in order, *at any moment* of the day." Now the order has to be there all the time, and that is a search tree.

**The question that decides.** If I stand at any value, do I know whether to go left or right? If "smaller" and "larger" say nothing about where to look, the tree does not help.

## Check yourself

<details class="check">
<summary>Insert 4, 2, 6, 1, 3 into an empty tree. Then insert them in the order 1, 2, 3, 4, 6. What are the heights?</summary>
<p>3 and 5. The same keys, in a different order.</p>
</details>

<details class="check">
<summary>In the tree of this page, which key replaces 30 when it is deleted? Which could replace it instead?</summary>
<p>35, the smallest on its right (go to 40, then left). The largest on its left, 20, would also do.</p>
</details>

<details class="check">
<summary>Why can the smallest key on the right side never have a left child?</summary>
<p>A left child would be smaller still, and it would be on the right side too. Then our node would not have been the smallest.</p>
</details>

<details class="check">
<summary>You search for 62 and fall off below 65. Which nodes are the neighbours of 62?</summary>
<p>The path is 50, 70, 60, 65. The last left turn was at 65, so 65 is the next larger. The last right turn was at 60, so 60 is the next smaller.</p>
</details>

<details class="check">
<summary>You save a search tree by writing its keys in sorted order, and rebuild it by inserting them in that order. What happens?</summary>
<p>You get a chain. Write them in the order root, left, right instead, which rebuilds the same shape. Or build from the sorted list by taking the middle as the root each time.</p>
</details>

## Practice

The expected results are in brackets.

1. **Build it balanced.** From a sorted array, build a tree with the smallest possible height. (The keys 1 to 7 need height 3, and 1,000 keys need 10)
2. **The largest key at most `x`.** Write the mirror image of `at_least`. (With the keys 10, 20 and 30: for 25 it is 20, for 20 it is 20, and for 5 there is none)
3. **Two keys that add up.** Are there two keys in the tree with a sum of 100? (In 10 30 45 70 95 there are. In 10 50 95 there are not, since there is only one 50.)
4. **Step by step.** Write an iterator that gives the next key in order each time it is called, with memory for one path only. (In a balanced tree with 1,000 keys, it never remembers more than 10 nodes.)
5. **Two swapped keys.** Exactly two keys of a search tree were swapped by mistake. Find and repair them. (Take a balanced tree of 1 to 7. Swap 2 and 6 once, and 3 and 4 once. Both must come out in order again.)
6. **Rank with deletions.** Add `delete` to the tree with sizes. (Insert 5, 3, 8, 7, 7 and delete the 5. The tree then has size 4, and the node with the 8 has size 1.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The middle is the root. Do the same with both halves.</p>
<p><strong>2.</strong> Remember the last node where you turned <em>right</em>.</p>
<p><strong>3.</strong> Two iterators, one going up from the smallest and one going down from the largest, as in <a href="/algorithms/lists/two-pointers/">Two Pointers</a>.</p>
<p><strong>4.</strong> Keep a stack with the nodes that are waiting to be reported. Push a node and everything to its left. After reporting a node, do the same with its right child.</p>
<p><strong>5.</strong> In sorted order, find the places where a key is larger than the next one. There are one or two such places. Swap the first offender with the last.</p>
<p><strong>6.</strong> Take one off the size of each node on the way down, but only once you know that the key is there. In the case with two children, the replacement moves up with all its copies. So the nodes you pass on the way to it lose <em>that many</em>, and not one. Test it with 5, 3, 8, 7, 7 and delete the 5: the node with the 8 must then have size 1. Better still, write a checker that goes through the whole tree and compares each size with <code>copies + left size + right size</code>.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def balanced(keys: list[int]) -> Node | None:  # 1. the middle goes on top
    if not keys:
        return None
    middle = len(keys) // 2
    node = Node(keys[middle])
    node.left = balanced(keys[:middle])
    node.right = balanced(keys[middle + 1 :])
    return node


def at_most(node: Node | None, key: int) -> int | None:  # 2.
    best = None
    while node is not None:
        if node.key <= key:
            best = node.key  # good enough, but is there a larger one?
            node = node.right
        else:
            node = node.left
    return best


class Walk:  # 4. the stack holds those who are still waiting
    def __init__(self, root: Node | None, backwards: bool = False) -> None:
        self.stack: list[Node] = []
        self.backwards = backwards
        self.most = 0
        self.go_down(root)

    def go_down(self, node: Node | None) -> None:
        while node is not None:
            self.stack.append(node)
            node = node.right if self.backwards else node.left
        self.most = max(self.most, len(self.stack))

    def next(self) -> int | None:
        if not self.stack:
            return None
        node = self.stack.pop()
        self.go_down(node.left if self.backwards else node.right)
        return node.key


def two_with_sum(root: Node | None, wanted: int) -> bool:  # 3. from both ends
    small, large = Walk(root), Walk(root, backwards=True)
    a, b = small.next(), large.next()
    while a is not None and a < b:  # when they meet, it is the same key
        if a + b == wanted:
            return True
        if a + b < wanted:
            a = small.next()
        else:
            b = large.next()
    return False


def repair(root: Node | None) -> None:  # 5. the places where it goes backwards
    first = second = before = None

    def walk(node: Node | None) -> None:
        nonlocal first, second, before
        if node is None:
            return
        walk(node.left)
        if before is not None and before.key > node.key:
            first = first or before  # only at the first such place
            second = node  # at each of them, so the last one stays
        before = node
        walk(node.right)

    walk(root)
    if first is not None:
        first.key, second.key = second.key, first.key


def find(node: Node, key: int) -> Node:
    while node.key != key:
        node = node.left if key < node.key else node.right
    return node


if __name__ == "__main__":
    print([height(balanced(list(range(n)))) for n in (7, 1000)])
    tens = balanced([10, 20, 30])
    print(at_most(tens, 25), at_most(tens, 20), at_most(tens, 5))
    print(two_with_sum(balanced([10, 30, 45, 70, 95]), 100), end=" ")
    print(two_with_sum(balanced([10, 50, 95]), 100))
    walk = Walk(balanced(list(range(1000))))
    keys = [walk.next() for _ in range(1000)]
    print(keys == list(range(1000)), walk.next(), "most:", walk.most)
    for a, b in ((2, 6), (3, 4)):
        root = balanced(list(range(1, 8)))
        one, other = find(root, a), find(root, b)
        one.key, other.key = b, a
        broken = in_order(root)
        repair(root)
        print(broken, in_order(root))
```

This goes below the program from [Where does this value stand?](#where-does-this-value-stand), in place of its last part.

```python
# Goes below the program from "Where does this value stand?".
def delete(node: Node | None, key: int) -> Node | None:  # 6. one copy of `key`
    if below(node, key + 1) == below(node, key):
        return node  # it is not there, so no size may change
    return take_out(node, key, 1)


def take_out(node: Node, key: int, copies: int) -> Node | None:
    """The key is there. Take out so many copies of it."""
    node.size -= copies  # everybody on the way loses that many
    if key < node.key:
        node.left = take_out(node.left, key, copies)
    elif key > node.key:
        node.right = take_out(node.right, key, copies)
    elif node.copies > copies:
        node.copies -= copies
    elif node.left is None or node.right is None:
        return node.left or node.right
    else:
        next_up = node.right
        while next_up.left is not None:
            next_up = next_up.left
        node.key, node.copies = next_up.key, next_up.copies
        node.right = take_out(node.right, next_up.key, next_up.copies)
    return node


def check(node: Node | None) -> int:
    if node is None:
        return 0
    assert node.size == node.copies + check(node.left) + check(node.right)
    return node.size


if __name__ == "__main__":
    root = None
    for key in (5, 3, 8, 7, 7):
        root = insert(root, key)
    root = delete(root, 5)
    print("size", check(root), " on top:", root.key, " below:", root.right.size)

    root, there, x = None, [], 1
    for _ in range(3000):  # insertions and deletions, mixed
        x = x * 48271 % 2147483647
        key = x % 40
        if x % 5 < 3:
            root = insert(root, key)
            there.append(key)
        else:
            root = delete(root, key)
            if key in there:
                there.remove(key)
        assert check(root) == len(there)
    print([kth(root, k) for k in range(1, len(there) + 1)] == sorted(there))
```

In exercise 5, a swap of two keys that are *not* neighbours gives two places where it goes backwards, as in 1 **6** 3 4 5 **2** 7: 6 before 3, and 5 before 2. The larger one of the first place and the smaller one of the last place are the two. With neighbours, as in 1 2 **4 3** 5, there is only one such place, and both stand there.

In exercise 6, `delete` first asks whether the key is there at all. If you notice only at the bottom that it is missing, all sizes on the way are wrong already.

</details>
