---
title: Strongly Connected Components
description: In a network of one-way streets, who can reach each other, there and back? Join each such group into a single node, and every circle is gone.
level: Advanced
time: 45 min
prereqs:
  - /algorithms/graph/topological-sort/
next:
  - /algorithms/string-based/kmp/
---

## The problem

In a town, there are only one-way streets:

```text
    A → B    B → C    C → A    C → D    D → E    E → F
    F → D    G → F    G → H    H → G    F → I
```

If you live in A, you can drive to B, to C, and home again. You can also drive to D. But from D, you never get back to A.

For which places is it true that **everybody can reach everybody, there and back**? These groups are called *strongly connected components*. Here they are A B C, then D E F, then G H, and I on its own.

For undirected roads, the question is easy, because every way there is also a way back. [Breadth-first search](/algorithms/graph/traversals-bfs-dfs/) is enough. The arrows are what makes it interesting.

And who needs it? Everybody who would like to have a [topological order](/algorithms/graph/topological-sort/), but has circles in the data: modules that import each other, accounts that send money round in a circle, web pages that link to each other.

## Building the idea

### Step 1: From far away, there are no circles

Look at the map from so high up that each group is only a single dot:

```text
    [A B C]  →  [D E F]  →  [I]
                   ↑
                 [G H]
```

There are no circles here any more. That is no accident. If two dots had arrows in both directions, everybody in them could reach each other, and they would have been **one** group.

So every graph with arrows is a graph without circles, whose nodes are themselves small knots. This picture is the real reason for the entire page. With it, everything that you know from [topological sorting](/algorithms/graph/topological-sort/) works again.

### Step 2: The slow way

For each place, find out whom it can reach. A and B belong together if A reaches B, and B reaches A. That is right, but it needs one search for each place. With 100,000 places, that is far too slow. We will use it as a judge.

### Step 3: If you begin at the right place

Start a search at **I**. It finds only I, because no arrow leads out. That is exactly the group. Take it away. Then start in D: you get D, E and F, exactly the group again.

Start at A instead, and you get A, B, C, D, E, F and I. That is three groups mixed up.

So if you **begin at the end** and work your way forwards, each search finds exactly one group, because everything behind it is gone already. But how do you know where the end is? You do not know the groups yet.

### Step 4: Two walks (Kosaraju)

Do you remember topological sorting with depth-first search? *Whoever is finished last stands at the front.* With circles, this is no longer true for each place, but it is still true for the **groups**: the place that is finished last of all lies in a group into which no arrow leads.

So we know a safe place at the **beginning**. But we need one at the **end**. Then simply **turn all arrows round**. The groups stay the same, because there and back is there and back in the other direction, too. But the beginning is now the end.

1. Walk through the graph, and write down each place when it is finished.
2. Turn all arrows round.
3. Take the places in reverse order, the one that was finished last first. Everybody new who can be reached from there is one group.

```text
    finished:   I  F  E  D  C  B  A  H  G
    from G, against the arrows:   G H
    from A:                       A C B
    from D:                       D F E
    from I:                       I
```

From A, against the arrows, you do not get to D. The arrow from C to D now leads the other way.

### Step 5: One walk (Tarjan)

It works with a single walk, too. Give each place a number, in the order in which you discover it. And ask at each place: **how far up can I get from here?** *Up* means back to a place that was discovered earlier, and that lies on the way here.

- In A, B, C: from C, an arrow leads back to A, number 0. So C gets up to 0, and with it B, and A itself.
- In D, E, F: from F, an arrow leads to D, number 3. Nobody gets further up than that.

If a place **does not get any further up than itself**, then it is the entrance to a group. Everybody who was discovered after it and does not belong to a finished group yet is part of it. They lie on a stack, from the entrance to the top.

Both methods take the same time. Kosaraju's is easier to remember. Tarjan's needs no second graph.

## What people get wrong

- **"If A reaches B, they are in the same group."** Only if B also reaches A.
- **"Every group is a circle."** It can be many circles that hang together, and it can be a single place without any arrows.
- **"With union-find, it is easier."** [Union-find](/data-structures/misc/union-find/) knows no directions. It would join A and D.
- **"In the second walk, I may start anywhere."** Then several groups run into each other. See Break 2.
- **"In Tarjan's method, any arrow to a known place counts."** Only if the place is still on the stack. If its group is finished, there is no way back from there.

## Try it yourself

{% include viz.html type="strongly-connected" %}

1. Run it with **Two walks (Kosaraju)**. Who is finished first, and who last?
2. In the second part, the arrows are turned round. From D, try to find a way out of the group.
3. Choose **One walk (Tarjan)**. The numbers next to each place are *its own* and *the highest that it can reach*. For which places are both the same at the end?
4. Watch the arrow from G to F in this method. Why is it ignored?

## Operations and their cost

`n` places, `m` arrows.

| | Time | Memory |
| --- | --- | --- |
| One search for each place | `O(n · (n + m))` | `O(n)` |
| Kosaraju: two walks | `O(n + m)` | `O(n + m)`, for the turned arrows |
| Tarjan: one walk | `O(n + m)` | `O(n)` |
| The graph of the groups | `O(n + m)` | |

## Build it by hand

### Build 1: Walk, and write down whoever is finished

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def walk(graph: Graph, start: str, seen: set[str]) -> list[str]:
    """All new places that can be reached. Each one is written down when it is finished."""
    finished = []
    seen.add(start)
    for there in graph[start]:
        if there not in seen:
            finished += walk(graph, there, seen)
    return finished + [start]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// All new places that can be reached. Each one is written down when it is finished.
fn walk(graph: &Graph, here: char, seen: &mut BTreeSet<char>, finished: &mut Vec<char>) {
    if seen.insert(here) {
        for &there in &graph[&here] {
            walk(graph, there, seen, finished);
        }
        finished.push(here);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// walk gives all new places that can be reached. Each one is written down when it is finished.
func walk(graph Graph, here string, seen map[string]bool) (finished []string) {
	seen[here] = true
	for _, there := range graph[here] {
		if !seen[there] {
			finished = append(finished, walk(graph, there, seen)...)
		}
	}
	return append(finished, here)
}
```

</div>
</div>

You know this from topological sorting. It is used twice, for both walks.

### Build 2: Two walks

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def groups(graph: Graph) -> list[list[str]]:
    """Places that can all reach each other. The groups come in the order of the arrows."""
    order, seen = [], set()
    for place in graph:
        if place not in seen:
            order += walk(graph, place, seen)

    turned: Graph = {place: [] for place in graph}
    for a, nexts in graph.items():
        for b in nexts:
            turned[b].append(a)

    found, seen = [], set()
    for place in reversed(order):  # whoever was finished last comes first
        if place not in seen:
            found.append(sorted(walk(turned, place, seen)))
    return found
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Places that can all reach each other. The groups come in the order of the arrows.
fn groups(graph: &Graph) -> Vec<Vec<char>> {
    let (mut order, mut seen) = (Vec::new(), BTreeSet::new());
    for &place in graph.keys() {
        walk(graph, place, &mut seen, &mut order);
    }

    let mut turned: Graph = graph.keys().map(|&place| (place, Vec::new())).collect();
    for (&a, nexts) in graph {
        for b in nexts {
            turned.get_mut(b).unwrap().push(a);
        }
    }

    let mut found = Vec::new();
    seen.clear();
    for &place in order.iter().rev() {
        let mut group = Vec::new(); // whoever was finished last comes first
        walk(&turned, place, &mut seen, &mut group);
        group.sort();
        found.push(group);
    }
    found.retain(|group| !group.is_empty()); // those that had been seen already
    found
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// groups of places that can all reach each other. They come in the order of the arrows.
func groups(graph Graph) (found []string) {
	var order []string
	seen, turned := map[string]bool{}, Graph{}
	for _, a := range slices.Sorted(maps.Keys(graph)) {
		if !seen[a] {
			order = append(order, walk(graph, a, seen)...)
		}
		for _, b := range graph[a] {
			turned[b] = append(turned[b], a)
		}
	}
	clear(seen)
	for _, place := range slices.Backward(order) { // whoever was finished last comes first
		if !seen[place] {
			group := walk(turned, place, seen)
			slices.Sort(group)
			found = append(found, strings.Join(group, ""))
		}
	}
	return found
}
```

</div>
</div>

### Build 3: One walk

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def groups_in_one_walk(graph: Graph) -> list[list[str]]:
    """Tarjan's way: how far up can one get back from here?"""
    number: dict[str, int] = {}  # in the order of discovery
    highest: dict[str, int] = {}  # the earliest open one that can be reached from here
    is_open: list[str] = []  # places whose group is not complete yet
    found = []

    def visit(here: str) -> None:
        number[here] = highest[here] = len(number)
        is_open.append(here)
        for there in graph[here]:
            if there not in number:
                visit(there)
                highest[here] = min(highest[here], highest[there])
            elif there in is_open:
                highest[here] = min(highest[here], number[there])
        if highest[here] == number[here]:  # no way leads further up: a group begins here
            start = is_open.index(here)
            found.append(sorted(is_open[start:]))
            del is_open[start:]

    for place in graph:
        if place not in number:
            visit(place)
    return found
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Tarjan's way: how far up can one get back from here?
#[derive(Default)]
struct Tarjan {
    number: BTreeMap<char, usize>, // in the order of discovery
    is_open: Vec<char>,            // places whose group is not complete yet
    found: Vec<Vec<char>>,
}

impl Tarjan {
    /// Gives the number of the earliest open place that can be reached from here.
    fn visit(&mut self, graph: &Graph, here: char) -> usize {
        let mine = self.number.len();
        self.number.insert(here, mine);
        self.is_open.push(here);
        let mut highest = mine;
        for &there in &graph[&here] {
            if !self.number.contains_key(&there) {
                highest = highest.min(self.visit(graph, there));
            } else if self.is_open.contains(&there) {
                highest = highest.min(self.number[&there]);
            }
        }
        if highest == mine {
            // no way leads further up: a group begins here
            let start = self
                .is_open
                .iter()
                .position(|&place| place == here)
                .unwrap();
            let mut group = self.is_open.split_off(start);
            group.sort();
            self.found.push(group);
        }
        highest
    }
}

fn groups_in_one_walk(graph: &Graph) -> Vec<Vec<char>> {
    let mut tarjan = Tarjan::default();
    for &place in graph.keys() {
        if !tarjan.number.contains_key(&place) {
            tarjan.visit(graph, place);
        }
    }
    tarjan.found
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// groupsInOneWalk is Tarjan's way: how far up can one get back from here?
func groupsInOneWalk(graph Graph) (found []string) {
	number := map[string]int{}  // in the order of discovery
	highest := map[string]int{} // the earliest open one that can be reached from here
	var isOpen []string         // places whose group is not complete yet
	var visit func(here string)
	visit = func(here string) {
		number[here], highest[here] = len(number), len(number)
		isOpen = append(isOpen, here)
		for _, there := range graph[here] {
			if _, seen := number[there]; !seen {
				visit(there)
				highest[here] = min(highest[here], highest[there])
			} else if slices.Contains(isOpen, there) {
				highest[here] = min(highest[here], number[there])
			}
		}
		if highest[here] == number[here] { // no way leads further up: a group begins here
			start := slices.Index(isOpen, here)
			group := slices.Sorted(slices.Values(isOpen[start:]))
			found = append(found, strings.Join(group, ""))
			isOpen = isOpen[:start]
		}
	}
	for _, place := range slices.Sorted(maps.Keys(graph)) {
		if _, seen := number[place]; !seen {
			visit(place)
		}
	}
	return found
}
```

</div>
</div>

`highest` is allowed to be a little inaccurate: it does not always say how far up one *really* gets, but only whether one gets further up at all. That is enough.

Looking something up in the stack takes time. For large graphs, keep a set or an array of flags along with it.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
graph = one_way("AB BC CA CD DE EF FD GF GH HG FI")
found = groups(graph)
print("groups:", *("".join(group) for group in found))
print("Tarjan:", *("".join(group) for group in groups_in_one_walk(graph)))
group_of = {place: "".join(group) for group in found for place in group}
arrows = sorted({(group_of[a], group_of[b]) for a in graph for b in graph[a]})
print("between them:", *(f"{a}->{b}" for a, b in arrows if a != b))

x = 1
for _ in range(200):  # compare with asking for each pair: is there a way there and back?
    edges = []
    for _ in range(10):
        x = x * 48271 % 2147483647
        edges.append("ABCDEFGH"[x % 8] + "ABCDEFGH"[x // 8 % 8])
    graph = one_way(" ".join(edges))
    reach = {place: set(walk(graph, place, set())) for place in graph}
    simple = {"".join(b for b in graph if b in reach[a] and a in reach[b]) for a in graph}
    assert simple == {"".join(group) for group in groups(graph)}
    assert simple == {"".join(g) for g in groups_in_one_walk(graph)}
print("right for 200 random graphs")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let edges = "AB BC CA CD DE EF FD GF GH HG FI";
let edges: Vec<(char, char)> = edges
    .split(' ')
    .map(|e| (e.chars().next().unwrap(), e.chars().last().unwrap()))
    .collect();
let graph = one_way(&edges);
let found = names(&groups(&graph));
println!("groups: {}", found.join(" "));
println!("Tarjan: {}", names(&groups_in_one_walk(&graph)).join(" "));
let group_of = |place: char| found.iter().find(|group| group.contains(place)).unwrap();
let arrows: BTreeSet<_> = edges
    .iter()
    .map(|&(a, b)| (group_of(a), group_of(b)))
    .collect();
let arrows = arrows
    .iter()
    .filter(|(a, b)| a != b)
    .map(|(a, b)| format!("{a}->{b}"));
println!("between them: {}", arrows.collect::<Vec<_>>().join(" "));

let mut x = 1usize;
let places: Vec<char> = ('A'..='H').collect();
for _ in 0..200 {
    let mut edges = Vec::new(); // compare with asking for each pair: a way there and back?
    for _ in 0..10 {
        x = x * 48271 % 2147483647;
        edges.push((places[x % 8], places[x / 8 % 8]));
    }
    let graph = one_way(&edges);
    let reach = |a: char| {
        let mut all = Vec::new();
        walk(&graph, a, &mut BTreeSet::new(), &mut all);
        all
    };
    let both = |a: char| {
        graph
            .keys()
            .filter(|&&b| reach(a).contains(&b) && reach(b).contains(&a))
            .collect()
    };
    let simple: BTreeSet<String> = graph.keys().map(|&a| both(a)).collect();
    assert_eq!(simple, names(&groups(&graph)).into_iter().collect());
    assert_eq!(
        simple,
        names(&groups_in_one_walk(&graph)).into_iter().collect()
    );
}
println!("right for 200 random graphs");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
edges := strings.Fields("AB BC CA CD DE EF FD GF GH HG FI")
graph := oneWay(edges)
found := groups(graph)
fmt.Println("groups:", strings.Join(found, " "))
fmt.Println("Tarjan:", strings.Join(groupsInOneWalk(graph), " "))
groupOf := func(place string) string {
	return found[slices.IndexFunc(found, func(g string) bool { return strings.Contains(g, place) })]
}
arrows := map[string]bool{}
for _, edge := range edges {
	if a, b := groupOf(edge[:1]), groupOf(edge[1:]); a != b {
		arrows[a+"->"+b] = true
	}
}
fmt.Println("between them:", strings.Join(slices.Sorted(maps.Keys(arrows)), " "))

x := 1
for range 200 { // compare with asking for each pair: is there a way there and back?
	var edges []string
	for range 10 {
		x = x * 48271 % 2147483647
		edges = append(edges, "ABCDEFGH"[x%8:x%8+1]+"ABCDEFGH"[x/8%8:x/8%8+1])
	}
	graph := oneWay(edges)
	reach := map[string][]string{}
	for place := range graph {
		reach[place] = walk(graph, place, map[string]bool{})
	}
	simple := map[string]bool{}
	for a := range graph {
		var group []string
		for b := range graph {
			if slices.Contains(reach[a], b) && slices.Contains(reach[b], a) {
				group = append(group, b)
			}
		}
		slices.Sort(group)
		simple[strings.Join(group, "")] = true
	}
	all := slices.Sorted(maps.Keys(simple))
	for _, found := range [][]string{groups(graph), groupsInOneWalk(graph)} {
		slices.Sort(found)
		if !slices.Equal(all, found) {
			panic("wrong")
		}
	}
}
fmt.Println("right for 200 random graphs")
```

</div>
</div>

```text
groups: GH ABC DEF I
Tarjan: I DEF ABC GH
between them: ABC->DEF DEF->I GH->DEF
right for 200 random graphs
```

The groups come out sorted: Kosaraju's from front to back, and Tarjan's from back to front. You get the topological order of the groups for free.

**Break it on purpose.**

**Break 1: forget to turn the arrows round.**

```text
groups: DEFGHI ABC
```

The first search begins at G and runs forwards, right to the end. So it takes D, E, F and I with it.

**Break 2: take those that were finished first.**

```text
groups: ABCDEFGHI
```

It begins with I. Against the arrows, you get from there to every place in town.

**Break 3: Tarjan without looking at the stack.**

```text
Tarjan: I DEF ABC
```

G and H have disappeared. The arrow from G to F leads to a smaller number, so G believes that it can get further up. But the group of F was finished long ago, and nobody gets back from there.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Graph = dict[str, list[str]]


def one_way(edges: str) -> Graph:
    graph: Graph = {place: [] for place in sorted(set(edges) - {" "})}
    for a, b in edges.split():
        graph[a].append(b)
    return graph


def walk(graph: Graph, start: str, seen: set[str]) -> list[str]:
    """All new places that can be reached. Each one is written down when it is finished."""
    finished = []
    seen.add(start)
    for there in graph[start]:
        if there not in seen:
            finished += walk(graph, there, seen)
    return finished + [start]


def groups(graph: Graph) -> list[list[str]]:
    """Places that can all reach each other. The groups come in the order of the arrows."""
    order, seen = [], set()
    for place in graph:
        if place not in seen:
            order += walk(graph, place, seen)

    turned: Graph = {place: [] for place in graph}
    for a, nexts in graph.items():
        for b in nexts:
            turned[b].append(a)

    found, seen = [], set()
    for place in reversed(order):  # whoever was finished last comes first
        if place not in seen:
            found.append(sorted(walk(turned, place, seen)))
    return found


def groups_in_one_walk(graph: Graph) -> list[list[str]]:
    """Tarjan's way: how far up can one get back from here?"""
    number: dict[str, int] = {}  # in the order of discovery
    highest: dict[str, int] = {}  # the earliest open one that can be reached from here
    is_open: list[str] = []  # places whose group is not complete yet
    found = []

    def visit(here: str) -> None:
        number[here] = highest[here] = len(number)
        is_open.append(here)
        for there in graph[here]:
            if there not in number:
                visit(there)
                highest[here] = min(highest[here], highest[there])
            elif there in is_open:
                highest[here] = min(highest[here], number[there])
        if highest[here] == number[here]:  # no way leads further up: a group begins here
            start = is_open.index(here)
            found.append(sorted(is_open[start:]))
            del is_open[start:]

    for place in graph:
        if place not in number:
            visit(place)
    return found


if __name__ == "__main__":
    graph = one_way("AB BC CA CD DE EF FD GF GH HG FI")
    found = groups(graph)
    print("groups:", *("".join(group) for group in found))
    print("Tarjan:", *("".join(group) for group in groups_in_one_walk(graph)))
    group_of = {place: "".join(group) for group in found for place in group}
    arrows = sorted({(group_of[a], group_of[b]) for a in graph for b in graph[a]})
    print("between them:", *(f"{a}->{b}" for a, b in arrows if a != b))

    x = 1
    for _ in range(200):  # compare with asking for each pair: is there a way there and back?
        edges = []
        for _ in range(10):
            x = x * 48271 % 2147483647
            edges.append("ABCDEFGH"[x % 8] + "ABCDEFGH"[x // 8 % 8])
        graph = one_way(" ".join(edges))
        reach = {place: set(walk(graph, place, set())) for place in graph}
        simple = {"".join(b for b in graph if b in reach[a] and a in reach[b]) for a in graph}
        assert simple == {"".join(group) for group in groups(graph)}
        assert simple == {"".join(g) for g in groups_in_one_walk(graph)}
    print("right for 200 random graphs")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, BTreeSet};

type Graph = BTreeMap<char, Vec<char>>;

fn one_way(edges: &[(char, char)]) -> Graph {
    let mut graph = Graph::new();
    for &(a, b) in edges {
        graph.entry(a).or_default().push(b);
        graph.entry(b).or_default();
    }
    graph
}

/// All new places that can be reached. Each one is written down when it is finished.
fn walk(graph: &Graph, here: char, seen: &mut BTreeSet<char>, finished: &mut Vec<char>) {
    if seen.insert(here) {
        for &there in &graph[&here] {
            walk(graph, there, seen, finished);
        }
        finished.push(here);
    }
}

/// Places that can all reach each other. The groups come in the order of the arrows.
fn groups(graph: &Graph) -> Vec<Vec<char>> {
    let (mut order, mut seen) = (Vec::new(), BTreeSet::new());
    for &place in graph.keys() {
        walk(graph, place, &mut seen, &mut order);
    }

    let mut turned: Graph = graph.keys().map(|&place| (place, Vec::new())).collect();
    for (&a, nexts) in graph {
        for b in nexts {
            turned.get_mut(b).unwrap().push(a);
        }
    }

    let mut found = Vec::new();
    seen.clear();
    for &place in order.iter().rev() {
        let mut group = Vec::new(); // whoever was finished last comes first
        walk(&turned, place, &mut seen, &mut group);
        group.sort();
        found.push(group);
    }
    found.retain(|group| !group.is_empty()); // those that had been seen already
    found
}

/// Tarjan's way: how far up can one get back from here?
#[derive(Default)]
struct Tarjan {
    number: BTreeMap<char, usize>, // in the order of discovery
    is_open: Vec<char>,            // places whose group is not complete yet
    found: Vec<Vec<char>>,
}

impl Tarjan {
    /// Gives the number of the earliest open place that can be reached from here.
    fn visit(&mut self, graph: &Graph, here: char) -> usize {
        let mine = self.number.len();
        self.number.insert(here, mine);
        self.is_open.push(here);
        let mut highest = mine;
        for &there in &graph[&here] {
            if !self.number.contains_key(&there) {
                highest = highest.min(self.visit(graph, there));
            } else if self.is_open.contains(&there) {
                highest = highest.min(self.number[&there]);
            }
        }
        if highest == mine {
            // no way leads further up: a group begins here
            let start = self
                .is_open
                .iter()
                .position(|&place| place == here)
                .unwrap();
            let mut group = self.is_open.split_off(start);
            group.sort();
            self.found.push(group);
        }
        highest
    }
}

fn groups_in_one_walk(graph: &Graph) -> Vec<Vec<char>> {
    let mut tarjan = Tarjan::default();
    for &place in graph.keys() {
        if !tarjan.number.contains_key(&place) {
            tarjan.visit(graph, place);
        }
    }
    tarjan.found
}

fn names(groups: &[Vec<char>]) -> Vec<String> {
    groups.iter().map(|group| group.iter().collect()).collect()
}

fn main() {
    let edges = "AB BC CA CD DE EF FD GF GH HG FI";
    let edges: Vec<(char, char)> = edges
        .split(' ')
        .map(|e| (e.chars().next().unwrap(), e.chars().last().unwrap()))
        .collect();
    let graph = one_way(&edges);
    let found = names(&groups(&graph));
    println!("groups: {}", found.join(" "));
    println!("Tarjan: {}", names(&groups_in_one_walk(&graph)).join(" "));
    let group_of = |place: char| found.iter().find(|group| group.contains(place)).unwrap();
    let arrows: BTreeSet<_> = edges
        .iter()
        .map(|&(a, b)| (group_of(a), group_of(b)))
        .collect();
    let arrows = arrows
        .iter()
        .filter(|(a, b)| a != b)
        .map(|(a, b)| format!("{a}->{b}"));
    println!("between them: {}", arrows.collect::<Vec<_>>().join(" "));

    let mut x = 1usize;
    let places: Vec<char> = ('A'..='H').collect();
    for _ in 0..200 {
        let mut edges = Vec::new(); // compare with asking for each pair: a way there and back?
        for _ in 0..10 {
            x = x * 48271 % 2147483647;
            edges.push((places[x % 8], places[x / 8 % 8]));
        }
        let graph = one_way(&edges);
        let reach = |a: char| {
            let mut all = Vec::new();
            walk(&graph, a, &mut BTreeSet::new(), &mut all);
            all
        };
        let both = |a: char| {
            graph
                .keys()
                .filter(|&&b| reach(a).contains(&b) && reach(b).contains(&a))
                .collect()
        };
        let simple: BTreeSet<String> = graph.keys().map(|&a| both(a)).collect();
        assert_eq!(simple, names(&groups(&graph)).into_iter().collect());
        assert_eq!(
            simple,
            names(&groups_in_one_walk(&graph)).into_iter().collect()
        );
    }
    println!("right for 200 random graphs");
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

func oneWay(edges []string) Graph {
	graph := Graph{}
	for _, edge := range edges {
		a, b := edge[:1], edge[1:]
		graph[a] = append(graph[a], b)
		graph[b] = append(graph[b], []string{}...) // so that it is in the map
	}
	return graph
}

// walk gives all new places that can be reached. Each one is written down when it is finished.
func walk(graph Graph, here string, seen map[string]bool) (finished []string) {
	seen[here] = true
	for _, there := range graph[here] {
		if !seen[there] {
			finished = append(finished, walk(graph, there, seen)...)
		}
	}
	return append(finished, here)
}


// groups of places that can all reach each other. They come in the order of the arrows.
func groups(graph Graph) (found []string) {
	var order []string
	seen, turned := map[string]bool{}, Graph{}
	for _, a := range slices.Sorted(maps.Keys(graph)) {
		if !seen[a] {
			order = append(order, walk(graph, a, seen)...)
		}
		for _, b := range graph[a] {
			turned[b] = append(turned[b], a)
		}
	}
	clear(seen)
	for _, place := range slices.Backward(order) { // whoever was finished last comes first
		if !seen[place] {
			group := walk(turned, place, seen)
			slices.Sort(group)
			found = append(found, strings.Join(group, ""))
		}
	}
	return found
}


// groupsInOneWalk is Tarjan's way: how far up can one get back from here?
func groupsInOneWalk(graph Graph) (found []string) {
	number := map[string]int{}  // in the order of discovery
	highest := map[string]int{} // the earliest open one that can be reached from here
	var isOpen []string         // places whose group is not complete yet
	var visit func(here string)
	visit = func(here string) {
		number[here], highest[here] = len(number), len(number)
		isOpen = append(isOpen, here)
		for _, there := range graph[here] {
			if _, seen := number[there]; !seen {
				visit(there)
				highest[here] = min(highest[here], highest[there])
			} else if slices.Contains(isOpen, there) {
				highest[here] = min(highest[here], number[there])
			}
		}
		if highest[here] == number[here] { // no way leads further up: a group begins here
			start := slices.Index(isOpen, here)
			group := slices.Sorted(slices.Values(isOpen[start:]))
			found = append(found, strings.Join(group, ""))
			isOpen = isOpen[:start]
		}
	}
	for _, place := range slices.Sorted(maps.Keys(graph)) {
		if _, seen := number[place]; !seen {
			visit(place)
		}
	}
	return found
}


func main() {
	edges := strings.Fields("AB BC CA CD DE EF FD GF GH HG FI")
	graph := oneWay(edges)
	found := groups(graph)
	fmt.Println("groups:", strings.Join(found, " "))
	fmt.Println("Tarjan:", strings.Join(groupsInOneWalk(graph), " "))
	groupOf := func(place string) string {
		return found[slices.IndexFunc(found, func(g string) bool { return strings.Contains(g, place) })]
	}
	arrows := map[string]bool{}
	for _, edge := range edges {
		if a, b := groupOf(edge[:1]), groupOf(edge[1:]); a != b {
			arrows[a+"->"+b] = true
		}
	}
	fmt.Println("between them:", strings.Join(slices.Sorted(maps.Keys(arrows)), " "))

	x := 1
	for range 200 { // compare with asking for each pair: is there a way there and back?
		var edges []string
		for range 10 {
			x = x * 48271 % 2147483647
			edges = append(edges, "ABCDEFGH"[x%8:x%8+1]+"ABCDEFGH"[x/8%8:x/8%8+1])
		}
		graph := oneWay(edges)
		reach := map[string][]string{}
		for place := range graph {
			reach[place] = walk(graph, place, map[string]bool{})
		}
		simple := map[string]bool{}
		for a := range graph {
			var group []string
			for b := range graph {
				if slices.Contains(reach[a], b) && slices.Contains(reach[b], a) {
					group = append(group, b)
				}
			}
			slices.Sort(group)
			simple[strings.Join(group, "")] = true
		}
		all := slices.Sorted(maps.Keys(simple))
		for _, found := range [][]string{groups(graph), groupsInOneWalk(graph)} {
			slices.Sort(found)
			if !slices.Equal(all, found) {
				panic("wrong")
			}
		}
	}
	fmt.Println("right for 200 random graphs")
}
```

</div>
</div>

## In your standard library

There is none. In Python, `networkx.strongly_connected_components`, in Rust `petgraph::algo::tarjan_scc` and `kosaraju_scc`, in Go `gonum/graph/topo.TarjanSCC`.

All programs on this page are recursive. A chain of 100,000 places is too deep for Python and may be too deep for Rust. The libraries use a stack of their own, as on the page about [breadth-first and depth-first search](/algorithms/graph/traversals-bfs-dfs/).

## Put it to work

### Whom do you have to tell?

*You know who passes news on to whom. You want everybody to hear something. How many people do you have to tell yourself, at the least?*

In a group, it is enough to tell one person. And if an arrow leads into a group from outside, you do not have to tell anybody there at all. So: one person from each group **into which no arrow leads**.

You could calculate the groups, and then count the arrows between them. But the first walk already gives everything. Take the people, the one finished last first. If somebody has not heard it yet, tell them.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
TELLS = {"ana": ["ben"], "ben": ["cy"], "cy": ["ana", "dee"], "dee": ["eli"], "eli": ["dee"], "fay": ["gus"], "gus": ["fay", "dee"], "hal": ["ana"]}


def reached_from(name: str, seen: set[str]) -> list[str]:
    """Everybody new who hears it. Whoever has told everyone they know is written down."""
    seen.add(name)
    finished = []
    for other in TELLS[name]:
        if other not in seen:
            finished += reached_from(other, seen)
    return finished + [name]


def whom_to_tell() -> list[str]:
    """As few as possible, so that in the end everybody knows."""
    order, seen = [], set()
    for name in TELLS:
        if name not in seen:
            order += reached_from(name, seen)
    first, seen = [], set()
    for name in reversed(order):  # whoever was finished last cannot hear it from anyone later
        if name not in seen:
            first.append(name)
            reached_from(name, seen)
    return first


if __name__ == "__main__":
    first = whom_to_tell()
    print("tell it to:", *first)
    seen: set[str] = set()
    for name in first:
        print(f"from {name}:", *sorted(reached_from(name, seen)))
    assert len(seen) == len(TELLS)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeSet;

const TELLS: [(&str, &[&str]); 8] = [
    ("ana", &["ben"]),
    ("ben", &["cy"]),
    ("cy", &["ana", "dee"]),
    ("dee", &["eli"]),
    ("eli", &["dee"]),
    ("fay", &["gus"]),
    ("gus", &["fay", "dee"]),
    ("hal", &["ana"]),
];

type Names = Vec<&'static str>;

/// Everybody new who hears it. Whoever has told everyone they know is written down.
fn reached_from(name: &'static str, seen: &mut BTreeSet<&'static str>) -> Names {
    let mut finished = Names::new();
    if seen.insert(name) {
        for other in TELLS.iter().find(|person| person.0 == name).unwrap().1 {
            finished.extend(reached_from(other, seen));
        }
        finished.push(name);
    }
    finished
}

/// As few as possible, so that in the end everybody knows.
fn whom_to_tell() -> Names {
    let mut seen = BTreeSet::new();
    let order: Names = TELLS
        .iter()
        .flat_map(|person| reached_from(person.0, &mut seen))
        .collect();
    seen.clear();
    // whoever was finished last cannot hear it from anyone later
    let is_new = |name: &&'static str| !reached_from(name, &mut seen).is_empty();
    order.into_iter().rev().filter(is_new).collect()
}

fn main() {
    let first = whom_to_tell();
    println!("tell it to: {}", first.join(" "));
    let mut seen = BTreeSet::new();
    for name in first {
        let mut names = reached_from(name, &mut seen);
        names.sort();
        println!("from {name}: {}", names.join(" "));
    }
    assert_eq!(seen.len(), TELLS.len());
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

var people = strings.Fields("ana ben cy dee eli fay gus hal")

var tells = map[string][]string{
	"ana": {"ben"}, "ben": {"cy"}, "cy": {"ana", "dee"}, "dee": {"eli"},
	"eli": {"dee"}, "fay": {"gus"}, "gus": {"fay", "dee"}, "hal": {"ana"},
}

// reachedFrom: everybody new who hears it. Whoever has told everyone they know is written down.
func reachedFrom(name string, seen map[string]bool) (finished []string) {
	seen[name] = true
	for _, other := range tells[name] {
		if !seen[other] {
			finished = append(finished, reachedFrom(other, seen)...)
		}
	}
	return append(finished, name)
}

// whomToTell: as few as possible, so that in the end everybody knows.
func whomToTell() (first []string) {
	var order []string
	seen := map[string]bool{}
	for _, name := range people {
		if !seen[name] {
			order = append(order, reachedFrom(name, seen)...)
		}
	}
	clear(seen)
	for _, name := range slices.Backward(order) { // finished last: cannot hear it from anyone later
		if !seen[name] {
			first = append(first, name)
			reachedFrom(name, seen)
		}
	}
	return first
}

func main() {
	first := whomToTell()
	fmt.Println("tell it to:", strings.Join(first, " "))
	seen := map[string]bool{}
	for _, name := range first {
		names := reachedFrom(name, seen)
		slices.Sort(names)
		fmt.Printf("from %s: %s\n", name, strings.Join(names, " "))
	}
	if len(seen) != len(people) {
		panic("somebody does not know")
	}
}
```

</div>
</div>

```text
tell it to: hal fay
from hal: ana ben cy dee eli hal
from fay: fay gus
```

Two people are enough. Hal must be told, since nobody tells Hal anything. Fay and Gus only have each other. Everybody else hears it from Hal.

### A menu for everyone

*Five guests have two wishes each. At least **one** of the two has to come true. Is there a menu that makes everybody happy?*

```text
    soup or no fish        fish or cake        no soup or wine
    no cake or no wine     soup or wine
```

With 30 dishes, there are a billion menus. There is a better way. *Soup or no fish* means: **if there is no soup, there must be no fish. And if there is fish, there must be soup.** So each wish gives two arrows of the kind *if this, then that*.

Now look at the groups. All words in one group stand or fall together. If *fish* and *no fish* are in the same group, each follows from the other, and there is no solution. Otherwise, there is always one: for each dish, take the word whose group comes **later**. Nothing that contradicts it can follow from it.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def turn(word: str) -> str:
    """no fish <-> fish"""
    return word.removeprefix("no ") if word.startswith("no ") else "no " + word


def menu(wishes: list[tuple[str, str]]) -> list[str] | None:
    """Each guest has two wishes, and at least one of them has to come true."""
    words = sorted({word for wish in wishes for word in wish} | {turn(word) for wish in wishes for word in wish})
    follows: dict[str, list[str]] = {word: [] for word in words}
    for a, b in wishes:
        follows[turn(a)].append(b)  # if the first one does not come true, the second one must
        follows[turn(b)].append(a)

    def walk(graph: dict[str, list[str]], word: str, seen: set[str]) -> list[str]:
        seen.add(word)
        finished = []
        for then in graph[word]:
            if then not in seen:
                finished += walk(graph, then, seen)
        return finished + [word]

    order, seen = [], set()
    for word in words:
        if word not in seen:
            order += walk(follows, word, seen)
    turned = {word: [other for other in words if word in follows[other]] for word in words}
    group, seen = {}, set()
    for number, word in enumerate(reversed(order)):
        if word not in seen:
            group |= dict.fromkeys(walk(turned, word, seen), number)
    if any(group[word] == group[turn(word)] for word in words):
        return None  # each would follow from the other
    chosen = [word for word in words if group[word] > group[turn(word)]]  # the later one is safe
    return sorted(chosen, key=lambda word: word.removeprefix("no "))


if __name__ == "__main__":
    wishes = [("soup", "no fish"), ("fish", "cake"), ("no soup", "wine"), ("no cake", "no wine"), ("soup", "wine")]
    print("wishes of 5 guests:", ", ".join(menu(wishes) or ["not possible"]))
    print("and one more:", ", ".join(menu([*wishes, ("no soup", "cake")]) or ["not possible"]))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;

type Wish = (&'static str, &'static str);

/// Each word gets a number, and "no" plus the word the number after it.
fn number(word: &str, dishes: &[&str]) -> usize {
    let dish = word.trim_start_matches("no ");
    2 * dishes.iter().position(|d| *d == dish).unwrap() + word.starts_with("no ") as usize
}

fn walk(
    graph: &[Vec<usize>],
    here: usize,
    seen: &mut Vec<bool>,
    finished: &mut Vec<usize>,
) {
    if !std::mem::replace(&mut seen[here], true) {
        for &then in &graph[here] {
            walk(graph, then, seen, finished);
        }
        finished.push(here);
    }
}

/// Each guest has two wishes, and at least one of them has to come true.
fn menu(wishes: &[Wish]) -> Option<Vec<String>> {
    let mut dishes: Vec<&str> = wishes
        .iter()
        .flat_map(|w| [w.0, w.1])
        .map(|word| word.trim_start_matches("no "))
        .collect();
    dishes.sort();
    dishes.dedup();
    let words = 2 * dishes.len();
    let (mut follows, mut turned) = (vec![Vec::new(); words], vec![Vec::new(); words]);
    for (a, b) in wishes {
        let (a, b) = (number(a, &dishes), number(b, &dishes));
        // if one does not come true, the other one must. a ^ 1 is the opposite of a
        for (from, to) in [(a ^ 1, b), (b ^ 1, a)] {
            follows[from].push(to);
            turned[to].push(from);
        }
    }
    let (mut order, mut seen) = (Vec::new(), vec![false; words]);
    for word in 0..words {
        walk(&follows, word, &mut seen, &mut order);
    }
    let (mut group_of, mut seen) = (BTreeMap::new(), vec![false; words]);
    for (group, &word) in order.iter().rev().enumerate() {
        let mut members = Vec::new();
        walk(&turned, word, &mut seen, &mut members);
        group_of.extend(members.into_iter().map(|member| (member, group)));
    }
    let choose = |(i, dish): (usize, &&str)| {
        let (yes, no) = (group_of[&(2 * i)], group_of[&(2 * i + 1)]);
        // in the same group, each would follow from the other. Otherwise, the later one is safe
        (yes != no).then(|| {
            if yes > no {
                dish.to_string()
            } else {
                format!("no {dish}")
            }
        })
    };
    dishes.iter().enumerate().map(choose).collect()
}

fn main() {
    let mut wishes = vec![
        ("soup", "no fish"),
        ("fish", "cake"),
        ("no soup", "wine"),
        ("no cake", "no wine"),
        ("soup", "wine"),
    ];
    let show = |menu: Option<Vec<String>>| {
        menu.map_or("not possible".to_string(), |m| m.join(", "))
    };
    println!("wishes of 5 guests: {}", show(menu(&wishes)));
    wishes.push(("no soup", "cake"));
    println!("and one more: {}", show(menu(&wishes)));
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

type Wish struct{ a, b string }

// turn: no fish <-> fish
func turn(word string) string {
	if dish, isNo := strings.CutPrefix(word, "no "); isNo {
		return dish
	}
	return "no " + word
}

func walk(graph map[string][]string, here string, seen map[string]bool) (finished []string) {
	seen[here] = true
	for _, then := range graph[here] {
		if !seen[then] {
			finished = append(finished, walk(graph, then, seen)...)
		}
	}
	return append(finished, here)
}

// menu: each guest has two wishes, and at least one of them has to come true.
func menu(wishes []Wish) []string {
	follows, turned := map[string][]string{}, map[string][]string{}
	var words []string
	for _, wish := range wishes {
		// if one does not come true, the other one must
		for _, pair := range []Wish{{turn(wish.a), wish.b}, {turn(wish.b), wish.a}} {
			follows[pair.a] = append(follows[pair.a], pair.b)
			turned[pair.b] = append(turned[pair.b], pair.a)
			words = append(words, pair.a, pair.b)
		}
	}
	slices.Sort(words)
	words = slices.Compact(words)
	var order []string
	seen := map[string]bool{}
	for _, word := range words {
		if !seen[word] {
			order = append(order, walk(follows, word, seen)...)
		}
	}
	clear(seen)
	groupOf := map[string]int{}
	for group, word := range slices.Backward(order) { // the group numbers go down here
		if !seen[word] {
			for _, member := range walk(turned, word, seen) {
				groupOf[member] = group
			}
		}
	}
	var chosen []string
	for _, word := range words {
		if groupOf[word] == groupOf[turn(word)] {
			return nil // each would follow from the other
		}
		if groupOf[word] < groupOf[turn(word)] { // the later one is safe
			chosen = append(chosen, word)
		}
	}
	slices.SortFunc(chosen, func(a, b string) int {
		return strings.Compare(strings.TrimPrefix(a, "no "), strings.TrimPrefix(b, "no "))
	})
	return chosen
}

func main() {
	wishes := []Wish{{"soup", "no fish"}, {"fish", "cake"}, {"no soup", "wine"}, {"no cake", "no wine"}, {"soup", "wine"}}
	fmt.Println("wishes of 5 guests:", strings.Join(menu(wishes), ", "))
	if menu(append(wishes, Wish{"no soup", "cake"})) == nil {
		fmt.Println("and one more: not possible")
	}
}
```

</div>
</div>
{% endraw %}

```text
wishes of 5 guests: no cake, fish, soup, wine
and one more: not possible
```

This is called **2-SAT**. With *two* wishes for each guest, it is easy, as you see. With *three*, it is one of the most famous hard problems in computer science.

## Where it is used

- **Compilers and build tools**: functions that call each other must be looked at together.
- **Package managers** find packages that need each other in a circle.
- **The web.** The core of it, in which every page can be reached from every other one, was found in this way.
- **Banks** look for money that goes round in circles between accounts.
- **Social networks**: groups in which everybody hears from everybody.
- **Garbage collection**: objects that only refer to each other.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Arrows, and the question *who gets there and back?*
- You need an order, but there are circles. Join them first.
- Many conditions with two alternatives each.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Connections without a direction. [Union-find](/data-structures/misc/union-find/) or a simple search is enough.
- You only want to know whether there is a circle. [Topological sorting](/algorithms/graph/topological-sort/) tells you.
- Arrows come and go all the time.

</div>
</div>

## Drawbacks

- **It is not obvious.** Both programs are short, and neither explains itself. Always test against the slow method.
- **Deep recursion.**
- **A single arrow** can join a hundred groups into one. The result is sensitive to errors in the data.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| No directions | [Breadth first](/algorithms/graph/traversals-bfs-dfs/) | There and back are the same. |
| Is there a circle, and which one? | [Topological sorting](/algorithms/graph/topological-sort/) | Simpler. |
| Few places, and *who reaches whom?* | A [bitset](/data-structures/hashing/bitset/) for each place | Tells you everything, not only the groups. |
| Which *road* must not be closed? | Bridges, with the same numbers as in Tarjan's method | A related question, without directions. |

## Check yourself

<details class="check">
<summary>A new street leads from I to G. Which groups are there now?</summary>
<p>D E F G H I are one group: F → I → G → F. And A B C stay on their own, since still nobody gets back to them.</p>
</details>

<details class="check">
<summary>How many groups does a graph without circles have, with 20 nodes?</summary>
<p>20. Each node is on its own.</p>
</details>

<details class="check">
<summary>Why do the groups stay the same when all arrows are turned round?</summary>
<p>The way there becomes the way back, and the other way round. If both existed before, both exist afterwards.</p>
</details>

<details class="check">
<summary>In the first walk, H is finished before G. Would it be a problem if it were the other way round?</summary>
<p>No. Then the second walk would begin with H, and reach the same group. Inside a group, the order does not matter.</p>
</details>

<details class="check">
<summary>The guests want "soup or soup". What does that mean, as an arrow?</summary>
<p>"If there is no soup, there is soup." So there must be soup. In this way, you can also force something.</p>
</details>

## Practice

1. **One city.** Is the entire graph a single group? There is a method with only two searches.
2. **How many streets are missing** so that everybody can reach everybody?
3. **The most points.** Each place has points, and you get them once. You may drive wherever you like, along the arrows. How many can you get at most?
4. **A place that everybody can reach.** Is there one? How many?
5. **Critical connections.** In an undirected network: which cables would divide it if they broke?
6. **Without recursion.** Rewrite the first walk with a stack of your own, including the moment at which a place is finished.

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Can everybody be reached from A? And with the arrows turned round?</p>
<p><strong>2.</strong> Count the groups without an arrow leading in, and those without one leading out. The larger number is the answer, unless there is only one group.</p>
<p><strong>3.</strong> Each group is one node with all its points. Then the longest path in topological order.</p>
<p><strong>4.</strong> If exactly one group has no arrow leading out, then everybody in it. Otherwise nobody.</p>
<p><strong>5.</strong> Tarjan's numbers. The cable from a to b is critical if nobody from b on gets up to a or further, except over this cable.</p>
<p><strong>6.</strong> Put each place on the stack together with the number of its arrows that have been dealt with. When there are none left, it is finished.</p>
</details>
