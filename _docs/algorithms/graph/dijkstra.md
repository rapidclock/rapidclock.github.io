---
title: Dijkstra's Shortest Path
description: Shortest routes in a graph whose edges have costs. Settle the closest unfinished node, relax its edges, repeat; a priority queue makes it fast, and one negative edge makes it wrong.
level: Intermediate
time: 20 min
prereqs:
  - /algorithms/graph/traversals-bfs-dfs/
  - /data-structures/trees/heaps/
next:
  - /algorithms/graph/topological-sort/
  - /data-structures/misc/union-find/
---

## The problem

You have a map of places and the cost of travelling each direct link between them: minutes of driving, milliseconds of network latency, euros of airfare. What's the cheapest way from here to everywhere else?

[Breadth-first search][bfs-dfs] finds routes with the fewest *edges*, which is the right answer only when every edge costs the same. Once costs differ, a route with more stops can be cheaper. A direct flight for €400 loses to two flights at €120 each.

Edsger Dijkstra published his algorithm for this in 1959. It computes the cheapest route from one starting point to every other node, as long as no edge has a negative cost.

## Building the idea

### Step 1: Fewest hops isn't cheapest

Take three towns: A to B is a 10-minute road, A to C is 2 minutes, and C to B is 3 minutes. BFS reaches B in one hop and calls it done. The best route, A → C → B, takes 5 minutes and has two hops. Any correct method has to compare *total costs*, not hop counts.

### Step 2: Keep a best-known distance for every node

Give every node a tentative distance: 0 for the start and ∞ for everything else. The distance means "the cheapest route found so far", and it can only go down as better routes turn up.

The one operation that improves distances is **relaxing** an edge. For an edge from `u` to `v` with cost `w`: if `dist[u] + w < dist[v]`, then going through `u` is better than anything known for `v`, so set `dist[v] = dist[u] + w` and remember that `v` is reached from `u`.

### Step 3: The closest unfinished node is final

Here's the key insight. Among all nodes whose distance isn't final yet, take the one with the smallest tentative distance, say `u` at distance `d`.

Could some other route to `u` be cheaper than `d`? Any other route has to leave the set of finished nodes at some point, through some unfinished node `x`. But `x`'s distance is already at least `d` (we picked `u` as the smallest), and every edge after `x` adds a cost of zero or more. So that route costs at least `d`. Nothing can beat `d`: **`u` is final**.

That gives the loop:

<div class="steps" markdown="1">

1. Pick the unfinished node `u` with the smallest tentative distance. Mark it finished.
2. Relax every edge leaving `u`.
3. Repeat until every reachable node is finished.

</div>

Nodes are finished in order of distance from the start, like a ripple spreading outward that moves faster along cheap edges.

### Step 4: Use a priority queue to find the closest node

Scanning every node to find the smallest distance costs `O(V)` per step. A [binary heap][heap] does it in `O(log V)`. Each time relaxation improves a distance, push `(new distance, node)` onto the heap.

The old, larger entry for that node is still in the heap. Rather than finding and removing it, leave it there and skip it when it's popped: if the node is already finished, the entry is outdated. This "lazy deletion" is how most real implementations work, because standard library heaps don't support changing an entry's priority.

### Step 5: Remember where each distance came from

Distances alone don't give you the route. Each time a distance improves, record `prev[v] = u`. When the algorithm ends, follow `prev` back from any destination to the start, and you have the route in reverse. Together, the `prev` links form a tree rooted at the start: the **shortest-path tree**.

### Step 6: Know what breaks it

The argument in Step 3 relies on one thing: adding an edge never makes a route cheaper. A negative edge breaks that. A node can be declared final and then turn out to have a cheaper route through a node finished later, and Dijkstra never goes back. The second graph in the visual shows exactly this.

If you only need one destination, you can stop as soon as that destination is popped from the heap: it's final, and nothing later can change it.

## Try it yourself

{% include viz.html type="dijkstra" %}

The number beside each node is its current distance. Worth trying:

1. Run the road network from A. Watch B's distance drop from 4 to 3 when the route through C is found, and the outdated `B:4` entry get skipped later.
2. Look at the final route to H. It has seven edges, but every shorter-looking route costs more.
3. Start from H instead. The shortest-path tree changes shape completely.
4. Switch to **With a negative edge**. B is declared final at 2, and when the −4 edge offers a route of 1, it's too late.

## Operations and their cost

With `V` nodes and `E` edges:

| Priority queue | Time | Best for |
| --- | --- | --- |
| Binary heap (with lazy deletion) | `O((V + E) log V)` | Sparse graphs: roads, networks, almost everything real. |
| Plain array, scanned each step | `O(V²)` | Dense graphs where `E` is close to `V²`. |
| Fibonacci heap | `O(E + V log V)` | Theory. In practice its constant factors usually lose to a binary heap. |

Memory is `O(V + E)` for the graph plus `O(V)` for distances, with up to `O(E)` heap entries under lazy deletion.

## Implementation

The road network from the visual, as an undirected graph. Each version returns both distances and `prev` links, then rebuilds the route to H.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq

ROADS = [("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("B", "D", 5),
         ("C", "D", 8), ("C", "E", 10), ("D", "E", 2), ("D", "F", 6),
         ("E", "F", 3), ("D", "G", 7), ("F", "G", 1), ("F", "H", 5),
         ("E", "H", 9), ("G", "H", 2)]


def dijkstra(graph, source):
    """graph maps node -> [(neighbor, cost)], all costs >= 0."""
    dist = {source: 0}
    prev = {}
    done = set()
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if u in done:
            continue                    # outdated entry
        done.add(u)                     # d is final
        for v, w in graph[u]:
            nd = d + w
            if v not in done and nd < dist.get(v, float("inf")):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, prev


def route(prev, target):
    path = [target]
    while path[-1] in prev:
        path.append(prev[path[-1]])
    return path[::-1]


def main():
    graph = {}
    for a, b, w in ROADS:               # undirected: add both directions
        graph.setdefault(a, []).append((b, w))
        graph.setdefault(b, []).append((a, w))
    dist, prev = dijkstra(graph, "A")
    print(" ".join(f"{n}={dist[n]}" for n in sorted(dist)))
    print("route to H:", " -> ".join(route(prev, "H")), f"({dist['H']})")


if __name__ == "__main__":
    main()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BTreeMap, BinaryHeap, HashMap, HashSet};

type Graph = HashMap<char, Vec<(char, u32)>>;

/// All costs must be >= 0 (u32 guarantees it).
fn dijkstra(graph: &Graph, source: char) -> (BTreeMap<char, u32>, HashMap<char, char>) {
    let mut dist = BTreeMap::from([(source, 0)]);
    let mut prev = HashMap::new();
    let mut done = HashSet::new();
    let mut heap = BinaryHeap::from([Reverse((0, source))]); // min-heap
    while let Some(Reverse((d, u))) = heap.pop() {
        if !done.insert(u) {
            continue; // outdated entry
        }
        for &(v, w) in &graph[&u] {
            let nd = d + w;
            if !done.contains(&v) && nd < *dist.get(&v).unwrap_or(&u32::MAX) {
                dist.insert(v, nd);
                prev.insert(v, u);
                heap.push(Reverse((nd, v)));
            }
        }
    }
    (dist, prev)
}

fn route(prev: &HashMap<char, char>, target: char) -> Vec<char> {
    let mut path = vec![target];
    while let Some(&p) = prev.get(path.last().unwrap()) {
        path.push(p);
    }
    path.reverse();
    path
}

fn main() {
    let roads = [('A', 'B', 4), ('A', 'C', 2), ('B', 'C', 1), ('B', 'D', 5),
                 ('C', 'D', 8), ('C', 'E', 10), ('D', 'E', 2), ('D', 'F', 6),
                 ('E', 'F', 3), ('D', 'G', 7), ('F', 'G', 1), ('F', 'H', 5),
                 ('E', 'H', 9), ('G', 'H', 2)];
    let mut graph: Graph = HashMap::new();
    for (a, b, w) in roads {
        graph.entry(a).or_default().push((b, w)); // undirected: both ways
        graph.entry(b).or_default().push((a, w));
    }
    let (dist, prev) = dijkstra(&graph, 'A');
    let parts: Vec<String> = dist.iter().map(|(n, d)| format!("{n}={d}")).collect();
    println!("{}", parts.join(" "));
    let path: Vec<String> = route(&prev, 'H').iter().map(|c| c.to_string()).collect();
    println!("route to H: {} ({})", path.join(" -> "), dist[&'H']);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/heap"
	"fmt"
	"sort"
	"strings"
)

type Edge struct {
	To   string
	Cost int
}

type item struct {
	dist int
	node string
}

// minHeap implements heap.Interface, ordered by distance.
type minHeap []item

func (h minHeap) Len() int           { return len(h) }
func (h minHeap) Less(i, j int) bool { return h[i].dist < h[j].dist }
func (h minHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)        { *h = append(*h, x.(item)) }
func (h *minHeap) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

// Dijkstra requires every cost to be >= 0.
func Dijkstra(graph map[string][]Edge, source string) (map[string]int, map[string]string) {
	dist := map[string]int{source: 0}
	prev := map[string]string{}
	done := map[string]bool{}
	h := &minHeap{item{0, source}}
	for h.Len() > 0 {
		cur := heap.Pop(h).(item)
		if done[cur.node] {
			continue // outdated entry
		}
		done[cur.node] = true // cur.dist is final
		for _, e := range graph[cur.node] {
			nd := cur.dist + e.Cost
			old, seen := dist[e.To]
			if !done[e.To] && (!seen || nd < old) {
				dist[e.To] = nd
				prev[e.To] = cur.node
				heap.Push(h, item{nd, e.To})
			}
		}
	}
	return dist, prev
}

func Route(prev map[string]string, target string) []string {
	path := []string{target}
	for {
		p, ok := prev[path[len(path)-1]]
		if !ok {
			break
		}
		path = append(path, p)
	}
	for i, j := 0, len(path)-1; i < j; i, j = i+1, j-1 {
		path[i], path[j] = path[j], path[i]
	}
	return path
}

func main() {
	roads := []struct {
		a, b string
		w    int
	}{
		{"A", "B", 4}, {"A", "C", 2}, {"B", "C", 1}, {"B", "D", 5},
		{"C", "D", 8}, {"C", "E", 10}, {"D", "E", 2}, {"D", "F", 6},
		{"E", "F", 3}, {"D", "G", 7}, {"F", "G", 1}, {"F", "H", 5},
		{"E", "H", 9}, {"G", "H", 2}}
	graph := map[string][]Edge{}
	for _, r := range roads { // undirected: add both directions
		graph[r.a] = append(graph[r.a], Edge{r.b, r.w})
		graph[r.b] = append(graph[r.b], Edge{r.a, r.w})
	}
	dist, prev := Dijkstra(graph, "A")
	names := make([]string, 0, len(dist))
	for n := range dist {
		names = append(names, n)
	}
	sort.Strings(names)
	parts := make([]string, len(names))
	for i, n := range names {
		parts[i] = fmt.Sprintf("%s=%d", n, dist[n])
	}
	fmt.Println(strings.Join(parts, " "))
	fmt.Printf("route to H: %s (%d)\n", strings.Join(Route(prev, "H"), " -> "), dist["H"])
}
```

</div>
</div>

All three print:

```text
A=0 B=3 C=2 D=8 E=10 F=13 G=14 H=16
route to H: A -> C -> B -> D -> E -> F -> G -> H (16)
```

### Mistakes that bite

- **Negative edges.** Dijkstra returns wrong distances without any error. Check your costs, or use Bellman-Ford.
- **Marking a node finished when it's pushed instead of when it's popped.** A node's distance is only final once it's the smallest in the heap. Marking it earlier freezes the first route found, which is often not the best.
- **Forgetting one direction of an undirected edge.** Then some routes are only usable one way and distances come out too large.
- **Overflow with "infinity".** If ∞ is the largest integer, `∞ + cost` wraps around to a negative number and looks like a fantastic route. Check for "unreached" separately, as the code above does.
- **Using it when every edge costs the same.** It works, but BFS gives the same answer in `O(V + E)` with a plain queue.

## Where it is used

- **Internet routing.** Link-state routing protocols such as OSPF and IS-IS have every router learn the full network map and run Dijkstra to build its own shortest-path tree, which becomes its forwarding table.
- **Maps and navigation.** Route planners are built on Dijkstra. On continent-sized road networks, open-source engines such as OSRM and GraphHopper add preprocessing like contraction hierarchies so a query explores thousands of nodes instead of millions, but the search at their core is still Dijkstra's.
- **Games and robotics.** A* is Dijkstra with a hint: it adds an estimate of the remaining distance to each node's priority so the search heads toward the goal. It's the standard pathfinding algorithm in games.
- **Graph libraries.** NetworkX's `shortest_path` with weights, Boost Graph Library's `dijkstra_shortest_paths` and SciPy's `csgraph.dijkstra` all expose it directly.
- **Anything that minimizes a sum of non-negative steps.** Cheapest currency conversion with fees, minimum-effort paths across a height map, word ladders with weighted edits: if the problem can be drawn as a graph with non-negative costs, Dijkstra applies.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- Edges have different, non-negative costs.
- You need the cheapest route from one start to one or many destinations.
- The graph is sparse and fits in memory.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- Some edge costs are negative. Use Bellman-Ford.
- All edges cost the same. BFS is simpler and faster.
- You need distances between *all* pairs in a small, dense graph. Floyd-Warshall is three nested loops.
- The graph is a DAG. Relaxing edges in topological order is `O(V + E)` and handles negative costs too.

</div>
</div>

## Drawbacks

- **No negative costs.** Not a performance problem, a correctness one.
- **It searches in every direction.** For one destination it still expands a growing "circle" of nodes around the start, most of them in the wrong direction. A* and bidirectional search reduce this.
- **Big graphs need big memory.** Distances, `prev` links and heap entries for every node reached. For continent-scale road networks, plain Dijkstra is too slow per query without preprocessing.
- **Recomputes from scratch.** If one edge cost changes (a road closes), the whole run has to be redone. Dynamic shortest-path algorithms exist but are complex.

## What to use instead

| If you have | Consider | Why |
| --- | --- | --- |
| Unweighted edges | [BFS][bfs-dfs] | Same answer, `O(V + E)`, a plain queue. |
| Negative edge costs, no negative cycles | Bellman-Ford | `O(V · E)`, handles negatives, and detects negative cycles. |
| A directed acyclic graph | Relax edges in [topological order][topo] | `O(V + E)`, negatives allowed. |
| One destination and a good distance estimate | A* | Explores far fewer nodes by aiming at the goal. |
| All pairs, small dense graph | Floyd-Warshall | `O(V³)`, very short code. |
| Many queries on a fixed road network | Contraction hierarchies | Preprocess once; each query explores a tiny part of the graph. |

## Check yourself

<details class="check">
<summary>Why can't a node's distance improve after it's popped from the heap (with non-negative costs)?</summary>
<p>Every other route to it must pass through some node that isn't finished yet, and all of those have a distance at least as large as the popped one. Non-negative edges can only add to that, so no other route can be cheaper.</p>
</details>

<details class="check">
<summary>If every edge costs 1, in what order does Dijkstra finish nodes?</summary>
<p>In order of hop count, exactly like BFS. The heap behaves like a queue because distances increase by one level at a time.</p>
</details>

<details class="check">
<summary>Someone suggests fixing negative edges by adding 10 to every cost. Why doesn't that work?</summary>
<p>It penalizes routes by their number of edges: a route with five edges gets 50 added, a route with two edges only 20. The cheapest route in the new graph can be a different route from the cheapest in the original.</p>
</details>

<details class="check">
<summary>Why are there outdated entries in the heap, and why is skipping them safe?</summary>
<p>Each improvement pushes a new entry without removing the old one. The newer entry has a smaller distance, so it's popped first and finishes the node. When the older entry comes out later, the node is already finished with a better distance, so there's nothing left to do.</p>
</details>

[bfs-dfs]: <{{ '/algorithms/graph/traversals-bfs-dfs/' | relative_url }}>
[heap]: <{{ '/data-structures/trees/heaps/' | relative_url }}>
[topo]: <{{ '/algorithms/graph/topological-sort/' | relative_url }}>
