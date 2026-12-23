---
title: Breadth-First and Depth-First Search
description: Two ways to explore a network. The first one spreads like a wave and finds the shortest way. The second one follows a single path to its end. The main difference is who comes next.
level: Beginner
time: 40 min
prereqs:
  - /data-structures/graphs/
  - /data-structures/lists/stack/
  - /algorithms/tree/traversals/
next:
  - /algorithms/graph/topological-sort/
  - /algorithms/graph/dijkstra/
---

## The problem

Nine underground stations, and the lines between them:

```text
A–B   A–C   B–D   B–E   C–E   C–F   D–G   E–G   E–H   F–H   G–I   H–I
```

You are at A. Which stations can you reach at all? And how do you get to I with as few stops as possible?

A thing like this, places with connections between them, is called a **graph**. The places are *nodes*, and the connections are *edges*. A tree is a graph, too, but a tame one: there is exactly one way to each node. Here there are several ways to G. And there are circles: A, B, E, C and back to A. Whoever simply goes on and on may never come out.

## Building the idea

### Step 1: Three groups

At each moment, every station belongs to one of three groups:

- **unknown**: nobody has seen it,
- **waiting**: we know that it exists, but we have not looked around there,
- **done**: we have been there and have looked at all of its neighbours.

At the beginning, only A is waiting. Then the same thing happens again and again:

> Take one of those that are waiting. Look at its neighbours. Whoever is unknown is now waiting as well.

If nobody is waiting any more, everything that can be reached has been found. That is all. Circles are no problem, since a station that is known is never added again.

One question was left open: **which one** of those waiting do you take?

### Step 2: The one that has waited longest

Take the one that came first, so use a [queue](/data-structures/lists/linked-list/circular-ring-buffer/).

```text
    done                waiting
                        A
    A                   B C
    A B                 C D E
    A B C               D E F
    A B C D             E F G
```

First come all with distance 1 (B, C), then all with distance 2 (D, E, F), then distance 3 (G, H), and last I. The search spreads like a **wave** in water. This is **breadth-first search**, BFS for short.

### Step 3: Why this gives the shortest way

In the queue, there are never more than two distances at the same time: those of the present ring, and behind them those of the next one. So a station is always reached first from the nearest possible one. A shorter way that is discovered later cannot exist. All stations nearer to the start have had their turn already.

So remember for each station **from where it was reached first**. For I, that was G. For G, it was D. For D, B. For B, A. Read backwards, this is the shortest way: A, B, D, G, I.

### Step 4: The one that came last

Take the one that came last, so use a [stack](/data-structures/lists/stack/). Then you go from A to B, from there to D, then to G, and always further, as long as there is something new. (After A, both B and C are waiting. We put C in first, and B on top of it. That is why B comes first.) Only at a dead end do you go back to the last place where something was left over. This is **depth-first search**, DFS. It is how a person would explore a maze with a thread in their hand.

As a recursion, you do not even see the stack: *visit each neighbour that you have not visited yet*. The call stack does the rest.

DFS does **not** find the shortest way. But it knows something else. At each moment, it stands at the end of one single path, and it is finished with a node only when everything behind it is finished. That is why it finds circles and orders. Take circles. On the path A, B, D, G, E, the search looks at the neighbours of E and finds B. It knows B already, and it did not come from there. So B is further up on its own path, and the circle is closed: B, D, G, E and back to B. You will meet depth-first search again on [the next page](/algorithms/graph/topological-sort/).

### Step 5: How do you store a graph?

Usually as a list of neighbours for each node: `B: A, D, E`. The page about [graphs](/data-structures/graphs/) explains this form and its rivals.

Often, you do not have to store it at all. In a maze, the neighbours of a field are simply above, below, left and right. In a puzzle, they are all positions after one move. You work them out when you need them.

This is the most important insight here. A graph does not have to be a map. **Whenever there are states and steps between them, it is a graph**, and everything on this page works.

## What people get wrong

- **"I mark a node when I take it out."** Mark it when you **put it in**. Otherwise it is put in several times, by everybody who sees it in the meantime. In an empty field of 10 × 10 places, the queue then gets 184,755 entries instead of 100.
- **"BFS finds the shortest way."** The one with the fewest **steps**. If the edges have different lengths, you need [Dijkstra](/algorithms/graph/dijkstra/).
- **"DFS finds a way, so it is probably a good one."** It can be the longest one that exists.
- **"The start reaches everybody."** Not if the graph has several parts. Then you have to start again at someone who is still unknown.
- **"`if x in list` is good enough for *seen*."** In a list, the search gets slower and slower. Take a set or an array.

## Try it yourself

{% include viz.html type="graph-traversal" %}

1. Run **Breadth-first (queue)** on **Small network**. Which distances are in the queue at the same time?
2. Run **Depth-first (recursion)** on the same graph. At which point does it go back for the first time?
3. Choose **Two separate islands**. Who is never visited?
4. Choose **Tree-shaped**. Which of the [orders of a tree](/algorithms/tree/traversals/) do you recognise?

## Operations and their cost

`n` nodes, `m` edges.

| | Time | Memory |
| --- | --- | --- |
| Breadth first | `O(n + m)` | `O(n)`: the widest ring |
| Depth first | `O(n + m)` | `O(n)`: the longest path |
| The same, with a [matrix](/data-structures/graphs/) | `O(n²)` | `O(n²)` |
| Read out the shortest way | `O(length)` | |

Every node is taken out once, and every edge is looked at twice, once from each end. So `O(n + m)`. That is as fast as reading in the graph. If you have a large graph and a question about it, always think first about whether one of these two searches answers it.

## Build it by hand

### Build 1: The wave

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

Graph = dict[str, list[str]]




def undirected(edges: str) -> Graph:
    graph: Graph = {}
    for a, b in edges.split():
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    return {node: sorted(graph[node]) for node in sorted(graph)}

def breadth_first(graph: Graph, start: str) -> dict[str, str | None]:
    """All places that can be reached. For each one: from where was it reached first?"""
    came_from: dict[str, str | None] = {start: None}
    waiting = deque([start])
    while waiting:
        here = waiting.popleft()  # the one that has waited longest
        for there in graph[here]:
            if there not in came_from:
                came_from[there] = here  # mark it now, and not when it is taken out
                waiting.append(there)
    return came_from
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Graph = BTreeMap<char, Vec<char>>;

fn undirected(edges: &str) -> Graph {
    let mut graph = Graph::new();
    for edge in edges.split(' ') {
        let (a, b) = (edge.chars().next().unwrap(), edge.chars().last().unwrap());
        graph.entry(a).or_default().push(b);
        graph.entry(b).or_default().push(a);
    }
    graph.values_mut().for_each(|list| list.sort());
    graph
}

/// All places that can be reached, in this order, and for each one: from where?
fn breadth_first(graph: &Graph, start: char) -> (Vec<char>, BTreeMap<char, Option<char>>) {
    let mut came_from = BTreeMap::from([(start, None)]);
    let (mut order, mut waiting) = (Vec::new(), VecDeque::from([start]));
    while let Some(here) = waiting.pop_front() {
        order.push(here); // the one that has waited longest
        for &there in &graph[&here] {
            if !came_from.contains_key(&there) {
                came_from.insert(there, Some(here)); // mark it now, and not when it is taken out
                waiting.push_back(there);
            }
        }
    }
    (order, came_from)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Graph map[string][]string

func undirected(edges string) Graph {
	graph := Graph{}
	for _, edge := range strings.Fields(edges) {
		a, b := edge[:1], edge[1:]
		graph[a] = append(graph[a], b)
		graph[b] = append(graph[b], a)
	}
	for _, list := range graph {
		slices.Sort(list)
	}
	return graph
}

// breadthFirst: all places that can be reached, in this order, and for each one: from where?
func breadthFirst(graph Graph, start string) (order []string, cameFrom map[string]string) {
	cameFrom = map[string]string{start: ""}
	order = []string{start} // also the queue: whoever has not had a turn is waiting
	for turn := 0; turn < len(order); turn++ {
		here := order[turn] // the one that has waited longest
		for _, there := range graph[here] {
			if _, seen := cameFrom[there]; !seen {
				cameFrom[there] = here // mark it now, and not when it has its turn
				order = append(order, there)
			}
		}
	}
	return order, cameFrom
}
```

</div>
</div>

`undirected` makes the lists of neighbours out of the text `"AB AC BD"`, and sorts them. The search itself begins below it.

`came_from` has two jobs. It is the list of all known stations, and it is the way back.

### Build 2: Read out the way

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def route(came_from: dict[str, str | None], goal: str) -> list[str]:
    way, here = [], goal if goal in came_from else None
    while here is not None:
        way.append(here)
        here = came_from[here]
    return way[::-1]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn route(came_from: &BTreeMap<char, Option<char>>, goal: char) -> Vec<char> {
    let first = Some(goal).filter(|goal| came_from.contains_key(goal));
    let mut way: Vec<char> = std::iter::successors(first, |here| came_from[here]).collect();
    way.reverse();
    way
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func route(cameFrom map[string]string, goal string) (way []string) {
	if _, reached := cameFrom[goal]; !reached {
		return nil
	}
	for here := goal; here != ""; here = cameFrom[here] {
		way = append(way, here)
	}
	slices.Reverse(way)
	return way
}
```

</div>
</div>

From the goal backwards, until there is no predecessor. Then turn it round. If the goal is not in it at all, there is no way.

### Build 3: Into the depth

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def depth_first(graph: Graph, start: str) -> list[str]:
    seen: list[str] = []

    def visit(here: str) -> None:
        seen.append(here)
        for there in graph[here]:
            if there not in seen:  # a list, to keep the order. For large graphs, use a set
                visit(there)

    visit(start)
    return seen
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn depth_first(graph: &Graph, here: char, seen: &mut Vec<char>) {
    seen.push(here);
    for &there in &graph[&here] {
        if !seen.contains(&there) {
            depth_first(graph, there, seen); // a Vec, to keep the order. For large graphs, use a set
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func depthFirst(graph Graph, start string) (seen []string) {
	var visit func(here string)
	visit = func(here string) {
		seen = append(seen, here)
		for _, there := range graph[here] {
			if !slices.Contains(seen, there) { // a slice, to keep the order. For large graphs, use a map
				visit(there)
			}
		}
	}
	visit(start)
	return seen
}
```

</div>
</div>

### Build 4: Without recursion

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def depth_first_with_stack(graph: Graph, start: str) -> list[str]:
    """The same order without recursion, for graphs of any depth."""
    order: list[str] = []
    seen, waiting = set(), [start]
    while waiting:
        here = waiting.pop()  # the one that came last
        if here in seen:
            continue
        seen.add(here)
        order.append(here)
        waiting.extend(there for there in reversed(graph[here]) if there not in seen)
    return order
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The same order without recursion, for graphs of any depth.
fn depth_first_with_stack(graph: &Graph, start: char) -> Vec<char> {
    let (mut order, mut seen, mut waiting) = (Vec::new(), HashSet::new(), vec![start]);
    while let Some(here) = waiting.pop() {
        if !seen.insert(here) {
            continue; // the one that came last, but it was seen in the meantime
        }
        order.push(here);
        waiting.extend(
            graph[&here]
                .iter()
                .rev()
                .filter(|there| !seen.contains(there)),
        );
    }
    order
}

fn show(places: &[char]) -> String {
    places
        .iter()
        .map(char::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// depthFirstWithStack: the same order without recursion, for graphs of any depth.
func depthFirstWithStack(graph Graph, start string) (order []string) {
	seen, waiting := map[string]bool{}, []string{start}
	for len(waiting) > 0 {
		here := waiting[len(waiting)-1] // the one that came last
		waiting = waiting[:len(waiting)-1]
		if seen[here] {
			continue
		}
		seen[here] = true
		order = append(order, here)
		for _, there := range slices.Backward(graph[here]) {
			if !seen[there] {
				waiting = append(waiting, there)
			}
		}
	}
	return order
}
```

</div>
</div>

There are two differences from the queue. The neighbours are put in **from the back**, so that the first one lies on top. And a node is marked only when it is **taken out**, although that was forbidden above. Here it has to be so: if a node is discovered a second time further down, it should come now, and not at its old place. In exchange, some lie on the stack several times and are thrown away with `continue`.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
graph = undirected("AB AC BD BE CE CF DG EG EH FH GI HI")
came_from = breadth_first(graph, "A")
print("breadth first:", *came_from)
print("steps from A:", *(f"{node}{len(route(came_from, node)) - 1}" for node in graph))
print("shortest way to I:", *route(came_from, "I"))
print("depth first:", *depth_first(graph, "A"))
assert depth_first(graph, "A") == depth_first_with_stack(graph, "A")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let graph = undirected("AB AC BD BE CE CF DG EG EH FH GI HI");
let (order, came_from) = breadth_first(&graph, 'A');
println!("breadth first: {}", show(&order));
let steps = graph
    .keys()
    .map(|&node| format!("{node}{}", route(&came_from, node).len() - 1));
println!("steps from A: {}", steps.collect::<Vec<_>>().join(" "));
println!("shortest way to I: {}", show(&route(&came_from, 'I')));
let mut seen = Vec::new();
depth_first(&graph, 'A', &mut seen);
println!("depth first: {}", show(&seen));
assert_eq!(seen, depth_first_with_stack(&graph, 'A'));
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
graph := undirected("AB AC BD BE CE CF DG EG EH FH GI HI")
order, cameFrom := breadthFirst(graph, "A")
fmt.Println("breadth first:", strings.Join(order, " "))
fmt.Print("steps from A:")
for _, node := range slices.Sorted(maps.Keys(graph)) {
	fmt.Print(" ", node, len(route(cameFrom, node))-1)
}
fmt.Println()
fmt.Println("shortest way to I:", strings.Join(route(cameFrom, "I"), " "))
seen := depthFirst(graph, "A")
fmt.Println("depth first:", strings.Join(seen, " "))
if !slices.Equal(seen, depthFirstWithStack(graph, "A")) {
	panic("wrong")
}
```

</div>
</div>

```text
breadth first: A B C D E F G H I
steps from A: A0 B1 C1 D2 E2 F2 G3 H3 I4
shortest way to I: A B D G I
depth first: A B D G E C F H I
```

**Break it on purpose.**

**Break 1: a stack in the wave.** In Build 1, take the one that came last, with `pop()`.

```text
breadth first: A B C E F H I G D
steps from A: A0 B1 C1 D6 E2 F2 G5 H3 I4
shortest way to I: A C F H I
```

All nine are still found, and even the way to I has the right length, by luck. But D is only 2 steps from A, and now it says 6. Whoever only tests whether *everything* was found does not notice anything.

**Break 2: do not remember who has been seen.** Take out the `if` in Build 1. The program no longer ends: A puts in B, B puts in A, A puts in B. In a tree, that would not have happened, if you only go downwards. That is the difference between a tree and a graph.

**Break 3: stop too early.** In Build 1, let each node look at its first two neighbours only.

```text
steps from A: A0 B1 C1 D2 E2 F-1 G3 H-1 I-1
shortest way to I:
```

(−1 means: no way.) If a node only looks at its first two neighbours, C never tells anyone about F, and E never mentions G or H. In real programs, this happens when an edge was entered in only one direction.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

Graph = dict[str, list[str]]


def undirected(edges: str) -> Graph:
    graph: Graph = {}
    for a, b in edges.split():
        graph.setdefault(a, []).append(b)
        graph.setdefault(b, []).append(a)
    return {node: sorted(graph[node]) for node in sorted(graph)}


def breadth_first(graph: Graph, start: str) -> dict[str, str | None]:
    """All places that can be reached. For each one: from where was it reached first?"""
    came_from: dict[str, str | None] = {start: None}
    waiting = deque([start])
    while waiting:
        here = waiting.popleft()  # the one that has waited longest
        for there in graph[here]:
            if there not in came_from:
                came_from[there] = here  # mark it now, and not when it is taken out
                waiting.append(there)
    return came_from


def route(came_from: dict[str, str | None], goal: str) -> list[str]:
    way, here = [], goal if goal in came_from else None
    while here is not None:
        way.append(here)
        here = came_from[here]
    return way[::-1]


def depth_first(graph: Graph, start: str) -> list[str]:
    seen: list[str] = []

    def visit(here: str) -> None:
        seen.append(here)
        for there in graph[here]:
            if there not in seen:  # a list, to keep the order. For large graphs, use a set
                visit(there)

    visit(start)
    return seen


def depth_first_with_stack(graph: Graph, start: str) -> list[str]:
    """The same order without recursion, for graphs of any depth."""
    order: list[str] = []
    seen, waiting = set(), [start]
    while waiting:
        here = waiting.pop()  # the one that came last
        if here in seen:
            continue
        seen.add(here)
        order.append(here)
        waiting.extend(there for there in reversed(graph[here]) if there not in seen)
    return order


if __name__ == "__main__":
    graph = undirected("AB AC BD BE CE CF DG EG EH FH GI HI")
    came_from = breadth_first(graph, "A")
    print("breadth first:", *came_from)
    print("steps from A:", *(f"{node}{len(route(came_from, node)) - 1}" for node in graph))
    print("shortest way to I:", *route(came_from, "I"))
    print("depth first:", *depth_first(graph, "A"))
    assert depth_first(graph, "A") == depth_first_with_stack(graph, "A")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, HashSet, VecDeque};

type Graph = BTreeMap<char, Vec<char>>;

fn undirected(edges: &str) -> Graph {
    let mut graph = Graph::new();
    for edge in edges.split(' ') {
        let (a, b) = (edge.chars().next().unwrap(), edge.chars().last().unwrap());
        graph.entry(a).or_default().push(b);
        graph.entry(b).or_default().push(a);
    }
    graph.values_mut().for_each(|list| list.sort());
    graph
}

/// All places that can be reached, in this order, and for each one: from where?
fn breadth_first(graph: &Graph, start: char) -> (Vec<char>, BTreeMap<char, Option<char>>) {
    let mut came_from = BTreeMap::from([(start, None)]);
    let (mut order, mut waiting) = (Vec::new(), VecDeque::from([start]));
    while let Some(here) = waiting.pop_front() {
        order.push(here); // the one that has waited longest
        for &there in &graph[&here] {
            if !came_from.contains_key(&there) {
                came_from.insert(there, Some(here)); // mark it now, and not when it is taken out
                waiting.push_back(there);
            }
        }
    }
    (order, came_from)
}

fn route(came_from: &BTreeMap<char, Option<char>>, goal: char) -> Vec<char> {
    let first = Some(goal).filter(|goal| came_from.contains_key(goal));
    let mut way: Vec<char> = std::iter::successors(first, |here| came_from[here]).collect();
    way.reverse();
    way
}

fn depth_first(graph: &Graph, here: char, seen: &mut Vec<char>) {
    seen.push(here);
    for &there in &graph[&here] {
        if !seen.contains(&there) {
            depth_first(graph, there, seen); // a Vec, to keep the order. For large graphs, use a set
        }
    }
}

/// The same order without recursion, for graphs of any depth.
fn depth_first_with_stack(graph: &Graph, start: char) -> Vec<char> {
    let (mut order, mut seen, mut waiting) = (Vec::new(), HashSet::new(), vec![start]);
    while let Some(here) = waiting.pop() {
        if !seen.insert(here) {
            continue; // the one that came last, but it was seen in the meantime
        }
        order.push(here);
        waiting.extend(
            graph[&here]
                .iter()
                .rev()
                .filter(|there| !seen.contains(there)),
        );
    }
    order
}

fn show(places: &[char]) -> String {
    places
        .iter()
        .map(char::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}

fn main() {
    let graph = undirected("AB AC BD BE CE CF DG EG EH FH GI HI");
    let (order, came_from) = breadth_first(&graph, 'A');
    println!("breadth first: {}", show(&order));
    let steps = graph
        .keys()
        .map(|&node| format!("{node}{}", route(&came_from, node).len() - 1));
    println!("steps from A: {}", steps.collect::<Vec<_>>().join(" "));
    println!("shortest way to I: {}", show(&route(&came_from, 'I')));
    let mut seen = Vec::new();
    depth_first(&graph, 'A', &mut seen);
    println!("depth first: {}", show(&seen));
    assert_eq!(seen, depth_first_with_stack(&graph, 'A'));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"maps"
	"slices"
	"strings"
)

type Graph map[string][]string

func undirected(edges string) Graph {
	graph := Graph{}
	for _, edge := range strings.Fields(edges) {
		a, b := edge[:1], edge[1:]
		graph[a] = append(graph[a], b)
		graph[b] = append(graph[b], a)
	}
	for _, list := range graph {
		slices.Sort(list)
	}
	return graph
}

// breadthFirst: all places that can be reached, in this order, and for each one: from where?
func breadthFirst(graph Graph, start string) (order []string, cameFrom map[string]string) {
	cameFrom = map[string]string{start: ""}
	order = []string{start} // also the queue: whoever has not had a turn is waiting
	for turn := 0; turn < len(order); turn++ {
		here := order[turn] // the one that has waited longest
		for _, there := range graph[here] {
			if _, seen := cameFrom[there]; !seen {
				cameFrom[there] = here // mark it now, and not when it has its turn
				order = append(order, there)
			}
		}
	}
	return order, cameFrom
}

func route(cameFrom map[string]string, goal string) (way []string) {
	if _, reached := cameFrom[goal]; !reached {
		return nil
	}
	for here := goal; here != ""; here = cameFrom[here] {
		way = append(way, here)
	}
	slices.Reverse(way)
	return way
}

func depthFirst(graph Graph, start string) (seen []string) {
	var visit func(here string)
	visit = func(here string) {
		seen = append(seen, here)
		for _, there := range graph[here] {
			if !slices.Contains(seen, there) { // a slice, to keep the order. For large graphs, use a map
				visit(there)
			}
		}
	}
	visit(start)
	return seen
}

// depthFirstWithStack: the same order without recursion, for graphs of any depth.
func depthFirstWithStack(graph Graph, start string) (order []string) {
	seen, waiting := map[string]bool{}, []string{start}
	for len(waiting) > 0 {
		here := waiting[len(waiting)-1] // the one that came last
		waiting = waiting[:len(waiting)-1]
		if seen[here] {
			continue
		}
		seen[here] = true
		order = append(order, here)
		for _, there := range slices.Backward(graph[here]) {
			if !seen[there] {
				waiting = append(waiting, there)
			}
		}
	}
	return order
}

func main() {
	graph := undirected("AB AC BD BE CE CF DG EG EH FH GI HI")
	order, cameFrom := breadthFirst(graph, "A")
	fmt.Println("breadth first:", strings.Join(order, " "))
	fmt.Print("steps from A:")
	for _, node := range slices.Sorted(maps.Keys(graph)) {
		fmt.Print(" ", node, len(route(cameFrom, node))-1)
	}
	fmt.Println()
	fmt.Println("shortest way to I:", strings.Join(route(cameFrom, "I"), " "))
	seen := depthFirst(graph, "A")
	fmt.Println("depth first:", strings.Join(seen, " "))
	if !slices.Equal(seen, depthFirstWithStack(graph, "A")) {
		panic("wrong")
	}
}
```

</div>
</div>

In Rust, the nodes are single letters. In real programs, you number them from 0, and keep everything in vectors. That is faster in all three languages.

## In your standard library

None of the three has a graph. What you need is there: a map or a list of lists for the neighbours, and `collections.deque`, `VecDeque` or a slice for the queue.

Ready-made libraries are `networkx` in Python, `petgraph` in Rust and `gonum/graph` in Go. For a single BFS, they are not worth it. The program is shorter than the documentation.

## Put it to work

### Out of the maze

*Find the shortest way from S to E.*

Each field that is not a wall is a node. Its neighbours are the four fields next to it. Nobody builds this graph. The four neighbours are worked out with `y ± 1` and `x ± 1`.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

MAZE = """
#############
#S..#.......#
#.#.#.#####.#
#.#...#...#.#
#.#####.#.#.#
#.......#E..#
#############
"""


def shortest(maze: list[str]) -> list[tuple[int, int]]:
    """From S to E. The neighbours of a place are worked out, and never stored."""
    spots = {letter: (y, x) for y, row in enumerate(maze) for x, letter in enumerate(row)}
    came_from = {spots["S"]: spots["S"]}
    waiting = deque([spots["S"]])
    while waiting:
        y, x = here = waiting.popleft()
        if here == spots["E"]:
            break
        for there in [(y - 1, x), (y, x - 1), (y, x + 1), (y + 1, x)]:
            if maze[there[0]][there[1]] != "#" and there not in came_from:
                came_from[there] = here
                waiting.append(there)
    way = [spots["E"]]
    while way[-1] != spots["S"]:
        way.append(came_from[way[-1]])
    return way[::-1]


if __name__ == "__main__":
    maze = MAZE.split()
    way = shortest(maze)
    for y, row in enumerate(maze):
        print("".join("o" if (y, x) in way[1:-1] else letter for x, letter in enumerate(row)))
    print(len(way) - 1, "steps")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, VecDeque};

const MAZE: [&[u8]; 7] = [
    b"#############",
    b"#S..#.......#",
    b"#.#.#.#####.#",
    b"#.#...#...#.#",
    b"#.#####.#.#.#",
    b"#.......#E..#",
    b"#############",
];

type Spot = (usize, usize);

fn find(letter: u8) -> Spot {
    let all = MAZE.iter().enumerate();
    all.filter_map(|(y, row)| Some((y, row.iter().position(|&b| b == letter)?)))
        .next()
        .unwrap()
}

/// From S to E. The neighbours of a place are worked out, and never stored.
fn shortest() -> Vec<Spot> {
    let (start, goal) = (find(b'S'), find(b'E'));
    let mut came_from = HashMap::from([(start, start)]);
    let mut waiting = VecDeque::from([start]);
    while let Some(here) = waiting.pop_front() {
        if here == goal {
            break;
        }
        let (y, x) = here;
        for there in [(y - 1, x), (y, x - 1), (y, x + 1), (y + 1, x)] {
            if MAZE[there.0][there.1] != b'#' && !came_from.contains_key(&there) {
                came_from.insert(there, here);
                waiting.push_back(there);
            }
        }
    }
    let mut way = vec![goal];
    while way[way.len() - 1] != start {
        way.push(came_from[&way[way.len() - 1]]);
    }
    way.reverse();
    way
}

fn main() {
    let way = shortest();
    let mut picture = MAZE.map(|row| row.to_vec());
    for &(y, x) in &way[1..way.len() - 1] {
        picture[y][x] = b'o';
    }
    for row in &picture {
        println!("{}", String::from_utf8_lossy(row));
    }
    println!("{} steps", way.len() - 1);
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

const maze = `
#############
#S..#.......#
#.#.#.#####.#
#.#...#...#.#
#.#####.#.#.#
#.......#E..#
#############
`

type Spot struct{ y, x int }

func find(rows []string, letter string) Spot {
	y := slices.IndexFunc(rows, func(row string) bool { return strings.Contains(row, letter) })
	return Spot{y, strings.Index(rows[y], letter)}
}

// shortest: from S to E. The neighbours of a place are worked out, and never stored.
func shortest(rows []string) []Spot {
	start, goal := find(rows, "S"), find(rows, "E")
	cameFrom := map[Spot]Spot{start: start}
	for waiting := []Spot{start}; len(waiting) > 0 && waiting[0] != goal; waiting = waiting[1:] {
		here := waiting[0]
		for _, step := range []Spot{{-1, 0}, {0, -1}, {0, 1}, {1, 0}} {
			there := Spot{here.y + step.y, here.x + step.x}
			if _, seen := cameFrom[there]; !seen && rows[there.y][there.x] != '#' {
				cameFrom[there] = here
				waiting = append(waiting, there)
			}
		}
	}
	way := []Spot{goal}
	for here := goal; here != start; {
		here = cameFrom[here]
		way = append(way, here)
	}
	slices.Reverse(way)
	return way
}

func main() {
	rows := strings.Fields(maze)
	way := shortest(rows)
	for y, row := range rows {
		picture := []byte(row)
		for _, spot := range way[1 : len(way)-1] {
			if spot.y == y {
				picture[spot.x] = 'o'
			}
		}
		fmt.Println(string(picture))
	}
	fmt.Println(len(way)-1, "steps")
}
```

</div>
</div>
{% endraw %}

```text
#############
#S..#.......#
#o#.#.#####.#
#o#...#ooo#.#
#o#####o#o#.#
#ooooooo#E..#
#############
16 steps
```

The wall all round saves you from checking whether you are still on the map. That is a common trick: put a border around the data, and the special case is gone.

You can stop as soon as E is taken out. With DFS, you could stop, too, but then you would have *some* way.

### How long until the ambulance arrives?

*A town has several ambulance stations. How far is each place from the nearest one? Where does it take the longest?*

The slow way: one search for each station, and take the smallest of all the numbers. But a wave does not have to begin at a single point. Put **all stations** in the queue at the start, each with distance 0. The waves run towards each other, and each place belongs to the one that reaches it first.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

TOWN = """
A...#....
.##.#.##.
....#..#.
.#.....#A
...##....
"""


def minutes(town: list[str]) -> dict[tuple[int, int], int]:
    """For each place: how far is it to the nearest ambulance station?"""
    places = {(y, x): c for y, row in enumerate(town) for x, c in enumerate(row) if c != "#"}
    far = {place: 0 for place, letter in places.items() if letter == "A"}
    waiting = deque(far)  # all stations at once
    while waiting:
        y, x = here = waiting.popleft()
        for there in [(y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)]:
            if there in places and there not in far:
                far[there] = far[here] + 1
                waiting.append(there)
    return far


if __name__ == "__main__":
    town = TOWN.split()
    far = minutes(town)
    for y, row in enumerate(town):
        print("".join(str(far.get((y, x), "#")) for x in range(len(row))))
    print("at most", max(far.values()), "minutes")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

const TOWN: [&str; 5] = [
    "A...#....",
    ".##.#.##.",
    "....#..#.",
    ".#.....#A",
    "...##....",
];

/// For each place: how far is it to the nearest ambulance station? None is a house.
fn minutes(town: &[&[u8]]) -> Vec<Vec<Option<u32>>> {
    let mut far = vec![vec![None; town[0].len()]; town.len()];
    let mut waiting = VecDeque::new();
    for (y, row) in town.iter().enumerate() {
        for x in (0..row.len()).filter(|&x| row[x] == b'A') {
            far[y][x] = Some(0);
            waiting.push_back((y, x)); // all stations at once
        }
    }
    while let Some((y, x)) = waiting.pop_front() {
        // 0 - 1 becomes a very large number, and get() finds nothing there
        for (ny, nx) in [
            (y.wrapping_sub(1), x),
            (y + 1, x),
            (y, x.wrapping_sub(1)),
            (y, x + 1),
        ] {
            let is_street = town
                .get(ny)
                .and_then(|row| row.get(nx))
                .is_some_and(|&c| c != b'#');
            if is_street && far[ny][nx].is_none() {
                far[ny][nx] = far[y][x].map(|minutes| minutes + 1);
                waiting.push_back((ny, nx));
            }
        }
    }
    far
}

fn main() {
    let town = TOWN.map(str::as_bytes);
    let far = minutes(&town);
    for row in &far {
        let show =
            |place: &Option<u32>| place.map_or("#".to_string(), |minutes| minutes.to_string());
        println!("{}", row.iter().map(show).collect::<String>());
    }
    println!(
        "at most {} minutes",
        far.iter().flatten().flatten().max().unwrap()
    );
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

var town = []string{"A...#....", ".##.#.##.", "....#..#.", ".#.....#A", "...##...."}

type Place struct{ y, x int }

// minutes tells for each place how far it is to the nearest ambulance station.
func minutes(town []string) map[Place]int {
	far := map[Place]int{}
	var waiting []Place
	for y, row := range town {
		for x := range row {
			if row[x] == 'A' {
				far[Place{y, x}] = 0
				waiting = append(waiting, Place{y, x}) // all stations at once
			}
		}
	}
	for len(waiting) > 0 {
		here := waiting[0]
		waiting = waiting[1:]
		for _, step := range []Place{{-1, 0}, {1, 0}, {0, -1}, {0, 1}} {
			there := Place{here.y + step.y, here.x + step.x}
			inside := there.y >= 0 && there.y < len(town) && there.x >= 0 && there.x < len(town[0])
			if _, known := far[there]; inside && town[there.y][there.x] != '#' && !known {
				far[there] = far[here] + 1
				waiting = append(waiting, there)
			}
		}
	}
	return far
}

func main() {
	far, most := minutes(town), 0
	for y, row := range town {
		var line strings.Builder
		for x := range row {
			if m, known := far[Place{y, x}]; known {
				line.WriteString(fmt.Sprint(m))
				most = max(most, m)
			} else {
				line.WriteString("#")
			}
		}
		fmt.Println(line.String())
	}
	fmt.Println("at most", most, "minutes")
}
```

</div>
</div>
{% endraw %}

```text
0123#6543
1##4#7##2
2345#65#1
3#56654#0
456##4321
at most 7 minutes
```

It is a single search, no matter how many stations there are. This is called *multi-source* BFS, and it often turns a slow solution into a fast one: rot that spreads, the nearest exit, the distance to the coast.

### Two jugs, and exactly four litres

*You have a jug for 3 litres, a jug for 5 litres, and a tap. There are no marks on the jugs. How do you measure exactly 4 litres?*

So far, each node was a place. Here, nobody goes anywhere. But there are **states**, and **steps** between them, and that is enough.

What do you have to know, so that you could go on from here at any time? Only how much is in each jug. So a state is a pair of numbers, such as 3+2. You begin at 0+0. A step is one of six things: fill one of the two, empty one of the two, or pour from one into the other until the first is empty or the second is full.

And "with as few steps as possible"? That is the wave, unchanged:

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

State = tuple[int, int]  # litres in the small jug, and litres in the large one


def after_one_move(state: State) -> list[State]:
    """The neighbours of a state: everything that can be done with the two jugs."""
    small, large = state
    over = min(small, 5 - large)  # so much fits from the small one into the large one
    back = min(large, 3 - small)
    return [
        (3, large),  # fill one of them
        (small, 5),
        (0, large),  # empty one of them
        (small, 0),
        (small - over, large + over),  # pour from one into the other
        (small + back, large - back),
    ]


def fewest_moves(wanted: int) -> list[State]:
    came_from: dict[State, State | None] = {(0, 0): None}
    waiting = deque([(0, 0)])
    while waiting:
        here = waiting.popleft()
        if wanted in here:
            way = [here]
            while before := came_from[way[-1]]:
                way.append(before)
            return way[::-1]
        for there in after_one_move(here):
            if there not in came_from:
                came_from[there] = here
                waiting.append(there)
    return []


if __name__ == "__main__":
    for wanted in (4, 1, 6):
        way = fewest_moves(wanted)
        print(f"{wanted} litres:", *(f"{small}+{large}" for small, large in way) if way else ["not possible"])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, VecDeque};

type State = (u32, u32); // litres in the small jug, and litres in the large one

/// The neighbours of a state: everything that can be done with the two jugs.
fn after_one_move((small, large): State) -> [State; 6] {
    let over = small.min(5 - large); // so much fits from the small one into the large one
    let back = large.min(3 - small);
    [
        (3, large), // fill one of them
        (small, 5),
        (0, large), // empty one of them
        (small, 0),
        (small - over, large + over), // pour from one into the other
        (small + back, large - back),
    ]
}

fn fewest_moves(wanted: u32) -> Vec<State> {
    let mut came_from = HashMap::from([((0, 0), None)]);
    let mut waiting = VecDeque::from([(0, 0)]);
    while let Some(here) = waiting.pop_front() {
        if here.0 == wanted || here.1 == wanted {
            let mut way: Vec<State> =
                std::iter::successors(Some(here), |state| came_from[state]).collect();
            way.reverse();
            return way;
        }
        for there in after_one_move(here) {
            if !came_from.contains_key(&there) {
                came_from.insert(there, Some(here));
                waiting.push_back(there);
            }
        }
    }
    Vec::new()
}

fn main() {
    for wanted in [4, 1, 6] {
        let way = fewest_moves(wanted);
        let states = way.iter().map(|(small, large)| format!("{small}+{large}"));
        let text = states.collect::<Vec<_>>().join(" ");
        let text = if way.is_empty() {
            "not possible"
        } else {
            &text
        };
        println!("{wanted} litres: {text}");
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

// State says how many litres are in the small jug, and how many in the large one.
type State struct{ small, large int }

// afterOneMove gives the neighbours of a state: everything that can be done with the two jugs.
func afterOneMove(s State) []State {
	over := min(s.small, 5-s.large) // so much fits from the small one into the large one
	back := min(s.large, 3-s.small)
	return []State{
		{3, s.large}, {s.small, 5}, // fill one of them
		{0, s.large}, {s.small, 0}, // empty one of them
		{s.small - over, s.large + over}, // pour from one into the other
		{s.small + back, s.large - back},
	}
}

func fewestMoves(wanted int) (way []State) {
	start := State{0, 0}
	cameFrom := map[State]State{start: start}
	waiting := []State{start}
	for len(waiting) > 0 {
		here := waiting[0]
		waiting = waiting[1:]
		if here.small == wanted || here.large == wanted {
			for ; here != start; here = cameFrom[here] {
				way = append(way, here)
			}
			way = append(way, start)
			slices.Reverse(way)
			return way
		}
		for _, there := range afterOneMove(here) {
			if _, seen := cameFrom[there]; !seen {
				cameFrom[there] = here
				waiting = append(waiting, there)
			}
		}
	}
	return nil
}

func main() {
	for _, wanted := range []int{4, 1, 6} {
		fmt.Printf("%d litres:", wanted)
		way := fewestMoves(wanted)
		for _, state := range way {
			fmt.Printf(" %d+%d", state.small, state.large)
		}
		if way == nil {
			fmt.Print(" not possible")
		}
		fmt.Println()
	}
}
```

</div>
</div>

```text
4 litres: 0+0 0+5 3+2 0+2 2+0 2+5 3+4
1 litres: 0+0 3+0 0+3 3+3 1+5
6 litres: not possible
```

Read the first line aloud: fill the large jug, pour 3 litres into the small one, empty the small one, pour the remaining 2 litres into it, fill the large one again, and top up the small one from it. One litre fits in, so 4 are left. Six steps, and there is no shorter way.

For 6 litres, the search says that it is **not possible**. It has not given up. It has seen every state that can be reached, and no jug ever held 6 litres.

You can use this for every puzzle, and for much that is no puzzle at all. Ask three questions: *What is a state? What is one step? Which state do I want?* If you can answer them, the program is finished already.

## Where it is used

- **Garbage collection.** What can be reached from the variables of the program? Everything else can go.
- **Crawlers** of search engines: from page to page, along the links.
- **Social networks**: friends of friends, "3rd degree".
- **Games**: the paint bucket, the empty fields in Minesweeper, all fields that a figure can reach.
- **Puzzles**: the fewest moves for a sliding puzzle or for Rubik's Cube.
- **Package managers**: everything that is needed for this package, directly or indirectly.
- **Networks.** Which machines can no longer be reached if this cable is cut?

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- *What can be reached? How many parts are there?* Either of the two.
- *The fewest steps*: breadth first.
- *Circles, order, everything behind a node*: depth first.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Edges with different lengths: [Dijkstra](/algorithms/graph/dijkstra/).
- A huge number of states, and one single goal. Then a hint about the direction helps, as in [A*](/ai/search/a-star/).
- The connections change all the time, and you are asked in between.

</div>
</div>

## Drawbacks

- **The wave needs a lot of memory.** If each state has 10 successors, there are a million in the sixth ring.
- **The depth can be a trap.** If there is no end, DFS never comes back, although the goal was perhaps right next to the start.
- **Both are blind.** They do not know where the goal is, and search in all directions.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Edges with lengths | [Dijkstra](/algorithms/graph/dijkstra/) | Takes the nearest one, and not the oldest one. |
| Edges with length 0 or 1 | BFS with a [deque](/data-structures/lists/linked-list/circular-ring-buffer/): 0 to the front, 1 to the back | Still `O(n + m)`. |
| Start and goal are known | BFS from **both** sides at once | Two small waves instead of one large one. |
| Only connections are added | [Union-find](/data-structures/misc/union-find/) | Each question is nearly `O(1)`. |
| An order of tasks | [Topological sorting](/algorithms/graph/topological-sort/) | DFS with one more line. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "with as few steps as possible" | Breadth first, if every step counts the same. |
| "what is cut off?", "who hears about it?" | Everything that can be reached. Either of the two will do. |
| "how many separate areas are there?" | Start again until nobody is left. |
| "which moves lead to the goal?" | A node is a situation, and not a place. |

**Change one sentence.** "From here to the airport with as few *changes* as possible." Breadth first. "From here to the airport as *quickly* as possible." The steps take different times now, and that is [Dijkstra](/algorithms/graph/dijkstra/).

**The question that decides.** Does every step cost the same? Then the first visit is the shortest one.

**You have met this before.** On [Union-Find](/data-structures/misc/union-find/), you have counted islands while new land kept appearing. Here, the whole map is there from the start, and a plain walk is enough. And the two colours were on [Graphs](/data-structures/graphs/) already, with two tables.

## Check yourself

<details class="check">
<summary>In BFS from A, can F come before D?</summary>
<p>Yes. Both have distance 2. If C stood before B in the list of A, F and E would come before D. The distances would still be the same.</p>
</details>

<details class="check">
<summary>Why is the first way found by BFS also the shortest?</summary>
<p>Because the stations are taken in the order of their distance. When G was found from D, all with a distance below 2 had already looked, and none of them knew G.</p>
</details>

<details class="check">
<summary>A graph has 6 nodes and 3 edges. How many parts does it have at least?</summary>
<p>Three. Each edge can join two parts at most, so 6 − 3.</p>
</details>

<details class="check">
<summary>You want to know whether there is a circle in an undirected graph. What do you look out for in the search?</summary>
<p>A neighbour that is known already, and that is not the one you came from.</p>
</details>

<details class="check">
<summary>Three ambulance stations are in the queue at the start. Why does each place still get the right number?</summary>
<p>The queue holds first all places with distance 0, then all with 1, and so on. It makes no difference from which station they come.</p>
</details>

## Practice

The expected results are in brackets. “The network of this page” is `AB AC BD BE CE CF DG EG EH FH GI HI`.

1. **Everybody within three stops.** Which stations are at most 3 steps away? (In the network of this page, from A: all except I)
2. **Two colours.** Can you colour the nodes red and blue, so that no edge joins two of the same colour? (The network of this page: yes. With one more edge from A to E: no)
3. **Lakes.** A map with water and land. How many lakes are there, and how large is the largest? (In the rows `~~..~`, `~...~`, `...~.` and `~~.~~`, where `~` is water, there are 4, and the largest has 3 fields.)
4. **Word ladder.** From `cold` to `warm`, one letter at a time, and each word in between is in the dictionary. (With `card cord ward warm word wood`: cold cord card ward warm, or cold cord word ward warm)
5. **Is there a circle?** Find one in a network, and print the nodes on it. If there is none, say so. (In `AB BC CD DB DE`: B, C and D. In `AB AC CD CE` there is none.)
6. **The key.** In the maze, there is a door, and somewhere the key to it. What is the shortest way? (In the corridor `k...S.DE`, you start at S. D is the door, k is the key, and E is the exit. It takes 11 steps.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Store the distance along with each node, and do not go on from 3.</p>
<p><strong>2.</strong> BFS, and each neighbour gets the other colour. If it already has the wrong one, it does not work.</p>
<p><strong>3.</strong> Start at some piece of water and collect everything that is connected to it. If there is water left, that is the next lake.</p>
<p><strong>4.</strong> Words are nodes. Neighbours: replace each letter by each other one, and look in the dictionary.</p>
<p><strong>5.</strong> Depth first. For each node, remember from where you came. If you see a neighbour that is known already, and that is not the one you came from, go back along your path until you reach it.</p>
<p><strong>6.</strong> A state is the place <em>and</em> whether you have the key. The same field with and without the key are two different nodes.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def within(graph: Graph, start: str, most: int) -> list[str]:  # 1.
    steps, waiting = {start: 0}, deque([start])
    while waiting:
        here = waiting.popleft()
        if steps[here] == most:
            continue  # known, but we do not go on from here
        for there in graph[here]:
            if there not in steps:
                steps[there] = steps[here] + 1
                waiting.append(there)
    return sorted(steps)


def two_colours(graph: Graph) -> dict[str, str] | None:  # 2.
    colour: dict[str, str] = {}
    for start in graph:  # the network may have several parts
        if start in colour:
            continue
        colour[start], waiting = "red", deque([start])
        while waiting:
            here = waiting.popleft()
            other = "blue" if colour[here] == "red" else "red"
            for there in graph[here]:
                if there not in colour:
                    colour[there] = other
                    waiting.append(there)
                elif colour[there] == colour[here]:
                    return None
    return colour


def lakes(rows: list[str]) -> list[int]:  # 3. the sizes
    height, width = len(rows), len(rows[0])
    fields = [(y, x) for y in range(height) for x in range(width)]
    water = {(y, x) for y, x in fields if rows[y][x] == "~"}
    sizes = []
    while water:  # whatever is left belongs to a new lake
        waiting, size = [water.pop()], 0
        while waiting:
            y, x = waiting.pop()
            size += 1
            for there in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if there in water:
                    water.remove(there)
                    waiting.append(there)
        sizes.append(size)
    return sizes


def ladder(start: str, goal: str, words: set[str]) -> list[str]:  # 4.
    came_from: dict[str, str | None] = {start: None}
    waiting = deque([start])
    while waiting:
        word = waiting.popleft()
        for i in range(len(word)):
            for letter in "abcdefghijklmnopqrstuvwxyz":
                there = word[:i] + letter + word[i + 1 :]
                if there in words and there not in came_from:
                    came_from[there] = word
                    waiting.append(there)
    return route(came_from, goal)


def circle(graph: Graph) -> list[str] | None:  # 5. depth first, with the path
    seen: set[str] = set()

    def visit(here: str, before: str | None, path: list[str]):
        seen.add(here)
        path.append(here)
        for there in graph[here]:
            if there == before:
                continue  # that is where we came from
            if there in seen:
                return path[path.index(there) :]
            if found := visit(there, here, path):
                return found
        path.pop()
        return None

    for start in graph:
        if start not in seen and (found := visit(start, None, [])):
            return found
    return None


def with_key(corridor: str) -> int | None:  # 6. (place, have we got the key?)
    start = (corridor.index("S"), False)
    steps, waiting = {start: 0}, deque([start])
    while waiting:
        here = waiting.popleft()
        place, key = here
        if corridor[place] == "E":
            return steps[here]
        for x in (place - 1, place + 1):
            if not 0 <= x < len(corridor) or corridor[x] == "D" and not key:
                continue
            there = (x, key or corridor[x] == "k")
            if there not in steps:
                steps[there] = steps[here] + 1
                waiting.append(there)
    return None


if __name__ == "__main__":
    page = "AB AC BD BE CE CF DG EG EH FH GI HI"
    print(within(undirected(page), "A", 3))
    print(two_colours(undirected(page)), two_colours(undirected(page + " AE")))
    sizes = lakes(["~~..~", "~...~", "...~.", "~~.~~"])
    print(len(sizes), "lakes, the largest has", max(sizes))
    print(ladder("cold", "warm", set("card cord ward warm word wood".split())))
    for edges in ("AB BC CD DB DE", "AB AC CD CE"):
        print(circle(undirected(edges)), end=" ")
    print()
    print(with_key("k...S.DE"))
```

In exercise 5, why does a known neighbour always lie on the path? In a network without directions, everything that hangs on a node is visited before the node is finished. So a finished node cannot have an edge to somebody new.

In exercise 6, a program that marks only the *places* never gets out: on its way back from the key, everything is marked already. With the key in your hand, the same corridor is a new corridor.

</details>
