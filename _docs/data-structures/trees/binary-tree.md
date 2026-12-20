---
title: Binary Tree
description: Nodes that each have at most two children. The shape behind search trees, heaps, syntax trees and decision trees, and the place where recursion starts to feel natural.
level: Beginner
time: 14 min
prereqs:
  - /data-structures/lists/linked-list/singly/
next:
  - /data-structures/trees/binary-search-tree/
  - /data-structures/trees/heaps/
  - /algorithms/tree/traversals/
---

## The problem

Lists are one-dimensional: every item has one thing after it. A lot of real information branches instead. A folder holds files and other folders. An arithmetic expression like `(3 + 4) × 5` is an operation whose inputs are themselves operations. A game of twenty questions splits into two possibilities at every answer.

To represent branching, a node needs to point to more than one next node. Allowing exactly two, a *left* and a *right*, turns out to be enough for a huge range of uses and keeps the code simple. That is a binary tree.

## Building the idea

### Step 1: The vocabulary

- The **root** is the single node at the top with no parent.
- Each node has up to two **children**. A node with no children is a **leaf**.
- The **depth** of a node is how many edges it is below the root. The **height** of the tree is the depth of its deepest leaf (some books count nodes instead of edges, so height is off by one between sources).
- Any node together with everything below it forms a **subtree**. This is the key idea: a tree is a root plus a left subtree plus a right subtree, and each subtree is a tree in its own right.

### Step 2: Recursion falls out of the definition

Because every subtree is itself a tree, most questions about a tree can be answered by asking the same question of the two subtrees and combining the answers:

- **Size** = 1 + size(left) + size(right), and the size of an empty tree is 0.
- **Height** = 1 + max(height(left), height(right)), and an empty tree has height 0 (counting nodes) or −1 (counting edges).
- **Contains x** = this node is x, or the left contains x, or the right contains x.

Once you see this pattern, tree code becomes short and readable.

### Step 3: Shape matters

The same seven values can form very different shapes:

- **Perfect**: every level completely full. A perfect tree with height `h` has `2^(h+1) − 1` nodes.
- **Complete**: every level full except possibly the last, which fills from the left. [Heaps]({{ '/data-structures/trees/heaps/' | relative_url }}) use this shape.
- **Balanced**: the two subtrees of every node differ in height by at most a small amount. Height stays around `log2(n)`.
- **Degenerate**: every node has one child. It is a linked list wearing a tree costume, and its height is `n − 1`.

Height decides cost. Walking from the root to a leaf takes `O(height)`, which is `O(log n)` for balanced trees and `O(n)` for degenerate ones. Most of the clever trees on this site exist to stop the degenerate case from happening.

### Step 4: Two ways to store one

- **Linked nodes**: each node holds a value and two pointers. Flexible, works for any shape.
- **An array**: put the root at index 0 and the children of index `i` at `2i + 1` and `2i + 2`. No pointers at all, but gaps in the shape become wasted slots. This is perfect for complete trees and wasteful for sparse ones.

## Try it yourself

The input uses level order, the same format LeetCode and most textbooks use: read the tree row by row, writing `null` where a child is missing. Edit it and watch how the shape changes.

{% include viz.html type="tree-traversal" order="level" title="Binary tree explorer" %}

Worth trying:

1. Type `1, 2, 3, 4, 5, 6, 7` for a perfect tree.
2. Type `1, null, 2, null, 3, null, 4` for a degenerate one. It still has four nodes, but its height is four.
3. Switch the order to pre-order or post-order to see the recursive pattern from step 2 in action. The [traversals page]({{ '/algorithms/tree/traversals/' | relative_url }}) covers these in depth.

## Operations and their cost

A plain binary tree has no ordering rule, so finding a value means looking everywhere.

| Operation | Time | Notes |
| --- | --- | --- |
| Visit every node | `O(n)` | Any traversal. |
| Find a value | `O(n)` | No rule tells you which side to search. |
| Size, height, count leaves | `O(n)` | One recursive pass. |
| Insert as a child of a node you hold | `O(1)` | Set a pointer. |
| Recursion depth | `O(h)` | `h` is the height: `log n` if balanced, `n` if degenerate. |

## Implementation

Each version builds a tree from a level-order list (with gaps), then computes size, height and the leaves recursively.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque
from dataclasses import dataclass


@dataclass
class Node:
    value: int
    left: "Node | None" = None
    right: "Node | None" = None


def from_level_order(values):
    """Build a tree from [1, 2, 3, None, 4] style input."""
    if not values or values[0] is None:
        return None
    root = Node(values[0])
    queue, i = deque([root]), 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = Node(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root


def size(node):
    return 0 if node is None else 1 + size(node.left) + size(node.right)


def height(node):
    """Height in nodes: empty tree is 0, a single node is 1."""
    return 0 if node is None else 1 + max(height(node.left), height(node.right))


def leaves(node):
    if node is None:
        return []
    if node.left is None and node.right is None:
        return [node.value]
    return leaves(node.left) + leaves(node.right)


if __name__ == "__main__":
    root = from_level_order([8, 4, 12, 2, 6, 10, 14, 1, None, 5, 7])
    print(size(root), height(root), leaves(root))  # 10 4 [1, 5, 7, 10, 14]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

#[derive(Debug)]
struct Node {
    value: i32,
    left: Option<Box<Node>>,
    right: Option<Box<Node>>,
}

impl Node {
    fn new(value: i32) -> Self {
        Node { value, left: None, right: None }
    }
}

fn size(node: &Option<Box<Node>>) -> usize {
    match node {
        None => 0,
        Some(n) => 1 + size(&n.left) + size(&n.right),
    }
}

fn height(node: &Option<Box<Node>>) -> usize {
    match node {
        None => 0,
        Some(n) => 1 + height(&n.left).max(height(&n.right)),
    }
}

fn leaves(node: &Option<Box<Node>>, out: &mut Vec<i32>) {
    if let Some(n) = node {
        if n.left.is_none() && n.right.is_none() {
            out.push(n.value);
        }
        leaves(&n.left, out);
        leaves(&n.right, out);
    }
}

/// Build from level order. Building top-down with Box is awkward, so we
/// create all nodes first, then attach children from the bottom up.
fn from_level_order(values: &[Option<i32>]) -> Option<Box<Node>> {
    let mut slots: Vec<Option<Box<Node>>> = values.iter().map(|v| v.map(|x| Box::new(Node::new(x)))).collect();
    // Work out each present node's children indexes, as the queue would.
    let mut children = vec![(None, None); values.len()];
    let mut queue: VecDeque<usize> = VecDeque::new();
    if values.first().copied().flatten().is_some() {
        queue.push_back(0);
    }
    let mut i = 1;
    while let Some(p) = queue.pop_front() {
        for side in 0..2 {
            if i < values.len() {
                if values[i].is_some() {
                    if side == 0 { children[p].0 = Some(i) } else { children[p].1 = Some(i) }
                    queue.push_back(i);
                }
                i += 1;
            }
        }
    }
    for p in (0..values.len()).rev() {
        let (l, r) = children[p];
        let left = l.and_then(|c| slots[c].take());
        let right = r.and_then(|c| slots[c].take());
        if let Some(node) = slots[p].as_mut() {
            node.left = left;
            node.right = right;
        }
    }
    slots.into_iter().next().flatten()
}

fn main() {
    let input = [Some(8), Some(4), Some(12), Some(2), Some(6), Some(10), Some(14), Some(1), None, Some(5), Some(7)];
    let root = from_level_order(&input);
    let mut lv = Vec::new();
    leaves(&root, &mut lv);
    println!("{} {} {:?}", size(&root), height(&root), lv); // 10 4 [1, 5, 7, 10, 14]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Node struct {
	Value       int
	Left, Right *Node
}

// FromLevelOrder builds a tree; nil entries in values are gaps.
func FromLevelOrder(values []*int) *Node {
	if len(values) == 0 || values[0] == nil {
		return nil
	}
	root := &Node{Value: *values[0]}
	queue := []*Node{root}
	i := 1
	for len(queue) > 0 && i < len(values) {
		n := queue[0]
		queue = queue[1:]
		for _, slot := range []**Node{&n.Left, &n.Right} {
			if i < len(values) && values[i] != nil {
				*slot = &Node{Value: *values[i]}
				queue = append(queue, *slot)
			}
			i++
		}
	}
	return root
}

func Size(n *Node) int {
	if n == nil {
		return 0
	}
	return 1 + Size(n.Left) + Size(n.Right)
}

func Height(n *Node) int {
	if n == nil {
		return 0
	}
	return 1 + max(Height(n.Left), Height(n.Right))
}

func Leaves(n *Node) []int {
	if n == nil {
		return nil
	}
	if n.Left == nil && n.Right == nil {
		return []int{n.Value}
	}
	return append(Leaves(n.Left), Leaves(n.Right)...)
}

func main() {
	v := func(x int) *int { return &x }
	root := FromLevelOrder([]*int{v(8), v(4), v(12), v(2), v(6), v(10), v(14), v(1), nil, v(5), v(7)})
	fmt.Println(Size(root), Height(root), Leaves(root)) // 10 4 [1 5 7 10 14]
}
```

</div>
</div>

### Mistakes that bite

- **Forgetting the empty tree.** Every recursive function needs a base case for null. Most bugs are a missing or wrong base case.
- **Off-by-one height.** Decide whether you count nodes or edges, and say so in a comment. Interview problems and libraries disagree.
- **Stack overflow on deep trees.** Recursion depth equals tree height. A degenerate tree of 100,000 nodes will overflow most default stacks. Use an explicit stack or queue for untrusted input.
- **Sharing a subtree by accident.** Attaching the same node in two places turns the tree into a graph, and recursive functions will count it twice.

## Where it is used

- **Compilers and interpreters.** Parsers turn `a + b * c` into an expression tree; evaluation is a post-order walk. Python's `ast` module exposes exactly this.
- **Search trees and heaps.** [Binary search trees]({{ '/data-structures/trees/binary-search-tree/' | relative_url }}), [AVL]({{ '/data-structures/trees/avl-tree/' | relative_url }}) and [red-black trees]({{ '/data-structures/trees/red-black-tree/' | relative_url }}) add an ordering rule; [heaps]({{ '/data-structures/trees/heaps/' | relative_url }}) add a priority rule.
- **Compression.** Huffman coding builds a binary tree where each left or right step is a 0 or 1 bit.
- **Decision trees in machine learning.** Each internal node asks a yes-or-no question about a feature; random forests and gradient-boosted models (XGBoost, LightGBM) are collections of them.
- **Range and spatial queries.** [Segment trees]({{ '/data-structures/trees/segment-tree/' | relative_url }}) and [k-d trees]({{ '/data-structures/trees/k-d-tree/' | relative_url }}) are binary trees over ranges and regions.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- The data is naturally hierarchical with two-way splits: expressions, decisions, bisected ranges.
- You are building a more specialized tree and need the base structure.
- Recursive divide-and-conquer matches the problem.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- You need fast lookup by key. A plain binary tree has no order, so use a search tree or hash map.
- Nodes can have many children (file systems, DOM, org charts). Use a general tree with a child list.
- Items can have several parents. That's a graph, not a tree.

</div>
</div>

## Drawbacks

- **No built-in ordering**, so a plain binary tree on its own doesn't make anything fast. Its value comes from the rule you add on top.
- **Shape is fragile.** Without balancing, insertion order alone can produce a degenerate tree.
- **Pointer overhead and cache misses**, as with linked lists.
- **Recursion depth** can be a real limit in languages with small default stacks.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Lookup by key in sorted order | [Binary search tree][binary-search-tree] | Adds the left-smaller, right-larger rule. |
| Fast access to the minimum or maximum | [Heap][heaps] | Complete shape in an array, `O(1)` peek. |
| Nodes with any number of children | General tree (node with a list of children) | Matches folders, HTML, org charts. |
| Many-way branching on disk | B-tree | Wide nodes, shallow height, few disk reads. |
| Relationships with cycles or multiple parents | [Graph][graphs] | Trees can't express them. |

## Check yourself

<details class="check">
<summary>A binary tree has 15 nodes. What are its smallest and largest possible heights (counting nodes)?</summary>
<p>Smallest is 4, when it is perfect (1 + 2 + 4 + 8 = 15). Largest is 15, when every node has a single child.</p>
</details>

<details class="check">
<summary>Write the recursive rule for counting leaves.</summary>
<p>Empty tree: 0. A node with no children: 1. Otherwise: leaves(left) + leaves(right).</p>
</details>

<details class="check">
<summary>In array storage, what are the children of index 4, and its parent?</summary>
<p>Children at 9 and 10. Parent at (4 − 1) / 2 = 1, rounding down.</p>
</details>

[binary-search-tree]: <{{ '/data-structures/trees/binary-search-tree/' | relative_url }}>
[heaps]: <{{ '/data-structures/trees/heaps/' | relative_url }}>
[graphs]: <{{ '/data-structures/graphs/' | relative_url }}>
