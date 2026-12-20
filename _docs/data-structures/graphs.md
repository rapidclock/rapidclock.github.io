---
title: Graphs
description: Things and the connections between them. How to store a graph as an adjacency list, an adjacency matrix or an edge list, and how to tell which one your problem needs.
level: Beginner
time: 18 min
prereqs:
  - /data-structures/lists/linked-list/singly/
next:
  - /algorithms/graph/traversals-bfs-dfs/
  - /data-structures/misc/union-find/
---

## The problem

Lists and trees give data a shape: one thing after another, or one parent with children. Plenty of real data has no such shape. Six people, and who knows whom. Airports, and which pairs have direct flights. Packages, and which ones each depends on. Web pages, and which link to which.

What all of these share is a set of **things** and a set of **connections** between pairs of things, with no rule about how many connections each thing has or where they go. That is a graph. Before any graph algorithm can run (shortest route, cycle detection, "who is two hops away?") the graph has to live in memory, and the way you store it decides which questions are cheap to ask.

## Building the idea

### Step 1: Nodes and edges

A graph is two sets. The **nodes** (also called vertices) are the things. The **edges** are pairs of nodes that are connected. Six friends and their friendships:

```text
ana – ben    ana – cy    ben – dee    cy – dee    cy – eli    dee – fay    eli – fay
```

That's the entire graph: 6 nodes, 7 edges. The usual shorthand is `V` for the number of nodes and `E` for the number of edges. The number of edges touching a node is its **degree**: `cy` has degree 3.

### Step 2: Decide what an edge means

Two questions shape everything after this:

- **Directed or undirected?** Friendship goes both ways, so it's undirected. "Follows" on a social network, "depends on" between packages and "links to" between pages go one way, so those are directed. In a directed graph `a → b` and `b → a` are different edges.
- **Weighted or not?** A road has a length and a flight has a price. Attach a number to each edge when the connection has a cost, a capacity or a strength.

Nothing about storage changes much between these cases. A weighted edge stores `(neighbor, weight)` instead of `neighbor`, and an undirected edge is stored as two directed ones, one from each end.

### Step 3: Store each node's neighbors (adjacency list)

Give every node a list of the nodes it connects to:

```text
ana: ben, cy
ben: ana, dee
cy:  ana, dee, eli
dee: ben, cy, fay
eli: cy, fay
fay: dee, eli
```

"Who are `cy`'s friends?" is now a direct lookup, and the answer costs exactly as much as its size. Memory holds only edges that exist: `V` lists with `2E` entries in total (each undirected edge appears once from each end).

This is the default representation for almost everything, because real graphs are **sparse**: each node connects to a tiny fraction of the others.

### Step 4: Or store every possible pair (adjacency matrix)

Number the nodes `0` to `V − 1` and make a `V × V` grid. Cell `m[u][v]` is 1 if there's an edge from `u` to `v` and 0 otherwise (or the weight, for weighted graphs).

The matrix answers "is there an edge between `u` and `v`?" by reading one cell. The price is that it has a cell for every pair whether or not the edge exists. For a million users with 200 friends each, an adjacency list holds 200 million entries. The matrix holds a million times a million: 10¹² cells, almost all of them zero.

### Step 5: Or just list the edges (edge list)

The simplest form of all is the raw list of pairs from Step 1. It can't answer "who are `cy`'s neighbors?" without scanning everything, but some algorithms only ever want "every edge, one at a time", often sorted by weight. Kruskal's minimum spanning tree algorithm is the standard example. Edge lists are also how graphs are usually saved to files and sent between programs.

### Step 6: Pick by asking which question is common

The choice comes down to the graph's density and the questions you'll ask most:

<div class="steps" markdown="1">

1. Will you mostly walk from a node to its neighbors (search, shortest paths, recommendations)? **Adjacency list.**
2. Is the graph small or dense (a good fraction of all possible pairs are edges), and do you need instant "is `u` connected to `v`?" answers? **Adjacency matrix.**
3. Do you only process edges in bulk, or are you storing or transmitting the graph? **Edge list.**

</div>

When in doubt, use an adjacency list. It's never catastrophically wrong, while a matrix on a large sparse graph is.

## Try it yourself

{% include viz.html type="graph-representation" %}

The counters show how many cells each side had to read. Worth trying:

1. **Neighbors of From** with From = **C**. The list reads 3 entries, the matrix reads its whole row of 6.
2. **Edge From to To?** with C and F. The matrix needs one cell. The list has to scan all of C's row to be sure.
3. Switch to **Directed** and ask **Who links to To?** for D. The list has to read every entry in the structure. The matrix reads one column.
4. **Add edge** a few times and watch the list grow while the matrix stays at 36 cells.

## Operations and their cost

`deg(u)` is the number of edges at node `u`. In most real graphs it is far smaller than `V`.

| Operation | Adjacency list | Adjacency matrix | Edge list |
| --- | --- | --- | --- |
| Memory | `O(V + E)` | `O(V²)` | `O(E)` |
| Add an edge | `O(1)` | `O(1)` | `O(1)` |
| Remove an edge | `O(deg u)` | `O(1)` | `O(E)` |
| Is `u`–`v` an edge? | `O(deg u)`, or `O(1)` with hash sets | `O(1)` | `O(E)` |
| Neighbors of `u` | `O(deg u)` | `O(V)` | `O(E)` |
| Incoming edges of `v` (directed) | `O(V + E)` | `O(V)` | `O(E)` |
| Visit every edge | `O(V + E)` | `O(V²)` | `O(E)` |
| Add a node | `O(1)` | `O(V²)` to rebuild the grid | `O(1)` |

The "visit every edge" row matters most in practice. BFS, DFS, Dijkstra and topological sort all touch each edge once, so on an adjacency list they run in `O(V + E)`. Hand them a matrix and they become `O(V²)` no matter how few edges there are.

## Implementation

The code stores the friendship graph above as an adjacency list. Names are mapped to integer ids once, on the way in, so the lists hold small integers rather than strings. That keeps memory compact and makes it trivial to build a matrix or an array indexed by node later.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Graph:
    """Undirected graph over named nodes, stored as an adjacency list."""

    def __init__(self):
        self.ids = {}    # name -> integer id
        self.names = []  # id -> name
        self.adj = []    # id -> list of neighbor ids

    def _id(self, name):
        if name not in self.ids:
            self.ids[name] = len(self.names)
            self.names.append(name)
            self.adj.append([])
        return self.ids[name]

    def add_edge(self, a, b):
        u, v = self._id(a), self._id(b)
        if v not in self.adj[u]:  # O(deg); use sets if degrees get large
            self.adj[u].append(v)
            self.adj[v].append(u)  # undirected: store both directions

    def neighbors(self, name):
        return [self.names[v] for v in self.adj[self.ids[name]]]

    def has_edge(self, a, b):
        return self.ids[b] in self.adj[self.ids[a]]

    def degree(self, name):
        return len(self.adj[self.ids[name]])

    def to_matrix(self):
        n = len(self.names)
        m = [[0] * n for _ in range(n)]
        for u, vs in enumerate(self.adj):
            for v in vs:
                m[u][v] = 1
        return m


def main():
    g = Graph()
    friendships = [("ana", "ben"), ("ana", "cy"), ("ben", "dee"), ("cy", "dee"),
                   ("cy", "eli"), ("dee", "fay"), ("eli", "fay")]
    for a, b in friendships:
        g.add_edge(a, b)

    print("cy knows", g.neighbors("cy"))
    print("degree of dee:", g.degree("dee"))
    print("ana-dee?", g.has_edge("ana", "dee"))
    mutual = set(g.neighbors("ana")) & set(g.neighbors("dee"))
    print("mutual friends of ana and dee:", sorted(mutual))
    for name, row in zip(g.names, g.to_matrix()):
        print(f"{name:>3}", *row)


if __name__ == "__main__":
    main()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, HashSet};

/// Undirected graph over named nodes, stored as an adjacency list.
struct Graph {
    ids: HashMap<String, usize>, // name -> integer id
    names: Vec<String>,          // id -> name
    adj: Vec<Vec<usize>>,        // id -> neighbor ids
}

impl Graph {
    fn new() -> Self {
        Graph { ids: HashMap::new(), names: Vec::new(), adj: Vec::new() }
    }

    fn id(&mut self, name: &str) -> usize {
        if let Some(&i) = self.ids.get(name) {
            return i;
        }
        let i = self.names.len();
        self.ids.insert(name.to_string(), i);
        self.names.push(name.to_string());
        self.adj.push(Vec::new());
        i
    }

    fn add_edge(&mut self, a: &str, b: &str) {
        let (u, v) = (self.id(a), self.id(b));
        if !self.adj[u].contains(&v) {
            self.adj[u].push(v);
            self.adj[v].push(u); // undirected: store both directions
        }
    }

    fn neighbors(&self, name: &str) -> Vec<&str> {
        self.adj[self.ids[name]].iter().map(|&v| self.names[v].as_str()).collect()
    }

    fn has_edge(&self, a: &str, b: &str) -> bool {
        self.adj[self.ids[a]].contains(&self.ids[b])
    }

    fn degree(&self, name: &str) -> usize {
        self.adj[self.ids[name]].len()
    }

    fn to_matrix(&self) -> Vec<Vec<u8>> {
        let n = self.names.len();
        let mut m = vec![vec![0u8; n]; n];
        for (u, vs) in self.adj.iter().enumerate() {
            for &v in vs {
                m[u][v] = 1;
            }
        }
        m
    }
}

fn main() {
    let mut g = Graph::new();
    let friendships = [("ana", "ben"), ("ana", "cy"), ("ben", "dee"), ("cy", "dee"),
                       ("cy", "eli"), ("dee", "fay"), ("eli", "fay")];
    for (a, b) in friendships {
        g.add_edge(a, b);
    }

    println!("cy knows {:?}", g.neighbors("cy"));
    println!("degree of dee: {}", g.degree("dee"));
    println!("ana-dee? {}", g.has_edge("ana", "dee"));
    let a: HashSet<&str> = g.neighbors("ana").into_iter().collect();
    let d: HashSet<&str> = g.neighbors("dee").into_iter().collect();
    let mut mutual: Vec<&str> = a.intersection(&d).copied().collect();
    mutual.sort();
    println!("mutual friends of ana and dee: {:?}", mutual);
    for (name, row) in g.names.iter().zip(g.to_matrix()) {
        let cells: Vec<String> = row.iter().map(|c| c.to_string()).collect();
        println!("{:>3} {}", name, cells.join(" "));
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
	"strings"
)

// Graph is an undirected graph over named nodes, stored as an adjacency list.
type Graph struct {
	ids   map[string]int // name -> integer id
	names []string       // id -> name
	adj   [][]int        // id -> neighbor ids
}

func NewGraph() *Graph {
	return &Graph{ids: map[string]int{}}
}

func (g *Graph) id(name string) int {
	if i, ok := g.ids[name]; ok {
		return i
	}
	i := len(g.names)
	g.ids[name] = i
	g.names = append(g.names, name)
	g.adj = append(g.adj, nil)
	return i
}

func (g *Graph) AddEdge(a, b string) {
	u, v := g.id(a), g.id(b)
	if !slices.Contains(g.adj[u], v) {
		g.adj[u] = append(g.adj[u], v)
		g.adj[v] = append(g.adj[v], u) // undirected: store both directions
	}
}

func (g *Graph) Neighbors(name string) []string {
	var out []string
	for _, v := range g.adj[g.ids[name]] {
		out = append(out, g.names[v])
	}
	return out
}

func (g *Graph) HasEdge(a, b string) bool {
	return slices.Contains(g.adj[g.ids[a]], g.ids[b])
}

func (g *Graph) Degree(name string) int {
	return len(g.adj[g.ids[name]])
}

func (g *Graph) ToMatrix() [][]int {
	n := len(g.names)
	m := make([][]int, n)
	for u := range m {
		m[u] = make([]int, n)
		for _, v := range g.adj[u] {
			m[u][v] = 1
		}
	}
	return m
}

func main() {
	g := NewGraph()
	friendships := [][2]string{
		{"ana", "ben"}, {"ana", "cy"}, {"ben", "dee"}, {"cy", "dee"},
		{"cy", "eli"}, {"dee", "fay"}, {"eli", "fay"}}
	for _, e := range friendships {
		g.AddEdge(e[0], e[1])
	}

	fmt.Println("cy knows", g.Neighbors("cy"))
	fmt.Println("degree of dee:", g.Degree("dee"))
	fmt.Println("ana-dee?", g.HasEdge("ana", "dee"))
	var mutual []string
	for _, x := range g.Neighbors("ana") {
		if slices.Contains(g.Neighbors("dee"), x) {
			mutual = append(mutual, x)
		}
	}
	slices.Sort(mutual)
	fmt.Println("mutual friends of ana and dee:", mutual)
	for u, row := range g.ToMatrix() {
		cells := make([]string, len(row))
		for i, c := range row {
			cells[i] = fmt.Sprint(c)
		}
		fmt.Printf("%3s %s\n", g.names[u], strings.Join(cells, " "))
	}
}
```

</div>
</div>

The Python version prints the following (Rust and Go format lists and booleans slightly differently). The matrix is the same graph as the visual above, with `ana` as A through `fay` as F:

```text
cy knows ['ana', 'dee', 'eli']
degree of dee: 3
ana-dee? False
mutual friends of ana and dee: ['ben', 'cy']
ana 0 1 1 0 0 0
ben 1 0 0 1 0 0
 cy 1 0 0 1 1 0
dee 0 1 1 0 0 1
eli 0 0 1 0 0 1
fay 0 0 0 1 1 0
```

### Mistakes that bite

- **Storing an undirected edge only once.** If `add_edge(a, b)` only appends `b` to `a`'s list, then `b` doesn't know about `a`, and a search starting from `b` silently misses half the graph.
- **Losing nodes that have no edges.** Building a graph from an edge list only creates nodes that appear in some edge. A user with no friends, or a package with no dependencies, vanishes. Add every node explicitly first.
- **Duplicate edges.** Reading the same edge twice from a file gives a node two copies of one neighbor. Degrees come out wrong and some algorithms do double work. Deduplicate on the way in, or use a set per node.
- **Reaching for a matrix on a big graph.** 100,000 nodes is 10¹⁰ cells, about 10 GB even at one byte per cell. Estimate `V²` before you allocate.
- **Walking incoming edges on a directed list.** The list stores edges by their start. "Who points at me?" means scanning everything, unless you keep a second, reversed list.

## Where graphs are used

- **Maps and navigation.** Road networks are graphs with intersections as nodes and road segments as weighted, often directed, edges. OpenStreetMap data is loaded this way, and routing engines run shortest-path algorithms on it, usually with precomputed shortcuts to make continent-sized queries fast.
- **Package managers and build systems.** npm, Cargo and pip resolve a graph of "depends on" edges. Make and Bazel model build steps as a directed acyclic graph and use a topological order to decide what to build first and what can run in parallel.
- **Social networks.** Friends, follows and likes are edges. Facebook's TAO system was built specifically to store and serve this social graph at scale.
- **Version control.** Every Git commit points to its parent commits, so history is a directed acyclic graph. Merges are nodes with two parents.
- **Garbage collectors.** The objects in a program's heap and the references between them form a graph. A tracing collector starts from the roots (globals and stack variables) and frees whatever it can't reach.
- **Compilers.** A function's code is split into basic blocks, with edges for every possible jump between them: the control-flow graph. Optimizations and register allocation work on it.
- **The web.** Pages are nodes and links are directed edges. PageRank scores a page by the links pointing into it, weighted by the scores of the pages they come from.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- The connections between things are the interesting part: routes, dependencies, influence, reachability.
- Each thing can connect to any number of others, with no single parent.
- You need questions like "how far apart?", "is there a cycle?", "what depends on this?" or "which groups are connected?".

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- Every node has exactly one parent and there are no cycles. That's a tree; use one, it's simpler.
- The connections follow a fixed pattern, like neighbors on a grid. Compute neighbors on the fly instead of storing edges.
- You only need to know whether two things are in the same group as edges arrive. Union-find is smaller and faster.

</div>
</div>

Once you know you have a graph, choose the representation with Step 6: adjacency list by default, matrix for small or dense graphs with lots of "is there an edge?" checks, edge list for bulk processing and storage.

## Drawbacks

- **Pointer-chasing.** An adjacency list of separate small arrays scatters edges across memory, so walking a big graph is often limited by cache misses, not arithmetic.
- **No natural order.** Unlike arrays and trees, there's no first node or left-to-right order. Results can depend on the order edges were inserted, which surprises people when a traversal changes after an unrelated edit.
- **Cycles.** Any code that follows edges must remember where it has been, or it can loop forever. Trees never need this.
- **Hard to split.** Graphs too large for one machine are notoriously difficult to partition, because most cuts sever many edges that queries then have to cross.

## What to use instead

| If you have | Consider | Why |
| --- | --- | --- |
| Exactly one parent per node, no cycles | [A tree][binary-tree] | Simpler code, no visited set, natural recursion. |
| Neighbors that follow a pattern (grid, board, hypercube) | An implicit graph | Compute neighbors from coordinates; store nothing. |
| Only "same group?" questions while edges arrive | [Union-find][union-find] | Near-constant time per operation, one array. |
| A huge graph that doesn't change | Compressed sparse row (CSR): one array of offsets, one of neighbors | Half the memory of nested lists and much friendlier to the cache. This is what SciPy's `csgraph` and most graph-analytics libraries use. |
| A graph that must persist and be queried by many clients | A graph database such as Neo4j | Storage, indexing and a query language built for traversals. |

## Check yourself

<details class="check">
<summary>A directed graph has 10,000 nodes and 50,000 edges. Roughly how many entries does an adjacency list need, and how many cells does a matrix need?</summary>
<p>The list holds 50,000 entries (one per directed edge) plus 10,000 list headers. The matrix needs 10,000 × 10,000 = 100 million cells, 2,000 times more.</p>
</details>

<details class="check">
<summary>Why does BFS run in <code>O(V + E)</code> with an adjacency list but <code>O(V²)</code> with a matrix?</summary>
<p>BFS asks for the neighbors of each node once. With a list that costs <code>deg(u)</code>, and the degrees add up to <code>E</code> (or <code>2E</code>). With a matrix it costs a full row of <code>V</code> cells for every node, so <code>V × V</code>.</p>
</details>

<details class="check">
<summary>In an undirected adjacency list, what do all the list lengths add up to?</summary>
<p><code>2E</code>. Every edge is stored once at each end. This is sometimes called the handshake lemma.</p>
</details>

<details class="check">
<summary>You often need "which packages depend on X?" in a directed dependency graph. What would you add?</summary>
<p>A second adjacency list with every edge reversed. Then incoming edges are a direct lookup instead of a scan of the whole graph.</p>
</details>

[binary-tree]: <{{ '/data-structures/trees/binary-tree/' | relative_url }}>
[union-find]: <{{ '/data-structures/misc/union-find/' | relative_url }}>
