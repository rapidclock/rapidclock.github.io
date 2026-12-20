---
title: BFS and DFS
description: The two basic ways to explore a graph. Breadth-first spreads out in rings and finds shortest routes; depth-first dives down one path and is the backbone of cycle detection and dependency ordering.
level: Beginner
time: 20 min
prereqs:
  - /data-structures/graphs/
next:
  - /algorithms/graph/dijkstra/
  - /algorithms/graph/topological-sort/
  - /algorithms/tree/traversals/
---

## The problem

You have a set of things and a set of connections between them: people and friendships, web pages and links, rooms and doorways, packages and dependencies. That is a [graph]({{ '/data-structures/graphs/' | relative_url }}). Almost every question about a graph starts the same way: *starting here, what can I reach, and in what order should I look?*

There are two natural answers, and they behave very differently.

- **Breadth-first search (BFS)** looks at everything one step away, then everything two steps away, then three. It spreads out like a ripple in a pond.
- **Depth-first search (DFS)** picks a direction and keeps going until it is stuck, then backs up to the last place it had a choice and tries the next option. It explores like a person in a maze with one hand on the wall.

Both visit every reachable node exactly once. What differs is the *order*, and that order is what makes each one useful for different jobs.

## Building the idea

### Step 1: Never visit a node twice

Graphs can have cycles: A connects to B, B to C, and C back to A. A naive "visit all my neighbors" loop would go around forever. So both searches keep a **seen** set. Before stepping to a neighbor, check whether it has been seen; if so, skip it.

This one rule is what makes both algorithms finish, and it is why they cost `O(V + E)`: each node enters the seen set once, and each edge gets looked at once from each end.

### Step 2: The waiting line decides the order

As you visit a node you discover new neighbors, more than you can handle at once. You need somewhere to put them while they wait. The only difference between BFS and DFS is what kind of waiting line you use.

- Put them in a **queue** (first in, first out) and you always handle the oldest discovery next. Older discoveries are closer to the start, so the search moves outward ring by ring. That is BFS.
- Put them on a **stack** (last in, first out) and you always handle the newest discovery next. The newest discovery is the furthest along the current path, so the search keeps diving. That is DFS. Recursion gives you a stack for free: the call stack.

That really is the whole difference. Swap the data structure and you swap the algorithm.

### Step 3: Mark nodes when you discover them, not when you visit them

In BFS, add a node to the seen set at the moment you put it in the queue. If you wait until you take it out, the same node can be added several times by different neighbors, and the queue can grow far larger than the graph. It is the most common BFS bug.

### Step 4: Record how you got somewhere

When BFS first discovers a node, remember which node discovered it (its *parent*). Those parent links form a tree rooted at the start. Because BFS discovers nodes in order of distance, walking parent links back from any node gives a **shortest path** in number of edges. DFS also builds a tree from its parent links, but its paths are not shortest; they are just the route it happened to take.

## Try it yourself

Run BFS first and watch the `d` labels: they grow by one per ring. Then switch to DFS on the same graph and compare the visit order and the shape of the blue tree.

{% include viz.html type="graph-traversal" title="BFS and DFS side by side" %}

Worth trying:

1. On the **tree-shaped** graph, BFS reads the tree level by level while DFS goes down the left side first. This is exactly level-order versus pre-order [tree traversal]({{ '/algorithms/tree/traversals/' | relative_url }}).
2. On **two separate islands**, start at A. Neither search ever reaches F, G or H, because no edge leads there. To visit everything, you loop over all nodes and start a new search from each one that has not been seen. Counting how many searches you started counts the connected components.
3. In DFS, watch the call stack panel. Its height is the length of the current path. On a long chain that is the whole graph, which is why recursive DFS can overflow on large inputs.

## Cost

With an adjacency list, `V` nodes and `E` edges:

| | Time | Extra space | Waiting line holds at most |
| --- | --- | --- | --- |
| BFS | `O(V + E)` | `O(V)` | The widest ring of the graph |
| DFS | `O(V + E)` | `O(V)` | The longest path explored |

With an adjacency matrix, both become `O(V²)` because finding a node's neighbors means scanning a whole row.

The space column matters in practice. On a wide, shallow graph (a social network where everyone is within six hops) the BFS queue can hold a large fraction of all nodes. On a deep, narrow graph (a long chain of dependencies) DFS holds the whole chain on its stack.

## Implementation

Each version runs BFS with shortest-path reconstruction, then an iterative DFS. The iterative form is worth knowing because it cannot overflow the call stack.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


def bfs(graph, start):
    """Return (visit order, parent map). Parent links give shortest paths."""
    parent = {start: None}
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            if nxt not in parent:  # mark when discovered
                parent[nxt] = node
                queue.append(nxt)
    return order, parent


def shortest_path(parent, target):
    if target not in parent:
        return None  # unreachable
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1]


def dfs(graph, start):
    """Iterative DFS that visits neighbors in the same order recursion would."""
    seen, order = set(), []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in seen:
            continue
        seen.add(node)
        order.append(node)
        # Push in reverse so the first neighbor is handled first.
        for nxt in reversed(graph.get(node, [])):
            if nxt not in seen:
                stack.append(nxt)
    return order


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"], "B": ["A", "D", "E"], "C": ["A", "E", "F"],
        "D": ["B", "G"], "E": ["B", "C", "G", "H"], "F": ["C", "H"],
        "G": ["D", "E", "I"], "H": ["E", "F", "I"], "I": ["G", "H"],
    }
    order, parent = bfs(graph, "A")
    print("BFS:", order)                       # A B C D E F G H I
    print("A to I:", shortest_path(parent, "I"))  # ['A', 'B', 'D', 'G', 'I']
    print("DFS:", dfs(graph, "A"))             # A B D G E C F H I
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, HashSet, VecDeque};

type Graph<'a> = HashMap<&'a str, Vec<&'a str>>;

/// Returns the visit order and a parent map for shortest-path reconstruction.
fn bfs<'a>(graph: &Graph<'a>, start: &'a str) -> (Vec<&'a str>, HashMap<&'a str, Option<&'a str>>) {
    let mut parent = HashMap::from([(start, None)]);
    let mut order = Vec::new();
    let mut queue = VecDeque::from([start]);
    while let Some(node) = queue.pop_front() {
        order.push(node);
        for &next in graph.get(node).into_iter().flatten() {
            if !parent.contains_key(next) {
                parent.insert(next, Some(node)); // mark when discovered
                queue.push_back(next);
            }
        }
    }
    (order, parent)
}

fn shortest_path<'a>(parent: &HashMap<&'a str, Option<&'a str>>, target: &'a str) -> Option<Vec<&'a str>> {
    parent.get(target)?;
    let mut path = vec![target];
    let mut cur = target;
    while let Some(Some(p)) = parent.get(cur) {
        path.push(p);
        cur = p;
    }
    path.reverse();
    Some(path)
}

fn dfs<'a>(graph: &Graph<'a>, start: &'a str) -> Vec<&'a str> {
    let mut seen = HashSet::new();
    let mut order = Vec::new();
    let mut stack = vec![start];
    while let Some(node) = stack.pop() {
        if !seen.insert(node) {
            continue;
        }
        order.push(node);
        // Push in reverse so the first neighbor is handled first.
        for &next in graph.get(node).into_iter().flatten().rev() {
            if !seen.contains(next) {
                stack.push(next);
            }
        }
    }
    order
}

fn main() {
    let graph: Graph = HashMap::from([
        ("A", vec!["B", "C"]), ("B", vec!["A", "D", "E"]), ("C", vec!["A", "E", "F"]),
        ("D", vec!["B", "G"]), ("E", vec!["B", "C", "G", "H"]), ("F", vec!["C", "H"]),
        ("G", vec!["D", "E", "I"]), ("H", vec!["E", "F", "I"]), ("I", vec!["G", "H"]),
    ]);
    let (order, parent) = bfs(&graph, "A");
    println!("BFS: {:?}", order);
    println!("A to I: {:?}", shortest_path(&parent, "I"));
    println!("DFS: {:?}", dfs(&graph, "A"));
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

// BFS returns the visit order and a parent map for shortest paths.
func BFS(graph map[string][]string, start string) ([]string, map[string]string) {
	parent := map[string]string{start: ""}
	var order []string
	queue := []string{start}
	for len(queue) > 0 {
		node := queue[0]
		queue = queue[1:]
		order = append(order, node)
		for _, next := range graph[node] {
			if _, seen := parent[next]; !seen { // mark when discovered
				parent[next] = node
				queue = append(queue, next)
			}
		}
	}
	return order, parent
}

func ShortestPath(parent map[string]string, target string) []string {
	if _, ok := parent[target]; !ok {
		return nil // unreachable
	}
	var path []string
	for cur := target; cur != ""; cur = parent[cur] {
		path = append(path, cur)
	}
	slices.Reverse(path)
	return path
}

// DFS is iterative, so deep graphs cannot overflow the call stack.
func DFS(graph map[string][]string, start string) []string {
	seen := map[string]bool{}
	var order []string
	stack := []string{start}
	for len(stack) > 0 {
		node := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if seen[node] {
			continue
		}
		seen[node] = true
		order = append(order, node)
		nbrs := graph[node]
		for i := len(nbrs) - 1; i >= 0; i-- { // reverse keeps natural order
			if !seen[nbrs[i]] {
				stack = append(stack, nbrs[i])
			}
		}
	}
	return order
}

func main() {
	graph := map[string][]string{
		"A": {"B", "C"}, "B": {"A", "D", "E"}, "C": {"A", "E", "F"},
		"D": {"B", "G"}, "E": {"B", "C", "G", "H"}, "F": {"C", "H"},
		"G": {"D", "E", "I"}, "H": {"E", "F", "I"}, "I": {"G", "H"},
	}
	order, parent := BFS(graph, "A")
	fmt.Println("BFS:", order)
	fmt.Println("A to I:", ShortestPath(parent, "I"))
	fmt.Println("DFS:", DFS(graph, "A"))
}
```

</div>
</div>

### Mistakes that bite

- **Marking seen too late in BFS.** Mark a node when you enqueue it, not when you dequeue it. Otherwise the same node can sit in the queue many times.
- **Using a list as a queue.** In Python, `list.pop(0)` shifts every element and turns BFS into `O(V²)`. Use `collections.deque`. In Go, `queue = queue[1:]` is fine for small graphs but never frees the underlying array; for long-running searches use a ring buffer or reslice periodically.
- **Recursion depth.** Python's default recursion limit is 1,000. A recursive DFS on a 10,000-node chain will crash. Use the iterative version for anything that comes from user data.
- **Iterative DFS that is not quite DFS.** Marking nodes as seen when you push them (BFS-style) gives a valid traversal, but not true depth-first order. Algorithms that rely on DFS order, such as cycle detection and topological sort, need you to mark when you pop, as in the code above, or to use recursion.
- **Forgetting disconnected parts.** A single search only covers one connected component. Loop over every node if you need them all.

## Where they are used

### BFS uses

- **Shortest routes when every step costs the same.** Fewest moves in a puzzle, fewest hops in a network, degrees of separation on LinkedIn ("2nd-degree connection").
- **Web crawlers.** Crawling breadth-first from seed pages finds the important, well-linked pages early and lets you cap depth.
- **Garbage collectors.** Cheney's copying collector, used in many language runtimes for the young generation, walks live objects breadth-first using the destination space itself as the queue.
- **Network broadcast and peer discovery.** Flooding a message hop by hop is BFS on the network graph.

### DFS uses

- **Dependency ordering.** Build systems (Make, Bazel), package managers and spreadsheet recalculation use DFS-based [topological sort]({{ '/algorithms/graph/topological-sort/' | relative_url }}) to decide what to build first and to detect circular dependencies.
- **Cycle and deadlock detection.** A back edge in DFS means a cycle. Databases look for cycles in the "waits-for" graph to detect deadlocks.
- **Maze generation and solving, flood fill.** The paint bucket tool in an image editor is a DFS or BFS over neighboring pixels.
- **Compilers and analyzers.** Walking an abstract syntax tree, finding unreachable code, and computing strongly connected components (Tarjan's algorithm) are all DFS.

## Choosing between them

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Pick BFS when

- You want the shortest path by number of edges.
- The answer is probably close to the start.
- You need nodes grouped by distance (levels, rings, "within 2 hops").
- The graph may be infinite or huge and you need to cap the depth.

</div>
<div class="verdict-yes" markdown="1">
### Pick DFS when

- You need to detect cycles or order dependencies.
- You need to explore every path or backtrack (puzzles, permutations).
- The graph is wide but shallow and memory is tight.
- You need structural facts: components, bridges, strongly connected parts.

</div>
</div>

If you just need "is B reachable from A?" or "visit everything", either works. Pick whichever is easier to write correctly in your language, usually iterative DFS or BFS with a proper queue.

## Drawbacks

- **Neither handles weights.** If edges have different costs (road lengths, latency), BFS's "fewest edges" path is not the cheapest one. You need [Dijkstra]({{ '/algorithms/graph/dijkstra/' | relative_url }}).
- **Blind search.** Both explore without any sense of direction. On a map of a country, BFS from your house expands in every direction equally, even away from the destination.
- **Memory on big graphs.** BFS's frontier can be enormous on highly connected graphs, and both need a seen set as large as the reachable part of the graph.
- **DFS paths are arbitrary.** DFS finds *a* path, not a good one, and the result depends on neighbor order.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Cheapest path with non-negative weights | [Dijkstra][dijkstra] | BFS with a priority queue instead of a plain queue. |
| Shortest path when you know roughly where the goal is | A\* search | Adds a distance estimate so it explores toward the goal first. Used in games and map routing. |
| Shortest path with edge costs of only 0 or 1 | 0-1 BFS with a deque | Push 0-cost edges to the front and 1-cost edges to the back. Linear time. |
| Shortest path between two known points in a huge graph | Bidirectional BFS | Search from both ends and stop when they meet. Explores roughly the square root of the nodes. |
| DFS's low memory with BFS's shortest-path guarantee | Iterative deepening DFS | Run DFS with depth limit 1, 2, 3, … Used in game-tree search such as chess engines. |
| "Are these two in the same group?" asked many times while edges are added | [Union-Find][union-find] | Near-constant time per query without re-searching. |

## Check yourself

<details class="check">
<summary>Why does BFS find the shortest path in an unweighted graph, but DFS does not?</summary>
<p>BFS handles nodes in order of distance: everything at distance 1 leaves the queue before anything at distance 2. So the first time it reaches a node, it has used the fewest possible edges. DFS reaches nodes along whatever path it happens to be on, which can be long.</p>
</details>

<details class="check">
<summary>You replace the queue in BFS with a stack and change nothing else. What do you get?</summary>
<p>A depth-first-style traversal. It still visits every reachable node once, but in a diving order. (Because it marks nodes when pushing, the order differs slightly from recursive DFS.)</p>
</details>

<details class="check">
<summary>How would you count the islands in a grid of land and water cells?</summary>
<p>Loop over every cell. When you find land that has not been seen, increment the count and run BFS or DFS from it, marking every connected land cell as seen. Each search swallows exactly one island.</p>
</details>

[dijkstra]: <{{ '/algorithms/graph/dijkstra/' | relative_url }}>
[union-find]: <{{ '/data-structures/misc/union-find/' | relative_url }}>
