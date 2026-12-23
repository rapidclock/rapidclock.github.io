---
title: Red-Black Tree
description: The balanced tree inside most ordered maps. Its rules look arbitrary until you see that red nodes are glued to their parents. Then every rule, every rotation and even deletion follows from one simple picture.
level: Advanced
time: 50 min
prereqs:
  - /data-structures/trees/binary-search-tree/
  - /data-structures/trees/avl-tree/
next:
  - /data-structures/storage/b-tree/
  - /data-structures/lists/skip-lists/
---

## The problem

Red-black trees are everywhere: in the ordered maps of C++ and Java, and in the scheduler of the Linux kernel. And most people who learned them remember five strange rules, a pile of cases, and the wish never to see them again.

The rules look like this. Every node is red or black. The root is black. A red node has no red child. Every way down passes the same number of black nodes. Why those? Why two colours? Who would come up with that?

The usual presentation hides the idea. Red-black trees were found by starting from **another tree, one that is easy to understand**, and then storing it cleverly. We will take the same route. At the end, you can work out every case yourself.

## Building the idea

### Step 1: A tree that grows at the top

A [plain search tree](/data-structures/trees/binary-search-tree/) gets lopsided because it grows at the bottom: a new key makes one branch longer and leaves the others as they are.

Suppose we forbid that. **All leaves must stay on the same level, always.** Then where does a new key go? Into a leaf that is already there. So nodes must be able to hold more than one key. Let us call them *groups*, and allow one, two or three keys in each.

A group with two keys has three trees below: one for smaller, one for between, and one for larger. Here is a tree with ten keys:

```text
                  [4]
              /         \
          [2]             [6 8]
         /   \          /   |   \
      [1]    [3]      [5]  [7]  [9 10]
```

To search, look through the group and choose the right gap. Looking for 7: right of 4, between 6 and 8, found.

### Step 2: What happens when a group is full?

Add 11. It belongs beside 9 and 10, which gives `[9 10 11]`. That is allowed.

Add 12. There is no room for four. So **split** the group: the middle key, 10, moves up into the group above. 9 and 11 become groups of their own, and 12 joins the 11.

```text
      [6 8]                         [6 8 10]
     /  |  \             →         /  |  |  \
  [5]  [7]  [9 10 11]           [5] [7] [9] [11 12]
```

What if the group above is full too? Then it is split in the same way, and its middle key moves up. This may go on to the root. If the root is split, its middle key becomes a new root on its own.

And that is the only way for this tree to get taller: **at the top**. Then every leaf moves down one level at the same moment. So the leaves stay on one level, and nothing ever has to be balanced.

With at least two ways on from each group, a tree with 100,000 keys has at most 16 levels.

### Step 3: Store it as a binary tree

Groups are easy to think about and awkward to program: nodes of three kinds, keys to be shifted, and special cases for each kind.

So store a group as a **small binary tree**. One key is on top, and the others hang from it. To remember that they belong together, paint them red:

```text
   [8]              [8 9]                      [7 8 9]

    8          8              9                   8
                \      or    /                  /   \
                 9 (red)    8 (red)        7 (red)   9 (red)
```

With three keys, the middle one must be on top. With two keys there is no middle, so either of them may be on top. Both forms mean the same group.

Read *red* as: **"I am glued to my parent. We are one group."** Every group has exactly one black node, on top.

That is a red-black tree. There is nothing more to it. Now read the strange rules again:

| The rule | What it says about groups |
| --- | --- |
| The root is black | The top of a group is black, and the root has nobody to be glued to. |
| A red node has no red child | A group is one black key with at most two reds *directly* below. So at most three keys. |
| Every way down has the same number of blacks | All leaves are on the same level. |

### Step 4: How tall can it be?

Count blacks, and you count groups. If each way down passes 3 groups, the shortest one has 3 nodes, all black. The longest has a red in each group as well, which makes 6. So **no way down is more than twice as long as another.**

With `n` keys there are at most `log₂(n + 1)` groups on the way, so the height is at most `2 log₂(n + 1)`. For 100,000 keys that is 33, where an [AVL tree](/data-structures/trees/avl-tree/) promises 23.

### Step 5: Insert

A new key joins an existing group. So it is always **red**. Red changes no count of blacks, so the leaves stay on one level.

If its parent is black, there was room in the group. Done.

If its parent is red, there are two reds in a row. Go to the black node above them, the top of the group. There are only two possibilities, and the other child of that black node decides:

**The other child is red.** Then the group had three keys and was full. *Split it.* The two red children become black: now they are groups of their own. The top becomes red: now it is glued to *its* parent, which means it has moved up into the group above. No node has moved in memory. Three colours have changed.

```text
        8                       8 (red)
      /   \                   /   \
  7 (red)  9 (red)     →     7     9
             \                       \
             10 (red)                 10 (red)
```

**The other child is black, or missing.** Then the group had only two keys. There *is* room for a third, and it is only arranged badly: three in a row instead of one on top and two below. A [rotation](/data-structures/trees/avl-tree/) puts the middle key on top. If the three form a zigzag, it takes one more rotation first, exactly as in an AVL tree.

```text
    8                             9
      \                         /   \
       9 (red)         →    8 (red)  10 (red)
         \
         10 (red)
```

After a split, the group above may have two reds in a row. Go on there. After a rotation, you are done. At the very end, if the root has turned red, paint it black. That is the moment when the tree grows by one level.

### Step 6: Delete

As in every search tree, a key with two children is replaced by the next larger key, and *that* one is removed. So we only ever remove something at the bottom.

**It was red.** Then its group had more than one key. Take it out. Done.

**It was black with a red child.** The same: a group with two keys. The red one moves up and becomes black. Done.

**It was black and alone.** Now a whole group is gone, and this way down has one black too few. That side is **one short**. Where can we get a replacement? There is one place to look: the neighbouring group.

**The neighbour has a key to spare** (at least one red child). Then *borrow* one. But not directly, since then the order would be wrong. The parent's key comes down to us, and the neighbour's key goes up in its place. Here the 1 has just been deleted, and the 3 is the spare key next door:

```text
        [2]                          [3]
       /   \             →          /   \
     [ ]   [3 4]                  [2]   [4]
```

Every group has a key again. In the binary tree, that is a rotation. Done.

**The neighbour is alone too.** Then *merge*: take the parent's key down between us, and make one group out of what is left. Here the 3 has been deleted, and next door there is only a 1:

```text
        [2 5]                        [5]
       /  |  \           →          /   \
     [1] [ ] [6]                 [1 2]  [6]
```

In colours: the neighbour becomes red. The parent's group had a second key, so it can do without this one. Done. But what if it had only this one?

```text
   [2]                          [ ]        now this place is one short
  /   \             →           |
[1]   [ ]                     [1 2]
```

Then the debt has moved one level up. Go on there, in the same way.

There is one trap. Sometimes the sibling in the binary tree is **red**. Then it is not a neighbouring group. It is part of the parent's group. Below, the group is `[2 4]`, and the missing 1 has the red 4 as its sibling. Rotate, so that the 4 is on top. It is still the group `[2 4]`, but now the sibling is the 3, and that is the real neighbour:

```text
       2                                4
     /   \                            /   \
   ( )    4 (red)        →      2 (red)    5
         /  \                   /   \
        3    5                ( )    3
```

If the root is one short, everything is. Then all ways are equally long again, and the tree has lost a level.

So insertion is *join, or split*. Deletion is *leave, or borrow, or merge*. Those five words are the whole algorithm.

## What people get wrong

- **"The colours describe the keys."** They describe the arrow to the parent: glued, or not. The same key changes colour many times.
- **"A red-black tree is balanced like an AVL tree."** One side may be twice as tall as the other. Only the count of blacks is equal.
- **"New nodes are red because of a convention."** A black one would make one way down longer than all the others, at once. Red keeps the hard rule and may break the easy one.
- **"AVL trees are faster to search, and red-black trees are faster to change."** It is repeated everywhere. We measured with 100,000 shuffled keys: 16.0 steps for an average search in both. Deleting half of them took 20,000 rotations in both. Inserting took 70,000 in the AVL tree and 58,000 here. The real difference is in the *worst* case.
- **"I should write one for my project."** Almost never. Use the ordered map of your library. Learn this one to understand what it does, and because [B-trees](/data-structures/storage/b-tree/) are the same idea with bigger groups.

## Try it yourself

Set **View** to *Red glued to its parent*. That shows the groups. Switch back whenever you like.

{% include viz.html type="rb-tree" %}

1. Insert 15. It joins the group of 10, and nothing else happens.
2. Now insert 12. The group is full. Watch the split, and which key moves up.
3. Press **Reset**, then insert 1. The group had room, and needs a rotation.
4. Press **Insert 1 to 10 in order** in the glued view. At which keys does the tree get a new level?
5. Continue from there. Delete 3. First a merge, then a borrow one level up. Follow it with Step 6.

## Operations and their cost

| Operation | Time | Rotations | Why |
| --- | --- | --- | --- |
| Search | `O(log n)` | 0 | At most `2 log₂(n + 1)` steps, about `log₂ n` on average. |
| Insert | `O(log n)` | At most 2 | Splits only change colours. A rotation ends the repair. |
| Delete | `O(log n)` | At most 3 | Merges only change colours. Borrowing ends the repair. |
| Next key, smallest, largest | `O(log n)` | 0 | As in any search tree. |
| `k` keys in a range | `O(log n + k)` | 0 | As in any search tree. |

Memory: one bit more than a plain search tree. Linux does not even spend that. The colour is hidden in the lowest bit of the arrow to the parent, which is always zero, since addresses of nodes are even.

## Build it by hand

Every case has a mirror image. To write each only once, keep the two children in an array: `kids[0]` is left and `kids[1]` is right. Then `1 - side` is the other side.

### Build 1: The node

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    __slots__ = ("key", "red", "kids")

    def __init__(self, key: int) -> None:
        self.key = key
        self.red = True  # a new node always starts red
        self.kids: list[Node | None] = [None, None]  # 0 is left, 1 is right


def is_red(node: Node | None) -> bool:
    return node is not None and node.red
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Tree = Option<Box<Node>>;

struct Node {
    key: i64,
    red: bool,
    kids: [Tree; 2], // 0 is left, 1 is right
}

fn is_red(tree: &Tree) -> bool {
    tree.as_ref().is_some_and(|node| node.red)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Node struct {
	key  int
	red  bool
	kids [2]*Node // 0 is left, 1 is right
}

func isRed(n *Node) bool { return n != nil && n.red }

func sideOf(key int, n *Node) int {
	if key > n.key {
		return 1
	}
	return 0
}
```

</div>
</div>

### Build 2: One rotation for both directions

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
rotations = 0


def rotate(node: Node, side: int) -> Node:
    """`node` moves down to `side`. The new top takes over its colour."""
    global rotations
    rotations += 1
    top = node.kids[1 - side]
    node.kids[1 - side], top.kids[side] = top.kids[side], node
    top.red, node.red = node.red, True
    return top
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::sync::atomic::{AtomicUsize, Ordering::Relaxed};

static ROTATIONS: AtomicUsize = AtomicUsize::new(0);

/// `node` moves down to `side`. The new top takes over its colour.
fn rotate(mut node: Box<Node>, side: usize) -> Box<Node> {
    ROTATIONS.fetch_add(1, Relaxed);
    let mut top = node.kids[1 - side].take().expect("someone to move up");
    node.kids[1 - side] = top.kids[side].take();
    (top.red, node.red) = (node.red, true);
    top.kids[side] = Some(node);
    top
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
var rotations int

// rotate: n moves down to side. The new top takes over its colour.
func rotate(n *Node, side int) *Node {
	rotations++
	top := n.kids[1-side]
	n.kids[1-side], top.kids[side] = top.kids[side], n
	top.red, n.red = n.red, true
	return top
}
```

</div>
</div>

The last line does more than it seems to. The new top takes the old top's colour, and the old top becomes red. In terms of groups: **the same keys are glued together as before, and another one is in the middle**. To the group above, nothing has changed.

### Build 3: Insert, and repair on the way back

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def insert(node: Node | None, key: int) -> Node:
    if node is None:
        return Node(key)
    if key == node.key:
        return node
    side = int(key > node.key)
    node.kids[side] = insert(node.kids[side], key)
    return repair(node, side)


def repair(node: Node, side: int) -> Node:
    """Two reds in a row below `node`, on this side? Then sort that out."""
    child = node.kids[side]
    inner, outer = child.kids[1 - side], child.kids[side]
    if not child.red or not (is_red(inner) or is_red(outer)):
        return node
    if is_red(node.kids[1 - side]):  # the group is full: split it
        node.red = True
        node.kids[0].red = node.kids[1].red = False
        return node
    if is_red(inner):  # a zigzag: make it a line first
        node.kids[side] = rotate(child, side)
    return rotate(node, 1 - side)


def add(root: Node | None, key: int) -> Node:
    root = insert(root, key)
    root.red = False
    return root
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn insert(tree: Tree, key: i64) -> Box<Node> {
    let Some(mut node) = tree else {
        // a new node always starts red
        return Box::new(Node {
            key,
            red: true,
            kids: [None, None],
        });
    };
    if key == node.key {
        return node;
    }
    let side = (key > node.key) as usize;
    node.kids[side] = Some(insert(node.kids[side].take(), key));
    repair(node, side)
}

/// Two reds in a row below `node`, on this side? Then sort that out.
fn repair(mut node: Box<Node>, side: usize) -> Box<Node> {
    let child = node.kids[side].as_ref().unwrap();
    let (inner, outer) = (is_red(&child.kids[1 - side]), is_red(&child.kids[side]));
    if !child.red || !(inner || outer) {
        return node;
    }
    if is_red(&node.kids[1 - side]) {
        // the group is full: split it
        node.red = true;
        node.kids
            .iter_mut()
            .flatten()
            .for_each(|kid| kid.red = false);
        return node;
    }
    if inner {
        // a zigzag: make it a line first
        node.kids[side] = node.kids[side].take().map(|child| rotate(child, side));
    }
    rotate(node, 1 - side)
}

fn add(root: Tree, key: i64) -> Tree {
    let mut root = insert(root, key);
    root.red = false;
    Some(root)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func insert(n *Node, key int) *Node {
	if n == nil {
		return &Node{key: key, red: true} // a new node always starts red
	}
	if key == n.key {
		return n
	}
	side := sideOf(key, n)
	n.kids[side] = insert(n.kids[side], key)
	return repair(n, side)
}

// repair: two reds in a row below n, on this side? Then sort that out.
func repair(n *Node, side int) *Node {
	child := n.kids[side]
	inner, outer := child.kids[1-side], child.kids[side]
	if !child.red || !(isRed(inner) || isRed(outer)) {
		return n
	}
	if isRed(n.kids[1-side]) { // the group is full: split it
		n.red = true
		n.kids[0].red, n.kids[1].red = false, false
		return n
	}
	if isRed(inner) { // a zigzag: make it a line first
		n.kids[side] = rotate(child, side)
	}
	return rotate(n, 1-side)
}

func add(root *Node, key int) *Node {
	root = insert(root, key)
	root.red = false
	return root
}
```

</div>
</div>

`repair` is Step 5. It looks from the black node on top: is there a red child with a red child? If so, the other child decides between splitting and turning.

### Build 4: Delete

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def delete(node: Node | None, key: int) -> tuple[Node | None, bool]:
    """The tree without `key`, and whether it is now one black node short."""
    if node is None:
        return None, False
    side = int(key > node.key)
    if key == node.key:
        if node.kids[0] is None or node.kids[1] is None:
            child = node.kids[0] or node.kids[1]
            if child is not None:
                child.red = False  # it was red, and takes over the black
            return child, child is None and not node.red
        next_up = node.kids[1]
        while next_up.kids[0] is not None:
            next_up = next_up.kids[0]
        node.key = key = next_up.key
        side = 1
    node.kids[side], short = delete(node.kids[side], key)
    return repay(node, side) if short else (node, False)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The tree without `key`, and whether it is now one black node short.
fn delete(tree: Tree, mut key: i64) -> (Tree, bool) {
    let Some(mut node) = tree else {
        return (None, false);
    };
    let mut side = (key > node.key) as usize;
    if key == node.key {
        if node.kids[0].is_none() || node.kids[1].is_none() {
            let [left, right] = node.kids;
            return match left.or(right) {
                Some(mut child) => {
                    child.red = false; // it was red, and takes over the black
                    (Some(child), false)
                }
                None => (None, !node.red),
            };
        }
        let mut next_up = node.kids[1].as_ref().unwrap();
        while let Some(left) = &next_up.kids[0] {
            next_up = left;
        }
        key = next_up.key;
        node.key = key;
        side = 1;
    }
    let (kid, short) = delete(node.kids[side].take(), key);
    node.kids[side] = kid;
    let (node, short) = if short {
        repay(node, side)
    } else {
        (node, false)
    };
    (Some(node), short)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// del returns the tree without key, and whether it is now one black node short.
func del(n *Node, key int) (*Node, bool) {
	if n == nil {
		return nil, false
	}
	side := sideOf(key, n)
	if key == n.key {
		if n.kids[0] == nil || n.kids[1] == nil {
			child := n.kids[0]
			if child == nil {
				child = n.kids[1]
			}
			if child == nil {
				return nil, !n.red
			}
			child.red = false // it was red, and takes over the black
			return child, false
		}
		nextUp := n.kids[1]
		for nextUp.kids[0] != nil {
			nextUp = nextUp.kids[0]
		}
		n.key, key = nextUp.key, nextUp.key
		side = 1
	}
	kid, short := del(n.kids[side], key)
	n.kids[side] = kid
	if short {
		return repay(n, side)
	}
	return n, false
}
```

</div>
</div>

It returns two things: the tree, and whether that tree is **one black short**. The caller must do something about it.

If a node has only one child, that child is always red. (A black one would make its side longer than the empty side.) So the case is always "a group with two keys".

### Build 5: Pay the debt

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def repay(node: Node, side: int) -> tuple[Node, bool]:
    """The tree on `side` is one black node short. Find one."""
    other = 1 - side
    sibling = node.kids[other]
    if sibling.red:  # it belongs to our own group: turn, and look again
        top = rotate(node, side)
        top.kids[side], _ = repay(node, side)
        return top, False
    if not is_red(sibling.kids[0]) and not is_red(sibling.kids[1]):
        sibling.red = True  # nothing to lend: merge
        was_red, node.red = node.red, False
        return node, not was_red  # still short? Then the next one up must pay
    if not is_red(sibling.kids[other]):  # the spare key is on our side: a zigzag, make it a line
        node.kids[other] = rotate(sibling, other)
    top = rotate(node, side)  # borrow, by way of the parent
    top.kids[0].red = top.kids[1].red = False
    return top, False


def remove(root: Node | None, key: int) -> Node | None:
    root, _ = delete(root, key)
    if root is not None:
        root.red = False
    return root
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The tree on `side` is one black node short. Find one.
fn repay(mut node: Box<Node>, side: usize) -> (Box<Node>, bool) {
    let other = 1 - side;
    let sibling = node.kids[other]
        .as_mut()
        .expect("the other side has blacks");
    if sibling.red {
        // it belongs to our own group: turn, and look again
        let mut top = rotate(node, side);
        let node = top.kids[side].take().unwrap();
        top.kids[side] = Some(repay(node, side).0);
        return (top, false);
    }
    if !is_red(&sibling.kids[0]) && !is_red(&sibling.kids[1]) {
        sibling.red = true; // nothing to lend: merge
        let was_red = node.red;
        node.red = false;
        return (node, !was_red); // still short? Then the next one up must pay
    }
    if !is_red(&sibling.kids[other]) {
        // the spare key is on our side: a zigzag, so make it a line first
        node.kids[other] = node.kids[other]
            .take()
            .map(|sibling| rotate(sibling, other));
    }
    let mut top = rotate(node, side); // borrow, by way of the parent
    top.kids
        .iter_mut()
        .flatten()
        .for_each(|kid| kid.red = false);
    (top, false)
}

fn remove(root: Tree, key: i64) -> Tree {
    let (mut root, _) = delete(root, key);
    if let Some(node) = &mut root {
        node.red = false;
    }
    root
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// repay: the tree on side is one black node short. Find one.
func repay(n *Node, side int) (*Node, bool) {
	other := 1 - side
	sibling := n.kids[other]
	if sibling.red { // it belongs to our own group: turn, and look again
		top := rotate(n, side)
		top.kids[side], _ = repay(n, side)
		return top, false
	}
	if !isRed(sibling.kids[0]) && !isRed(sibling.kids[1]) {
		sibling.red = true // nothing to lend: merge
		wasRed := n.red
		n.red = false
		return n, !wasRed // still short? Then the next one up must pay
	}
	if !isRed(sibling.kids[other]) { // the spare key is on our side: a zigzag, make it a line
		n.kids[other] = rotate(sibling, other)
	}
	top := rotate(n, side) // borrow, by way of the parent
	top.kids[0].red, top.kids[1].red = false, false
	return top, false
}

func remove(root *Node, key int) *Node {
	root, _ = del(root, key)
	if root != nil {
		root.red = false
	}
	return root
}
```

</div>
</div>

The three parts are the three situations from Step 6: a sibling from our own group, a neighbour that has nothing to lend, and one that has. In the first part, the function calls itself once. By then the node is red, so the debt is certainly settled there.

Borrowing sometimes takes two rotations. If the neighbour's spare key hangs on the side towards us, the three keys form a zigzag, just as they can when you insert. The first rotation makes them a line, and the second one lends the key.

### Build 6: Check, and show the groups

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import math


def check(node: Node | None, low: float = -math.inf, high: float = math.inf) -> int:
    """The number of black nodes on every way down. Complains if they differ."""
    if node is None:
        return 0
    left, right = node.kids
    assert low < node.key < high, f"{node.key} is on the wrong side"
    assert not (node.red and (is_red(left) or is_red(right))), f"two reds at {node.key}"
    blacks = check(left, low, node.key)
    assert blacks == check(right, node.key, high), f"black counts differ at {node.key}"
    return blacks + (not node.red)

def height(node: Node | None) -> int:
    return 1 + max(map(height, node.kids)) if node else 0
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The number of black nodes on every way down. Complains if they differ.
fn check(tree: &Tree, low: i64, high: i64) -> usize {
    let Some(node) = tree else { return 0 };
    let [left, right] = &node.kids;
    assert!(
        low < node.key && node.key < high,
        "{} is on the wrong side",
        node.key
    );
    assert!(
        !node.red || !(is_red(left) || is_red(right)),
        "two reds at {}",
        node.key
    );
    let blacks = check(left, low, node.key);
    assert!(
        blacks == check(right, node.key, high),
        "black counts differ at {}",
        node.key
    );
    blacks + !node.red as usize
}

fn height(tree: &Tree) -> usize {
    tree.as_ref()
        .map_or(0, |n| 1 + height(&n.kids[0]).max(height(&n.kids[1])))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// check returns the number of black nodes on every way down. It panics if they differ.
func check(n *Node, low, high int) int {
	if n == nil {
		return 0
	}
	left, right := n.kids[0], n.kids[1]
	if n.key <= low || n.key >= high {
		panic(fmt.Sprint(n.key, " is on the wrong side"))
	}
	if n.red && (isRed(left) || isRed(right)) {
		panic(fmt.Sprint("two reds at ", n.key))
	}
	blacks := check(left, low, n.key)
	if blacks != check(right, n.key, high) {
		panic(fmt.Sprint("black counts differ at ", n.key))
	}
	if !n.red {
		blacks++
	}
	return blacks
}

func height(n *Node) int {
	if n == nil {
		return 0
	}
	return 1 + max(height(n.kids[0]), height(n.kids[1]))
}
```

</div>
</div>

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def show(root: Node | None) -> str:
    """Row by row, with each black node and its red children in one group."""
    rows, row = [], [root] if root else []
    while row:
        groups, below = [], []
        for black in row:
            group = []
            for kid, own in ((black.kids[0], None), (None, black), (black.kids[1], None)):
                if own:
                    group.append(own.key)
                elif is_red(kid):
                    group.append(kid.key)
                    below += [k for k in kid.kids if k]
                elif kid:
                    below.append(kid)
            groups.append("[" + " ".join(map(str, group)) + "]")
        rows.append(" ".join(groups))
        row = below
    return "  /  ".join(rows)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Row by row, with each black node and its red children in one group.
fn show(root: &Tree) -> String {
    let mut rows = Vec::new();
    let mut row: Vec<&Node> = root.as_deref().into_iter().collect();
    while !row.is_empty() {
        let (mut groups, mut below) = (Vec::new(), Vec::new());
        for black in row {
            let mut group = Vec::new();
            for side in 0..2 {
                match black.kids[side].as_deref() {
                    Some(kid) if kid.red => {
                        group.push(kid.key.to_string());
                        below.extend(kid.kids.iter().flatten().map(|k| &**k));
                    }
                    Some(kid) => below.push(kid),
                    None => {}
                }
                if side == 0 {
                    group.push(black.key.to_string());
                }
            }
            groups.push(format!("[{}]", group.join(" ")));
        }
        rows.push(groups.join(" "));
        row = below;
    }
    rows.join("  /  ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// show goes row by row, with each black node and its red children in one group.
func show(root *Node) string {
	var rows []string
	for row := []*Node{root}; len(row) > 0; {
		var groups []string
		var below []*Node
		for _, black := range row {
			var group []string
			for side, kid := range black.kids {
				if isRed(kid) {
					group = append(group, fmt.Sprint(kid.key))
					for _, k := range kid.kids {
						if k != nil {
							below = append(below, k)
						}
					}
				} else if kid != nil {
					below = append(below, kid)
				}
				if side == 0 {
					group = append(group, fmt.Sprint(black.key))
				}
			}
			groups = append(groups, "["+strings.Join(group, " ")+"]")
		}
		rows = append(rows, strings.Join(groups, " "))
		row = below
	}
	return strings.Join(rows, "  /  ")
}
```

</div>
</div>

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
root = None
for key in range(1, 11):
    root = add(root, key)
    check(root)
    print(f"add {key}: {show(root)}")
for key in (3, 1, 8, 5):
    root = remove(root, key)
    check(root)
    print(f"remove {key}: {show(root)}")

x = 1
for name in ("sorted", "shuffled"):
    root, rotations = None, 0
    for i in range(100_000):
        x = x * 48271 % 2147483647
        root = add(root, i if name == "sorted" else x)
    print(f"100,000 {name} keys: {check(root)} blacks, ", end="")
    print(f"height {height(root)}, {rotations} rotations")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut root = None;
for key in 1..=10 {
    root = add(root, key);
    check(&root, i64::MIN, i64::MAX);
    println!("add {key}: {}", show(&root));
}
for key in [3, 1, 8, 5] {
    root = remove(root, key);
    check(&root, i64::MIN, i64::MAX);
    println!("remove {key}: {}", show(&root));
}

let mut x = 1;
for name in ["sorted", "shuffled"] {
    root = None;
    ROTATIONS.store(0, Relaxed);
    for i in 0..100_000 {
        x = x * 48271 % 2147483647;
        root = add(root, if name == "sorted" { i } else { x });
    }
    let (blacks, turns) = (check(&root, i64::MIN, i64::MAX), ROTATIONS.load(Relaxed));
    println!(
        "100,000 {name} keys: {blacks} blacks, height {}, {turns} rotations",
        height(&root)
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
var root *Node
for key := 1; key <= 10; key++ {
	root = add(root, key)
	check(root, math.MinInt, math.MaxInt)
	fmt.Printf("add %d: %s\n", key, show(root))
}
for _, key := range []int{3, 1, 8, 5} {
	root = remove(root, key)
	check(root, math.MinInt, math.MaxInt)
	fmt.Printf("remove %d: %s\n", key, show(root))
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
		root = add(root, key)
	}
	blacks := check(root, math.MinInt, math.MaxInt)
	fmt.Printf("100,000 %s keys: %d blacks, height %d, %d rotations\n",
		name, blacks, height(root), rotations)
}
```

</div>
</div>

```text
add 1: [1]
add 2: [1 2]
add 3: [1 2 3]
add 4: [2]  /  [1] [3 4]
add 5: [2]  /  [1] [3 4 5]
add 6: [2 4]  /  [1] [3] [5 6]
add 7: [2 4]  /  [1] [3] [5 6 7]
add 8: [2 4 6]  /  [1] [3] [5] [7 8]
add 9: [2 4 6]  /  [1] [3] [5] [7 8 9]
add 10: [4]  /  [2] [6 8]  /  [1] [3] [5] [7] [9 10]
remove 3: [6]  /  [4] [8]  /  [1 2] [5] [7] [9 10]
remove 1: [6]  /  [4] [8]  /  [2] [5] [7] [9 10]
remove 8: [6]  /  [4] [9]  /  [2] [5] [7] [10]
remove 5: [6 9]  /  [2 4] [7] [10]
100,000 sorted keys: 16 blacks, height 31, 99969 rotations
100,000 shuffled keys: 11 blacks, height 21, 58351 rotations
```

Each line shows the groups row by row. **The number of rows is the same for every way down**, and it only changes at the top: at `add 4`, `add 10`, and back at `remove 5`.

Follow `remove 3` slowly. The group `[3]` disappears. Its neighbour `[1]` has nothing to lend, so it merges with 2 to `[1 2]`. Now that whole side is one short. Its neighbour is `[6 8]`, and that can lend: 4 comes down, 6 goes up, and the 5 moves over.

Look at the last two lines too. After 100,000 insertions in sorted order the height is 31, close to the limit. That is one long edge on the right, though. The average key was reached in 16.1 steps, and in an AVL tree in 15.7.

**Break it on purpose.**

**Break 1: insert black.** Let a new node start black.

```text
add 1: [1]
AssertionError: black counts differ at 1
```

The very second key makes one way longer than the other. The strict rule breaks at once.

**Break 2: forget the zigzag.** Leave out the first rotation, and add 1, 3, 2.

```text
add 1: [1]
add 3: [1 3]
add 2: [1 3]  /  [2]
AssertionError: two reds at 1
```

The largest key came to the top instead of the middle one. Below it, there are still two reds in a row. (`show` puts a second row there, which is wrong as well.)

**Break 3: ignore the debt.** Let `delete` return the tree without repaying.

```text
AssertionError: black counts differ at 2
```

Removing 3 leaves the 2 with one child, and that child is black. Searching would still work. This is how such mistakes survive: **the tree only gets slower, month after month.**

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

import math

rotations = 0


class Node:
    __slots__ = ("key", "red", "kids")

    def __init__(self, key: int) -> None:
        self.key = key
        self.red = True  # a new node always starts red
        self.kids: list[Node | None] = [None, None]  # 0 is left, 1 is right


def is_red(node: Node | None) -> bool:
    return node is not None and node.red


def rotate(node: Node, side: int) -> Node:
    """`node` moves down to `side`. The new top takes over its colour."""
    global rotations
    rotations += 1
    top = node.kids[1 - side]
    node.kids[1 - side], top.kids[side] = top.kids[side], node
    top.red, node.red = node.red, True
    return top


def insert(node: Node | None, key: int) -> Node:
    if node is None:
        return Node(key)
    if key == node.key:
        return node
    side = int(key > node.key)
    node.kids[side] = insert(node.kids[side], key)
    return repair(node, side)


def repair(node: Node, side: int) -> Node:
    """Two reds in a row below `node`, on this side? Then sort that out."""
    child = node.kids[side]
    inner, outer = child.kids[1 - side], child.kids[side]
    if not child.red or not (is_red(inner) or is_red(outer)):
        return node
    if is_red(node.kids[1 - side]):  # the group is full: split it
        node.red = True
        node.kids[0].red = node.kids[1].red = False
        return node
    if is_red(inner):  # a zigzag: make it a line first
        node.kids[side] = rotate(child, side)
    return rotate(node, 1 - side)


def add(root: Node | None, key: int) -> Node:
    root = insert(root, key)
    root.red = False
    return root


def delete(node: Node | None, key: int) -> tuple[Node | None, bool]:
    """The tree without `key`, and whether it is now one black node short."""
    if node is None:
        return None, False
    side = int(key > node.key)
    if key == node.key:
        if node.kids[0] is None or node.kids[1] is None:
            child = node.kids[0] or node.kids[1]
            if child is not None:
                child.red = False  # it was red, and takes over the black
            return child, child is None and not node.red
        next_up = node.kids[1]
        while next_up.kids[0] is not None:
            next_up = next_up.kids[0]
        node.key = key = next_up.key
        side = 1
    node.kids[side], short = delete(node.kids[side], key)
    return repay(node, side) if short else (node, False)


def repay(node: Node, side: int) -> tuple[Node, bool]:
    """The tree on `side` is one black node short. Find one."""
    other = 1 - side
    sibling = node.kids[other]
    if sibling.red:  # it belongs to our own group: turn, and look again
        top = rotate(node, side)
        top.kids[side], _ = repay(node, side)
        return top, False
    if not is_red(sibling.kids[0]) and not is_red(sibling.kids[1]):
        sibling.red = True  # nothing to lend: merge
        was_red, node.red = node.red, False
        return node, not was_red  # still short? Then the next one up must pay
    if not is_red(sibling.kids[other]):  # the spare key is on our side: a zigzag, make it a line
        node.kids[other] = rotate(sibling, other)
    top = rotate(node, side)  # borrow, by way of the parent
    top.kids[0].red = top.kids[1].red = False
    return top, False


def remove(root: Node | None, key: int) -> Node | None:
    root, _ = delete(root, key)
    if root is not None:
        root.red = False
    return root


def check(node: Node | None, low: float = -math.inf, high: float = math.inf) -> int:
    """The number of black nodes on every way down. Complains if they differ."""
    if node is None:
        return 0
    left, right = node.kids
    assert low < node.key < high, f"{node.key} is on the wrong side"
    assert not (node.red and (is_red(left) or is_red(right))), f"two reds at {node.key}"
    blacks = check(left, low, node.key)
    assert blacks == check(right, node.key, high), f"black counts differ at {node.key}"
    return blacks + (not node.red)


def height(node: Node | None) -> int:
    return 1 + max(map(height, node.kids)) if node else 0


def show(root: Node | None) -> str:
    """Row by row, with each black node and its red children in one group."""
    rows, row = [], [root] if root else []
    while row:
        groups, below = [], []
        for black in row:
            group = []
            for kid, own in ((black.kids[0], None), (None, black), (black.kids[1], None)):
                if own:
                    group.append(own.key)
                elif is_red(kid):
                    group.append(kid.key)
                    below += [k for k in kid.kids if k]
                elif kid:
                    below.append(kid)
            groups.append("[" + " ".join(map(str, group)) + "]")
        rows.append(" ".join(groups))
        row = below
    return "  /  ".join(rows)


if __name__ == "__main__":
    root = None
    for key in range(1, 11):
        root = add(root, key)
        check(root)
        print(f"add {key}: {show(root)}")
    for key in (3, 1, 8, 5):
        root = remove(root, key)
        check(root)
        print(f"remove {key}: {show(root)}")

    x = 1
    for name in ("sorted", "shuffled"):
        root, rotations = None, 0
        for i in range(100_000):
            x = x * 48271 % 2147483647
            root = add(root, i if name == "sorted" else x)
        print(f"100,000 {name} keys: {check(root)} blacks, ", end="")
        print(f"height {height(root)}, {rotations} rotations")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::sync::atomic::{AtomicUsize, Ordering::Relaxed};

static ROTATIONS: AtomicUsize = AtomicUsize::new(0);

type Tree = Option<Box<Node>>;

struct Node {
    key: i64,
    red: bool,
    kids: [Tree; 2], // 0 is left, 1 is right
}

fn is_red(tree: &Tree) -> bool {
    tree.as_ref().is_some_and(|node| node.red)
}

/// `node` moves down to `side`. The new top takes over its colour.
fn rotate(mut node: Box<Node>, side: usize) -> Box<Node> {
    ROTATIONS.fetch_add(1, Relaxed);
    let mut top = node.kids[1 - side].take().expect("someone to move up");
    node.kids[1 - side] = top.kids[side].take();
    (top.red, node.red) = (node.red, true);
    top.kids[side] = Some(node);
    top
}

fn insert(tree: Tree, key: i64) -> Box<Node> {
    let Some(mut node) = tree else {
        // a new node always starts red
        return Box::new(Node {
            key,
            red: true,
            kids: [None, None],
        });
    };
    if key == node.key {
        return node;
    }
    let side = (key > node.key) as usize;
    node.kids[side] = Some(insert(node.kids[side].take(), key));
    repair(node, side)
}

/// Two reds in a row below `node`, on this side? Then sort that out.
fn repair(mut node: Box<Node>, side: usize) -> Box<Node> {
    let child = node.kids[side].as_ref().unwrap();
    let (inner, outer) = (is_red(&child.kids[1 - side]), is_red(&child.kids[side]));
    if !child.red || !(inner || outer) {
        return node;
    }
    if is_red(&node.kids[1 - side]) {
        // the group is full: split it
        node.red = true;
        node.kids
            .iter_mut()
            .flatten()
            .for_each(|kid| kid.red = false);
        return node;
    }
    if inner {
        // a zigzag: make it a line first
        node.kids[side] = node.kids[side].take().map(|child| rotate(child, side));
    }
    rotate(node, 1 - side)
}

fn add(root: Tree, key: i64) -> Tree {
    let mut root = insert(root, key);
    root.red = false;
    Some(root)
}

/// The tree without `key`, and whether it is now one black node short.
fn delete(tree: Tree, mut key: i64) -> (Tree, bool) {
    let Some(mut node) = tree else {
        return (None, false);
    };
    let mut side = (key > node.key) as usize;
    if key == node.key {
        if node.kids[0].is_none() || node.kids[1].is_none() {
            let [left, right] = node.kids;
            return match left.or(right) {
                Some(mut child) => {
                    child.red = false; // it was red, and takes over the black
                    (Some(child), false)
                }
                None => (None, !node.red),
            };
        }
        let mut next_up = node.kids[1].as_ref().unwrap();
        while let Some(left) = &next_up.kids[0] {
            next_up = left;
        }
        key = next_up.key;
        node.key = key;
        side = 1;
    }
    let (kid, short) = delete(node.kids[side].take(), key);
    node.kids[side] = kid;
    let (node, short) = if short {
        repay(node, side)
    } else {
        (node, false)
    };
    (Some(node), short)
}

/// The tree on `side` is one black node short. Find one.
fn repay(mut node: Box<Node>, side: usize) -> (Box<Node>, bool) {
    let other = 1 - side;
    let sibling = node.kids[other]
        .as_mut()
        .expect("the other side has blacks");
    if sibling.red {
        // it belongs to our own group: turn, and look again
        let mut top = rotate(node, side);
        let node = top.kids[side].take().unwrap();
        top.kids[side] = Some(repay(node, side).0);
        return (top, false);
    }
    if !is_red(&sibling.kids[0]) && !is_red(&sibling.kids[1]) {
        sibling.red = true; // nothing to lend: merge
        let was_red = node.red;
        node.red = false;
        return (node, !was_red); // still short? Then the next one up must pay
    }
    if !is_red(&sibling.kids[other]) {
        // the spare key is on our side: a zigzag, so make it a line first
        node.kids[other] = node.kids[other]
            .take()
            .map(|sibling| rotate(sibling, other));
    }
    let mut top = rotate(node, side); // borrow, by way of the parent
    top.kids
        .iter_mut()
        .flatten()
        .for_each(|kid| kid.red = false);
    (top, false)
}

fn remove(root: Tree, key: i64) -> Tree {
    let (mut root, _) = delete(root, key);
    if let Some(node) = &mut root {
        node.red = false;
    }
    root
}

/// The number of black nodes on every way down. Complains if they differ.
fn check(tree: &Tree, low: i64, high: i64) -> usize {
    let Some(node) = tree else { return 0 };
    let [left, right] = &node.kids;
    assert!(
        low < node.key && node.key < high,
        "{} is on the wrong side",
        node.key
    );
    assert!(
        !node.red || !(is_red(left) || is_red(right)),
        "two reds at {}",
        node.key
    );
    let blacks = check(left, low, node.key);
    assert!(
        blacks == check(right, node.key, high),
        "black counts differ at {}",
        node.key
    );
    blacks + !node.red as usize
}

fn height(tree: &Tree) -> usize {
    tree.as_ref()
        .map_or(0, |n| 1 + height(&n.kids[0]).max(height(&n.kids[1])))
}

/// Row by row, with each black node and its red children in one group.
fn show(root: &Tree) -> String {
    let mut rows = Vec::new();
    let mut row: Vec<&Node> = root.as_deref().into_iter().collect();
    while !row.is_empty() {
        let (mut groups, mut below) = (Vec::new(), Vec::new());
        for black in row {
            let mut group = Vec::new();
            for side in 0..2 {
                match black.kids[side].as_deref() {
                    Some(kid) if kid.red => {
                        group.push(kid.key.to_string());
                        below.extend(kid.kids.iter().flatten().map(|k| &**k));
                    }
                    Some(kid) => below.push(kid),
                    None => {}
                }
                if side == 0 {
                    group.push(black.key.to_string());
                }
            }
            groups.push(format!("[{}]", group.join(" ")));
        }
        rows.push(groups.join(" "));
        row = below;
    }
    rows.join("  /  ")
}

fn main() {
    let mut root = None;
    for key in 1..=10 {
        root = add(root, key);
        check(&root, i64::MIN, i64::MAX);
        println!("add {key}: {}", show(&root));
    }
    for key in [3, 1, 8, 5] {
        root = remove(root, key);
        check(&root, i64::MIN, i64::MAX);
        println!("remove {key}: {}", show(&root));
    }

    let mut x = 1;
    for name in ["sorted", "shuffled"] {
        root = None;
        ROTATIONS.store(0, Relaxed);
        for i in 0..100_000 {
            x = x * 48271 % 2147483647;
            root = add(root, if name == "sorted" { i } else { x });
        }
        let (blacks, turns) = (check(&root, i64::MIN, i64::MAX), ROTATIONS.load(Relaxed));
        println!(
            "100,000 {name} keys: {blacks} blacks, height {}, {turns} rotations",
            height(&root)
        );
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
	"strings"
)

var rotations int

type Node struct {
	key  int
	red  bool
	kids [2]*Node // 0 is left, 1 is right
}

func isRed(n *Node) bool { return n != nil && n.red }

func sideOf(key int, n *Node) int {
	if key > n.key {
		return 1
	}
	return 0
}

// rotate: n moves down to side. The new top takes over its colour.
func rotate(n *Node, side int) *Node {
	rotations++
	top := n.kids[1-side]
	n.kids[1-side], top.kids[side] = top.kids[side], n
	top.red, n.red = n.red, true
	return top
}

func insert(n *Node, key int) *Node {
	if n == nil {
		return &Node{key: key, red: true} // a new node always starts red
	}
	if key == n.key {
		return n
	}
	side := sideOf(key, n)
	n.kids[side] = insert(n.kids[side], key)
	return repair(n, side)
}

// repair: two reds in a row below n, on this side? Then sort that out.
func repair(n *Node, side int) *Node {
	child := n.kids[side]
	inner, outer := child.kids[1-side], child.kids[side]
	if !child.red || !(isRed(inner) || isRed(outer)) {
		return n
	}
	if isRed(n.kids[1-side]) { // the group is full: split it
		n.red = true
		n.kids[0].red, n.kids[1].red = false, false
		return n
	}
	if isRed(inner) { // a zigzag: make it a line first
		n.kids[side] = rotate(child, side)
	}
	return rotate(n, 1-side)
}

func add(root *Node, key int) *Node {
	root = insert(root, key)
	root.red = false
	return root
}

// del returns the tree without key, and whether it is now one black node short.
func del(n *Node, key int) (*Node, bool) {
	if n == nil {
		return nil, false
	}
	side := sideOf(key, n)
	if key == n.key {
		if n.kids[0] == nil || n.kids[1] == nil {
			child := n.kids[0]
			if child == nil {
				child = n.kids[1]
			}
			if child == nil {
				return nil, !n.red
			}
			child.red = false // it was red, and takes over the black
			return child, false
		}
		nextUp := n.kids[1]
		for nextUp.kids[0] != nil {
			nextUp = nextUp.kids[0]
		}
		n.key, key = nextUp.key, nextUp.key
		side = 1
	}
	kid, short := del(n.kids[side], key)
	n.kids[side] = kid
	if short {
		return repay(n, side)
	}
	return n, false
}

// repay: the tree on side is one black node short. Find one.
func repay(n *Node, side int) (*Node, bool) {
	other := 1 - side
	sibling := n.kids[other]
	if sibling.red { // it belongs to our own group: turn, and look again
		top := rotate(n, side)
		top.kids[side], _ = repay(n, side)
		return top, false
	}
	if !isRed(sibling.kids[0]) && !isRed(sibling.kids[1]) {
		sibling.red = true // nothing to lend: merge
		wasRed := n.red
		n.red = false
		return n, !wasRed // still short? Then the next one up must pay
	}
	if !isRed(sibling.kids[other]) { // the spare key is on our side: a zigzag, make it a line
		n.kids[other] = rotate(sibling, other)
	}
	top := rotate(n, side) // borrow, by way of the parent
	top.kids[0].red, top.kids[1].red = false, false
	return top, false
}

func remove(root *Node, key int) *Node {
	root, _ = del(root, key)
	if root != nil {
		root.red = false
	}
	return root
}

// check returns the number of black nodes on every way down. It panics if they differ.
func check(n *Node, low, high int) int {
	if n == nil {
		return 0
	}
	left, right := n.kids[0], n.kids[1]
	if n.key <= low || n.key >= high {
		panic(fmt.Sprint(n.key, " is on the wrong side"))
	}
	if n.red && (isRed(left) || isRed(right)) {
		panic(fmt.Sprint("two reds at ", n.key))
	}
	blacks := check(left, low, n.key)
	if blacks != check(right, n.key, high) {
		panic(fmt.Sprint("black counts differ at ", n.key))
	}
	if !n.red {
		blacks++
	}
	return blacks
}

func height(n *Node) int {
	if n == nil {
		return 0
	}
	return 1 + max(height(n.kids[0]), height(n.kids[1]))
}

// show goes row by row, with each black node and its red children in one group.
func show(root *Node) string {
	var rows []string
	for row := []*Node{root}; len(row) > 0; {
		var groups []string
		var below []*Node
		for _, black := range row {
			var group []string
			for side, kid := range black.kids {
				if isRed(kid) {
					group = append(group, fmt.Sprint(kid.key))
					for _, k := range kid.kids {
						if k != nil {
							below = append(below, k)
						}
					}
				} else if kid != nil {
					below = append(below, kid)
				}
				if side == 0 {
					group = append(group, fmt.Sprint(black.key))
				}
			}
			groups = append(groups, "["+strings.Join(group, " ")+"]")
		}
		rows = append(rows, strings.Join(groups, " "))
		row = below
	}
	return strings.Join(rows, "  /  ")
}

func main() {
	var root *Node
	for key := 1; key <= 10; key++ {
		root = add(root, key)
		check(root, math.MinInt, math.MaxInt)
		fmt.Printf("add %d: %s\n", key, show(root))
	}
	for _, key := range []int{3, 1, 8, 5} {
		root = remove(root, key)
		check(root, math.MinInt, math.MaxInt)
		fmt.Printf("remove %d: %s\n", key, show(root))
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
			root = add(root, key)
		}
		blacks := check(root, math.MinInt, math.MaxInt)
		fmt.Printf("100,000 %s keys: %d blacks, height %d, %d rotations\n",
			name, blacks, height(root), rotations)
	}
}
```

</div>
</div>

## In your standard library

| | Ordered map | What is inside |
| --- | --- | --- |
| Python | None. A sorted list with `bisect`, or a package. | An array |
| Rust | `BTreeMap`, `BTreeSet` | A B-tree with up to 11 keys in each node |
| Go | None. A sorted slice with `slices.BinarySearch`. | An array |
| C++ | `std::map`, `std::set` | A red-black tree, in all common versions |
| Java | `TreeMap`, `TreeSet` | A red-black tree |

Why did Rust choose a B-tree? It is the tree from Step 1, with groups large enough to fill a few cache lines. Reading eleven neighbouring keys costs hardly more than reading one. The binary form with its colours saves code and wastes that advantage.

## Put it to work

### Keep every old version

*A shop changes prices all day. At any time someone may ask what a product cost in an earlier version of the list. There are 100,000 products.*

Copying the whole list at every change would be far too much. But look at what an insertion touches: only the nodes on **one way down**. All others stay as they are.

So change nothing. Copy the nodes on that way, and let the copies point to the old nodes for everything else. The old root still leads to the old tree, complete. The new root leads to the new one. They share nearly everything.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from dataclasses import dataclass, replace

copies = 0


@dataclass
class Node:
    key: int
    value: str
    red: bool = True
    left: Node | None = None
    right: Node | None = None


def copy(node: Node) -> Node:
    global copies
    copies += 1
    return replace(node)


def is_red(n: Node | None) -> bool:
    return n is not None and n.red


def put(n: Node | None, key: int, value: str) -> Node:
    if n is None:
        return Node(key, value)
    n = copy(n)  # the one new idea: change a copy, never the original
    if key == n.key:
        n.value = value
    elif key < n.key:
        n.left = put(n.left, key, value)
    else:
        n.right = put(n.right, key, value)
    return repair(n)


def repair(n: Node) -> Node:
    left, right = n.left, n.right
    left_clash = is_red(left) and (is_red(left.left) or is_red(left.right))
    right_clash = is_red(right) and (is_red(right.left) or is_red(right.right))
    if not (left_clash or right_clash):
        return n
    if is_red(left) and is_red(right):  # one of them is not ours yet, so copy both
        n.left, n.right = copy(left), copy(right)
        n.red, n.left.red, n.right.red = True, False, False
        return n
    if left_clash:
        if is_red(left.right):
            top = left.right
            left.right, top.left = top.left, left
        else:
            top = left
        n.left, top.right = top.right, n
    else:
        if is_red(right.left):
            top = right.left
            right.left, top.right = top.right, right
        else:
            top = right
        n.right, top.left = top.left, n
    top.red, top.left.red, top.right.red = False, True, True
    return top


def with_change(root: Node | None, key: int, value: str) -> Node:
    root = put(root, key, value)
    root.red = False
    return root


def get(n: Node | None, key: int) -> str:
    while n is not None and n.key != key:
        n = n.left if key < n.key else n.right
    return n.value if n else "nothing"


if __name__ == "__main__":
    root = None
    for product in range(100_000):
        root = with_change(root, product, "5.00")
    versions = [root]

    for product, price in [(7, "4.50"), (99_999, "9.99"), (7, "3.75")]:
        copies = 0
        versions.append(with_change(versions[-1], product, price))
        print(f"version {len(versions) - 1}: {copies} nodes copied, 100,000 in the tree")

    print("product 7:     ", *(get(v, 7) for v in versions))
    print("product 99,999:", *(get(v, 99_999) for v in versions))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cell::Cell;
use std::rc::Rc;

thread_local!(static COPIES: Cell<usize> = const { Cell::new(0) });

type Tree = Option<Rc<Node>>;

struct Node {
    key: u32,
    value: &'static str,
    red: bool,
    kids: [Tree; 2],
}

impl Clone for Node {
    fn clone(&self) -> Self {
        COPIES.set(COPIES.get() + 1);
        Node {
            key: self.key,
            value: self.value,
            red: self.red,
            kids: self.kids.clone(),
        }
    }
}

fn is_red(tree: &Tree) -> bool {
    tree.as_ref().is_some_and(|n| n.red)
}

fn put(tree: Tree, key: u32, value: &'static str) -> Rc<Node> {
    let Some(mut rc) = tree else {
        return Rc::new(Node {
            key,
            value,
            red: true,
            kids: [None, None],
        });
    };
    // The one new idea: make_mut copies a node that anyone else is still using.
    let n = Rc::make_mut(&mut rc);
    if key == n.key {
        n.value = value;
        return rc;
    }
    let side = (key > n.key) as usize;
    n.kids[side] = Some(put(n.kids[side].take(), key, value));
    repair(rc, side)
}

fn rotate(mut rc: Rc<Node>, side: usize) -> Rc<Node> {
    let n = Rc::make_mut(&mut rc);
    let mut top_rc = n.kids[1 - side].take().unwrap();
    let top = Rc::make_mut(&mut top_rc);
    n.kids[1 - side] = top.kids[side].take();
    (top.red, n.red) = (n.red, true);
    top.kids[side] = Some(rc);
    top_rc
}

fn repair(mut rc: Rc<Node>, side: usize) -> Rc<Node> {
    let child = rc.kids[side].as_ref().unwrap();
    let (inner, outer) = (is_red(&child.kids[1 - side]), is_red(&child.kids[side]));
    if !child.red || !(inner || outer) {
        return rc;
    }
    let n = Rc::make_mut(&mut rc);
    if is_red(&n.kids[1 - side]) {
        n.red = true;
        n.kids
            .iter_mut()
            .flatten()
            .for_each(|kid| Rc::make_mut(kid).red = false);
        return rc;
    }
    if inner {
        n.kids[side] = n.kids[side].take().map(|child| rotate(child, side));
    }
    rotate(rc, 1 - side)
}

fn with_change(root: Tree, key: u32, value: &'static str) -> Tree {
    let mut root = put(root, key, value);
    if root.red {
        Rc::make_mut(&mut root).red = false;
    }
    Some(root)
}

fn get(mut tree: &Tree, key: u32) -> &'static str {
    while let Some(n) = tree {
        if n.key == key {
            return n.value;
        }
        tree = &n.kids[(key > n.key) as usize];
    }
    "nothing"
}

fn main() {
    let mut root = None;
    for product in 0..100_000 {
        root = with_change(root, product, "5.00");
    }
    let mut versions = vec![root];

    for (product, price) in [(7, "4.50"), (99_999, "9.99"), (7, "3.75")] {
        COPIES.set(0);
        let latest = versions.last().unwrap().clone(); // one more arrow to the same tree
        versions.push(with_change(latest, product, price));
        let (version, copies) = (versions.len() - 1, COPIES.get());
        println!("version {version}: {copies} nodes copied, 100,000 in the tree");
    }

    let prices = |p| {
        versions
            .iter()
            .map(|v| get(v, p))
            .collect::<Vec<_>>()
            .join(" ")
    };
    println!("product 7:      {}", prices(7));
    println!("product 99,999: {}", prices(99_999));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

var copies int

type Node struct {
	key   int
	value string
	red   bool
	kids  [2]*Node
}

func (n *Node) copy() *Node {
	copies++
	fresh := *n
	return &fresh
}

func isRed(n *Node) bool { return n != nil && n.red }

func put(n *Node, key int, value string) *Node {
	if n == nil {
		return &Node{key: key, value: value, red: true}
	}
	n = n.copy() // the one new idea: change a copy, never the original
	if key == n.key {
		n.value = value
		return n
	}
	side := 0
	if key > n.key {
		side = 1
	}
	n.kids[side] = put(n.kids[side], key, value)
	return repair(n, side)
}

func rotate(n *Node, side int) *Node {
	top := n.kids[1-side]
	n.kids[1-side], top.kids[side] = top.kids[side], n
	top.red, n.red = n.red, true
	return top
}

func repair(n *Node, side int) *Node {
	child := n.kids[side]
	inner, outer := child.kids[1-side], child.kids[side]
	if !child.red || !(isRed(inner) || isRed(outer)) {
		return n
	}
	if uncle := n.kids[1-side]; isRed(uncle) {
		n.kids[1-side] = uncle.copy() // it is not on our path, so not ours yet
		n.red, n.kids[0].red, n.kids[1].red = true, false, false
		return n
	}
	if isRed(inner) {
		n.kids[side] = rotate(child, side)
	}
	return rotate(n, 1-side)
}

func withChange(root *Node, key int, value string) *Node {
	root = put(root, key, value)
	root.red = false
	return root
}

func get(n *Node, key int) string {
	for n != nil {
		switch {
		case key == n.key:
			return n.value
		case key < n.key:
			n = n.kids[0]
		default:
			n = n.kids[1]
		}
	}
	return "nothing"
}

func main() {
	var root *Node
	for product := range 100_000 {
		root = withChange(root, product, "5.00")
	}
	versions := []*Node{root}

	for _, change := range []struct {
		product int
		price   string
	}{{7, "4.50"}, {99_999, "9.99"}, {7, "3.75"}} {
		copies = 0
		latest := versions[len(versions)-1]
		versions = append(versions, withChange(latest, change.product, change.price))
		fmt.Printf("version %d: %d nodes copied, 100,000 in the tree\n", len(versions)-1, copies)
	}

	fmt.Print("product 7:     ")
	for _, v := range versions {
		fmt.Print(" ", get(v, 7))
	}
	fmt.Print("\nproduct 99,999:")
	for _, v := range versions {
		fmt.Print(" ", get(v, 99_999))
	}
	fmt.Println()
}
```

</div>
</div>
{% endraw %}

```text
version 1: 13 nodes copied, 100,000 in the tree
version 2: 31 nodes copied, 100,000 in the tree
version 3: 13 nodes copied, 100,000 in the tree
product 7:      5.00 4.50 4.50 3.75
product 99,999: 5.00 5.00 9.99 9.99
```

For the first change, 13 nodes were copied, out of 100,000. Product 99,999 sits at the end of the long edge, so that one took 31.

This is called a **persistent** tree. The change to the program is a single thought: copy a node before you touch it. It happens on the way down in `insert`, and once more in `repair`, for the two children of a full group. In Rust, `Rc::make_mut` does that by itself, and copies only if someone else still holds the node.

It also gives you undo for free, and lets one thread read an old version in peace while another makes a new one. The maps of Haskell and Scala work this way, and so do databases that let long queries read while others write.

### Buy at the best price

*Sellers offer pieces at different prices, and sometimes withdraw an offer. A buyer wants 60 pieces, as cheaply as possible, and at most at 104 each.*

You always need the smallest price. That sounds like a [heap](/data-structures/trees/heaps/). But a seller who withdraws makes a price disappear from the **middle**, and a heap cannot find it. (At best it can skip dead entries later, as the [heap page](/data-structures/trees/heaps/) shows.) An ordered map can do both.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from bisect import bisect_left, insort


class Offers:
    """Pieces on sale at each price, cheapest first."""

    def __init__(self) -> None:
        self.prices: list[int] = []  # in order
        self.pieces: dict[int, int] = {}

    def add(self, price: int, pieces: int) -> None:
        if price not in self.pieces:
            insort(self.prices, price)
            self.pieces[price] = 0
        self.pieces[price] += pieces

    def take(self, price: int, pieces: int) -> None:
        self.pieces[price] -= pieces
        if self.pieces[price] == 0:  # an empty price must go
            del self.pieces[price]
            del self.prices[bisect_left(self.prices, price)]

    def buy(self, wanted: int, limit: int) -> list[str]:
        deals = []
        while wanted > 0 and self.prices and self.prices[0] <= limit:
            price = self.prices[0]
            now = min(wanted, self.pieces[price])
            self.take(price, now)
            wanted -= now
            deals.append(f"{now} at {price}")
        return deals


if __name__ == "__main__":
    offers = Offers()
    for price, pieces in [(103, 50), (101, 20), (105, 90), (102, 40), (101, 10)]:
        offers.add(price, pieces)
    offers.take(102, 40)  # that seller changed their mind
    print("buy 60, pay at most 104:", ", ".join(offers.buy(60, 104)))
    print("buy 60, pay at most 104:", ", ".join(offers.buy(60, 104)))
    print("cheapest now:", offers.prices[0])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;

/// Pieces on sale at each price, cheapest first.
#[derive(Default)]
struct Offers(BTreeMap<u32, u32>);

impl Offers {
    fn add(&mut self, price: u32, pieces: u32) {
        *self.0.entry(price).or_default() += pieces;
    }

    fn take(&mut self, price: u32, pieces: u32) {
        let left = self.0.get_mut(&price).expect("a price on offer");
        *left -= pieces;
        if *left == 0 {
            self.0.remove(&price); // an empty price must go
        }
    }

    fn buy(&mut self, mut wanted: u32, limit: u32) -> Vec<String> {
        let mut deals = Vec::new();
        while wanted > 0 {
            let Some((&price, &pieces)) = self.0.first_key_value() else {
                break;
            };
            if price > limit {
                break;
            }
            let now = wanted.min(pieces);
            self.take(price, now);
            wanted -= now;
            deals.push(format!("{now} at {price}"));
        }
        deals
    }
}

fn main() {
    let mut offers = Offers::default();
    for (price, pieces) in [(103, 50), (101, 20), (105, 90), (102, 40), (101, 10)] {
        offers.add(price, pieces);
    }
    offers.take(102, 40); // that seller changed their mind
    println!(
        "buy 60, pay at most 104: {}",
        offers.buy(60, 104).join(", ")
    );
    println!(
        "buy 60, pay at most 104: {}",
        offers.buy(60, 104).join(", ")
    );
    println!("cheapest now: {}", offers.0.first_key_value().unwrap().0);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
	"strings"
)

// Offers holds the pieces on sale at each price, cheapest first.
type Offers struct {
	prices []int // in order
	pieces map[int]int
}

func (o *Offers) add(price, pieces int) {
	if i, found := slices.BinarySearch(o.prices, price); !found {
		o.prices = slices.Insert(o.prices, i, price)
	}
	o.pieces[price] += pieces
}

func (o *Offers) take(price, pieces int) {
	o.pieces[price] -= pieces
	if o.pieces[price] == 0 { // an empty price must go
		delete(o.pieces, price)
		i, _ := slices.BinarySearch(o.prices, price)
		o.prices = slices.Delete(o.prices, i, i+1)
	}
}

func (o *Offers) buy(wanted, limit int) (deals []string) {
	for wanted > 0 && len(o.prices) > 0 && o.prices[0] <= limit {
		price := o.prices[0]
		now := min(wanted, o.pieces[price])
		o.take(price, now)
		wanted -= now
		deals = append(deals, fmt.Sprintf("%d at %d", now, price))
	}
	return deals
}

func main() {
	offers := &Offers{pieces: map[int]int{}}
	for _, o := range [][2]int{{103, 50}, {101, 20}, {105, 90}, {102, 40}, {101, 10}} {
		offers.add(o[0], o[1])
	}
	offers.take(102, 40) // that seller changed their mind
	fmt.Println("buy 60, pay at most 104:", strings.Join(offers.buy(60, 104), ", "))
	fmt.Println("buy 60, pay at most 104:", strings.Join(offers.buy(60, 104), ", "))
	fmt.Println("cheapest now:", offers.prices[0])
}
```

</div>
</div>
{% endraw %}

```text
buy 60, pay at most 104: 30 at 101, 30 at 103
buy 60, pay at most 104: 20 at 103
cheapest now: 105
```

This is written with the library, as you would do it. In Python and Go, a sorted array of prices plays the part of the tree. An exchange has at most a few thousand different prices at once, and for that it is perfectly good.

## Where it is used

- **C++ and Java** ordered maps.
- **Java's `HashMap`.** If too many keys land in one slot, that slot turns into a red-black tree. An attack with colliding keys then costs `O(log n)` in place of `O(n)`.
- **The Linux scheduler** keeps the tasks that are ready to run in one, ordered by time.
- **`epoll`**, with which servers on Linux wait for thousands of connections, keeps those connections in one.
- **VS Code** keeps the pieces of an open text in one.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- You need a map in order, with insertions and deletions all the time. Take the one from your library.
- The nodes are part of your own objects and must not move in memory, as in a kernel.
- You need old versions to stay readable.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- You only look up exact keys. Use a hash table.
- The data is on disk, or very large. Use a B-tree.
- You want to write a balanced tree yourself, with extra facts in it. An AVL tree is less work.

</div>
</div>

## Drawbacks

- **Hard to get right.** Deletion above all. Mistakes make it slow and not wrong, so tests rarely see them.
- **Scattered in memory.** Each step may wait for memory. A B-tree waits a third as often, or less.
- **Taller in the worst case** than an AVL tree: 33 against 23 steps for 100,000 keys.
- **Hard to share between threads,** since a rotation changes nodes that others may be reading.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Large ordered data in memory | [B-tree](/data-structures/storage/b-tree/) | The same idea with groups that fit the cache. |
| Balanced tree, written by hand | [AVL tree](/data-structures/trees/avl-tree/) | One rule and one repair for everything. |
| Many threads | [Skip list](/data-structures/lists/skip-lists/) | No rotations. |
| Order does not matter | [Hash table](/data-structures/hashing/hash-table/) | `O(1)`. |
| Few changes | Sorted array and [binary search](/algorithms/searching/binary-search/) | Small, simple and fast. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "sorted at any time" | An order that lives with the changes. |
| "from here on", "up to there" | Begin in the middle, and go on in order. |
| "it must never take long, not even once" | A firm limit for each single step. |

**Change one sentence.** "Which timer fires next?" You only ever need the first one, so a [heap](/data-structures/trees/heaps/) is enough. "Which timers fire between 5 and 6 o'clock?" That is a piece of the order, and needs a tree.

**The question that decides.** Do I have to *write* one? Hardly ever. You will recognise it in the documentation of your library, where it is called an ordered map or a sorted set.

## Check yourself

<details class="check">
<summary>A black node has two red children. A new key lands under one of them. What happens, and what does it mean for the group?</summary>
<p>Both children become black and their parent becomes red. The group was full. It is split, and its middle key moves up into the group above.</p>
</details>

<details class="check">
<summary>Why is a new node never black?</summary>
<p>That way down would have one black more than all the others. In terms of groups: a leaf would appear on a new level of its own.</p>
</details>

<details class="check">
<summary>Can a black node have exactly one child, and that child be black?</summary>
<p>No. On the side with the child there is at least one more black than on the empty side.</p>
</details>

<details class="check">
<summary>All ways down in a tree pass 4 blacks. How few keys can it have? How many at most?</summary>
<p>At least 15: only blacks, a full tree with 4 levels. At most 255: each group has three keys and four ways on, so 4 × 4 × 4 × 4 − 1.</p>
</details>

<details class="check">
<summary>In a deletion, the sibling is red. Why can you not simply borrow from it?</summary>
<p>It is in the same group as the parent, one level above the missing group. The real neighbour, on our level, is one of its children. A rotation brings it next to us.</p>
</details>

## Practice

The expected results are in brackets.

1. **Draw the groups.** Insert 50, 40, 30, 20, 10 by hand, as groups first and in colours afterwards. Check with the visual. (40 is on top, below it are the group 10 20 30 and the group 50. Red: 10 and 30)
2. **Valid or not?** Given a tree with colours, check all the rules in one walk. (Try it with four broken trees: a red root, two reds in a row, a black node too many on one side, and a key on the wrong side.)
3. **A map.** Add a value to each key. Which functions need to change? (Put 1 to 20 with their squares, put 7 again with another value, and remove 8. Then 7 has the new value, 8 is gone, and all the others still have their squares.)
4. **Paint an AVL tree.** Every AVL tree can be coloured so that it is a red-black tree. Write the function. (Test it with the thinnest AVL trees of the heights 1 to 12, and with `check`.)
5. **From a sorted array.** Build a valid red-black tree in `O(n)`, without rotations. (With 7 keys, all are black. With 10 keys, three are red.)
6. **Undo and redo.** With the persistent tree, build a list of prices with *undo* and *redo*. (Product 1 costs 5, then 6, then 7. Undo twice: 5. Redo: 6. Now set 9. It costs 9, and a redo changes nothing.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> 40 becomes the root. At 20, the group is split.</p>
<p><strong>2.</strong> Return the count of blacks, or −1 as soon as something is wrong. Do not forget the first rule. The checker on this page never asks whether the root is black.</p>
<p><strong>3.</strong> Only <code>insert</code>, for a key that is there already, and the replacement in <code>delete</code>, which must bring its value along.</p>
<p><strong>4.</strong> Go from the bottom to the top. With leaves of height 1, paint a node red if its height is odd and its parent's height is even. Then show that both sides of every node have the same number of blacks.</p>
<p><strong>5.</strong> Always take the middle as the root. All levels are full except perhaps the lowest. Paint that one red.</p>
<p><strong>6.</strong> Keep a list of roots and a position in it. Undo moves the position back. A new change cuts off everything after it.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def node(key: int, red: bool, left=None, right=None) -> Node:
    out = Node(key)
    out.red, out.kids = red, [left, right]
    return out


# 2. -1 means: wrong
def blacks(n: Node | None, low: float, high: float) -> int:
    if n is None:
        return 0
    left, right = blacks(n.kids[0], low, n.key), blacks(n.kids[1], n.key, high)
    two_reds = n.red and (is_red(n.kids[0]) or is_red(n.kids[1]))
    if left == -1 or left != right or two_reds or not low < n.key < high:
        return -1
    return left + (not n.red)


def is_valid(root: Node | None) -> bool:
    return not is_red(root) and blacks(root, -math.inf, math.inf) != -1


class Entry(Node):  # 3. in your own file, just add "value" to the slots
    __slots__ = ("value",)


def put(root: Entry | None, key: int, value: int) -> Entry:
    def insert(n: Entry | None) -> Entry:
        if n is None:
            n = Entry(key)
        if n.key == key:
            n.value = value  # new or not: this is the value now
            return n
        side = int(key > n.key)
        n.kids[side] = insert(n.kids[side])
        return repair(n, side)

    root = insert(root)
    root.red = False
    return root


def find(n: Entry | None, key: int) -> Entry | None:
    while n is not None and n.key != key:
        n = n.kids[key > n.key]
    return n


def remove_entry(root: Entry | None, key: int) -> Entry | None:
    gone = find(root, key)
    # the next key will move up here
    if gone is not None and None not in gone.kids:
        next_up = gone.kids[1]
        while next_up.kids[0] is not None:
            next_up = next_up.kids[0]
        gone.value = next_up.value  # so its value has to come along
    return remove(root, key)


# as on the AVL page
def thinnest(h: int, first: int = 1) -> tuple[Node | None, int]:
    if h <= 0:
        return None, first
    left, key = thinnest(h - 1, first)
    right, after = thinnest(h - 2, key + 1)
    return node(key, False, left, right), after


def paint(n: Node | None) -> int:  # 4. returns the height
    if n is None:
        return 0
    heights = [paint(kid) for kid in n.kids]
    mine = 1 + max(heights)
    for kid, h in zip(n.kids, heights):
        if kid is not None:
            kid.red = h % 2 == 1 and mine % 2 == 0
    return mine  # the root stays black, because nobody above paints it


def from_sorted(keys: list[int], level: int | None = None) -> Node | None:  # 5.
    if not keys:
        return None
    if level is None:  # how many levels are completely full?
        level = (len(keys) + 1).bit_length() - 1
    middle = len(keys) // 2
    return node(
        keys[middle],
        level == 0,  # below the last full level
        from_sorted(keys[:middle], level - 1),
        from_sorted(keys[middle + 1 :], level - 1),
    )


def reds(n: Node | None) -> list[int]:
    if n is None:
        return []
    return reds(n.kids[0]) + ([n.key] if n.red else []) + reds(n.kids[1])


if __name__ == "__main__":
    root = None
    for key in (50, 40, 30, 20, 10):
        root = add(root, key)
    print(show(root), " red:", reds(root), is_valid(root))
    broken = [
        node(1, True),
        node(3, False, node(2, True, node(1, True))),
        node(2, False, node(1, False)),
        node(2, False, node(3, True)),
    ]
    print([is_valid(tree) for tree in broken])

    squares = None
    for i in range(1, 21):
        squares = put(squares, i, i * i)
    squares = remove_entry(put(squares, 7, 0), 8)
    wrong = [
        i for i in range(1, 21)
        if (entry := find(squares, i)) is None or entry.value != i * i
    ]
    print("not a square:", wrong, find(squares, 7).value, is_valid(squares))

    for h in range(1, 13):
        root, _ = thinnest(h)
        paint(root)
        assert is_valid(root)
    print("painted trees are fine")
    print([reds(from_sorted(list(range(1, n + 1)))) for n in (7, 10)])
    print(all(is_valid(from_sorted(list(range(n)))) for n in range(300)))
```

This goes below the program from [Keep every old version](#keep-every-old-version), in place of its last part.

```python
# Goes below the program from "Keep every old version".
class PriceList:  # 6. a list of roots, and a finger
    def __init__(self) -> None:
        self.roots: list[Node | None] = [None]
        self.now = 0

    def set(self, product: int, price: str) -> None:
        root = with_change(self.roots[self.now], product, price)
        # no way forward any more
        self.roots = self.roots[: self.now + 1] + [root]
        self.now += 1

    def undo(self) -> None:
        self.now = max(self.now - 1, 0)

    def redo(self) -> None:
        self.now = min(self.now + 1, len(self.roots) - 1)

    def price(self, product: int) -> str:
        return get(self.roots[self.now], product)


if __name__ == "__main__":
    prices = PriceList()
    for price in "567":
        prices.set(1, price)
    prices.undo()
    prices.undo()
    print(prices.price(1), end=" ")
    prices.redo()
    print(prices.price(1), end=" ")
    prices.set(1, "9")
    prices.redo()
    print(prices.price(1))
```

Why does exercise 4 work? In an AVL tree, the height drops by 1 or by 2 with each step down. Take the heights in pairs: 2 and 1, 4 and 3, 6 and 5. No way down can jump over a whole pair. If it comes past both, the even one is black and the odd one is red. If it comes past only one of them, that one is black. So there is **exactly one black node for each pair**, on every way down. And two reds never follow each other, because a red node has an odd height, and its parent an even one.

</details>
