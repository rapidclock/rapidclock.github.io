---
title: AVL Tree
description: A search tree that checks its own balance after every change and repairs it with a small move called a rotation. Learn the one local rule, why it keeps the whole tree short, and how to do the four repairs without memorising them.
level: Intermediate
time: 40 min
prereqs:
  - /data-structures/trees/binary-search-tree/
next:
  - /data-structures/trees/red-black-tree/
  - /data-structures/storage/b-tree/
---

## The problem

A [binary search tree](/data-structures/trees/binary-search-tree/) is fast while it is bushy. Insert the keys 1, 2, 3, 4, 5, 6, 7 in that order, and each one is hung to the right of the last. The result is a chain of height 7. With 100,000 order numbers, it is a chain of height 100,000.

The same seven keys fit in a tree of height 3. So the keys are not the problem. The order of arrival is.

You could rebuild the tree now and then: write out the keys in order, and build a perfect tree from the middle outwards. But that touches every node. Doing it after each insertion costs more than the slow tree did.

We want a tree that **repairs itself a little after each change**, so that it never gets far out of shape. The AVL tree, from 1962, was the first to do so. It is named after its inventors, Adelson-Velsky and Landis.

## Building the idea

### Step 1: A rule that can be checked on the spot

What does "in balance" mean? "Every level is full" is too strict: a tree with 5 keys cannot even do it. "The left and right side of the root are equally tall" is too weak: both sides could be long chains.

AVL trees use a rule that sits between the two, and applies at every node:

> At every node, the heights of the left and the right tree differ by at most 1.

To check it, each node stores the height of its own tree. Then the **lean** of a node is the height of the left side minus the height of the right side. (Books call it the *balance factor*.) Allowed are +1, 0 and −1. An empty side has height 0.

This is the tree in the visual below, with the lean next to each key:

```text
          30 (+1)
         /       \
     20 (+1)    40 (0)
     /
  10 (0)
```

### Step 2: Why a local rule keeps the whole tree short

The rule says nothing about the total height. Could an AVL tree still be tall and thin?

Try to cheat. Build the tallest tree you can with as few keys as possible. For height 1 you need 1 key. For height 2 you need 2. For height 3, one side must have height 2, and the rule then forces the other side to have height at least 1. So you need 1 + 2 + 1 = 4 keys.

Each time it is the same sum: one root, the thinnest tree one level lower, and the thinnest tree two levels lower.

| Height | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fewest keys | 1 | 2 | 4 | 7 | 12 | 20 | 33 | 54 | 88 | 143 |

The numbers grow like Fibonacci numbers, by about 1.6 times per level. Even the best cheat needs exponentially many keys. Turned around: with 100,000 keys the height is at most 23, and with a million at most 28. A perfect tree would have 17 and 20. In general it is at most about `1.44 log₂ n`.

**The rule is checked in one place at a time, and the promise holds for the whole tree.**

### Step 3: Only the path can go wrong

A new key is hung at the bottom, as in any search tree. Whose height can change? Only that of the nodes above it, on the way from the root to the new leaf. Everything else has not even noticed.

So after inserting, walk back up along the same path. At each node, compute the height again and look at the lean. With 100,000 keys that is at most 23 nodes.

### Step 4: The rotation

Insert 5 into the tree above. It lands under 10. Walk up: 10 leans +1, fine. 20 leans **+2**. Its left side has height 2 and its right side is empty.

The left side is too tall, so lift it up. 10 moves to the top, and 20 comes down on its right:

```text
      20                 10
     /                  /  \
   10         →        5    20
   /
  5
```

This is a **rotation**. Is the result still a search tree? 20 is larger than 10, so it may stand on the right of 10. Yes.

But what if 10 already had a right child? That place is now taken by 20. In general the picture has three trees hanging below, A, B and C:

```text
        20                    10
       /  \                  /  \
     10    C        →       A    20
    /  \                        /  \
   A    B                      B    C
```

Read both from left to right: A, 10, B, 20, C. **The order is the same.** B holds the keys between 10 and 20, and there is exactly one place for them in each picture. So B changes sides, and nothing else needs to be touched. A was the tall one, and it moved up a level. C moved down a level.

It takes three arrows, however large A, B and C are.

### Step 5: The zigzag

Reset, and insert 15 into the first tree. It lands to the right of 10. Again 20 leans +2. Do the same rotation:

```text
     20                 10
    /                     \
  10          →            20
    \                     /
     15                 15
```

It did not help. The height is still 3, and now it leans the other way. The reason is in the picture with A, B and C. A rotation lifts A, but **B stays on its level**, and this time B is the tall one.

The fix is to make the zigzag into a straight line first. Rotate the lower pair, 10 and 15, to the *left*. Then do the rotation at 20 as before:

```text
     20             20              15
    /              /               /  \
  10       →     15        →     10    20
    \            /
     15        10
```

So there are two situations, each with a mirror image:

| The node leans | Its taller child leans | Do |
| --- | --- | --- |
| left (+2) | left, or not at all | rotate the node right |
| left (+2) | right | rotate the child left, then the node right |
| right (−2) | right, or not at all | rotate the node left |
| right (−2) | left | rotate the child right, then the node left |

Do not learn the table by heart. Remember this: **lift the tall side, and if the tall part is in the middle, move it to the outside first.**

### Step 6: One repair is enough after an insertion

Look at the heights in Step 4. Before 5 was inserted, the tree at 20 had height 2. After inserting it had 3. After the rotation it has 2 again. So for everything above, nothing has changed, and nothing else can be out of balance. An insertion needs one repair at most: a single rotation or a double one.

A deletion is different. It makes a side *shorter*, and the repair can make the whole tree there shorter as well. Then the node above may lean too much, and so on, up to the root. So after a deletion, keep checking all the way up.

## What people get wrong

- **"An AVL tree is perfectly balanced."** It is *nearly* balanced. One side can hold far more keys than the other. Only the heights are close.
- **"The lean compares the number of keys."** It compares heights. (Trees that compare counts exist too. They are called weight-balanced.)
- **"If a node leans by 2, one rotation fixes it."** Only if the tall part is on the outside. See Step 5.
- **"Rotating reorders the keys."** The order from left to right stays the same. Only who is above whom changes.
- **"Look at the new key to decide which case it is."** Many textbooks compare the new key with the child. That works for insertions only, since a deletion has no new key. Compare the heights of the grandchildren instead. That works for both.

## Try it yourself

The number at each node is its lean.

{% include viz.html type="avl" %}

1. Set **Value** to 5 and press **Insert**. Watch where the walk up stops, and which node comes to the top.
2. Press **Reset**, then insert 15. Two rotations this time. After the first one, is the tree lower?
3. Press **Reset** and insert 25. No rotation. Work out the lean of 20 and of 30 before you look.
4. Press **Insert 1 to 7 in order**. The input that ruins a plain search tree gives a perfect tree. Which insertions cause no rotation?

## Operations and their cost

| Operation | Time | Rotations | Why |
| --- | --- | --- | --- |
| Search | `O(log n)` | 0 | The same as in any search tree, at most `1.44 log₂ n` steps. |
| Insert | `O(log n)` | At most 2 | Down to the place, up with the heights, one repair. |
| Delete | `O(log n)` | Up to 2 per level | The repair can make the next node lean. |
| Next key, smallest, largest | `O(log n)` | 0 | One way down. |
| `k` keys in a range | `O(log n + k)` | 0 | The same walk as in a plain search tree. |

Memory: two arrows and a small number for each key. The lean alone would fit in two bits.

## Build it by hand

### Build 1: A node that knows its height

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("key", "left", "right", "height")

    def __init__(self, key: int) -> None:
        self.key = key
        self.left: Node | None = None
        self.right: Node | None = None
        self.height = 1


def height(node: Node | None) -> int:
    return node.height if node else 0


def update(node: Node) -> None:
    node.height = 1 + max(height(node.left), height(node.right))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Tree = Option<Box<Node>>;

struct Node {
    key: i64,
    left: Tree,
    right: Tree,
    height: i32,
}

fn height(tree: &Tree) -> i32 {
    tree.as_ref().map_or(0, |node| node.height)
}

fn update(node: &mut Node) {
    node.height = 1 + height(&node.left).max(height(&node.right));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Node struct {
	key         int
	left, right *Node
	height      int
}

func height(n *Node) int {
	if n == nil {
		return 0
	}
	return n.height
}

func (n *Node) update() { n.height = 1 + max(height(n.left), height(n.right)) }
```

</div>
</div>

A function for the height of an empty tree saves a special case everywhere else.

### Build 2: The rotation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
rotations = 0


def rotate_right(node: Node) -> Node:
    """The left child moves up. Returns the new top."""
    global rotations
    rotations += 1
    top = node.left
    node.left, top.right = top.right, node  # the middle tree changes sides
    update(node)  # the lower one first
    update(top)
    return top


def rotate_left(node: Node) -> Node:
    global rotations
    rotations += 1
    top = node.right
    node.right, top.left = top.left, node
    update(node)
    update(top)
    return top
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::sync::atomic::{AtomicUsize, Ordering::Relaxed};

static ROTATIONS: AtomicUsize = AtomicUsize::new(0);

/// The left child moves up. Returns the new top.
fn rotate_right(mut node: Box<Node>) -> Box<Node> {
    ROTATIONS.fetch_add(1, Relaxed);
    let mut top = node.left.take().expect("there is a left child");
    node.left = top.right.take(); // the middle tree changes sides
    update(&mut node); // the lower one first
    top.right = Some(node);
    update(&mut top);
    top
}

fn rotate_left(mut node: Box<Node>) -> Box<Node> {
    ROTATIONS.fetch_add(1, Relaxed);
    let mut top = node.right.take().expect("there is a right child");
    node.right = top.left.take();
    update(&mut node);
    top.left = Some(node);
    update(&mut top);
    top
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
var rotations int

// rotateRight: the left child moves up. Returns the new top.
func rotateRight(n *Node) *Node {
	rotations++
	top := n.left
	n.left, top.right = top.right, n // the middle tree changes sides
	n.update()                       // the lower one first
	top.update()
	return top
}

func rotateLeft(n *Node) *Node {
	rotations++
	top := n.right
	n.right, top.left = top.left, n
	n.update()
	top.update()
	return top
}
```

</div>
</div>

**The order of the two updates matters.** After the rotation, the old node is *below* the new top. The height of the top is computed from the height of the node, so the node has to be right first.

A rotation returns the new top. Whoever held the arrow to the old node must store it. That is the same agreement as in `insert` for a plain search tree.

### Build 3: Repair one node

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def balance(node: Node) -> Node:
    """Repairs one node whose two trees are fine. Returns the new top."""
    update(node)
    lean = height(node.left) - height(node.right)
    if lean > 1:
        if height(node.left.left) < height(node.left.right):
            node.left = rotate_left(node.left)  # a zigzag: make it a line first
        return rotate_right(node)
    if lean < -1:
        if height(node.right.right) < height(node.right.left):
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Repairs one node whose two trees are fine. Returns the new top.
fn balance(mut node: Box<Node>) -> Box<Node> {
    update(&mut node);
    let lean = height(&node.left) - height(&node.right);
    if lean > 1 {
        let left = node.left.take().unwrap();
        let zigzag = height(&left.left) < height(&left.right);
        node.left = Some(if zigzag { rotate_left(left) } else { left }); // make it a line
        return rotate_right(node);
    }
    if lean < -1 {
        let right = node.right.take().unwrap();
        let zigzag = height(&right.right) < height(&right.left);
        node.right = Some(if zigzag { rotate_right(right) } else { right });
        return rotate_left(node);
    }
    node
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// balance repairs one node whose two trees are fine. Returns the new top.
func balance(n *Node) *Node {
	n.update()
	switch lean := height(n.left) - height(n.right); {
	case lean > 1:
		if height(n.left.left) < height(n.left.right) {
			n.left = rotateLeft(n.left) // a zigzag: make it a line first
		}
		return rotateRight(n)
	case lean < -1:
		if height(n.right.right) < height(n.right.left) {
			n.right = rotateRight(n.right)
		}
		return rotateLeft(n)
	}
	return n
}
```

</div>
</div>

This is the table from Step 5. If the taller grandchild is in the middle, one more rotation comes first.

Why is it `<` and not `<=`? After a deletion, both grandchildren can be equally tall. Then the single rotation is right, and the double one may not be. Break 3 shows it.

### Build 4: Insert

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def insert(node: Node | None, key: int) -> Node:
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    return balance(node)  # on the way back up
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn insert(tree: Tree, key: i64) -> Box<Node> {
    let Some(mut node) = tree else {
        return Box::new(Node {
            key,
            left: None,
            right: None,
            height: 1,
        });
    };
    if key < node.key {
        node.left = Some(insert(node.left.take(), key));
    } else if key > node.key {
        node.right = Some(insert(node.right.take(), key));
    }
    balance(node) // on the way back up
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func insert(n *Node, key int) *Node {
	switch {
	case n == nil:
		return &Node{key: key, height: 1}
	case key < n.key:
		n.left = insert(n.left, key)
	case key > n.key:
		n.right = insert(n.right, key)
	}
	return balance(n) // on the way back up
}
```

</div>
</div>

Compare it with the plain search tree. Only the last line is new. The recursion goes down on the way in and **comes back up through the same nodes** on the way out, and that is where the repair happens.

Once a repair has been made, the nodes above do not need checking. This program checks them all the same, because it costs next to nothing and lets deletion use the same function.

### Build 5: Delete

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def delete(node: Node | None, key: int) -> Node | None:
    if node is None:
        return None
    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    elif node.left is None or node.right is None:
        return node.left or node.right
    else:
        next_up = node.right
        while next_up.left is not None:
            next_up = next_up.left
        node.key = next_up.key
        node.right = delete(node.right, next_up.key)
    return balance(node)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn delete(tree: Tree, key: i64) -> Tree {
    let mut node = tree?;
    if key < node.key {
        node.left = delete(node.left.take(), key);
    } else if key > node.key {
        node.right = delete(node.right.take(), key);
    } else if node.left.is_none() || node.right.is_none() {
        return node.left.or(node.right);
    } else {
        let mut next_up = node.right.as_ref().unwrap();
        while let Some(left) = &next_up.left {
            next_up = left;
        }
        node.key = next_up.key;
        node.right = delete(node.right.take(), node.key);
    }
    Some(balance(node))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func remove(n *Node, key int) *Node {
	switch {
	case n == nil:
		return nil
	case key < n.key:
		n.left = remove(n.left, key)
	case key > n.key:
		n.right = remove(n.right, key)
	case n.left == nil:
		return n.right
	case n.right == nil:
		return n.left
	default:
		nextUp := n.right
		for nextUp.left != nil {
			nextUp = nextUp.left
		}
		n.key = nextUp.key
		n.right = remove(n.right, nextUp.key)
	}
	return balance(n)
}
```

</div>
</div>

Again the plain version, with `balance` on the way back up. If the key had two children, its replacement was taken from further down on the right, and the recursive call repairs that path as well.

### Build 6: A checker

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import math


def check(node: Node | None, low: float = -math.inf, high: float = math.inf) -> int:
    """The true height. Complains if any of the rules is broken."""
    if node is None:
        return 0
    assert low < node.key < high, f"{node.key} is on the wrong side"
    left, right = check(node.left, low, node.key), check(node.right, node.key, high)
    assert abs(left - right) <= 1, f"{node.key} is out of balance"
    assert node.height == 1 + max(left, right), f"{node.key} has an old height"
    return node.height

def show(node: Node | None) -> str:
    if node is None:
        return "-"
    if node.left is None and node.right is None:
        return str(node.key)
    return f"{node.key}({show(node.left)} {show(node.right)})"
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The true height. Complains if any of the rules is broken.
fn check(tree: &Tree, low: i64, high: i64) -> i32 {
    let Some(node) = tree else { return 0 };
    assert!(
        low < node.key && node.key < high,
        "{} is on the wrong side",
        node.key
    );
    let (left, right) = (
        check(&node.left, low, node.key),
        check(&node.right, node.key, high),
    );
    assert!((left - right).abs() <= 1, "{} is out of balance", node.key);
    assert!(
        node.height == 1 + left.max(right),
        "{} has an old height",
        node.key
    );
    node.height
}

fn show(tree: &Tree) -> String {
    match tree {
        None => "-".to_string(),
        Some(node) if node.height == 1 => node.key.to_string(),
        Some(node) => format!("{}({} {})", node.key, show(&node.left), show(&node.right)),
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// check returns the true height. It panics if any of the rules is broken.
func check(n *Node, low, high int) int {
	if n == nil {
		return 0
	}
	if n.key <= low || n.key >= high {
		panic(fmt.Sprint(n.key, " is on the wrong side"))
	}
	left, right := check(n.left, low, n.key), check(n.right, n.key, high)
	if left-right > 1 || right-left > 1 {
		panic(fmt.Sprint(n.key, " is out of balance"))
	}
	if n.height != 1+max(left, right) {
		panic(fmt.Sprint(n.key, " has an old height"))
	}
	return n.height
}

func show(n *Node) string {
	switch {
	case n == nil:
		return "-"
	case n.height == 1:
		return fmt.Sprint(n.key)
	default:
		return fmt.Sprintf("%d(%s %s)", n.key, show(n.left), show(n.right))
	}
}
```

</div>
</div>

It checks three things: the order, the lean, and whether the stored heights are true. In Python, `assert` stops the program with the message behind the comma if the condition is not true. `show` writes a tree as text: the key, and then its two sides in brackets. A tree with wrong heights looks fine for a while, and then makes wrong decisions.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
root = None
for key in range(1, 8):
    root = insert(root, key)
    check(root)
    print(f"insert {key}: {show(root)}")
for key in (1, 3, 2):
    root = delete(root, key)
    check(root)
    print(f"delete {key}: {show(root)}")

x = 1
for name in ("sorted", "shuffled"):
    root, rotations = None, 0
    for i in range(100_000):
        x = x * 48271 % 2147483647
        root = insert(root, i if name == "sorted" else x)
    print(f"100,000 {name} keys: height {check(root)}, {rotations} rotations")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut root = None;
for key in 1..8 {
    root = Some(insert(root, key));
    check(&root, i64::MIN, i64::MAX);
    println!("insert {key}: {}", show(&root));
}
for key in [1, 3, 2] {
    root = delete(root, key);
    check(&root, i64::MIN, i64::MAX);
    println!("delete {key}: {}", show(&root));
}

let mut x = 1;
for name in ["sorted", "shuffled"] {
    root = None;
    ROTATIONS.store(0, Relaxed);
    for i in 0..100_000 {
        x = x * 48271 % 2147483647;
        root = Some(insert(root, if name == "sorted" { i } else { x }));
    }
    let (height, turns) = (check(&root, i64::MIN, i64::MAX), ROTATIONS.load(Relaxed));
    println!("100,000 {name} keys: height {height}, {turns} rotations");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
var root *Node
for key := 1; key < 8; key++ {
	root = insert(root, key)
	check(root, math.MinInt, math.MaxInt)
	fmt.Printf("insert %d: %s\n", key, show(root))
}
for _, key := range []int{1, 3, 2} {
	root = remove(root, key)
	check(root, math.MinInt, math.MaxInt)
	fmt.Printf("delete %d: %s\n", key, show(root))
}

x := 1
for _, name := range []string{"sorted", "shuffled"} {
	root, rotations = nil, 0
	for i := range 100_000 {
		x = x * 48271 % 2147483647
		key := x
		if name == "sorted" {
			key = i
		}
		root = insert(root, key)
	}
	tall := check(root, math.MinInt, math.MaxInt)
	fmt.Printf("100,000 %s keys: height %d, %d rotations\n", name, tall, rotations)
}
```

</div>
</div>

```text
insert 1: 1
insert 2: 1(- 2)
insert 3: 2(1 3)
insert 4: 2(1 3(- 4))
insert 5: 2(1 4(3 5))
insert 6: 4(2(1 3) 5(- 6))
insert 7: 4(2(1 3) 6(5 7))
delete 1: 4(2(- 3) 6(5 7))
delete 3: 4(2 6(5 7))
delete 2: 6(4(- 5) 7)
100,000 sorted keys: height 17, 99983 rotations
100,000 shuffled keys: height 20, 69852 rotations
```

The notation is `key(left right)`, with `-` for an empty side. After 3, 5, 6 and 7 the tree turned. After 7 it is perfect.

At `delete 2` the node 4 has nothing on its left and 6 with two children on its right. 6 does not lean, so one rotation to the left does it.

In sorted order, nearly every insertion caused a rotation, and the height is 17, the lowest possible. In shuffled order there were fewer rotations, and the height is 20. The promise was 23.

**Break it on purpose.**

**Break 1: ignore the zigzag.** Always do the single rotation, and insert 1, 3, 2.

```text
insert 1: 1
insert 3: 1(- 3)
insert 2: 3(1(- 2) -)
AssertionError: 3 is out of balance
```

The 2 was under 3, and now it is under 1. Still three levels. The lean went from one side to the other.

**Break 2: update the top first.** Swap the two updates in `rotate_left`.

```text
insert 1: 1
insert 2: 1(- 2)
AssertionError: 2 has an old height
```

The tree has the right shape, and the number stored in it is wrong. Without the checker, you would find out much later, when a node far away is not repaired although it should be.

**Break 3: use `<=` for the zigzag.** Then insert 10, 5, 30, 3, 20, 40, 15, 50 in this order, and delete the 3. Now both grandchildren are equally tall.

```text
before:   10(5(3 -) 30(20(15 -) 40(- 50)))
delete 3: 20(10(5 15) 30(- 40(- 50)))
AssertionError: 30 is out of balance
```

The needless extra rotation left 30 with nothing on its left and two levels on its right. All insertions work with `<=`, because after an insertion the two are never equal. So a test without deletions would not find this.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

import math

rotations = 0


class Node:
    __slots__ = ("key", "left", "right", "height")

    def __init__(self, key: int) -> None:
        self.key = key
        self.left: Node | None = None
        self.right: Node | None = None
        self.height = 1


def height(node: Node | None) -> int:
    return node.height if node else 0


def update(node: Node) -> None:
    node.height = 1 + max(height(node.left), height(node.right))


def rotate_right(node: Node) -> Node:
    """The left child moves up. Returns the new top."""
    global rotations
    rotations += 1
    top = node.left
    node.left, top.right = top.right, node  # the middle tree changes sides
    update(node)  # the lower one first
    update(top)
    return top


def rotate_left(node: Node) -> Node:
    global rotations
    rotations += 1
    top = node.right
    node.right, top.left = top.left, node
    update(node)
    update(top)
    return top


def balance(node: Node) -> Node:
    """Repairs one node whose two trees are fine. Returns the new top."""
    update(node)
    lean = height(node.left) - height(node.right)
    if lean > 1:
        if height(node.left.left) < height(node.left.right):
            node.left = rotate_left(node.left)  # a zigzag: make it a line first
        return rotate_right(node)
    if lean < -1:
        if height(node.right.right) < height(node.right.left):
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return node


def insert(node: Node | None, key: int) -> Node:
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key)
    elif key > node.key:
        node.right = insert(node.right, key)
    return balance(node)  # on the way back up


def delete(node: Node | None, key: int) -> Node | None:
    if node is None:
        return None
    if key < node.key:
        node.left = delete(node.left, key)
    elif key > node.key:
        node.right = delete(node.right, key)
    elif node.left is None or node.right is None:
        return node.left or node.right
    else:
        next_up = node.right
        while next_up.left is not None:
            next_up = next_up.left
        node.key = next_up.key
        node.right = delete(node.right, next_up.key)
    return balance(node)


def check(node: Node | None, low: float = -math.inf, high: float = math.inf) -> int:
    """The true height. Complains if any of the rules is broken."""
    if node is None:
        return 0
    assert low < node.key < high, f"{node.key} is on the wrong side"
    left, right = check(node.left, low, node.key), check(node.right, node.key, high)
    assert abs(left - right) <= 1, f"{node.key} is out of balance"
    assert node.height == 1 + max(left, right), f"{node.key} has an old height"
    return node.height


def show(node: Node | None) -> str:
    if node is None:
        return "-"
    if node.left is None and node.right is None:
        return str(node.key)
    return f"{node.key}({show(node.left)} {show(node.right)})"


if __name__ == "__main__":
    root = None
    for key in range(1, 8):
        root = insert(root, key)
        check(root)
        print(f"insert {key}: {show(root)}")
    for key in (1, 3, 2):
        root = delete(root, key)
        check(root)
        print(f"delete {key}: {show(root)}")

    x = 1
    for name in ("sorted", "shuffled"):
        root, rotations = None, 0
        for i in range(100_000):
            x = x * 48271 % 2147483647
            root = insert(root, i if name == "sorted" else x)
        print(f"100,000 {name} keys: height {check(root)}, {rotations} rotations")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::sync::atomic::{AtomicUsize, Ordering::Relaxed};

static ROTATIONS: AtomicUsize = AtomicUsize::new(0);

type Tree = Option<Box<Node>>;

struct Node {
    key: i64,
    left: Tree,
    right: Tree,
    height: i32,
}

fn height(tree: &Tree) -> i32 {
    tree.as_ref().map_or(0, |node| node.height)
}

fn update(node: &mut Node) {
    node.height = 1 + height(&node.left).max(height(&node.right));
}

/// The left child moves up. Returns the new top.
fn rotate_right(mut node: Box<Node>) -> Box<Node> {
    ROTATIONS.fetch_add(1, Relaxed);
    let mut top = node.left.take().expect("there is a left child");
    node.left = top.right.take(); // the middle tree changes sides
    update(&mut node); // the lower one first
    top.right = Some(node);
    update(&mut top);
    top
}

fn rotate_left(mut node: Box<Node>) -> Box<Node> {
    ROTATIONS.fetch_add(1, Relaxed);
    let mut top = node.right.take().expect("there is a right child");
    node.right = top.left.take();
    update(&mut node);
    top.left = Some(node);
    update(&mut top);
    top
}

/// Repairs one node whose two trees are fine. Returns the new top.
fn balance(mut node: Box<Node>) -> Box<Node> {
    update(&mut node);
    let lean = height(&node.left) - height(&node.right);
    if lean > 1 {
        let left = node.left.take().unwrap();
        let zigzag = height(&left.left) < height(&left.right);
        node.left = Some(if zigzag { rotate_left(left) } else { left }); // make it a line
        return rotate_right(node);
    }
    if lean < -1 {
        let right = node.right.take().unwrap();
        let zigzag = height(&right.right) < height(&right.left);
        node.right = Some(if zigzag { rotate_right(right) } else { right });
        return rotate_left(node);
    }
    node
}

fn insert(tree: Tree, key: i64) -> Box<Node> {
    let Some(mut node) = tree else {
        return Box::new(Node {
            key,
            left: None,
            right: None,
            height: 1,
        });
    };
    if key < node.key {
        node.left = Some(insert(node.left.take(), key));
    } else if key > node.key {
        node.right = Some(insert(node.right.take(), key));
    }
    balance(node) // on the way back up
}

fn delete(tree: Tree, key: i64) -> Tree {
    let mut node = tree?;
    if key < node.key {
        node.left = delete(node.left.take(), key);
    } else if key > node.key {
        node.right = delete(node.right.take(), key);
    } else if node.left.is_none() || node.right.is_none() {
        return node.left.or(node.right);
    } else {
        let mut next_up = node.right.as_ref().unwrap();
        while let Some(left) = &next_up.left {
            next_up = left;
        }
        node.key = next_up.key;
        node.right = delete(node.right.take(), node.key);
    }
    Some(balance(node))
}

/// The true height. Complains if any of the rules is broken.
fn check(tree: &Tree, low: i64, high: i64) -> i32 {
    let Some(node) = tree else { return 0 };
    assert!(
        low < node.key && node.key < high,
        "{} is on the wrong side",
        node.key
    );
    let (left, right) = (
        check(&node.left, low, node.key),
        check(&node.right, node.key, high),
    );
    assert!((left - right).abs() <= 1, "{} is out of balance", node.key);
    assert!(
        node.height == 1 + left.max(right),
        "{} has an old height",
        node.key
    );
    node.height
}

fn show(tree: &Tree) -> String {
    match tree {
        None => "-".to_string(),
        Some(node) if node.height == 1 => node.key.to_string(),
        Some(node) => format!("{}({} {})", node.key, show(&node.left), show(&node.right)),
    }
}

fn main() {
    let mut root = None;
    for key in 1..8 {
        root = Some(insert(root, key));
        check(&root, i64::MIN, i64::MAX);
        println!("insert {key}: {}", show(&root));
    }
    for key in [1, 3, 2] {
        root = delete(root, key);
        check(&root, i64::MIN, i64::MAX);
        println!("delete {key}: {}", show(&root));
    }

    let mut x = 1;
    for name in ["sorted", "shuffled"] {
        root = None;
        ROTATIONS.store(0, Relaxed);
        for i in 0..100_000 {
            x = x * 48271 % 2147483647;
            root = Some(insert(root, if name == "sorted" { i } else { x }));
        }
        let (height, turns) = (check(&root, i64::MIN, i64::MAX), ROTATIONS.load(Relaxed));
        println!("100,000 {name} keys: height {height}, {turns} rotations");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
)

var rotations int

type Node struct {
	key         int
	left, right *Node
	height      int
}

func height(n *Node) int {
	if n == nil {
		return 0
	}
	return n.height
}

func (n *Node) update() { n.height = 1 + max(height(n.left), height(n.right)) }

// rotateRight: the left child moves up. Returns the new top.
func rotateRight(n *Node) *Node {
	rotations++
	top := n.left
	n.left, top.right = top.right, n // the middle tree changes sides
	n.update()                       // the lower one first
	top.update()
	return top
}

func rotateLeft(n *Node) *Node {
	rotations++
	top := n.right
	n.right, top.left = top.left, n
	n.update()
	top.update()
	return top
}

// balance repairs one node whose two trees are fine. Returns the new top.
func balance(n *Node) *Node {
	n.update()
	switch lean := height(n.left) - height(n.right); {
	case lean > 1:
		if height(n.left.left) < height(n.left.right) {
			n.left = rotateLeft(n.left) // a zigzag: make it a line first
		}
		return rotateRight(n)
	case lean < -1:
		if height(n.right.right) < height(n.right.left) {
			n.right = rotateRight(n.right)
		}
		return rotateLeft(n)
	}
	return n
}

func insert(n *Node, key int) *Node {
	switch {
	case n == nil:
		return &Node{key: key, height: 1}
	case key < n.key:
		n.left = insert(n.left, key)
	case key > n.key:
		n.right = insert(n.right, key)
	}
	return balance(n) // on the way back up
}

func remove(n *Node, key int) *Node {
	switch {
	case n == nil:
		return nil
	case key < n.key:
		n.left = remove(n.left, key)
	case key > n.key:
		n.right = remove(n.right, key)
	case n.left == nil:
		return n.right
	case n.right == nil:
		return n.left
	default:
		nextUp := n.right
		for nextUp.left != nil {
			nextUp = nextUp.left
		}
		n.key = nextUp.key
		n.right = remove(n.right, nextUp.key)
	}
	return balance(n)
}

// check returns the true height. It panics if any of the rules is broken.
func check(n *Node, low, high int) int {
	if n == nil {
		return 0
	}
	if n.key <= low || n.key >= high {
		panic(fmt.Sprint(n.key, " is on the wrong side"))
	}
	left, right := check(n.left, low, n.key), check(n.right, n.key, high)
	if left-right > 1 || right-left > 1 {
		panic(fmt.Sprint(n.key, " is out of balance"))
	}
	if n.height != 1+max(left, right) {
		panic(fmt.Sprint(n.key, " has an old height"))
	}
	return n.height
}

func show(n *Node) string {
	switch {
	case n == nil:
		return "-"
	case n.height == 1:
		return fmt.Sprint(n.key)
	default:
		return fmt.Sprintf("%d(%s %s)", n.key, show(n.left), show(n.right))
	}
}

func main() {
	var root *Node
	for key := 1; key < 8; key++ {
		root = insert(root, key)
		check(root, math.MinInt, math.MaxInt)
		fmt.Printf("insert %d: %s\n", key, show(root))
	}
	for _, key := range []int{1, 3, 2} {
		root = remove(root, key)
		check(root, math.MinInt, math.MaxInt)
		fmt.Printf("delete %d: %s\n", key, show(root))
	}

	x := 1
	for _, name := range []string{"sorted", "shuffled"} {
		root, rotations = nil, 0
		for i := range 100_000 {
			x = x * 48271 % 2147483647
			key := x
			if name == "sorted" {
				key = i
			}
			root = insert(root, key)
		}
		tall := check(root, math.MinInt, math.MaxInt)
		fmt.Printf("100,000 %s keys: height %d, %d rotations\n", name, tall, rotations)
	}
}
```

</div>
</div>

## In your standard library

None of the three has an AVL tree. What they have for ordered data:

| | Use | Remark |
| --- | --- | --- |
| Python | A sorted list with `bisect` | An insertion shifts items. Fine up to about 100,000. |
| Rust | `BTreeMap`, `BTreeSet` | A [B-tree](/data-structures/storage/b-tree/). It does all that an AVL tree does, and is usually faster. |
| Go | A sorted slice with `slices.BinarySearch` | As in Python. |

You write a tree like this yourself for one main reason: you want to **store something extra in each node**. The library trees do not let you do that. Both problems below need it.

## Put it to work

### Which bookings are in the way?

*A hall can hold several events at once. Someone wants to test the fire alarm from 10 to 12. Which events are affected?*

Sort the bookings by when they start. That alone is not enough: a workshop that started at 9 may still be going on. You would have to look at everything that began earlier.

So keep one more fact in each node: the **latest end** of any booking in its tree. Then two rules let you skip whole trees:

- If the latest end in a tree is before we begin, everything in it is over. Skip it.
- If a booking starts after we finish, so do all bookings to its right. Skip those.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    def __init__(self, start: int, end: int, name: str) -> None:
        self.start, self.end, self.name = start, end, name
        self.left: Node | None = None
        self.right: Node | None = None
        self.height = 1
        self.latest = end  # the latest end of any booking in this tree


def height(n: Node | None) -> int:
    return n.height if n else 0


def update(n: Node) -> None:
    n.height = 1 + max(height(n.left), height(n.right))
    n.latest = max([n.end] + [child.latest for child in (n.left, n.right) if child])


def rotate_right(n: Node) -> Node:
    top = n.left
    n.left, top.right = top.right, n
    update(n)
    update(top)
    return top


def rotate_left(n: Node) -> Node:
    top = n.right
    n.right, top.left = top.left, n
    update(n)
    update(top)
    return top


def add(n: Node | None, new: Node) -> Node:
    if n is None:
        return new
    if new.start < n.start:
        n.left = add(n.left, new)
    else:
        n.right = add(n.right, new)
    update(n)
    lean = height(n.left) - height(n.right)
    if lean > 1:
        if height(n.left.left) < height(n.left.right):
            n.left = rotate_left(n.left)
        return rotate_right(n)
    if lean < -1:
        if height(n.right.right) < height(n.right.left):
            n.right = rotate_right(n.right)
        return rotate_left(n)
    return n


def overlapping(n: Node | None, start: int, end: int) -> list[str]:
    if n is None or n.latest <= start:
        return []  # everything in here is over before we begin
    out = overlapping(n.left, start, end)
    if n.start < end:  # otherwise this one, and all to its right, begin too late
        if n.end > start:
            out.append(n.name)
        out += overlapping(n.right, start, end)
    return out


if __name__ == "__main__":
    bookings = None
    for start, end, name in [
        (9, 17, "workshop"),
        (9, 10, "stand-up"),
        (10, 11, "review"),
        (11, 12, "interview"),
        (13, 14, "lunch talk"),
        (16, 18, "party"),
    ]:
        bookings = add(bookings, Node(start, end, name))
    print("10 to 12:", ", ".join(overlapping(bookings, 10, 12)))
    print("17 to 20:", ", ".join(overlapping(bookings, 17, 20)))
    print("7 to 9:  ", ", ".join(overlapping(bookings, 7, 9)) or "nothing")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Tree = Option<Box<Node>>;

struct Node {
    start: u32,
    end: u32,
    name: &'static str,
    left: Tree,
    right: Tree,
    height: i32,
    latest: u32, // the latest end of any booking in this tree
}

fn height(tree: &Tree) -> i32 {
    tree.as_ref().map_or(0, |n| n.height)
}

fn update(n: &mut Node) {
    let latest = |tree: &Tree| tree.as_ref().map_or(0, |n| n.latest);
    n.height = 1 + height(&n.left).max(height(&n.right));
    n.latest = n.end.max(latest(&n.left)).max(latest(&n.right));
}

fn rotate_right(mut n: Box<Node>) -> Box<Node> {
    let mut top = n.left.take().unwrap();
    n.left = top.right.take();
    update(&mut n);
    top.right = Some(n);
    update(&mut top);
    top
}

fn rotate_left(mut n: Box<Node>) -> Box<Node> {
    let mut top = n.right.take().unwrap();
    n.right = top.left.take();
    update(&mut n);
    top.left = Some(n);
    update(&mut top);
    top
}

fn add(tree: Tree, new: Box<Node>) -> Box<Node> {
    let Some(mut n) = tree else { return new };
    if new.start < n.start {
        n.left = Some(add(n.left.take(), new));
    } else {
        n.right = Some(add(n.right.take(), new));
    }
    update(&mut n);
    let lean = height(&n.left) - height(&n.right);
    if lean > 1 {
        let left = n.left.take().unwrap();
        let zigzag = height(&left.left) < height(&left.right);
        n.left = Some(if zigzag { rotate_left(left) } else { left });
        return rotate_right(n);
    }
    if lean < -1 {
        let right = n.right.take().unwrap();
        let zigzag = height(&right.right) < height(&right.left);
        n.right = Some(if zigzag { rotate_right(right) } else { right });
        return rotate_left(n);
    }
    n
}

fn overlapping(tree: &Tree, start: u32, end: u32, out: &mut Vec<&'static str>) {
    let Some(n) = tree else { return };
    if n.latest <= start {
        return; // everything in here is over before we begin
    }
    overlapping(&n.left, start, end, out);
    if n.start < end {
        // otherwise this one, and all to its right, begin too late
        if n.end > start {
            out.push(n.name);
        }
        overlapping(&n.right, start, end, out);
    }
}

fn main() {
    let mut bookings = None;
    for (start, end, name) in [
        (9, 17, "workshop"),
        (9, 10, "stand-up"),
        (10, 11, "review"),
        (11, 12, "interview"),
        (13, 14, "lunch talk"),
        (16, 18, "party"),
    ] {
        let (left, right) = (None, None);
        let node = Node {
            start,
            end,
            name,
            left,
            right,
            height: 1,
            latest: end,
        };
        bookings = Some(add(bookings, Box::new(node)));
    }
    for (label, start, end) in [
        ("10 to 12:", 10, 12),
        ("17 to 20:", 17, 20),
        ("7 to 9:", 7, 9),
    ] {
        let mut found = Vec::new();
        overlapping(&bookings, start, end, &mut found);
        let text = if found.is_empty() {
            "nothing".to_string()
        } else {
            found.join(", ")
        };
        println!("{label:<9} {text}");
    }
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
	start, end  int
	name        string
	left, right *Node
	height      int
	latest      int // the latest end of any booking in this tree
}

func height(n *Node) int {
	if n == nil {
		return 0
	}
	return n.height
}

func (n *Node) update() {
	n.height = 1 + max(height(n.left), height(n.right))
	n.latest = n.end
	for _, child := range []*Node{n.left, n.right} {
		if child != nil {
			n.latest = max(n.latest, child.latest)
		}
	}
}

func rotateRight(n *Node) *Node {
	top := n.left
	n.left, top.right = top.right, n
	n.update()
	top.update()
	return top
}

func rotateLeft(n *Node) *Node {
	top := n.right
	n.right, top.left = top.left, n
	n.update()
	top.update()
	return top
}

func add(n, fresh *Node) *Node {
	if n == nil {
		fresh.update()
		return fresh
	}
	if fresh.start < n.start {
		n.left = add(n.left, fresh)
	} else {
		n.right = add(n.right, fresh)
	}
	n.update()
	switch lean := height(n.left) - height(n.right); {
	case lean > 1:
		if height(n.left.left) < height(n.left.right) {
			n.left = rotateLeft(n.left)
		}
		return rotateRight(n)
	case lean < -1:
		if height(n.right.right) < height(n.right.left) {
			n.right = rotateRight(n.right)
		}
		return rotateLeft(n)
	}
	return n
}

func overlapping(n *Node, start, end int) (out []string) {
	if n == nil || n.latest <= start {
		return nil // everything in here is over before we begin
	}
	out = overlapping(n.left, start, end)
	if n.start < end { // otherwise this one, and all to its right, begin too late
		if n.end > start {
			out = append(out, n.name)
		}
		out = append(out, overlapping(n.right, start, end)...)
	}
	return out
}

func main() {
	var bookings *Node
	for _, n := range []*Node{
		{start: 9, end: 17, name: "workshop"},
		{start: 9, end: 10, name: "stand-up"},
		{start: 10, end: 11, name: "review"},
		{start: 11, end: 12, name: "interview"},
		{start: 13, end: 14, name: "lunch talk"},
		{start: 16, end: 18, name: "party"},
	} {
		bookings = add(bookings, n)
	}
	fmt.Println("10 to 12:", strings.Join(overlapping(bookings, 10, 12), ", "))
	fmt.Println("17 to 20:", strings.Join(overlapping(bookings, 17, 20), ", "))
	if len(overlapping(bookings, 7, 9)) == 0 {
		fmt.Println("7 to 9:   nothing")
	}
}
```

</div>
</div>

```text
10 to 12: workshop, review, interview
17 to 20: party
7 to 9:   nothing
```

This is called an **interval tree**. Note where the extra fact is maintained: in `update`, beside the height. Rotations call `update` already, so nothing else changes. That is the recipe for any extra fact that can be computed from the node and its two children.

A booking that ends at 9 does not collide with one that starts at 9. Decide that early, and write a test for it.

### Line 25,000 of a long text

*A text has 50,000 lines. Insert a line in the middle, and still be able to jump to any line by its number.*

An array jumps at once, and shifts half of the lines for an insertion. A linked list inserts at once, and has to walk to the place. And if each line stored its own number, an insertion would change thousands of numbers.

So **do not store the number. Compute it.** Each node stores how many lines are in its tree. The number of a node's own line is then the size of its left side. Go left for a smaller number. To go right, subtract what you skip.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    def __init__(self, line: str) -> None:
        self.line = line
        self.left: Node | None = None
        self.right: Node | None = None
        self.height = self.size = 1


def height(n: Node | None) -> int:
    return n.height if n else 0


def size(n: Node | None) -> int:
    return n.size if n else 0


def update(n: Node) -> None:
    n.height = 1 + max(height(n.left), height(n.right))
    n.size = 1 + size(n.left) + size(n.right)


def rotate_right(n: Node) -> Node:
    top = n.left
    n.left, top.right = top.right, n
    update(n)
    update(top)
    return top


def rotate_left(n: Node) -> Node:
    top = n.right
    n.right, top.left = top.left, n
    update(n)
    update(top)
    return top


def insert_at(n: Node | None, i: int, line: str) -> Node:
    """Afterwards, `line` is number i, counting from 0."""
    if n is None:
        return Node(line)
    before = size(n.left)  # the number of this node's own line
    if i <= before:
        n.left = insert_at(n.left, i, line)
    else:
        n.right = insert_at(n.right, i - before - 1, line)
    update(n)
    lean = height(n.left) - height(n.right)
    if lean > 1:
        if height(n.left.left) < height(n.left.right):
            n.left = rotate_left(n.left)
        return rotate_right(n)
    if lean < -1:
        if height(n.right.right) < height(n.right.left):
            n.right = rotate_right(n.right)
        return rotate_left(n)
    return n


def line_at(n: Node, i: int) -> str:
    before = size(n.left)
    if i < before:
        return line_at(n.left, i)
    return n.line if i == before else line_at(n.right, i - before - 1)


if __name__ == "__main__":
    text = None
    for i in range(50_000):
        text = insert_at(text, i, f"line {i}")
    text = insert_at(text, 25_000, "NEW")
    print(*(line_at(text, i) for i in (24_999, 25_000, 25_001)), sep=", ")
    print("lines:", size(text), " height:", height(text))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Tree = Option<Box<Node>>;

struct Node {
    line: String,
    left: Tree,
    right: Tree,
    height: i32,
    size: usize,
}

fn height(tree: &Tree) -> i32 {
    tree.as_ref().map_or(0, |n| n.height)
}

fn size(tree: &Tree) -> usize {
    tree.as_ref().map_or(0, |n| n.size)
}

fn update(n: &mut Node) {
    n.height = 1 + height(&n.left).max(height(&n.right));
    n.size = 1 + size(&n.left) + size(&n.right);
}

fn rotate_right(mut n: Box<Node>) -> Box<Node> {
    let mut top = n.left.take().unwrap();
    n.left = top.right.take();
    update(&mut n);
    top.right = Some(n);
    update(&mut top);
    top
}

fn rotate_left(mut n: Box<Node>) -> Box<Node> {
    let mut top = n.right.take().unwrap();
    n.right = top.left.take();
    update(&mut n);
    top.left = Some(n);
    update(&mut top);
    top
}

/// Afterwards, `line` is number i, counting from 0.
fn insert_at(tree: Tree, i: usize, line: String) -> Box<Node> {
    let Some(mut n) = tree else {
        return Box::new(Node {
            line,
            left: None,
            right: None,
            height: 1,
            size: 1,
        });
    };
    let before = size(&n.left); // the number of this node's own line
    if i <= before {
        n.left = Some(insert_at(n.left.take(), i, line));
    } else {
        n.right = Some(insert_at(n.right.take(), i - before - 1, line));
    }
    update(&mut n);
    let lean = height(&n.left) - height(&n.right);
    if lean > 1 {
        let left = n.left.take().unwrap();
        let zigzag = height(&left.left) < height(&left.right);
        n.left = Some(if zigzag { rotate_left(left) } else { left });
        return rotate_right(n);
    }
    if lean < -1 {
        let right = n.right.take().unwrap();
        let zigzag = height(&right.right) < height(&right.left);
        n.right = Some(if zigzag { rotate_right(right) } else { right });
        return rotate_left(n);
    }
    n
}

fn line_at(tree: &Tree, i: usize) -> &str {
    let n = tree.as_ref().expect("no such line");
    let before = size(&n.left);
    if i < before {
        line_at(&n.left, i)
    } else if i == before {
        &n.line
    } else {
        line_at(&n.right, i - before - 1)
    }
}

fn main() {
    let mut text = None;
    for i in 0..50_000 {
        text = Some(insert_at(text, i, format!("line {i}")));
    }
    text = Some(insert_at(text, 25_000, "NEW".to_string()));
    let around: Vec<_> = (24_999..25_002).map(|i| line_at(&text, i)).collect();
    println!("{}", around.join(", "));
    println!("lines: {}  height: {}", size(&text), height(&text));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Node struct {
	line         string
	left, right  *Node
	height, size int
}

func height(n *Node) int {
	if n == nil {
		return 0
	}
	return n.height
}

func size(n *Node) int {
	if n == nil {
		return 0
	}
	return n.size
}

func (n *Node) update() {
	n.height = 1 + max(height(n.left), height(n.right))
	n.size = 1 + size(n.left) + size(n.right)
}

func rotateRight(n *Node) *Node {
	top := n.left
	n.left, top.right = top.right, n
	n.update()
	top.update()
	return top
}

func rotateLeft(n *Node) *Node {
	top := n.right
	n.right, top.left = top.left, n
	n.update()
	top.update()
	return top
}

// insertAt: afterwards, line is number i, counting from 0.
func insertAt(n *Node, i int, line string) *Node {
	if n == nil {
		return &Node{line: line, height: 1, size: 1}
	}
	before := size(n.left) // the number of this node's own line
	if i <= before {
		n.left = insertAt(n.left, i, line)
	} else {
		n.right = insertAt(n.right, i-before-1, line)
	}
	n.update()
	switch lean := height(n.left) - height(n.right); {
	case lean > 1:
		if height(n.left.left) < height(n.left.right) {
			n.left = rotateLeft(n.left)
		}
		return rotateRight(n)
	case lean < -1:
		if height(n.right.right) < height(n.right.left) {
			n.right = rotateRight(n.right)
		}
		return rotateLeft(n)
	}
	return n
}

func lineAt(n *Node, i int) string {
	before := size(n.left)
	switch {
	case i < before:
		return lineAt(n.left, i)
	case i == before:
		return n.line
	default:
		return lineAt(n.right, i-before-1)
	}
}

func main() {
	var text *Node
	for i := range 50_000 {
		text = insertAt(text, i, fmt.Sprintf("line %d", i))
	}
	text = insertAt(text, 25_000, "NEW")
	fmt.Printf("%s, %s, %s\n", lineAt(text, 24_999), lineAt(text, 25_000), lineAt(text, 25_001))
	fmt.Println("lines:", size(text), " height:", height(text))
}
```

</div>
</div>

```text
line 24999, NEW, line 25000
lines: 50001  height: 17
```

There are no keys in this tree at all. The order is the position itself. All 50,000 lines were appended at the end, the worst case for a plain tree, and the height is 17.

For 50,000 lines a plain array would still be fast enough, since shifting is quick. The tree pays off for millions of items, or for many insertions per second. The editor VS Code stores its text in a tree of pieces that works this way, with a red-black tree underneath.

## Where it is used

- **ZFS**, a file system, keeps waiting disk operations in AVL trees sorted by their place on the disk, so that neighbouring ones can be done together.
- **The Windows kernel** offers AVL trees to drivers as ready-made ordered tables.
- **OCaml's** standard `Map` and `Set` use trees with stored heights and these same rotations. They allow a difference of 2, to rotate less.
- **Teaching.** It is the simplest balanced tree to understand completely.

Most general libraries chose [red-black trees](/data-structures/trees/red-black-tree/) or [B-trees](/data-structures/storage/b-tree/) instead.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- You need an ordered structure with an extra fact in each node, and have to write it yourself.
- Even the worst search must be short. An AVL tree is at most 1.44 times as tall as the best possible tree.
- Input may arrive sorted, and every operation must be quick, not only the average one.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Your language has an ordered map, and you need nothing extra.
- You only ask "is it there?". Use a hash table.
- Data on disk. Each step would be a read.

</div>
</div>

## Drawbacks

- **Every change walks back up.** The heights have to be updated even when nothing needs repair.
- **Deletions may rotate at many levels.** Red-black trees need at most three rotations.
- **An arrow for each step.** As in all binary trees, the nodes are scattered in memory, and each step may wait for it.
- **More code than a plain tree,** and mistakes in it stay hidden for a long time. Do write the checker.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| A general ordered map | The library's own | Tested, and fast. |
| Mostly insertions, and hardly a search | [Red-black tree](/data-structures/trees/red-black-tree/) | Fewer rotations per insertion. The next page measures it, and the difference is small. |
| Large data, or data on disk | [B-tree](/data-structures/storage/b-tree/) | Many keys in each node, so far fewer steps. |
| Many threads at once | [Skip list](/data-structures/lists/skip-lists/) | No rotations, so changes stay in one place. |
| Balance without the bookkeeping | [Skip list](/data-structures/lists/skip-lists/) | Uses chance in place of rules. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "how many are before me?", and it keeps changing | Each node knows how many are below it. |
| "insert something at line 25,000" | A place takes the role of the key. |
| "does it overlap with anything?", and bookings come and go | Each node knows the latest end below it. |

**Change one sentence.** "What is the next booking *after* 3 o'clock?" The ordered map from your library can do that. "Which bookings are *running* at 3 o'clock?" No library map knows that. You need a tree of your own, with one more number in each node.

**The question that decides.** Would one extra number in each node answer my question, and can a parent work it out from its two children? Then this tree can keep it up to date.

## Check yourself

<details class="check">
<summary>A node's left side has height 4 and its right side has height 2. The left child's own sides have heights 2 and 3. What do you do?</summary>
<p>The node leans +2, and the taller grandchild is in the middle. Rotate the left child to the left, then the node to the right.</p>
</details>

<details class="check">
<summary>What is the smallest number of keys in an AVL tree of height 5? Where does the number come from?</summary>
<p>12. One root, the thinnest tree of height 4 (7 keys) and the thinnest one of height 3 (4 keys).</p>
</details>

<details class="check">
<summary>Insert 1, 2, 3 and 4 in order. Why does the 4 not cause a rotation?</summary>
<p>After 3, the tree is 2 with 1 and 3. The 4 goes under 3. Now 3 leans −1 and 2 leans −1. Both are allowed.</p>
</details>

<details class="check">
<summary>In a rotation, why is there always a free place for the tree in the middle?</summary>
<p>The child that moves up gives its inner side to the old node. The old node has just lost that child, so its place on that side is empty.</p>
</details>

<details class="check">
<summary>You add the sum of all keys below to each node. Which functions change?</summary>
<p>Only <code>update</code>. The sum is the node's own key plus the sums of both sides, and rotations already call it in the right order.</p>
</details>

## Practice

The expected results are in brackets.

1. **Is it an AVL tree?** Given a plain binary tree without stored heights, decide it in one walk. (`3(1 5)` is one. `3(5 1)` is not, and `1(- 2(- 3))` is not)
2. **From a sorted array.** Build an AVL tree from sorted keys in `O(n)`, without any rotation. (1,000 keys give height 10, `check` does not complain, and `rotations` is still 0)
3. **The thinnest tree.** Write a function that builds an AVL tree of height `h` with as few keys as possible. (The heights 1 to 6 need 1, 2, 4, 7, 12 and 20 keys)
4. **Is anything in the way?** Change the interval tree so that it only says *whether* there is any overlap, in `O(log n)`. (For the hall: from 10 to 12 yes, from 7 to 9 no, from 18 to 20 no)
5. **Cut out a line.** Add `delete_at` to the text with 50,000 lines. (Cut out line 25,000. At its place, there is now line 25,001, and the text has 49,999 lines.)
6. **Glue two trees together.** Every key in tree A is smaller than every key in tree B. Join them in `O(log n)`. (Join 1 to 1,000 with 1,001 to 1,010, and once the other way: 1 to 10 with 11 to 1,010. `check` must not complain.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Return the height, or −1 as soon as something below is out of balance. Then each node is visited once. The order counts too: a 3 with the children 5 and 1 is no search tree. So hand the two limits down, as the checker does.</p>
<p><strong>2.</strong> The middle becomes the root. The heights come out right by themselves.</p>
<p><strong>3.</strong> A root, a thinnest tree of height <code>h − 1</code> and one of height <code>h − 2</code>. Hand out the keys in order.</p>
<p><strong>4.</strong> At each node, if the left side's latest end is after our start, go left only. If there is no overlap there, there is none on the right either. Why? The interval with that latest end reaches past our start. If it does not overlap ours, it can only begin after our end. And everything on the right begins later still.</p>
<p><strong>5.</strong> The same as <code>delete</code>, but steer by position. The replacement is number 0 of the right side.</p>
<p><strong>6.</strong> Take the smallest key out of B and use it as the joint. Go down the edge of the taller tree until the heights match, put the joint there, and repair on the way up.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
NO = -1


def plain(node: Node | None, low=-math.inf, high=math.inf) -> int:
  # 1. the height, or NO as soon as something is wrong. It ignores `node.height`
  
    if node is None:
        return 0
    if not low < node.key < high:
        return NO
    left = plain(node.left, low, node.key)
    right = plain(node.right, node.key, high)
    if left == NO or right == NO or abs(left - right) > 1:
        return NO
    return 1 + max(left, right)


def tree(key: int, left: Node | None = None, right: Node | None = None) -> Node:
    node = Node(key)
    node.left, node.right = left, right
    update(node)
    return node


def from_sorted(keys: list[int], start: int, end: int) -> Node | None:  # 2.
    if start == end:
        return None
    middle = (start + end) // 2
    left = from_sorted(keys, start, middle)
    return tree(keys[middle], left, from_sorted(keys, middle + 1, end))


def thinnest(h: int, first: int = 1) -> tuple[Node | None, int]:  # 3.
    """The tree with the keys from `first` on, and the next free key."""
    if h <= 0:
        return None, first
    left, key = thinnest(h - 1, first)
    right, after = thinnest(h - 2, key + 1)
    return tree(key, left, right), after


def join(a: Node | None, joint: int, b: Node | None) -> Node:  # 6.
    """All of `a` < joint < all of `b`."""
    if height(a) > height(b) + 1:
        a.right = join(a.right, joint, b)  # go down where A is still too tall
        return balance(a)
    if height(b) > height(a) + 1:
        b.left = join(a, joint, b.left)
        return balance(b)
    return tree(joint, a, b)  # as tall as each other, or nearly


def glue(a: Node | None, b: Node | None) -> Node | None:
    if b is None:
        return a
    smallest = b
    while smallest.left is not None:
        smallest = smallest.left
    joint = smallest.key
    return join(a, joint, delete(b, joint))


if __name__ == "__main__":
    good, bad = tree(3, tree(1), tree(5)), tree(3, tree(5), tree(1))
    print(plain(good), plain(bad), plain(tree(1, None, tree(2, None, tree(3)))))
    keys = list(range(1000))
    root = from_sorted(keys, 0, len(keys))
    print("height", check(root), " rotations", rotations)
    print([thinnest(h)[1] - 1 for h in range(1, 7)], check(thinnest(6)[0]))
    for sizes in ((1000, 10), (10, 1000)):
        keys = list(range(1, sum(sizes) + 1))
        a = from_sorted(keys, 0, sizes[0])
        b = from_sorted(keys, sizes[0], len(keys))
        print("glued: height", check(glue(a, b)))
```

This goes below the program from [Which bookings are in the way?](#which-bookings-are-in-the-way), in place of its last part.

```python
# Goes below the program from "Which bookings are in the way?".
# 4. only one way down
def in_the_way(n: Node | None, start: int, end: int) -> bool:
    while n is not None:
        if n.start < end and n.end > start:
            return True
        if n.left is not None and n.left.latest > start:
            # nobody there who overlaps? Then nobody on the right, too
            n = n.left
        else:
            n = n.right
    return False


if __name__ == "__main__":
    hall = None
    events = ((9, 17), (9, 10), (10, 11), (11, 12), (13, 14), (16, 18))
    for start, end in events:
        hall = add(hall, Node(start, end, "an event"))
    print([in_the_way(hall, *test) for test in ((10, 12), (7, 9), (18, 20))])
```

This goes below the program from [Line 25,000 of a long text](#line-25000-of-a-long-text), in place of its last part.

```python
# Goes below the program from "Line 25,000 of a long text".
def balance(n: Node) -> Node:  # the last part of `insert_at`, as a function
    update(n)
    lean = height(n.left) - height(n.right)
    if lean > 1:
        if height(n.left.left) < height(n.left.right):
            n.left = rotate_left(n.left)
        return rotate_right(n)
    if lean < -1:
        if height(n.right.right) < height(n.right.left):
            n.right = rotate_right(n.right)
        return rotate_left(n)
    return n


def delete_at(n: Node, i: int) -> Node | None:  # 5. steered by position
    before = size(n.left)
    if i < before:
        n.left = delete_at(n.left, i)
    elif i > before:
        n.right = delete_at(n.right, i - before - 1)
    elif n.left is None or n.right is None:
        return n.left or n.right
    else:
        n.line = line_at(n.right, 0)  # the next line moves up here
        n.right = delete_at(n.right, 0)
    return balance(n)


if __name__ == "__main__":
    text = None
    for i in range(50_000):
        text = insert_at(text, i, f"line {i}")
    text = delete_at(text, 25_000)
    print(line_at(text, 24_999), "|", line_at(text, 25_000), "|", size(text))
```

In exercise 6, the joint is put at a place where both sides have nearly the same height. From there to the top, each node can be out of balance by one at most, and `balance` repairs that. The walk down the edge has only as many steps as the two heights differ.

</details>
