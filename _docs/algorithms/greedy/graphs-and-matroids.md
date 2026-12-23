---
title: Where Greedy Is Always Right
kind: technique
description: The same sentence, take the best one that is still allowed, builds a perfect cable network and packs a terrible bag. One single question tells you in advance which of the two you have in front of you.
level: Advanced
time: 50 min
prereqs:
  - /algorithms/greedy/proving/
  - /algorithms/graph/minimum-spanning-tree/
  - /algorithms/graph/dijkstra/
next:
  - /algorithms/greedy/good-enough/
---

## The problem

Five villages should get cables along the roads. Every village has to be connected with every other one, with as little cable as possible.

```text
           3
      A ─────── B
       ╲       ╱ ╲
      4 ╲    2╱   ╲ 5
         ╲   ╱     ╲           1
           C ─────── D ─────────────── E
                6
```

You know a rule for that: **the shortest road first, unless it closes a circle.** D–E, B–C, A–B, then A–C closes a circle, so leave it out, and then B–D. That is 11 km, and nobody can do better. Not here, and not in any other network.

Now say that rule a little more generally: *go from the best to the worst, and take everything that is still allowed*. You know this sentence as well. It is the one with which you packed the [bag](/algorithms/dynamic-programming/knapsack/), and it was wrong.

The same sentence. What do the villages have that the bag does not?

## Building the idea

### Step 1: One sentence, five games

Here are five games. In each one, there are six things, and every one of them is worth something. You want to collect as much as possible, but not everything is allowed. The program at the bottom of this page gives the things 300 times new random values, and always takes the most valuable one that is still allowed.

(How do the roads fit in, where you want *little* cable? Say that a road is worth 100 minus its length. Every finished network of five villages has four roads, so the most value is the least cable.)

| Game | What is allowed | Wrong, out of 300 |
| --- | --- | --- |
| Roads | whatever contains no circle | **0** |
| Jobs of one day each | whatever can be finished in time | **0** |
| Meetings | no two at the same time | 86 |
| A bag | not more than 8 kg | 101 |
| People and tasks | one task for each person, one person for each task | 91 |

In two of the games, the sentence is *never* wrong, no matter what the things are worth. So it cannot depend on the values. It must have to do with **what is allowed**.

### Step 2: What does a mistake cost?

In the bag of 8 kg, three things matter: one with 6 kg, and two with 4 kg each. You take the one with 6 kg, because it is worth a little more. Now neither of the two others fits. **One** wrong decision has blocked **two** good ones.

And with the roads? Suppose you have built a road that you should not have built. Then build the better one as well. That closes at most *one* circle, and from this circle, you take the wrong road out. One in, one out. A mistake never blocks more than one other road.

That is the whole difference. But it is easier to check with a question.

### Step 3: The question

> **You have few things, and I have more. Both is allowed. Can you *always* take one of mine?**

- **Roads: yes.** At the beginning, there are five groups of one village each. Every road that you build makes one group less. You have built two roads, so three groups are left. I have built three, so two are left. If all my roads ran *inside* your groups, I could not have fewer groups than you. So one of mine joins two of your groups. Take it. It closes no circle.
- **Bag: no.** You have the one with 6 kg. I have the two with 4 kg. You cannot take either of mine.
- **Meetings: no.** You have the long one, from 13 to 17. I have two short ones, 12 to 14 and 14 to 16. Both clash with yours.
- **People and tasks: no.** Ada cooks, and Cy drives. Bo can only cook or drive. So nothing more is possible for you. But I have three: Ada sings, Bo cooks, and Cy drives.

For the jobs of one day each, the answer is yes again. The program has compared all pairs.

### Step 4: If yes, greedy is always right

You collect greedily. I have the best collection that there is. We both sort our things, the most valuable first, and compare them place by place.

Suppose that in the first two places you are at least as good as I am, and in the **third** place, mine is worth more than yours for the first time.

Then look at my first three things, and at your first two. You have two, I have three. So you could have taken one of mine. But *each* of my first three is worth more than your third one. Then why did you not take it? You always take the best one that is still allowed!

That cannot be. So there is no such place. At **every** place, you are at least as good as I am.

### Step 5: If no, you can build the trap

It works the other way round, too. Suppose there is only *one* case in which you cannot take any of mine. Then I give out the values like this:

- each of your few things is worth a little more, say 11
- each of my things is worth 10
- everything else is worth nothing

Greedy takes your things first. After that, none of mine is allowed. In the bag, that makes 11 instead of 20. (If the two of us have many things, "a little more" has to be a smaller difference.)

So this question decides it completely: **always yes** means right for *all* values. **Once no** means wrong for *some* values.

A game with this property is called a **matroid**. More exactly, there are two conditions: a part of something allowed is always allowed as well, and the smaller collection can always take something from the larger one. You can forget the word. Keep the question. (That it decides everything was proved by Richard Rado, David Gale and Jack Edmonds, whose [paper of 1971](https://doi.org/10.1007/BF01584082) is called *Matroids and the greedy algorithm*.)

### Step 6: What it does not say

Meetings are not such a game. But "the one that ends first" was a perfect rule for them! That is no contradiction. The question is only about *one* rule: the most valuable first, for any values. When all meetings are worth the same, there is more structure to use, and another rule may be right. Then you have to [prove](/algorithms/greedy/proving/) it by yourself.

So: **yes** means that you are finished. **No** means that you have to go on thinking.

### Step 7: The other kind: the shortest way

[Dijkstra's method](/algorithms/graph/dijkstra/) is greedy too, but it does not collect things. It fills a table.

Remember the ways through a network [without circles](/algorithms/dynamic-programming/trees-and-dags/). The question was: how far is it to here? And there was an order in which every field was ready. With circles, there is no such order in advance. A needs B, and B needs A.

Dijkstra's idea: the order appears **while you work**. The nearest place that is not finished yet is ready.

```text
roads:   A to B 4      A to C 6      C to B 1      C to D 2      B to D 5

A is finished with 0.     B can be reached with 4, C with 6.
B is finished with 4.     Any other way to B leads over C, and C alone costs 6.
C is finished with 6.     D can be reached with 9 over B, and with 8 over C.
D is finished with 8.
```

One field in the table is always safe: the smallest one. That is the greedy choice.

**What it needs:** that a way never gets shorter when it goes on. Suppose somebody pays you 5 for driving from C to B. Then A–C–B costs only 1. But B was finished long ago, with 4. Greedy does not come back.

Put the methods next to each other, and you see that they all fill the *same* table. Only the question "which field is ready?" has a different answer each time.

| What you know about the roads | Which field is ready? | Method |
| --- | --- | --- |
| no circles | the one of which all predecessors are ready | [topological sort](/algorithms/graph/topological-sort/) |
| all have the same length | first those with one road, then those with two, and so on | [breadth-first search](/algorithms/graph/traversals-bfs-dfs/) |
| no length is below zero | the nearest one | [Dijkstra](/algorithms/graph/dijkstra/) |
| anything may happen | you never know, so go through all of them again and again | [Bellman-Ford](/algorithms/graph/bellman-ford/) |

The less you know, the more work it is.

### Step 8: Seen from another side

**Water.** Pour water out at A. It runs along all the roads at the same speed. After 4 minutes, B gets wet. Can the water arrive at B *earlier* on some other way later? No. What is wet is wet. The places get wet in exactly the order in which Dijkstra finishes them. And a road with a length of -5 would be a road on which the water arrives before it has left.

**Islands.** Every village is an island, and every cable is a bridge. Each bridge turns two islands into one. No matter how you build, you need exactly four bridges for five islands. So nobody can win by building *more* cleverly, only by building *shorter* ones. With the bag, that is different. There, it is possible to get more things in by choosing well.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The cables | The shortest way |
| --- | --- | --- |
| Rule | the shortest road, unless it closes a circle | the nearest place that is not finished |
| Why it is safe | whoever has fewer roads can always take one from somebody who has more | every other way there goes through places that are farther away |
| What is left | the same network with one island less | the same network with one place less |
| When it fails | never | when a road is worth less than zero |
| Tested | against all collections, with 300 random values | against the table |

</div>

## What people get wrong

- **"The cable network also contains the shortest ways."** No. Here, A and C are connected by 5 km of cable, over B. The direct road has only 4. The one question is about the total, the other one about a single way.
- **"Some lengths are below zero, so I add 5 to each road."** Then ways with many roads get more expensive than ways with few. In the example with the road that pays, A–C–B–D is the best way with 6. Add 5 to every road, and it becomes the *worst* one, with 21.
- **"Then the cable network fails with numbers below zero, too."** No. There, only the order of the roads counts, and not what their sum is.
- **"The answer to the question is no, so it must be dynamic programming."** Not necessarily. There may be another rule. And people and tasks are neither of the two, see [Greedy, DP or Neither?](/algorithms/greedy/which-one/)
- **"I have tried it with one example, and could take one of yours."** The question says *always*. Look for the case in which a single thing of yours blocks two of mine.

## Try it yourself

{% include viz.html type="minimum-spanning-tree" %}

1. Count the groups after every road. By how many does the number change?
2. Before the first road is left out, say which one it will be.
3. Choose *Grow from one place*. The roads come in a different order. Is the total the same?
4. Take one road of the solution out, in your head. Which roads could replace it? Is any of them shorter?

## In code

The five games. `can_always_grow` asks the question from Step 3 for all pairs of allowed collections. Then greedy plays against all collections, 300 times.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations

ROADS = [(0, 1), (1, 2), (0, 2), (2, 3), (1, 3), (3, 4)]  # between villages 0 to 4
DUE = [1, 1, 2, 2, 3, 5]  # one-day jobs
MEETINGS = [(9, 11), (10, 13), (12, 14), (13, 17), (14, 16), (16, 18)]
KILOS = [6, 4, 4, 3, 3, 2]  # for a bag that holds 8
PAIRS = [("Ada", "cook"), ("Ada", "sing"), ("Bo", "cook"), ("Bo", "drive"), ("Cy", "sing"), ("Cy", "drive")]


def no_circle(chosen: set[int]) -> bool:
    group = list(range(5))
    for a, b in (ROADS[i] for i in sorted(chosen)):
        if group[a] == group[b]:
            return False
        old = group[a]
        group = [group[b] if g == old else g for g in group]
    return True


def in_time(chosen: set[int]) -> bool:
    return all(due > day for day, due in enumerate(sorted(DUE[i] for i in chosen)))


def no_clash(chosen: set[int]) -> bool:
    plan = [MEETINGS[i] for i in sorted(chosen)]
    return all(a[1] <= b[0] for a, b in zip(plan, plan[1:]))


def fits(chosen: set[int]) -> bool:
    return sum(KILOS[i] for i in chosen) <= 8


def one_each(chosen: set[int]) -> bool:
    people, tasks = {PAIRS[i][0] for i in chosen}, {PAIRS[i][1] for i in chosen}
    return len(people) == len(tasks) == len(chosen)


def can_always_grow(allowed, n: int = 6) -> bool:
    """Is it true that a smaller allowed set can ALWAYS take something from a larger one?"""
    sets = [set(c) for size in range(n + 1) for c in combinations(range(n), size) if allowed(set(c))]
    return all(
        any(allowed(small | {item}) for item in large - small)
        for small in sets for large in sets if len(small) < len(large)
    )


def most_valuable_first(worth: list[int], allowed) -> int:
    chosen: set[int] = set()
    for item in sorted(range(len(worth)), key=lambda i: -worth[i]):
        if allowed(chosen | {item}):
            chosen.add(item)
    return sum(worth[i] for i in chosen)


def best(worth: list[int], allowed) -> int:
    n = len(worth)
    sets = (c for size in range(n + 1) for c in combinations(range(n), size))
    return max(sum(worth[i] for i in c) for c in sets if allowed(set(c)))


if __name__ == "__main__":
    games = {
        "roads without a circle": no_circle,
        "one-day jobs in time": in_time,
        "meetings without a clash": no_clash,
        "things that fit in a bag": fits,
        "one task per person": one_each,
    }
    for name, allowed in games.items():
        x, wrong = 1, 0
        for _ in range(300):
            worth = []
            for _ in range(6):
                # home-made random numbers, the same in all three languages
                x = x * 48271 % 2147483647
                worth.append(1 + x // 1000 % 20)
            wrong += most_valuable_first(worth, allowed) < best(worth, allowed)
        grows = "yes" if can_always_grow(allowed) else "no"
        print(f"{name}: can always grow? {grows}. Greedy wrong {wrong} times of 300")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const ROADS: [(usize, usize); 6] = [(0, 1), (1, 2), (0, 2), (2, 3), (1, 3), (3, 4)]; // villages 0 to 4
const DUE: [usize; 6] = [1, 1, 2, 2, 3, 5]; // one-day jobs
const MEETINGS: [(u32, u32); 6] = [(9, 11), (10, 13), (12, 14), (13, 17), (14, 16), (16, 18)];
const KILOS: [u32; 6] = [6, 4, 4, 3, 3, 2]; // for a bag that holds 8
const PAIRS: [(&str, &str); 6] = [
    ("Ada", "cook"),
    ("Ada", "sing"),
    ("Bo", "cook"),
    ("Bo", "drive"),
    ("Cy", "sing"),
    ("Cy", "drive"),
];

type Set = u32; // bit i is on if item i is chosen
type Allowed = fn(Set) -> bool;

fn items(set: Set) -> impl Iterator<Item = usize> + Clone {
    (0..6).filter(move |i| set >> i & 1 == 1)
}

fn no_circle(chosen: Set) -> bool {
    let mut group = [0, 1, 2, 3, 4];
    for (a, b) in items(chosen).map(|i| ROADS[i]) {
        let (old, new) = (group[a], group[b]);
        if old == new {
            return false;
        }
        group = group.map(|g| if g == old { new } else { g });
    }
    true
}

fn in_time(chosen: Set) -> bool {
    items(chosen)
        .map(|i| DUE[i])
        .enumerate()
        .all(|(day, due)| due > day) // DUE is sorted
}

fn no_clash(chosen: Set) -> bool {
    let plan = items(chosen).map(|i| MEETINGS[i]);
    plan.clone().zip(plan.skip(1)).all(|(a, b)| a.1 <= b.0)
}

fn fits(chosen: Set) -> bool {
    items(chosen).map(|i| KILOS[i]).sum::<u32>() <= 8
}

fn one_each(chosen: Set) -> bool {
    let clash = |a: usize, b: usize| PAIRS[a].0 == PAIRS[b].0 || PAIRS[a].1 == PAIRS[b].1;
    items(chosen).all(|a| items(chosen).all(|b| a == b || !clash(a, b)))
}

/// Is it true that a smaller allowed set can ALWAYS take something from a larger one?
fn can_always_grow(allowed: Allowed) -> bool {
    let sets: Vec<Set> = (0..64).filter(|&set| allowed(set)).collect();
    sets.iter().all(|&small| {
        let mut larger = sets
            .iter()
            .filter(|large| large.count_ones() > small.count_ones());
        larger.all(|large| items(large & !small).any(|item| allowed(small | 1 << item)))
    })
}

fn most_valuable_first(worth: &[u32], allowed: Allowed) -> u32 {
    let mut order: Vec<usize> = (0..6).collect();
    order.sort_by_key(|&i| std::cmp::Reverse(worth[i]));
    let mut chosen = 0;
    for item in order {
        if allowed(chosen | 1 << item) {
            chosen |= 1 << item;
        }
    }
    items(chosen).map(|i| worth[i]).sum()
}

fn best(worth: &[u32], allowed: Allowed) -> u32 {
    let sets = (0..64).filter(|&set| allowed(set));
    sets.map(|set| items(set).map(|i| worth[i]).sum())
        .max()
        .unwrap()
}

fn main() {
    let games: [(&str, Allowed); 5] = [
        ("roads without a circle", no_circle),
        ("one-day jobs in time", in_time),
        ("meetings without a clash", no_clash),
        ("things that fit in a bag", fits),
        ("one task per person", one_each),
    ];
    for (name, allowed) in games {
        let (mut x, mut wrong) = (1u64, 0);
        for _ in 0..300 {
            let mut worth = vec![];
            for _ in 0..6 {
                // home-made random numbers, the same in all three languages
                x = x * 48271 % 2147483647;
                worth.push(1 + (x / 1000 % 20) as u32);
            }
            wrong += (most_valuable_first(&worth, allowed) < best(&worth, allowed)) as u32;
        }
        let grows = if can_always_grow(allowed) {
            "yes"
        } else {
            "no"
        };
        println!("{name}: can always grow? {grows}. Greedy wrong {wrong} times of 300");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"fmt"
	"math/bits"
	"slices"
)

var (
	roads    = [6][2]int{{0, 1}, {1, 2}, {0, 2}, {2, 3}, {1, 3}, {3, 4}} // between villages 0 to 4
	due      = [6]int{1, 1, 2, 2, 3, 5}                                  // one-day jobs
	meetings = [6][2]int{{9, 11}, {10, 13}, {12, 14}, {13, 17}, {14, 16}, {16, 18}}
	kilos    = [6]int{6, 4, 4, 3, 3, 2} // for a bag that holds 8
	pairs    = [6][2]string{{"Ada", "cook"}, {"Ada", "sing"}, {"Bo", "cook"}, {"Bo", "drive"}, {"Cy", "sing"}, {"Cy", "drive"}}
)

type set uint // bit i is on if item i is chosen

func (s set) items() (chosen []int) {
	for i := range 6 {
		if s>>i&1 == 1 {
			chosen = append(chosen, i)
		}
	}
	return chosen
}

func noCircle(chosen set) bool {
	group := [5]int{0, 1, 2, 3, 4}
	for _, i := range chosen.items() {
		old, now := group[roads[i][0]], group[roads[i][1]]
		if old == now {
			return false
		}
		for v := range group {
			if group[v] == old {
				group[v] = now
			}
		}
	}
	return true
}

func inTime(chosen set) bool {
	for day, i := range chosen.items() { // due is sorted
		if due[i] <= day {
			return false
		}
	}
	return true
}

func noClash(chosen set) bool {
	freeFrom := 0
	for _, i := range chosen.items() {
		if meetings[i][0] < freeFrom {
			return false
		}
		freeFrom = meetings[i][1]
	}
	return true
}

func fits(chosen set) bool {
	total := 0
	for _, i := range chosen.items() {
		total += kilos[i]
	}
	return total <= 8
}

func oneEach(chosen set) bool {
	busy := map[string]bool{}
	for _, i := range chosen.items() {
		for _, name := range pairs[i] {
			if busy[name] {
				return false
			}
			busy[name] = true
		}
	}
	return true
}

// canAlwaysGrow: is it true that a smaller allowed set can ALWAYS take something from a larger one?
func canAlwaysGrow(allowed func(set) bool) bool {
	for small := range set(64) {
		for large := range set(64) {
			if !allowed(small) || !allowed(large) || bits.OnesCount(uint(small)) >= bits.OnesCount(uint(large)) {
				continue
			}
			if !slices.ContainsFunc((large &^ small).items(), func(i int) bool { return allowed(small | 1<<i) }) {
				return false
			}
		}
	}
	return true
}

func total(worth []int, chosen set) (sum int) {
	for _, i := range chosen.items() {
		sum += worth[i]
	}
	return sum
}

func mostValuableFirst(worth []int, allowed func(set) bool) int {
	order := []int{0, 1, 2, 3, 4, 5}
	slices.SortStableFunc(order, func(a, b int) int { return worth[b] - worth[a] })
	var chosen set
	for _, i := range order {
		if allowed(chosen | 1<<i) {
			chosen |= 1 << i
		}
	}
	return total(worth, chosen)
}

func best(worth []int, allowed func(set) bool) (most int) {
	for s := range set(64) {
		if allowed(s) {
			most = max(most, total(worth, s))
		}
	}
	return most
}

func main() {
	games := []struct {
		name    string
		allowed func(set) bool
	}{
		{"roads without a circle", noCircle},
		{"one-day jobs in time", inTime},
		{"meetings without a clash", noClash},
		{"things that fit in a bag", fits},
		{"one task per person", oneEach},
	}
	for _, game := range games {
		x, wrong := 1, 0
		for range 300 {
			var worth []int
			for range 6 {
				// home-made random numbers, the same in all three languages
				x = x * 48271 % 2147483647
				worth = append(worth, 1+x/1000%20)
			}
			if mostValuableFirst(worth, game.allowed) < best(worth, game.allowed) {
				wrong++
			}
		}
		grows := "no"
		if canAlwaysGrow(game.allowed) {
			grows = "yes"
		}
		fmt.Printf("%s: can always grow? %s. Greedy wrong %d times of 300\n", game.name, grows, wrong)
	}
}
```

{% endraw %}

</div>
</div>

```text
roads without a circle: can always grow? yes. Greedy wrong 0 times of 300
one-day jobs in time: can always grow? yes. Greedy wrong 0 times of 300
meetings without a clash: can always grow? no. Greedy wrong 86 times of 300
things that fit in a bag: can always grow? no. Greedy wrong 101 times of 300
one task per person: can always grow? no. Greedy wrong 91 times of 300
```

## Put it to work

### Nearest first against the table

First with normal roads, then with one road that pays you.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
import math

Roads = dict[str, dict[str, int]]


def nearest_first(roads: Roads, start: str) -> dict[str, int]:
    """Dijkstra. The nearest place that is not final yet becomes final, and is never touched again."""
    final: dict[str, int] = {}
    heap = [(0, start)]
    while heap:
        distance, place = heapq.heappop(heap)
        if place not in final:
            final[place] = distance
            for after, length in roads[place].items():
                heapq.heappush(heap, (distance + length, after))
    return final


def by_table(roads: Roads, start: str) -> dict[str, int]:
    """Bellman-Ford. The shortest way with at most 1 road, 2 roads, 3 roads, and so on."""
    shortest = {place: 0 if place == start else math.inf for place in roads}
    for _ in range(len(roads) - 1):
        for place in roads:
            for after, length in roads[place].items():
                shortest[after] = min(shortest[after], shortest[place] + length)
    return shortest


def show(distances: dict[str, int]) -> str:
    return " ".join(f"{place} {distances[place]}" for place in sorted(distances))


if __name__ == "__main__":
    roads: Roads = {"A": {"B": 4, "C": 6}, "B": {"D": 5}, "C": {"B": 1, "D": 2}, "D": {}}
    print("nearest first:", show(nearest_first(roads, "A")))
    print("table:        ", show(by_table(roads, "A")))
    roads["C"]["B"] = -5  # somebody pays us to take this road
    print("With a road that pays 5:")
    print("nearest first:", show(nearest_first(roads, "A")))
    print("table:        ", show(by_table(roads, "A")))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::{BTreeMap, BinaryHeap};

type Roads = Vec<Vec<(usize, i32)>>; // for each place: where to, and how long
const NAMES: [&str; 4] = ["A", "B", "C", "D"];

/// Dijkstra. The nearest place that is not final yet becomes final, and is never touched again.
fn nearest_first(roads: &Roads, start: usize) -> BTreeMap<usize, i32> {
    let mut done = BTreeMap::new();
    let mut heap = BinaryHeap::from([Reverse((0, start))]);
    while let Some(Reverse((distance, place))) = heap.pop() {
        if done.contains_key(&place) {
            continue;
        }
        done.insert(place, distance);
        for &(after, length) in &roads[place] {
            heap.push(Reverse((distance + length, after)));
        }
    }
    done
}

/// Bellman-Ford. The shortest way with at most 1 road, 2 roads, 3 roads, and so on.
fn by_table(roads: &Roads, start: usize) -> BTreeMap<usize, i32> {
    let mut shortest = BTreeMap::from([(start, 0)]);
    for _ in 1..roads.len() {
        for place in 0..roads.len() {
            let Some(&distance) = shortest.get(&place) else {
                continue;
            };
            for &(after, length) in &roads[place] {
                let known = shortest.entry(after).or_insert(distance + length);
                *known = (*known).min(distance + length);
            }
        }
    }
    shortest
}

fn show(distances: BTreeMap<usize, i32>) -> String {
    let parts: Vec<String> = distances
        .iter()
        .map(|(&place, d)| format!("{} {d}", NAMES[place]))
        .collect();
    parts.join(" ")
}

fn main() {
    let mut roads: Roads = vec![
        vec![(1, 4), (2, 6)],
        vec![(3, 5)],
        vec![(1, 1), (3, 2)],
        vec![],
    ];
    println!("nearest first: {}", show(nearest_first(&roads, 0)));
    println!("table:         {}", show(by_table(&roads, 0)));
    roads[2][0] = (1, -5); // somebody pays us to take this road
    println!("With a road that pays 5:");
    println!("nearest first: {}", show(nearest_first(&roads, 0)));
    println!("table:         {}", show(by_table(&roads, 0)));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"container/heap"
	"fmt"
	"maps"
	"slices"
	"strings"
)

type roads map[string]map[string]int

type visit struct {
	distance int
	place    string
}
type minHeap []visit

func (h minHeap) Len() int           { return len(h) }
func (h minHeap) Less(i, j int) bool { return h[i].distance < h[j].distance }
func (h minHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)        { *h = append(*h, x.(visit)) }
func (h *minHeap) Pop() any {
	last := len(*h) - 1
	x := (*h)[last]
	*h = (*h)[:last]
	return x
}

// nearestFirst is Dijkstra. The nearest place that is not final yet becomes final, and is never touched again.
func nearestFirst(r roads, start string) map[string]int {
	final := map[string]int{}
	h := &minHeap{{0, start}}
	for h.Len() > 0 {
		v := heap.Pop(h).(visit)
		if _, ok := final[v.place]; ok {
			continue
		}
		final[v.place] = v.distance
		for after, length := range r[v.place] {
			heap.Push(h, visit{v.distance + length, after})
		}
	}
	return final
}

// byTable is Bellman-Ford. The shortest way with at most 1 road, 2 roads, 3 roads, and so on.
func byTable(r roads, start string) map[string]int {
	shortest := map[string]int{start: 0}
	for range len(r) - 1 {
		for place := range r {
			distance, ok := shortest[place]
			if !ok {
				continue
			}
			for after, length := range r[place] {
				if known, ok := shortest[after]; !ok || distance+length < known {
					shortest[after] = distance + length
				}
			}
		}
	}
	return shortest
}

func show(distances map[string]int) string {
	var parts []string
	for _, place := range slices.Sorted(maps.Keys(distances)) {
		parts = append(parts, fmt.Sprint(place, " ", distances[place]))
	}
	return strings.Join(parts, " ")
}

func main() {
	r := roads{"A": {"B": 4, "C": 6}, "B": {"D": 5}, "C": {"B": 1, "D": 2}, "D": {}}
	fmt.Println("nearest first:", show(nearestFirst(r, "A")))
	fmt.Println("table:        ", show(byTable(r, "A")))
	r["C"]["B"] = -5 // somebody pays us to take this road
	fmt.Println("With a road that pays 5:")
	fmt.Println("nearest first:", show(nearestFirst(r, "A")))
	fmt.Println("table:        ", show(byTable(r, "A")))
}
```

{% endraw %}

</div>
</div>

```text
nearest first: A 0 B 4 C 6 D 8
table:         A 0 B 4 C 6 D 8
With a road that pays 5:
nearest first: A 0 B 4 C 6 D 8
table:         A 0 B 1 C 6 D 6
```

## How to recognise it

- **"Connect everything as cheaply as possible"**, or "remove as much as possible, but everything has to stay connected": the shortest road first.
- **"Choose the most valuable ones, and from each group at most so many."** Ask the question. If you have fewer things than I have, there must be a group in which you have fewer. So yes.
- **"The shortest, the safest, the earliest way"**, and every step only makes it longer, less safe, later: the nearest first.
- **One thing can block two others:** then the most valuable first is wrong for some values.

## Check yourself

<details class="check">
<summary>In four games, you collect valuable things. Is “the most valuable first” always right? (a) At most two of each colour. (b) The numbers on them may add up to at most 10. (c) Squares on a chessboard, at most one in each row. (d) Squares on a chessboard, at most one in each row <em>and</em> in each column.</summary>
<p>(a) Yes. (b) No, that is the bag. (c) Yes. (d) No, a single square can block two others, one in its row and one in its column. That is people and tasks again.</p>
</details>

<details class="check">
<summary>All things in the bag weigh the same. Is the most valuable first right now?</summary>
<p>Yes. Whoever has fewer things has room for one more, no matter which one.</p>
</details>

<details class="check">
<summary>You want the network <em>without a circle</em> that is as <em>long</em> as possible. What do you change?</summary>
<p>Only the order: the longest road first. The question from Step 3 is about what is allowed, and not about the lengths.</p>
</details>

<details class="check">
<summary>Why is the nearest place finished, but not the second nearest?</summary>
<p>There may still be a shorter way to the second nearest, over the nearest one. To the nearest one, every other way goes through a place that is at least as far away.</p>
</details>

<details class="check">
<summary>You look for the way on which you are the least likely to be caught. For each road, you know the chance that nothing happens. Which rule do you take?</summary>
<p>Dijkstra, but you multiply the chances, and always finish the place with the <em>largest</em> chance. That works, because a chance never gets larger when you multiply it by another one.</p>
</details>

## Practice

For the first two, use the points (0, 0), (2, 2), (3, 10), (5, 2) and (7, 0). Between two points, a cable runs only sideways and upwards. So from (0, 0) to (2, 2), it is 4 long.

1. **Cable.** Connect all five points with as little cable as possible. (20)
2. **Two groups.** Divide the points into two groups, so that the groups are as far apart as possible. What counts is the smallest distance between a point of the one group and a point of the other. (9)
3. **The safest way.** From A, there is a road to B with a chance of 0.9 that you get through, and one to C with 0.5. From B to C 0.8, and to D 0.6. From C to D 0.9. What is the best chance of getting from A to D? (0.648)
4. **Switches.** Each of four switches changes some lamps: the first one lamps 2 and 3, the second one lamps 1 and 2, the third one lamps 1 and 3, and the last one only lamp 4. How many of them do you need, if you want to be able to do everything that all four can do? (3)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Every point has a road to every other one. Start with one point, and always add the nearest.</p>
<p><strong>2.</strong> Build the cable network, the shortest first. Stop as soon as only two groups are left. What does the next cable tell you?</p>
<p><strong>3.</strong> Dijkstra with “times” instead of “plus”, and with the largest one first.</p>
<p><strong>4.</strong> What happens if you press the first one and the second one? A switch is superfluous if the ones that you have already can do the same. And the order in which you go through them makes no difference. Why?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions, and the reasons</summary>

1. **Cable.** Some points have a cable already, the others do not, and somewhere a cable has to lead across. If a plan uses a longer one there than necessary, swap it for the shortest one.
2. **Two groups.** The next cable is the shortest one between your two groups. Any other division separates two points that belong to the same group in yours. But they are connected by cables that were built earlier, and one of these leads across there. So that gap is not larger than yours.
3. **The safest way.** A chance never gets larger when you go on. So nobody can get to the place with the largest chance in a better way, over a place with a smaller one.
4. **Switches.** It is the question of Step 3, and the answer is yes. Whoever has fewer switches of which none is superfluous can always take one from somebody who has more. So every order ends with equally many.

```python
import heapq
from itertools import combinations


def cable(points: list[tuple[int, int]]) -> int:  # 1. always the nearest point that has no cable yet
    left = set(points[1:])
    distance = {p: abs(p[0] - points[0][0]) + abs(p[1] - points[0][1]) for p in left}
    total = 0
    while left:
        p = min(left, key=lambda q: (distance[q], q))
        total += distance[p]
        left.remove(p)
        for q in left:
            distance[q] = min(distance[q], abs(p[0] - q[0]) + abs(p[1] - q[1]))
    return total


def groups(points: list[tuple[int, int]], count: int) -> int:  # 2. the gap between the groups
    pairs = sorted((abs(a[0] - b[0]) + abs(a[1] - b[1]), a, b) for a, b in combinations(points, 2))
    group = {p: p for p in points}
    left = len(points)
    for length, a, b in pairs:
        if group[a] != group[b]:
            if left == count:
                return length  # this is the first road that we do not build
            old, left = group[a], left - 1
            group = {p: group[b] if g == old else g for p, g in group.items()}
    return 0


def safest(roads: dict[str, dict[str, float]], start: str, goal: str) -> float:  # 3. Dijkstra, with "times"
    heap, final = [(-1.0, start)], {}
    while heap:
        chance, place = heapq.heappop(heap)
        if place in final:
            continue
        final[place] = -chance
        for after, p in roads[place].items():
            heapq.heappush(heap, (chance * p, after))
    return final.get(goal, 0.0)


def switches(changes: list[int]) -> int:  # 4. a switch as a binary number: a 1 for each lamp that it changes
    kept: list[int] = []
    for lamps in changes:
        for other in kept:
            lamps = min(lamps, lamps ^ other)  # press the other one too, if that switches off its highest lamp
        if lamps:  # something is left that the others cannot do
            kept.append(lamps)
    return len(kept)


if __name__ == "__main__":
    points = [(0, 0), (2, 2), (3, 10), (5, 2), (7, 0)]
    print(cable(points))  # 20
    print(groups(points, 2))  # 9
    roads = {"A": {"B": 0.9, "C": 0.5}, "B": {"C": 0.8, "D": 0.6}, "C": {"D": 0.9}, "D": {}}
    print(round(safest(roads, "A", "D"), 3))  # 0.648
    print(switches([0b110, 0b011, 0b101, 0b1000]))  # 3
```

</details>
