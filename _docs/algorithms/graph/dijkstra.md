---
title: Dijkstra's Algorithm
description: The shortest way when roads have different lengths. Always finish the nearest place first, and you never have to correct it again.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/graph/traversals-bfs-dfs/
  - /data-structures/trees/heaps/
next:
  - /algorithms/graph/when-a-node-is-a-state/
  - /algorithms/graph/bellman-ford/
  - /algorithms/graph/minimum-spanning-tree/
---

## The problem

Eight villages, and the roads between them with their lengths in kilometres:

```text
    A–B 4    A–C 2    B–C 1    B–D 5    C–D 8    C–E 10   D–E 2
    D–F 6    E–F 3    D–G 7    F–G 1    F–H 5    E–H 9    G–H 2
```

What is the shortest way from A to H?

The way with the fewest roads is A, C, E, H: three roads, 21 km. Is there anything better? Yes: A, C, B, D, E, F, G, H has **seven** roads and only 16 km. So the search from [the last page](/algorithms/graph/traversals-bfs-dfs/), which counts steps, does not help. Trying out all ways does not help either: in a real road network, there are more of them than atoms in the universe.

## Building the idea

### Step 1: Let water flow

Imagine that the roads are pipes, all equally thick. At A, you turn on the water. It flows in all directions at the same speed, one kilometre per minute.

After 2 minutes, it reaches C. From there it goes on, and after 3 minutes it is at B. The water that comes directly from A reaches B only after 4 minutes. Too late: everything is wet already.

**The moment at which a village gets wet for the first time is its distance.** Water does not calculate anything, and yet it always finds the shortest way. We only have to imitate it.

### Step 2: From event to event

You do not have to simulate every minute. Something only happens when the water reaches a village. So keep a list: *who will be reached, and when, as far as we know today?*

At the beginning, it says: A at 0. Then again and again:

> Take the **earliest** one from the list. It is now finally reached. From there, new water flows: for each neighbour, calculate when it would arrive, and write it down if that is earlier than what was known before.

```text
    finished    the list
    A 0         C 2, B 4
    C 2         B 3, D 10, E 12          B: over C it is only 3
    B 3         D 8, E 12                D: over B it is only 8
    D 8         E 10, F 14, G 15
    E 10        F 13, G 15, H 19
    F 13        G 14, H 18
    G 14        H 16
    H 16
```

This is **Dijkstra's algorithm**.

### Step 3: Why nobody has to be corrected

C is taken out with a distance of 2. How can we be sure that no shorter way to C will turn up later?

Every other way to C leads over somebody who is still in the list. All of them are at least 2 away, because C was the **nearest**. And from there, it is some way further. So it cannot be less than 2.

Read this sentence again: *from there, it is some way further*. It is true because no road is shorter than nothing. With a single road of **negative** length, the whole argument breaks down, and the algorithm gives wrong answers without telling you.

### Step 4: Who is the nearest one?

That question is asked again and again, and the list changes all the time. This is precisely what a [heap](/data-structures/trees/heaps/) is for.

There is one small problem. B was in the heap with 4, and now it should be 3. Finding and changing an entry in the middle of a heap is awkward. So do not. **Put in a second one**, with 3. It comes out first. If the old one with 4 comes out later, B is finished already, and you throw it away.

### Step 5: The way back

As in breadth-first search: for each village, remember from where its best distance came. If the distance gets better, this changes, too. At the end, read it backwards from H.

## What people get wrong

- **"The distance is final when I discover a village."** Only when it is **taken out**. B was discovered with 4, and it is 3.
- **"It works with negative roads if I am careful."** It does not. Adding the same number to all roads does not help either, because ways with many roads then get longer than ways with few. Take [Bellman-Ford](/algorithms/graph/bellman-ford/).
- **"I need a heap that can change entries."** Old entries that are thrown away are simpler, and in practice they are usually just as fast.
- **"I can stop as soon as I see the goal."** You can stop when it comes **out of the heap**. H was seen with 19, then with 18, and 16 is right.
- **"Dijkstra is for maps."** It is for everything in which steps cost something, and the costs add up.

## Try it yourself

{% include viz.html type="dijkstra" %}

1. Run it on the **Road network** from A. Which villages get a better number after they have been discovered?
2. Watch the entries that are thrown away. For whom are there two?
3. Start at another village. Is the way from H to A the same as the one from A to H?
4. Choose **With a negative edge**. At what point does it go wrong?

## Operations and their cost

`n` places, `m` roads.

| | Time | Memory |
| --- | --- | --- |
| With a heap | `O((n + m) log n)` | `O(n + m)` |
| Without one: look through all for the nearest | `O(n²)` | `O(n)` |
| From one place to **all** others | the same | |
| From one place to a single one | the same in the worst case, but you may stop early | |
| Read out one way | `O(length)` | |

Every road puts something into the heap once in each direction at most. A map with a million crossings has about three million roads. A program in Rust or Go does this in a second or two.

If nearly every place has a road to every other one, the simple version without a heap is the better one: `n²` instead of `n² log n`.

## Build it by hand

### Build 1: The map

A map from each place to its neighbours, with the lengths. `AB4` is a road between A and B that is 4 km long, and it is entered in both directions.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
from math import inf

Graph = dict[str, list[tuple[str, int]]]  # each place with its neighbours and the way there


def roads(text: str) -> Graph:
    """AB4 is a road between A and B that is 4 long."""
    graph: Graph = {}
    for road in text.split():
        a, b, length = road[0], road[1], int(road[2:])
        graph.setdefault(a, []).append((b, length))
        graph.setdefault(b, []).append((a, length))
    return graph
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BTreeMap, BinaryHeap, HashSet};

type Graph = BTreeMap<char, Vec<(char, u32)>>; // each place with its neighbours and the way there

/// AB4 is a road between A and B that is 4 long.
fn roads(text: &str) -> Graph {
    let mut graph = Graph::new();
    for road in text.split(' ') {
        let (a, b) = (road.chars().next().unwrap(), road.chars().nth(1).unwrap());
        let length = road[2..].parse().unwrap();
        graph.entry(a).or_default().push((b, length));
        graph.entry(b).or_default().push((a, length));
    }
    graph
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Road struct {
	to     string
	length int
}

type Graph map[string][]Road // each place with its neighbours and the way there

// roads: AB4 is a road between A and B that is 4 long.
func roads(text string) Graph {
	graph := Graph{}
	for _, road := range strings.Fields(text) {
		a, b := road[:1], road[1:2]
		length, _ := strconv.Atoi(road[2:])
		graph[a] = append(graph[a], Road{b, length})
		graph[b] = append(graph[b], Road{a, length})
	}
	return graph
}

// Nearest is a heap of places, with the one that is closest to the start on top.
type Nearest []Road

func (h Nearest) Len() int           { return len(h) }
func (h Nearest) Less(i, j int) bool { return h[i].length < h[j].length }
func (h Nearest) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Nearest) Push(x any)        { *h = append(*h, x.(Road)) }
func (h *Nearest) Pop() any {
	last := (*h)[len(*h)-1]
	*h = (*h)[:len(*h)-1]
	return last
}
```

</div>
</div>

In Go, the heap of the library needs to be told how to compare and swap two entries. That is what the methods of `Nearest` are for. The page about [heaps](/data-structures/trees/heaps/) explains them.

### Build 2: Always the nearest one

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def shortest(graph: Graph, start: str) -> tuple[dict[str, int], dict[str, str]]:
    """The distance of each place from the start, and from where one gets there."""
    distance, came_from = {start: 0}, {}
    done = set()
    nearest = [(0, start)]  # a heap
    while nearest:
        so_far, here = heapq.heappop(nearest)
        if here in done:
            continue  # an old entry: there was a shorter way in the meantime
        done.add(here)  # nothing can be shorter any more
        for there, length in graph[here]:
            if so_far + length < distance.get(there, inf):
                distance[there] = so_far + length
                came_from[there] = here
                heapq.heappush(nearest, (so_far + length, there))
    return distance, came_from
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The distance of each place from the start, and from where one gets there.
fn shortest(graph: &Graph, start: char) -> (BTreeMap<char, u32>, BTreeMap<char, char>) {
    let (mut distance, mut came_from) = (BTreeMap::from([(start, 0)]), BTreeMap::new());
    let mut done = HashSet::new();
    let mut nearest = BinaryHeap::from([Reverse((0, start))]);
    while let Some(Reverse((so_far, here))) = nearest.pop() {
        if !done.insert(here) {
            continue; // an old entry: there was a shorter way in the meantime
        }
        // nothing can be shorter any more
        for &(there, length) in &graph[&here] {
            if distance
                .get(&there)
                .is_none_or(|&known| so_far + length < known)
            {
                distance.insert(there, so_far + length);
                came_from.insert(there, here);
                nearest.push(Reverse((so_far + length, there)));
            }
        }
    }
    (distance, came_from)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// shortest: the distance of each place from the start, and from where one gets there.
func shortest(graph Graph, start string) (distance map[string]int, cameFrom map[string]string) {
	distance, cameFrom = map[string]int{start: 0}, map[string]string{}
	done := map[string]bool{}
	nearest := &Nearest{{start, 0}}
	for nearest.Len() > 0 {
		next := heap.Pop(nearest).(Road)
		here, soFar := next.to, next.length
		if done[here] {
			continue // an old entry: there was a shorter way in the meantime
		}
		done[here] = true // nothing can be shorter any more
		for _, road := range graph[here] {
			known, seen := distance[road.to]
			if far := soFar + road.length; !seen || far < known {
				distance[road.to], cameFrom[road.to] = far, here
				heap.Push(nearest, Road{road.to, far})
			}
		}
	}
	return distance, cameFrom
}
```

</div>
</div>
{% endraw %}

Compare this with breadth-first search. There is a heap instead of the queue, and *better than before* instead of *not known yet*. If all roads have the length 1, both do the same thing.

### Build 3: The way back

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def route(came_from: dict[str, str], start: str, goal: str) -> list[str]:
    way = [goal]
    while way[-1] != start:
        way.append(came_from[way[-1]])  # KeyError if there is no way
    return way[::-1]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn route(came_from: &BTreeMap<char, char>, goal: char) -> String {
    let way: Vec<char> =
        std::iter::successors(Some(goal), |here| came_from.get(here).copied()).collect();
    way.iter()
        .rev()
        .map(char::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func route(cameFrom map[string]string, goal string) string {
	way := []string{goal}
	for here := cameFrom[goal]; here != ""; here = cameFrom[here] {
		way = append(way, here)
	}
	slices.Reverse(way)
	return strings.Join(way, " ")
}
```

</div>
</div>

### Build 4: A judge

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def slowly(graph: Graph, start: str) -> dict[str, int]:
    """Improves the distances until nothing changes. Slow, but simple."""
    distance = {start: 0}
    changed = True
    while changed:
        changed = False
        for here in graph:
            for there, length in graph[here]:
                if distance.get(here, inf) + length < distance.get(there, inf):
                    distance[there] = distance[here] + length
                    changed = True
    return distance
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Improves the distances until nothing changes. Slow, but simple.
fn slowly(graph: &Graph, start: char) -> BTreeMap<char, u32> {
    let mut distance = BTreeMap::from([(start, 0)]);
    let mut changed = true;
    while changed {
        changed = false;
        for (here, roads) in graph {
            let Some(&so_far) = distance.get(here) else {
                continue;
            };
            for &(there, length) in roads {
                if distance
                    .get(&there)
                    .is_none_or(|&known| so_far + length < known)
                {
                    distance.insert(there, so_far + length);
                    changed = true;
                }
            }
        }
    }
    distance
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// slowly improves the distances until nothing changes. Slow, but simple.
func slowly(graph Graph, start string) map[string]int {
	distance := map[string]int{start: 0}
	for changed := true; changed; {
		changed = false
		for here, roads := range graph {
			soFar, reached := distance[here]
			if !reached {
				continue
			}
			for _, road := range roads {
				if known, seen := distance[road.to]; !seen || soFar+road.length < known {
					distance[road.to] = soFar + road.length
					changed = true
				}
			}
		}
	}
	return distance
}
```

</div>
</div>

This is a different and much slower method: go through all roads again and again until nothing gets better. You will meet it on [the next page](/algorithms/graph/bellman-ford/). Here it checks whether the fast one is right.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
graph = roads("AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2")
distance, came_from = shortest(graph, "A")
print("from A:", *(f"{place}{distance[place]}" for place in sorted(distance)))
print("the way to H:", *route(came_from, "A", "H"))

x = 1
for _ in range(200):  # compare with the slow way, on random maps
    graph = {place: [] for place in "ABCDEFGH"}
    for _ in range(12):
        x = x * 48271 % 2147483647
        a, b, length = "ABCDEFGH"[x % 8], "ABCDEFGH"[x // 8 % 8], x // 64 % 20
        graph[a].append((b, length))
    assert shortest(graph, "A")[0] == slowly(graph, "A")
print("right on 200 random maps")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let graph = roads("AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2");
let (distance, came_from) = shortest(&graph, 'A');
let all: Vec<String> = distance
    .iter()
    .map(|(place, far)| format!("{place}{far}"))
    .collect();
println!("from A: {}", all.join(" "));
println!("the way to H: {}", route(&came_from, 'H'));

let mut x = 1usize;
for _ in 0..200 {
    let places: Vec<char> = ('A'..='H').collect(); // compare with the slow way, on random maps
    let mut graph: Graph = places.iter().map(|&place| (place, Vec::new())).collect();
    for _ in 0..12 {
        x = x * 48271 % 2147483647;
        let road = (places[x / 8 % 8], (x / 64 % 20) as u32);
        graph.get_mut(&places[x % 8]).unwrap().push(road);
    }
    assert_eq!(shortest(&graph, 'A').0, slowly(&graph, 'A'));
}
println!("right on 200 random maps");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
graph := roads("AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2")
distance, cameFrom := shortest(graph, "A")
fmt.Print("from A:")
for _, place := range slices.Sorted(maps.Keys(distance)) {
	fmt.Print(" ", place, distance[place])
}
fmt.Println()
fmt.Println("the way to H:", route(cameFrom, "H"))

x := 1
for range 200 { // compare with the slow way, on random maps
	graph := Graph{}
	for range 12 {
		x = x * 48271 % 2147483647
		a, b := "ABCDEFGH"[x%8], "ABCDEFGH"[x/8%8]
		graph[string(a)] = append(graph[string(a)], Road{string(b), x / 64 % 20})
	}
	if distance, _ := shortest(graph, "A"); !maps.Equal(distance, slowly(graph, "A")) {
		panic("wrong")
	}
}
fmt.Println("right on 200 random maps")
```

</div>
</div>

```text
from A: A0 B3 C2 D8 E10 F13 G14 H16
the way to H: A C B D E F G H
right on 200 random maps
```

**Break it on purpose.**

**Break 1: the first number counts.** In Build 2, write `if there not in distance`, and do not ask whether the new way is shorter.

```text
from A: A0 B4 C2 D10 E12 F16 G17 H21
the way to H: A C E H
```

That is what breadth-first search does. B is discovered from A, at 4 km, and it stays at that. The error is passed on. The way to H is now 21 km long, and the program says so with full confidence.

**Break 2: a road that gives something back.** Try four places with one-way streets. The road from C to B has the length −2:

```text
graph = {"A": [("B", 2), ("C", 3)], "B": [("D", 1)], "C": [("B", -2)], "D": []}
distance, came_from = shortest(graph, "A")
print("from A:", *(f"{place}{distance[place]}" for place in sorted(distance)))
```

```text
from A: A0 B1 C3 D3
```

B is finished with 2, and D follows with 3. Only then does it turn out that B could be reached with 1, over C. But B has already had its turn. So D stays at 3, and it would be 2.

**Break 3: do not throw away old entries.** Take out the two lines with `if here in done`. All results stay right, and no test complains. But each old entry looks at all its neighbours again. With 1,000 places that are all connected to each other, this makes 6 million looks instead of 1 million. Mistakes that only cost time are the ones that stay in a program the longest.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
from math import inf

Graph = dict[str, list[tuple[str, int]]]  # each place with its neighbours and the way there


def roads(text: str) -> Graph:
    """AB4 is a road between A and B that is 4 long."""
    graph: Graph = {}
    for road in text.split():
        a, b, length = road[0], road[1], int(road[2:])
        graph.setdefault(a, []).append((b, length))
        graph.setdefault(b, []).append((a, length))
    return graph


def shortest(graph: Graph, start: str) -> tuple[dict[str, int], dict[str, str]]:
    """The distance of each place from the start, and from where one gets there."""
    distance, came_from = {start: 0}, {}
    done = set()
    nearest = [(0, start)]  # a heap
    while nearest:
        so_far, here = heapq.heappop(nearest)
        if here in done:
            continue  # an old entry: there was a shorter way in the meantime
        done.add(here)  # nothing can be shorter any more
        for there, length in graph[here]:
            if so_far + length < distance.get(there, inf):
                distance[there] = so_far + length
                came_from[there] = here
                heapq.heappush(nearest, (so_far + length, there))
    return distance, came_from


def route(came_from: dict[str, str], start: str, goal: str) -> list[str]:
    way = [goal]
    while way[-1] != start:
        way.append(came_from[way[-1]])  # KeyError if there is no way
    return way[::-1]


def slowly(graph: Graph, start: str) -> dict[str, int]:
    """Improves the distances until nothing changes. Slow, but simple."""
    distance = {start: 0}
    changed = True
    while changed:
        changed = False
        for here in graph:
            for there, length in graph[here]:
                if distance.get(here, inf) + length < distance.get(there, inf):
                    distance[there] = distance[here] + length
                    changed = True
    return distance


if __name__ == "__main__":
    graph = roads("AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2")
    distance, came_from = shortest(graph, "A")
    print("from A:", *(f"{place}{distance[place]}" for place in sorted(distance)))
    print("the way to H:", *route(came_from, "A", "H"))

    x = 1
    for _ in range(200):  # compare with the slow way, on random maps
        graph = {place: [] for place in "ABCDEFGH"}
        for _ in range(12):
            x = x * 48271 % 2147483647
            a, b, length = "ABCDEFGH"[x % 8], "ABCDEFGH"[x // 8 % 8], x // 64 % 20
            graph[a].append((b, length))
        assert shortest(graph, "A")[0] == slowly(graph, "A")
    print("right on 200 random maps")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BTreeMap, BinaryHeap, HashSet};

type Graph = BTreeMap<char, Vec<(char, u32)>>; // each place with its neighbours and the way there

/// AB4 is a road between A and B that is 4 long.
fn roads(text: &str) -> Graph {
    let mut graph = Graph::new();
    for road in text.split(' ') {
        let (a, b) = (road.chars().next().unwrap(), road.chars().nth(1).unwrap());
        let length = road[2..].parse().unwrap();
        graph.entry(a).or_default().push((b, length));
        graph.entry(b).or_default().push((a, length));
    }
    graph
}

/// The distance of each place from the start, and from where one gets there.
fn shortest(graph: &Graph, start: char) -> (BTreeMap<char, u32>, BTreeMap<char, char>) {
    let (mut distance, mut came_from) = (BTreeMap::from([(start, 0)]), BTreeMap::new());
    let mut done = HashSet::new();
    let mut nearest = BinaryHeap::from([Reverse((0, start))]);
    while let Some(Reverse((so_far, here))) = nearest.pop() {
        if !done.insert(here) {
            continue; // an old entry: there was a shorter way in the meantime
        }
        // nothing can be shorter any more
        for &(there, length) in &graph[&here] {
            if distance
                .get(&there)
                .is_none_or(|&known| so_far + length < known)
            {
                distance.insert(there, so_far + length);
                came_from.insert(there, here);
                nearest.push(Reverse((so_far + length, there)));
            }
        }
    }
    (distance, came_from)
}

fn route(came_from: &BTreeMap<char, char>, goal: char) -> String {
    let way: Vec<char> =
        std::iter::successors(Some(goal), |here| came_from.get(here).copied()).collect();
    way.iter()
        .rev()
        .map(char::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}

/// Improves the distances until nothing changes. Slow, but simple.
fn slowly(graph: &Graph, start: char) -> BTreeMap<char, u32> {
    let mut distance = BTreeMap::from([(start, 0)]);
    let mut changed = true;
    while changed {
        changed = false;
        for (here, roads) in graph {
            let Some(&so_far) = distance.get(here) else {
                continue;
            };
            for &(there, length) in roads {
                if distance
                    .get(&there)
                    .is_none_or(|&known| so_far + length < known)
                {
                    distance.insert(there, so_far + length);
                    changed = true;
                }
            }
        }
    }
    distance
}

fn main() {
    let graph = roads("AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2");
    let (distance, came_from) = shortest(&graph, 'A');
    let all: Vec<String> = distance
        .iter()
        .map(|(place, far)| format!("{place}{far}"))
        .collect();
    println!("from A: {}", all.join(" "));
    println!("the way to H: {}", route(&came_from, 'H'));

    let mut x = 1usize;
    for _ in 0..200 {
        let places: Vec<char> = ('A'..='H').collect(); // compare with the slow way, on random maps
        let mut graph: Graph = places.iter().map(|&place| (place, Vec::new())).collect();
        for _ in 0..12 {
            x = x * 48271 % 2147483647;
            let road = (places[x / 8 % 8], (x / 64 % 20) as u32);
            graph.get_mut(&places[x % 8]).unwrap().push(road);
        }
        assert_eq!(shortest(&graph, 'A').0, slowly(&graph, 'A'));
    }
    println!("right on 200 random maps");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/heap"
	"fmt"
	"maps"
	"slices"
	"strconv"
	"strings"
)

type Road struct {
	to     string
	length int
}

type Graph map[string][]Road // each place with its neighbours and the way there

// roads: AB4 is a road between A and B that is 4 long.
func roads(text string) Graph {
	graph := Graph{}
	for _, road := range strings.Fields(text) {
		a, b := road[:1], road[1:2]
		length, _ := strconv.Atoi(road[2:])
		graph[a] = append(graph[a], Road{b, length})
		graph[b] = append(graph[b], Road{a, length})
	}
	return graph
}

// Nearest is a heap of places, with the one that is closest to the start on top.
type Nearest []Road

func (h Nearest) Len() int           { return len(h) }
func (h Nearest) Less(i, j int) bool { return h[i].length < h[j].length }
func (h Nearest) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Nearest) Push(x any)        { *h = append(*h, x.(Road)) }
func (h *Nearest) Pop() any {
	last := (*h)[len(*h)-1]
	*h = (*h)[:len(*h)-1]
	return last
}

// shortest: the distance of each place from the start, and from where one gets there.
func shortest(graph Graph, start string) (distance map[string]int, cameFrom map[string]string) {
	distance, cameFrom = map[string]int{start: 0}, map[string]string{}
	done := map[string]bool{}
	nearest := &Nearest{{start, 0}}
	for nearest.Len() > 0 {
		next := heap.Pop(nearest).(Road)
		here, soFar := next.to, next.length
		if done[here] {
			continue // an old entry: there was a shorter way in the meantime
		}
		done[here] = true // nothing can be shorter any more
		for _, road := range graph[here] {
			known, seen := distance[road.to]
			if far := soFar + road.length; !seen || far < known {
				distance[road.to], cameFrom[road.to] = far, here
				heap.Push(nearest, Road{road.to, far})
			}
		}
	}
	return distance, cameFrom
}

func route(cameFrom map[string]string, goal string) string {
	way := []string{goal}
	for here := cameFrom[goal]; here != ""; here = cameFrom[here] {
		way = append(way, here)
	}
	slices.Reverse(way)
	return strings.Join(way, " ")
}

// slowly improves the distances until nothing changes. Slow, but simple.
func slowly(graph Graph, start string) map[string]int {
	distance := map[string]int{start: 0}
	for changed := true; changed; {
		changed = false
		for here, roads := range graph {
			soFar, reached := distance[here]
			if !reached {
				continue
			}
			for _, road := range roads {
				if known, seen := distance[road.to]; !seen || soFar+road.length < known {
					distance[road.to] = soFar + road.length
					changed = true
				}
			}
		}
	}
	return distance
}

func main() {
	graph := roads("AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2")
	distance, cameFrom := shortest(graph, "A")
	fmt.Print("from A:")
	for _, place := range slices.Sorted(maps.Keys(distance)) {
		fmt.Print(" ", place, distance[place])
	}
	fmt.Println()
	fmt.Println("the way to H:", route(cameFrom, "H"))

	x := 1
	for range 200 { // compare with the slow way, on random maps
		graph := Graph{}
		for range 12 {
			x = x * 48271 % 2147483647
			a, b := "ABCDEFGH"[x%8], "ABCDEFGH"[x/8%8]
			graph[string(a)] = append(graph[string(a)], Road{string(b), x / 64 % 20})
		}
		if distance, _ := shortest(graph, "A"); !maps.Equal(distance, slowly(graph, "A")) {
			panic("wrong")
		}
	}
	fmt.Println("right on 200 random maps")
}
```

</div>
</div>
{% endraw %}

In Rust, the heap gives out the **largest** one. `Reverse` turns it round. In Go, a heap needs five small methods.

## In your standard library

There is no Dijkstra in any of the three, but there are the parts:

| | Heap |
| --- | --- |
| Python | `heapq`, the smallest first |
| Rust | `std::collections::BinaryHeap`, with `std::cmp::Reverse` |
| Go | `container/heap`, with your own type |

If two entries have the same distance, Python compares the next field. If that is something that cannot be compared, you get an error. Put a counter in between.

## Put it to work

### One voucher

*You fly from Oslo to Rome. You have a voucher that halves the price of a single flight. How cheap can it get?*

The obvious idea: find the cheapest way, and use the voucher for its most expensive flight. That gives Oslo, Berlin, Paris, Rome for 310, minus 60, so 250 euros. It can be done for less.

The trick is to look at the question in a different way. *Being in Paris with a voucher* is something else than *being in Paris without one*. So make **two nodes** out of each city. A normal flight leads from Paris with a voucher to Rome with a voucher. A flight that is paid with it leads from one half of the graph to the other, and there is no way back.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
from math import inf

FLIGHTS = [("oslo", "berlin", 120), ("oslo", "paris", 300), ("berlin", "paris", 100), ("berlin", "rome", 260), ("paris", "rome", 90)]


def cheapest(start: str, goal: str) -> tuple[int, list[str]]:
    """One of the flights may be paid with a voucher, for half the price."""
    first = (start, False)  # a place, and: has the voucher been used?
    price, came_from = {first: 0}, {}
    nearest = [(0, first)]
    while nearest:
        so_far, state = heapq.heappop(nearest)
        here, used = state
        if here == goal:
            break  # the first time that we get there is the cheapest
        if so_far > price[state]:  # an old entry, seen by its price. So no set is needed
            continue
        for a, b, full in FLIGHTS:
            choices = [(full, used)] if used else [(full, False), (full // 2, True)]
            for cost, now_used in choices if a == here else []:
                after = (b, now_used)
                if so_far + cost < price.get(after, inf):
                    price[after], came_from[after] = so_far + cost, state
                    heapq.heappush(nearest, (so_far + cost, after))
    way = [state]
    while way[-1] != first:
        way.append(came_from[way[-1]])
    way.reverse()
    names = [b + (" (voucher)" if used != before else "") for (_, before), (b, used) in zip(way, way[1:])]
    return so_far, [start, *names]


if __name__ == "__main__":
    price, way = cheapest("oslo", "rome")
    print(f"{price} euros:", ", ".join(way))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap};

const FLIGHTS: [(&str, &str, u32); 5] = [
    ("oslo", "berlin", 120),
    ("oslo", "paris", 300),
    ("berlin", "paris", 100),
    ("berlin", "rome", 260),
    ("paris", "rome", 90),
];

type State = (&'static str, bool); // a place, and: has the voucher been used?

/// One of the flights may be paid with a voucher, for half the price.
fn cheapest(start: &'static str, goal: &str) -> Option<(u32, Vec<String>)> {
    let first: State = (start, false);
    let mut price = HashMap::from([(first, 0)]);
    let mut came_from: HashMap<State, State> = HashMap::new();
    let mut nearest = BinaryHeap::from([Reverse((0, first))]);
    while let Some(Reverse((so_far, state))) = nearest.pop() {
        let (here, used) = state;
        if here == goal {
            // the first time that we get there is the cheapest
            let mut names = Vec::new();
            let mut now = state;
            while let Some(&before) = came_from.get(&now) {
                names.push(format!(
                    "{}{}",
                    now.0,
                    if now.1 != before.1 { " (voucher)" } else { "" }
                ));
                now = before;
            }
            names.push(start.to_string());
            names.reverse();
            return Some((so_far, names));
        }
        if so_far > price[&state] {
            continue;
        }
        for (_, there, full) in FLIGHTS.into_iter().filter(|flight| flight.0 == here) {
            for (cost, now_used) in [(full, used), (full / 2, true)] {
                if used && cost < full {
                    continue; // only once
                }
                let after = (there, now_used);
                if price.get(&after).is_none_or(|&known| so_far + cost < known) {
                    price.insert(after, so_far + cost);
                    came_from.insert(after, state);
                    nearest.push(Reverse((so_far + cost, after)));
                }
            }
        }
    }
    None
}

fn main() {
    let (price, way) = cheapest("oslo", "rome").unwrap();
    println!("{price} euros: {}", way.join(", "));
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

type Flight struct {
	from, to string
	price    int
}

var flights = []Flight{
	{"oslo", "berlin", 120}, {"oslo", "paris", 300}, {"berlin", "paris", 100}, {"berlin", "rome", 260}, {"paris", "rome", 90},
}

// State is a place, and: has the voucher been used?
type State struct {
	place string
	used  bool
}

// cheapest: one of the flights may be paid with a voucher, for half the price.
// With so few places, looking for the nearest one in a map is simpler than a heap.
func cheapest(start, goal string) (int, []string) {
	price, cameFrom := map[State]int{{start, false}: 0}, map[State]State{}
	open := map[State]bool{{start, false}: true}
	for len(open) > 0 {
		var here State
		for state := range open {
			if here.place == "" || price[state] < price[here] {
				here = state
			}
		}
		delete(open, here)
		if here.place == goal { // the first time that we get there is the cheapest
			var names []string
			now := here
			for before, ok := cameFrom[now]; ok; before, ok = cameFrom[now] {
				name := now.place
				if now.used != before.used {
					name += " (voucher)"
				}
				names, now = append(names, name), before
			}
			names = append(names, start)
			slices.Reverse(names)
			return price[here], names
		}
		for _, f := range flights {
			if f.from != here.place {
				continue
			}
			choices := map[State]int{{f.to, here.used}: price[here] + f.price}
			if !here.used {
				choices[State{f.to, true}] = price[here] + f.price/2
			}
			for after, cost := range choices {
				if known, seen := price[after]; !seen || cost < known {
					price[after], cameFrom[after], open[after] = cost, here, true
				}
			}
		}
	}
	return 0, nil
}

func main() {
	price, way := cheapest("oslo", "rome")
	fmt.Printf("%d euros: %s\n", price, strings.Join(way, ", "))
}
```

</div>
</div>
{% endraw %}

```text
240 euros: oslo, paris (voucher), rome
```

Dijkstra itself did not change at all. This is the most useful trick on this page. If you have to remember something on the way (fuel, keys, the number of changes), **put it into the node**.

### The timetable

*Buses run at certain times. When can you be at the museum at the earliest?*

Here the length of a road is not fixed. It depends on when you get there: if you have just missed the bus, you have to wait. Does Dijkstra still work?

Yes, as long as **whoever arrives earlier is never worse off**. That holds for buses, since you can simply wait. So the reason from Step 3 is still valid: from somebody who comes later, nobody can be reached earlier.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
from math import inf

# from, to, first departure, then every so many minutes, minutes of travel
LINES = [("home", "station", 5, 10, 12), ("home", "market", 0, 30, 5), ("market", "museum", 10, 20, 15), ("station", "museum", 7, 15, 6)]


def arrivals(start: str, time: int) -> dict[str, tuple[int, str]]:
    """How early can one be at each place, and with which bus?"""
    best = {start: (time, "")}
    nearest = [(time, start)]
    while nearest:
        now, here = heapq.heappop(nearest)
        if now > best[here][0]:
            continue
        for a, b, first, every, travel in LINES:
            if a == here:
                departs = first
                while departs < now:  # the next one that leaves now or later
                    departs += every
                if departs + travel < best.get(b, (inf, ""))[0]:
                    best[b] = (departs + travel, f"{a} {departs}")
                    heapq.heappush(nearest, (departs + travel, b))
    return best


if __name__ == "__main__":
    for time in (0, 6):
        best = arrivals("home", time)
        print(f"leaving at {time}:", ", ".join(f"{place} at {when} ({bus})" for place, (when, bus) in sorted(best.items()) if bus))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BTreeMap, BinaryHeap};

struct Line {
    from: &'static str,
    to: &'static str,
    first: u32, // first departure, and then every so many minutes
    every: u32,
    travel: u32,
}

const LINES: [Line; 4] = [
    Line {
        from: "home",
        to: "station",
        first: 5,
        every: 10,
        travel: 12,
    },
    Line {
        from: "home",
        to: "market",
        first: 0,
        every: 30,
        travel: 5,
    },
    Line {
        from: "market",
        to: "museum",
        first: 10,
        every: 20,
        travel: 15,
    },
    Line {
        from: "station",
        to: "museum",
        first: 7,
        every: 15,
        travel: 6,
    },
];

/// How early can one be at each place, and with which bus?
fn arrivals(start: &'static str, time: u32) -> BTreeMap<&'static str, (u32, String)> {
    let mut best = BTreeMap::from([(start, (time, String::new()))]);
    let mut nearest = BinaryHeap::from([Reverse((time, start))]);
    while let Some(Reverse((now, here))) = nearest.pop() {
        if now > best[here].0 {
            continue;
        }
        for line in LINES.iter().filter(|line| line.from == here) {
            let waits = now.saturating_sub(line.first).div_ceil(line.every);
            let departs = line.first + waits * line.every; // the next one that leaves now or later
            let arrives = departs + line.travel;
            if best.get(line.to).is_none_or(|known| arrives < known.0) {
                best.insert(line.to, (arrives, format!("{here} {departs}")));
                nearest.push(Reverse((arrives, line.to)));
            }
        }
    }
    best
}

fn main() {
    for time in [0, 6] {
        let mut way = Vec::new();
        for (place, (when, bus)) in arrivals("home", time) {
            if !bus.is_empty() {
                way.push(format!("{place} at {when} ({bus})"));
            }
        }
        println!("leaving at {time}: {}", way.join(", "));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"container/heap"
	"fmt"
	"maps"
	"slices"
	"strings"
)

type Line struct {
	from, to             string
	first, every, travel int // first departure, then every so many minutes
}

var lines = []Line{
	{"home", "station", 5, 10, 12}, {"home", "market", 0, 30, 5}, {"market", "museum", 10, 20, 15}, {"station", "museum", 7, 15, 6},
}

type Arrival struct {
	time       int
	place, bus string
}

// Nearest is a heap with the earliest arrival on top.
type Nearest []Arrival

func (h Nearest) Len() int           { return len(h) }
func (h Nearest) Less(i, j int) bool { return h[i].time < h[j].time }
func (h Nearest) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Nearest) Push(x any)        { *h = append(*h, x.(Arrival)) }
func (h *Nearest) Pop() any {
	last := (*h)[len(*h)-1]
	*h = (*h)[:len(*h)-1]
	return last
}

// arrivals: how early can one be at each place, and with which bus?
func arrivals(start string, time int) map[string]Arrival {
	best := map[string]Arrival{}
	nearest := &Nearest{{time, start, ""}}
	for nearest.Len() > 0 {
		here := heap.Pop(nearest).(Arrival)
		if _, done := best[here.place]; done {
			continue
		}
		best[here.place] = here
		for _, line := range lines {
			if line.from != here.place {
				continue
			}
			departs := line.first
			for departs < here.time { // the next one that leaves now or later
				departs += line.every
			}
			bus := fmt.Sprintf("%s %d", here.place, departs)
			heap.Push(nearest, Arrival{departs + line.travel, line.to, bus})
		}
	}
	return best
}

func main() {
	for _, time := range []int{0, 6} {
		best := arrivals("home", time)
		var way []string
		for _, place := range slices.Sorted(maps.Keys(best)) {
			if a := best[place]; a.bus != "" {
				way = append(way, fmt.Sprintf("%s at %d (%s)", place, a.time, a.bus))
			}
		}
		fmt.Printf("leaving at %d: %s\n", time, strings.Join(way, ", "))
	}
}
```

</div>
</div>
{% endraw %}

```text
leaving at 0: market at 5 (home 0), museum at 25 (market 10), station at 17 (home 5)
leaving at 6: market at 35 (home 30), museum at 43 (station 37), station at 27 (home 15)
```

At time 0, the way over the market is better. Six minutes later, the bus to the market has gone, and the way over the station wins.

## Where it is used

- **Route planners.** They use Dijkstra as a basis, and prepare a lot in advance, so that a way across Europe takes only milliseconds.
- **The internet.** Within a large network, each router calculates the ways to all others with it ([OSPF](/networking/ip/ospf/)).
- **Games**: ways over swamps, streets and mountains.
- **Images**: magnetic scissors follow the cheapest line along an edge.
- **Text and speech**: the most probable sequence is a shortest path. Probabilities are multiplied, and not added. That is fine, since they never get larger by going on. Always take the *largest* one first.
- **Puzzles** in which moves cost different amounts.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Steps have costs, and going on never makes a way cheaper. That is so for sums without negative numbers.
- From one place to one or to all others.
- States with something to remember, such as the voucher.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Costs can be negative: [Bellman-Ford](/algorithms/graph/bellman-ford/).
- All steps cost the same: [breadth first](/algorithms/graph/traversals-bfs-dfs/) is simpler and faster.
- One goal, far away, and you know roughly in which direction it lies: [A*](/ai/search/a-star/).

</div>
</div>

## Drawbacks

- **It is blind.** On the way from Paris to Berlin, it also searches in Spain. The wave is round.
- **A single negative number** makes the result wrong, without an error message.
- **It needs a cost that never gets better when you go on.** Sums without negative numbers are like that. So is "the steepest piece so far", where you take the larger of two numbers instead of adding them. And so is the chance that all connections work, where you multiply, and take the *largest* first. *As few changes as possible, and among those the shortest* works with pairs. *Beautiful* does not work.
- **If a road changes**, everything has to be calculated again.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| All steps cost the same | [Breadth first](/algorithms/graph/traversals-bfs-dfs/) | `O(n + m)`, without a heap. |
| Costs are 0 or 1 | Breadth first with a deque | 0 goes to the front, 1 to the back. |
| One goal, with a good guess | [A*](/ai/search/a-star/) | The wave is pulled towards the goal. |
| Negative costs | [Bellman-Ford](/algorithms/graph/bellman-ford/) | Slower, but right. |
| No circles | In [topological order](/algorithms/graph/topological-sort/) | One pass, even with negative costs. |
| From each to each, few places | Floyd-Warshall, on the page about [Bellman-Ford](/algorithms/graph/bellman-ford/) | Three loops. |
| Everybody connected, as cheaply as possible | [Minimum spanning tree](/algorithms/graph/minimum-spanning-tree/) | A different question. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "the cheapest way", "the quickest way" | The steps cost different amounts. |
| "how early can I be there?" | Times add up like lengths. |
| "the way whose worst part is as good as possible" | Take the larger one, instead of the sum. |

**Change one sentence.** "The shortest way from A to every village." Dijkstra. "The shortest *cable* that connects all villages." Nobody travels here, and that is a [spanning tree](/algorithms/graph/minimum-spanning-tree/). "On one of the roads, you *get* money." Then going on can make a way better, and that is [Bellman-Ford](/algorithms/graph/bellman-ford/).

**The question that decides.** Can a way ever become better by going on? If never, the nearest one is final, and Dijkstra is right.

## Check yourself

<details class="check">
<summary>D is in the list with 10, and is then reached with 8. How many entries for D are in the heap?</summary>
<p>Two. The one with 8 comes out first. The one with 10 is thrown away later.</p>
</details>

<details class="check">
<summary>Why may you stop when the goal comes out of the heap?</summary>
<p>Everybody still in the heap is at least as far away. No way over them can be shorter.</p>
</details>

<details class="check">
<summary>May a road have the length 0?</summary>
<p>Yes. "Some way further" then means "not less", and that is enough.</p>
</details>

<details class="check">
<summary>You add 1 to each road. Does the shortest way stay the same?</summary>
<p>Not always. The way with seven roads becomes 7 longer, and the one with three only 3.</p>
</details>

<details class="check">
<summary>The distances from A are known. How do you see whether the road from E to F lies on a shortest way?</summary>
<p>If distance(E) + length = distance(F). 10 + 3 = 13, so it does.</p>
</details>

## Practice

The expected results are in brackets. “The map” is the one of this page, with the villages A to H.

1. **Everybody within 10 km.** Which villages are they? (On the map, from A: C 2, B 3, D 8 and E 10)
2. **When does everyone have the news?** A message goes from one computer to all others, along lines of different speed. When does the last one get it? (Take the map, with minutes instead of km. From A, everyone has it after 16 minutes, and from D after 8.)
3. **The gentlest path.** You walk over a grid of heights, from the top left to the bottom right. What counts is not the sum, but the **greatest** difference between two neighbouring fields on your way. (For the rows `1 2 2`, `3 8 2` and `5 3 5`, it is 2.)
4. **How many shortest ways** are there from A to H, if the road from D to F is only 5 km long, and not 6? (2, and both are 16 km long)
5. **Not too many roads.** What is the shortest way from A to H with at most 3 roads? And with at most 4? (21 km, and 18 km)
6. **Several hospitals.** For each village, find the distance to the nearest one, with a single run. (With hospitals in A and H: A 0, B 3, C 2, D 8, E 6, F 3, G 2, H 0)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Stop as soon as more than 10 comes out of the heap.</p>
<p><strong>2.</strong> The largest one of all distances.</p>
<p><strong>3.</strong> Instead of <code>so_far + length</code>, take the larger of the two. The argument from Step 3 still holds. Why?</p>
<p><strong>4.</strong> Keep a number along with the distance. If it is equal, add. If it is better, replace.</p>
<p><strong>5.</strong> The state is the village and the number of roads so far. So the same village can be in the heap several times, once for each number of roads.</p>
<p><strong>6.</strong> Put all of them in the heap at the start, each with 0.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def within(graph: Graph, start: str, most: int) -> dict[str, int]:  # 1.
    done: dict[str, int] = {}
    nearest = [(0, start)]
    while nearest:
        so_far, here = heapq.heappop(nearest)
        if so_far > most:
            break  # everything that is still in the heap is even further away
        if here not in done:
            done[here] = so_far
            for there, length in graph[here]:
                heapq.heappush(nearest, (so_far + length, there))
    return done


def gentlest(heights: list[list[int]]) -> int:  # 3. the larger one, not the sum
    goal = (len(heights) - 1, len(heights[0]) - 1)
    done, nearest = set(), [(0, (0, 0))]
    while nearest:
        worst, here = heapq.heappop(nearest)
        if here == goal:
            return worst
        if here in done:
            continue
        done.add(here)
        y, x = here
        for b, a in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if 0 <= b < len(heights) and 0 <= a < len(heights[0]):
                step = abs(heights[b][a] - heights[y][x])
                heapq.heappush(nearest, (max(worst, step), (b, a)))
    raise ValueError("an empty grid")


# 4.
def count_shortest(graph: Graph, start: str, goal: str) -> tuple[int, int]:
    distance, ways = {start: 0}, {start: 1}
    done, nearest = set(), [(0, start)]
    while nearest:
        so_far, here = heapq.heappop(nearest)
        if here in done:
            continue
        done.add(here)
        for there, length in graph[here]:
            new = so_far + length
            if new < distance.get(there, inf):
                distance[there], ways[there] = new, ways[here]
                heapq.heappush(nearest, (new, there))
            elif new == distance[there]:
                ways[there] += ways[here]  # just as short, over another village
    return distance[goal], ways[goal]


# 5.
def few_roads(graph: Graph, start: str, goal: str, most: int) -> int | None:
    done, nearest = set(), [(0, start, 0)]
    while nearest:
        so_far, here, roads_used = heapq.heappop(nearest)
        if here == goal:
            return so_far
        if (here, roads_used) in done or roads_used == most:
            continue
        done.add((here, roads_used))
        for there, length in graph[here]:
            heapq.heappush(nearest, (so_far + length, there, roads_used + 1))
    return None


def nearest_of(graph: Graph, starts: list[str]) -> dict[str, int]:  # 6.
    done: dict[str, int] = {}
    nearest = [(0, start) for start in starts]  # all of them are 0 km away
    while nearest:
        so_far, here = heapq.heappop(nearest)
        if here not in done:
            done[here] = so_far
            for there, length in graph[here]:
                heapq.heappush(nearest, (so_far + length, there))
    return dict(sorted(done.items()))


if __name__ == "__main__":
    text = "AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2"
    graph = roads(text)
    print(within(graph, "A", 10))
    for start in "AD":  # 2. the last one is the one with the largest distance
        print(start, max(shortest(graph, start)[0].values()), end=" ")
    print()
    print(gentlest([[1, 2, 2], [3, 8, 2], [5, 3, 5]]))
    print(count_shortest(roads(text.replace("DF6", "DF5")), "A", "H"))
    print(few_roads(graph, "A", "H", 3), few_roads(graph, "A", "H", 4))
    print(nearest_of(graph, ["A", "H"]))
```

In exercise 3, the argument of Step 3 still holds, because a way never gets better by going on: the greatest difference so far can only stay or grow. In exercise 4, `ways[here]` may be handed on because `here` is done. All ways that lead to it have been counted by then, since every road is longer than 0.

</details>
