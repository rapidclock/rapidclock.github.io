---
title: When a Node Is a State
kind: technique
description: A puzzle, a journey with a small tank, a house with locked doors. None of them looks like a graph, and all of them are one, as soon as you ask what somebody would have to know to go on from here. Learn to choose that answer, neither too small nor too large.
level: Intermediate
time: 55 min
prereqs:
  - /algorithms/graph/traversals-bfs-dfs/
  - /algorithms/graph/dijkstra/
next:
  - /algorithms/graph/topological-sort/
  - /algorithms/dynamic-programming/finding-the-state/
---

## The problem

You stand in a corridor. The key lies on the left, and behind the door on the right is the goal:

```text
a . @ . A . *
```

`@` is you, `a` is a key, `A` is the door that it opens, and `*` is the goal. How many steps do you need?

You see it at once: two to the left, six to the right, and that makes 8. Now give it to the [breadth-first search](/algorithms/graph/traversals-bfs-dfs/), which always finds the shortest way. Each field is a node, and neighbours are joined by an edge.

It goes one step to each side. On the right, the door is locked. On the left, it finds the key. From there, it would have to go back to the right, over the field next to the key. But it **has seen that field already**, and it never visits a field twice. So the line is empty, and the search says: *there is no way.*

The search is right about everything that it was told. What was it not told?

## Building the idea

### Step 1: The same place, but not the same situation

You stand on the same field twice: the first time without the key, and the second time with it. For the search, that is one node. For you, it is a large difference. **With the key, you can do things that you could not do before.**

So do not ask “*where* am I?” Ask this:

> **What would somebody have to know, so that they can go on from here in my place?**

They have to know the field, and whether they have the key. Nothing else. That is called the **state**, and from now on, the nodes of the graph are the states:

```text
(field 2, without the key)     (field 2, with the key)
```

These are two different nodes, and the search may visit both.

### Step 2: A second floor

Here is a picture for it. Draw the corridor twice, one above the other. On the lower floor, you have no key, and on the upper floor, you have it.

```text
with the key        a   .   @   .   A   .   *
                    ▲
without the key     a   .   @   .   A   .   *
```

Walking to the left or to the right, you stay on your floor. On the lower one, the door is a wall. On the upper one, it is an open field. There is one staircase between them, and it stands where the key lies. It only leads upwards, since you will not lose the key again.

And now, this is an ordinary map. The search finds: two to the left, up the stairs, six to the right. It has not become any cleverer. **We have only drawn the right map.**

With two keys, there are four floors: without a key, with `a`, with `b`, and with both.

### Step 3: You never draw the map

Nobody writes down both floors in a program. A search asks only one question: *which states can I reach from here in one step?* So write a function that answers it:

```text
next_states(field, keys):
    for each of the four directions:
        a wall, or a door without its key?   leave it out
        a key?                               (new field, keys and this one)
        anything else?                       (new field, the same keys)
```

The states come into being while the search is running, and those that nobody ever reaches never exist. The search itself does not even know that there are keys. It gets states, and puts them into a line and into a set.

### Step 4: Count before you program

How many states can there be? Multiply:

| What the state holds | How many | Together |
| --- | --- | --- |
| 7 fields, 1 key | 7 · 2 | 14 |
| 1,000 fields, 5 keys | 1,000 · 32 | 32,000 |
| 1,000 fields, 10 keys | 1,000 · 1,024 | about a million |
| 1,000 fields, 30 keys | 1,000 · a billion | hopeless |

Each key doubles the map. Up to about ten million states, a search is possible. Above that, you need another idea. This is the same multiplying as always. Only do it with the *states*, and not with the fields.

### Step 5: Not too little, and not too much

The state is the only thing that you really have to decide. Two mistakes are possible, and they feel quite different.

**Too little**, and the answer is wrong. That was the search without the key. The program does not crash, and it does not complain. It says “no way”, or it finds a way that is too long.

**Too much**, and the search never ends. Suppose that you also write down how many steps you have taken, or in which order you have found the keys. Then the same situation comes back again and again as a new state, and the search does not notice that it has been here before.

There is a simple test for both. Imagine two people whose states are the same:

> Can one of them do something from now on that the other one cannot? Then the state is **too small**.
>
> Is there something in the state that makes no difference for the future? Then it is **too large**. Leave it out.

The number of steps is a good example. It is important, since you want to know it in the end. But it does not change what is *possible* from here. So it does not belong into the state. The search keeps it next to it.

### Step 6: And when steps cost something?

Nothing changes in what you have just learned. If all steps cost the same, take a [breadth-first search](/algorithms/graph/traversals-bfs-dfs/). If they cost different amounts, take [Dijkstra](/algorithms/graph/dijkstra/). You have done that already with the voucher for a flight: Paris with a voucher and Paris without one were two nodes.

First decide what a state is. Then what a step is. Then what it costs. After that, the program is one that you have written before.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Keys and doors |
| --- | --- |
| State | the field, and the set of keys |
| Step | to one of the four neighbours, if it is no wall and no locked door |
| Cost of a step | always 1, so breadth first |
| Begin | the field with `@`, no key |
| Goal | the field with `*`, with any keys |
| How many states | fields · 2 for each key |

</div>

## What people get wrong

- **“A graph is a map with places and roads.”** It is anything where you can say what comes next. A chess position is a node, and a move is an edge.
- **“First, I have to build the graph.”** You only need a function that gives the next states. Most of the graph will never be looked at.
- **“The more I put into the state, the safer.”** Every detail multiplies the number of states. And a detail that never repeats, such as the time since the beginning, means that the search never meets a known state again.
- **“The shortest way never visits a place twice.”** It never visits a *state* twice. In the corridor, it uses two fields twice.
- **“The goal is one node.”** It can be many. Whoever arrives with one key or with both has arrived.

## Try it yourself

{% include viz.html type="key-floors" %}

1. Watch the corridor. Where does the search change to the other floor? And why does the number 3 stand on a field that has a 1 on the lower floor?
2. Now let “I have been here” mean only the place. In which step does it go wrong? Which field is refused, and what would the search have to know?
3. Take the castle with its two keys. One of the four floors stays empty. Which one is it, and why?
4. In the castle, find the field that the way uses twice. What has changed between the two visits?

## In code

`next_states` knows the rules, and `search` knows nothing about them. With `with_keys` switched off, a state counts as known if only its place is known, and that is the mistake from the beginning. A set of keys is a number whose [bits](/data-structures/foundations/binary-numbers/) say which keys are there.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

State = tuple[int, int, int]  # the row, the column, and the keys as bits
MOVES = {"left": (0, -1), "right": (0, 1), "up": (-1, 0), "down": (1, 0)}


def next_states(rows: list[str], state: State):
    """Everything that can be done in one step, and what it is called."""
    row, column, keys = state
    for name, (down, right) in MOVES.items():
        r, c = row + down, column + right
        if not (0 <= r < len(rows) and 0 <= c < len(rows[0])):
            continue
        field = rows[r][c]
        if field == "#":
            continue
        if field.isupper() and not keys >> (ord(field) - ord("A")) & 1:
            continue  # a door, and the key is missing
        now = keys
        if field.islower():
            now |= 1 << (ord(field) - ord("a"))  # pick it up
        yield name, (r, c, now)


def search(rows: list[str], with_keys: bool = True):
    """The names of the steps, or None, and how many states were seen."""
    row = next(r for r, line in enumerate(rows) if "@" in line)
    start = (row, rows[row].index("@"), 0)
    # what counts as "I have been here"?
    same = (lambda s: s) if with_keys else (lambda s: s[:2])
    came_from = {same(start): None}
    line = deque([start])
    while line:
        state = line.popleft()
        if rows[state[0]][state[1]] == "*":
            names = []
            while came_from[same(state)]:
                state, name = came_from[same(state)]
                names.append(name)
            return names[::-1], len(came_from)
        for name, after in next_states(rows, state):
            if same(after) not in came_from:
                came_from[same(after)] = (state, name)
                line.append(after)
    return None, len(came_from)


CORRIDOR = ["a.@.A.*"]
YARD = ["@..#*", ".#.A.", ".#.#.", "a..#."]
CASTLE = ["@.a#*", ".#.#B", "...A.", "##.#b"]

if __name__ == "__main__":
    for title, rows in [("corridor", CORRIDOR), ("yard", YARD), ("castle", CASTLE)]:
        for with_keys in (False, True):
            way, seen = search(rows, with_keys)
            what = "place and keys:" if with_keys else "place only:    "
            answer = f"{len(way)} steps" if way else "no way"
            print(f"{title}, {what} {answer}, {seen} states")
    way, _ = search(CORRIDOR)
    print(*way)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, VecDeque};

type State = (usize, usize, u8); // the row, the column, and the keys as bits
const MOVES: [(&str, i32, i32); 4] = [
    ("left", 0, -1),
    ("right", 0, 1),
    ("up", -1, 0),
    ("down", 1, 0),
];

/// Everything that can be done in one step, and what it is called.
fn next_states(rows: &[&str], state: State) -> Vec<(&'static str, State)> {
    let (row, column, keys) = state;
    let mut out = Vec::new();
    for (name, down, right) in MOVES {
        let (r, c) = (
            (row as i32 + down) as usize,
            (column as i32 + right) as usize,
        );
        // a step over the edge gives a huge number, and there is nothing there
        let Some(&field) = rows.get(r).and_then(|line| line.as_bytes().get(c)) else {
            continue;
        };
        if field == b'#' {
            continue;
        }
        if field.is_ascii_uppercase() && keys >> (field - b'A') & 1 == 0 {
            continue; // a door, and the key is missing
        }
        let mut now = keys;
        if field.is_ascii_lowercase() {
            now |= 1 << (field - b'a'); // pick it up
        }
        out.push((name, (r, c, now)));
    }
    out
}

/// The names of the steps, or None, and how many states were seen.
fn search(rows: &[&str], with_keys: bool) -> (Option<Vec<&'static str>>, usize) {
    let row = rows.iter().position(|line| line.contains('@')).unwrap();
    let start = (row, rows[row].find('@').unwrap(), 0);
    // what counts as "I have been here"?
    let same = |s: State| if with_keys { s } else { (s.0, s.1, 0) };
    let mut came_from = HashMap::from([(same(start), None)]);
    let mut line = VecDeque::from([start]);
    while let Some(mut state) = line.pop_front() {
        if rows[state.0].as_bytes()[state.1] == b'*' {
            let mut names = Vec::new();
            while let Some((before, name)) = came_from[&same(state)] {
                names.push(name);
                state = before;
            }
            names.reverse();
            return (Some(names), came_from.len());
        }
        for (name, after) in next_states(rows, state) {
            if !came_from.contains_key(&same(after)) {
                came_from.insert(same(after), Some((state, name)));
                line.push_back(after);
            }
        }
    }
    (None, came_from.len())
}

const CORRIDOR: &[&str] = &["a.@.A.*"];
const YARD: &[&str] = &["@..#*", ".#.A.", ".#.#.", "a..#."];
const CASTLE: &[&str] = &["@.a#*", ".#.#B", "...A.", "##.#b"];

fn main() {
    for (title, rows) in [("corridor", CORRIDOR), ("yard", YARD), ("castle", CASTLE)] {
        for with_keys in [false, true] {
            let (way, seen) = search(rows, with_keys);
            let what = if with_keys {
                "place and keys:"
            } else {
                "place only:    "
            };
            let answer = way.map_or("no way".to_string(), |w| format!("{} steps", w.len()));
            println!("{title}, {what} {answer}, {seen} states");
        }
    }
    println!("{}", search(CORRIDOR, true).0.unwrap().join(" "));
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

type State struct{ row, column, keys int } // the keys are bits

type Step struct {
	name string
	to   State
}

var moves = []Step{
	{"left", State{0, -1, 0}}, {"right", State{0, 1, 0}},
	{"up", State{-1, 0, 0}}, {"down", State{1, 0, 0}},
}

// nextStates: everything that can be done in one step, and what it is called.
func nextStates(rows []string, s State) []Step {
	out := []Step{}
	for _, move := range moves {
		r, c := s.row+move.to.row, s.column+move.to.column
		if r < 0 || r >= len(rows) || c < 0 || c >= len(rows[0]) || rows[r][c] == '#' {
			continue
		}
		field, keys := rows[r][c], s.keys
		if 'A' <= field && field <= 'Z' && keys>>(field-'A')&1 == 0 {
			continue // a door, and the key is missing
		}
		if 'a' <= field && field <= 'z' {
			keys |= 1 << (field - 'a') // pick it up
		}
		out = append(out, Step{move.name, State{r, c, keys}})
	}
	return out
}

// search returns the names of the steps, and how many states were seen.
func search(rows []string, withKeys bool) (names []string, seen int) {
	start := State{}
	for r, line := range rows {
		if c := strings.Index(line, "@"); c >= 0 {
			start = State{r, c, 0}
		}
	}
	same := func(s State) State { // what counts as "I have been here"?
		if !withKeys {
			s.keys = 0
		}
		return s
	}
	cameFrom := map[State]Step{same(start): {"", start}}
	line := []State{start}
	for len(line) > 0 {
		state := line[0]
		line = line[1:]
		if rows[state.row][state.column] == '*' {
			for cameFrom[same(state)].name != "" {
				names = append(names, cameFrom[same(state)].name)
				state = cameFrom[same(state)].to
			}
			slices.Reverse(names)
			return names, len(cameFrom)
		}
		for _, step := range nextStates(rows, state) {
			if _, known := cameFrom[same(step.to)]; !known {
				cameFrom[same(step.to)] = Step{step.name, state}
				line = append(line, step.to)
			}
		}
	}
	return nil, len(cameFrom)
}

func main() {
	corridor := []string{"a.@.A.*"}
	yard := []string{"@..#*", ".#.A.", ".#.#.", "a..#."}
	castle := []string{"@.a#*", ".#.#B", "...A.", "##.#b"}
	titles := []string{"corridor", "yard", "castle"}
	for i, rows := range [][]string{corridor, yard, castle} {
		for _, withKeys := range []bool{false, true} {
			way, seen := search(rows, withKeys)
			what, answer := "place only:    ", "no way"
			if withKeys {
				what = "place and keys:"
			}
			if way != nil {
				answer = fmt.Sprint(len(way), " steps")
			}
			fmt.Printf("%s, %s %s, %d states\n", titles[i], what, answer, seen)
		}
	}
	way, _ := search(corridor, true)
	fmt.Println(strings.Join(way, " "))
}
```

</div>
</div>

```text
corridor, place only:     no way, 4 states
corridor, place and keys: 8 steps, 10 states
yard, place only:     no way, 10 states
yard, place and keys: 10 steps, 23 states
castle, place only:     no way, 12 states
castle, place and keys: 10 steps, 28 states
left left right right right right right right
```

All three maps have a way, and without the keys in the state, the search finds none of them. Look also at the numbers of states. The castle has 14 fields and four floors, so 56 states would be possible. The search needed half of them.

## Put it to work

### The cheap petrol station

You drive from A to D, and your tank is empty. A litre costs 4 euros in A, 2 in B, 5 in C and 3 in D. The roads need this many litres: A to B 2, B to C 4, A to C 5, C to D 3. **The tank is small.** What is the cheapest way?

Filling up completely everywhere is wrong, since petrol is expensive in A. Buying as little as possible everywhere is wrong as well, since you would pay the price of C. You need to think ahead, and that is what the search does for you.

What would somebody have to know, so that they can take over the car? The town, and what is left in the tank. There are two kinds of steps:

- **Buy one litre.** That costs the price of this town, and leads from `(B, 2)` to `(B, 3)`.
- **Drive a road.** That costs nothing now, because the petrol is paid already. It leads from `(B, 4)` to `(C, 0)`.

The steps have different costs, so it is Dijkstra.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq

PRICE = {"A": 4, "B": 2, "C": 5, "D": 3}  # for one litre
ROADS = [("A", "B", 2), ("B", "C", 4), ("A", "C", 5), ("C", "D", 3)]  # litres

State = tuple[str, int]  # the town, and the litres in the tank


def next_states(state: State, tank: int):
    """What can be done, what it costs, and what it is called."""
    town, litres = state
    if litres < tank:
        yield PRICE[town], (town, litres + 1), "+"
    for a, b, needed in ROADS:
        for here, there in ((a, b), (b, a)):
            if here == town and needed <= litres:
                yield 0, (there, litres - needed), f" {there}"


def cheapest(start: str, goal: str, tank: int) -> tuple[int, str] | None:
    """The price and the way. The tank is empty at first. A + is a litre."""
    best = {(start, 0): 0}
    came_from: dict[State, tuple[State, str]] = {}
    heap = [(0, (start, 0))]
    done = set()
    while heap:
        price, state = heapq.heappop(heap)
        if state in done:
            continue
        done.add(state)
        if state[0] == goal:
            names = []
            while state in came_from:
                state, name = came_from[state]
                names.append(name)
            return price, "".join([start, *reversed(names)])
        for more, after, name in next_states(state, tank):
            if after not in best or price + more < best[after]:
                best[after] = price + more
                came_from[after] = (state, name)
                heapq.heappush(heap, (price + more, after))
    return None


if __name__ == "__main__":
    for tank in (7, 5, 4, 3):
        found = cheapest("A", "D", tank)
        answer = f"{found[0]} euros, {found[1]}" if found else "no way"
        print(f"tank for {tank} litres: {answer}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BinaryHeap, HashMap, HashSet};

type State = (char, u32); // the town, and the litres in the tank

const ROADS: [(char, char, u32); 4] = [('A', 'B', 2), ('B', 'C', 4), ('A', 'C', 5), ('C', 'D', 3)];

/// For one litre.
fn price_in(town: char) -> u32 {
    match town {
        'A' => 4,
        'B' => 2,
        'C' => 5,
        _ => 3,
    }
}

/// What can be done, what it costs, and what it is called.
fn next_states((town, litres): State, tank: u32) -> Vec<(u32, State, String)> {
    let mut out = Vec::new();
    if litres < tank {
        out.push((price_in(town), (town, litres + 1), "+".to_string()));
    }
    for (a, b, needed) in ROADS {
        for (here, there) in [(a, b), (b, a)] {
            if here == town && needed <= litres {
                out.push((0, (there, litres - needed), format!(" {there}")));
            }
        }
    }
    out
}

/// The price and the way. The tank is empty at first. A + is a litre.
fn cheapest(start: char, goal: char, tank: u32) -> Option<(u32, String)> {
    let mut best = HashMap::from([((start, 0), 0)]);
    let mut came_from: HashMap<State, (State, String)> = HashMap::new();
    let mut heap = BinaryHeap::from([Reverse((0, (start, 0)))]);
    let mut done = HashSet::new();
    while let Some(Reverse((price, mut state))) = heap.pop() {
        if !done.insert(state) {
            continue;
        }
        if state.0 == goal {
            let mut names = Vec::new();
            while let Some((before, name)) = came_from.get(&state) {
                names.push(name.as_str());
                state = *before;
            }
            names.reverse();
            return Some((price, format!("{start}{}", names.concat())));
        }
        for (more, after, name) in next_states(state, tank) {
            if best.get(&after).is_none_or(|&b| price + more < b) {
                best.insert(after, price + more);
                came_from.insert(after, (state, name));
                heap.push(Reverse((price + more, after)));
            }
        }
    }
    None
}

fn main() {
    for tank in [7, 5, 4, 3] {
        let answer = match cheapest('A', 'D', tank) {
            Some((price, way)) => format!("{price} euros, {way}"),
            None => "no way".to_string(),
        };
        println!("tank for {tank} litres: {answer}");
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
	"slices"
	"strings"
)

type State struct {
	town   string
	litres int
}

type Step struct {
	price int // what it costs. In the heap: what everything has cost so far
	to    State
	name  string
}

type Road struct {
	a, b   string
	needed int // litres
}

var price = map[string]int{"A": 4, "B": 2, "C": 5, "D": 3} // for one litre
var roads = []Road{{"A", "B", 2}, {"B", "C", 4}, {"A", "C", 5}, {"C", "D", 3}}

type Heap []Step

func (h Heap) Len() int           { return len(h) }
func (h Heap) Less(i, j int) bool { return h[i].price < h[j].price }
func (h Heap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *Heap) Push(x any)        { *h = append(*h, x.(Step)) }
func (h *Heap) Pop() any {
	last := (*h)[len(*h)-1]
	*h = (*h)[:len(*h)-1]
	return last
}

// nextStates: what can be done, what it costs, and what it is called.
func nextStates(s State, tank int) []Step {
	out := []Step{}
	if s.litres < tank {
		out = append(out, Step{price[s.town], State{s.town, s.litres + 1}, "+"})
	}
	for _, r := range roads {
		for _, way := range [][]string{{r.a, r.b}, {r.b, r.a}} {
			if way[0] == s.town && r.needed <= s.litres {
				after := State{way[1], s.litres - r.needed}
				out = append(out, Step{0, after, " " + way[1]})
			}
		}
	}
	return out
}

// cheapest gives the price and the way. The tank is empty at first. A + is a litre.
func cheapest(start, goal string, tank int) (int, string, bool) {
	first := State{start, 0}
	best := map[State]int{first: 0}
	cameFrom := map[State]Step{}
	open := &Heap{{0, first, ""}}
	done := map[State]bool{}
	for open.Len() > 0 {
		now := heap.Pop(open).(Step)
		if done[now.to] {
			continue
		}
		done[now.to] = true
		if now.to.town == goal {
			names := []string{}
			for state := now.to; state != first; state = cameFrom[state].to {
				names = append(names, cameFrom[state].name)
			}
			slices.Reverse(names)
			return now.price, start + strings.Join(names, ""), true
		}
		for _, step := range nextStates(now.to, tank) {
			total := now.price + step.price
			if old, known := best[step.to]; !known || total < old {
				best[step.to] = total
				cameFrom[step.to] = Step{0, now.to, step.name}
				heap.Push(open, Step{total, step.to, ""})
			}
		}
	}
	return 0, "", false
}

func main() {
	for _, tank := range []int{7, 5, 4, 3} {
		answer := "no way"
		if euros, way, ok := cheapest("A", "D", tank); ok {
			answer = fmt.Sprintf("%d euros, %s", euros, way)
		}
		fmt.Printf("tank for %d litres: %s\n", tank, answer)
	}
}
```

</div>
</div>
{% endraw %}

```text
tank for 7 litres: 22 euros, A++ B+++++++ C D
tank for 5 litres: 28 euros, A++ B+++++ C++ D
tank for 4 litres: 31 euros, A++ B++++ C+++ D
tank for 3 litres: no way
```

With a tank for 7 litres, you buy just enough in A to get to B, and then everything else in B. With a smaller tank, you have to buy more in the expensive town C. And with 3 litres, you never get away from B, although all the roads are there.

Buying *one* litre at a time looks clumsy. But it keeps the rules simple. “Buy any amount” would be many steps, and all of them can be put together from small ones.

### The sliding puzzle

Five tiles and a hole in a box. You may push a tile next to the hole into it. The goal is `123 / 45_`. Which boxes can be solved, and how many pushes do they need?

What would somebody have to know to go on? They have to see the whole box. So **the state is the picture itself**, written as a text with six characters. There are 6 · 5 · 4 · 3 · 2 · 1 = 720 of them, and that is next to nothing.

One more trick. If you want to know the distance for *many* boxes, do not search from each of them. Search **from the goal**, once. A push can always be undone, so the way back is just as long. After that, you know the distance for all of them, and the way to the goal is easy: always go to a neighbour that is closer.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque

# the places next to each place:  0 1 2
#                                 3 4 5
NEXT_TO = [(1, 3), (0, 2, 4), (1, 5), (0, 4), (1, 3, 5), (2, 4)]


def next_boards(board: str):
    """Push one of the neighbours into the hole."""
    hole = board.index("_")
    for place in NEXT_TO[hole]:
        tiles = list(board)
        tiles[hole], tiles[place] = tiles[place], "_"
        yield "".join(tiles)


def distances(goal: str) -> dict[str, int]:
    """For every board that can be reached: the number of pushes to the goal."""
    pushes = {goal: 0}
    line = deque([goal])
    while line:
        board = line.popleft()
        for after in next_boards(board):
            if after not in pushes:
                pushes[after] = pushes[board] + 1
                line.append(after)
    return pushes


if __name__ == "__main__":
    pushes = distances("12345_")
    for board in ["1234_5", "4125_3", "54321_", "21345_"]:
        answer = pushes.get(board, "not possible")
        print(f"{board[:3]} / {board[3:]}: {answer}")
    print(f"{len(pushes)} boards can be solved, the worst ones in", max(pushes.values()))
    board, way = "4125_3", []
    while pushes[board]:
        board = next(b for b in next_boards(board) if pushes[b] < pushes[board])
        way.append(f"{board[:3]} / {board[3:]}")
    print(", ".join(way))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, VecDeque};

// the places next to each place:  0 1 2
//                                 3 4 5
const NEXT_TO: [&[usize]; 6] = [&[1, 3], &[0, 2, 4], &[1, 5], &[0, 4], &[1, 3, 5], &[2, 4]];

/// Push one of the neighbours into the hole.
fn next_boards(board: &str) -> Vec<String> {
    let hole = board.find('_').unwrap();
    let push = |&place: &usize| {
        let mut tiles = board.as_bytes().to_vec();
        tiles.swap(hole, place);
        String::from_utf8(tiles).unwrap()
    };
    NEXT_TO[hole].iter().map(push).collect()
}

/// For every board that can be reached: the number of pushes to the goal.
fn distances(goal: &str) -> HashMap<String, u32> {
    let mut pushes = HashMap::from([(goal.to_string(), 0)]);
    let mut line = VecDeque::from([goal.to_string()]);
    while let Some(board) = line.pop_front() {
        let so_far = pushes[&board];
        for after in next_boards(&board) {
            if !pushes.contains_key(&after) {
                pushes.insert(after.clone(), so_far + 1);
                line.push_back(after);
            }
        }
    }
    pushes
}

fn show(board: &str) -> String {
    format!("{} / {}", &board[..3], &board[3..])
}

fn main() {
    let pushes = distances("12345_");
    for board in ["1234_5", "4125_3", "54321_", "21345_"] {
        let answer = pushes
            .get(board)
            .map_or("not possible".to_string(), |n| n.to_string());
        println!("{}: {answer}", show(board));
    }
    let worst = pushes.values().max().unwrap();
    println!(
        "{} boards can be solved, the worst ones in {worst}",
        pushes.len()
    );
    let (mut board, mut way) = ("4125_3".to_string(), Vec::new());
    while pushes[&board] > 0 {
        let closer = |b: &String| pushes[b] < pushes[&board];
        board = next_boards(&board).into_iter().find(closer).unwrap();
        way.push(show(&board));
    }
    println!("{}", way.join(", "));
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

// the places next to each place. The board is 0 1 2 / 3 4 5
var nextTo = [][]int{
	{1, 3}, {0, 2, 4}, {1, 5}, {0, 4}, {1, 3, 5}, {2, 4},
}

// nextBoards pushes one of the neighbours into the hole.
func nextBoards(board string) []string {
	hole := strings.Index(board, "_")
	out := []string{}
	for _, place := range nextTo[hole] {
		tiles := []byte(board)
		tiles[hole], tiles[place] = tiles[place], tiles[hole]
		out = append(out, string(tiles))
	}
	return out
}

// distances: for every board that can be reached, the number of pushes to the goal.
func distances(goal string) map[string]int {
	pushes := map[string]int{goal: 0}
	line := []string{goal}
	for len(line) > 0 {
		board := line[0]
		line = line[1:]
		for _, after := range nextBoards(board) {
			if _, known := pushes[after]; !known {
				pushes[after] = pushes[board] + 1
				line = append(line, after)
			}
		}
	}
	return pushes
}

func show(board string) string { return board[:3] + " / " + board[3:] }

func main() {
	pushes := distances("12345_")
	for _, board := range []string{"1234_5", "4125_3", "54321_", "21345_"} {
		if count, possible := pushes[board]; possible {
			fmt.Printf("%s: %d\n", show(board), count)
		} else {
			fmt.Printf("%s: not possible\n", show(board))
		}
	}
	worst := 0
	for _, count := range pushes {
		worst = max(worst, count)
	}
	fmt.Printf("%d boards can be solved, the worst ones in %d\n", len(pushes), worst)
	board, way := "4125_3", []string{}
	for pushes[board] > 0 {
		for _, after := range nextBoards(board) {
			if pushes[after] < pushes[board] {
				board = after
				break
			}
		}
		way = append(way, show(board))
	}
	fmt.Println(strings.Join(way, ", "))
}
```

</div>
</div>

```text
123 / 4_5: 1
412 / 5_3: 5
543 / 21_: 14
213 / 45_: not possible
360 boards can be solved, the worst ones in 21
412 / _53, _12 / 453, 1_2 / 453, 12_ / 453, 123 / 45_
```

Exactly half of all boxes can be solved. For `213 / 45_`, only two tiles are in the wrong place, and still there is no way. The search does not *believe* that. It has seen everything that can be reached, and this box is not among it.

The large version with 15 tiles has some 10 million million solvable boxes. There, the plain search is too slow, and one uses a guess about how far away the goal still is. That is called [A\*](/ai/search/a-star/).

## How to recognise it

| You read | What it means |
| --- | --- |
| “the fewest moves”, and there is no map | The positions are the nodes. |
| “with at most one …”, “as long as there is … left” | What is left belongs into the state. |
| “once you have found the key”, “after that, you may …” | Another floor. |
| “every third minute”, “on even days” | The time belongs into the state, but only the remainder. |
| “two robots move at the same time” | One state holds both places. |
| “is it possible at all?” | Search until nothing new turns up. Then “no” is certain. |

**Change one sentence.** “What is the shortest way from A to D?” The state is the place. “You may use *one* toll road.” Now it is the place, and whether you have used it. “You may use as many as you like, but each of them costs 3 euros.” Back to the place alone: the money is the cost of a step, and it changes nothing about what is possible.

**The question that decides.** Can two people stand on the same node, and one of them can do something that the other one cannot?

**You have met this before.** [Two jugs](/algorithms/graph/traversals-bfs-dfs/) were a graph: a state was how much water is in each of them. And [Finding the Subproblem](/algorithms/dynamic-programming/finding-the-state/) asks the same question for dynamic programming: what has to be on the note, so that somebody else could go on?

## Check yourself

<details class="check">
<summary>Why does the ordinary search find no way in the corridor, although it always finds the shortest one?</summary>
<p>It always finds the shortest way <em>in the graph that it is given</em>. In that graph, a field is a single node, and it is visited only once. The way with the key needs two of the fields twice.</p>
</details>

<details class="check">
<summary>Doors use up their key: each key opens one door only, and then it is gone. What is the state now?</summary>
<p>The field, the keys that you have, and which doors are open already. If the keys are all alike, their <em>number</em> is enough instead of a set. But the open doors have to be in it, since they make a difference for the way back.</p>
</details>

<details class="check">
<summary>A traffic light on the way is green for two minutes and red for one, again and again. Does the time belong into the state?</summary>
<p>Yes, but not the whole time. Whether it is minute 4 or minute 304 makes no difference. The remainder by 3 is enough, so each place has three states. With the whole time in it, no state would ever come back.</p>
</details>

<details class="check">
<summary>You want to know the <em>shortest</em> way. Why is the number of steps so far not in the state?</summary>
<p>Because it does not change what you can do from here. The search keeps it beside the state. If it were in the state, the same place after 5 steps and after 7 steps would be two nodes, and the search would run in circles without noticing.</p>
</details>

<details class="check">
<summary>A map has 40 keys. The number of states is hopeless. Name one reason why the search may work anyway.</summary>
<p>It only visits what can be reached. If the keys can only be found in a certain order, because each one lies behind the door of the one before, then there are not 2⁴⁰ sets, but 41.</p>
</details>

## Practice

The expected results are in brackets. Begin each time with one sentence: “A state is …”

1. **The lock.** A lock has three wheels with the digits 0 to 9, and it shows 000. One turn moves one wheel by one, and after 9 comes 0. Some numbers must never appear, or it gets stuck. How many turns do you need at least? (To 012: 3. If 001, 010 and 002 are forbidden: 5. If all six neighbours of 012 are forbidden: not possible)
2. **The drawbridge.** Walk from the first field to the last one. Each step takes one minute, and you may also wait. A field with `~` is a bridge. It can be used when the minute divided by 4 leaves 0 or 1. In the other two, nobody may stand on it. You start in minute 0. (`..~...`: 7 minutes, `.~.~.`: 5, `......`: 5)
3. **An even number.** What is the shortest way from one place to another one with an *even* number of steps? You may use places and lines more than once. (With the lines A–B, B–C, C–D and A–D: from A to C 2, from A to B not possible. With A–C as well, from A to B: 2)
4. **A round trip.** Is there a circle in a network whose lines can be used in both directions? Going back over the line that you have just used does not count. (A–B, B–C, B–D: no. A–B, B–C, C–D, D–B: yes)
5. **Two robots.** Two robots hear the same commands: left, right, up, down. If there is a wall or the edge, a robot stays where it is, and the other one still moves. How many commands do you need at least, so that both stand on `*`? (For `1..`, `.#.`, `2.*`: 4. For `1.2`, `...`, `..*`: 4)
6. **The torch.** Four people want to cross a bridge at night. They need 1, 2, 5 and 10 minutes. At most two can go at the same time, at the speed of the slower one, and they need the only torch. You may know this one from [The Whole Path](/algorithms/greedy/the-whole-path/), where you needed an idea. Now let the search do it. (17 minutes)

<details class="check">
<summary>Hints</summary>
<ol>
<li>The state is what the lock shows. There are 1,000 of them, and each has six neighbours.</li>
<li>The place, and the minute. But of the minute, only what is important.</li>
<li>What would somebody have to know about the number of steps so far? Not the number itself.</li>
<li>Write on each place from where you have come. When do you meet a place that is known already, although you did not come from it?</li>
<li>One state holds both places. How many states is that at most?</li>
<li>Who is still on this side, and where is the torch? The steps cost different amounts.</li>
</ol>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
import heapq
from collections import deque


def steps(start, is_goal, next_states) -> int | None:
    """Breadth first. It does not know what a state is."""
    seen, wave, count = {start}, [start], 0
    while wave:
        if any(is_goal(state) for state in wave):
            return count
        after = {n for state in wave for n in next_states(state)} - seen
        seen |= after
        wave, count = list(after), count + 1
    return None


# 1. The lock
def lock(goal: str, stuck: set[str]) -> int | None:
    def turn(state: str):
        for i, digit in enumerate(state):
            for by in (1, 9):  # nine forwards is one backwards
                after = state[:i] + str((int(digit) + by) % 10) + state[i + 1 :]
                if after not in stuck:
                    yield after

    return steps("000", lambda state: state == goal, turn)


# 2. The drawbridge
def bridge(road: str) -> int | None:
    def one_minute(state: tuple[int, int]):
        place, time = state
        after = (time + 1) % 4
        for there in (place - 1, place, place + 1):
            if 0 <= there < len(road):
                if road[there] != "~" or after < 2:  # open in minutes 0 and 1
                    yield there, after

    return steps((0, 0), lambda s: s[0] == len(road) - 1, one_minute)


# 3. An even number of steps
def even(edges: str, start: str, goal: str) -> int | None:
    def walk(state: tuple[str, int]):
        place, odd = state
        for a, b in edges.split():
            if place in (a, b):
                yield (b if place == a else a), 1 - odd

    return steps((start, 0), lambda s: s == (goal, 0), walk)


# 4. A round trip: a state is a place, and where I came from
def round_trip(edges: str) -> bool:
    next_to: dict[str, list[str]] = {}
    for a, b in edges.split():
        next_to.setdefault(a, []).append(b)
        next_to.setdefault(b, []).append(a)
    seen: set[str] = set()
    for first in next_to:
        if first in seen:
            continue
        seen.add(first)
        line = deque([(first, "")])
        while line:
            place, before = line.popleft()
            for there in next_to[place]:
                if there == before:
                    continue  # only the way back
                if there in seen:
                    return True
                seen.add(there)
                line.append((there, place))
    return False


# 5. Two robots
def robots(rows: list[str]) -> int | None:
    def go(place: tuple[int, int], down: int, right: int) -> tuple[int, int]:
        r, c = place[0] + down, place[1] + right
        inside = 0 <= r < len(rows) and 0 <= c < len(rows[0])
        return (r, c) if inside and rows[r][c] != "#" else place

    def command(state):
        for down, right in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            yield go(state[0], down, right), go(state[1], down, right)

    def find(letter: str) -> tuple[int, int]:
        return next((r, row.index(letter)) for r, row in enumerate(rows) if letter in row)

    exit_ = find("*")
    return steps((find("1"), find("2")), lambda s: s == (exit_, exit_), command)


# 6. The torch
def torch(minutes: tuple[int, ...]) -> int:
    everybody = range(len(minutes))
    heap = [(0, frozenset(everybody), True)]  # time, who is here, the torch, too?
    best = {}
    while heap:
        time, here, lit = heapq.heappop(heap)
        if best.get((here, lit), time + 1) <= time:
            continue
        best[here, lit] = time
        if not here:
            return time
        side = [i for i in everybody if (i in here) == lit]
        for a in side:
            for b in side:  # a and b may be the same person
                needed = max(minutes[a], minutes[b])
                heapq.heappush(heap, (time + needed, here ^ {a, b}, not lit))
    raise AssertionError("there is always a way")


if __name__ == "__main__":
    print(1, lock("012", set()), lock("012", {"001", "010", "002"}), end=" ")
    print(lock("012", {"002", "011", "022", "112", "912", "013"}))
    print(2, bridge("..~..."), bridge(".~.~."), bridge("......"))
    print(3, even("AB BC CD AD", "A", "C"), even("AB BC CD AD", "A", "B"), end=" ")
    print(even("AB BC CD AD AC", "A", "B"))
    print(4, round_trip("AB BC BD"), round_trip("AB BC CD DB"))
    print(5, robots(["1..", ".#.", "2.*"]), robots(["1.2", "...", "..*"]))
    print(6, torch((1, 2, 5, 10)))
```

The function `steps` serves four of the six exercises. It has no idea what a state is. If there is no way for “an even number” between two neighbours, the places can be divided into two groups, so that every line leads from one group to the other. Then each step changes the group. That is the same as colouring a map with [two colours](/data-structures/graphs/).

</details>
