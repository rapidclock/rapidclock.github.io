---
title: Bellman-Ford and Floyd-Warshall
description: Shortest ways when some steps give something back. Improve everything with every edge until nothing gets better, and find out when there is no best way at all.
level: Intermediate
time: 40 min
prereqs:
  - /algorithms/graph/dijkstra/
  - /algorithms/dynamic-programming/from-zero/
next:
  - /algorithms/graph/minimum-spanning-tree/
---

## The problem

An electric car drives through the mountains. Each road costs energy. But if it goes downhill far enough, the car charges its battery, and the road costs **less than nothing**:

```text
    A → C   7      C → B  −4      B → D   5      D → E  −2
    A → B   6      C → D   9      B → E   4
```

How much energy does the car need at least from A to E?

Directly over B, it is 6 + 4 = 10. But there is something strange here. From A to B, there is a direct road for 6, and the detour over C costs only 7 − 4 = **3**.

[Dijkstra](/algorithms/graph/dijkstra/) relies on the fact that a way never gets cheaper when it goes on. B would be taken out first, with 6, and would be finished. And that would be wrong.

## Building the idea

### Step 1: Improve one place with one road

Write a number next to each place: the least energy with which we can get there, *as far as we know*. A gets 0, all others get ∞.

Now take some road, for example C → B with −4. If I can get to C with 7, I can get to B with 3. Is that better than what is written at B? Then write 3 there.

That is the only operation in the entire algorithm. It never does any harm: every number belongs to a way that really exists.

### Step 2: Do it with all roads, and then again

Go through the list of all roads, in any order, and try to improve something with each one. Then do the whole thing again. And again, until nothing has got better in an entire round.

This is **Bellman-Ford**. There is no heap, and no clever order. It is almost disappointingly simple.

### Step 3: Why it is finished after a few rounds

The best way to E is A → C → B → D → E, with four roads.

- In round 1, A → C is looked at, at some point. After that, C is right.
- In round 2, C → B is looked at. C was right already, so now B is right.
- In round 3, D becomes right, and in round 4, E.

So after round *k*, all places are right whose best way has at most *k* roads. And how many roads can a best way have? It never visits a place twice, since a detour in a circle only costs energy. With five places, there are four roads at most. **So `n − 1` rounds are always enough.** One more is needed to notice that nothing changes any more.

With a bit of luck, it is much quicker. If the list has the roads in the order in which you drive along them, everything is right after the first round.

### Step 4: When it never ends

Suppose there is also a road from E to C, for 0. Then C → B → D → E → C costs −4 + 5 − 2 + 0 = **−1**. Each time you drive round in this circle, the battery is a bit fuller. After a thousand rounds, you have gained a thousand.

What is the best way to E now? There is none. For every way, there is a better one.

In reality, that is not possible, of course. If it comes up in your data, either there is an error in them, or you have found something remarkable, as in the example with the money below.

And you notice it for free: if something still gets better **in round `n`**, there is such a circle.

### Step 5: From everywhere to everywhere

What if you need the distance between *all* pairs? There is a surprisingly short method for this, by **Floyd and Warshall**. Start with a table that contains only the direct roads. Then allow, one after the other, each place as a stop on the way:

> Is it better to drive from a to b **over this place**?

What does the table hold in between? After A, B and C have been allowed, it knows the best ways that stop **nowhere except at A, B or C**. Then comes D. A best way with D among its stops goes to D, and from D on, and both parts only stop at A, B or C. So both are in the table already. That is why one turn for each place is enough. When all of them have been allowed, the table is finished. It is three loops, and one line in the middle. It is worth it for a few hundred places.

### Step 6: Rules are roads, too

Here is something surprising. You are planning a day, and there are rules:

- B is **at most 5** minutes after A.
- B is not before A.
- C is **at least 3** minutes after B.

When Bellman-Ford is finished, no road can improve anything any more. For a road from A to B with the cost 5, that means: *the number at B is at most the number at A plus 5*. Read this aloud as a time, and it is the first rule! So **"b at most x after a" is a road from a to b with the cost x.**

The other two have to be turned round first. "C is at least 3 after B" is the same as "B is at most −3 after C": a road from C to B with −3. And "B is not before A" becomes "A is at most 0 after B": a road from B to A with 0.

Now begin **everywhere** with 0, since no place is the start here, and go round after round. C → B makes −3 out of the 0 at B. B → A makes −3 out of the 0 at A. After that, nothing changes any more: A −3, B −3, C 0. Only the differences matter, so add 3 to all of them: **A at 0, B at 0, C at 3.** All three rules are kept.

And a circle below 0? Then the rules contradict each other. "B at most 5 after A" and "B at least 6 after A" are A → B with 5 and B → A with −6. Together, that makes −1.

## What people get wrong

- **"Negative roads are the problem."** They are not. Only **circles** that are negative in total are a problem. A single road in both directions with −2 is such a circle already.
- **"I add the same number to each road, so that nothing is negative, and take Dijkstra."** Ways with many roads get more added than ways with few. The result is wrong.
- **"`n − 1` rounds, always."** You may stop as soon as nothing changes. That is usually much earlier.
- **"∞ + 5 is less than ∞."** With whole numbers, it can happen: the largest possible number plus 5 overflows and becomes negative. In Rust and Go, you have to take care of that.
- **"In Floyd-Warshall, the order of the loops does not matter."** It does. The stop has to be the **outermost** loop. See Break 3.

## Try it yourself

{% include viz.html type="bellman-ford" %}

1. Run it. The roads are in a bad order. How many places get their final number in each round?
2. Set **Order of the roads** to **From the start on**. How many rounds are there now, and why is one of them unnecessary?
3. Set **Extra road from E to C** to **For 0**. Follow the numbers at B. By how much do they get better from round to round?

## Operations and their cost

`n` places, `m` roads.

| | Time | Memory |
| --- | --- | --- |
| Bellman-Ford | `O(n · m)`, often much less | `O(n)` |
| Is there a circle below 0? | one more round | |
| Only ways with at most `k` roads | `O(k · m)` | `O(n)` |
| Floyd-Warshall, all pairs | `O(n³)` | `O(n²)` |
| For comparison: Dijkstra | `O((n + m) log n)` | `O(n + m)` |

With 1,000 places and 5,000 roads, it is 5 million steps in the worst case. That is fine. With a million places, it is not. Then you need Dijkstra, and so costs that are not negative.

## Build it by hand

### Build 1: Round after round

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import inf

Road = tuple[str, str, int]  # from, to, and how much energy it takes. Below 0, the battery is charged


def least_energy(roads: list[Road], start: str) -> tuple[dict[str, float], dict[str, str], int]:
    """Improves every place with every road, until nothing gets better."""
    places = {place for a, b, _ in roads for place in (a, b)}
    energy = dict.fromkeys(places, inf) | {start: 0}
    came_from: dict[str, str] = {}
    rounds = 0
    better = True
    while better and rounds < len(places):  # more are never needed, unless there is a bad circle
        better = False
        rounds += 1
        for a, b, cost in roads:
            if energy[a] + cost < energy[b]:
                energy[b] = energy[a] + cost
                came_from[b] = a
                better = True
    return energy, came_from, rounds
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Road = (char, char, i32); // from, to, and how much energy. Below 0, the battery is charged

/// Improves every place with every road, until nothing gets better.
fn least_energy(roads: &[Road], start: char) -> (BTreeMap<char, i32>, BTreeMap<char, char>, usize) {
    let places: BTreeSet<char> = roads.iter().flat_map(|&(a, b, _)| [a, b]).collect();
    let (mut energy, mut came_from) = (BTreeMap::from([(start, 0)]), BTreeMap::new());
    let (mut rounds, mut better) = (0, true);
    while better && rounds < places.len() {
        // more rounds are never needed, unless there is a bad circle
        better = false;
        rounds += 1;
        for &(a, b, cost) in roads {
            let Some(&so_far) = energy.get(&a) else {
                continue;
            };
            if energy.get(&b).is_none_or(|&known| so_far + cost < known) {
                energy.insert(b, so_far + cost);
                came_from.insert(b, a);
                better = true;
            }
        }
    }
    (energy, came_from, rounds)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Road takes some energy. Below 0, the battery is charged.
type Road struct {
	from, to string
	cost     int
}

func placesOf(roads []Road) []string {
	places := map[string]bool{}
	for _, r := range roads {
		places[r.from], places[r.to] = true, true
	}
	return slices.Sorted(maps.Keys(places))
}

// leastEnergy improves every place with every road, until nothing gets better.
func leastEnergy(roads []Road, start string) (energy map[string]int, cameFrom map[string]string, rounds int) {
	energy, cameFrom = map[string]int{start: 0}, map[string]string{}
	most := len(placesOf(roads))
	for better := true; better && rounds < most; rounds++ { // more are never needed
		better = false // unless there is a bad circle
		for _, r := range roads {
			soFar, reached := energy[r.from]
			known, seen := energy[r.to]
			if reached && (!seen || soFar+r.cost < known) {
				energy[r.to], cameFrom[r.to] = soFar+r.cost, r.from
				better = true
			}
		}
	}
	return energy, cameFrom, rounds
}
```

</div>
</div>

`came_from` works as it did with Dijkstra.

### Build 2: Find the circle

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def endless_gain(roads: list[Road], start: str) -> list[str] | None:
    """Is there a circle that costs less than nothing? Then there is no cheapest way."""
    energy, came_from, _ = least_energy(roads, start)
    for a, b, cost in roads:
        if energy[a] + cost < energy[b]:  # still better, although we should be finished
            came_from[b] = a  # so that we go back along this road first
            here = b
            for _ in came_from:  # go back far enough to be on the circle for certain
                here = came_from[here]
            circle = [here, came_from[here]]
            while circle[-1] != here:
                circle.append(came_from[circle[-1]])
            return circle[::-1]
    return None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Is there a circle that costs less than nothing? Then there is no cheapest way.
fn endless_gain(roads: &[Road], start: char) -> Option<Vec<char>> {
    let (energy, mut came_from, _) = least_energy(roads, start);
    let still_better = |&&(a, b, cost): &&Road| {
        energy
            .get(&a)
            .is_some_and(|so_far| so_far + cost < energy[&b])
    };
    let &(before, mut here, _) = roads.iter().find(still_better)?; // although we should be finished
    came_from.insert(here, before); // so that we go back along this road first
    for _ in &came_from {
        here = came_from[&here]; // go back far enough to be on the circle for certain
    }
    let mut circle = vec![here, came_from[&here]];
    while circle[circle.len() - 1] != here {
        circle.push(came_from[&circle[circle.len() - 1]]);
    }
    circle.reverse();
    Some(circle)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// endlessGain: is there a circle that costs less than nothing? Then there is no cheapest way.
func endlessGain(roads []Road, start string) []string {
	energy, cameFrom, _ := leastEnergy(roads, start)
	for _, r := range roads {
		soFar, reached := energy[r.from]
		if !reached || soFar+r.cost >= energy[r.to] {
			continue
		}
		here := r.to            // still better, although we should be finished
		cameFrom[here] = r.from // so that we go back along this road first
		for range cameFrom {
			here = cameFrom[here] // go back far enough to be on the circle for certain
		}
		circle := []string{here}
		for at := cameFrom[here]; at != here; at = cameFrom[at] {
			circle = append(circle, at)
		}
		circle = append(circle, here)
		slices.Reverse(circle)
		return circle
	}
	return nil
}
```

</div>
</div>

If a road can still improve something, there is a circle. But the place at its end is perhaps not *on* the circle, but only somewhere behind it. So go back `n` steps. There are only `n` places. So on the way, you must have come to one of them for the second time, and from then on, you have been going round. After `n` steps, you are on the circle for certain. Then go round it once.

### Build 3: All pairs

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def all_pairs(roads: list[Road]) -> dict[tuple[str, str], float]:
    """The least energy from everywhere to everywhere (Floyd and Warshall)."""
    places = sorted({place for a, b, _ in roads for place in (a, b)})
    energy = {(a, b): 0 if a == b else inf for a in places for b in places}
    for a, b, cost in roads:
        energy[a, b] = min(energy[a, b], cost)
    for via in places:  # is it better to go through this place?
        for a in places:
            for b in places:
                energy[a, b] = min(energy[a, b], energy[a, via] + energy[via, b])
    return energy
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The least energy from everywhere to everywhere (Floyd and Warshall).
fn all_pairs(roads: &[Road]) -> BTreeMap<(char, char), i32> {
    let places: BTreeSet<char> = roads.iter().flat_map(|&(a, b, _)| [a, b]).collect();
    let mut energy: BTreeMap<(char, char), i32> = places.iter().map(|&a| ((a, a), 0)).collect();
    for &(a, b, cost) in roads {
        let known = energy.entry((a, b)).or_insert(cost);
        *known = cost.min(*known);
    }
    for &via in &places {
        // is it better to go through this place?
        for &a in &places {
            for &b in &places {
                if let (Some(x), Some(y)) = (energy.get(&(a, via)), energy.get(&(via, b))) {
                    let through = x + y;
                    let known = energy.entry((a, b)).or_insert(through);
                    *known = through.min(*known);
                }
            }
        }
    }
    energy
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
type Pair struct{ from, to string }

// allPairs: the least energy from everywhere to everywhere (Floyd and Warshall).
func allPairs(roads []Road) map[Pair]int {
	places, energy := placesOf(roads), map[Pair]int{}
	improve := func(pair Pair, cost int) {
		if known, seen := energy[pair]; !seen || cost < known {
			energy[pair] = cost
		}
	}
	for _, place := range places {
		energy[Pair{place, place}] = 0
	}
	for _, r := range roads {
		improve(Pair{r.from, r.to}, r.cost)
	}
	for _, via := range places { // is it better to go through this place?
		for _, a := range places {
			for _, b := range places {
				x, first := energy[Pair{a, via}]
				y, second := energy[Pair{via, b}]
				if first && second {
					improve(Pair{a, b}, x+y)
				}
			}
		}
	}
	return energy
}
```

</div>
</div>

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
roads = [("D", "E", -2), ("B", "E", 4), ("B", "D", 5), ("C", "B", -4), ("C", "D", 9), ("A", "C", 7), ("A", "B", 6)]
energy, came_from, rounds = least_energy(roads, "A")
print("from A:", *(f"{place}{energy[place]}" for place in sorted(energy)), f"after {rounds} rounds")
way = ["E"]
while way[-1] != "A":
    way.append(came_from[way[-1]])
print("the way to E:", *way[::-1])
print("sorted from the start:", least_energy(roads[::-1], "A")[2], "rounds")
pairs = all_pairs(roads)
assert all(pairs["A", place] == energy[place] for place in energy)
print("C to E:", pairs["C", "E"])
assert endless_gain(roads, "A") is None
print("with a road from E to C for 0:", *endless_gain([*roads, ("E", "C", 0)], "A"))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut roads = vec![
    ('D', 'E', -2),
    ('B', 'E', 4),
    ('B', 'D', 5),
    ('C', 'B', -4),
    ('C', 'D', 9),
    ('A', 'C', 7),
    ('A', 'B', 6),
];
let (energy, came_from, rounds) = least_energy(&roads, 'A');
let all: Vec<String> = energy
    .iter()
    .map(|(place, cost)| format!("{place}{cost}"))
    .collect();
println!("from A: {} after {rounds} rounds", all.join(" "));
let mut way: Vec<char> =
    std::iter::successors(Some('E'), |here| came_from.get(here).copied()).collect();
way.reverse();
println!("the way to E: {}", show(&way));
let pairs = all_pairs(&roads);
assert!(energy
    .iter()
    .all(|(&place, cost)| pairs[&('A', place)] == *cost));
assert!(endless_gain(&roads, 'A').is_none());
roads.reverse();
println!(
    "sorted from the start: {} rounds",
    least_energy(&roads, 'A').2
);
println!("C to E: {}", pairs[&('C', 'E')]);
roads.reverse();
roads.push(('E', 'C', 0));
println!(
    "with a road from E to C for 0: {}",
    show(&endless_gain(&roads, 'A').unwrap())
);
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
roads := []Road{{"D", "E", -2}, {"B", "E", 4}, {"B", "D", 5}, {"C", "B", -4}, {"C", "D", 9}, {"A", "C", 7}, {"A", "B", 6}}
energy, cameFrom, rounds := leastEnergy(roads, "A")
pairs := allPairs(roads)
fmt.Print("from A:")
for _, place := range placesOf(roads) {
	fmt.Print(" ", place, energy[place])
	if pairs[Pair{"A", place}] != energy[place] {
		panic("wrong")
	}
}
fmt.Println(" after", rounds, "rounds")
way := []string{"E"}
for here := cameFrom["E"]; here != ""; here = cameFrom[here] {
	way = append(way, here)
}
slices.Reverse(way)
fmt.Println("the way to E:", strings.Join(way, " "))
turned := slices.Clone(roads)
slices.Reverse(turned)
_, _, rounds = leastEnergy(turned, "A")
fmt.Println("sorted from the start:", rounds, "rounds")
fmt.Println("C to E:", pairs[Pair{"C", "E"}])
if endlessGain(roads, "A") != nil {
	panic("wrong")
}
circle := endlessGain(append(roads, Road{"E", "C", 0}), "A")
fmt.Println("with a road from E to C for 0:", strings.Join(circle, " "))
```

</div>
</div>
{% endraw %}

```text
from A: A0 B3 C7 D8 E6 after 5 rounds
the way to E: A C B D E
sorted from the start: 2 rounds
C to E: -1
with a road from E to C for 0: D E C B D
```

**Break it on purpose.**

**Break 1: only one round.**

```text
from A: A0 B6 C7 Dinf Einf after 1 rounds
```

B and C have a number, but only from the direct roads. The roads that begin at B and C came earlier in the list, when nobody knew yet how to get there.

**Break 2: count the flights wrongly.** This one belongs to the first problem below, so come back to it later. There, each round works with a copy of the last one. Without the copy, this happens:

```text
at most 1: 190 euros, oslo berlin vienna rome
at most 2: 190 euros, oslo berlin vienna rome
at most 3: 190 euros, oslo berlin vienna rome
```

"At most 1 flight", and then a way with three. The first flight writes down its result, and the next one in the list uses it immediately, in the same round. If you only want the cheapest way, that is a welcome shortcut. If you count the rounds, it is a mistake.

**Break 3: Floyd-Warshall with the loops in the wrong order.**

```text
D to B: inf
```

Here there is one more road, from E to C for 5. Then you get from D to B over E and C, for −2 + 5 − 4 = −1. But the program says that there is no way.

It fills in the table field by field, and each field only gets one chance. When it is the turn of *D to B*, nobody knows yet that D can get to C. With the stop on the outside, each field gets a chance for every stop.

With the seven roads from above, the wrong version gives the right table, by luck. That is why this mistake is so common.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import inf

Road = tuple[str, str, int]  # from, to, and how much energy it takes. Below 0, the battery is charged


def least_energy(roads: list[Road], start: str) -> tuple[dict[str, float], dict[str, str], int]:
    """Improves every place with every road, until nothing gets better."""
    places = {place for a, b, _ in roads for place in (a, b)}
    energy = dict.fromkeys(places, inf) | {start: 0}
    came_from: dict[str, str] = {}
    rounds = 0
    better = True
    while better and rounds < len(places):  # more are never needed, unless there is a bad circle
        better = False
        rounds += 1
        for a, b, cost in roads:
            if energy[a] + cost < energy[b]:
                energy[b] = energy[a] + cost
                came_from[b] = a
                better = True
    return energy, came_from, rounds


def endless_gain(roads: list[Road], start: str) -> list[str] | None:
    """Is there a circle that costs less than nothing? Then there is no cheapest way."""
    energy, came_from, _ = least_energy(roads, start)
    for a, b, cost in roads:
        if energy[a] + cost < energy[b]:  # still better, although we should be finished
            came_from[b] = a  # so that we go back along this road first
            here = b
            for _ in came_from:  # go back far enough to be on the circle for certain
                here = came_from[here]
            circle = [here, came_from[here]]
            while circle[-1] != here:
                circle.append(came_from[circle[-1]])
            return circle[::-1]
    return None


def all_pairs(roads: list[Road]) -> dict[tuple[str, str], float]:
    """The least energy from everywhere to everywhere (Floyd and Warshall)."""
    places = sorted({place for a, b, _ in roads for place in (a, b)})
    energy = {(a, b): 0 if a == b else inf for a in places for b in places}
    for a, b, cost in roads:
        energy[a, b] = min(energy[a, b], cost)
    for via in places:  # is it better to go through this place?
        for a in places:
            for b in places:
                energy[a, b] = min(energy[a, b], energy[a, via] + energy[via, b])
    return energy


if __name__ == "__main__":
    roads = [("D", "E", -2), ("B", "E", 4), ("B", "D", 5), ("C", "B", -4), ("C", "D", 9), ("A", "C", 7), ("A", "B", 6)]
    energy, came_from, rounds = least_energy(roads, "A")
    print("from A:", *(f"{place}{energy[place]}" for place in sorted(energy)), f"after {rounds} rounds")
    way = ["E"]
    while way[-1] != "A":
        way.append(came_from[way[-1]])
    print("the way to E:", *way[::-1])
    print("sorted from the start:", least_energy(roads[::-1], "A")[2], "rounds")
    pairs = all_pairs(roads)
    assert all(pairs["A", place] == energy[place] for place in energy)
    print("C to E:", pairs["C", "E"])
    assert endless_gain(roads, "A") is None
    print("with a road from E to C for 0:", *endless_gain([*roads, ("E", "C", 0)], "A"))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, BTreeSet};

type Road = (char, char, i32); // from, to, and how much energy. Below 0, the battery is charged

/// Improves every place with every road, until nothing gets better.
fn least_energy(roads: &[Road], start: char) -> (BTreeMap<char, i32>, BTreeMap<char, char>, usize) {
    let places: BTreeSet<char> = roads.iter().flat_map(|&(a, b, _)| [a, b]).collect();
    let (mut energy, mut came_from) = (BTreeMap::from([(start, 0)]), BTreeMap::new());
    let (mut rounds, mut better) = (0, true);
    while better && rounds < places.len() {
        // more rounds are never needed, unless there is a bad circle
        better = false;
        rounds += 1;
        for &(a, b, cost) in roads {
            let Some(&so_far) = energy.get(&a) else {
                continue;
            };
            if energy.get(&b).is_none_or(|&known| so_far + cost < known) {
                energy.insert(b, so_far + cost);
                came_from.insert(b, a);
                better = true;
            }
        }
    }
    (energy, came_from, rounds)
}

/// Is there a circle that costs less than nothing? Then there is no cheapest way.
fn endless_gain(roads: &[Road], start: char) -> Option<Vec<char>> {
    let (energy, mut came_from, _) = least_energy(roads, start);
    let still_better = |&&(a, b, cost): &&Road| {
        energy
            .get(&a)
            .is_some_and(|so_far| so_far + cost < energy[&b])
    };
    let &(before, mut here, _) = roads.iter().find(still_better)?; // although we should be finished
    came_from.insert(here, before); // so that we go back along this road first
    for _ in &came_from {
        here = came_from[&here]; // go back far enough to be on the circle for certain
    }
    let mut circle = vec![here, came_from[&here]];
    while circle[circle.len() - 1] != here {
        circle.push(came_from[&circle[circle.len() - 1]]);
    }
    circle.reverse();
    Some(circle)
}

/// The least energy from everywhere to everywhere (Floyd and Warshall).
fn all_pairs(roads: &[Road]) -> BTreeMap<(char, char), i32> {
    let places: BTreeSet<char> = roads.iter().flat_map(|&(a, b, _)| [a, b]).collect();
    let mut energy: BTreeMap<(char, char), i32> = places.iter().map(|&a| ((a, a), 0)).collect();
    for &(a, b, cost) in roads {
        let known = energy.entry((a, b)).or_insert(cost);
        *known = cost.min(*known);
    }
    for &via in &places {
        // is it better to go through this place?
        for &a in &places {
            for &b in &places {
                if let (Some(x), Some(y)) = (energy.get(&(a, via)), energy.get(&(via, b))) {
                    let through = x + y;
                    let known = energy.entry((a, b)).or_insert(through);
                    *known = through.min(*known);
                }
            }
        }
    }
    energy
}

fn show(places: &[char]) -> String {
    places
        .iter()
        .map(char::to_string)
        .collect::<Vec<_>>()
        .join(" ")
}

fn main() {
    let mut roads = vec![
        ('D', 'E', -2),
        ('B', 'E', 4),
        ('B', 'D', 5),
        ('C', 'B', -4),
        ('C', 'D', 9),
        ('A', 'C', 7),
        ('A', 'B', 6),
    ];
    let (energy, came_from, rounds) = least_energy(&roads, 'A');
    let all: Vec<String> = energy
        .iter()
        .map(|(place, cost)| format!("{place}{cost}"))
        .collect();
    println!("from A: {} after {rounds} rounds", all.join(" "));
    let mut way: Vec<char> =
        std::iter::successors(Some('E'), |here| came_from.get(here).copied()).collect();
    way.reverse();
    println!("the way to E: {}", show(&way));
    let pairs = all_pairs(&roads);
    assert!(energy
        .iter()
        .all(|(&place, cost)| pairs[&('A', place)] == *cost));
    assert!(endless_gain(&roads, 'A').is_none());
    roads.reverse();
    println!(
        "sorted from the start: {} rounds",
        least_energy(&roads, 'A').2
    );
    println!("C to E: {}", pairs[&('C', 'E')]);
    roads.reverse();
    roads.push(('E', 'C', 0));
    println!(
        "with a road from E to C for 0: {}",
        show(&endless_gain(&roads, 'A').unwrap())
    );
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

// Road takes some energy. Below 0, the battery is charged.
type Road struct {
	from, to string
	cost     int
}

func placesOf(roads []Road) []string {
	places := map[string]bool{}
	for _, r := range roads {
		places[r.from], places[r.to] = true, true
	}
	return slices.Sorted(maps.Keys(places))
}

// leastEnergy improves every place with every road, until nothing gets better.
func leastEnergy(roads []Road, start string) (energy map[string]int, cameFrom map[string]string, rounds int) {
	energy, cameFrom = map[string]int{start: 0}, map[string]string{}
	most := len(placesOf(roads))
	for better := true; better && rounds < most; rounds++ { // more are never needed
		better = false // unless there is a bad circle
		for _, r := range roads {
			soFar, reached := energy[r.from]
			known, seen := energy[r.to]
			if reached && (!seen || soFar+r.cost < known) {
				energy[r.to], cameFrom[r.to] = soFar+r.cost, r.from
				better = true
			}
		}
	}
	return energy, cameFrom, rounds
}

// endlessGain: is there a circle that costs less than nothing? Then there is no cheapest way.
func endlessGain(roads []Road, start string) []string {
	energy, cameFrom, _ := leastEnergy(roads, start)
	for _, r := range roads {
		soFar, reached := energy[r.from]
		if !reached || soFar+r.cost >= energy[r.to] {
			continue
		}
		here := r.to            // still better, although we should be finished
		cameFrom[here] = r.from // so that we go back along this road first
		for range cameFrom {
			here = cameFrom[here] // go back far enough to be on the circle for certain
		}
		circle := []string{here}
		for at := cameFrom[here]; at != here; at = cameFrom[at] {
			circle = append(circle, at)
		}
		circle = append(circle, here)
		slices.Reverse(circle)
		return circle
	}
	return nil
}

type Pair struct{ from, to string }

// allPairs: the least energy from everywhere to everywhere (Floyd and Warshall).
func allPairs(roads []Road) map[Pair]int {
	places, energy := placesOf(roads), map[Pair]int{}
	improve := func(pair Pair, cost int) {
		if known, seen := energy[pair]; !seen || cost < known {
			energy[pair] = cost
		}
	}
	for _, place := range places {
		energy[Pair{place, place}] = 0
	}
	for _, r := range roads {
		improve(Pair{r.from, r.to}, r.cost)
	}
	for _, via := range places { // is it better to go through this place?
		for _, a := range places {
			for _, b := range places {
				x, first := energy[Pair{a, via}]
				y, second := energy[Pair{via, b}]
				if first && second {
					improve(Pair{a, b}, x+y)
				}
			}
		}
	}
	return energy
}

func main() {
	roads := []Road{{"D", "E", -2}, {"B", "E", 4}, {"B", "D", 5}, {"C", "B", -4}, {"C", "D", 9}, {"A", "C", 7}, {"A", "B", 6}}
	energy, cameFrom, rounds := leastEnergy(roads, "A")
	pairs := allPairs(roads)
	fmt.Print("from A:")
	for _, place := range placesOf(roads) {
		fmt.Print(" ", place, energy[place])
		if pairs[Pair{"A", place}] != energy[place] {
			panic("wrong")
		}
	}
	fmt.Println(" after", rounds, "rounds")
	way := []string{"E"}
	for here := cameFrom["E"]; here != ""; here = cameFrom[here] {
		way = append(way, here)
	}
	slices.Reverse(way)
	fmt.Println("the way to E:", strings.Join(way, " "))
	turned := slices.Clone(roads)
	slices.Reverse(turned)
	_, _, rounds = leastEnergy(turned, "A")
	fmt.Println("sorted from the start:", rounds, "rounds")
	fmt.Println("C to E:", pairs[Pair{"C", "E"}])
	if endlessGain(roads, "A") != nil {
		panic("wrong")
	}
	circle := endlessGain(append(roads, Road{"E", "C", 0}), "A")
	fmt.Println("with a road from E to C for 0:", strings.Join(circle, " "))
}
```

</div>
</div>
{% endraw %}

In Rust, `∞` is `None`, so nobody can calculate with it by accident.

## In your standard library

There is none in any of the three. But the program is 15 lines long, and it needs nothing except a list of roads. For large tables, `scipy.sparse.csgraph` has all the methods of this page, written in a fast language.

## Put it to work

### At most two flights

*What is the cheapest way from Oslo to Rome, if you take at most `k` flights?*

Each additional flight makes it cheaper, but also more tiring. Here the slowness of Bellman-Ford becomes a strength: **round number `k` knows exactly the ways with at most `k` flights**. So simply stop after `k` rounds.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
FLIGHTS = [("oslo", "berlin", 80), ("berlin", "vienna", 60), ("vienna", "rome", 50), ("oslo", "vienna", 190), ("oslo", "rome", 320), ("berlin", "rome", 170)]


def cheapest(start: str, goal: str, flights: int) -> tuple[int, list[str]] | None:
    """With at most this many flights. Round number n knows all ways with n flights."""
    best = {start: (0, [start])}
    for _ in range(flights):
        after = dict(best)  # only look at the last round, or two flights would count as one
        for a, b, price in FLIGHTS:
            if a in best and (b not in after or best[a][0] + price < after[b][0]):
                after[b] = (best[a][0] + price, best[a][1] + [b])
        best = after
    return best.get(goal)


if __name__ == "__main__":
    for flights in (1, 2, 3):
        price, way = cheapest("oslo", "rome", flights)
        print(f"at most {flights}: {price} euros,", " ".join(way))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

const FLIGHTS: [(&str, &str, u32); 6] = [
    ("oslo", "berlin", 80),
    ("berlin", "vienna", 60),
    ("vienna", "rome", 50),
    ("oslo", "vienna", 190),
    ("oslo", "rome", 320),
    ("berlin", "rome", 170),
];

/// With at most this many flights. Round number n knows all ways with n flights.
fn cheapest(start: &'static str, goal: &str, flights: u32) -> Option<(u32, Vec<&'static str>)> {
    let mut best = HashMap::from([(start, (0, vec![start]))]);
    for _ in 0..flights {
        let mut after = best.clone(); // only look at the last round, or two flights count as one
        for (a, b, price) in FLIGHTS {
            let Some((so_far, way)) = best.get(a) else {
                continue;
            };
            if after.get(b).is_none_or(|known| so_far + price < known.0) {
                after.insert(b, (so_far + price, [&way[..], &[b]].concat()));
            }
        }
        best = after;
    }
    best.remove(goal)
}

fn main() {
    for flights in 1..=3 {
        let (price, way) = cheapest("oslo", "rome", flights).unwrap();
        println!("at most {flights}: {price} euros, {}", way.join(" "));
    }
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

var flightList = []struct {
	from, to string
	price    int
}{
	{"oslo", "berlin", 80}, {"berlin", "vienna", 60}, {"vienna", "rome", 50},
	{"oslo", "vienna", 190}, {"oslo", "rome", 320}, {"berlin", "rome", 170},
}

type Trip struct {
	price int
	way   []string
}

// cheapest: with at most this many flights. Round number n knows all ways with n flights.
func cheapest(start, goal string, flights int) Trip {
	best := map[string]Trip{start: {0, []string{start}}}
	for range flights {
		after := maps.Clone(best) // only look at the last round, or two flights count as one
		for _, f := range flightList {
			here, reached := best[f.from]
			known, seen := after[f.to]
			if reached && (!seen || here.price+f.price < known.price) {
				after[f.to] = Trip{here.price + f.price, append(slices.Clone(here.way), f.to)}
			}
		}
		best = after
	}
	return best[goal]
}

func main() {
	for flights := 1; flights <= 3; flights++ {
		trip := cheapest("oslo", "rome", flights)
		fmt.Printf("at most %d: %d euros, %s\n", flights, trip.price, strings.Join(trip.way, " "))
	}
}
```

</div>
</div>

```text
at most 1: 320 euros, oslo rome
at most 2: 240 euros, oslo vienna rome
at most 3: 190 euros, oslo berlin vienna rome
```

Dijkstra would not be able to do this without further ado. It would have to include the number of flights in the state.

### Money out of nothing

*You have a table with exchange rates. Is there a circle of exchanges after which you have more than before?*

Exchange rates are **multiplied**, but our algorithm adds. The logarithm turns one into the other: `log(a · b) = log(a) + log(b)`. You do not have to know more about it than this:

- A factor of 1 changes nothing. Its logarithm is 0.
- A factor above 1 makes the money more. Its logarithm is above 0.
- A factor below 1 makes it less. Its logarithm is below 0.

So a circle with a gain is a circle whose logarithms add up to **more than 0**. Our algorithm finds circles with *less* than 0. So put a minus in front of each logarithm, and they are the same thing.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import log

# For one unit of the first, you get this many of the second
RATES = {("eur", "usd"): 1.10, ("usd", "gbp"): 0.78, ("gbp", "eur"): 1.19, ("eur", "chf"): 0.95, ("chf", "usd"): 1.14, ("usd", "eur"): 0.90}


def gain() -> list[str] | None:
    """A circle of exchanges after which there is more than before."""
    # Multiplying becomes adding with logarithms. The minus turns "more" into "less than nothing"
    costs = [(a, b, -log(rate)) for (a, b), rate in RATES.items()]
    cost = {name: 0.0 for pair in RATES for name in pair}  # begin everywhere at once
    came_from: dict[str, str] = {}
    last = None
    for _ in cost:
        last = None
        for a, b, price in costs:
            if cost[a] + price < cost[b] - 1e-9:  # not because of rounding
                cost[b], came_from[b], last = cost[a] + price, a, b
    if last is None:
        return None
    for _ in cost:
        last = came_from[last]
    circle = [last, came_from[last]]
    while circle[-1] != last:
        circle.append(came_from[circle[-1]])
    return circle[::-1]


if __name__ == "__main__":
    circle = gain()
    first = circle.index(min(circle))  # begin with the first in the alphabet
    circle = circle[first:-1] + circle[: first + 1]
    money = 1000.0
    for a, b in zip(circle, circle[1:]):
        money *= RATES[a, b]
        print(f"{a} to {b}: {money:.2f}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;

// For one unit of the first, you get this many of the second
const RATES: [(&str, &str, f64); 6] = [
    ("eur", "usd", 1.10),
    ("usd", "gbp", 0.78),
    ("gbp", "eur", 1.19),
    ("eur", "chf", 0.95),
    ("chf", "usd", 1.14),
    ("usd", "eur", 0.90),
];

/// A circle of exchanges after which there is more than before.
fn gain() -> Option<Vec<&'static str>> {
    // begin everywhere at once
    let mut cost: BTreeMap<&str, f64> = RATES
        .iter()
        .flat_map(|r| [(r.0, 0.0), (r.1, 0.0)])
        .collect();
    let mut came_from = BTreeMap::new();
    let mut last = None;
    for _ in 0..cost.len() {
        last = None;
        for (a, b, rate) in RATES {
            // Multiplying becomes adding with logarithms. The minus turns "more" into "less"
            let price = -rate.ln();
            if cost[a] + price < cost[b] - 1e-9 {
                cost.insert(b, cost[a] + price); // and not because of rounding
                came_from.insert(b, a);
                last = Some(b);
            }
        }
    }
    let here = (0..cost.len()).fold(last?, |here, _| came_from[here]);
    let mut circle = vec![here, came_from[here]];
    while circle[circle.len() - 1] != here {
        circle.push(came_from[circle[circle.len() - 1]]);
    }
    circle.reverse();
    Some(circle)
}

fn main() {
    let mut circle = gain().unwrap();
    circle.pop();
    let first = circle
        .iter()
        .enumerate()
        .min_by_key(|(_, name)| **name)
        .unwrap()
        .0;
    circle.rotate_left(first); // begin with the first in the alphabet
    circle.push(circle[0]);
    let mut money = 1000.0;
    for pair in circle.windows(2) {
        money *= RATES
            .iter()
            .find(|rate| rate.0 == pair[0] && rate.1 == pair[1])
            .unwrap()
            .2;
        println!("{} to {}: {money:.2}", pair[0], pair[1]);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"slices"
)

type Pair struct{ from, to string }

type Rate struct {
	Pair
	rate float64
}

// For one unit of the first, you get this many of the second.
var rates = []Rate{
	{Pair{"eur", "usd"}, 1.10}, {Pair{"usd", "gbp"}, 0.78}, {Pair{"gbp", "eur"}, 1.19},
	{Pair{"eur", "chf"}, 0.95}, {Pair{"chf", "usd"}, 1.14}, {Pair{"usd", "eur"}, 0.90},
}

// gain finds a circle of exchanges after which there is more than before. nil if there is none.
func gain() []string {
	cost, cameFrom := map[string]float64{}, map[string]string{} // begin everywhere at once
	for _, r := range rates {
		cost[r.from], cost[r.to] = 0, 0
	}
	last := ""
	for range len(cost) {
		last = ""
		for _, r := range rates {
			// Multiplying becomes adding with logarithms. The minus turns "more" into "less"
			price := -math.Log(r.rate)
			if cost[r.from]+price < cost[r.to]-1e-9 { // and not because of rounding
				cost[r.to], cameFrom[r.to], last = cost[r.from]+price, r.from, r.to
			}
		}
	}
	if last == "" {
		return nil
	}
	for range len(cost) {
		last = cameFrom[last]
	}
	circle := []string{last}
	for here := cameFrom[last]; here != last; here = cameFrom[here] {
		circle = append(circle, here)
	}
	slices.Reverse(circle)
	return circle
}

func main() {
	circle := gain()
	first := slices.Index(circle, slices.Min(circle)) // begin with the first in the alphabet
	circle = slices.Concat(circle[first:], circle[:first+1])
	money := 1000.0
	for i, a := range circle[:len(circle)-1] {
		pair := Pair{a, circle[i+1]}
		money *= rates[slices.IndexFunc(rates, func(r Rate) bool { return r.Pair == pair })].rate
		fmt.Printf("%s to %s: %.2f\n", pair.from, pair.to, money)
	}
}
```

</div>
</div>

```text
chf to usd: 1140.00
usd to gbp: 889.20
gbp to eur: 1058.15
eur to chf: 1005.24
```

1,000 francs have become 1,005.24, without any risk. In reality, computers find such gaps within milliseconds and close them by using them. That is why you never see them.

Note the small `1e-9`. With decimal numbers, tiny errors of rounding would otherwise look like a gain.

## Where it is used

- **Networks.** In the RIP protocol, each router only tells its neighbours its own distances, and each one improves its own table with that. This is Bellman-Ford, spread over many machines, and without anyone knowing the whole map.
- **Finance**: gaps in exchange rates, as above.
- **Schedules** with rules such as *B at least 3 days after A, and at most 10*. Each rule is an edge, and a circle below 0 means that they contradict each other.
- **As a preparation for Dijkstra**: one run makes all costs non-negative without changing the ways, and then many fast runs follow. This is called Johnson's algorithm.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Some costs are negative.
- You want to know *whether* there is a circle with a gain.
- The number of steps is limited.
- Nobody knows the entire map, only their neighbours.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- All costs are 0 or more: [Dijkstra](/algorithms/graph/dijkstra/) is much faster.
- There are no circles at all: go through the places once in [topological order](/algorithms/graph/topological-sort/). Negative costs do no harm there.
- Large maps.

</div>
</div>

## Drawbacks

- **Slow in the worst case**: `n · m`.
- **Most of the work is for nothing.** Many roads are looked at although nothing has changed at their beginning. A queue with only those places that have got better helps often, but not always.
- **In networks, bad news travels slowly.** If a line is cut, two neighbours can go on telling each other for a long time that the other one knows a way.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| No negative costs | [Dijkstra](/algorithms/graph/dijkstra/) | Each place is finished once. |
| No circles | [Topological order](/algorithms/graph/topological-sort/) | A single round in the right order. |
| All pairs, up to a few hundred places | Floyd-Warshall | Five lines. |
| All pairs, large and sparse | Johnson | One Bellman-Ford, then Dijkstra from each place. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "a refund", "the battery is charged on the way" | Costs below zero. |
| "with at most three stops" | One round for each step. |
| "exchange it, exchange it again, and have more than before" | A circle with a gain. |
| "at the latest 5 minutes after", "at least 10 before" | Every rule is an edge. |

**Change one sentence.** "Every road costs between 0 and 5 euros." [Dijkstra](/algorithms/graph/dijkstra/). "One road pays you 2 euros." This page. "You may use that road as often as you like." Look for a circle first. If there is one that gains, there is no cheapest way at all.

**The question that decides.** Is there a step that makes the total *smaller*? And if yes: could I go round in a circle and gain each time?

## Check yourself

<details class="check">
<summary>Seven places. How many rounds at most, if there is no bad circle?</summary>
<p>Six in which something can get better, and one in which nothing does.</p>
</details>

<details class="check">
<summary>All roads are in the best order. How many rounds does the program make?</summary>
<p>Two. After the first one, everything is right. The second one finds that out.</p>
</details>

<details class="check">
<summary>A two-way road costs −1 in both directions. What follows?</summary>
<p>Back and forth costs −2. That is a circle with a gain, so there is no best way for anybody who can get there.</p>
</details>

<details class="check">
<summary>There is a bad circle, but no way leads from it to the goal. Is there a shortest way to the goal?</summary>
<p>Yes. The circle only spoils the places that can be reached from it.</p>
</details>

<details class="check">
<summary>After Floyd-Warshall, how do you see that there is a bad circle?</summary>
<p>At least one place has a distance below 0 to itself.</p>
</details>

## Practice

The expected results are in brackets. “The roads” are the seven of this page, from A to E. `AB6` means a road from A to B that costs 6.

1. **Only what has changed.** Keep a queue with the places that have got better, and look only at their roads. (For the roads: A 0, B 3, C 7, D 8, E 6, as before. With `EC0` as well, there is a bad circle.)
2. **Who is affected?** For each place, print whether a bad circle spoils it. (With the roads `AB1 BC-2 CB1 CD3 AE4` and the start A: B, C and D are spoiled. A and E are not.)
3. **The town with the fewest neighbours.** For each town, count how many others lie within 100 km. Which one has the fewest? (With `AB40 BC50 CD30 AD90 DE80`, in both directions: E has 1, and all others have 3.)
4. **Rules in time.** Write Step 6 as a program. It gets a list of rules, and finds times that fit, or says that it is not possible. The earliest time shall be 0. (With the three rules of Step 6: A 0, B 0, C 3. With “B is at least 6 minutes after A” as well, it is not possible.)
5. **Potion.** Each step multiplies your points by a factor. Can you get infinitely many? (Water to herb × 2, herb to potion × 0.7, potion to water × 0.8: yes, since a round is × 1.12. With × 0.6 at the end: no)
6. **The way, too.** Extend Floyd-Warshall so that it can also print the ways. (For the roads, from A to E: A C B D E)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Do not put anybody in twice at the same time. Count how often each one was in it. If it is more than n times, there is a bad circle.</p>
<p><strong>2.</strong> After n rounds: everybody who still gets better, and everybody who can be reached from them.</p>
<p><strong>3.</strong> Floyd-Warshall, then count.</p>
<p><strong>4.</strong> "At most" is a road forwards, and "at least" is a road back with a minus. Begin everywhere with 0. If something still gets better in round n, the rules contradict each other. At the end, subtract the smallest time from all of them.</p>
<p><strong>5.</strong> Negative logarithms, as with the money.</p>
<p><strong>6.</strong> For each pair, remember the first stop on the way. If "over via" is better, take the first stop of the way from a to via.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from collections import deque
from math import log


# 1.
def only_changed(roads: list[Road], start: str) -> dict[str, float] | None:
    places = {place for a, b, _ in roads for place in (a, b)}
    energy = dict.fromkeys(places, inf) | {start: 0}
    line, visits = deque([start]), dict.fromkeys(places, 0)
    while line:
        here = line.popleft()
        visits[here] += 1
        if visits[here] > len(places):
            return None  # a circle that costs less than nothing
        for a, b, cost in roads:  # better: a list of roads for each place
            if a == here and energy[a] + cost < energy[b]:
                energy[b] = energy[a] + cost
                if b not in line:
                    line.append(b)
    return dict(sorted(energy.items()))


def spoiled(roads: list[Road], start: str) -> list[str]:  # 2.
    energy, _, _ = least_energy(roads, start)
    bad = {b for a, b, cost in roads if energy[a] + cost < energy[b]}
    waiting = list(bad)
    while waiting:  # and everybody who can be reached from them
        here = waiting.pop()
        for a, b, _ in roads:
            if a == here and b not in bad:
                bad.add(b)
                waiting.append(b)
    return sorted(bad)


def neighbours(roads: list[Road], most: int) -> dict[str, int]:  # 3.
    energy = all_pairs(roads + [(b, a, length) for a, b, length in roads])
    count = dict.fromkeys((a for a, _ in energy), 0)
    for (a, b), length in energy.items():
        if a != b and length <= most:
            count[a] += 1
    return count


# 4.
def times(rules: list[tuple[str, str, int, str]]) -> dict[str, int] | None:
    """("B", "at most", 5, "A"): B is at most 5 minutes after A."""
    roads = []
    for b, kind, minutes, a in rules:
        if kind == "at most":
            roads.append((a, b, minutes))
        else:
            roads.append((b, a, -minutes))
    time = {name: 0 for a, b, _ in roads for name in (a, b)}
    for _ in range(len(time)):
        better = False
        for a, b, cost in roads:
            if time[a] + cost < time[b]:
                time[b], better = time[a] + cost, True
        if not better:
            first = min(time.values())
            return {name: time[name] - first for name in sorted(time)}
    # still better in the last round: the rules contradict each other
    return None


def endless(steps: list[tuple[str, str, float]], start: str) -> bool:  # 5.
    roads = [(a, b, -log(factor)) for a, b, factor in steps]
    return endless_gain(roads, start) is not None


# 6. the first stop
def all_ways(roads: list[Road]) -> dict[tuple[str, str], str]:
    places = sorted({place for a, b, _ in roads for place in (a, b)})
    energy = {(a, b): 0 if a == b else inf for a in places for b in places}
    first = {}
    for a, b, cost in roads:
        if cost < energy[a, b]:
            energy[a, b], first[a, b] = cost, b
    for via in places:
        for a in places:
            for b in places:
                if energy[a, via] + energy[via, b] < energy[a, b]:
                    energy[a, b] = energy[a, via] + energy[via, b]
                    first[a, b] = first[a, via]
    return first


def way(first: dict[tuple[str, str], str], start: str, goal: str) -> list[str]:
    out = [start]
    while out[-1] != goal:
        out.append(first[out[-1], goal])
    return out


def read(text: str) -> list[Road]:
    return [(road[0], road[1], int(road[2:])) for road in text.split()]


if __name__ == "__main__":
    roads = read("DE-2 BE4 BD5 CB-4 CD9 AC7 AB6")
    print(only_changed(roads, "A"), only_changed(roads + [("E", "C", 0)], "A"))
    print(spoiled(read("AB1 BC-2 CB1 CD3 AE4"), "A"))
    print(neighbours(read("AB40 BC50 CD30 AD90 DE80"), 100))
    rules = [("B", "at most", 5, "A"), ("B", "at least", 0, "A")]
    rules += [("C", "at least", 3, "B")]
    print(times(rules), times(rules + [("B", "at least", 6, "A")]))
    steps = [("water", "herb", 2), ("herb", "potion", 0.7)]
    for last in (0.8, 0.6):
        print(endless(steps + [("potion", "water", last)], "water"), end=" ")
    print()
    print(way(all_ways(roads), "A", "E"))
```

Why do the times in exercise 4 fit the rules? When nothing gets better any more, no road from a to b is too good: the number at b is *at most* the number at a plus the cost. That is the rule itself, word for word. And why may everybody begin with 0? Imagine one more place, with a road that costs 0 to everybody. Then 0 is simply the first number that each one gets.

</details>
