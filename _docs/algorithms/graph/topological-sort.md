---
title: Topological Sort
description: Some things have to come before others. Find an order that respects all rules, or prove that there is none and show who is to blame.
level: Intermediate
time: 40 min
prereqs:
  - /algorithms/graph/traversals-bfs-dfs/
next:
  - /algorithms/graph/strongly-connected-components/
  - /algorithms/dynamic-programming/trees-and-dags/
---

## The problem

You are getting dressed. Socks go on before shoes, and pants before shoes as well. And before the pants, you need your shorts, which are underwear here. The shirt comes before the tie, the tie before the jacket. The watch can go on at any time.

```text
shorts → pants, shoes        pants → shoes, belt        tie  → jacket
socks  → shoes               shirt → belt, tie          belt → jacket
```

You know this without thinking. But now replace the clothes with 3,000 packages of an operating system, each of which needs others. Or with the tasks of a building site, or the cells of a spreadsheet. **In which order** can you deal with them, so that everything that is needed is always there already?

And what if somebody adds the rule *jacket before shirt*? Then there is no order at all. A good program does not hang there. It says why.

## Building the idea

### Step 1: Draw it as a graph

Each task is a node. Each rule *A before B* is an arrow from A to B. We are looking for a list in which **all arrows point from left to right**.

Usually, there is not just one. The watch could stand anywhere.

### Step 2: Who can go first?

Whoever has **no arrow coming in**. Nothing is missing for them.

Is there always someone like that? Suppose there were not. Then from every node, you could go back along an arrow, to something that it needs. And from there again, and again. But there are only finitely many nodes. At some point you would be somewhere for the second time, and that is a circle. So: **no circle, then there is always a first one**.

### Step 3: Take it away, and look again

If the shorts are on, that rule is dealt with. Cross out the shorts and all arrows that begin there. What is left is a smaller problem of the same kind. And again, somebody can go first.

You do not have to cross anything out for real. It is enough to **count** for each node how many are still missing:

```text
    shorts 0   socks 0   shirt 0   watch 0
    pants 1    tie 1     shoes 3   belt 2   jacket 2
```

If the shorts are on, pants goes from 1 to 0 and shoes from 3 to 2. Whoever reaches 0 is ready, and joins the queue. This is **Kahn's method**.

### Step 4: If something is left over

At the end, count. Has everybody had a turn? Then the list is right. If somebody is missing, their number never got to 0. They are waiting for each other, or for somebody who is waiting. There is a circle, and there is no order.

So the check costs nothing. But do not forget it.

### Step 5: The other way: from behind

There is a second method, with [depth-first search](/algorithms/graph/traversals-bfs-dfs/). Go into a node, and from there along all arrows, as deep as possible. **When you leave a node, everything that has to come after it has been left already.** So write down the node when leaving, and it stands *behind* all its successors. At the end, turn the list round.

In a tree, that is called post-order. It is three lines longer than a normal search.

With it, you also find **the circle itself**. During the search, you are on a path. If an arrow leads to somebody who is **on this path**, you have gone round. If it leads to somebody who is finished, everything is fine. You need both pieces of information, "on the path" and "finished", and not only "seen".

## What people get wrong

- **"Topological sorting is sorting."** Nothing is compared here. Most pairs have no order at all, such as watch and tie. A normal sorting function with "A before B" as the comparison gives nonsense.
- **"There is one right result."** There can be many. So do not test for a certain list. Test whether each rule is kept.
- **"If I get to a node for the second time, it is a circle."** Two paths can lead to the same node, as from shorts to shoes, directly and over the pants. It is only a circle if the node is on the *current* path.
- **"I can write down the node when I arrive."** That is wrong as soon as there are two paths. See Break 2.
- **"A circle is an error in my program."** It is an error in the data, and people want to know *which* circle.

## Try it yourself

{% include viz.html type="topo-sort" %}

1. Run it with **Kahn's algorithm (count incoming edges)**. Before each step, say who is ready.
2. Choose **With a cycle**. Which numbers never get to 0?
3. Choose **Depth-first search (finish times)** and **Getting dressed**. In which order are they finished, and in which order is the result?

## Operations and their cost

`n` tasks, `m` rules.

| | Time | Memory |
| --- | --- | --- |
| Count (Kahn) | `O(n + m)` | `O(n)` |
| From behind (DFS) | `O(n + m)` | `O(n)` |
| Is there a circle? | `O(n + m)`, with either | `O(n)` |
| Always the first one in the alphabet | `O(m + n log n)`, with a heap instead of the queue | `O(n)` |
| Check a finished list | `O(n + m)` | `O(n)` |

## Build it by hand

### Build 1: Count

The graph is made out of a text such as `"shirt>tie tie>jacket"`. For each name, it stores what comes later. The counting begins below that.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

Graph = dict[str, list[str]]  # what has to be done before what


def graph_of(names: str, rules: str) -> Graph:
    graph: Graph = {name: [] for name in names.split()}
    for rule in rules.split():
        first, then = rule.split(">")
        graph[first].append(then)
    return graph


def in_order(graph: Graph) -> list[str] | None:
    """Always take one for which nothing is missing. None if there is a circle."""
    missing = dict.fromkeys(graph, 0)
    for nexts in graph.values():
        for then in nexts:
            missing[then] += 1
    ready = deque(name for name in graph if missing[name] == 0)
    order = []
    while ready:
        name = ready.popleft()
        order.append(name)
        for then in graph[name]:
            missing[then] -= 1
            if missing[then] == 0:
                ready.append(then)
    return order if len(order) == len(graph) else None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashSet, VecDeque};

/// What has to be done before what. Each name with the places of those that come later.
struct Graph {
    names: Vec<&'static str>,
    next: Vec<Vec<usize>>,
}

impl Graph {
    fn new(names: &'static str, rules: &str) -> Self {
        let names: Vec<&str> = names.split(' ').collect();
        let place = |name: &str| names.iter().position(|n| *n == name).unwrap();
        let mut next = vec![Vec::new(); names.len()];
        for (first, then) in rules.split(' ').filter_map(|rule| rule.split_once('>')) {
            next[place(first)].push(place(then));
        }
        Graph { names, next }
    }

    fn show(&self, order: &[usize]) -> String {
        order
            .iter()
            .map(|&i| self.names[i])
            .collect::<Vec<_>>()
            .join(" ")
    }
}

/// Always take one for which nothing is missing. None if there is a circle.
fn in_order(graph: &Graph) -> Option<Vec<usize>> {
    let mut missing = vec![0; graph.names.len()];
    for &then in graph.next.iter().flatten() {
        missing[then] += 1;
    }
    let mut ready: VecDeque<usize> = (0..missing.len()).filter(|&i| missing[i] == 0).collect();
    let mut order = Vec::new();
    while let Some(i) = ready.pop_front() {
        order.push(i);
        for &then in &graph.next[i] {
            missing[then] -= 1;
            if missing[then] == 0 {
                ready.push_back(then);
            }
        }
    }
    (order.len() == graph.names.len()).then_some(order)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Graph says what has to be done before what.
type Graph struct {
	names []string
	next  map[string][]string
}

func NewGraph(names, rules string) Graph {
	graph := Graph{strings.Fields(names), map[string][]string{}}
	for _, rule := range strings.Fields(rules) {
		first, then, _ := strings.Cut(rule, ">")
		graph.next[first] = append(graph.next[first], then)
	}
	return graph
}

// inOrder always takes one for which nothing is missing. nil if there is a circle.
func inOrder(graph Graph) (order []string) {
	missing := map[string]int{}
	for _, nexts := range graph.next {
		for _, then := range nexts {
			missing[then]++
		}
	}
	for _, name := range graph.names {
		if missing[name] == 0 {
			order = append(order, name)
		}
	}
	for turn := 0; turn < len(order); turn++ { // the rest of the list is the queue
		for _, then := range graph.next[order[turn]] {
			missing[then]--
			if missing[then] == 0 {
				order = append(order, then)
			}
		}
	}
	if len(order) < len(graph.names) {
		return nil
	}
	return order
}
```

</div>
</div>

### Build 2: From behind

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def in_order_from_behind(graph: Graph) -> list[str]:
    """Whoever is finished has everything that comes later behind them already."""
    finished: list[str] = []
    seen = set()

    def visit(name: str) -> None:
        seen.add(name)
        for then in graph[name]:
            if then not in seen:
                visit(then)
        finished.append(name)  # everything that has to come later is in the list

    for name in graph:
        if name not in seen:
            visit(name)
    return finished[::-1]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Whoever is finished has everything that comes later behind them already.
fn in_order_from_behind(graph: &Graph) -> Vec<usize> {
    fn visit(graph: &Graph, i: usize, seen: &mut HashSet<usize>, finished: &mut Vec<usize>) {
        if seen.insert(i) {
            for &then in &graph.next[i] {
                visit(graph, then, seen, finished);
            }
            finished.push(i); // everything that has to come later is in the list
        }
    }
    let (mut seen, mut finished) = (HashSet::new(), Vec::new());
    for i in 0..graph.names.len() {
        visit(graph, i, &mut seen, &mut finished);
    }
    finished.reverse();
    finished
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// inOrderFromBehind: whoever is finished has everything that comes later behind them already.
func inOrderFromBehind(graph Graph) (finished []string) {
	seen := map[string]bool{}
	var visit func(name string)
	visit = func(name string) {
		if seen[name] {
			return
		}
		seen[name] = true
		for _, then := range graph.next[name] {
			visit(then)
		}
		finished = append(finished, name) // everything that has to come later is in the list
	}
	for _, name := range graph.names {
		visit(name)
	}
	slices.Reverse(finished)
	return finished
}
```

</div>
</div>

### Build 3: Who is to blame?

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def find_circle(graph: Graph) -> list[str] | None:
    """If there is no order, who is to blame?"""
    path: list[str] = []  # on which we are right now
    done = set()  # nothing wrong from here on

    def visit(name: str) -> list[str] | None:
        if name in path:
            return path[path.index(name) :] + [name]
        if name not in done:
            path.append(name)
            for then in graph[name]:
                circle = visit(then)
                if circle:
                    return circle  # found: tell everybody above
            path.pop()
            done.add(name)
        return None

    for name in graph:
        circle = visit(name)
        if circle:
            return circle
    return None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// If there is no order, who is to blame?
fn find_circle(graph: &Graph) -> Option<Vec<usize>> {
    // path: on which we are right now. done: nothing wrong from here on
    fn visit(
        graph: &Graph,
        i: usize,
        path: &mut Vec<usize>,
        done: &mut HashSet<usize>,
    ) -> Option<Vec<usize>> {
        if let Some(start) = path.iter().position(|&p| p == i) {
            return Some([&path[start..], &[i]].concat());
        }
        if !done.contains(&i) {
            path.push(i);
            for &then in &graph.next[i] {
                if let Some(circle) = visit(graph, then, path, done) {
                    return Some(circle);
                }
            }
            path.pop();
            done.insert(i);
        }
        None
    }
    let (mut path, mut done) = (Vec::new(), HashSet::new());
    (0..graph.names.len()).find_map(|i| visit(graph, i, &mut path, &mut done))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// findCircle: if there is no order, who is to blame?
func findCircle(graph Graph) []string {
	var path []string         // on which we are right now
	done := map[string]bool{} // nothing wrong from here on
	var visit func(name string) []string
	visit = func(name string) []string {
		if start := slices.Index(path, name); start >= 0 {
			return append(slices.Clone(path[start:]), name)
		}
		if !done[name] {
			path = append(path, name)
			for _, then := range graph.next[name] {
				if circle := visit(then); circle != nil {
					return circle
				}
			}
			path = path[:len(path)-1]
			done[name] = true
		}
		return nil
	}
	for _, name := range graph.names {
		if circle := visit(name); circle != nil {
			return circle
		}
	}
	return nil
}
```

</div>
</div>

`path` holds the way that has led here. If the name is already on it, everything from there on is the circle. `done` makes sure that nobody is searched twice. Without it, the program would still be right, but could become extremely slow.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
clothes = "shorts socks shirt pants tie shoes belt watch jacket"
rules = "shorts>pants shorts>shoes socks>shoes pants>shoes pants>belt "
rules += "shirt>belt shirt>tie tie>jacket belt>jacket"
graph = graph_of(clothes, rules)
print("what is ready first:", *in_order(graph))
print("from behind:", *in_order_from_behind(graph))
for order in (in_order(graph), in_order_from_behind(graph)):
    for rule in rules.split():
        first, then = rule.split(">")
        assert order.index(first) < order.index(then)
assert find_circle(graph) is None
tangled = graph_of(clothes, rules + " jacket>shirt")
print("with jacket before shirt:", in_order(tangled) or "no order")
print("because of:", *find_circle(tangled))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let clothes = "shorts socks shirt pants tie shoes belt watch jacket";
let rules = "shorts>pants shorts>shoes socks>shoes pants>shoes pants>belt \
             shirt>belt shirt>tie tie>jacket belt>jacket";
let graph = Graph::new(clothes, rules);
let (ready, behind) = (in_order(&graph).unwrap(), in_order_from_behind(&graph));
println!("what is ready first: {}", graph.show(&ready));
println!("from behind: {}", graph.show(&behind));
for order in [ready, behind] {
    let place = |i: usize| order.iter().position(|&other| other == i);
    assert!((0..9).all(|i| graph.next[i].iter().all(|&then| place(i) < place(then))));
}
assert!(find_circle(&graph).is_none());
let tangled = Graph::new(clothes, &format!("{rules} jacket>shirt"));
assert!(in_order(&tangled).is_none());
println!("with jacket before shirt: no order");
println!(
    "because of: {}",
    tangled.show(&find_circle(&tangled).unwrap())
);
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
clothes := "shorts socks shirt pants tie shoes belt watch jacket"
rules := "shorts>pants shorts>shoes socks>shoes pants>shoes pants>belt " +
	"shirt>belt shirt>tie tie>jacket belt>jacket"
graph := NewGraph(clothes, rules)
fmt.Println("what is ready first:", strings.Join(inOrder(graph), " "))
fmt.Println("from behind:", strings.Join(inOrderFromBehind(graph), " "))
for _, order := range [][]string{inOrder(graph), inOrderFromBehind(graph)} {
	for _, rule := range strings.Fields(rules) {
		first, then, _ := strings.Cut(rule, ">")
		if slices.Index(order, first) > slices.Index(order, then) {
			panic("wrong order")
		}
	}
}
tangled := NewGraph(clothes, rules+" jacket>shirt")
if inOrder(tangled) == nil && findCircle(graph) == nil {
	fmt.Println("with jacket before shirt: no order")
}
fmt.Println("because of:", strings.Join(findCircle(tangled), " "))
```

</div>
</div>

```text
what is ready first: shorts socks shirt watch pants tie shoes belt jacket
from behind: watch shirt tie socks shorts pants belt jacket shoes
with jacket before shirt: no order
because of: belt jacket shirt belt
```

The two methods give different lists, and both are right. That is why the test goes through all the rules, and does not compare the lists.

**Break it on purpose.**

**Break 1: take the one that came last.**

```text
what is ready first: watch shirt tie socks shorts pants belt jacket shoes
```

That was a trap: nothing is broken. The list is a different one, and all rules are kept. Whoever is ready stays ready, so it does not matter who of them goes first. The queue is only a habit here.

**Break 2: write down the node on arrival.** In Build 2, move `finished.append(name)` up, to the line below `seen.add(name)`. And do not turn the list round at the end.

```text
from behind: shorts pants shoes belt jacket socks shirt tie watch
```

Shorts, pants, shoes, belt, jacket: so far, everything looks good. But then come the socks, and the shoes are on already. On arrival, you do not know yet who else will want to go before you.

**Break 3: forget the last check.** If `in_order` always returns `order`, the tangled clothes give a list with only five things: shorts, socks, watch, pants and shoes. No error, no warning. The shirt is missing, and somebody goes out without it. Many real bugs look like this one.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

Graph = dict[str, list[str]]  # what has to be done before what


def graph_of(names: str, rules: str) -> Graph:
    graph: Graph = {name: [] for name in names.split()}
    for rule in rules.split():
        first, then = rule.split(">")
        graph[first].append(then)
    return graph


def in_order(graph: Graph) -> list[str] | None:
    """Always take one for which nothing is missing. None if there is a circle."""
    missing = dict.fromkeys(graph, 0)
    for nexts in graph.values():
        for then in nexts:
            missing[then] += 1
    ready = deque(name for name in graph if missing[name] == 0)
    order = []
    while ready:
        name = ready.popleft()
        order.append(name)
        for then in graph[name]:
            missing[then] -= 1
            if missing[then] == 0:
                ready.append(then)
    return order if len(order) == len(graph) else None


def in_order_from_behind(graph: Graph) -> list[str]:
    """Whoever is finished has everything that comes later behind them already."""
    finished: list[str] = []
    seen = set()

    def visit(name: str) -> None:
        seen.add(name)
        for then in graph[name]:
            if then not in seen:
                visit(then)
        finished.append(name)  # everything that has to come later is in the list

    for name in graph:
        if name not in seen:
            visit(name)
    return finished[::-1]


def find_circle(graph: Graph) -> list[str] | None:
    """If there is no order, who is to blame?"""
    path: list[str] = []  # on which we are right now
    done = set()  # nothing wrong from here on

    def visit(name: str) -> list[str] | None:
        if name in path:
            return path[path.index(name) :] + [name]
        if name not in done:
            path.append(name)
            for then in graph[name]:
                circle = visit(then)
                if circle:
                    return circle  # found: tell everybody above
            path.pop()
            done.add(name)
        return None

    for name in graph:
        circle = visit(name)
        if circle:
            return circle
    return None


if __name__ == "__main__":
    clothes = "shorts socks shirt pants tie shoes belt watch jacket"
    rules = "shorts>pants shorts>shoes socks>shoes pants>shoes pants>belt "
    rules += "shirt>belt shirt>tie tie>jacket belt>jacket"
    graph = graph_of(clothes, rules)
    print("what is ready first:", *in_order(graph))
    print("from behind:", *in_order_from_behind(graph))
    for order in (in_order(graph), in_order_from_behind(graph)):
        for rule in rules.split():
            first, then = rule.split(">")
            assert order.index(first) < order.index(then)
    assert find_circle(graph) is None
    tangled = graph_of(clothes, rules + " jacket>shirt")
    print("with jacket before shirt:", in_order(tangled) or "no order")
    print("because of:", *find_circle(tangled))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashSet, VecDeque};

/// What has to be done before what. Each name with the places of those that come later.
struct Graph {
    names: Vec<&'static str>,
    next: Vec<Vec<usize>>,
}

impl Graph {
    fn new(names: &'static str, rules: &str) -> Self {
        let names: Vec<&str> = names.split(' ').collect();
        let place = |name: &str| names.iter().position(|n| *n == name).unwrap();
        let mut next = vec![Vec::new(); names.len()];
        for (first, then) in rules.split(' ').filter_map(|rule| rule.split_once('>')) {
            next[place(first)].push(place(then));
        }
        Graph { names, next }
    }

    fn show(&self, order: &[usize]) -> String {
        order
            .iter()
            .map(|&i| self.names[i])
            .collect::<Vec<_>>()
            .join(" ")
    }
}

/// Always take one for which nothing is missing. None if there is a circle.
fn in_order(graph: &Graph) -> Option<Vec<usize>> {
    let mut missing = vec![0; graph.names.len()];
    for &then in graph.next.iter().flatten() {
        missing[then] += 1;
    }
    let mut ready: VecDeque<usize> = (0..missing.len()).filter(|&i| missing[i] == 0).collect();
    let mut order = Vec::new();
    while let Some(i) = ready.pop_front() {
        order.push(i);
        for &then in &graph.next[i] {
            missing[then] -= 1;
            if missing[then] == 0 {
                ready.push_back(then);
            }
        }
    }
    (order.len() == graph.names.len()).then_some(order)
}

/// Whoever is finished has everything that comes later behind them already.
fn in_order_from_behind(graph: &Graph) -> Vec<usize> {
    fn visit(graph: &Graph, i: usize, seen: &mut HashSet<usize>, finished: &mut Vec<usize>) {
        if seen.insert(i) {
            for &then in &graph.next[i] {
                visit(graph, then, seen, finished);
            }
            finished.push(i); // everything that has to come later is in the list
        }
    }
    let (mut seen, mut finished) = (HashSet::new(), Vec::new());
    for i in 0..graph.names.len() {
        visit(graph, i, &mut seen, &mut finished);
    }
    finished.reverse();
    finished
}

/// If there is no order, who is to blame?
fn find_circle(graph: &Graph) -> Option<Vec<usize>> {
    // path: on which we are right now. done: nothing wrong from here on
    fn visit(
        graph: &Graph,
        i: usize,
        path: &mut Vec<usize>,
        done: &mut HashSet<usize>,
    ) -> Option<Vec<usize>> {
        if let Some(start) = path.iter().position(|&p| p == i) {
            return Some([&path[start..], &[i]].concat());
        }
        if !done.contains(&i) {
            path.push(i);
            for &then in &graph.next[i] {
                if let Some(circle) = visit(graph, then, path, done) {
                    return Some(circle);
                }
            }
            path.pop();
            done.insert(i);
        }
        None
    }
    let (mut path, mut done) = (Vec::new(), HashSet::new());
    (0..graph.names.len()).find_map(|i| visit(graph, i, &mut path, &mut done))
}

fn main() {
    let clothes = "shorts socks shirt pants tie shoes belt watch jacket";
    let rules = "shorts>pants shorts>shoes socks>shoes pants>shoes pants>belt \
                 shirt>belt shirt>tie tie>jacket belt>jacket";
    let graph = Graph::new(clothes, rules);
    let (ready, behind) = (in_order(&graph).unwrap(), in_order_from_behind(&graph));
    println!("what is ready first: {}", graph.show(&ready));
    println!("from behind: {}", graph.show(&behind));
    for order in [ready, behind] {
        let place = |i: usize| order.iter().position(|&other| other == i);
        assert!((0..9).all(|i| graph.next[i].iter().all(|&then| place(i) < place(then))));
    }
    assert!(find_circle(&graph).is_none());
    let tangled = Graph::new(clothes, &format!("{rules} jacket>shirt"));
    assert!(in_order(&tangled).is_none());
    println!("with jacket before shirt: no order");
    println!(
        "because of: {}",
        tangled.show(&find_circle(&tangled).unwrap())
    );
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

// Graph says what has to be done before what.
type Graph struct {
	names []string
	next  map[string][]string
}

func NewGraph(names, rules string) Graph {
	graph := Graph{strings.Fields(names), map[string][]string{}}
	for _, rule := range strings.Fields(rules) {
		first, then, _ := strings.Cut(rule, ">")
		graph.next[first] = append(graph.next[first], then)
	}
	return graph
}

// inOrder always takes one for which nothing is missing. nil if there is a circle.
func inOrder(graph Graph) (order []string) {
	missing := map[string]int{}
	for _, nexts := range graph.next {
		for _, then := range nexts {
			missing[then]++
		}
	}
	for _, name := range graph.names {
		if missing[name] == 0 {
			order = append(order, name)
		}
	}
	for turn := 0; turn < len(order); turn++ { // the rest of the list is the queue
		for _, then := range graph.next[order[turn]] {
			missing[then]--
			if missing[then] == 0 {
				order = append(order, then)
			}
		}
	}
	if len(order) < len(graph.names) {
		return nil
	}
	return order
}

// inOrderFromBehind: whoever is finished has everything that comes later behind them already.
func inOrderFromBehind(graph Graph) (finished []string) {
	seen := map[string]bool{}
	var visit func(name string)
	visit = func(name string) {
		if seen[name] {
			return
		}
		seen[name] = true
		for _, then := range graph.next[name] {
			visit(then)
		}
		finished = append(finished, name) // everything that has to come later is in the list
	}
	for _, name := range graph.names {
		visit(name)
	}
	slices.Reverse(finished)
	return finished
}

// findCircle: if there is no order, who is to blame?
func findCircle(graph Graph) []string {
	var path []string         // on which we are right now
	done := map[string]bool{} // nothing wrong from here on
	var visit func(name string) []string
	visit = func(name string) []string {
		if start := slices.Index(path, name); start >= 0 {
			return append(slices.Clone(path[start:]), name)
		}
		if !done[name] {
			path = append(path, name)
			for _, then := range graph.next[name] {
				if circle := visit(then); circle != nil {
					return circle
				}
			}
			path = path[:len(path)-1]
			done[name] = true
		}
		return nil
	}
	for _, name := range graph.names {
		if circle := visit(name); circle != nil {
			return circle
		}
	}
	return nil
}

func main() {
	clothes := "shorts socks shirt pants tie shoes belt watch jacket"
	rules := "shorts>pants shorts>shoes socks>shoes pants>shoes pants>belt " +
		"shirt>belt shirt>tie tie>jacket belt>jacket"
	graph := NewGraph(clothes, rules)
	fmt.Println("what is ready first:", strings.Join(inOrder(graph), " "))
	fmt.Println("from behind:", strings.Join(inOrderFromBehind(graph), " "))
	for _, order := range [][]string{inOrder(graph), inOrderFromBehind(graph)} {
		for _, rule := range strings.Fields(rules) {
			first, then, _ := strings.Cut(rule, ">")
			if slices.Index(order, first) > slices.Index(order, then) {
				panic("wrong order")
			}
		}
	}
	tangled := NewGraph(clothes, rules+" jacket>shirt")
	if inOrder(tangled) == nil && findCircle(graph) == nil {
		fmt.Println("with jacket before shirt: no order")
	}
	fmt.Println("because of:", strings.Join(findCircle(tangled), " "))
}
```

</div>
</div>

## In your standard library

| | |
| --- | --- |
| Python | `graphlib.TopologicalSorter`, since 3.9. Note the direction: you give each task **what it needs**. With a circle, `CycleError` tells you which one. |
| Rust | Nothing. `petgraph` has `toposort`. |
| Go | Nothing. `gonum/graph/topo` has `Sort`. |

Python's sorter can do more than give a list. With `get_ready()` and `done()`, you get everything that can be done **at the same time**. That is what a build tool with eight processors needs.

On Linux and macOS, there is also a small program for it on the command line: `tsort`.

## Put it to work

### When is the house finished?

*For each task on a building site, you know how many days it takes, and what has to be finished before. When can you move in at the earliest? And which tasks must not be late?*

Go through the tasks in topological order. A task can begin when the **last** of its predecessors is finished. In this order, all of them have been calculated already. If you also remember which predecessor was the last, you can follow the chain backwards at the end.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from graphlib import TopologicalSorter

# For each task: how many days it takes, and what has to be finished before
TASKS = {
    "plan": (3, []),
    "walls": (10, ["plan"]),
    "roof": (4, ["walls"]),
    "cables": (5, ["walls"]),
    "windows": (2, ["walls"]),
    "paint": (3, ["cables", "windows"]),
    "move in": (1, ["paint", "roof"]),
}


def schedule() -> tuple[dict[str, int], list[str]]:
    """The first possible day on which each task is finished, and the chain that decides."""
    ends: dict[str, int] = {}
    waits_for: dict[str, str | None] = {}
    for task in TopologicalSorter({task: before for task, (_, before) in TASKS.items()}).static_order():
        days, before = TASKS[task]
        last = max(before, key=lambda other: ends[other], default=None)
        ends[task] = days + (ends[last] if last else 0)
        waits_for[task] = last
    task, chain = max(ends, key=lambda task: ends[task]), []
    while task:
        chain.append(task)
        task = waits_for[task]
    return ends, chain[::-1]


if __name__ == "__main__":
    ends, chain = schedule()
    for task in TASKS:
        print(f"{task}: day {ends[task] - TASKS[task][0]} to {ends[task]}")
    print("no day may be lost with:", ", ".join(chain))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

struct Task {
    name: &'static str,
    days: u32,
    before: &'static [&'static str], // what has to be finished before
}

type Ends = HashMap<&'static str, (u32, Option<&'static str>)>;

/// The first possible day on which it is finished, and for which task it had to wait.
/// Asks for the others first, and writes down each answer: this is the order "from behind".
fn end_of(name: &'static str, tasks: &[Task], ends: &mut Ends) -> u32 {
    if let Some(known) = ends.get(name) {
        return known.0;
    }
    let task = tasks.iter().find(|task| task.name == name).unwrap();
    let mut wait = (0, None);
    for &other in task.before {
        let end = end_of(other, tasks, ends);
        if end > wait.0 {
            wait = (end, Some(other));
        }
    }
    ends.insert(name, (wait.0 + task.days, wait.1));
    wait.0 + task.days
}

fn main() {
    let tasks = [
        Task {
            name: "plan",
            days: 3,
            before: &[],
        },
        Task {
            name: "walls",
            days: 10,
            before: &["plan"],
        },
        Task {
            name: "roof",
            days: 4,
            before: &["walls"],
        },
        Task {
            name: "cables",
            days: 5,
            before: &["walls"],
        },
        Task {
            name: "windows",
            days: 2,
            before: &["walls"],
        },
        Task {
            name: "paint",
            days: 3,
            before: &["cables", "windows"],
        },
        Task {
            name: "move in",
            days: 1,
            before: &["paint", "roof"],
        },
    ];
    let mut ends = Ends::new();
    for task in &tasks {
        let end = end_of(task.name, &tasks, &mut ends);
        println!("{}: day {} to {end}", task.name, end - task.days);
    }
    let last = tasks
        .iter()
        .map(|task| task.name)
        .max_by_key(|name| ends[name].0);
    let mut chain: Vec<&str> = std::iter::successors(last, |name| ends[name].1).collect();
    chain.reverse();
    println!("no day may be lost with: {}", chain.join(", "));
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

type Task struct {
	name   string
	days   int
	before []string // what has to be finished before
}

type End struct {
	day      int
	waitsFor string
}

// endOf: the first possible day on which it is finished, and for which task it had to wait.
// It asks for the others first, and writes down each answer: this is the order "from behind".
func endOf(name string, tasks []Task, ends map[string]End) int {
	if end, known := ends[name]; known {
		return end.day
	}
	task := tasks[slices.IndexFunc(tasks, func(t Task) bool { return t.name == name })]
	var wait End
	for _, other := range task.before {
		if day := endOf(other, tasks, ends); day > wait.day {
			wait = End{day, other}
		}
	}
	ends[name] = End{wait.day + task.days, wait.waitsFor}
	return ends[name].day
}

func main() {
	tasks := []Task{
		{"plan", 3, nil},
		{"walls", 10, []string{"plan"}},
		{"roof", 4, []string{"walls"}},
		{"cables", 5, []string{"walls"}},
		{"windows", 2, []string{"walls"}},
		{"paint", 3, []string{"cables", "windows"}},
		{"move in", 1, []string{"paint", "roof"}},
	}
	ends, last := map[string]End{}, tasks[0].name
	for _, task := range tasks {
		day := endOf(task.name, tasks, ends)
		fmt.Printf("%s: day %d to %d\n", task.name, day-task.days, day)
		if day > ends[last].day {
			last = task.name
		}
	}
	var chain []string
	for ; last != ""; last = ends[last].waitsFor {
		chain = append(chain, last)
	}
	slices.Reverse(chain)
	fmt.Println("no day may be lost with:", strings.Join(chain, ", "))
}
```

</div>
</div>

```text
plan: day 0 to 3
walls: day 3 to 13
roof: day 13 to 17
cables: day 13 to 18
windows: day 13 to 15
paint: day 18 to 21
move in: day 21 to 22
no day may be lost with: plan, walls, cables, paint, move in
```

The windows could take three days longer, and nothing would happen. If the cables take one day longer, you move in one day later. This chain is called the **critical path**. It is the *longest* path through the graph.

In general graphs, longest paths are terribly hard to find. Without circles, it is a single pass, since each node only needs those before it. That is [dynamic programming](/algorithms/dynamic-programming/trees-and-dags/): the topological order is the order in which the table is filled in.

### A spreadsheet

*Cells contain numbers or formulas with other cells. Calculate all values.*

`C1` needs `B2`, `B2` needs `B1`, and `B1` needs `A1` and `A2`. In whatever order the cells were typed in, they have to be calculated in the order of their needs.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from graphlib import CycleError, TopologicalSorter


def compute(sheet: dict[str, str]) -> dict[str, int]:
    """Each cell is a number, or something like "A1 + A2" or "B1 * 2"."""
    needs = {cell: [word for word in formula.split() if word in sheet] for cell, formula in sheet.items()}
    values: dict[str, int] = {}
    for cell in TopologicalSorter(needs).static_order():
        first, *rest = (values[word] if word in values else word for word in sheet[cell].split())
        total = int(first)
        if rest:
            sign, second = rest[0], int(rest[1])
            total = {"+": total + second, "-": total - second, "*": total * second}[sign]
        values[cell] = total
    return values


if __name__ == "__main__":
    sheet = {"C1": "B2 - A1", "B2": "B1 * 2", "B1": "A1 + A2", "A1": "5", "A2": "7"}
    print(*(f"{cell} = {value}" for cell, value in sorted(compute(sheet).items())), sep=", ")
    sheet["A1"] = "C1 + 1"
    try:
        compute(sheet)
    except CycleError:
        print("A1 = C1 + 1 is not possible: it would need itself")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;

type Sheet = BTreeMap<&'static str, &'static str>;

#[derive(Clone, Copy)]
enum State {
    Busy, // still waiting for others
    Value(i64),
}

/// Each cell is a number, or something like "A1 + A2" or "B1 * 2". None if it needs itself.
fn value(
    word: &'static str,
    sheet: &Sheet,
    known: &mut BTreeMap<&'static str, State>,
) -> Option<i64> {
    let Some(formula) = sheet.get(word) else {
        return word.parse().ok();
    };
    match known.get(word) {
        Some(State::Value(value)) => return Some(*value),
        Some(State::Busy) => return None, // we came back to a cell that is waiting for us
        None => known.insert(word, State::Busy),
    };
    let mut words = formula.split(' ');
    let mut total = value(words.next()?, sheet, known)?;
    if let (Some(sign), Some(second)) = (words.next(), words.next()) {
        let second = value(second, sheet, known)?;
        total = match sign {
            "+" => total + second,
            "-" => total - second,
            _ => total * second,
        };
    }
    known.insert(word, State::Value(total));
    Some(total)
}

fn compute(sheet: &Sheet) -> Option<Vec<String>> {
    let mut known = BTreeMap::new();
    let cell = |cell: &&'static str| Some(format!("{cell} = {}", value(cell, sheet, &mut known)?));
    sheet.keys().map(cell).collect()
}

fn main() {
    let mut sheet = Sheet::from([
        ("C1", "B2 - A1"),
        ("B2", "B1 * 2"),
        ("B1", "A1 + A2"),
        ("A1", "5"),
        ("A2", "7"),
    ]);
    println!("{}", compute(&sheet).unwrap().join(", "));
    sheet.insert("A1", "C1 + 1");
    if compute(&sheet).is_none() {
        println!("A1 = C1 + 1 is not possible: it would need itself");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"errors"
	"fmt"
	"maps"
	"slices"
	"strconv"
	"strings"
)

var errCircle = errors.New("it would need itself")

type Sheet map[string]string

// value: each cell is a number, or something like "A1 + A2" or "B1 * 2".
func (sheet Sheet) value(word string, busy map[string]bool, known map[string]int) (int, error) {
	formula, isCell := sheet[word]
	if !isCell {
		return strconv.Atoi(word)
	}
	if total, ok := known[word]; ok {
		return total, nil
	}
	if busy[word] {
		return 0, errCircle // we came back to a cell that is waiting for us
	}
	busy[word] = true
	words := strings.Fields(formula)
	total, err := sheet.value(words[0], busy, known)
	if err == nil && len(words) == 3 {
		var second int
		second, err = sheet.value(words[2], busy, known)
		switch words[1] {
		case "+":
			total += second
		case "-":
			total -= second
		default:
			total *= second
		}
	}
	known[word] = total
	return total, err
}

func (sheet Sheet) compute() (string, error) {
	busy, known := map[string]bool{}, map[string]int{}
	var out []string
	for _, cell := range slices.Sorted(maps.Keys(sheet)) {
		total, err := sheet.value(cell, busy, known)
		if err != nil {
			return "", err
		}
		out = append(out, fmt.Sprintf("%s = %d", cell, total))
	}
	return strings.Join(out, ", "), nil
}

func main() {
	sheet := Sheet{"C1": "B2 - A1", "B2": "B1 * 2", "B1": "A1 + A2", "A1": "5", "A2": "7"}
	values, _ := sheet.compute()
	fmt.Println(values)
	sheet["A1"] = "C1 + 1"
	if _, err := sheet.compute(); err != nil {
		fmt.Println("A1 = C1 + 1 is not possible:", err)
	}
}
```

</div>
</div>

```text
A1 = 5, A2 = 7, B1 = 12, B2 = 24, C1 = 19
A1 = C1 + 1 is not possible: it would need itself
```

If somebody changes `A1`, a real spreadsheet does not calculate everything again. It only takes those cells that can be reached from `A1`, and those in topological order.

## Where it is used

- **Package managers** (`apt`, `cargo`, `npm`) and **build tools** (`make`, Bazel).
- **Compilers**: in which order are modules translated? Go forbids import circles for this very reason, and tells you the circle.
- **Databases**: tables that refer to each other, when copying or deleting.
- **Machine learning.** In the backward pass, each operation comes after everything that uses its result.
- **Workflows**: Airflow and all other tools that call their plans a "DAG", a *directed acyclic graph*. That is a graph with arrows and without circles.
- **Studying**: which courses before which?

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Rules of the kind *A before B*, and you need an order, or everything that can be done at once.
- Finding out whether rules contradict each other.
- The longest or shortest path in a graph **without circles**, or the number of paths: in one pass.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- There is a number for each thing by which you can sort. Then [sort](/algorithms/searching/merge-sort/).
- Circles are normal in your data, as with web pages. Then join each circle into one node first, with [strongly connected components](/algorithms/graph/strongly-connected-components/).
- Few machines and different durations: *who does what when* is a much harder problem. The order is only the beginning.

</div>
</div>

## Drawbacks

- **The result is not unique.** If it should be the same each time, decide it yourself, for example with a [heap](/data-structures/trees/heaps/) instead of the queue.
- **A single new rule** can change everything. The usual methods then start from the beginning.
- **Recursion needs depth.** For chains with 100,000 tasks, use Kahn's method.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Only one task and what it needs | [DFS](/algorithms/graph/traversals-bfs-dfs/) from this task | Everything else does not matter. |
| Circles are allowed | [Strongly connected components](/algorithms/graph/strongly-connected-components/) | Finds the groups, already in order. |
| Undirected connections | [Union-find](/data-structures/misc/union-find/) or BFS | Without arrows, there is no "before". |

## How to recognise it

| You read | What it means |
| --- | --- |
| "only after", "needs", "requires" | An arrow from the one to the other. |
| "what can be done at the same time?" | Everybody for whom nothing is missing. |
| "they are waiting for each other" | A circle, and no order at all. |

**Change one sentence.** "Every task has a *date*." Then [sort](/algorithms/searching/merge-sort/) by date. "Every task has a *list of others* that must be finished first." There is no number to sort by, and that is a topological order.

**The question that decides.** Is there a number for each thing? If you only know about *pairs* who comes first, this is it.

## Check yourself

<details class="check">
<summary>For how many of the nine things is nothing missing at the beginning?</summary>
<p>Four: shorts, socks, shirt and watch. No arrow leads to them.</p>
</details>

<details class="check">
<summary>What does it mean if there are always at least two in the queue?</summary>
<p>That there is more than one possible order. If there is always exactly one, the order is the only one.</p>
</details>

<details class="check">
<summary>Three tasks are left over at the end, all with a number above 0. Do all three belong to the circle?</summary>
<p>Not necessarily. One of them may only be waiting for somebody in the circle.</p>
</details>

<details class="check">
<summary>Why is DFS allowed to start anywhere, even at the shoes?</summary>
<p>The shoes are then finished first, and after turning round, they stand at the back. Whoever comes later is put in front of them.</p>
</details>

<details class="check">
<summary>How do you find out how many rounds are needed if any number of tasks can be done at the same time?</summary>
<p>Count the length of the longest chain, or empty the queue in rounds, level by level as in a tree.</p>
</details>

## Practice

The expected results are in brackets.

1. **Can the studies be finished?** Given are courses and their requirements. Yes or no? (With maths before physics, and physics before engines: yes. With engines before maths as well: no)
2. **As few terms as possible.** Any number of courses at once. How many terms does it take? (For the courses `A B C D E F` with the rules `A>C B>C C>D A>E`, it takes 3: first A, B and F, then C and E, then D.)
3. **Always the first in the alphabet.** Among all possible orders, find the one that comes first in a dictionary. (For the rules `D>A C>B`: C B D A)
4. **A strange alphabet.** You get a sorted list of words in an unknown language: `wrt, wrf, er, ett, rftt`. In what order are the letters? (w e r t f)
5. **How many ways** lead from A to B, in a graph without circles? (With the arrows `A>C A>D C>D C>B D>B`, there are 3: A C B, A D B and A C D B.)
6. **Only one order?** Do the rules allow exactly one? (For `A>B B>C A>C`: yes. For `A>B A>C`: no)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Kahn, and count at the end.</p>
<p><strong>2.</strong> Take everybody out of the queue at once. That is one term.</p>
<p><strong>3.</strong> A heap instead of the queue.</p>
<p><strong>4.</strong> Compare each word with the next one. The first letter that is different gives you one rule. For example, <code>wrt</code> before <code>wrf</code> says that t comes before f.</p>
<p><strong>5.</strong> In topological order: each node adds its number to all its successors. A has 1.</p>
<p><strong>6.</strong> There must never be more than one in the queue. Or: is there an arrow between each two neighbours in the result?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
import heapq


# 2. everybody who is ready, at once
def terms(graph: Graph) -> list[list[str]]:
    missing = dict.fromkeys(graph, 0)
    for nexts in graph.values():
        for then in nexts:
            missing[then] += 1
    ready = [name for name in graph if missing[name] == 0]
    out = []
    while ready:
        out.append(ready)
        after = []
        for name in ready:
            for then in graph[name]:
                missing[then] -= 1
                if missing[then] == 0:
                    after.append(then)
        ready = after
    return out


def first_in_alphabet(graph: Graph) -> list[str]:  # 3. a heap of those ready
    missing = dict.fromkeys(graph, 0)
    for nexts in graph.values():
        for then in nexts:
            missing[then] += 1
    ready = [name for name in graph if missing[name] == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        name = heapq.heappop(ready)
        order.append(name)
        for then in graph[name]:
            missing[then] -= 1
            if missing[then] == 0:
                heapq.heappush(ready, then)
    return order


# 4. one rule from each pair
def alphabet(words: list[str]) -> list[str] | None:
    graph: Graph = {letter: [] for word in words for letter in word}
    for word, after in zip(words, words[1:]):
        for a, b in zip(word, after):
            if a != b:
                graph[a].append(b)
                break  # what comes later says nothing about the order
    return in_order(graph)


# 5. each hands on its number
def ways(graph: Graph, start: str, goal: str) -> int:
    count = dict.fromkeys(graph, 0) | {start: 1}
    for name in in_order(graph):
        for then in graph[name]:
            count[then] += count[name]
    return count[goal]


def only_one(graph: Graph) -> bool:  # 6. neighbours must not be free to swap
    order = in_order(graph)
    if order is None:
        return False
    return all(b in graph[a] for a, b in zip(order, order[1:]))


if __name__ == "__main__":
    rules = "maths>physics physics>engines"
    for more in ("", " engines>maths"):  # 1. None means: there is a circle
        print(in_order(graph_of("maths physics engines", rules + more)))
    print(terms(graph_of("A B C D E F", "A>C B>C C>D A>E")))
    print(first_in_alphabet(graph_of("A B C D", "D>A C>B")))
    print(alphabet(["wrt", "wrf", "er", "ett", "rftt"]))
    print(ways(graph_of("A B C D", "A>C A>D C>D C>B D>B"), "A", "B"))
    print(only_one(graph_of("A B C", "A>B B>C A>C")), end=" ")
    print(only_one(graph_of("A B C", "A>B A>C")))
```

Exercise 1 needs nothing new: `in_order` gives `None` when there is a circle. In exercise 2, the number of terms is the longest chain of requirements. No plan can be shorter, since the courses of a chain must come one after the other.

</details>
