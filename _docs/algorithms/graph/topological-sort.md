---
title: Topological Sort
description: Put tasks in an order that respects every "this before that" rule. Two linear-time methods, Kahn's in-degree counting and depth-first finish order, and how both detect impossible, circular rules.
level: Intermediate
time: 16 min
prereqs:
  - /algorithms/graph/traversals-bfs-dfs/
  - /data-structures/graphs/
next:
  - /algorithms/graph/dijkstra/
  - /data-structures/misc/union-find/
---

## The problem

Some tasks have to happen before others. Shorts before trousers, trousers before shoes, socks before shoes. A library has to be compiled before the program that uses it. A course has prerequisites. A database migration that adds a column must run before the one that fills it.

Given a pile of these "A before B" rules, you want a single sequence that breaks none of them. That sequence is a **topological order**, and finding one is a topological sort. It's also how you find out that the rules are impossible: if A must come before B and B before A, no order exists, and you want to know which rules are to blame.

## Building the idea

### Step 1: Rules are arrows

Draw each task as a node and each rule "A before B" as an arrow from A to B. A topological order is a list of the nodes in which **every arrow points forward**.

Such an order exists exactly when the graph has no cycle. A directed graph without cycles is called a **DAG** (directed acyclic graph), and DAGs show up wherever there are dependencies.

### Step 2: Something must be able to go first

In a DAG, at least one node has no arrows coming into it (otherwise you could walk backwards along arrows forever, which means going round a cycle). Those nodes depend on nothing, so any of them can go first.

The number of arrows coming into a node is its **in-degree**. "Ready to go" means in-degree 0.

### Step 3: Place it, then update the rest (Kahn's algorithm)

Arthur Kahn's 1962 method turns Step 2 into a loop:

<div class="steps" markdown="1">

1. Count every node's in-degree. Put every node with in-degree 0 in a queue.
2. Take a node from the queue and append it to the output.
3. For each arrow leaving it, lower the target's in-degree by one. Anything that reaches 0 has nothing left blocking it, so add it to the queue.
4. Repeat until the queue is empty.

</div>

If every node made it into the output, that's your order. If some didn't, those nodes are all waiting on each other: they're in or behind a cycle. Kahn's algorithm reports cycles at no extra cost.

### Step 4: Or let depth-first search do it

[Depth-first search][bfs-dfs] gives a second method. When DFS finishes a node, it has already finished everything reachable from it, which is everything that has to come *after* it. So if you list nodes in the order they finish, every arrow points backwards. Reverse the list and every arrow points forward.

DFS also finds cycles: mark each node "in progress" while its call is running. Meeting an in-progress node along an arrow means you've walked in a circle back into your own call chain.

### Step 5: There are usually many valid orders

In the dressing example, socks, shorts, shirt and watch can go in any order among themselves. Both methods pick one, depending on the order they look at nodes. If you need a particular one, for example alphabetical among ready tasks, use a [priority queue][heap] instead of a plain queue in Kahn's algorithm.

Kahn's algorithm can also answer "what can run at the same time?" Process the queue in waves: everything ready now forms one wave, everything that becomes ready because of it forms the next. Each wave's tasks can run in parallel, and the number of waves is the shortest possible schedule length if every task takes one step.

### Step 6: The order is a tool, not just an answer

Once nodes are in topological order, you can process each node after everything it depends on. That makes many graph problems that are hard in general easy on a DAG: the longest path (the critical path of a project), shortest paths even with negative costs, and counting the number of distinct paths, all in one pass.

## Try it yourself

{% include viz.html type="topo-sort" %}

Worth trying:

1. Run **Kahn's algorithm** and watch the in-degree under each item tick down as its prerequisites are placed.
2. Switch to **Depth-first search**. The numbers show finishing order; the final order is those reversed. It's a different valid order from Kahn's.
3. Choose **With a cycle**, where someone added "jacket before shirt". Kahn's queue runs dry with four items left. DFS walks into a node that's still in progress and reports the loop.

## Operations and their cost

`V` nodes and `E` arrows, stored as an adjacency list:

| Method | Time | Extra space | Finds a cycle? |
| --- | --- | --- | --- |
| Kahn's (queue of ready nodes) | `O(V + E)` | `O(V)` | Yes, as leftover nodes |
| Kahn's with a priority queue | `O((V + E) log V)` | `O(V)` | Yes |
| DFS finish order | `O(V + E)` | `O(V)`, plus recursion depth | Yes, as a back edge, with the exact loop |

Both visit every node and every arrow once.

## Implementation

The dressing rules from the visual, sorted three ways (Kahn's, DFS, and parallel waves), then the same rules plus "jacket before shirt" to show both kinds of cycle report.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

ITEMS = ["shorts", "socks", "shirt", "pants", "tie", "shoes", "belt", "watch", "jacket"]
RULES = [("shorts", "pants"), ("shorts", "shoes"), ("socks", "shoes"),
         ("pants", "shoes"), ("pants", "belt"), ("shirt", "belt"),
         ("shirt", "tie"), ("tie", "jacket"), ("belt", "jacket")]


def build(items, rules):
    graph = {n: [] for n in items}  # every item, even ones with no rules
    for before, after in rules:
        graph[before].append(after)
    return graph


def in_degrees(graph):
    indeg = {n: 0 for n in graph}
    for u in graph:
        for v in graph[u]:
            indeg[v] += 1
    return indeg


def kahn(graph):
    """Returns (order, stuck). stuck is non-empty when there's a cycle."""
    indeg = in_degrees(graph)
    queue = deque(n for n in graph if indeg[n] == 0)
    order = []
    while queue:
        u = queue.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)
    return order, [n for n in graph if indeg[n] > 0]


def waves(graph):
    """Groups of tasks that can run at the same time."""
    indeg = in_degrees(graph)
    wave = [n for n in graph if indeg[n] == 0]
    out = []
    while wave:
        out.append(wave)
        nxt = []
        for u in wave:
            for v in graph[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    nxt.append(v)
        wave = nxt
    return out


def dfs_order(graph):
    """Reverse finishing order. Raises ValueError naming a cycle."""
    state, finished, stack = {}, [], []   # state: 1 in progress, 2 done

    def visit(u):
        state[u] = 1
        stack.append(u)
        for v in graph[u]:
            if state.get(v) == 1:
                loop = stack[stack.index(v):] + [v]
                raise ValueError("cycle: " + " -> ".join(loop))
            if v not in state:
                visit(v)
        state[u] = 2
        stack.pop()
        finished.append(u)

    for u in graph:
        if u not in state:
            visit(u)
    return finished[::-1]


def main():
    graph = build(ITEMS, RULES)
    print("kahn: ", " ".join(kahn(graph)[0]))
    print("dfs:  ", " ".join(dfs_order(graph)))
    print("waves:", " | ".join(" ".join(w) for w in waves(graph)))

    bad = build(ITEMS, RULES + [("jacket", "shirt")])
    order, stuck = kahn(bad)
    print(f"placed {len(order)} of {len(ITEMS)}, stuck:", " ".join(stuck))
    try:
        dfs_order(bad)
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, VecDeque};

const ITEMS: [&str; 9] = ["shorts", "socks", "shirt", "pants", "tie", "shoes", "belt", "watch", "jacket"];
const RULES: [(&str, &str); 9] = [
    ("shorts", "pants"), ("shorts", "shoes"), ("socks", "shoes"),
    ("pants", "shoes"), ("pants", "belt"), ("shirt", "belt"),
    ("shirt", "tie"), ("tie", "jacket"), ("belt", "jacket"),
];

/// Nodes are indexes into ITEMS; graph[u] lists the nodes that come after u.
fn build(rules: &[(&str, &str)]) -> Vec<Vec<usize>> {
    let id: HashMap<&str, usize> = ITEMS.iter().enumerate().map(|(i, &n)| (n, i)).collect();
    let mut graph = vec![Vec::new(); ITEMS.len()];
    for (before, after) in rules {
        graph[id[before]].push(id[after]);
    }
    graph
}

fn in_degrees(graph: &[Vec<usize>]) -> Vec<usize> {
    let mut indeg = vec![0; graph.len()];
    for vs in graph {
        for &v in vs {
            indeg[v] += 1;
        }
    }
    indeg
}

/// Returns (order, stuck). stuck is non-empty when there's a cycle.
fn kahn(graph: &[Vec<usize>]) -> (Vec<usize>, Vec<usize>) {
    let mut indeg = in_degrees(graph);
    let mut queue: VecDeque<usize> = (0..graph.len()).filter(|&n| indeg[n] == 0).collect();
    let mut order = Vec::new();
    while let Some(u) = queue.pop_front() {
        order.push(u);
        for &v in &graph[u] {
            indeg[v] -= 1;
            if indeg[v] == 0 {
                queue.push_back(v);
            }
        }
    }
    let stuck = (0..graph.len()).filter(|&n| indeg[n] > 0).collect();
    (order, stuck)
}

/// Groups of tasks that can run at the same time.
fn waves(graph: &[Vec<usize>]) -> Vec<Vec<usize>> {
    let mut indeg = in_degrees(graph);
    let mut wave: Vec<usize> = (0..graph.len()).filter(|&n| indeg[n] == 0).collect();
    let mut out = Vec::new();
    while !wave.is_empty() {
        let mut next = Vec::new();
        for &u in &wave {
            for &v in &graph[u] {
                indeg[v] -= 1;
                if indeg[v] == 0 {
                    next.push(v);
                }
            }
        }
        out.push(std::mem::replace(&mut wave, next));
    }
    out
}

/// Reverse finishing order, or the cycle that makes ordering impossible.
fn dfs_order(graph: &[Vec<usize>]) -> Result<Vec<usize>, Vec<usize>> {
    // state: 0 unvisited, 1 in progress, 2 done
    fn visit(u: usize, g: &[Vec<usize>], state: &mut [u8], stack: &mut Vec<usize>, finished: &mut Vec<usize>) -> Result<(), Vec<usize>> {
        state[u] = 1;
        stack.push(u);
        for &v in &g[u] {
            if state[v] == 1 {
                let start = stack.iter().position(|&x| x == v).unwrap();
                let mut cycle = stack[start..].to_vec();
                cycle.push(v);
                return Err(cycle);
            }
            if state[v] == 0 {
                visit(v, g, state, stack, finished)?;
            }
        }
        state[u] = 2;
        stack.pop();
        finished.push(u);
        Ok(())
    }
    let (mut state, mut stack, mut finished) = (vec![0u8; graph.len()], Vec::new(), Vec::new());
    for u in 0..graph.len() {
        if state[u] == 0 {
            visit(u, graph, &mut state, &mut stack, &mut finished)?;
        }
    }
    finished.reverse();
    Ok(finished)
}

fn names(ids: &[usize]) -> String {
    ids.iter().map(|&i| ITEMS[i]).collect::<Vec<_>>().join(" ")
}

fn main() {
    let graph = build(&RULES);
    println!("kahn:  {}", names(&kahn(&graph).0));
    println!("dfs:   {}", names(&dfs_order(&graph).unwrap()));
    let w: Vec<String> = waves(&graph).iter().map(|w| names(w)).collect();
    println!("waves: {}", w.join(" | "));

    let mut rules = RULES.to_vec();
    rules.push(("jacket", "shirt"));
    let bad = build(&rules);
    let (order, stuck) = kahn(&bad);
    println!("placed {} of {}, stuck: {}", order.len(), ITEMS.len(), names(&stuck));
    if let Err(cycle) = dfs_order(&bad) {
        println!("cycle: {}", names(&cycle).replace(' ', " -> "));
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

var items = []string{"shorts", "socks", "shirt", "pants", "tie", "shoes", "belt", "watch", "jacket"}
var rules = [][2]string{
	{"shorts", "pants"}, {"shorts", "shoes"}, {"socks", "shoes"},
	{"pants", "shoes"}, {"pants", "belt"}, {"shirt", "belt"},
	{"shirt", "tie"}, {"tie", "jacket"}, {"belt", "jacket"},
}

// Graph lists, for each item, the items that must come after it.
type Graph struct {
	nodes []string
	next  map[string][]string
}

func Build(nodes []string, rules [][2]string) Graph {
	g := Graph{nodes: nodes, next: map[string][]string{}}
	for _, r := range rules {
		g.next[r[0]] = append(g.next[r[0]], r[1])
	}
	return g
}

func (g Graph) inDegrees() map[string]int {
	indeg := map[string]int{}
	for _, u := range g.nodes {
		for _, v := range g.next[u] {
			indeg[v]++
		}
	}
	return indeg
}

// Kahn returns the order and the nodes left over (non-empty means a cycle).
func (g Graph) Kahn() (order, stuck []string) {
	indeg := g.inDegrees()
	var queue []string
	for _, n := range g.nodes {
		if indeg[n] == 0 {
			queue = append(queue, n)
		}
	}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		order = append(order, u)
		for _, v := range g.next[u] {
			indeg[v]--
			if indeg[v] == 0 {
				queue = append(queue, v)
			}
		}
	}
	for _, n := range g.nodes {
		if indeg[n] > 0 {
			stuck = append(stuck, n)
		}
	}
	return order, stuck
}

// Waves groups tasks that can run at the same time.
func (g Graph) Waves() [][]string {
	indeg := g.inDegrees()
	var wave []string
	for _, n := range g.nodes {
		if indeg[n] == 0 {
			wave = append(wave, n)
		}
	}
	var out [][]string
	for len(wave) > 0 {
		out = append(out, wave)
		var next []string
		for _, u := range wave {
			for _, v := range g.next[u] {
				indeg[v]--
				if indeg[v] == 0 {
					next = append(next, v)
				}
			}
		}
		wave = next
	}
	return out
}

// DFSOrder returns the reverse finishing order, or an error naming a cycle.
func (g Graph) DFSOrder() ([]string, error) {
	state := map[string]int{} // 1 in progress, 2 done
	var finished, stack []string
	var visit func(u string) error
	visit = func(u string) error {
		state[u] = 1
		stack = append(stack, u)
		for _, v := range g.next[u] {
			if state[v] == 1 {
				for i, s := range stack {
					if s == v {
						loop := append(append([]string{}, stack[i:]...), v)
						return fmt.Errorf("cycle: %s", strings.Join(loop, " -> "))
					}
				}
			}
			if state[v] == 0 {
				if err := visit(v); err != nil {
					return err
				}
			}
		}
		state[u] = 2
		stack = stack[:len(stack)-1]
		finished = append(finished, u)
		return nil
	}
	for _, u := range g.nodes {
		if state[u] == 0 {
			if err := visit(u); err != nil {
				return nil, err
			}
		}
	}
	for i, j := 0, len(finished)-1; i < j; i, j = i+1, j-1 {
		finished[i], finished[j] = finished[j], finished[i]
	}
	return finished, nil
}

func main() {
	g := Build(items, rules)
	order, _ := g.Kahn()
	fmt.Println("kahn: ", strings.Join(order, " "))
	dfs, _ := g.DFSOrder()
	fmt.Println("dfs:  ", strings.Join(dfs, " "))
	var ws []string
	for _, w := range g.Waves() {
		ws = append(ws, strings.Join(w, " "))
	}
	fmt.Println("waves:", strings.Join(ws, " | "))

	bad := Build(items, append(append([][2]string{}, rules...), [2]string{"jacket", "shirt"}))
	order, stuck := bad.Kahn()
	fmt.Printf("placed %d of %d, stuck: %s\n", len(order), len(items), strings.Join(stuck, " "))
	if _, err := bad.DFSOrder(); err != nil {
		fmt.Println(err)
	}
}
```

</div>
</div>

All three print:

```text
kahn:  shorts socks shirt watch pants tie shoes belt jacket
dfs:   watch shirt tie socks shorts pants belt jacket shoes
waves: shorts socks shirt watch | pants tie | shoes belt | jacket
placed 5 of 9, stuck: shirt tie belt jacket
cycle: belt -> jacket -> shirt -> belt
```

The two methods give different orders, and both are correct: check any rule, and its first item comes earlier in both lists.

### Mistakes that bite

- **Getting the arrow direction backwards.** "A depends on B" means B comes first, so the arrow goes from B to A. Mixing up "depends on" and "comes before" produces a perfectly reversed order that looks plausible.
- **Dropping items that have no rules.** The watch has no rules at all. If the graph is built only from the rules list, it never appears in the output. Add every item as a node first.
- **Ignoring an incomplete result.** Kahn's algorithm doesn't throw on a cycle; it just returns fewer nodes. Always compare the output length with the number of nodes.
- **Using a plain visited set for DFS cycle detection.** A node that's already *finished* is fine to meet again (two paths can lead to the same place). Only a node that's still *in progress* means a cycle, so you need three states, not two.
- **Deep recursion.** The DFS version recurses as deep as the longest dependency chain. For very long chains, use Kahn's algorithm or an explicit stack.

## Where it is used

- **Build systems.** Make, Ninja and Bazel model targets and their inputs as a DAG and build in topological order, running independent targets in parallel. "Circular dependency" errors are the cycle check.
- **Package managers.** npm, pip, apt and Cargo install dependencies before the packages that need them, and report dependency cycles.
- **Spreadsheets.** When a cell changes, the spreadsheet recalculates the formulas that depend on it in an order where every input is updated before the cells that use it. A circular reference warning is a cycle report.
- **Workflow schedulers.** Apache Airflow and similar tools describe pipelines as DAGs of tasks and run each task once everything upstream of it has succeeded.
- **Compilers and module loaders.** Deciding the order to initialize modules, resolve imports, or run passes that depend on each other.
- **Project planning.** The critical path method finds the longest chain through a task DAG, the minimum time the whole project can take, using a pass in topological order.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- You have tasks with "before" or "depends on" rules and need a valid sequence.
- You need to detect circular dependencies and say which items are involved.
- You want to run a dynamic-programming pass over a DAG: longest path, path counting, shortest paths with negative costs.
- You need to know which tasks can run in parallel.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- The graph is undirected. "Before" needs a direction.
- The rules change constantly and you need the order kept up to date after each change. Re-sorting from scratch each time is `O(V + E)`; incremental algorithms exist for that case.
- Tasks have durations and limited workers. A topological order is a starting point, but scheduling with resources is a harder optimization problem.

</div>
</div>

## Drawbacks

- **Only for DAGs.** With a cycle there's no answer, only a report.
- **Order isn't unique.** Two runs over the same rules in a different input order can give different (equally valid) results, which can surprise people expecting reproducible builds. Sort ties explicitly if that matters.
- **All-or-nothing.** It needs the whole graph up front. Adding one rule can change the position of many items.
- **No notion of cost.** It says what order is allowed, not which allowed order is fastest. That needs extra work on top, such as the critical-path pass.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Shortest routes with costs, cycles allowed | [Dijkstra's algorithm][dijkstra] | Topological order only exists without cycles. |
| A specific order among equally valid ones | Kahn's algorithm with a [priority queue][heap] | Always picks, say, the smallest ready item. |
| Which items are mutually dependent, not just whether a cycle exists | Strongly connected components (Tarjan's or Kosaraju's algorithm) | Groups every cycle into one component; the components then form a DAG. |
| Only "is everything connected?" | [Union-find][union-find] or [BFS][bfs-dfs] | Direction and order don't matter for that question. |

## Check yourself

<details class="check">
<summary>Rules: A before B, A before C, B before D, C before D. List every valid order.</summary>
<p>A, B, C, D and A, C, B, D. A must be first and D last; B and C can go either way.</p>
</details>

<details class="check">
<summary>Kahn's algorithm finishes with 7 of 10 nodes in the output. What do you know about the other 3?</summary>
<p>None of them ever reached in-degree 0, so each one waits on something that never got placed. There's at least one cycle among them, though some of the three may just be stuck behind a cycle rather than part of it.</p>
</details>

<details class="check">
<summary>Why is DFS finishing order reversed, rather than used directly?</summary>
<p>A node finishes only after everything reachable from it has finished, so everything that must come after a node finishes before it. The finishing list has every arrow pointing backwards; reversing it makes every arrow point forward.</p>
</details>

<details class="check">
<summary>In DFS cycle detection, why isn't meeting an already-visited node enough to declare a cycle?</summary>
<p>In a DAG two different paths can lead to the same node, like shorts → shoes and socks → shoes. Meeting a node that's already finished is normal. Only meeting one that's still in progress, part of the current call chain, closes a loop.</p>
</details>

[bfs-dfs]: <{{ '/algorithms/graph/traversals-bfs-dfs/' | relative_url }}>
[heap]: <{{ '/data-structures/trees/heaps/' | relative_url }}>
[dijkstra]: <{{ '/algorithms/graph/dijkstra/' | relative_url }}>
[union-find]: <{{ '/data-structures/misc/union-find/' | relative_url }}>
