---
title: Trees and Graphs Without Circles
kind: technique
description: In a tree, everybody answers for the part below them, and passes one small answer up. In a graph without circles, everybody waits for those before them. The second one is more than a family. It is what every page of this section has been about.
level: Intermediate
time: 50 min
prereqs:
  - /algorithms/dynamic-programming/finding-the-state/
  - /algorithms/graph/topological-sort/
next:
  - /algorithms/dynamic-programming/subsets/
---

## The problem

A company gives a party. Each person would bring a certain amount of fun, but nobody has any fun when their **direct boss** is there. So a person and their direct boss must not both be invited. Whom do you invite?

```text
                 Ada 5
             ┌─────┴─────┐
           Bo 9        Cy 2
          ┌──┴──┐        │
        Di 3   Ed 4    Fay 8
                         │
                       Gus 9
```

Invite the greatest fun first: Bo, Gus, and then only Cy is still possible. That makes 20. Invite every second level: also 20, for either half. The best is **21**, with Ada, Di, Ed and Gus. No simple pattern finds that.

## Building the idea

### Step 1: The parts do not know each other

Look at Bo's team and at Cy's team. No line leads from one to the other, except through Ada. So whoever Bo's team sends has no influence on Cy's team.

That is what makes trees pleasant. **Everything below a person is a problem of its own.** So let everybody answer for the part of the tree that hangs below them.

### Step 2: One answer is not enough

What does Ada have to hear from Bo? "The most fun in my team is 9" sounds good. But then Ada asks: "And are *you* in it? Because if I come, you must not."

As long as somebody has to ask back, the [note](/algorithms/dynamic-programming/finding-the-state/) is not finished. So everybody reports **two numbers**:

- the most fun in my team **without me**;
- the most fun in my team **with me**.

### Step 3: Two rules

- **With me:** then nobody directly below me can come. My own fun, plus their numbers *without*.
- **Without me:** then those below may come or not. For each of them, the larger of their two numbers.

### Step 4: From the bottom to the top

```text
            without                       with
Gus         0                             9
Fay         larger of (0, 9) = 9          8 + 0 = 8
Cy          larger of (9, 8) = 9          2 + 9 = 11
Di          0                             3
Ed          0                             4
Bo          3 + 4 = 7                     9 + 0 + 0 = 9
Ada         9 + 11 = 20                   5 + 7 + 9 = 21
```

Look at Cy and Ada. Cy's larger number is 11. But if Ada comes, only the 9 counts. Without the second number, Ada could not know that.

The recursion does this by itself: before Ada answers, Bo and Cy are asked. For the loop, make a list in which every boss stands before their team, and walk through it **backwards**.

You may have noticed that nobody writes anything into a notebook here. In a tree, only one line leads to each person, so nobody is ever asked twice. The two numbers are the table.

### Step 5: Who comes?

Now walk down from the top. Ada has 21 with and 20 without, and comes. Bo and Cy stay at home. Di, Ed and Fay are free to choose: Di and Ed come. Fay has 8 with and 9 without, and stays at home. So Gus comes.

### Step 6: Several ways to the same place

Now a building site. Each task takes some days, and some tasks have to wait for others.

```text
                 ┌──▶ order wood 8 ─────────────┐
     plan 3 ─────┤                              ├──▶ walls 4 ──▶ roof 3
                 └──▶ dig 2 ──▶ concrete 5 ─────┘
```

When is the roof finished at the earliest? `done(task)` is its own days, plus the *latest* of all tasks that it waits for.

```text
plan 3      wood 3 + 8 = 11      dig 3 + 2 = 5      concrete 5 + 5 = 10
walls 4 + the later of (11, 10) = 15      roof 15 + 3 = 18
```

This is no longer a tree. Two arrows leave the plan, and they meet again at the walls. So `done("plan")` is asked for twice, and now you *do* need a notebook. The loop needs an order in which every task comes after those that it waits for. That is a [topological order](/algorithms/graph/topological-sort/), and it exists exactly when the arrows never lead round in a circle.

The path that decides everything is plan, wood, walls, roof. If the wood comes one day earlier, the house is finished one day earlier. If you dig faster, nothing changes.

### Step 7: Look back at this section

A graph with arrows and without circles: now look at the earlier pages again.

| Page | The places | The arrows |
| --- | --- | --- |
| Coins | the amounts | put down one coin |
| Stalls | the first `n` stalls | leave one, or take one and jump |
| Bag | thing and free room | leave it, or take it |
| City, two texts | the crossings | right, down, diagonally |
| Barn | day and mode | wait, buy, sell |

**They were all this page.** A state is a place. A decision is an arrow. "Small before large", "from right to left", "short ranges first" are all topological orders.

Only one thing changes: which way you draw the arrows. With the coins, they lead from a question to the smaller ones that it *asks*. Then the loop runs against them. In the city, they lead to the place that comes *next*, and the loop runs along with them. Either will do, as long as every answer is ready before somebody needs it.

And if you ever cannot find an order, there is a circle in your arrows. Then it is not dynamic programming, but a job for [Dijkstra](/algorithms/graph/dijkstra/).

### Step 8: From every village at once

Seven villages are connected by roads of one kilometre each. Where should all of them meet, so that the *sum* of all ways is as short as possible?

```text
              0
            ┌─┴─┐
            1   2
          ┌─┴─┐ │
          3   4 5
              │
              6
```

For one village, a single walk through the tree is enough. For all of them, that would be seven walks, or a million walks for a million villages. **Two walks** do it.

The first one goes up, and looks for each village only at the part of the tree *below* it. Each village sends up two numbers: how many villages are in its part, and how long all ways to them are together. One level higher, each of these ways is one kilometre longer, so add the first number to the second. For village 0, this is already the full answer: 11.

The second one goes down. Suppose you know the answer for village 0, and move the meeting to village 1. The 4 villages in the part below 1 (1, 3, 4 and 6) have one kilometre *less*. The other 3 have one *more*. So 11 - 4 + 3 = **10**. And from there to the next one, in the same way.

This is called **rerooting**: solve it once for one root, and then only *correct* the answer while you walk.

### Step 9: Seen from another side

**Messages.** Imagine that every person in the tree is a small computer that knows only its neighbours. It waits until everybody below has sent a message, combines them, and sends *one* message up. Nobody sees the whole tree. Every tree problem is solved when you know two things: what is in the message, and how several messages are combined.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The party | The building site |
| --- | --- | --- |
| Question | the most fun in the team of a person, *with* and *without* them | `done(task)`: the earliest day on which it is finished |
| Choices | this person comes, or not | none: wait for all |
| Rule | with: own + all *without*. Without: the larger one of each | own days + the latest of those before |
| Stop | nobody below: 0 and own fun | nothing to wait for: own days |
| Order | from the bottom to the top | topological |
| Answer | the larger number at the top | the largest of all |
| Cost | `O(people)` | `O(tasks + arrows)` |

</div>

## What people get wrong

- **"One number for each node."** Then the parent has to ask back. The usual second question is "and are you in it yourself?"
- **"The most fun first."** Bo's 9 costs the 3, the 4 and the 5.
- **"I need a notebook."** Not in a tree. In a graph without circles, you do, or everything is worked out again on each path.
- **"My tree has no top."** Then take any node as the top. From each node, go on to all neighbours except the one you came from.
- **"The longest way in a tree goes through the root."** It may lie completely in one part. Every node asks: how long is the longest way that has its highest point at *me*?
- **"The same works in any graph."** With circles, two nodes would wait for each other for ever. For friendships that go in all directions, the party becomes a truly hard problem.

## Try it yourself

{% include viz.html type="tree-dp" %}

1. Before each step, work out both numbers yourself.
2. At which person would one single number have gone wrong?
3. Give Bo 20 fun. Who comes now?
4. Give Ada 0 fun. Is Ada still invited?

## In code

The party. The recursion returns the pair. The loop walks through the list backwards.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Tree = dict[str, list[str]]  # who are the direct reports of this person?


def recursive(reports: Tree, fun: dict[str, int], boss: str) -> tuple[int, int]:
    """The most fun in this team: (without its boss, with its boss)."""
    without, with_boss = 0, fun[boss]
    for person in reports[boss]:
        their_without, their_with = recursive(reports, fun, person)
        without += max(their_without, their_with)  # they may come, or not
        with_boss += their_without  # their boss is here, so they stay at home
    return without, with_boss


def iterative(reports: Tree, fun: dict[str, int], root: str) -> dict[str, tuple[int, int]]:
    order = [root]
    for person in order:  # the list grows while we walk along it
        order.extend(reports[person])
    best = {}
    for boss in reversed(order):  # everybody comes before their boss
        team = [best[person] for person in reports[boss]]
        best[boss] = (sum(map(max, team)), fun[boss] + sum(without for without, _ in team))
    return best


def guests(reports: Tree, best: dict[str, tuple[int, int]], root: str) -> list[str]:
    invited, waiting = [], [(root, True)]
    while waiting:
        person, may_come = waiting.pop()
        without, with_them = best[person]
        comes = may_come and with_them > without
        if comes:
            invited.append(person)
        waiting += [(report, not comes) for report in reports[person]]
    return sorted(invited)


if __name__ == "__main__":
    reports = {"Ada": ["Bo", "Cy"], "Bo": ["Di", "Ed"], "Cy": ["Fay"], "Di": [], "Ed": [], "Fay": ["Gus"], "Gus": []}
    fun = {"Ada": 5, "Bo": 9, "Cy": 2, "Di": 3, "Ed": 4, "Fay": 8, "Gus": 9}
    best = iterative(reports, fun, "Ada")
    assert best["Ada"] == recursive(reports, fun, "Ada")
    for person, (without, with_them) in sorted(best.items()):
        print(f"{person:3} without: {without:2}, with: {with_them:2}")
    print(max(best["Ada"]), "fun:", *guests(reports, best, "Ada"))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The team as numbers: reports[p] are the direct reports of person p.
type Tree = Vec<Vec<usize>>;

/// The most fun in this team: (without its boss, with its boss).
fn recursive(reports: &Tree, fun: &[u32], boss: usize) -> (u32, u32) {
    let (mut without, mut with_boss) = (0, fun[boss]);
    for &person in &reports[boss] {
        let (their_without, their_with) = recursive(reports, fun, person);
        without += their_without.max(their_with); // they may come, or not
        with_boss += their_without; // their boss is here, so they stay at home
    }
    (without, with_boss)
}

fn iterative(reports: &Tree, fun: &[u32], root: usize) -> Vec<(u32, u32)> {
    let mut order = vec![root];
    let mut next = 0;
    while next < order.len() {
        order.extend(&reports[order[next]]); // the list grows while we walk along it
        next += 1;
    }
    let mut best = vec![(0, 0); fun.len()];
    for &boss in order.iter().rev() {
        // everybody comes before their boss
        let team = reports[boss].iter().map(|&person| best[person]);
        let without = team.clone().map(|(a, b): (u32, u32)| a.max(b)).sum();
        best[boss] = (without, fun[boss] + team.map(|(a, _)| a).sum::<u32>());
    }
    best
}

fn guests(reports: &Tree, best: &[(u32, u32)], root: usize) -> Vec<usize> {
    let (mut invited, mut waiting) = (vec![], vec![(root, true)]);
    while let Some((person, may_come)) = waiting.pop() {
        let (without, with_them) = best[person];
        let comes = may_come && with_them > without;
        if comes {
            invited.push(person);
        }
        waiting.extend(reports[person].iter().map(|&report| (report, !comes)));
    }
    invited.sort();
    invited
}

fn main() {
    let names = ["Ada", "Bo", "Cy", "Di", "Ed", "Fay", "Gus"];
    let reports = vec![
        vec![1, 2],
        vec![3, 4],
        vec![5],
        vec![],
        vec![],
        vec![6],
        vec![],
    ];
    let fun = [5, 9, 2, 3, 4, 8, 9];
    let best = iterative(&reports, &fun, 0);
    assert_eq!(best[0], recursive(&reports, &fun, 0));
    for (name, (without, with_them)) in names.iter().zip(&best) {
        println!("{name:3} without: {without:2}, with: {with_them:2}");
    }
    let invited = guests(&reports, &best, 0);
    let invited: Vec<&str> = invited.iter().map(|&p| names[p]).collect();
    println!("{} fun: {}", best[0].0.max(best[0].1), invited.join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"fmt"
	"slices"
	"strings"
)

// The team as numbers: reports[p] are the direct reports of person p.
type tree [][]int

type fun struct{ without, with int }

// recursive: the most fun in this team, without its boss and with its boss.
func recursive(reports tree, points []int, boss int) fun {
	best := fun{0, points[boss]}
	for _, person := range reports[boss] {
		theirs := recursive(reports, points, person)
		best.without += max(theirs.without, theirs.with) // they may come, or not
		best.with += theirs.without                      // their boss is here, so they stay at home
	}
	return best
}

func iterative(reports tree, points []int, root int) []fun {
	order := []int{root}
	for i := 0; i < len(order); i++ { // the list grows while we walk along it
		order = append(order, reports[order[i]]...)
	}
	best := make([]fun, len(points))
	for _, boss := range slices.Backward(order) { // everybody comes before their boss
		best[boss].with = points[boss]
		for _, person := range reports[boss] {
			best[boss].without += max(best[person].without, best[person].with)
			best[boss].with += best[person].without
		}
	}
	return best
}

func guests(reports tree, best []fun, person int, mayCome bool) (invited []int) {
	comes := mayCome && best[person].with > best[person].without
	if comes {
		invited = append(invited, person)
	}
	for _, report := range reports[person] {
		invited = append(invited, guests(reports, best, report, !comes)...)
	}
	return invited
}

func main() {
	names := []string{"Ada", "Bo", "Cy", "Di", "Ed", "Fay", "Gus"}
	reports := tree{{1, 2}, {3, 4}, {5}, {}, {}, {6}, {}}
	points := []int{5, 9, 2, 3, 4, 8, 9}
	best := iterative(reports, points, 0)
	if best[0] != recursive(reports, points, 0) {
		panic("they disagree")
	}
	for p, name := range names {
		fmt.Printf("%-3s without: %2d, with: %2d\n", name, best[p].without, best[p].with)
	}
	invited := guests(reports, best, 0, true)
	slices.Sort(invited)
	var who []string
	for _, p := range invited {
		who = append(who, names[p])
	}
	fmt.Println(max(best[0].without, best[0].with), "fun:", strings.Join(who, " "))
}
```

{% endraw %}

</div>
</div>

```text
Ada without: 20, with: 21
Bo  without:  7, with:  9
Cy  without:  9, with: 11
Di  without:  0, with:  3
Ed  without:  0, with:  4
Fay without:  9, with:  8
Gus without:  0, with:  9
21 fun: Ada Di Ed Gus
```

## Put it to work

### The path that decides

Every plan for a building, a film or a software release contains this program. It is called the **critical path**.

When a task is finished, the loop has to tell everybody who is waiting for it. So it turns the arrows round once, at the beginning. If you searched through all tasks each time instead, twice as many tasks would take four times as long.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(days: dict[str, int], needs: dict[str, list[str]]) -> int:
    @cache
    def done(task: str) -> int:  # the earliest day on which this task is finished
        return days[task] + max((done(before) for before in needs[task]), default=0)

    return max(done(task) for task in days)


def iterative(days: dict[str, int], needs: dict[str, list[str]]) -> tuple[int, list[str]]:
    needed_by: dict[str, list[str]] = {task: [] for task in days}  # the arrows, turned round
    for task, before in needs.items():
        for other in before:
            needed_by[other].append(task)
    open_needs = {task: len(before) for task, before in needs.items()}
    ready = [task for task in days if open_needs[task] == 0]
    done, waited_for = {}, {}
    for task in ready:  # the list grows: a topological order
        waited_for[task] = max(needs[task], key=lambda before: done[before], default=None)
        done[task] = days[task] + (done[waited_for[task]] if waited_for[task] else 0)
        for other in needed_by[task]:
            open_needs[other] -= 1
            if open_needs[other] == 0:
                ready.append(other)
    task, path = max(done, key=lambda t: done[t]), []
    while task:
        path.append(task)
        task = waited_for[task]
    return max(done.values()), path[::-1]


if __name__ == "__main__":
    days = {"plan": 3, "order wood": 8, "dig": 2, "concrete": 5, "walls": 4, "roof": 3}
    needs = {"plan": [], "order wood": ["plan"], "dig": ["plan"], "concrete": ["dig"], "walls": ["order wood", "concrete"], "roof": ["walls"]}
    total, path = iterative(days, needs)
    assert total == recursive(days, needs)
    print(total, "days:", " > ".join(path))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// A task: its name, how many days it takes, and which tasks have to be done before it.
type Task = (&'static str, u32, Vec<usize>);

/// The earliest day on which this task is finished.
fn done(tasks: &[Task], task: usize, known: &mut [Option<u32>]) -> u32 {
    if let Some(answer) = known[task] {
        return answer;
    }
    let mut start = 0;
    for &before in &tasks[task].2 {
        start = start.max(done(tasks, before, known));
    }
    known[task] = Some(start + tasks[task].1);
    start + tasks[task].1
}

fn recursive(tasks: &[Task]) -> u32 {
    let known = &mut vec![None; tasks.len()];
    (0..tasks.len())
        .map(|task| done(tasks, task, known))
        .max()
        .unwrap()
}

fn iterative(tasks: &[Task]) -> (u32, Vec<&'static str>) {
    let mut needed_by = vec![vec![]; tasks.len()]; // the arrows, turned round
    for (task, (_, _, needs)) in tasks.iter().enumerate() {
        for &before in needs {
            needed_by[before].push(task);
        }
    }
    let mut open_needs: Vec<usize> = tasks.iter().map(|task| task.2.len()).collect();
    let mut ready: Vec<usize> = (0..tasks.len()).filter(|&t| open_needs[t] == 0).collect();
    let mut done = vec![0; tasks.len()];
    let mut waited_for = vec![None; tasks.len()];
    let mut next = 0;
    while next < ready.len() {
        let task = ready[next]; // the list grows: a topological order
        next += 1;
        waited_for[task] = tasks[task]
            .2
            .iter()
            .copied()
            .max_by_key(|&before| done[before]);
        done[task] = tasks[task].1 + waited_for[task].map_or(0, |before| done[before]);
        for &other in &needed_by[task] {
            open_needs[other] -= 1;
            if open_needs[other] == 0 {
                ready.push(other);
            }
        }
    }
    let mut at = (0..tasks.len()).max_by_key(|&task| done[task]);
    let total = done[at.unwrap()];
    let mut path = vec![];
    while let Some(task) = at {
        path.push(tasks[task].0);
        at = waited_for[task];
    }
    path.reverse();
    (total, path)
}

fn main() {
    let tasks = [
        ("plan", 3, vec![]),
        ("order wood", 8, vec![0]),
        ("dig", 2, vec![0]),
        ("concrete", 5, vec![2]),
        ("walls", 4, vec![1, 3]),
        ("roof", 3, vec![4]),
    ];
    let (total, path) = iterative(&tasks);
    assert_eq!(total, recursive(&tasks));
    println!("{total} days: {}", path.join(" > "));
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

type task struct {
	name  string
	days  int
	needs []int // these tasks have to be done before it
}

func recursive(tasks []task) (total int) {
	known := map[int]int{}
	var done func(t int) int // the earliest day on which this task is finished
	done = func(t int) int {
		if answer, ok := known[t]; ok {
			return answer
		}
		start := 0
		for _, before := range tasks[t].needs {
			start = max(start, done(before))
		}
		known[t] = start + tasks[t].days
		return known[t]
	}
	for t := range tasks {
		total = max(total, done(t))
	}
	return total
}

func iterative(tasks []task) (int, []string) {
	openNeeds, done, waitedFor := make([]int, len(tasks)), make([]int, len(tasks)), make([]int, len(tasks))
	neededBy := make([][]int, len(tasks)) // the arrows, turned round
	var ready []int
	for t := range tasks {
		for _, before := range tasks[t].needs {
			neededBy[before] = append(neededBy[before], t)
		}
		openNeeds[t] = len(tasks[t].needs)
		if openNeeds[t] == 0 {
			ready = append(ready, t)
		}
	}
	for i := 0; i < len(ready); i++ { // the list grows: a topological order
		t := ready[i]
		waitedFor[t] = -1
		for _, before := range tasks[t].needs {
			if waitedFor[t] == -1 || done[before] > done[waitedFor[t]] {
				waitedFor[t] = before
			}
		}
		done[t] = tasks[t].days
		if waitedFor[t] != -1 {
			done[t] += done[waitedFor[t]]
		}
		for _, other := range neededBy[t] {
			openNeeds[other]--
			if openNeeds[other] == 0 {
				ready = append(ready, other)
			}
		}
	}
	total := slices.Max(done)
	var path []string
	for t := slices.Index(done, total); t != -1; t = waitedFor[t] {
		path = append(path, tasks[t].name)
	}
	slices.Reverse(path)
	return total, path
}

func main() {
	tasks := []task{
		{"plan", 3, nil},
		{"order wood", 8, []int{0}},
		{"dig", 2, []int{0}},
		{"concrete", 5, []int{2}},
		{"walls", 4, []int{1, 3}},
		{"roof", 3, []int{4}},
	}
	total, path := iterative(tasks)
	if total != recursive(tasks) {
		panic("they disagree")
	}
	fmt.Println(total, "days:", strings.Join(path, " > "))
}
```

</div>
</div>

```text
18 days: plan > order wood > walls > roof
```

### A good place to meet

Two walks, and the slow version as the judge.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


def all_totals(roads: list[list[int]]) -> list[int]:
    """For every village: the sum of the distances to all others. Two walks, O(n)."""
    n = len(roads)
    order, parent = [0], [-1] * n
    for v in order:
        for w in roads[v]:
            if w != parent[v]:
                parent[w] = v
                order.append(w)
    size, total = [1] * n, [0] * n
    for v in reversed(order[1:]):  # first walk, upwards: only what lies below
        size[parent[v]] += size[v]
        total[parent[v]] += total[v] + size[v]
    for v in order[1:]:  # second walk, downwards: the answer of the parent, corrected
        total[v] = total[parent[v]] - size[v] + (n - size[v])
    return total


def one_by_one(roads: list[list[int]], start: int) -> int:
    far, queue = {start: 0}, deque([start])
    while queue:
        v = queue.popleft()
        for w in roads[v]:
            if w not in far:
                far[w] = far[v] + 1
                queue.append(w)
    return sum(far.values())


if __name__ == "__main__":
    roads = [[1, 2], [0, 3, 4], [0, 5], [1], [1, 6], [2], [4]]
    totals = all_totals(roads)
    assert totals == [one_by_one(roads, v) for v in range(7)]
    print("sums of distances:", *totals)
    print("meet in village", totals.index(min(totals)))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

/// For every village: the sum of the distances to all others. Two walks, O(n).
fn all_totals(roads: &[Vec<usize>]) -> Vec<usize> {
    let n = roads.len();
    let (mut order, mut parent, mut next) = (vec![0], vec![usize::MAX; n], 0);
    while next < order.len() {
        let v = order[next];
        next += 1;
        for &w in &roads[v] {
            if w != parent[v] {
                parent[w] = v;
                order.push(w);
            }
        }
    }
    let (mut size, mut total) = (vec![1; n], vec![0; n]);
    for &v in order[1..].iter().rev() {
        // first walk, upwards: only what lies below
        size[parent[v]] += size[v];
        total[parent[v]] += total[v] + size[v];
    }
    for &v in &order[1..] {
        // second walk, downwards: the answer of the parent, corrected
        total[v] = total[parent[v]] - size[v] + (n - size[v]);
    }
    total
}

fn one_by_one(roads: &[Vec<usize>], start: usize) -> usize {
    let mut far = vec![None; roads.len()];
    far[start] = Some(0);
    let mut queue = VecDeque::from([(start, 0)]);
    while let Some((v, distance)) = queue.pop_front() {
        for &w in &roads[v] {
            if far[w].is_none() {
                far[w] = Some(distance + 1);
                queue.push_back((w, distance + 1));
            }
        }
    }
    far.into_iter().flatten().sum()
}

fn main() {
    let roads: Vec<Vec<usize>> = vec![
        vec![1, 2],
        vec![0, 3, 4],
        vec![0, 5],
        vec![1],
        vec![1, 6],
        vec![2],
        vec![4],
    ];
    let totals = all_totals(&roads);
    let slow: Vec<usize> = (0..7).map(|v| one_by_one(&roads, v)).collect();
    assert_eq!(totals, slow);
    let words: Vec<String> = totals.iter().map(|t| t.to_string()).collect();
    println!("sums of distances: {}", words.join(" "));
    let best = (0..7).min_by_key(|&v| totals[v]).unwrap();
    println!("meet in village {best}");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"fmt"
	"slices"
	"strings"
)

// allTotals gives for every village the sum of the distances to all others. Two walks, O(n).
func allTotals(roads [][]int) []int {
	n := len(roads)
	order, parent := []int{0}, slices.Repeat([]int{-1}, n)
	for i := 0; i < len(order); i++ {
		v := order[i]
		for _, w := range roads[v] {
			if w != parent[v] {
				parent[w] = v
				order = append(order, w)
			}
		}
	}
	size, total := slices.Repeat([]int{1}, n), make([]int, n)
	for _, v := range slices.Backward(order[1:]) { // first walk, upwards: only what lies below
		size[parent[v]] += size[v]
		total[parent[v]] += total[v] + size[v]
	}
	for _, v := range order[1:] { // second walk, downwards: the answer of the parent, corrected
		total[v] = total[parent[v]] - size[v] + (n - size[v])
	}
	return total
}

func oneByOne(roads [][]int, start int) (sum int) {
	far, queue := map[int]int{start: 0}, []int{start}
	for i := 0; i < len(queue); i++ {
		v := queue[i]
		sum += far[v]
		for _, w := range roads[v] {
			if _, seen := far[w]; !seen {
				far[w] = far[v] + 1
				queue = append(queue, w)
			}
		}
	}
	return sum
}

func main() {
	roads := [][]int{{1, 2}, {0, 3, 4}, {0, 5}, {1}, {1, 6}, {2}, {4}}
	totals := allTotals(roads)
	for v := range roads {
		if totals[v] != oneByOne(roads, v) {
			panic("they disagree")
		}
	}
	fmt.Println("sums of distances:", strings.Trim(fmt.Sprint(totals), "[]"))
	fmt.Println("meet in village", slices.Index(totals, slices.Min(totals)))
}
```

{% endraw %}

</div>
</div>

```text
sums of distances: 11 10 14 15 13 19 18
meet in village 1
```

## How to recognise it

- **A tree is given,** or something that is one: a family, folders, a company, a menu, brackets inside brackets.
- **Arrows that never lead back:** tasks that wait for others, versions, courses with requirements, going only downhill.
- **The question is about the whole,** but it can be put together from the parts below.

Then ask: what does a parent have to know from a child? Usual answers are "with me or without me", "how deep", "how many", or a whole row, "the best with 0, 1, 2 … of them".

## Check yourself

<details class="check">
<summary>Fay reports 9 without and 8 with. Which of the two numbers does Cy use?</summary>
<p>Both. If Cy comes, Fay may not, so 9. If Cy stays at home, the larger one, which is 9 too.</p>
</details>

<details class="check">
<summary>The concrete needs 7 days instead of 5. When is the roof finished, and which path decides now?</summary>
<p>The concrete is finished on day 12, later than the wood on day 11. So walls 16, roof 19. Now the path is plan, dig, concrete, walls, roof.</p>
</details>

<details class="check">
<summary>From village 1, the sum is 10. What is it for village 4, which has one village below it?</summary>
<p>2 villages come closer (4 and 6), and 5 get further away. 10 - 2 + 5 = 13.</p>
</details>

<details class="check">
<summary>What is the topological order in the bag problem?</summary>
<p>Thing by thing. All arrows lead from one row to the next, and none within a row. That is why the order inside a row does not matter.</p>
</details>

<details class="check">
<summary>Somebody says: “My recursion never ends, it asks A, then B, then A again.” What does that mean?</summary>
<p>There is a circle. Either the state has forgotten something, such as how many steps are left, or it is a shortest way problem and not dynamic programming.</p>
</details>

## Practice

1. **The longest way.** How far apart are the two villages with the greatest distance between them, in the tree of Step 8? (5)
2. **Street lamps.** Every road of that tree has to be lit by a lamp in at least one of its two villages. How few lamps are enough? (3)
3. **How many ways?** One-way streets lead from a to b and c, from b to c and d, and from c to d. How many ways are there from a to d? (3)
4. **The longest slope.** You ski from field to field, always to a lower one directly above, below, left or right. These are the heights, row by row: `9 9 4`, `6 6 8`, `2 1 1`. How many fields can you visit? (4)
5. **Courses.** Take the tree of Step 8 once more. Now its nodes 0 to 6 are courses, worth 1, 2, 6, 9, 1, 3 and 8 points. To take a course, you need the one above it. What are the best four courses worth? (18)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Each village reports how deep it goes below it. The two deepest arms meet somewhere.</p>
<p><strong>2.</strong> With a lamp, or without. If I have none, all of my neighbours below need one.</p>
<p><strong>3.</strong> A sum instead of a maximum.</p>
<p><strong>4.</strong> No topological order is given. Then let the recursion find it.</p>
<p><strong>5.</strong> The message is a whole row: the best with 0, 1, 2 … courses. To combine two rows, try every split: <code>a</code> courses from the one, and <code>b</code> from the other.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache
from math import inf

TREE = {0: [1, 2], 1: [3, 4], 2: [5], 3: [], 4: [6], 5: [], 6: []}


def longest_way(tree: dict[int, list[int]], v: int = 0) -> tuple[int, int]:  # 1.
    """(the deepest way down from v, the longest way anywhere below v), counted in edges."""
    down, best = 0, 0
    for child in tree[v]:
        child_down, child_best = longest_way(tree, child)
        best = max(best, child_best, down + child_down + 1)  # two arms meet in v
        down = max(down, child_down + 1)
    return down, best


def lamps(tree: dict[int, list[int]], v: int = 0) -> tuple[int, int]:  # 2. (dark, lit)
    dark, lit = 0, 1
    for child in tree[v]:
        child_dark, child_lit = lamps(tree, child)
        dark += child_lit  # nobody else can light this street
        lit += min(child_dark, child_lit)
    return dark, lit


def ways(streets: dict[str, list[str]], start: str, end: str) -> int:  # 3. a sum on a DAG
    @cache
    def count(at: str) -> int:
        return 1 if at == end else sum(count(to) for to in streets.get(at, []))

    return count(start)


def longest_slope(height: list[list[int]]) -> int:  # 4. always downhill, so there is no circle
    @cache
    def down(r: int, c: int) -> int:
        around = [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
        inside = [(y, x) for y, x in around if 0 <= y < len(height) and 0 <= x < len(height[0])]
        return 1 + max((down(y, x) for y, x in inside if height[y][x] < height[r][c]), default=0)

    return max(down(r, c) for r in range(len(height)) for c in range(len(height[0])))


def courses(tree: dict[int, list[int]], worth: list[int], k: int) -> float:  # 5. a bag on a tree
    """Take exactly k. A course needs the one above it."""

    def best(v: int) -> list[float]:  # best[n]: exactly n courses from the part below v
        row = [0, worth[v]]
        for child in tree[v]:
            more = best(child)
            new = [-inf] * (len(row) + len(more) - 1)
            for a, x in enumerate(row):
                for b, y in enumerate(more):
                    if a > 0 or b == 0:  # nothing from below without v
                        new[a + b] = max(new[a + b], x + y)
            row = new
        return row

    return best(0)[k]


if __name__ == "__main__":
    print(longest_way(TREE)[1], min(lamps(TREE)))  # 5 3
    print(ways({"a": ["b", "c"], "b": ["c", "d"], "c": ["d"]}, "a", "d"))  # 3
    print(longest_slope([[9, 9, 4], [6, 6, 8], [2, 1, 1]]))  # 4
    print(courses(TREE, [1, 2, 6, 9, 1, 3, 8], 4))  # 18
```

</details>
