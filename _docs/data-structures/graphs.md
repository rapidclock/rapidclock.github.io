---
title: Graphs
description: Things, and the connections between them. Learn to see the graph in a problem, the three ways to store one, what each way costs you, and why the best way is sometimes to store nothing at all.
level: Beginner
time: 40 min
prereqs:
  - /data-structures/foundations/dynamic-array/
  - /data-structures/hashing/hash-table/
next:
  - /algorithms/graph/traversals-bfs-dfs/
  - /data-structures/misc/union-find/
---

## The problem

Six people, and who is friends with whom. Airports, and which of them have direct flights. Software packages, and which ones each of them needs. Web pages, and which link to which.

None of this fits into a list or a tree. A list has one next item. A tree has one parent for each node. Here, anything may be connected to anything, in any number, and in circles.

What all of these have in common is very little: a set of **things**, and a set of **pairs** that are connected. That is a graph, and there is no more to it. The things are called **nodes**, and the connections **edges**.

So little structure is a strength. One algorithm for the shortest way works for roads, for flights and for friendships. But first the graph has to be stored, and that raises the question of this page: **which questions do you want to be quick?** Because no way of storing it is quick for all of them.

## Building the idea

### Step 1: Draw it, and say what an edge means

Here is the graph for this page, with six people and seven friendships:

```text
    A ───── B
    │       │
    C ───── D
    │       │
    E ───── F
```

Before storing anything, answer two questions:

- **Does an edge go both ways?** Friendship does. "Follows", "links to" and "needs" do not. Such a graph is called *directed*, and the edge is drawn as an arrow. A → B and B → A are then two different edges.
- **Does an edge have a number?** A road has a length, and a flight has a price. That number is called its *weight*.

Two abbreviations are used everywhere: `V` is the number of nodes, and `E` the number of edges. Here `V = 6` and `E = 7`. The number of edges at a node is its *degree*. C has degree 3.

### Step 2: Each node keeps a list of its neighbours

The most natural way: ask each person for their friends.

```text
    A: B C
    B: A D
    C: A D E
    D: B C F
    E: C F
    F: D E
```

"Who are C's friends?" is now one look, and the answer is there. The lists have 14 entries for 7 edges, because each friendship is in two lists. In a directed graph, each edge is in one list only.

This is called an **adjacency list**, and it is the right choice nearly always. The reason is that real graphs are **sparse**. In a social network with a million people, each has perhaps 200 friends. That is 0.02 percent of all people. A list stores only the friendships that exist.

### Step 3: Or one cell for every possible pair

Draw a table with all nodes down the side and along the top. Put a 1 where there is an edge:

```text
A .11...
B 1..1..
C 1..11.
D .11..1
E ..1..1
F ...11.
```

Is C a friend of D? Look at row C, column D. One look, however many friends C has. This is called an **adjacency matrix**.

The price is that there is a cell for every *possible* pair, whether there is an edge or not. For our million people, that is a million times a million cells. Even with a single bit for each, it takes 125 gigabytes. The lists need about 200 million entries, which is one or two.

And "who are C's friends?" now means going through the whole row, past a million cells, to find 200.

So a matrix is good for graphs that are **small, or nearly full**. For 500 nodes it has 250,000 cells, which nobody will notice. With one bit per cell, it fits into a [bitset](/data-structures/hashing/bitset/), and comparing two people's friends becomes very fast.

### Step 4: Or just the pairs

The simplest of all is to write down the edges: AB, AC, BD, CD, CE, DF, EF. This is called an **edge list**. It cannot answer any question about a node without going through all of it. But some algorithms want nothing else than "all edges, one after the other", such as [minimum spanning trees](/algorithms/graph/minimum-spanning-tree/). And it is how graphs are stored in files.

### Step 5: Pack the lists together

A list for each node means a million small lists, all over the memory. If the graph no longer changes, put them **one after the other into a single long list**, and note where each node's part begins:

```text
    start:    0   2   4     7       10    12    14
    targets:  B C A D A D E B C F   C F   D E
              A   B   C     D       E     F
```

C's neighbours stand at places 4 to 6. Two arrays instead of a million, and the neighbours of a node lie next to each other in memory. Large graph programs all do this. It is called *compressed sparse row*, or CSR.

### Step 6: Or store nothing

What are the neighbours of a square on a chessboard? You do not have to store that. You can **work it out**: one up, one down, one left, one right.

Many problems are graphs that nobody ever writes down. A maze. The positions of a puzzle, where each move is an edge. The words that differ in one letter. All a graph algorithm needs is an answer to "who are the neighbours of this one?". Where the answer comes from does not matter. **Whoever recognises this can use every graph algorithm on problems that do not look like graphs.**

### Step 7: Walk through it

Whom can A reach, over any number of steps? Nearly every question about a graph contains this one, so take it slowly once. You need two things:

- **`found`**: everyone we know about so far. Nobody is written down twice.
- **`to do`**: those whose neighbours we have not looked at yet.

At the start, A is in both. Then repeat: take someone out of "to do", look at their neighbours, and put everyone who is **new** into both. When nobody is left to do, `found` holds everyone who can be reached.

| Take out | Neighbours | New | To do afterwards |
| --- | --- | --- | --- |
| A | B C | B C | B C |
| C | A D E | D E | B D E |
| E | C F | F | B D F |
| F | D E | nobody | B D |
| D | B C F | nobody | B |
| B | A D | nobody | nobody |

What if we left out `found`? A leads to C, C leads back to A, and we would walk in a circle forever. In a tree, that cannot happen. In a graph, it is the first thing to think of.

Each node is taken out once, and each edge is looked at once from each side. So the whole walk costs `O(V + E)`.

**The mark can say more than "found".** Write down *who found them*: B and C were found by A, D and E by C, and F by E. Now follow the notes back from F, and you have a way: F, E, C, A. Or hand on something else, such as a number that changes with each step. The second problem below lives from that.

Here we always took out the one that was found last. If you take out the one that was found *first*, the walk goes outwards in rings, and finds the shortest ways. That is the subject of [BFS and DFS](/algorithms/graph/traversals-bfs-dfs/).

### Step 8: Names become numbers

Number the nodes from 0. Then each node is simply a position in a list. If your nodes have names, give each new name the next free number, and keep a list for the way back:

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
number: dict[str, int] = {}
names: list[str] = []
for name in ["shop", "web", "shop", "bank", "web"]:
    if name not in number:
        number[name] = len(names)  # a new name gets the next free number
        names.append(name)
    print(f"{name} is {number[name]}")
print("number 2 is", names[2])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn main() {
    let mut number = HashMap::new();
    let mut names = Vec::new();
    for name in ["shop", "web", "shop", "bank", "web"] {
        let mine = *number.entry(name).or_insert_with(|| {
            names.push(name); // a new name gets the next free number
            names.len() - 1
        });
        println!("{name} is {mine}");
    }
    println!("number 2 is {}", names[2]);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func main() {
	number := map[string]int{}
	var names []string
	for _, name := range []string{"shop", "web", "shop", "bank", "web"} {
		if _, known := number[name]; !known {
			number[name] = len(names) // a new name gets the next free number
			names = append(names, name)
		}
		fmt.Printf("%s is %d\n", name, number[name])
	}
	fmt.Println("number 2 is", names[2])
}
```

</div>
</div>

```text
shop is 0
web is 1
shop is 0
bank is 2
web is 1
number 2 is bank
```

## What people get wrong

- **"A graph is a picture with circles and lines."** The picture is for you. The same graph can be drawn in a thousand ways, and none of them is in memory.
- **"A tree is something different."** A tree is a graph that is connected and has no circles.
- **"With both directions, I store the edge once."** Then C knows of D, but D does not know of C. Store it from both sides. Forgetting this is the most common mistake.
- **"A matrix is faster, because it answers in one step."** Only one kind of question. Most algorithms ask "who are the neighbours?", and there it is much slower.
- **"I will notice when I walk in a circle."** The program will not. Mark everyone at the moment you find them.
- **"`V + E` is the same as `V`."** For a road network, nearly. In a graph with all possible edges, `E` is about `V²`.

## Try it yourself

The same graph as a list and as a matrix. The counters show how many cells have to be read.

{% include viz.html type="graph-representation" %}

1. Set **From** to C and press **Neighbors of From**. Compare the two counters.
2. Set **To** to F and press **Edge From to To?**. Which is quicker, and why does the list have to read everything here?
3. Switch to **Directed**, set **To** to D, and press **Who links to To?**. This is the weak spot of the list.
4. Press **Add edge** a few times, with other nodes. Which side gets larger?

## Operations and their cost

`deg` is the number of neighbours of the node in question.

| Question | Lists | Matrix | Edge list |
| --- | --- | --- | --- |
| Memory | `O(V + E)` | `O(V²)` | `O(E)` |
| Who are the neighbours of `a`? | `O(deg)` | `O(V)` | `O(E)` |
| Is there an edge `a`–`b`? | `O(deg)` | `O(1)` | `O(E)` |
| Who points at `a`? (directed) | `O(V + E)` | `O(V)` | `O(E)` |
| Go through all edges | `O(V + E)` | `O(V²)` | `O(E)` |
| Add an edge | `O(1)` | `O(1)` | `O(1)` |
| Add a node | `O(1)` | `O(V²)` | `O(1)` |

Two of the weak spots of the lists are easily repaired. With a **set** for each node in place of a list, "is there an edge?" becomes `O(1)`. And if you often ask "who points at me?", keep a second graph with all edges turned round.

## Build it by hand

The nodes are numbers from 0 on, as in Step 8.

### Build 1: Lists

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Graph:
    """Nodes are numbers from 0. For each node, a list of its neighbours."""

    def __init__(self, nodes: int, both_ways: bool = True) -> None:
        self.next: list[list[int]] = [[] for _ in range(nodes)]
        self.both_ways = both_ways

    def add(self, a: int, b: int) -> None:
        self.next[a].append(b)
        if self.both_ways:
            self.next[b].append(a)

    def has(self, a: int, b: int) -> bool:
        return b in self.next[a]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Nodes are numbers from 0. For each node, a list of its neighbours.
struct Graph {
    next: Vec<Vec<usize>>,
    both_ways: bool,
}

impl Graph {
    fn new(nodes: usize, both_ways: bool) -> Self {
        Graph {
            next: vec![Vec::new(); nodes],
            both_ways,
        }
    }

    fn add(&mut self, a: usize, b: usize) {
        self.next[a].push(b);
        if self.both_ways {
            self.next[b].push(a);
        }
    }

    fn has(&self, a: usize, b: usize) -> bool {
        self.next[a].contains(&b)
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Graph: nodes are numbers from 0. For each node, a list of its neighbours.
type Graph struct {
	next     [][]int
	bothWays bool
}

func newGraph(nodes int, bothWays bool) *Graph {
	return &Graph{make([][]int, nodes), bothWays}
}

func (g *Graph) add(a, b int) {
	g.next[a] = append(g.next[a], b)
	if g.bothWays {
		g.next[b] = append(g.next[b], a)
	}
}

func (g *Graph) has(a, b int) bool { return slices.Contains(g.next[a], b) }
```

</div>
</div>

### Build 2: Turn all edges round

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def turned_round(self) -> Graph:
    """The same edges in the other direction: who points at me?"""
    other = Graph(len(self.next), both_ways=False)
    for a, neighbours in enumerate(self.next):
        for b in neighbours:
            other.add(b, a)
    return other
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The same edges in the other direction: who points at me?
fn turned_round(&self) -> Graph {
    let mut other = Graph::new(self.next.len(), false);
    for (a, neighbours) in self.next.iter().enumerate() {
        for &b in neighbours {
            other.add(b, a);
        }
    }
    other
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// turnedRound has the same edges in the other direction: who points at me?
func (g *Graph) turnedRound() *Graph {
	other := newGraph(len(g.next), false)
	for a, neighbours := range g.next {
		for _, b := range neighbours {
			other.add(b, a)
		}
	}
	return other
}
```

</div>
</div>

Once through all edges, and afterwards "who points at me?" is an ordinary question for the neighbours.

### Build 3: Walk

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def walk(self, start: int) -> list[int | None]:
    """Who can be reached from `start`? For each node: who found it, or None."""
    found_by: list[int | None] = [None] * len(self.next)
    found_by[start] = start
    to_do = [start]
    while to_do:
        node = to_do.pop()
        for other in self.next[node]:
            if found_by[other] is None:  # new, so write it down in both
                found_by[other] = node
                to_do.append(other)
    return found_by
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Who can be reached from `start`? For each node: who found it, or None.
fn walk(&self, start: usize) -> Vec<Option<usize>> {
    let mut found_by = vec![None; self.next.len()];
    found_by[start] = Some(start);
    let mut to_do = vec![start];
    while let Some(node) = to_do.pop() {
        for &other in &self.next[node] {
            if found_by[other].is_none() {
                found_by[other] = Some(node); // new, so write it down in both
                to_do.push(other);
            }
        }
    }
    found_by
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// walk: who can be reached from start? For each node, who found it, or -1.
func (g *Graph) walk(start int) []int {
	foundBy := slices.Repeat([]int{-1}, len(g.next))
	foundBy[start] = start
	toDo := []int{start}
	for len(toDo) > 0 {
		node := toDo[len(toDo)-1]
		toDo = toDo[:len(toDo)-1]
		for _, other := range g.next[node] {
			if foundBy[other] == -1 { // new, so write it down in both
				foundBy[other] = node
				toDo = append(toDo, other)
			}
		}
	}
	return foundBy
}
```

</div>
</div>

This is Step 7. The list `found_by` does two jobs: it says whether someone has been found, and by whom. The start is its own finder, so that it counts as found. In a small program with names, a dictionary does the same, as in the first problem below.

### Build 4: A matrix

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def to_matrix(graph: Graph) -> list[list[bool]]:
    size = len(graph.next)
    matrix = [[False] * size for _ in range(size)]
    for a, neighbours in enumerate(graph.next):
        for b in neighbours:
            matrix[a][b] = True
    return matrix
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn to_matrix(graph: &Graph) -> Vec<Vec<bool>> {
    let size = graph.next.len();
    let mut matrix = vec![vec![false; size]; size];
    for (a, neighbours) in graph.next.iter().enumerate() {
        for &b in neighbours {
            matrix[a][b] = true;
        }
    }
    matrix
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func toMatrix(g *Graph) [][]bool {
	matrix := make([][]bool, len(g.next))
	for a, neighbours := range g.next {
		matrix[a] = make([]bool, len(g.next))
		for _, b := range neighbours {
			matrix[a][b] = true
		}
	}
	return matrix
}
```

</div>
</div>

### Build 5: Packed

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Packed:
    """All neighbours in one long list. `start` says where each node's part begins."""

    def __init__(self, graph: Graph) -> None:
        self.start, self.targets = [0], []
        for neighbours in graph.next:
            self.targets += neighbours
            self.start.append(len(self.targets))

    def neighbours(self, a: int) -> list[int]:
        return self.targets[self.start[a] : self.start[a + 1]]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// All neighbours in one long list. `start` says where each node's part begins.
struct Packed {
    start: Vec<usize>,
    targets: Vec<usize>,
}

impl Packed {
    fn new(graph: &Graph) -> Self {
        let (mut start, mut targets) = (vec![0], Vec::new());
        for neighbours in &graph.next {
            targets.extend(neighbours);
            start.push(targets.len());
        }
        Packed { start, targets }
    }

    fn neighbours(&self, a: usize) -> &[usize] {
        &self.targets[self.start[a]..self.start[a + 1]]
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Packed has all neighbours in one long list. start says where each node's part begins.
type Packed struct{ start, targets []int }

func pack(g *Graph) Packed {
	p := Packed{start: []int{0}}
	for _, neighbours := range g.next {
		p.targets = append(p.targets, neighbours...)
		p.start = append(p.start, len(p.targets))
	}
	return p
}

func (p Packed) neighbours(a int) []int { return p.targets[p.start[a]:p.start[a+1]] }
```

</div>
</div>

`start` has one entry more than there are nodes. So the end of each part is the beginning of the next one, and the last node is no exception.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
names = "ABCDEF"
graph = Graph(6)
for a, b in ["AB", "AC", "BD", "CD", "CE", "DF", "EF"]:
    graph.add(names.index(a), names.index(b))
for a, neighbours in enumerate(graph.next):
    print(f"{names[a]}: {' '.join(names[b] for b in neighbours)}")
print(f"C and D: {'yes' if graph.has(2, 3) else 'no'}, C and F: {'yes' if graph.has(2, 5) else 'no'}")

found_by = graph.walk(0)
print("found by:", *(f"{names[a]}<{names[by]}" for a, by in enumerate(found_by) if a != by))
way = [5]
while way[-1] != 0:
    way.append(found_by[way[-1]])
print("from F back to A:", *(names[node] for node in way))

for name, row in zip(names, to_matrix(graph)):
    print(name, "".join("1" if edge else "." for edge in row))

packed = Packed(graph)
print("start:  ", *packed.start)
print("targets:", *(names[b] for b in packed.targets))
print("neighbours of C:", *(names[b] for b in packed.neighbours(2)))
print("neighbours of F:", *(names[b] for b in packed.neighbours(5)))

links = Graph(3, both_ways=False)
links.add(0, 1)
links.add(2, 1)
print("who links to page 1?", *links.turned_round().next[1])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let names = ["A", "B", "C", "D", "E", "F"];
let number = |name: &str| names.iter().position(|n| *n == name).unwrap();
let list = |nodes: &[usize]| {
    nodes
        .iter()
        .map(|&n| names[n])
        .collect::<Vec<_>>()
        .join(" ")
};
let mut graph = Graph::new(6, true);
for edge in ["AB", "AC", "BD", "CD", "CE", "DF", "EF"] {
    graph.add(number(&edge[..1]), number(&edge[1..]));
}
for (a, neighbours) in graph.next.iter().enumerate() {
    println!("{}: {}", names[a], list(neighbours));
}
let answer = |a, b| if graph.has(a, b) { "yes" } else { "no" };
println!("C and D: {}, C and F: {}", answer(2, 3), answer(2, 5));

let found_by: Vec<usize> = graph.walk(0).into_iter().flatten().collect(); // all were found
let notes: Vec<_> = (1..6)
    .map(|a| format!("{}<{}", names[a], names[found_by[a]]))
    .collect();
println!("found by: {}", notes.join(" "));
let mut way = vec![5];
while way[way.len() - 1] != 0 {
    way.push(found_by[way[way.len() - 1]]);
}
println!("from F back to A: {}", list(&way));

for (name, row) in names.iter().zip(to_matrix(&graph)) {
    let row: String = row
        .iter()
        .map(|&edge| if edge { '1' } else { '.' })
        .collect();
    println!("{name} {row}");
}

let packed = Packed::new(&graph);
let start: Vec<_> = packed.start.iter().map(usize::to_string).collect();
println!("start:   {}", start.join(" "));
println!("targets: {}", list(&packed.targets));
println!("neighbours of C: {}", list(packed.neighbours(2)));
println!("neighbours of F: {}", list(packed.neighbours(5)));

let mut links = Graph::new(3, false);
links.add(0, 1);
links.add(2, 1);
let sources: Vec<_> = links.turned_round().next[1]
    .iter()
    .map(usize::to_string)
    .collect();
println!("who links to page 1? {}", sources.join(" "));
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
const names = "ABCDEF"
list := func(nodes []int) string {
	var out []string
	for _, node := range nodes {
		out = append(out, names[node:node+1])
	}
	return strings.Join(out, " ")
}
graph := newGraph(6, true)
for _, edge := range []string{"AB", "AC", "BD", "CD", "CE", "DF", "EF"} {
	graph.add(strings.Index(names, edge[:1]), strings.Index(names, edge[1:]))
}
for a, neighbours := range graph.next {
	fmt.Printf("%c: %s\n", names[a], list(neighbours))
}
answer := map[bool]string{true: "yes", false: "no"}
fmt.Printf("C and D: %s, C and F: %s\n", answer[graph.has(2, 3)], answer[graph.has(2, 5)])

foundBy := graph.walk(0)
fmt.Print("found by:")
for a := 1; a < 6; a++ {
	fmt.Printf(" %c<%c", names[a], names[foundBy[a]])
}
way := []int{5}
for way[len(way)-1] != 0 {
	way = append(way, foundBy[way[len(way)-1]])
}
fmt.Println("\nfrom F back to A:", list(way))

for a, row := range toMatrix(graph) {
	fmt.Printf("%c ", names[a])
	for _, edge := range row {
		fmt.Print(map[bool]string{true: "1", false: "."}[edge])
	}
	fmt.Println()
}

packed := pack(graph)
fmt.Println("start:  ", strings.Trim(fmt.Sprint(packed.start), "[]"))
fmt.Println("targets:", list(packed.targets))
fmt.Println("neighbours of C:", list(packed.neighbours(2)))
fmt.Println("neighbours of F:", list(packed.neighbours(5)))

links := newGraph(3, false)
links.add(0, 1)
links.add(2, 1)
fmt.Println("who links to page 1?", strings.Trim(fmt.Sprint(links.turnedRound().next[1]), "[]"))
```

</div>
</div>

```text
A: B C
B: A D
C: A D E
D: B C F
E: C F
F: D E
C and D: yes, C and F: no
found by: B<A C<A D<C E<C F<E
from F back to A: F E C A
A .11...
B 1..1..
C 1..11.
D .11..1
E ..1..1
F ...11.
start:   0 2 4 7 10 12 14
targets: B C A D A D E B C F C F D E
neighbours of C: A D E
neighbours of F: D E
who links to page 1? 0 2
```

First the lists from Step 2, and the walk from Step 7: `F<E` means that F was found by E. Then the matrix from Step 3, and then the two arrays from Step 5. The matrix is a mirror image of itself along the diagonal, as it always is when edges go both ways.

**Break it on purpose.**

**Break 1: store each edge once.** Leave out the other direction.

```text
A: B C
B: D
C: D E
D: F
E: F
F: 
```

A knows B, and B has never heard of A. From F, no way leads anywhere. A walk that starts at F would find nobody.

**Break 2: the same list for everyone.** In Python, make the lists with `[[]] * nodes`.

```text
A: B A C A D B D C E C F D F E
B: B A C A D B D C E C F D F E
C: B A C A D B D C E C F D F E
```

All six people have the same friends, because it is **one list with six names**. Every Python programmer runs into this once. The same happens with a matrix made like that. Rust cannot do it by accident: `vec![Vec::new(); n]` makes real copies.

**Break 3: forget the last entry of `start`.**

```text
IndexError: list index out of range
```

C still works. Only F fails, the last node, since its part has no end. **Always test the first and the last one.**

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Graph:
    """Nodes are numbers from 0. For each node, a list of its neighbours."""

    def __init__(self, nodes: int, both_ways: bool = True) -> None:
        self.next: list[list[int]] = [[] for _ in range(nodes)]
        self.both_ways = both_ways

    def add(self, a: int, b: int) -> None:
        self.next[a].append(b)
        if self.both_ways:
            self.next[b].append(a)

    def has(self, a: int, b: int) -> bool:
        return b in self.next[a]

    def turned_round(self) -> Graph:
        """The same edges in the other direction: who points at me?"""
        other = Graph(len(self.next), both_ways=False)
        for a, neighbours in enumerate(self.next):
            for b in neighbours:
                other.add(b, a)
        return other

    def walk(self, start: int) -> list[int | None]:
        """Who can be reached from `start`? For each node: who found it, or None."""
        found_by: list[int | None] = [None] * len(self.next)
        found_by[start] = start
        to_do = [start]
        while to_do:
            node = to_do.pop()
            for other in self.next[node]:
                if found_by[other] is None:  # new, so write it down in both
                    found_by[other] = node
                    to_do.append(other)
        return found_by


def to_matrix(graph: Graph) -> list[list[bool]]:
    size = len(graph.next)
    matrix = [[False] * size for _ in range(size)]
    for a, neighbours in enumerate(graph.next):
        for b in neighbours:
            matrix[a][b] = True
    return matrix


class Packed:
    """All neighbours in one long list. `start` says where each node's part begins."""

    def __init__(self, graph: Graph) -> None:
        self.start, self.targets = [0], []
        for neighbours in graph.next:
            self.targets += neighbours
            self.start.append(len(self.targets))

    def neighbours(self, a: int) -> list[int]:
        return self.targets[self.start[a] : self.start[a + 1]]


if __name__ == "__main__":
    names = "ABCDEF"
    graph = Graph(6)
    for a, b in ["AB", "AC", "BD", "CD", "CE", "DF", "EF"]:
        graph.add(names.index(a), names.index(b))
    for a, neighbours in enumerate(graph.next):
        print(f"{names[a]}: {' '.join(names[b] for b in neighbours)}")
    print(f"C and D: {'yes' if graph.has(2, 3) else 'no'}, C and F: {'yes' if graph.has(2, 5) else 'no'}")

    found_by = graph.walk(0)
    print("found by:", *(f"{names[a]}<{names[by]}" for a, by in enumerate(found_by) if a != by))
    way = [5]
    while way[-1] != 0:
        way.append(found_by[way[-1]])
    print("from F back to A:", *(names[node] for node in way))

    for name, row in zip(names, to_matrix(graph)):
        print(name, "".join("1" if edge else "." for edge in row))

    packed = Packed(graph)
    print("start:  ", *packed.start)
    print("targets:", *(names[b] for b in packed.targets))
    print("neighbours of C:", *(names[b] for b in packed.neighbours(2)))
    print("neighbours of F:", *(names[b] for b in packed.neighbours(5)))

    links = Graph(3, both_ways=False)
    links.add(0, 1)
    links.add(2, 1)
    print("who links to page 1?", *links.turned_round().next[1])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Nodes are numbers from 0. For each node, a list of its neighbours.
struct Graph {
    next: Vec<Vec<usize>>,
    both_ways: bool,
}

impl Graph {
    fn new(nodes: usize, both_ways: bool) -> Self {
        Graph {
            next: vec![Vec::new(); nodes],
            both_ways,
        }
    }

    fn add(&mut self, a: usize, b: usize) {
        self.next[a].push(b);
        if self.both_ways {
            self.next[b].push(a);
        }
    }

    fn has(&self, a: usize, b: usize) -> bool {
        self.next[a].contains(&b)
    }

    /// The same edges in the other direction: who points at me?
    fn turned_round(&self) -> Graph {
        let mut other = Graph::new(self.next.len(), false);
        for (a, neighbours) in self.next.iter().enumerate() {
            for &b in neighbours {
                other.add(b, a);
            }
        }
        other
    }

    /// Who can be reached from `start`? For each node: who found it, or None.
    fn walk(&self, start: usize) -> Vec<Option<usize>> {
        let mut found_by = vec![None; self.next.len()];
        found_by[start] = Some(start);
        let mut to_do = vec![start];
        while let Some(node) = to_do.pop() {
            for &other in &self.next[node] {
                if found_by[other].is_none() {
                    found_by[other] = Some(node); // new, so write it down in both
                    to_do.push(other);
                }
            }
        }
        found_by
    }
}

fn to_matrix(graph: &Graph) -> Vec<Vec<bool>> {
    let size = graph.next.len();
    let mut matrix = vec![vec![false; size]; size];
    for (a, neighbours) in graph.next.iter().enumerate() {
        for &b in neighbours {
            matrix[a][b] = true;
        }
    }
    matrix
}

/// All neighbours in one long list. `start` says where each node's part begins.
struct Packed {
    start: Vec<usize>,
    targets: Vec<usize>,
}

impl Packed {
    fn new(graph: &Graph) -> Self {
        let (mut start, mut targets) = (vec![0], Vec::new());
        for neighbours in &graph.next {
            targets.extend(neighbours);
            start.push(targets.len());
        }
        Packed { start, targets }
    }

    fn neighbours(&self, a: usize) -> &[usize] {
        &self.targets[self.start[a]..self.start[a + 1]]
    }
}

fn main() {
    let names = ["A", "B", "C", "D", "E", "F"];
    let number = |name: &str| names.iter().position(|n| *n == name).unwrap();
    let list = |nodes: &[usize]| {
        nodes
            .iter()
            .map(|&n| names[n])
            .collect::<Vec<_>>()
            .join(" ")
    };
    let mut graph = Graph::new(6, true);
    for edge in ["AB", "AC", "BD", "CD", "CE", "DF", "EF"] {
        graph.add(number(&edge[..1]), number(&edge[1..]));
    }
    for (a, neighbours) in graph.next.iter().enumerate() {
        println!("{}: {}", names[a], list(neighbours));
    }
    let answer = |a, b| if graph.has(a, b) { "yes" } else { "no" };
    println!("C and D: {}, C and F: {}", answer(2, 3), answer(2, 5));

    let found_by: Vec<usize> = graph.walk(0).into_iter().flatten().collect(); // all were found
    let notes: Vec<_> = (1..6)
        .map(|a| format!("{}<{}", names[a], names[found_by[a]]))
        .collect();
    println!("found by: {}", notes.join(" "));
    let mut way = vec![5];
    while way[way.len() - 1] != 0 {
        way.push(found_by[way[way.len() - 1]]);
    }
    println!("from F back to A: {}", list(&way));

    for (name, row) in names.iter().zip(to_matrix(&graph)) {
        let row: String = row
            .iter()
            .map(|&edge| if edge { '1' } else { '.' })
            .collect();
        println!("{name} {row}");
    }

    let packed = Packed::new(&graph);
    let start: Vec<_> = packed.start.iter().map(usize::to_string).collect();
    println!("start:   {}", start.join(" "));
    println!("targets: {}", list(&packed.targets));
    println!("neighbours of C: {}", list(packed.neighbours(2)));
    println!("neighbours of F: {}", list(packed.neighbours(5)));

    let mut links = Graph::new(3, false);
    links.add(0, 1);
    links.add(2, 1);
    let sources: Vec<_> = links.turned_round().next[1]
        .iter()
        .map(usize::to_string)
        .collect();
    println!("who links to page 1? {}", sources.join(" "));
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

// Graph: nodes are numbers from 0. For each node, a list of its neighbours.
type Graph struct {
	next     [][]int
	bothWays bool
}

func newGraph(nodes int, bothWays bool) *Graph {
	return &Graph{make([][]int, nodes), bothWays}
}

func (g *Graph) add(a, b int) {
	g.next[a] = append(g.next[a], b)
	if g.bothWays {
		g.next[b] = append(g.next[b], a)
	}
}

func (g *Graph) has(a, b int) bool { return slices.Contains(g.next[a], b) }

// turnedRound has the same edges in the other direction: who points at me?
func (g *Graph) turnedRound() *Graph {
	other := newGraph(len(g.next), false)
	for a, neighbours := range g.next {
		for _, b := range neighbours {
			other.add(b, a)
		}
	}
	return other
}

// walk: who can be reached from start? For each node, who found it, or -1.
func (g *Graph) walk(start int) []int {
	foundBy := slices.Repeat([]int{-1}, len(g.next))
	foundBy[start] = start
	toDo := []int{start}
	for len(toDo) > 0 {
		node := toDo[len(toDo)-1]
		toDo = toDo[:len(toDo)-1]
		for _, other := range g.next[node] {
			if foundBy[other] == -1 { // new, so write it down in both
				foundBy[other] = node
				toDo = append(toDo, other)
			}
		}
	}
	return foundBy
}

func toMatrix(g *Graph) [][]bool {
	matrix := make([][]bool, len(g.next))
	for a, neighbours := range g.next {
		matrix[a] = make([]bool, len(g.next))
		for _, b := range neighbours {
			matrix[a][b] = true
		}
	}
	return matrix
}

// Packed has all neighbours in one long list. start says where each node's part begins.
type Packed struct{ start, targets []int }

func pack(g *Graph) Packed {
	p := Packed{start: []int{0}}
	for _, neighbours := range g.next {
		p.targets = append(p.targets, neighbours...)
		p.start = append(p.start, len(p.targets))
	}
	return p
}

func (p Packed) neighbours(a int) []int { return p.targets[p.start[a]:p.start[a+1]] }

func main() {
	const names = "ABCDEF"
	list := func(nodes []int) string {
		var out []string
		for _, node := range nodes {
			out = append(out, names[node:node+1])
		}
		return strings.Join(out, " ")
	}
	graph := newGraph(6, true)
	for _, edge := range []string{"AB", "AC", "BD", "CD", "CE", "DF", "EF"} {
		graph.add(strings.Index(names, edge[:1]), strings.Index(names, edge[1:]))
	}
	for a, neighbours := range graph.next {
		fmt.Printf("%c: %s\n", names[a], list(neighbours))
	}
	answer := map[bool]string{true: "yes", false: "no"}
	fmt.Printf("C and D: %s, C and F: %s\n", answer[graph.has(2, 3)], answer[graph.has(2, 5)])

	foundBy := graph.walk(0)
	fmt.Print("found by:")
	for a := 1; a < 6; a++ {
		fmt.Printf(" %c<%c", names[a], names[foundBy[a]])
	}
	way := []int{5}
	for way[len(way)-1] != 0 {
		way = append(way, foundBy[way[len(way)-1]])
	}
	fmt.Println("\nfrom F back to A:", list(way))

	for a, row := range toMatrix(graph) {
		fmt.Printf("%c ", names[a])
		for _, edge := range row {
			fmt.Print(map[bool]string{true: "1", false: "."}[edge])
		}
		fmt.Println()
	}

	packed := pack(graph)
	fmt.Println("start:  ", strings.Trim(fmt.Sprint(packed.start), "[]"))
	fmt.Println("targets:", list(packed.targets))
	fmt.Println("neighbours of C:", list(packed.neighbours(2)))
	fmt.Println("neighbours of F:", list(packed.neighbours(5)))

	links := newGraph(3, false)
	links.add(0, 1)
	links.add(2, 1)
	fmt.Println("who links to page 1?", strings.Trim(fmt.Sprint(links.turnedRound().next[1]), "[]"))
}
```

</div>
</div>

## In your standard library

There is no graph type in any of the three, and it is hardly missed. The usual forms are:

| | With numbers | With names |
| --- | --- | --- |
| Python | `[[] for _ in range(n)]` | `defaultdict(list)` |
| Rust | `vec![Vec::new(); n]` | `HashMap<String, Vec<String>>` |
| Go | `make([][]int, n)` | `map[string][]string` |

Python also has `graphlib.TopologicalSorter`, which takes a dictionary of dependencies and gives an order. For larger work there are `networkx` in Python, `petgraph` in Rust and `gonum/graph` in Go.

A note on Rust. Do not try to link nodes with references to each other, as you would draw it. With circles, nobody could say who owns whom. Keep all nodes in one `Vec`, and use their numbers as edges. This is not a workaround. It is the faster way in every language.

## Put it to work

### What has to be tested again?

*A project has eight packages. Someone changes `prices`. Which others could be broken by that?*

The file says what each package **needs**. The question is the reverse: who needs `prices`? And who needs *those*? So turn all edges round, start at `prices`, and collect everything that can be reached.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import defaultdict

BUILD_FILE = """\
shop: basket, payment, web
basket: stock, prices
payment: prices, bank
web: http
bank: http
stock:
prices:
http:
"""


def read(text: str) -> dict[str, list[str]]:
    """For each package, the packages it needs."""
    needs = {}
    for line in text.splitlines():
        package, _, others = line.partition(":")
        needs[package] = [name.strip() for name in others.split(",") if name.strip()]
    return needs


def affected_by(needs: dict[str, list[str]], changed: str) -> list[str]:
    """Everything that has to be tested again."""
    needed_by = defaultdict(list)  # the same edges, turned round
    for package, others in needs.items():
        for other in others:
            needed_by[other].append(package)
    found, to_do = {changed}, [changed]
    while to_do:
        for package in needed_by[to_do.pop()]:
            if package not in found:
                found.add(package)
                to_do.append(package)
    return sorted(found - {changed})


if __name__ == "__main__":
    needs = read(BUILD_FILE)
    print("shop needs:", ", ".join(needs["shop"]))
    for changed in ("prices", "http", "stock", "shop"):
        print(f"{changed} changed, test again:", ", ".join(affected_by(needs, changed)) or "nothing")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeSet, HashMap};

const BUILD_FILE: &str = "\
shop: basket, payment, web
basket: stock, prices
payment: prices, bank
web: http
bank: http
stock:
prices:
http:
";

type Edges<'a> = HashMap<&'a str, Vec<&'a str>>;

/// For each package, the packages it needs.
fn read(text: &str) -> Edges<'_> {
    let packages = text.lines().filter_map(|line| line.split_once(':'));
    packages
        .map(|(package, others)| {
            let others = others
                .split(',')
                .map(str::trim)
                .filter(|name| !name.is_empty());
            (package, others.collect())
        })
        .collect()
}

/// Everything that has to be tested again.
fn affected_by<'a>(needs: &Edges<'a>, changed: &'a str) -> Vec<&'a str> {
    let mut needed_by: Edges = HashMap::new(); // the same edges, turned round
    for (package, others) in needs {
        for other in others {
            needed_by.entry(other).or_default().push(package);
        }
    }
    let (mut found, mut to_do) = (BTreeSet::from([changed]), vec![changed]);
    while let Some(next) = to_do.pop() {
        for &package in needed_by.get(next).into_iter().flatten() {
            if found.insert(package) {
                to_do.push(package);
            }
        }
    }
    found.remove(changed);
    found.into_iter().collect()
}

fn main() {
    let needs = read(BUILD_FILE);
    println!("shop needs: {}", needs["shop"].join(", "));
    for changed in ["prices", "http", "stock", "shop"] {
        let affected = affected_by(&needs, changed).join(", ");
        let affected = if affected.is_empty() {
            "nothing".to_string()
        } else {
            affected
        };
        println!("{changed} changed, test again: {affected}");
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
	"maps"
	"slices"
	"strings"
)

const buildFile = `shop: basket, payment, web
basket: stock, prices
payment: prices, bank
web: http
bank: http
stock:
prices:
http:`

// read gives, for each package, the packages it needs.
func read(text string) map[string][]string {
	needs := map[string][]string{}
	for _, line := range strings.Split(text, "\n") {
		name, others, _ := strings.Cut(line, ":")
		needs[name] = strings.FieldsFunc(others, func(r rune) bool { return r == ',' || r == ' ' })
	}
	return needs
}

// affectedBy is everything that has to be tested again.
func affectedBy(needs map[string][]string, changed string) []string {
	neededBy := map[string][]string{} // the same edges, turned round
	for name, others := range needs {
		for _, other := range others {
			neededBy[other] = append(neededBy[other], name)
		}
	}
	found, toDo := map[string]bool{changed: true}, []string{changed}
	for len(toDo) > 0 {
		next := toDo[len(toDo)-1]
		toDo = toDo[:len(toDo)-1]
		for _, name := range neededBy[next] {
			if !found[name] {
				found[name] = true
				toDo = append(toDo, name)
			}
		}
	}
	delete(found, changed)
	return slices.Sorted(maps.Keys(found))
}

func main() {
	needs := read(buildFile)
	fmt.Println("shop needs:", strings.Join(needs["shop"], ", "))
	for _, changed := range []string{"prices", "http", "stock", "shop"} {
		affected := cmp.Or(strings.Join(affectedBy(needs, changed), ", "), "nothing")
		fmt.Printf("%s changed, test again: %s\n", changed, affected)
	}
}
```

</div>
</div>

```text
shop needs: basket, payment, web
prices changed, test again: basket, payment, shop
http changed, test again: bank, payment, shop, web
stock changed, test again: basket, shop
shop changed, test again: nothing
```

The nodes here are names, so a map takes the place of the list. That is fine for some thousands. For millions, give each name a number first, as shown above, and use lists.

The loop is the walk from Step 7. Follow it once for `prices`: it is needed by `basket` and `payment`, so both are found. `payment` is needed by `shop`, which is new. `shop` is needed by nobody. `basket` is needed by `shop` as well, but that one is known already. Three packages were found, and nothing is left to do.

Every build tool does this, and every spreadsheet: change a cell, and all cells that depend on it are computed again.

### Two tables

*Ada does not speak to Dan, Dan not to Ben, and Ben not to Eve. There are two tables. Nobody should sit with someone they do not speak to. Is that possible, and who sits where?*

Guests are nodes, and quarrels are edges. Put Ada at table 1. Then nothing is left to choose: Dan **must** sit at table 2, Ben at table 1 again, and Eve at table 2. So walk through the graph, and hand on a number instead of a mark. Whoever finds a guest gives them *the other table*.

And if a guest who is already seated turns out to have a quarrel at their own table? Every step was forced, so no other seating would work either. Then two tables are not enough.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def seat(guests: list[str], quarrels: list[tuple[str, str]]) -> dict[str, int] | None:
    """A table, 1 or 2, for each guest, or None if two tables are not enough."""
    avoids: dict[str, list[str]] = {name: [] for name in guests}
    for a, b in quarrels:
        avoids[a].append(b)
        avoids[b].append(a)
    table: dict[str, int] = {}
    for first in guests:  # there may be several groups that have nothing to do with each other
        if first in table:
            continue
        table[first] = 1
        to_do = [first]
        while to_do:
            guest = to_do.pop()
            for other in avoids[guest]:
                if other not in table:
                    table[other] = 3 - table[guest]  # 1 becomes 2, and 2 becomes 1
                    to_do.append(other)
                elif table[other] == table[guest]:
                    return None  # both were forced to the same table
    return table


def show(table: dict[str, int] | None) -> str:
    if table is None:
        return "two tables are not enough"
    return ", ".join(f"{name} {number}" for name, number in sorted(table.items()))


if __name__ == "__main__":
    guests = ["ada", "ben", "cyd", "dan", "eve"]
    quarrels = [("ada", "dan"), ("dan", "ben"), ("ben", "eve")]
    print(show(seat(guests, quarrels)))
    print(show(seat(guests, quarrels + [("eve", "dan")])))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, HashMap};

type Tables = BTreeMap<&'static str, u8>;

/// A table, 1 or 2, for each guest, or None if two tables are not enough.
fn seat(guests: &[&'static str], quarrels: &[(&'static str, &'static str)]) -> Option<Tables> {
    let mut avoids: HashMap<_, Vec<_>> = HashMap::new();
    for &(a, b) in quarrels {
        avoids.entry(a).or_default().push(b);
        avoids.entry(b).or_default().push(a);
    }
    let mut table = Tables::new();
    for &first in guests {
        // there may be several groups that have nothing to do with each other
        if table.contains_key(first) {
            continue;
        }
        table.insert(first, 1);
        let mut to_do = vec![first];
        while let Some(guest) = to_do.pop() {
            let mine = table[guest];
            for &other in avoids.get(guest).into_iter().flatten() {
                match table.get(other) {
                    None => {
                        table.insert(other, 3 - mine); // 1 becomes 2, and 2 becomes 1
                        to_do.push(other);
                    }
                    Some(&theirs) if theirs == mine => return None, // both forced to one table
                    Some(_) => {}
                }
            }
        }
    }
    Some(table)
}

fn show(table: Option<Tables>) -> String {
    let Some(table) = table else {
        return "two tables are not enough".to_string();
    };
    let parts: Vec<_> = table
        .iter()
        .map(|(name, n)| format!("{name} {n}"))
        .collect();
    parts.join(", ")
}

fn main() {
    let guests = ["ada", "ben", "cyd", "dan", "eve"];
    let mut quarrels = vec![("ada", "dan"), ("dan", "ben"), ("ben", "eve")];
    println!("{}", show(seat(&guests, &quarrels)));
    quarrels.push(("eve", "dan"));
    println!("{}", show(seat(&guests, &quarrels)));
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

// seat gives a table, 1 or 2, for each guest, or nil if two tables are not enough.
func seat(guests []string, quarrels [][2]string) map[string]int {
	avoids := map[string][]string{}
	for _, q := range quarrels {
		avoids[q[0]] = append(avoids[q[0]], q[1])
		avoids[q[1]] = append(avoids[q[1]], q[0])
	}
	table := map[string]int{}
	for _, first := range guests { // there may be several groups that have nothing to do with each other
		if table[first] != 0 {
			continue
		}
		table[first] = 1
		toDo := []string{first}
		for len(toDo) > 0 {
			guest := toDo[len(toDo)-1]
			toDo = toDo[:len(toDo)-1]
			for _, other := range avoids[guest] {
				if table[other] == 0 {
					table[other] = 3 - table[guest] // 1 becomes 2, and 2 becomes 1
					toDo = append(toDo, other)
				} else if table[other] == table[guest] {
					return nil // both were forced to the same table
				}
			}
		}
	}
	return table
}

func show(guests []string, table map[string]int) string {
	if table == nil {
		return "two tables are not enough"
	}
	var parts []string
	for _, name := range guests {
		parts = append(parts, fmt.Sprint(name, " ", table[name]))
	}
	return strings.Join(parts, ", ")
}

func main() {
	guests := []string{"ada", "ben", "cyd", "dan", "eve"}
	quarrels := [][2]string{{"ada", "dan"}, {"dan", "ben"}, {"ben", "eve"}}
	fmt.Println(show(guests, seat(guests, quarrels)))
	quarrels = append(quarrels, [2]string{"eve", "dan"})
	fmt.Println(show(guests, seat(guests, quarrels)))
}
```

</div>
</div>
{% endraw %}

```text
ada 1, ben 1, cyd 1, dan 2, eve 2
two tables are not enough
```

Cyd has no quarrel with anybody, so the walk from Ada never gets there. That is why the outer loop starts a new walk for everyone who has no table yet. **Whenever a graph may consist of several parts, walk from every node that has not been found.**

In the second case, Eve does not speak to Dan either. Dan, Ben and Eve are now a circle of three, and three people cannot take turns between two tables. A graph that can be split like this is called *bipartite*. The same question decides whether tasks can be shared between two teams, or whether a map can be drawn in two colours.

### How many rooms are there?

*A floor plan is made of squares. `#` is a wall. How many rooms does it have, and how large are they?*

Where is the graph? Each free square is a node. Two squares that touch are connected. **A room is everything that can be reached from one square.**

Nobody has to store these edges. A small function works out the neighbours of any square.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
PLAN = [
    "#########",
    "#..#....#",
    "#..#.####",
    "#....#..#",
    "######..#",
    "#........",
    "#########",
]


def is_floor(row: int, column: int) -> bool:
    inside = 0 <= row < len(PLAN) and 0 <= column < len(PLAN[row])
    return inside and PLAN[row][column] == "."


def neighbours(row: int, column: int) -> list[tuple[int, int]]:
    """No edges are stored. They are worked out when somebody asks."""
    around = [(row - 1, column), (row, column + 1), (row + 1, column), (row, column - 1)]
    return [place for place in around if is_floor(*place)]


def rooms() -> list[int]:
    """The number of squares in each room."""
    seen, sizes = set(), []
    for row, line in enumerate(PLAN):
        for column, square in enumerate(line):
            if square == "#" or (row, column) in seen:
                continue
            seen.add((row, column))
            to_do, size = [(row, column)], 0
            while to_do:
                size += 1
                for place in neighbours(*to_do.pop()):
                    if place not in seen:
                        seen.add(place)
                        to_do.append(place)
            sizes.append(size)
    return sizes


if __name__ == "__main__":
    print("neighbours of row 3, column 4:", *neighbours(3, 4))
    print("rooms with this many squares:", *rooms())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashSet;

const PLAN: [&str; 7] = [
    "#########",
    "#..#....#",
    "#..#.####",
    "#....#..#",
    "######..#",
    "#........",
    "#########",
];

type Place = (usize, usize); // row and column

fn is_floor((row, column): Place) -> bool {
    // get gives None for a place outside the plan
    PLAN.get(row).and_then(|line| line.as_bytes().get(column)) == Some(&b'.')
}

/// No edges are stored. They are worked out when somebody asks.
fn neighbours((row, column): Place) -> Vec<Place> {
    let around = [
        (row.wrapping_sub(1), column), // 0 becomes a huge number, which is outside too
        (row, column + 1),
        (row + 1, column),
        (row, column.wrapping_sub(1)),
    ];
    around
        .into_iter()
        .filter(|&place| is_floor(place))
        .collect()
}

/// The number of squares in each room.
fn rooms() -> Vec<usize> {
    let (mut seen, mut sizes) = (HashSet::new(), Vec::new());
    let places = (0..PLAN.len()).flat_map(|r| (0..PLAN[r].len()).map(move |c| (r, c)));
    for place in places.filter(|&place| is_floor(place)) {
        if !seen.insert(place) {
            continue;
        }
        let (mut to_do, mut size) = (vec![place], 0);
        while let Some(place) = to_do.pop() {
            size += 1;
            to_do.extend(
                neighbours(place)
                    .into_iter()
                    .filter(|&next| seen.insert(next)),
            );
        }
        sizes.push(size);
    }
    sizes
}

fn main() {
    let places: Vec<_> = neighbours((3, 4))
        .iter()
        .map(|p| format!("{p:?}"))
        .collect();
    println!("neighbours of row 3, column 4: {}", places.join(" "));
    let sizes: Vec<_> = rooms().iter().map(usize::to_string).collect();
    println!("rooms with this many squares: {}", sizes.join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

var plan = []string{
	"#########",
	"#..#....#",
	"#..#.####",
	"#....#..#",
	"######..#",
	"#........",
	"#########",
}

type Place struct{ row, column int }

func isFloor(p Place) bool {
	inside := p.row >= 0 && p.row < len(plan) && p.column >= 0 && p.column < len(plan[p.row])
	return inside && plan[p.row][p.column] == '.'
}

// neighbours: no edges are stored. They are worked out when somebody asks.
func neighbours(p Place) (floor []Place) {
	for _, step := range []Place{{-1, 0}, {0, 1}, {1, 0}, {0, -1}} {
		next := Place{p.row + step.row, p.column + step.column}
		if isFloor(next) {
			floor = append(floor, next)
		}
	}
	return floor
}

// rooms gives the number of squares in each room.
func rooms() (sizes []int) {
	seen := map[Place]bool{}
	for row, line := range plan {
		for column, square := range line {
			start := Place{row, column}
			if square == '#' || seen[start] {
				continue
			}
			seen[start] = true
			toDo, size := []Place{start}, 0
			for len(toDo) > 0 {
				place := toDo[len(toDo)-1]
				toDo = toDo[:len(toDo)-1]
				size++
				for _, next := range neighbours(place) {
					if !seen[next] {
						seen[next] = true
						toDo = append(toDo, next)
					}
				}
			}
			sizes = append(sizes, size)
		}
	}
	return sizes
}

func main() {
	fmt.Print("neighbours of row 3, column 4:")
	for _, p := range neighbours(Place{3, 4}) {
		fmt.Printf(" (%d, %d)", p.row, p.column)
	}
	fmt.Print("\nrooms with this many squares:")
	for _, size := range rooms() {
		fmt.Print(" ", size)
	}
	fmt.Println()
}
```

</div>
</div>
{% endraw %}

```text
neighbours of row 3, column 4: (2, 4) (3, 3)
rooms with this many squares: 13 12
```

There are two rooms, though it looks like more. The gap in row 3 joins the left part to the passage at the top. (Check it with a finger.)

The other room has a door to the outside, in the wall on the right. That square lies at the edge of the plan, and one of its four neighbours does not exist. So `is_floor` first asks whether the place is on the plan at all. Nearly every program on a grid that crashes does so because this check is missing.

The same program counts islands on a map, fills an area with colour in a paint program, and measures spots in a microscope picture.

## Where it is used

- **Maps and navigation.** Crossings are nodes, and roads are edges with a length or a time.
- **Social networks**, for "people you may know": friends of friends.
- **Programs.** Which function calls which, which package needs which, which piece of memory is still in use. Garbage collectors walk through a graph.
- **The web.** Google began with a simple idea: a page is important if important pages link to it.
- **Money.** Banks look for circles of transfers.
- **Neural networks** are directed graphs of computations.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- The connections are what you are interested in, not only the things.
- Questions such as "can I get there?", "what is the shortest way?", "what depends on this?", "who belongs together?".
- States and moves: puzzles, games, step-by-step processes.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Each thing has exactly one parent. That is a tree, and simpler.
- You only look things up by a key. A hash table.
- You only ask whether two things are connected in *some* way, while more connections arrive. [Union-find](/data-structures/misc/union-find/) is quicker.

</div>
</div>

## Drawbacks

- **Memory jumps.** Neighbours can be anywhere. Large graphs are among the things that processors find hardest.
- **Hard to divide between machines.** However you cut, edges cross the border.
- **Some questions about graphs have no fast answer.** The shortest round trip through all cities is the famous one.
- **Libraries differ**, and changing from one form to another costs a pass through everything. Decide early.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Folders, organisation charts | [Tree](/data-structures/trees/binary-tree/) | One parent each, no circles. |
| "Are they in the same group?" | [Union-find](/data-structures/misc/union-find/) | A few steps, without a search. |
| Connections stored permanently | A table with two columns in a database, with an [index](/data-structures/storage/b-tree/) on each | It is an edge list that can be searched. |
| Groups of more than two | A graph with two kinds of nodes: people and groups | An edge always joins exactly two. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "knows", "leads to", "borders on", "needs" | A verb between two things is an edge. |
| "from … to …", in each row of a table | Every row is an edge. |
| "can be turned into" | The nodes are situations, and the edges are moves. |

**Change one sentence.** "Every folder lies in one other folder." A [tree](/data-structures/trees/binary-tree/). "Every page can link to every other page." A graph, and from now on you have to remember where you have been.

**The question that decides.** Can I finish this sentence? "A node is a …, and there is an edge if …" As soon as you can, every method for graphs is open to you.

## Check yourself

<details class="check">
<summary>A road network has 1 million crossings and 2.5 million roads that go both ways. How many entries do the lists have? How many cells would a matrix have?</summary>
<p>5 million entries, and a million times a million cells.</p>
</details>

<details class="check">
<summary>In a directed graph with lists, how do you find everyone who points at node 7?</summary>
<p>Go through all lists and look for a 7. If you need that more than once, turn the graph round.</p>
</details>

<details class="check">
<summary>What does the sum of all degrees tell you?</summary>
<p>Twice the number of edges, since each edge has two ends.</p>
</details>

<details class="check">
<summary>Does a matrix for a graph with weights work with 0 for "no edge"?</summary>
<p>Only if no edge can have the weight 0. Otherwise use infinity, or an empty value. For shortest ways, infinity is practical, because it never wins.</p>
</details>

<details class="check">
<summary>You have two jugs, with 5 and 3 litres, and want to measure 4 litres. What are the nodes, and what are the edges?</summary>
<p>A node is how much is in both jugs, such as (5, 0). An edge is one action: fill, empty, or pour over. The solution is a way from (0, 0) to a node with 4 in it.</p>
</details>

## Practice

The expected results are in brackets.

1. **Common friends.** In the graph of this page, four pairs have two friends in common without being friends themselves. Which ones? (A and D, B and C, C and F, D and E)
2. **Is it a tree?** Given a graph whose edges go both ways, decide. (0–1, 1–2, 1–3 is one. 0–1, 1–2, 0–2 with a fourth node 3 has the right number of edges, and is none.)
3. **The celebrity.** In a directed graph, find the person whom everyone knows and who knows nobody. How few questions do you need? (Five people: 0 knows 1 and 2, 1 knows 2, 3 knows 0 and 2, 4 knows 2 and 3. It is 2, and 12 questions are enough. If 2 also knows 4, there is none.)
4. **From names to numbers.** Read lines like `Oslo Bergen 463`, and build lists with weights. (With the lines `Oslo Bergen 463`, `Oslo Trondheim 494` and `Bergen Stavanger 210`, the roads from Bergen lead to Oslo, 463, and to Stavanger, 210.)
5. **A knight.** How many squares can a knight reach from the corner of a chessboard in exactly two moves? Coming back to the corner counts. (10)
6. **Copy a graph** whose nodes are linked with references, circles included. (Let A point to B and C, B to C, and C to A. In the copy, the way A, C, A must lead back to the *same* new node, and to no old one.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> For each node, look at all pairs of its neighbours. B and C have A and D in common. The others are A and D, C and F, and D and E.</p>
<p><strong>2.</strong> A tree has exactly <code>V − 1</code> edges, and everything can be reached from node 0. Check both: count the edges, and walk once.</p>
<p><strong>3.</strong> Ask "does A know B?". Either answer rules out one of the two. After <code>V − 1</code> questions, one person is left. Check that one.</p>
<p><strong>4.</strong> A map from name to number. A new name gets the next free number. A second list goes from number to name.</p>
<p><strong>5.</strong> The eight possible jumps are the edges. Work them out, and leave out those that go off the board.</p>
<p><strong>6.</strong> A map from the old node to its copy. If a node is in the map already, use the copy and do not go on.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
# 1. meet at a friend
def common_friends(graph: Graph) -> list[tuple[int, int]]:
    meet: dict[tuple[int, int], int] = {}
    for friends in graph.next:
        for a in friends:
            for b in friends:
                if a < b and not graph.has(a, b):
                    meet[a, b] = meet.get((a, b), 0) + 1
    return sorted(pair for pair, times in meet.items() if times >= 2)


def is_tree(graph: Graph) -> bool:  # 2. the right number, and all connected
    edges = sum(len(neighbours) for neighbours in graph.next) // 2
    return edges == len(graph.next) - 1 and None not in graph.walk(0)


# 3. (who, questions)
def celebrity(knows: list[set[int]]) -> tuple[int | None, int]:
    questions = 0

    def ask(a: int, b: int) -> bool:
        nonlocal questions
        questions += 1
        return b in knows[a]

    left = 0
    for other in range(1, len(knows)):
        if ask(left, other):
            # whoever knows somebody is out, and otherwise `other` is
            left = other
    for other in range(len(knows)):
        if other != left and (ask(left, other) or not ask(other, left)):
            return None, questions
    return left, questions


# 4.
def read_roads(text: str) -> tuple[list[str], list[list[tuple[int, int]]]]:
    number: dict[str, int] = {}
    names: list[str] = []
    roads: list[list[tuple[int, int]]] = []
    for line in text.splitlines():
        a, b, km = line.split()
        for name in (a, b):
            if name not in number:
                number[name] = len(names)
                names.append(name)
                roads.append([])
        roads[number[a]].append((number[b], int(km)))
        roads[number[b]].append((number[a], int(km)))
    return names, roads


# 5. work out the edges
def jumps(square: tuple[int, int]) -> list[tuple[int, int]]:
    out = []
    for r in range(8):
        for c in range(8):
            if sorted((abs(r - square[0]), abs(c - square[1]))) == [1, 2]:
                out.append((r, c))  # one step this way, and two the other way
    return out


class Person:
    def __init__(self, name: str) -> None:
        self.name = name
        self.knows: list[Person] = []


# 6.
def copy(node: Person, copies: dict[Person, Person] | None = None) -> Person:
    copies = {} if copies is None else copies
    if node not in copies:
        copies[node] = Person(node.name)  # note it BEFORE you go on
        copies[node].knows = [copy(other, copies) for other in node.knows]
    return copies[node]


def graph_of(nodes: int, edges: list[tuple[int, int]]) -> Graph:
    graph = Graph(nodes)
    for a, b in edges:
        graph.add(a, b)
    return graph


if __name__ == "__main__":
    names = "ABCDEF"
    pairs = ["AB", "AC", "BD", "CD", "CE", "DF", "EF"]
    page = graph_of(6, [(names.index(a), names.index(b)) for a, b in pairs])
    print([names[a] + names[b] for a, b in common_friends(page)])
    print(is_tree(graph_of(4, [(0, 1), (1, 2), (1, 3)])), end=" ")
    print(is_tree(graph_of(4, [(0, 1), (1, 2), (0, 2)])))
    print(celebrity([{1, 2}, {2}, set(), {0, 2}, {2, 3}]), end=" ")
    print(celebrity([{1, 2}, {2}, {4}, {0, 2}, {2, 3}])[0])
    names, roads = read_roads(
        "Oslo Bergen 463\nOslo Trondheim 494\nBergen Stavanger 210"
    )
    print([(names[b], km) for b, km in roads[names.index("Bergen")]])
    print(len({after for square in jumps((0, 0)) for after in jumps(square)}))
    a, b, c = (Person(name) for name in "ABC")
    a.knows, b.knows, c.knows = [b, c], [c], [a]
    new = copy(a)
    print(new.knows[1].knows[0] is new, new is a)
```

In exercise 3, each question of the first loop throws out one person, whatever the answer is. If A knows B, then A is not the one. If A does not know B, then B is not the one.

In exercise 6, a new node must be in the map *before* you follow its arrows. Otherwise, a circle never ends. A graph with very long chains would need a list of its own in place of the recursion.

</details>
