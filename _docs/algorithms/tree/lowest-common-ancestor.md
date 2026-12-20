---
title: Lowest Common Ancestor
description: The deepest node that two nodes of a tree both sit under. Three ways to find it, from a single walk down a search tree to binary lifting, which answers thousands of queries in O(log n) each.
level: Intermediate
time: 18 min
prereqs:
  - /algorithms/tree/traversals/
  - /data-structures/trees/binary-search-tree/
next:
  - /algorithms/graph/traversals-bfs-dfs/
  - /data-structures/trees/segment-tree/
---

## The problem

Two nodes in a tree each have a path up to the root. Somewhere those paths merge, and from there up they're the same path. The node where they first meet is the **lowest common ancestor** (LCA): the deepest node that has both of them in its subtree.

That meeting point answers a surprising number of practical questions:

- Two employees in an org chart: who is the most junior manager they both report to?
- Two commits in version control: what's the most recent commit both branches contain? That's where a merge starts from.
- Two classes in a type hierarchy: what's the most specific type they both are?
- Two nodes in a tree with lengths on its edges: how far apart are they? Distance from each to the LCA, added together.

A node counts as its own ancestor, so if one node is above the other, the upper one is the answer.

## Building the idea

### Step 1: The obvious way

Walk from the first node up to the root, writing down every node on the way. Then walk from the second node upward until you hit a node on that list. That works, but it needs parent pointers, extra memory for the list, and up to the tree's height in steps. The other methods improve on it in different directions.

### Step 2: In a search tree, the values point the way

In a [binary search tree][bst] smaller values are always on the left. Start at the root with two values `p` and `q`:

<div class="steps" markdown="1">

1. If both are smaller than the current node, both nodes are in the left subtree. Go left.
2. If both are larger, both are in the right subtree. Go right.
3. Otherwise they're on different sides (or one of them *is* this node). The paths split here: this is the LCA.

</div>

One walk down one path: `O(h)` time and no extra memory. This only works because the values tell you where each node lives.

### Step 3: In any binary tree, ask the children

Without search-tree order, you can't tell which side a node is on without looking. So look: ask each subtree "did you find `p` or `q`?". Each call returns one of three things:

- the node it found (`p` or `q`), if it found exactly one of them below it,
- the LCA, if it already found both,
- nothing.

A node that hears back from *both* sides is the split point. If only one side reports something, it passes that up unchanged. This is a post-order [traversal][traversals]: each node decides after its children have answered. It visits up to every node, so it's `O(n)`.

### Step 4: With parent pointers and depths, climb

If every node knows its parent and its depth, you don't need to search at all. Lift the deeper node until both are at the same depth, then step both up together, one level at a time, until they land on the same node. That's `O(h)` steps per query.

### Step 5: Climb in powers of two (binary lifting)

`O(h)` per query is slow when the tree is a long chain and there are many queries. **Binary lifting** precomputes, for every node, its 1st, 2nd, 4th, 8th, ... ancestor. Each table row is built from the previous one: the 4th ancestor is the 2nd ancestor of the 2nd ancestor.

With those jumps:

- To lift a node by any distance `d`, write `d` in binary and take one jump per 1 bit. Lifting by 13 = 8 + 4 + 1 is three jumps.
- To find where two same-depth nodes meet, try the biggest jump first. If it lands them on *different* nodes, the meeting point is still above, so take the jump. If it lands them on the same node, it might overshoot, so don't. After trying every jump size, they sit just below the LCA, which is one parent up.

Setup costs `O(n log n)` time and memory. After that, every query is `O(log n)`: 20 jumps for a million nodes.

### Step 6: Know the other fast method exists

A different route reaches `O(1)` per query: write down the nodes in the order a depth-first walk passes them (an *Euler tour*), and the LCA of two nodes is the shallowest node between their first appearances. That turns LCA into a [range-minimum query][segment-tree], which a sparse table answers in constant time. It's faster per query but more machinery; binary lifting is what most people reach for.

## Try it yourself

{% include viz.html type="lca" %}

The tree is a binary search tree, so all three methods work on it. Worth trying:

1. **Binary search tree** with 7 and 17. One step left, then the paths split at 10.
2. Switch to **Any binary tree** with the same pair. It explores the whole right side of the tree too, because it can't know the answer isn't there.
3. **Parent pointers** with 3 and 15. 3 is one level deeper, so it climbs once before the two step up together.
4. Try 10 and 3, where one node is an ancestor of the other. Every method returns 10.

## Cost

`n` nodes, height `h`, and `Q` queries.

| Method | Setup | Per query | Extra memory | Needs |
| --- | --- | --- | --- | --- |
| BST split | none | `O(h)` | `O(1)` | Search-tree ordering |
| Recursive search | none | `O(n)` | `O(h)` stack | Nothing |
| Climb with parent pointers | `O(n)` for depths | `O(h)` | `O(n)` | Parent pointers |
| Binary lifting | `O(n log n)` | `O(log n)` | `O(n log n)` | A one-time pass over the tree |
| Euler tour + sparse table | `O(n log n)` | `O(1)` | `O(n log n)` | A one-time pass over the tree |

For a single query, the recursive search is simplest. For many queries on a tree that doesn't change, binary lifting is the usual choice.

## Implementation

All three runnable methods on the tree from the visual, checked against each other. `from_level_order` builds a tree from a list where `None` means "no node here".

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Node:
    def __init__(self, val):
        self.val, self.left, self.right = val, None, None


def from_level_order(values):
    nodes = [Node(v) if v is not None else None for v in values]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left, node.right = next(kids, None), next(kids, None)
    return nodes[0]


def lca_bst(root, p, q):
    node = root
    while node:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node.val  # p and q split here
    return None


def lca(node, p, q):
    """Works on any binary tree. Returns the LCA node, or the one found."""
    if node is None or node.val in (p, q):
        return node
    left = lca(node.left, p, q)
    right = lca(node.right, p, q)
    if left and right:
        return node      # one on each side
    return left or right


class LiftingLCA:
    """O(n log n) setup, then O(log n) per query."""

    def __init__(self, root):
        self.depth = {root.val: 0}
        parent = {root.val: root.val}       # the root is its own parent
        order = [root]
        for node in order:                  # breadth-first: parents first
            for child in (node.left, node.right):
                if child:
                    parent[child.val] = node.val
                    self.depth[child.val] = self.depth[node.val] + 1
                    order.append(child)
        self.levels = max(1, len(order).bit_length())
        self.up = [parent]                  # up[k][v]: 2**k-th ancestor of v
        for _ in range(1, self.levels):
            prev = self.up[-1]
            self.up.append({v: prev[prev[v]] for v in prev})

    def query(self, a, b):
        if self.depth[a] < self.depth[b]:
            a, b = b, a
        diff = self.depth[a] - self.depth[b]
        for k in range(self.levels):        # lift a by diff, bit by bit
            if diff >> k & 1:
                a = self.up[k][a]
        if a == b:
            return a
        for k in reversed(range(self.levels)):
            if self.up[k][a] != self.up[k][b]:  # jump while still apart
                a, b = self.up[k][a], self.up[k][b]
        return self.up[0][a]


def main():
    root = from_level_order([20, 10, 30, 5, 15, 25, 35, 3, 7, 12, 17,
                             None, None, 33, 40])
    lifting = LiftingLCA(root)
    for p, q in [(7, 17), (3, 7), (12, 40), (10, 3), (33, 40)]:
        print(f"lca({p}, {q}): bst={lca_bst(root, p, q)} "
              f"general={lca(root, p, q).val} lifting={lifting.query(p, q)}")


if __name__ == "__main__":
    main()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

/// Nodes in vectors, linked by index. Node 0 is the root.
struct Tree {
    val: Vec<i32>,
    left: Vec<Option<usize>>,
    right: Vec<Option<usize>>,
}

fn from_level_order(values: &[Option<i32>]) -> Tree {
    let mut t = Tree { val: vec![], left: vec![], right: vec![] };
    let ids: Vec<Option<usize>> = values
        .iter()
        .map(|v| {
            v.map(|x| {
                t.val.push(x);
                t.left.push(None);
                t.right.push(None);
                t.val.len() - 1
            })
        })
        .collect();
    let mut kids = ids.iter().skip(1);
    for &id in ids.iter().flatten() {
        t.left[id] = kids.next().copied().flatten();
        t.right[id] = kids.next().copied().flatten();
    }
    t
}

fn lca_bst(t: &Tree, p: i32, q: i32) -> Option<i32> {
    let mut node = Some(0);
    while let Some(i) = node {
        let v = t.val[i];
        if p < v && q < v {
            node = t.left[i];
        } else if p > v && q > v {
            node = t.right[i];
        } else {
            return Some(v); // p and q split here
        }
    }
    None
}

/// Works on any binary tree.
fn lca(t: &Tree, node: Option<usize>, p: i32, q: i32) -> Option<usize> {
    let i = node?;
    if t.val[i] == p || t.val[i] == q {
        return Some(i);
    }
    let left = lca(t, t.left[i], p, q);
    let right = lca(t, t.right[i], p, q);
    match (left, right) {
        (Some(_), Some(_)) => Some(i), // one on each side
        (l, r) => l.or(r),
    }
}

/// O(n log n) setup, then O(log n) per query.
struct Lifting {
    depth: Vec<usize>,
    up: Vec<Vec<usize>>, // up[k][v]: 2^k-th ancestor of v
}

impl Lifting {
    fn new(t: &Tree) -> Self {
        let n = t.val.len();
        let (mut depth, mut parent) = (vec![0; n], vec![0; n]); // root is its own parent
        let mut order = vec![0];
        let mut i = 0;
        while i < order.len() {
            let v = order[i];
            for c in [t.left[v], t.right[v]].into_iter().flatten() {
                parent[c] = v;
                depth[c] = depth[v] + 1;
                order.push(c);
            }
            i += 1;
        }
        let levels = (usize::BITS - n.leading_zeros()).max(1) as usize;
        let mut up = vec![parent];
        for k in 1..levels {
            let row: Vec<usize> = (0..n).map(|v| up[k - 1][up[k - 1][v]]).collect();
            up.push(row);
        }
        Lifting { depth, up }
    }

    fn query(&self, mut a: usize, mut b: usize) -> usize {
        if self.depth[a] < self.depth[b] {
            std::mem::swap(&mut a, &mut b);
        }
        let diff = self.depth[a] - self.depth[b];
        for k in 0..self.up.len() {
            if diff >> k & 1 == 1 {
                a = self.up[k][a];
            }
        }
        if a == b {
            return a;
        }
        for k in (0..self.up.len()).rev() {
            if self.up[k][a] != self.up[k][b] {
                a = self.up[k][a]; // jump while still apart
                b = self.up[k][b];
            }
        }
        self.up[0][a]
    }
}

fn main() {
    let t = from_level_order(&[
        Some(20), Some(10), Some(30), Some(5), Some(15), Some(25), Some(35),
        Some(3), Some(7), Some(12), Some(17), None, None, Some(33), Some(40),
    ]);
    let index: HashMap<i32, usize> = t.val.iter().enumerate().map(|(i, &v)| (v, i)).collect();
    let lifting = Lifting::new(&t);
    for (p, q) in [(7, 17), (3, 7), (12, 40), (10, 3), (33, 40)] {
        let general = t.val[lca(&t, Some(0), p, q).unwrap()];
        let lifted = t.val[lifting.query(index[&p], index[&q])];
        println!("lca({p}, {q}): bst={} general={general} lifting={lifted}", lca_bst(&t, p, q).unwrap());
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math/bits"
)

type Node struct {
	Val         int
	Left, Right *Node
}

// FromLevelOrder builds a tree from a level-order list; nil means no node.
func FromLevelOrder(values []*int) *Node {
	nodes := make([]*Node, len(values))
	for i, v := range values {
		if v != nil {
			nodes[i] = &Node{Val: *v}
		}
	}
	next := 1
	take := func() *Node {
		if next >= len(nodes) {
			return nil
		}
		next++
		return nodes[next-1]
	}
	for _, n := range nodes {
		if n != nil {
			n.Left, n.Right = take(), take()
		}
	}
	return nodes[0]
}

func LcaBST(root *Node, p, q int) int {
	for node := root; node != nil; {
		switch {
		case p < node.Val && q < node.Val:
			node = node.Left
		case p > node.Val && q > node.Val:
			node = node.Right
		default:
			return node.Val // p and q split here
		}
	}
	return -1
}

// Lca works on any binary tree.
func Lca(node *Node, p, q int) *Node {
	if node == nil || node.Val == p || node.Val == q {
		return node
	}
	left, right := Lca(node.Left, p, q), Lca(node.Right, p, q)
	if left != nil && right != nil {
		return node // one on each side
	}
	if left != nil {
		return left
	}
	return right
}

// Lifting answers LCA queries in O(log n) after O(n log n) setup.
type Lifting struct {
	depth map[int]int
	up    []map[int]int // up[k][v]: 2^k-th ancestor of v
}

func NewLifting(root *Node) *Lifting {
	l := &Lifting{depth: map[int]int{root.Val: 0}}
	parent := map[int]int{root.Val: root.Val} // the root is its own parent
	order := []*Node{root}
	for i := 0; i < len(order); i++ {
		for _, c := range []*Node{order[i].Left, order[i].Right} {
			if c != nil {
				parent[c.Val] = order[i].Val
				l.depth[c.Val] = l.depth[order[i].Val] + 1
				order = append(order, c)
			}
		}
	}
	levels := max(1, bits.Len(uint(len(order))))
	l.up = []map[int]int{parent}
	for k := 1; k < levels; k++ {
		row := map[int]int{}
		for v := range parent {
			row[v] = l.up[k-1][l.up[k-1][v]]
		}
		l.up = append(l.up, row)
	}
	return l
}

func (l *Lifting) Query(a, b int) int {
	if l.depth[a] < l.depth[b] {
		a, b = b, a
	}
	diff := l.depth[a] - l.depth[b]
	for k := range l.up {
		if diff>>k&1 == 1 {
			a = l.up[k][a]
		}
	}
	if a == b {
		return a
	}
	for k := len(l.up) - 1; k >= 0; k-- {
		if l.up[k][a] != l.up[k][b] { // jump while still apart
			a, b = l.up[k][a], l.up[k][b]
		}
	}
	return l.up[0][a]
}

func main() {
	v := func(x int) *int { return &x }
	root := FromLevelOrder([]*int{v(20), v(10), v(30), v(5), v(15), v(25), v(35),
		v(3), v(7), v(12), v(17), nil, nil, v(33), v(40)})
	lifting := NewLifting(root)
	for _, pq := range [][2]int{
		{7, 17}, {3, 7}, {12, 40}, {10, 3}, {33, 40},
	} {
		p, q := pq[0], pq[1]
		fmt.Printf("lca(%d, %d): bst=%d general=%d lifting=%d\n",
			p, q, LcaBST(root, p, q), Lca(root, p, q).Val, lifting.Query(p, q))
	}
}
```

</div>
</div>

All three print:

```text
lca(7, 17): bst=10 general=10 lifting=10
lca(3, 7): bst=5 general=5 lifting=5
lca(12, 40): bst=20 general=20 lifting=20
lca(10, 3): bst=10 general=10 lifting=10
lca(33, 40): bst=35 general=35 lifting=35
```

### Mistakes that bite

- **Using the BST shortcut on a tree that isn't a BST.** It returns *a* node confidently, just not the right one. Only use it when the ordering is guaranteed.
- **Assuming both nodes exist.** The recursive search returns whichever node it found if the other one is missing, which looks like a valid answer. If the input might be absent, check that both nodes are in the tree first.
- **Letting the root's parent be "nothing" in binary lifting.** The jump table then has holes. Making the root its own parent means every jump that would go past the top just stays at the root.
- **Too few lifting levels.** The table needs `⌈log₂ n⌉` rows (or a few more). With too few, a large depth difference can't be lifted in full and the answer is wrong for deep nodes only, which is hard to spot in small tests.
- **Recursing on deep trees.** The recursive search shares the stack-depth problem of every recursive [traversal][traversals].

## Where it is used

- **Version control.** `git merge-base` finds the best common ancestor of two commits, which is where a three-way merge starts. Commit history is a graph rather than a tree (merges have two parents), so Git uses a generalization of the same idea, walking ancestors in date or generation order.
- **Type systems.** When a language needs the common type of two values, for example the two branches of a conditional, it looks for the most specific shared supertype: an LCA in the class hierarchy.
- **Distances in trees.** With depths and an LCA, the distance between any two nodes is `depth(a) + depth(b) − 2 · depth(lca)`. Network routing over tree topologies and phylogenetics, where biologists ask how recently two species shared an ancestor, both rely on this.
- **Document trees.** Browsers find the common ancestor of the start and end of a text selection to decide which element a range covers (the DOM `Range.commonAncestorContainer` property).
- **Competitive programming and graph algorithms.** Binary lifting LCA is a building block for path queries on trees: path sums, path maximums and "k-th node on the path from a to b".

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- **BST split** whenever the tree is a search tree. It's the simplest and fastest.
- **Recursive search** for one or a few queries on an arbitrary tree.
- **Binary lifting** for many queries on a tree that doesn't change, or when you also need "k-th ancestor" queries.
- **Climbing parent pointers** when nodes already store their parent and depth and trees are shallow.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- The structure isn't a tree: nodes with several parents (a DAG, like Git history) can have more than one lowest common ancestor.
- The tree changes constantly. The lifting table would have to be rebuilt; dynamic tree structures such as link-cut trees handle that case.
- You only need to know *whether* one node is an ancestor of another. Entry and exit times from a single DFS answer that in `O(1)` with less memory.

</div>
</div>

## Drawbacks

- **Precomputation memory.** Binary lifting stores `n · log n` entries. For 10 million nodes that's about 240 million numbers.
- **Static trees only.** Every fast method assumes the tree is fixed after setup.
- **The general recursive version is `O(n)` per query.** It's fine once, but slow inside a loop.
- **Trees only.** In a DAG there may be several incomparable "lowest" common ancestors, and the methods here pick one arbitrarily or fail.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Constant-time queries after setup | Euler tour + sparse table range minimum | `O(1)` per query, same `O(n log n)` setup. |
| LCA for many queries known in advance | Tarjan's offline LCA, which uses [union-find][union-find] | Answers all queries in one DFS, nearly linear time. |
| "Is a an ancestor of b?" | DFS entry and exit times | `a` is an ancestor if it's entered before and left after `b`. |
| Common ancestors in a DAG | A [BFS][bfs-dfs] from each node over parent links, intersected | Handles multiple parents; may find several answers. |

## Check yourself

<details class="check">
<summary>In the tree above, what is the LCA of 25 and 40, and how does the BST method find it?</summary>
<p>30. Both are larger than 20, so go right to 30. 25 is smaller than 30 and 40 is larger, so they split there.</p>
</details>

<details class="check">
<summary>Why does the recursive search return immediately when it reaches <code>p</code>, without looking below it?</summary>
<p>If <code>q</code> is below <code>p</code>, then <code>p</code> is the LCA, and returning it is correct. If <code>q</code> is elsewhere, the split happens higher up, and all that matters is that this subtree contains <code>p</code>.</p>
</details>

<details class="check">
<summary>Node a is at depth 13 and node b at depth 0. Which jumps does binary lifting use to bring a up to b's depth?</summary>
<p>13 is 1101 in binary, so jumps of 8, 4 and 1: three table lookups instead of 13 steps.</p>
</details>

<details class="check">
<summary>How do you get the distance between two nodes from their LCA?</summary>
<p><code>depth(a) + depth(b) − 2 · depth(lca(a, b))</code>. Each node climbs to the meeting point, and the part above it is counted twice, so subtract it.</p>
</details>

[bst]: <{{ '/data-structures/trees/binary-search-tree/' | relative_url }}>
[traversals]: <{{ '/algorithms/tree/traversals/' | relative_url }}>
[segment-tree]: <{{ '/data-structures/trees/segment-tree/' | relative_url }}>
[union-find]: <{{ '/data-structures/misc/union-find/' | relative_url }}>
[bfs-dfs]: <{{ '/algorithms/graph/traversals-bfs-dfs/' | relative_url }}>
