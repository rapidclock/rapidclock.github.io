---
title: Union-Find (Disjoint Set Union)
description: Keeps track of which items belong together as connections arrive, answering "are these two in the same group?" in practically constant time with one array and two small tricks.
permalink: /data-structures/misc/union-find/
level: Intermediate
time: 16 min
prereqs:
  - /data-structures/graphs/
  - /data-structures/trees/binary-tree/
next:
  - /algorithms/graph/traversals-bfs-dfs/
  - /algorithms/graph/dijkstra/
---

## The problem

Connections arrive one at a time, and in between you keep asking whether two things are now linked:

- Cables are plugged in between computers. Can machine 0 reach machine 9 yet?
- Two customer accounts turn out to share an email address, so they're the same person. Which accounts belong to whom?
- Pixels of the same color touch. How many separate blobs are in the image?

You could store the connections as a [graph]({{ '/data-structures/graphs/' | relative_url }}) and run a search every time someone asks, but that's `O(V + E)` per question. Union-find answers it in what is, for any input you will ever see, a small constant number of steps, using a single array.

It supports two operations:

- **union(a, b)**: the groups containing `a` and `b` are now one group.
- **find(a)**: which group is `a` in? Two items are connected exactly when `find` gives the same answer for both.

## Building the idea

### Step 1: Name each group after one of its members

Every group picks one member to be its **root** (or representative). `find(a)` returns that root. Asking "are `a` and `b` connected?" becomes `find(a) == find(b)`.

The simplest way to store this is a label per item: `label[i]` is the root of `i`'s group. Find is a single lookup. Union is the problem: merging two groups means relabeling every member of one of them, which is `O(n)` per union.

### Step 2: Store a parent, not the root

Instead of each item pointing directly at its root, let it point at *some* other member of its group, its **parent**. A root is its own parent. Following parents upward always ends at the root.

```text
index:   0  1  2  3  4  5  6  7  8  9
parent:  1  3  3  3  4  6  6  8  8  8
```

Here `0 → 1 → 3` and `2 → 3`, so `{0, 1, 2, 3}` is one group with root 3. `4` is alone. `5 → 6`, so `{5, 6}`. `7 → 8` and `9 → 8`, so `{7, 8, 9}`.

Now union is cheap: find both roots and make one the parent of the other. One write. The items form a forest of trees, but the trees exist only as numbers in the array.

### Step 3: Spot the weakness

Find has to walk from an item up to its root, so its cost is the height of the tree. Call `union(0, 1)`, then `union(1, 2)`, then `union(2, 3)` and so on, always hanging the old root under the new item, and you build a chain. `find(0)` now walks through all `n` items, just like a linked list.

### Step 4: Hang the smaller tree under the larger (union by size)

Keep a size count at each root. When merging, always put the root of the smaller tree under the root of the larger one.

An item's depth only increases when its tree is hung under another tree at least as big, so every time an item gets one level deeper, the size of its group at least doubles. A group can only double `log₂ n` times, so no tree is ever taller than `log₂ n`. For a million items, that's at most 20 hops.

(Union by rank, which tracks an upper bound on height instead of size, gives the same guarantee. Either is fine.)

### Step 5: Flatten paths as you walk them (path compression)

Once `find(x)` has found the root, go back along the path and point every item on it directly at the root. The work is done anyway, and the next find from any of those items takes one hop.

### Step 6: Put both together

With both tricks, a sequence of `m` operations on `n` items takes `O(m · α(n))` time, as Robert Tarjan proved in 1975. `α` is the inverse Ackermann function, which grows so slowly that it stays at 4 or below for any `n` that could fit in the universe. In practice: constant time per operation, amortized.

## Try it yourself

{% include viz.html type="union-find" %}

The trees are drawn from the parent array underneath, which is all the structure actually stores. Worth trying:

1. **Find a** with `a` = 0. It climbs `0 → 1 → 3`, then path compression points 0 straight at 3.
2. **Union a, b** with 0 and 9. The four-item tree is bigger, so the root of the three-item tree goes under it.
3. **Worst case: chain 0 to 9** in both versions. The naive version builds a nine-hop chain; union by size builds a tree one hop tall.
4. After the naive chain, **Find a** with `a` = 0 walks all nine hops, every time.

## Operations and their cost

`n` is the number of items.

| Operation | Labels (Step 1) | Parents, naive | Union by size | Size + path compression |
| --- | --- | --- | --- | --- |
| find | `O(1)` | `O(n)` | `O(log n)` | `O(α(n))` amortized |
| union | `O(n)` | `O(n)` (two finds) | `O(log n)` | `O(α(n))` amortized |
| connected? | `O(1)` | `O(n)` | `O(log n)` | `O(α(n))` amortized |
| Memory | `n` | `n` | `2n` | `2n` |

"Amortized" means an occasional find can still take `O(log n)` steps, but it flattens what it walks, so a long sequence of operations averages out to the bound.

## Implementation

The `DisjointSet` class has both tricks. `main` uses it twice: to count groups of networked machines, and to build a minimum spanning tree with Kruskal's algorithm, which is the classic place union-find shows up. Kruskal sorts edges by weight and takes each edge unless its two ends are already connected, because that edge would close a cycle.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class DisjointSet:
    """Union-find with union by size and path compression."""

    def __init__(self, n):
        self.parent = list(range(n))  # parent[i] == i means i is a root
        self.size = [1] * n           # only meaningful at roots
        self.groups = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while x != root:  # path compression: point the path at the root
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        """Merge the groups of a and b. Returns False if already merged."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] > self.size[rb]:
            ra, rb = rb, ra
        self.parent[ra] = rb  # smaller tree goes under the larger
        self.size[rb] += self.size[ra]
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


def kruskal(n, edges):
    """Minimum spanning tree. edges are (weight, u, v)."""
    ds = DisjointSet(n)
    return [(u, v, w) for w, u, v in sorted(edges) if ds.union(u, v)]


def main():
    machines = DisjointSet(10)
    for a, b in [(0, 1), (2, 3), (1, 3), (5, 6), (7, 8), (8, 9)]:
        machines.union(a, b)
    print("groups:", machines.groups)
    print("0~3:", machines.connected(0, 3))
    print("0~9:", machines.connected(0, 9))

    roads = [(1, 0, 1), (4, 0, 2), (3, 1, 2), (2, 1, 3), (5, 2, 3), (7, 3, 4), (6, 2, 4)]
    tree = kruskal(5, roads)
    print("MST:", " ".join(f"({u}, {v}, w={w})" for u, v, w in tree))
    print("total weight:", sum(w for _, _, w in tree))


if __name__ == "__main__":
    main()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Union-find with union by size and path compression.
struct DisjointSet {
    parent: Vec<usize>, // parent[i] == i means i is a root
    size: Vec<usize>,   // only meaningful at roots
    groups: usize,
}

impl DisjointSet {
    fn new(n: usize) -> Self {
        DisjointSet { parent: (0..n).collect(), size: vec![1; n], groups: n }
    }

    fn find(&mut self, mut x: usize) -> usize {
        let mut root = x;
        while self.parent[root] != root {
            root = self.parent[root];
        }
        while x != root {
            // path compression: point the path at the root
            let next = self.parent[x];
            self.parent[x] = root;
            x = next;
        }
        root
    }

    /// Merge the groups of a and b. Returns false if already merged.
    fn union(&mut self, a: usize, b: usize) -> bool {
        let (mut ra, mut rb) = (self.find(a), self.find(b));
        if ra == rb {
            return false;
        }
        if self.size[ra] > self.size[rb] {
            std::mem::swap(&mut ra, &mut rb);
        }
        self.parent[ra] = rb; // smaller tree goes under the larger
        self.size[rb] += self.size[ra];
        self.groups -= 1;
        true
    }

    fn connected(&mut self, a: usize, b: usize) -> bool {
        self.find(a) == self.find(b)
    }
}

/// Minimum spanning tree. edges are (weight, u, v).
fn kruskal(n: usize, edges: &[(u32, usize, usize)]) -> Vec<(usize, usize, u32)> {
    let mut sorted = edges.to_vec();
    sorted.sort();
    let mut ds = DisjointSet::new(n);
    sorted.into_iter().filter(|&(_, u, v)| ds.union(u, v)).map(|(w, u, v)| (u, v, w)).collect()
}

fn main() {
    let mut machines = DisjointSet::new(10);
    for (a, b) in [(0, 1), (2, 3), (1, 3), (5, 6), (7, 8), (8, 9)] {
        machines.union(a, b);
    }
    println!("groups: {}", machines.groups);
    println!("0~3: {}", machines.connected(0, 3));
    println!("0~9: {}", machines.connected(0, 9));

    let roads = [(1, 0, 1), (4, 0, 2), (3, 1, 2), (2, 1, 3), (5, 2, 3), (7, 3, 4), (6, 2, 4)];
    let tree = kruskal(5, &roads);
    let parts: Vec<String> = tree.iter().map(|(u, v, w)| format!("({u}, {v}, w={w})")).collect();
    println!("MST: {}", parts.join(" "));
    println!("total weight: {}", tree.iter().map(|t| t.2).sum::<u32>());
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"sort"
	"strings"
)

// DisjointSet is union-find with union by size and path compression.
type DisjointSet struct {
	parent []int // parent[i] == i means i is a root
	size   []int // only meaningful at roots
	groups int
}

func NewDisjointSet(n int) *DisjointSet {
	ds := &DisjointSet{parent: make([]int, n), size: make([]int, n), groups: n}
	for i := range ds.parent {
		ds.parent[i] = i
		ds.size[i] = 1
	}
	return ds
}

func (ds *DisjointSet) Find(x int) int {
	root := x
	for ds.parent[root] != root {
		root = ds.parent[root]
	}
	for x != root { // path compression: point the path at the root
		ds.parent[x], x = root, ds.parent[x]
	}
	return root
}

// Union merges the groups of a and b. It returns false if already merged.
func (ds *DisjointSet) Union(a, b int) bool {
	ra, rb := ds.Find(a), ds.Find(b)
	if ra == rb {
		return false
	}
	if ds.size[ra] > ds.size[rb] {
		ra, rb = rb, ra
	}
	ds.parent[ra] = rb // smaller tree goes under the larger
	ds.size[rb] += ds.size[ra]
	ds.groups--
	return true
}

func (ds *DisjointSet) Connected(a, b int) bool {
	return ds.Find(a) == ds.Find(b)
}

type Edge struct{ W, U, V int }

// Kruskal returns a minimum spanning tree of n nodes.
func Kruskal(n int, edges []Edge) []Edge {
	sorted := append([]Edge(nil), edges...)
	sort.Slice(sorted, func(i, j int) bool { return sorted[i].W < sorted[j].W })
	ds := NewDisjointSet(n)
	var tree []Edge
	for _, e := range sorted {
		if ds.Union(e.U, e.V) {
			tree = append(tree, e)
		}
	}
	return tree
}

func main() {
	machines := NewDisjointSet(10)
	for _, c := range [][2]int{
		{0, 1}, {2, 3}, {1, 3}, {5, 6}, {7, 8}, {8, 9},
	} {
		machines.Union(c[0], c[1])
	}
	fmt.Println("groups:", machines.groups)
	fmt.Println("0~3:", machines.Connected(0, 3))
	fmt.Println("0~9:", machines.Connected(0, 9))

	roads := []Edge{
		{1, 0, 1}, {4, 0, 2}, {3, 1, 2}, {2, 1, 3}, {5, 2, 3}, {7, 3, 4}, {6, 2, 4},
	}
	tree := Kruskal(5, roads)
	var parts []string
	total := 0
	for _, e := range tree {
		parts = append(parts, fmt.Sprintf("(%d, %d, w=%d)", e.U, e.V, e.W))
		total += e.W
	}
	fmt.Println("MST:", strings.Join(parts, " "))
	fmt.Println("total weight:", total)
}
```

</div>
</div>

Output (Python prints `True`/`False`; Rust and Go print them in lowercase):

```text
groups: 4
0~3: True
0~9: False
MST: (0, 1, w=1) (1, 3, w=2) (1, 2, w=3) (2, 4, w=6)
total weight: 12
```

### Mistakes that bite

- **Linking the items instead of their roots.** `parent[a] = b` looks like a union, but it detaches `a` from its own group, and everything below `a` goes with it to the wrong place. Always link `find(a)` to `find(b)`.
- **Comparing parents instead of roots.** `parent[a] == parent[b]` is not the same as being connected. Compare `find(a)` and `find(b)`.
- **A recursive find without the tricks.** The textbook one-line recursive find is fine with union by size, but on a naive chain of a million items it overflows the stack. The iterative version above has no such risk.
- **Updating the size at the wrong node.** Size only means anything at a root. After `parent[ra] = rb`, add to `size[rb]`, not `size[ra]`.
- **Expecting to split a group.** Union-find can only merge. If connections can be removed, you need a different structure (see below).

## Where it is used

- **Kruskal's minimum spanning tree.** As in the code above, union-find decides in near-constant time whether an edge would close a cycle. The same idea generates random mazes: shuffle the walls and knock each one down only if the cells on either side aren't connected yet.
- **Connected-component labeling in images.** The classic two-pass algorithm gives each pixel a provisional label in the first pass, records "these two labels touch" with unions, then relabels each pixel with `find` in the second pass. OpenCV's `connectedComponents` is built on this approach.
- **Type inference.** Hindley–Milner type checkers, as used for languages like OCaml, Haskell and Rust, unify type variables as they discover that two of them must be the same type. Each unification is a union.
- **Entity resolution.** Records that share an email, phone number or device id are unioned, and each final group is one real customer.
- **Percolation and physics simulations.** Opening sites in a grid one by one and asking "does the top connect to the bottom yet?" is a standard union-find workload.
- **Libraries.** SciPy ships `scipy.cluster.hierarchy.DisjointSet`, and NetworkX ships `networkx.utils.UnionFind`, because so many graph and clustering algorithms need one.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- Connections only ever get added, and you keep asking "are these connected?" in between.
- You need to know whether adding an edge would create a cycle.
- You need to group items by an equivalence that is discovered piece by piece.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- Connections can be removed. Union-find can't split a group.
- You need the actual path between two items, not just whether one exists.
- You only ask once, on a graph that's already complete. One BFS or DFS does it in `O(V + E)`.

</div>
</div>

## Drawbacks

- **Merge only.** There is no delete or split. Undoing a union needs a variant that skips path compression and keeps a history of changes, at the cost of `O(log n)` finds.
- **Answers "whether", not "how".** It knows two items are connected but not which edges connect them.
- **No cheap list of a group's members.** Finding everyone in a group means calling `find` on every item, `O(n)`, unless you also keep explicit member lists.
- **Items must be numbered.** The array form needs ids `0` to `n − 1`. For strings or objects, map them to integers first (or use a dictionary for the parent).
- **Amortized, not per operation.** A single find can still take `O(log n)` steps. That rarely matters, but it does in hard real-time code.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| The path between two items, or distances | [BFS or DFS][bfs-dfs] on a graph | Search records how each node was reached. |
| Components of a graph you already have in full | [BFS or DFS][bfs-dfs], once | `O(V + E)` and no extra structure. |
| Connectivity while edges are both added and removed | Dynamic connectivity structures (for example link-cut trees for forests) | Support deletes, with much more complex code and higher constant factors. |
| To list each group's members as groups merge | Member lists merged small-into-large | Each item moves `O(log n)` times, and each group's list is ready to read. |
| A graph with weighted edges and shortest routes | [Dijkstra's algorithm][dijkstra] | Union-find has no notion of distance. |

## Check yourself

<details class="check">
<summary>With union by size and no path compression, why can no item in a group of 1,000 be more than 9 hops from its root?</summary>
<p>An item only gets deeper when its tree is placed under a tree at least as large, so its group at least doubles each time. Starting from 1, you can double at most 9.97 times before passing 1,000, so the depth is at most 9.</p>
</details>

<details class="check">
<summary>parent = [1, 2, 2, 2, 3]. What is find(4), and what does the array look like after it, with path compression?</summary>
<p>4 → 3 → 2, and 2 is its own parent, so find(4) = 2. Path compression points 4 and 3 at 2: [1, 2, 2, 2, 2]. Item 3 already pointed at 2, so only parent[4] changes.</p>
</details>

<details class="check">
<summary>In Kruskal's algorithm, what does it mean when union(u, v) returns false?</summary>
<p>u and v were already connected by edges chosen earlier, so this edge would close a cycle. It's skipped.</p>
</details>

<details class="check">
<summary>Why is union-find a poor choice for a social network where people can unfriend each other?</summary>
<p>Unfriending removes an edge, which may split a group. Union-find can only merge, so it would keep reporting the two sides as connected.</p>
</details>

[bfs-dfs]: <{{ '/algorithms/graph/traversals-bfs-dfs/' | relative_url }}>
[dijkstra]: <{{ '/algorithms/graph/dijkstra/' | relative_url }}>
