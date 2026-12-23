---
title: Minimum Spanning Tree
description: Connect everything with as little cable as possible. Two greedy methods, one reason why both are right, and the trick of the additional place.
level: Intermediate
time: 40 min
prereqs:
  - /algorithms/greedy/from-zero/
  - /data-structures/misc/union-find/
  - /data-structures/trees/heaps/
next:
  - /algorithms/graph/strongly-connected-components/
---

## The problem

The eight villages from the page about [Dijkstra](/algorithms/graph/dijkstra/) are getting fibre-optic cables. The cables run along the roads. In the end, every village must be connected with every other one, directly or over others. A metre of digging is expensive, so we want **as little cable as possible**.

```text
    A–B 4    A–C 2    B–C 1    B–D 5    C–D 8    C–E 10   D–E 2
    D–F 6    E–F 3    D–G 7    F–G 1    F–H 5    E–H 9    G–H 2
```

Along all roads, it would be 65 km. But that is far too much. A, B and C are connected to each other in a triangle, so one of these three cables is superfluous.

This is not the question about the shortest way. Nobody asks how long the way from A to H is. Only the total counts.

## Building the idea

### Step 1: What the solution looks like

If there is a circle in the network, you can leave out any one of its cables. The others still connect everybody. So the best solution contains **no circle**. And a network that is connected and has no circle is a **tree**.

For eight villages, it has exactly seven cables. The first one connects two villages, and each further one connects one more group. It does not work with fewer, and more are not necessary.

Such a tree is called a *spanning tree*, because it reaches everywhere. We are looking for the one with the smallest total.

### Step 2: The border

Divide the villages into two groups, in any way you like. For example, A, B and C on the one side, and all others on the other. Three roads cross this border: B–D with 5, C–D with 8, and C–E with 10.

At least one of them has to be built. Otherwise, the two sides would not be connected. And which one? **The shortest: B–D.**

Suppose somebody has a finished plan without B–D. **Put B–D in as well.** Before that, there was a way from B to D already, since everybody is connected. Now there is a second one, so there is a circle: from B over the new cable to D, and back on the old way.

This circle crosses the border on the new cable. It has to come back, so it crosses the border a second time, on an old cable, for example C–D. Take that one out. In a circle, any one cable can be left out, so everything is still connected. And the plan has become 3 km shorter. So a plan without B–D cannot be the best one.

> For every border, the shortest road that crosses it belongs to the best solution.

Both methods on this page are nothing but this one sentence. They only choose the borders in different ways.

### Step 3: Always the shortest one (Kruskal)

Sort all roads by length, and go through them. Take each one, **unless both ends are connected already**.

```text
    B–C 1    take          B C
    F–G 1    take          B C      F G
    A–C 2    take          A B C    F G
    D–E 2    take          A B C    F G    D E
    G–H 2    take          A B C    F G H    D E
    E–F 3    take          A B C    D E F G H
    A–B 4    leave it      they are connected already
    B–D 5    take          everybody
```

Together, that is 16 km.

And why is that right? When you take a road, its two ends are in different groups. Draw the border around one of them. All shorter roads have had their turn, and none of them crosses this border, since otherwise the groups would be joined. So this is the shortest one across.

How do you find out quickly whether two villages are connected already? With [union-find](/data-structures/misc/union-find/). It was made for this.

### Step 4: Grow from one place (Prim)

Begin with A. The border runs between *inside* and *outside*. At first, only A is inside. Then, again and again: take the shortest road that leads outside. Its other end is now inside, too.

```text
A → C 2   C → B 1   B → D 5   D → E 2   E → F 3   F → G 1   G → H 2
```

You need a [heap](/data-structures/trees/heaps/) for *the shortest one that leads outside*. The program is almost the same as [Dijkstra's](/algorithms/graph/dijkstra/). Only one thing is different, and it is important: here the length of the **road** counts, and there the length of the **entire way** from the start.

### Step 5: Which one?

Both give the same total. If the roads are in a list, Kruskal is more pleasant. If they are stored as neighbours, or if nearly everybody is connected to everybody, take Prim.

If several roads have the same length, there may be several best trees. They all have the same total.

## What people get wrong

- **"The minimum spanning tree contains the shortest ways."** It does not. In a triangle with sides of 2, 2 and 3, the side with 3 is left out. The direct way between its two ends was 3, and now it is 4.
- **"Only adding the nearest neighbour of each village is enough."** Then there are groups that are not connected with each other: B–C, D–E and F–G are each other's nearest neighbours.
- **"With negative lengths, it does not work."** It does. Nothing here is based on lengths being positive. That is different with Dijkstra.
- **"It works with one-way streets, too."** It does not. That is a different and harder problem.
- **"I may add places on the way."** A fork in the middle of a field can save cable. But then it is a different problem, which is very hard (Steiner trees).

## Try it yourself

{% include viz.html type="minimum-spanning-tree" %}

1. Run it with **Shortest road first (Kruskal)**. Which road is the first one to be left out, and why?
2. Choose **Grow from one place (Prim)**. Before each step, look for the shortest road that leads outside.
3. Set **Start, for Prim** to H. Does the total change? Do the roads change?
4. Look at the finished tree. Which is the longest road in it, and what is separated if you take it away?

## Operations and their cost

`n` places, `m` roads.

| | Time | Memory |
| --- | --- | --- |
| Kruskal | `O(m log m)`: sorting | `O(n)` |
| Kruskal, already sorted | nearly `O(m)` | `O(n)` |
| Prim with a heap | `O(m log m)` | `O(m)` |
| Prim without a heap | `O(n²)` | `O(n)` |

With a million roads, the largest part is sorting, and takes about a second. If you have 5,000 points in the plane, and each one could be connected to each other one, there are 12 million roads. Then Prim without a heap is the best choice: for each point outside, remember only its shortest road to the inside. In each step, look through all of these, take the smallest, and then check whether the new point offers the others a shorter road. It does not have to store the roads at all.

## Build it by hand

### Build 1: Who belongs together?

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Groups:
    """Who is connected with whom? (union-find)"""

    def __init__(self, names: str) -> None:
        self.above = {name: name for name in names}

    def leader(self, name: str) -> str:
        while self.above[name] != name:
            self.above[name] = self.above[self.above[name]]  # shorten the way for next time
            name = self.above[name]
        return name

    def join(self, a: str, b: str) -> bool:
        a, b = self.leader(a), self.leader(b)
        self.above[a] = b
        return a != b
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Who is connected with whom? (union-find)
struct Groups(BTreeMap<char, char>);

impl Groups {
    fn new(names: &str) -> Self {
        Groups(names.chars().map(|name| (name, name)).collect())
    }

    fn leader(&mut self, mut name: char) -> char {
        while self.0[&name] != name {
            let higher = self.0[&self.0[&name]];
            self.0.insert(name, higher); // shorten the way for next time
            name = higher;
        }
        name
    }

    fn join(&mut self, a: char, b: char) -> bool {
        let (a, b) = (self.leader(a), self.leader(b));
        self.0.insert(a, b);
        a != b
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Groups knows who is connected with whom (union-find).
type Groups map[string]string

func NewGroups(names string) Groups {
	groups := Groups{}
	for _, name := range strings.Split(names, "") {
		groups[name] = name
	}
	return groups
}

func (g Groups) Leader(name string) string {
	for g[name] != name {
		g[name] = g[g[name]] // shorten the way for next time
		name = g[name]
	}
	return name
}

func (g Groups) Join(a, b string) bool {
	a, b = g.Leader(a), g.Leader(b)
	g[a] = b
	return a != b
}
```

</div>
</div>

This is a short version of [union-find](/data-structures/misc/union-find/). `join` also says whether there was anything to join.

### Build 2: The shortest first

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Road = tuple[int, str, str]  # length first, so that they can be sorted


def shortest_first(places: str, roads: list[Road]) -> list[Road]:
    """Takes the shortest road, unless both ends are connected already (Kruskal)."""
    groups = Groups(places)
    return [(length, a, b) for length, a, b in sorted(roads) if groups.join(a, b)]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Road = (u32, char, char); // length first, so that they can be sorted

/// Takes the shortest road, unless both ends are connected already (Kruskal).
fn shortest_first(places: &str, roads: &[Road]) -> Vec<Road> {
    let mut groups = Groups::new(places);
    let mut sorted = roads.to_vec();
    sorted.sort();
    sorted.retain(|&(_, a, b)| groups.join(a, b));
    sorted
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Road struct {
	length int
	a, b   string
}

func shorter(x, y Road) int {
	return cmp.Or(cmp.Compare(x.length, y.length), cmp.Compare(x.a, y.a), cmp.Compare(x.b, y.b))
}

// shortestFirst takes the shortest road, unless both ends are connected already (Kruskal).
func shortestFirst(places string, roads []Road) (chosen []Road) {
	groups := NewGroups(places)
	for _, road := range slices.SortedFunc(slices.Values(roads), shorter) {
		if groups.Join(road.a, road.b) {
			chosen = append(chosen, road)
		}
	}
	return chosen
}
```

</div>
</div>

Three lines. The work is done by sorting and by the groups.

### Build 3: Grow

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


def grow(places: str, roads: list[Road]) -> list[Road]:
    """Begins at one place, and always takes the shortest road that leads outside (Prim)."""
    roads_at: dict[str, list[Road]] = {place: [] for place in places}
    for length, a, b in roads:
        roads_at[a].append((length, a, b))
        roads_at[b].append((length, b, a))  # always from here to there
    inside, chosen = {places[0]}, []
    outward = roads_at[places[0]][:]
    heapq.heapify(outward)
    while outward:
        length, here, there = heapq.heappop(outward)
        if there in inside:
            continue  # in the meantime, we got there by another road
        inside.add(there)
        chosen.append((length, here, there))
        for road in roads_at[there]:
            heapq.heappush(outward, road)
    return chosen
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Begins at one place, and always takes the shortest road that leads outside (Prim).
fn grow(places: &str, roads: &[Road]) -> Vec<Road> {
    let mut roads_at: BTreeMap<char, Vec<Road>> = BTreeMap::new();
    for &(length, a, b) in roads {
        roads_at.entry(a).or_default().push((length, a, b));
        roads_at.entry(b).or_default().push((length, b, a)); // always from here to there
    }
    let first = places.chars().next().unwrap();
    let (mut inside, mut chosen) = (BTreeSet::from([first]), Vec::new());
    let mut outward: BinaryHeap<Reverse<Road>> =
        roads_at[&first].iter().copied().map(Reverse).collect();
    while let Some(Reverse((length, here, there))) = outward.pop() {
        if !inside.insert(there) {
            continue; // in the meantime, we got there by another road
        }
        chosen.push((length, here, there));
        outward.extend(roads_at[&there].iter().copied().map(Reverse));
    }
    chosen
}

fn total(roads: &[Road]) -> u32 {
    roads.iter().map(|road| road.0).sum()
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Outward is a heap of roads, with the shortest one on top.
type Outward []Road

func (h Outward) Len() int           { return len(h) }
func (h Outward) Less(i, j int) bool { return shorter(h[i], h[j]) < 0 }
func (h Outward) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Outward) Push(x any)        { *h = append(*h, x.(Road)) }
func (h *Outward) Pop() any {
	last := (*h)[len(*h)-1]
	*h = (*h)[:len(*h)-1]
	return last
}

// grow begins at one place, and always takes the shortest road that leads outside (Prim).
func grow(places string, roads []Road) (chosen []Road) {
	roadsAt := map[string][]Road{}
	for _, r := range roads {
		roadsAt[r.a] = append(roadsAt[r.a], r)
		roadsAt[r.b] = append(roadsAt[r.b], Road{r.length, r.b, r.a}) // always from here to there
	}
	inside := map[string]bool{places[:1]: true}
	outward := Outward(slices.Clone(roadsAt[places[:1]]))
	heap.Init(&outward)
	for len(outward) > 0 {
		road := heap.Pop(&outward).(Road)
		if inside[road.b] {
			continue // in the meantime, we got there by another road
		}
		inside[road.b] = true
		chosen = append(chosen, road)
		for _, next := range roadsAt[road.b] {
			heap.Push(&outward, next)
		}
	}
	return chosen
}

func total(roads []Road) (sum int) {
	for _, road := range roads {
		sum += road.length
	}
	return sum
}
```

</div>
</div>

As with Dijkstra, there are old entries in the heap: roads that led outside when they were put in, but do not do so any more. They are thrown away.

**Not everybody can be reached?** With `n` places, there must be `n − 1` roads at the end. If there are fewer, it is not possible to connect all of them. Neither of the two methods notices this by itself. Imagine two islands, A–B and C–D, without a bridge. Then `shortest_first` returns two roads, one on each island. And `grow` returns only one, since it never leaves the first island. So count the roads before you use the result.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
text = "AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2"
roads = [(int(road[2:]), road[0], road[1]) for road in text.split()]
for name, method in [("shortest first", shortest_first), ("growing", grow)]:
    chosen = method("ABCDEFGH", roads)
    total = sum(length for length, _, _ in chosen)
    print(f"{name}: {total} km:", *(f"{a}{b}{length}" for length, a, b in chosen))
print("all roads together:", sum(length for length, _, _ in roads), "km")

x = 1
for _ in range(200):  # compare both with each other, on random maps
    roads = [(9, a, b) for a, b in zip("ABCDEFG", "BCDEFGH")]  # so that all are connected
    for _ in range(12):
        x = x * 48271 % 2147483647
        roads.append((x // 64 % 9, "ABCDEFGH"[x % 8], "ABCDEFGH"[x // 8 % 8]))
    lengths = [sum(road[0] for road in method("ABCDEFGH", roads)) for method in (shortest_first, grow)]
    assert lengths[0] == lengths[1]
print("the same total on 200 random maps")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let text = "AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2";
let read = |road: &str| {
    let mut ends = road.chars();
    (
        road[2..].parse().unwrap(),
        ends.next().unwrap(),
        ends.next().unwrap(),
    )
};
let roads: Vec<Road> = text.split(' ').map(read).collect();
for (name, chosen) in [
    ("shortest first", shortest_first("ABCDEFGH", &roads)),
    ("growing", grow("ABCDEFGH", &roads)),
] {
    let list: Vec<String> = chosen
        .iter()
        .map(|(length, a, b)| format!("{a}{b}{length}"))
        .collect();
    println!("{name}: {} km: {}", total(&chosen), list.join(" "));
}
println!("all roads together: {} km", total(&roads));

let mut x = 1usize;
let places: Vec<char> = ('A'..='H').collect();
for _ in 0..200 {
    // compare both with each other, on random maps where all are connected
    let mut roads: Vec<Road> = places
        .windows(2)
        .map(|pair| (9, pair[0], pair[1]))
        .collect();
    for _ in 0..12 {
        x = x * 48271 % 2147483647;
        roads.push(((x / 64 % 9) as u32, places[x % 8], places[x / 8 % 8]));
    }
    assert_eq!(
        total(&shortest_first("ABCDEFGH", &roads)),
        total(&grow("ABCDEFGH", &roads))
    );
}
println!("the same total on 200 random maps");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
var roads []Road
for _, text := range strings.Fields("AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2") {
	length, _ := strconv.Atoi(text[2:])
	roads = append(roads, Road{length, text[:1], text[1:2]})
}
show := func(name string, chosen []Road) {
	fmt.Printf("%s: %d km:", name, total(chosen))
	for _, road := range chosen {
		fmt.Printf(" %s%s%d", road.a, road.b, road.length)
	}
	fmt.Println()
}
show("shortest first", shortestFirst("ABCDEFGH", roads))
show("growing", grow("ABCDEFGH", roads))
fmt.Println("all roads together:", total(roads), "km")

x, places := 1, strings.Split("ABCDEFGH", "")
for range 200 { // compare both with each other, on random maps
	var roads []Road
	for i := range 7 { // so that all are connected
		roads = append(roads, Road{9, places[i], places[i+1]})
	}
	for range 12 {
		x = x * 48271 % 2147483647
		roads = append(roads, Road{x / 64 % 9, places[x%8], places[x/8%8]})
	}
	if total(shortestFirst("ABCDEFGH", roads)) != total(grow("ABCDEFGH", roads)) {
		panic("wrong")
	}
}
fmt.Println("the same total on 200 random maps")
```

</div>
</div>

```text
shortest first: 16 km: BC1 FG1 AC2 DE2 GH2 EF3 BD5
growing: 16 km: AC2 CB1 BD5 DE2 EF3 FG1 GH2
all roads together: 65 km
the same total on 200 random maps
```

**Break it on purpose.**

**Break 1: Prim with the entire way.** Turn it into Dijkstra by mistake:

```text
growing: 66 km: AC2 CB3 BD8 DE10 EF13 FG14 GH16
```

The lengths printed here are those from the start, so the total means nothing. But look at the roads. By chance, it is the same tree as before. That is dangerous: with many maps, the two are the same, and with others they are not. In the triangle with 2, 2 and 3, Dijkstra takes both roads that begin at the start, even if one of them is the long one.

**Break 2: do not check for circles.**

```text
shortest first: 15 km: BC1 FG1 AC2 DE2 GH2 EF3 AB4
```

"Seven roads are enough, so take the seven shortest." It is one kilometre less than the best solution! But A, B and C are now connected in a triangle, and nobody can get from them to the others. If a result is better than the best possible one, something is wrong with it.

**Break 3: join the villages, and not their leaders.**

```text
shortest first: 24 km: BC1 FG1 AC2 DE2 GH2 EF3 BD5 CD8
```

When B is joined with D, it forgets that it belonged to C. So A and C seem to be on their own again, and C–D is taken as well: 8 km of cable for nothing. This is the most common mistake with union-find.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq

Road = tuple[int, str, str]  # length first, so that they can be sorted


class Groups:
    """Who is connected with whom? (union-find)"""

    def __init__(self, names: str) -> None:
        self.above = {name: name for name in names}

    def leader(self, name: str) -> str:
        while self.above[name] != name:
            self.above[name] = self.above[self.above[name]]  # shorten the way for next time
            name = self.above[name]
        return name

    def join(self, a: str, b: str) -> bool:
        a, b = self.leader(a), self.leader(b)
        self.above[a] = b
        return a != b


def shortest_first(places: str, roads: list[Road]) -> list[Road]:
    """Takes the shortest road, unless both ends are connected already (Kruskal)."""
    groups = Groups(places)
    return [(length, a, b) for length, a, b in sorted(roads) if groups.join(a, b)]


def grow(places: str, roads: list[Road]) -> list[Road]:
    """Begins at one place, and always takes the shortest road that leads outside (Prim)."""
    roads_at: dict[str, list[Road]] = {place: [] for place in places}
    for length, a, b in roads:
        roads_at[a].append((length, a, b))
        roads_at[b].append((length, b, a))  # always from here to there
    inside, chosen = {places[0]}, []
    outward = roads_at[places[0]][:]
    heapq.heapify(outward)
    while outward:
        length, here, there = heapq.heappop(outward)
        if there in inside:
            continue  # in the meantime, we got there by another road
        inside.add(there)
        chosen.append((length, here, there))
        for road in roads_at[there]:
            heapq.heappush(outward, road)
    return chosen


if __name__ == "__main__":
    text = "AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2"
    roads = [(int(road[2:]), road[0], road[1]) for road in text.split()]
    for name, method in [("shortest first", shortest_first), ("growing", grow)]:
        chosen = method("ABCDEFGH", roads)
        total = sum(length for length, _, _ in chosen)
        print(f"{name}: {total} km:", *(f"{a}{b}{length}" for length, a, b in chosen))
    print("all roads together:", sum(length for length, _, _ in roads), "km")

    x = 1
    for _ in range(200):  # compare both with each other, on random maps
        roads = [(9, a, b) for a, b in zip("ABCDEFG", "BCDEFGH")]  # so that all are connected
        for _ in range(12):
            x = x * 48271 % 2147483647
            roads.append((x // 64 % 9, "ABCDEFGH"[x % 8], "ABCDEFGH"[x // 8 % 8]))
        lengths = [sum(road[0] for road in method("ABCDEFGH", roads)) for method in (shortest_first, grow)]
        assert lengths[0] == lengths[1]
    print("the same total on 200 random maps")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BTreeMap, BTreeSet, BinaryHeap};

type Road = (u32, char, char); // length first, so that they can be sorted

/// Who is connected with whom? (union-find)
struct Groups(BTreeMap<char, char>);

impl Groups {
    fn new(names: &str) -> Self {
        Groups(names.chars().map(|name| (name, name)).collect())
    }

    fn leader(&mut self, mut name: char) -> char {
        while self.0[&name] != name {
            let higher = self.0[&self.0[&name]];
            self.0.insert(name, higher); // shorten the way for next time
            name = higher;
        }
        name
    }

    fn join(&mut self, a: char, b: char) -> bool {
        let (a, b) = (self.leader(a), self.leader(b));
        self.0.insert(a, b);
        a != b
    }
}

/// Takes the shortest road, unless both ends are connected already (Kruskal).
fn shortest_first(places: &str, roads: &[Road]) -> Vec<Road> {
    let mut groups = Groups::new(places);
    let mut sorted = roads.to_vec();
    sorted.sort();
    sorted.retain(|&(_, a, b)| groups.join(a, b));
    sorted
}

/// Begins at one place, and always takes the shortest road that leads outside (Prim).
fn grow(places: &str, roads: &[Road]) -> Vec<Road> {
    let mut roads_at: BTreeMap<char, Vec<Road>> = BTreeMap::new();
    for &(length, a, b) in roads {
        roads_at.entry(a).or_default().push((length, a, b));
        roads_at.entry(b).or_default().push((length, b, a)); // always from here to there
    }
    let first = places.chars().next().unwrap();
    let (mut inside, mut chosen) = (BTreeSet::from([first]), Vec::new());
    let mut outward: BinaryHeap<Reverse<Road>> =
        roads_at[&first].iter().copied().map(Reverse).collect();
    while let Some(Reverse((length, here, there))) = outward.pop() {
        if !inside.insert(there) {
            continue; // in the meantime, we got there by another road
        }
        chosen.push((length, here, there));
        outward.extend(roads_at[&there].iter().copied().map(Reverse));
    }
    chosen
}

fn total(roads: &[Road]) -> u32 {
    roads.iter().map(|road| road.0).sum()
}

fn main() {
    let text = "AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2";
    let read = |road: &str| {
        let mut ends = road.chars();
        (
            road[2..].parse().unwrap(),
            ends.next().unwrap(),
            ends.next().unwrap(),
        )
    };
    let roads: Vec<Road> = text.split(' ').map(read).collect();
    for (name, chosen) in [
        ("shortest first", shortest_first("ABCDEFGH", &roads)),
        ("growing", grow("ABCDEFGH", &roads)),
    ] {
        let list: Vec<String> = chosen
            .iter()
            .map(|(length, a, b)| format!("{a}{b}{length}"))
            .collect();
        println!("{name}: {} km: {}", total(&chosen), list.join(" "));
    }
    println!("all roads together: {} km", total(&roads));

    let mut x = 1usize;
    let places: Vec<char> = ('A'..='H').collect();
    for _ in 0..200 {
        // compare both with each other, on random maps where all are connected
        let mut roads: Vec<Road> = places
            .windows(2)
            .map(|pair| (9, pair[0], pair[1]))
            .collect();
        for _ in 0..12 {
            x = x * 48271 % 2147483647;
            roads.push(((x / 64 % 9) as u32, places[x % 8], places[x / 8 % 8]));
        }
        assert_eq!(
            total(&shortest_first("ABCDEFGH", &roads)),
            total(&grow("ABCDEFGH", &roads))
        );
    }
    println!("the same total on 200 random maps");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"cmp"
	"container/heap"
	"fmt"
	"slices"
	"strconv"
	"strings"
)

type Road struct {
	length int
	a, b   string
}

func shorter(x, y Road) int {
	return cmp.Or(cmp.Compare(x.length, y.length), cmp.Compare(x.a, y.a), cmp.Compare(x.b, y.b))
}

// Groups knows who is connected with whom (union-find).
type Groups map[string]string

func NewGroups(names string) Groups {
	groups := Groups{}
	for _, name := range strings.Split(names, "") {
		groups[name] = name
	}
	return groups
}

func (g Groups) Leader(name string) string {
	for g[name] != name {
		g[name] = g[g[name]] // shorten the way for next time
		name = g[name]
	}
	return name
}

func (g Groups) Join(a, b string) bool {
	a, b = g.Leader(a), g.Leader(b)
	g[a] = b
	return a != b
}

// shortestFirst takes the shortest road, unless both ends are connected already (Kruskal).
func shortestFirst(places string, roads []Road) (chosen []Road) {
	groups := NewGroups(places)
	for _, road := range slices.SortedFunc(slices.Values(roads), shorter) {
		if groups.Join(road.a, road.b) {
			chosen = append(chosen, road)
		}
	}
	return chosen
}

// Outward is a heap of roads, with the shortest one on top.
type Outward []Road

func (h Outward) Len() int           { return len(h) }
func (h Outward) Less(i, j int) bool { return shorter(h[i], h[j]) < 0 }
func (h Outward) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Outward) Push(x any)        { *h = append(*h, x.(Road)) }
func (h *Outward) Pop() any {
	last := (*h)[len(*h)-1]
	*h = (*h)[:len(*h)-1]
	return last
}

// grow begins at one place, and always takes the shortest road that leads outside (Prim).
func grow(places string, roads []Road) (chosen []Road) {
	roadsAt := map[string][]Road{}
	for _, r := range roads {
		roadsAt[r.a] = append(roadsAt[r.a], r)
		roadsAt[r.b] = append(roadsAt[r.b], Road{r.length, r.b, r.a}) // always from here to there
	}
	inside := map[string]bool{places[:1]: true}
	outward := Outward(slices.Clone(roadsAt[places[:1]]))
	heap.Init(&outward)
	for len(outward) > 0 {
		road := heap.Pop(&outward).(Road)
		if inside[road.b] {
			continue // in the meantime, we got there by another road
		}
		inside[road.b] = true
		chosen = append(chosen, road)
		for _, next := range roadsAt[road.b] {
			heap.Push(&outward, next)
		}
	}
	return chosen
}

func total(roads []Road) (sum int) {
	for _, road := range roads {
		sum += road.length
	}
	return sum
}

func main() {
	var roads []Road
	for _, text := range strings.Fields("AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2") {
		length, _ := strconv.Atoi(text[2:])
		roads = append(roads, Road{length, text[:1], text[1:2]})
	}
	show := func(name string, chosen []Road) {
		fmt.Printf("%s: %d km:", name, total(chosen))
		for _, road := range chosen {
			fmt.Printf(" %s%s%d", road.a, road.b, road.length)
		}
		fmt.Println()
	}
	show("shortest first", shortestFirst("ABCDEFGH", roads))
	show("growing", grow("ABCDEFGH", roads))
	fmt.Println("all roads together:", total(roads), "km")

	x, places := 1, strings.Split("ABCDEFGH", "")
	for range 200 { // compare both with each other, on random maps
		var roads []Road
		for i := range 7 { // so that all are connected
			roads = append(roads, Road{9, places[i], places[i+1]})
		}
		for range 12 {
			x = x * 48271 % 2147483647
			roads = append(roads, Road{x / 64 % 9, places[x%8], places[x/8%8]})
		}
		if total(shortestFirst("ABCDEFGH", roads)) != total(grow("ABCDEFGH", roads)) {
			panic("wrong")
		}
	}
	fmt.Println("the same total on 200 random maps")
}
```

</div>
</div>

## In your standard library

There is none, but the parts are all there: sorting, and in Python and Go a heap (`heapq`, `container/heap`), in Rust `BinaryHeap`. For union-find, an array is enough.

In Python, `networkx.minimum_spanning_tree` and `scipy.sparse.csgraph.minimum_spanning_tree` do the work for you.

## Put it to work

### Find groups

*You have points on a map, for example the homes of customers. Divide them into three groups, so that the groups lie as far apart as possible.*

Kruskal always joins the two groups that are nearest to each other. If you **stop earlier**, when three are left, you have your answer. The next cable would have been the shortest one between two groups. So it is precisely the distance between them.

Can another division into three groups do better? No. It would have to separate two homes that are in the same group here. Those two are connected by cables that are already laid, so the division cuts at least one of them. Then the two ends of this cable lie in different groups, and it is at most as long as our distance.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Point = tuple[int, int]


def far(a: Point, b: Point) -> int:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2  # squared, which gives the same order


def divide(points: list[Point], groups: int) -> list[list[Point]]:
    """Joins the two nearest again and again, and stops when so many groups are left."""
    group_of = {point: [point] for point in points}
    pairs = sorted((far(a, b), a, b) for i, a in enumerate(points) for b in points[:i])
    left = len(points)
    for _, a, b in pairs:
        if left == groups:
            break
        if group_of[a] is not group_of[b]:
            small, large = sorted((group_of[a], group_of[b]), key=len)
            large.extend(small)
            for point in small:
                group_of[point] = large
            left -= 1
    return sorted({id(group): sorted(group) for group in group_of.values()}.values())


if __name__ == "__main__":
    points = [(1, 1), (2, 1), (1, 3), (8, 2), (9, 1), (9, 3), (5, 8), (6, 9), (4, 9), (6, 7)]
    for group in divide(points, 3):
        print(*(f"{x},{y}" for x, y in group), sep="  ")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Point = (i32, i32);

fn far(a: Point, b: Point) -> i32 {
    (a.0 - b.0).pow(2) + (a.1 - b.1).pow(2) // squared, which gives the same order
}

/// Joins the two nearest again and again, and stops when so many groups are left.
fn divide(points: &[Point], groups: usize) -> Vec<Vec<Point>> {
    let mut parts: Vec<Vec<Point>> = points.iter().map(|&point| vec![point]).collect();
    let mut pairs: Vec<(i32, Point, Point)> = Vec::new();
    for (i, &a) in points.iter().enumerate() {
        pairs.extend(points[..i].iter().map(|&b| (far(a, b), a, b)));
    }
    pairs.sort();
    for (_, a, b) in pairs {
        if parts.len() == groups {
            break;
        }
        // with many points, use union-find in place of this search
        let find = |point| parts.iter().position(|part| part.contains(&point)).unwrap();
        let (x, y) = (find(a), find(b));
        if x != y {
            let moved = parts[x.max(y)].clone();
            parts[x.min(y)].extend(moved);
            parts.swap_remove(x.max(y));
        }
    }
    parts.iter_mut().for_each(|part| part.sort());
    parts.sort();
    parts
}

fn main() {
    let points = [
        (1, 1),
        (2, 1),
        (1, 3),
        (8, 2),
        (9, 1),
        (9, 3),
        (5, 8),
        (6, 9),
        (4, 9),
        (6, 7),
    ];
    for group in divide(&points, 3) {
        let group: Vec<String> = group.iter().map(|(x, y)| format!("{x},{y}")).collect();
        println!("{}", group.join("  "));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"cmp"
	"fmt"
	"slices"
	"strings"
)

type Point struct{ x, y int }

// far is squared, which gives the same order.
func far(a, b Point) int { return (a.x-b.x)*(a.x-b.x) + (a.y-b.y)*(a.y-b.y) }

func byPlace(a, b Point) int { return cmp.Or(cmp.Compare(a.x, b.x), cmp.Compare(a.y, b.y)) }

// divide joins the two nearest again and again, and stops when so many groups are left.
func divide(points []Point, groups int) (parts [][]Point) {
	var pairs [][2]Point
	for i, a := range points {
		parts = append(parts, []Point{a})
		for _, b := range points[:i] {
			pairs = append(pairs, [2]Point{a, b})
		}
	}
	slices.SortFunc(pairs, func(p, q [2]Point) int {
		return cmp.Or(cmp.Compare(far(p[0], p[1]), far(q[0], q[1])), byPlace(p[0], q[0]), byPlace(p[1], q[1]))
	})
	find := func(point Point) int { // with many points, use union-find in place of this search
		return slices.IndexFunc(parts, func(part []Point) bool { return slices.Contains(part, point) })
	}
	for _, pair := range pairs {
		if len(parts) == groups {
			break
		}
		if x, y := find(pair[0]), find(pair[1]); x != y {
			parts[x] = append(parts[x], parts[y]...)
			parts = slices.Delete(parts, y, y+1)
		}
	}
	for _, part := range parts {
		slices.SortFunc(part, byPlace)
	}
	slices.SortFunc(parts, func(p, q []Point) int { return byPlace(p[0], q[0]) })
	return parts
}

func main() {
	points := []Point{{1, 1}, {2, 1}, {1, 3}, {8, 2}, {9, 1}, {9, 3}, {5, 8}, {6, 9}, {4, 9}, {6, 7}}
	for _, group := range divide(points, 3) {
		var out []string
		for _, p := range group {
			out = append(out, fmt.Sprintf("%d,%d", p.x, p.y))
		}
		fmt.Println(strings.Join(out, "  "))
	}
}
```

</div>
</div>
{% endraw %}

```text
1,1  1,3  2,1
4,9  5,8  6,7  6,9
8,2  9,1  9,3
```

This is called *single-linkage clustering*. You do not have to guess where the centres are, and the groups can have any shape. But a chain of single points between two groups is enough for them to be joined.

### A well or a pipe?

*Every village needs water. A village can dig its own well, or lay a pipe to a neighbour that has water. Each of these has a price. What is the cheapest solution?*

A well does not connect two villages, so this does not look like our problem. But imagine **one more place**: the ground water. A well is a pipe to it. Now everybody has to be connected with the ground water, over whatever way. That is a spanning tree with six places.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
WELLS = {"ash": 50, "birch": 20, "cedar": 45, "dale": 30, "elm": 60}
PIPES = [(12, "ash", "birch"), (18, "birch", "cedar"), (35, "cedar", "dale"), (15, "dale", "elm"), (40, "ash", "elm")]


def water_for_all() -> tuple[int, list[str]]:
    """Every village needs a well of its own, or a pipe to one that has water."""
    above = {name: name for name in ["ground", *WELLS]}

    def leader(name: str) -> str:
        while above[name] != name:
            name = above[name]
        return name

    # the trick: a well is a pipe as well, and leads to one more place, the ground water
    choices = PIPES + [(cost, "ground", village) for village, cost in WELLS.items()]
    total, plan = 0, []
    for cost, a, b in sorted(choices):
        if leader(a) != leader(b):
            above[leader(a)] = leader(b)
            total += cost
            plan.append(f"well in {b}" if a == "ground" else f"pipe {a}-{b}")
    return total, plan


if __name__ == "__main__":
    total, plan = water_for_all()
    print(f"{total}: " + ", ".join(plan))
    print("a well for everyone:", sum(WELLS.values()))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

type Choice = (u32, &'static str, &'static str);

const WELLS: [(&str, u32); 5] = [
    ("ash", 50),
    ("birch", 20),
    ("cedar", 45),
    ("dale", 30),
    ("elm", 60),
];
const PIPES: [Choice; 5] = [
    (12, "ash", "birch"),
    (18, "birch", "cedar"),
    (35, "cedar", "dale"),
    (15, "dale", "elm"),
    (40, "ash", "elm"),
];

fn leader(above: &HashMap<&'static str, &'static str>, name: &'static str) -> &'static str {
    above.get(name).map_or(name, |higher| leader(above, higher))
}

/// Every village needs a well of its own, or a pipe to one that has water.
fn water_for_all() -> (u32, Vec<String>) {
    let mut above: HashMap<&str, &str> = HashMap::new(); // nobody above: it is a leader
                                                         // the trick: a well is a pipe as well, and leads to one more place, the ground water
    let mut choices: Vec<Choice> = WELLS
        .iter()
        .map(|&(village, cost)| (cost, "ground", village))
        .collect();
    choices.extend(PIPES);
    choices.sort();
    let (mut total, mut plan) = (0, Vec::new());
    for (cost, a, b) in choices {
        let (x, y) = (leader(&above, a), leader(&above, b));
        if x != y {
            above.insert(x, y);
            total += cost;
            plan.push(if a == "ground" {
                format!("well in {b}")
            } else {
                format!("pipe {a}-{b}")
            });
        }
    }
    (total, plan)
}

fn main() {
    let (total, plan) = water_for_all();
    println!("{total}: {}", plan.join(", "));
    println!(
        "a well for everyone: {}",
        WELLS.iter().map(|well| well.1).sum::<u32>()
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"cmp"
	"fmt"
	"slices"
	"strings"
)

type Choice struct {
	cost int
	a, b string
}

const ground = "ground"

// The trick: a well is a pipe as well, and leads to one more place, the ground water.
var wells = []Choice{{50, ground, "ash"}, {20, ground, "birch"}, {45, ground, "cedar"}, {30, ground, "dale"}, {60, ground, "elm"}}
var pipes = []Choice{{12, "ash", "birch"}, {18, "birch", "cedar"}, {35, "cedar", "dale"}, {15, "dale", "elm"}, {40, "ash", "elm"}}

// waterForAll: every village needs a well of its own, or a pipe to one that has water.
func waterForAll() (total int, plan []string) {
	above := map[string]string{} // nobody above: it is a leader
	leader := func(name string) string {
		for above[name] != "" {
			name = above[name]
		}
		return name
	}
	choices := slices.Concat(wells, pipes)
	slices.SortFunc(choices, func(x, y Choice) int { return cmp.Compare(x.cost, y.cost) })
	for _, c := range choices {
		x, y := leader(c.a), leader(c.b)
		if x == y {
			continue
		}
		above[x] = y
		total += c.cost
		if c.a == ground {
			plan = append(plan, "well in "+c.b)
		} else {
			plan = append(plan, "pipe "+c.a+"-"+c.b)
		}
	}
	return total, plan
}

func main() {
	total, plan := waterForAll()
	fmt.Printf("%d: %s\n", total, strings.Join(plan, ", "))
	all := 0
	for _, well := range wells {
		all += well.cost
	}
	fmt.Println("a well for everyone:", all)
}
```

</div>
</div>
{% endraw %}

```text
95: pipe ash-birch, pipe dale-elm, pipe birch-cedar, well in birch, well in dale
a well for everyone: 205
```

Two wells and three pipes. This trick with the additional place helps with many problems in which there are costs for places *and* for connections.

## Where it is used

- **Cables, pipes, roads**: this is what it was invented for. Otakar Borůvka wanted to supply Moravia with electricity as cheaply as possible, in 1926.
- **Circuit boards**: connect all points that carry the same signal.
- **Clusters** in biology and statistics, as above.
- **Images**: join neighbouring areas with similar colours.
- **An approximation for round trips.** Walk round the tree, and you get a tour that is at most twice as long as the best one, provided that the direct way is never longer than a detour.
- **Networks**: switches build a tree, so that no message goes round in circles for ever ([spanning tree protocol](/networking/link/switching/)). There it is about circles, and not about the smallest total.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Everybody should be connected, and only the total matters.
- Groups in data, by distance.
- *The largest single step should be as small as possible*: the way in the tree fulfils that for each pair.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Short ways for travellers. That is [Dijkstra](/algorithms/graph/dijkstra/).
- It must still work if a cable breaks. A tree falls into two parts with each cable that is missing.
- Connections with a direction.

</div>
</div>

## Drawbacks

- **No reserve.** One broken cable, and the network is divided.
- **The ways can be long.** Two neighbours may be connected by a detour through the entire tree.
- **Only the sum counts.** If a cable can only carry a certain load, or if nobody may have more than three connections, it becomes a much harder problem.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Short ways from one place | [Dijkstra](/algorithms/graph/dijkstra/) | It counts the way, and not the road. |
| Only: is everybody connected? | [Union-find](/data-structures/misc/union-find/) or [breadth first](/algorithms/graph/traversals-bfs-dfs/) | No sorting. |
| All roads have the same length | Any spanning tree, e.g. from breadth-first search | They all have the same total. |
| One tour that visits everybody | The travelling salesman | Much harder. The tree gives a first approximation. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "connect all of them, as cheaply as possible" | Only the total counts. |
| "divide them into three groups, far apart from each other" | Build the tree, and stop early. |
| "the largest single step should be small" | The way in the tree does that for each pair. |

**Change one sentence.** "The cables *together* should be as short as possible." This tree. "*Each* house should have a short way to the centre." That is [Dijkstra](/algorithms/graph/dijkstra/), and it needs more cable.

**The question that decides.** Who pays, the one who *builds* or the one who *travels*? If it is the builder, it is this tree.

## Check yourself

<details class="check">
<summary>How many cables does the tree for 100 villages have?</summary>
<p>99.</p>
</details>

<details class="check">
<summary>Is the shortest road of all always in the best tree?</summary>
<p>Yes, or another one with the same length. Draw the border around one of its ends.</p>
</details>

<details class="check">
<summary>Is the longest road never in it?</summary>
<p>It can be, if it is the only one that leads to a certain village.</p>
</details>

<details class="check">
<summary>Every road becomes 3 km longer. Does the best tree change?</summary>
<p>No. Every tree has the same number of roads, so all totals grow by the same amount. (The shortest <em>ways</em> can change.)</p>
</details>

<details class="check">
<summary>A tunnel makes the road from D to F shorter: it is now only 1 km long. How do you improve the finished tree?</summary>
<p>Put it in. Now there is a circle, D–E–F. Take out its longest road: E–F with 3. The total is now 14.</p>
</details>

## Practice

The expected results are in brackets. “The map” is the one of this page, with the eight villages.

1. **Points in the plane.** Connect all of them, with the distance `|x₁ − x₂| + |y₁ − y₂|`. (For the points 0,0 and 3,1 and 1,4 and 6,5 and 2,2: 15)
2. **As expensive as possible.** Find the spanning tree with the *largest* total. (On the map: 49 km)
3. **Some cables exist already.** What is the cheapest way to add the rest? (On the map, the cables C–D and E–H exist. Five more are needed, with 8 km altogether.)
4. **When was everybody connected?** You have a list of friendships with dates. From which day on did everybody know everybody, over others? (With A–B on day 5, C–D on day 2, A–C on day 9, B–D on day 7 and A–D on day 12: from day 7 on)
5. **The quietest way.** Every street has a noise level. Find a way from A to H on which the loudest street is as quiet as possible. (Take the lengths on the map as noise levels: A C B D E F G H, and the loudest one has 5.)
6. **Which roads are irreplaceable?** Which ones are in *every* best tree? (On the map, all seven of the tree. If A–B is only 2 km long as well, there are six, since then A–C can be replaced.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Prim without a heap: for each point outside, remember the smallest distance to the inside.</p>
<p><strong>2.</strong> Sort the other way round.</p>
<p><strong>3.</strong> Join the existing ones first, for 0.</p>
<p><strong>4.</strong> Go through them by date, and count the groups. Stop at 1.</p>
<p><strong>5.</strong> The way in the best tree. Or Kruskal, until A and H are in the same group.</p>
<p><strong>6.</strong> Leave out one road, and calculate the total without it. If it gets larger, or if it no longer works, the road is irreplaceable.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
# 1. Prim, no heap
def points_in_the_plane(points: list[tuple[int, int]]) -> int:
    far = dict.fromkeys(points, float("inf"))
    far[points[0]] = 0
    total = 0
    while far:
        here = min(far, key=far.get)  # the point outside that is nearest
        total += far.pop(here)
        for there in far:
            away = abs(here[0] - there[0]) + abs(here[1] - there[1])
            far[there] = min(far[there], away)
    return total


def longest_first(places: str, roads: list[Road]) -> int:  # 2.
    groups = Groups(places)
    longest = sorted(roads, reverse=True)
    return sum(length for length, a, b in longest if groups.join(a, b))


def add_the_rest(places: str, roads: list[Road], exist: list[str]):  # 3.
    groups = Groups(places)  # what exists is joined first, and costs nothing
    for a, b in exist:
        groups.join(a, b)
    return [road for road in sorted(roads) if groups.join(road[1], road[2])]


def all_connected(names: str, friendships: list[Road]) -> int | None:  # 4.
    groups, left = Groups(names), len(names)
    for day, a, b in sorted(friendships):
        left -= groups.join(a, b)  # True counts as 1
        if left == 1:
            return day
    return None


def quietest(places: str, roads: list[Road], start: str, goal: str):  # 5.
    streets: dict[str, list[tuple[str, int]]] = {place: [] for place in places}
    for noise, a, b in shortest_first(places, roads):
        streets[a].append((b, noise))
        streets[b].append((a, noise))
    waiting = [(start, start, 0)]
    while waiting:  # there is only one way in a tree, so any search finds it
        here, way, loudest = waiting.pop()
        if here == goal:
            return way, loudest
        for there, noise in streets[here]:
            if there not in way:
                waiting.append((there, way + there, max(loudest, noise)))
    return None


def irreplaceable(places: str, roads: list[Road]) -> list[str]:  # 6.
    best = shortest_first(places, roads)
    total, out = sum(length for length, _, _ in best), []
    for road in best:  # all others can be left out anyway
        others = [other for other in roads if other != road]
        without = shortest_first(places, others)
        if len(without) < len(best) or sum(r[0] for r in without) > total:
            out.append(road[1] + road[2])
    return sorted(out)


def read(text: str) -> list[Road]:
    return [(int(road[2:]), road[0], road[1]) for road in text.split()]


if __name__ == "__main__":
    text = "AB4 AC2 BC1 BD5 CD8 CE10 DE2 DF6 EF3 DG7 FG1 FH5 EH9 GH2"
    places, roads = "ABCDEFGH", read(text)
    print(points_in_the_plane([(0, 0), (3, 1), (1, 4), (6, 5), (2, 2)]))
    print(longest_first(places, roads))
    rest = add_the_rest(places, roads, ["CD", "EH"])
    print(sum(length for length, _, _ in rest), rest)
    print(all_connected("ABCD", read("AB5 CD2 AC9 BD7 AD12")))
    print(quietest(places, roads, "A", "H"))
    print(irreplaceable(places, roads))
    print(irreplaceable(places, read(text.replace("AB4", "AB2"))))
```

Exercise 2 needs no new argument. In Step 2, swap “shortest” and “longest”, and every sentence is still true. For exercise 5: if there were a quieter way, one of its streets would cross the gap where the loudest cable of the tree lies. That street would be quieter than the cable, so the tree would have taken it.

</details>
