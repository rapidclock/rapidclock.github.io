---
title: Good Enough
kind: technique
description: For some problems, no rule is always right, and the exact answer would take 36 years. Then a wrong rule may be the best thing you have, if you can say how wrong it is at worst. And you can, without knowing the right answer.
level: Advanced
time: 45 min
prereqs:
  - /algorithms/greedy/proving/
  - /algorithms/dynamic-programming/subsets/
next:
  - /algorithms/greedy/which-one/
---

## The problem

For a village festival, you need people who can cook, drive, sing, swim, paint and sew. Five teams have applied. A team comes as a whole, or not at all.

| Team | Can |
| --- | --- |
| Reds | cook, drive, sing |
| Blues | swim, paint, sew |
| Greens | cook, drive, swim, paint |
| Whites | sing, swim |
| Blacks | sing, cook |

You want all six skills, with as few teams as possible.

The obvious rule: **always the team that brings the most of what is still missing.** That is the Greens, with four. Then somebody for singing, and somebody for sewing. **Three** teams.

But the Reds and the Blues alone have everything. **Two** teams. The rule is wrong.

Then try all choices. With 5 teams, there are 32. With 60 teams, there are so many that a computer that checks a billion per second needs 36 years. And here comes the bad news: for this problem, *nobody* knows a method that is always right and always fast.

## Building the idea

### Step 1: Know when to stop looking

There are many hundreds of such problems. Sharing out jobs fairly, packing boxes, planning a round trip. All of them are called **NP-hard**. In plain words: whoever finds a fast and exact method for one of them has one for all of them. Thousands of people have been looking for more than fifty years.

You will not find it this afternoon. So you have three ways out.

1. **It is small.** With up to about 20 things, take [subsets](/algorithms/dynamic-programming/subsets/). That is exact.
2. **One of the numbers is small.** Then a table over this number may help, as with the [knapsack](/algorithms/dynamic-programming/knapsack/). That is exact, too.
3. **Neither.** Then take a good rule, and find out *how wrong it can be at worst*.

This page is about the third one.

### Step 2: How bad can it get?

Look for the worst case, just as somebody would who wants to annoy you. Take two rows of 7 seats each, and all 14 have to be covered. Two offers cover one row each. That would be the solution. Now the traps:

```text
row 1    ■ ■ ■ ■ │ ■ ■ │ ■             offer A: row 1, 7 seats
row 2    ■ ■ ■ ■ │ ■ ■ │ ■             offer B: row 2, 7 seats
         ────────┴─────┴───
          8 seats   4     2            and these three across both rows
```

The block with 8 seats brings one more than a row, so greedy takes it. Now 6 are missing. A row still brings 3, the next block 4. And so on. Greedy takes **three** offers, and two would be enough.

With 30 seats, greedy takes four, and with 254 seats seven. The best is always two. So it gets worse and worse. But look how *slowly*. The number of seats has to double before greedy makes one more mistake.

### Step 3: Why it cannot get any worse

Suppose the best solution needs **two** offers. You do not know them. But you know this: together, those two cover everything, so they also cover everything that is still *missing*. Then one of the two covers at least **half** of what is missing.

Greedy takes the largest one. So greedy, too, gets at least half. Every time.

```text
254 seats missing, then at most   127   63   31   15   7   3   1   0
```

After at most 8 steps, everything is covered. It took 7. If the best solution needs three offers, at least a third disappears every time, and so on.

**You did not have to know the best solution for this.** It was enough that there is one. And it has been proved that no fast method does essentially better than this simple rule, unless all the hard problems turn out to be easy after all ([Dinur and Steurer](https://arxiv.org/abs/1305.1979), 2014).

### Step 4: Three machines

The second example. Seven jobs take 1, 1, 1, 1, 1, 1 and 3 hours. Three machines are there. When is everything finished?

The rule: **give the next job to the machine that is free first.** With the jobs in this order, all three machines are busy until hour 2. Then comes the long one, and it ends in hour **5**. The best would be **3**: the long one alone on one machine, and three short ones on each of the others.

How bad can that get? Never worse than **twice** the best. The proof needs only the job that ends *last*.

- When it began, all the machines were busy. Otherwise it would have begun earlier. So until then, no machine had a break, and even the best plan needs at least that long.
- The job itself takes some time. Even the best plan has to do it, so it needs at least that long.

Both pieces are at most as long as the best plan. Together, that is at most twice as much.

And if you put the **longest jobs first**, it is at most a third more than the best. Then the job that ends last is a short one. (Both results are from Ronald Graham, the [second one](https://doi.org/10.1137/0117039) from 1969.) In 500 random tries, longest first was exactly right 323 times. The worst was 20 hours instead of 17.

### Step 5: The floor

How do you compare yourself with a best solution that you do not know? You look for a **floor**: a number that *no* solution can get below, and that is easy to calculate. (It is the same idea as the *ceiling* on the page [Why a Rule Always Works](/algorithms/greedy/proving/), a limit that nobody can beat. Here, you want small numbers, so it lies below you.)

| Problem | A floor for the best solution |
| --- | --- |
| Jobs on machines | the longest job, and all hours together divided by the machines |
| Things in boxes | all sizes together, divided by the size of a box |
| Teams for skills | all skills, divided by the skills of the largest team |
| Shortest round trip | the [cheapest network](/algorithms/graph/minimum-spanning-tree/) that connects all places |

That is useful in everyday work, and not only for proofs. Suppose your plan for 4 machines takes 21 hours, and all jobs together take 80. Nobody can do it in less than 20. So you are **at most one hour** away from the best plan, and you know that without having seen it.

### Step 6: Some rules have no guarantee

The [bag](/algorithms/dynamic-programming/knapsack/) once more, with the most euros per kilo first. It carries 10 kg. A ring has 1 kg and is worth 3 euros, and a vase has 10 kg and is worth 20.

The ring has the better value per kilo. So it goes in, and the vase does not fit any more. You get 3 instead of 20. Make the vase *and* the bag a hundred times larger, and it becomes 3 instead of 2,000. This rule can be wrong *without any limit*, even though it is often good.

One line repairs it: **at the end, compare with the most valuable single thing that fits into the empty bag**, and take the better one of the two. Now you always have at least half. For if you were allowed to cut things, greedy would be perfect: it would take what it has, and a piece of the first thing that does not fit. Nobody can do better than these two together. So one of the two is worth at least half of it.

### Step 7: A good start for the exact answer

Suppose that you do want the exact answer, and try everything. Then begin with greedy. Now you have a number to beat. As soon as a plan in the making is no better than this number, you can stop with it, and forget everything that would have come after it.

`best` in the second program does that. It starts with the plan of the simple rule, and only looks for something better. The better the start, the more it can skip.

### Step 8: Seen from another side

**You against an opponent.** You publish your rule. The opponent reads it, and then builds the input that hurts you most. A guarantee says: even *this* person cannot get you above twice the best.

Real life is mostly not an opponent. There, the simple rule is often exactly right, or very close. But as soon as somebody profits from your mistakes, think of the opponent.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | Teams for skills | Jobs on machines |
| --- | --- | --- |
| Rule | the team that brings the most of what is missing | the longest job first, to the machine that is free first |
| Always right? | no | no |
| How wrong at worst | grows with the logarithm: 1,000 skills, at most about 7 times | at most a third more |
| Why not worse | if `k` teams are enough, one of them brings at least `1/k` of what is missing | when the last job began, all machines were busy |
| Cost | every team once for each choice | `O(n log n)` |

</div>

## What people get wrong

- **"On my examples, it was always right."** That is no guarantee. The traps exist, and Step 2 shows how to build them.
- **"NP-hard means that it cannot be solved."** It can. With 15 jobs, you have the exact answer in less than a second. It only gets very expensive when there are more.
- **"It sounds like a hard problem, so it is one."** Look at what is special in yours. If each team covers a *range* on a line, it is the [shop without gaps](/algorithms/greedy/intervals-and-reach/), and there is a perfect rule.
- **"I fill the first box as full as possible, then the next one."** That is a greedy rule as well, and it is not safe either. Take boxes for 10 kg, and things of 2, 2, 2, 4, 5, 7, 7 and 7 kg. The first box gets 2 + 2 + 2 + 4, which is perfectly full. After that, the 5 and each 7 need a box of their own: five boxes. But 7 + 2 three times and 5 + 4 are only four.
- **"Twice the best means that it is always twice as bad."** No, *at most* twice. Mostly, it is much better.
- **"I will put a bit of randomness in, and take the best of a hundred tries."** Not a bad idea at all. But it does not give you a guarantee. The floor does.

## Try it yourself

{% include viz.html type="set-cover" %}

1. Before every choice, compare: how many does a row bring now, and how many the next block?
2. Choose 14, then 30, then 62 seats. How does the number of offers grow?
3. Suppose there was a rule "if two are equal, take the row". Would that help?
4. How would you have to change the largest block so that greedy gets it right?

## In code

The festival first, then the trap in five sizes. `fewest` is the judge that tries all choices.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import combinations


def largest_first(teams: dict[str, set[str]], needed: set[str]) -> list[str]:
    chosen, missing = [], set(needed)
    while missing:
        team = max(sorted(teams), key=lambda name: len(teams[name] & missing))
        if not teams[team] & missing:
            break  # nobody has what is still missing
        chosen.append(team)
        missing -= teams[team]
    return chosen


def fewest(teams: dict[str, set[str]], needed: set[str]) -> list[str]:
    """All single teams, all pairs, all threes, and so on: up to 2 ** n choices."""
    for count in range(len(teams) + 1):
        for choice in combinations(sorted(teams), count):
            if needed <= set().union(*(teams[name] for name in choice)):
                return list(choice)
    return []


def trap(size: int) -> dict[str, set[str]]:
    """Two rows of seats. "top" and "low" cover them, but each bait looks a little larger."""
    width = 2 ** size - 1
    teams = {"top": {f"t{i}" for i in range(width)}, "low": {f"l{i}" for i in range(width)}}
    start = 0
    for bait in range(size):
        part = range(start, start + 2 ** (size - 1 - bait))
        teams[f"bait{bait + 1}"] = {f"{row}{i}" for row in "tl" for i in part}
        start = part.stop
    return teams


if __name__ == "__main__":
    skills = set("cook drive sing swim paint sew".split())
    teams = {
        "Reds": {"cook", "drive", "sing"},
        "Blues": {"swim", "paint", "sew"},
        "Greens": {"cook", "drive", "swim", "paint"},
        "Whites": {"sing", "swim"},
        "Blacks": {"sing", "cook"},
    }
    print("largest first:", *largest_first(teams, skills))
    print("fewest:       ", *fewest(teams, skills))
    for size in range(3, 8):
        teams = trap(size)
        seats = teams["top"] | teams["low"]
        print(f"trap with {len(seats)} seats: greedy {len(largest_first(teams, seats))}, best {len(fewest(teams, seats))}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeMap, BTreeSet};

type Set = BTreeSet<String>;
type Teams = BTreeMap<String, Set>; // sorted by name

fn largest_first(teams: &Teams, needed: &Set) -> Vec<String> {
    let (mut chosen, mut missing) = (vec![], needed.clone());
    while !missing.is_empty() {
        let mut most = (0, "");
        for (name, skills) in teams {
            let covered = skills.intersection(&missing).count();
            if covered > most.0 {
                most = (covered, name);
            }
        }
        if most.0 == 0 {
            break; // nobody has what is still missing
        }
        chosen.push(most.1.to_string());
        missing = &missing - &teams[most.1];
    }
    chosen
}

/// Can `count` of these teams cover what is missing?
fn choose(teams: &[(&String, &Set)], missing: &Set, count: usize) -> Option<Vec<String>> {
    if missing.is_empty() {
        return Some(vec![]);
    }
    if count == 0 {
        return None;
    }
    teams.iter().enumerate().find_map(|(i, (name, skills))| {
        let mut rest = choose(&teams[i + 1..], &(missing - skills), count - 1)?;
        rest.insert(0, name.to_string());
        Some(rest)
    })
}

/// All single teams, all pairs, all threes, and so on: up to 2 ** n choices.
fn fewest(teams: &Teams, needed: &Set) -> Vec<String> {
    let list: Vec<(&String, &Set)> = teams.iter().collect();
    (0..=teams.len())
        .find_map(|count| choose(&list, needed, count))
        .unwrap_or_default()
}

/// Two rows of seats. "top" and "low" cover them, but each bait looks a little larger.
fn trap(size: u32) -> Teams {
    let seats = |rows: &str, from: u32, to: u32| -> Set {
        rows.chars()
            .flat_map(|row| (from..to).map(move |i| format!("{row}{i}")))
            .collect()
    };
    let width = 2u32.pow(size) - 1;
    let mut teams = Teams::from([
        ("top".to_string(), seats("t", 0, width)),
        ("low".to_string(), seats("l", 0, width)),
    ]);
    let mut start = 0;
    for bait in 0..size {
        let end = start + 2u32.pow(size - 1 - bait);
        teams.insert(format!("bait{}", bait + 1), seats("tl", start, end));
        start = end;
    }
    teams
}

fn words(text: &str) -> Set {
    text.split(' ').map(str::to_string).collect()
}

fn main() {
    let skills = words("cook drive sing swim paint sew");
    let teams = Teams::from([
        ("Reds".to_string(), words("cook drive sing")),
        ("Blues".to_string(), words("swim paint sew")),
        ("Greens".to_string(), words("cook drive swim paint")),
        ("Whites".to_string(), words("sing swim")),
        ("Blacks".to_string(), words("sing cook")),
    ]);
    println!(
        "largest first: {}",
        largest_first(&teams, &skills).join(" ")
    );
    println!("fewest:        {}", fewest(&teams, &skills).join(" "));
    for size in 3..8 {
        let teams = trap(size);
        let seats = &teams["top"] | &teams["low"];
        let (greedy, best) = (largest_first(&teams, &seats), fewest(&teams, &seats));
        println!(
            "trap with {} seats: greedy {}, best {}",
            seats.len(),
            greedy.len(),
            best.len()
        );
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

type set map[string]bool

func words(text string) set {
	s := set{}
	for _, word := range strings.Fields(text) {
		s[word] = true
	}
	return s
}

// without returns a copy of s that lacks everything in other.
func (s set) without(other set) set {
	rest := maps.Clone(s)
	maps.DeleteFunc(rest, func(item string, _ bool) bool { return other[item] })
	return rest
}

func largestFirst(teams map[string]set, needed set) (chosen []string) {
	missing := needed
	for len(missing) > 0 {
		best, left := "", missing
		for _, name := range slices.Sorted(maps.Keys(teams)) {
			if rest := missing.without(teams[name]); len(rest) < len(left) {
				best, left = name, rest
			}
		}
		if best == "" {
			break // nobody has what is still missing
		}
		chosen = append(chosen, best)
		missing = left
	}
	return chosen
}

// choose: can count of these teams cover what is missing?
func choose(teams map[string]set, names []string, missing set, count int) ([]string, bool) {
	if len(missing) == 0 {
		return nil, true
	}
	if count == 0 {
		return nil, false
	}
	for i, name := range names {
		if rest, ok := choose(teams, names[i+1:], missing.without(teams[name]), count-1); ok {
			return append([]string{name}, rest...), true
		}
	}
	return nil, false
}

// fewest tries all single teams, all pairs, all threes, and so on: up to 2 ** n choices.
func fewest(teams map[string]set, needed set) []string {
	names := slices.Sorted(maps.Keys(teams))
	for count := range len(teams) + 1 {
		if choice, ok := choose(teams, names, needed, count); ok {
			return choice
		}
	}
	return nil
}

func seats(rows string, from, to int) set {
	s := set{}
	for _, row := range rows {
		for i := from; i < to; i++ {
			s[fmt.Sprintf("%c%d", row, i)] = true
		}
	}
	return s
}

// trap has two rows of seats. "top" and "low" cover them, but each bait looks a little larger.
func trap(size int) map[string]set {
	width := 1<<size - 1
	teams := map[string]set{"top": seats("t", 0, width), "low": seats("l", 0, width)}
	start := 0
	for bait := range size {
		end := start + 1<<(size-1-bait)
		teams[fmt.Sprintf("bait%d", bait+1)] = seats("tl", start, end)
		start = end
	}
	return teams
}

func main() {
	skills := words("cook drive sing swim paint sew")
	teams := map[string]set{
		"Reds":   words("cook drive sing"),
		"Blues":  words("swim paint sew"),
		"Greens": words("cook drive swim paint"),
		"Whites": words("sing swim"),
		"Blacks": words("sing cook"),
	}
	fmt.Println("largest first:", strings.Join(largestFirst(teams, skills), " "))
	fmt.Println("fewest:       ", strings.Join(fewest(teams, skills), " "))
	for size := 3; size < 8; size++ {
		width := 1<<size - 1
		all := seats("tl", 0, width)
		greedy, best := largestFirst(trap(size), all), fewest(trap(size), all)
		fmt.Printf("trap with %d seats: greedy %d, best %d\n", len(all), len(greedy), len(best))
	}
}
```

</div>
</div>

```text
largest first: Greens Blacks Blues
fewest:        Blues Reds
trap with 14 seats: greedy 3, best 2
trap with 30 seats: greedy 4, best 2
trap with 62 seats: greedy 5, best 2
trap with 126 seats: greedy 6, best 2
trap with 254 seats: greedy 7, best 2
```

## Put it to work

### Jobs on machines

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


def share_out(jobs: list[int], machines: int) -> int:
    """Each job goes to the machine that is free first. When is everything done?"""
    free = [0] * machines
    for job in jobs:
        heapq.heapreplace(free, free[0] + job)
    return max(free)


def best(jobs: list[int], machines: int) -> int:
    """The judge tries every machine for every job."""
    jobs = sorted(jobs, reverse=True)
    record = share_out(jobs, machines)

    def place(i: int, busy: tuple[int, ...]) -> None:
        nonlocal record
        if max(busy) >= record:
            return
        if i == len(jobs):
            record = max(busy)
            return
        for m in range(machines):
            if m == 0 or busy[m] != busy[m - 1]:  # equal machines: one try is enough
                place(i + 1, busy[:m] + (busy[m] + jobs[i],) + busy[m + 1:])

    place(0, (0,) * machines)
    return record


if __name__ == "__main__":
    jobs = [1, 1, 1, 1, 1, 1, 3]
    print("small jobs first:", share_out(jobs, 3), "longest first:", share_out(jobs[::-1], 3), "best:", best(jobs, 3))
    jobs = [3, 3, 2, 2, 2]
    print("longest first:", share_out(jobs, 2), "best:", best(jobs, 2))
    x, worst_any, worst_sorted, right = 1, (1, 1), (1, 1), 0
    for _ in range(500):
        some = []
        for _ in range(8):
            # home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647
            some.append(1 + x // 1000 % 12)
        judge = best(some, 3)
        any_order, by_length = share_out(some, 3), share_out(sorted(some, reverse=True), 3)
        right += by_length == judge
        if any_order * worst_any[1] > worst_any[0] * judge:
            worst_any = (any_order, judge)
        if by_length * worst_sorted[1] > worst_sorted[0] * judge:
            worst_sorted = (by_length, judge)
    print("worst of 500, in any order: {} instead of {}".format(*worst_any))
    print("worst of 500, longest first: {} instead of {}, and best {} times".format(*worst_sorted, right))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;

/// Each job goes to the machine that is free first. When is everything done?
fn share_out(jobs: &[u32], machines: usize) -> u32 {
    let mut free: BinaryHeap<Reverse<u32>> = (0..machines).map(|_| Reverse(0)).collect();
    let mut done = 0;
    for job in jobs {
        let Reverse(time) = free.pop().unwrap();
        done = done.max(time + job);
        free.push(Reverse(time + job));
    }
    done
}

/// The judge tries every machine for every job.
fn place(jobs: &[u32], busy: &mut Vec<u32>, record: &mut u32) {
    let latest = *busy.iter().max().unwrap();
    if latest >= *record {
        return;
    }
    let Some((job, rest)) = jobs.split_first() else {
        *record = latest;
        return;
    };
    for m in 0..busy.len() {
        if m == 0 || busy[m] != busy[m - 1] {
            // equal machines: one try is enough
            busy[m] += job;
            place(rest, busy, record);
            busy[m] -= job;
        }
    }
}

fn longest_first(jobs: &[u32]) -> Vec<u32> {
    let mut sorted = jobs.to_vec();
    sorted.sort_by_key(|&job| Reverse(job));
    sorted
}

fn best(jobs: &[u32], machines: usize) -> u32 {
    let sorted = longest_first(jobs);
    let mut record = share_out(&sorted, machines);
    place(&sorted, &mut vec![0; machines], &mut record);
    record
}

fn main() {
    let jobs = [1, 1, 1, 1, 1, 1, 3];
    let (small, long) = (share_out(&jobs, 3), share_out(&longest_first(&jobs), 3));
    println!(
        "small jobs first: {small} longest first: {long} best: {}",
        best(&jobs, 3)
    );
    let jobs = [3, 3, 2, 2, 2];
    println!(
        "longest first: {} best: {}",
        share_out(&jobs, 2),
        best(&jobs, 2)
    );
    let (mut x, mut worst_any, mut worst_sorted, mut right) = (1u64, (1, 1), (1, 1), 0);
    for _ in 0..500 {
        let mut some = vec![];
        for _ in 0..8 {
            // home-made random numbers, the same in all three languages
            x = x * 48271 % 2147483647;
            some.push(1 + (x / 1000 % 12) as u32);
        }
        let judge = best(&some, 3);
        let (any_order, by_length) = (share_out(&some, 3), share_out(&longest_first(&some), 3));
        right += (by_length == judge) as u32;
        if any_order * worst_any.1 > worst_any.0 * judge {
            worst_any = (any_order, judge);
        }
        if by_length * worst_sorted.1 > worst_sorted.0 * judge {
            worst_sorted = (by_length, judge);
        }
    }
    println!(
        "worst of 500, in any order: {} instead of {}",
        worst_any.0, worst_any.1
    );
    let (theirs, judge) = worst_sorted;
    println!("worst of 500, longest first: {theirs} instead of {judge}, and best {right} times");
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
)

type minHeap []int

func (h minHeap) Len() int           { return len(h) }
func (h minHeap) Less(i, j int) bool { return h[i] < h[j] }
func (h minHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)        { *h = append(*h, x.(int)) }
func (h *minHeap) Pop() any {
	last := len(*h) - 1
	x := (*h)[last]
	*h = (*h)[:last]
	return x
}

// shareOut gives each job to the machine that is free first. When is everything done?
func shareOut(jobs []int, machines int) int {
	free := make(minHeap, machines)
	for _, job := range jobs {
		free[0] += job
		heap.Fix(&free, 0)
	}
	return slices.Max(free)
}

func longestFirst(jobs []int) []int {
	sorted := slices.Clone(jobs)
	slices.SortFunc(sorted, func(a, b int) int { return b - a })
	return sorted
}

// best is the judge. It tries every machine for every job.
func best(jobs []int, machines int) int {
	sorted := longestFirst(jobs)
	record, busy := shareOut(sorted, machines), make([]int, machines)
	var place func(i int)
	place = func(i int) {
		latest := slices.Max(busy)
		if latest >= record {
			return
		}
		if i == len(sorted) {
			record = latest
			return
		}
		for m := range busy {
			if m == 0 || busy[m] != busy[m-1] { // equal machines: one try is enough
				busy[m] += sorted[i]
				place(i + 1)
				busy[m] -= sorted[i]
			}
		}
	}
	place(0)
	return record
}

func main() {
	jobs := []int{1, 1, 1, 1, 1, 1, 3}
	fmt.Println("small jobs first:", shareOut(jobs, 3), "longest first:", shareOut(longestFirst(jobs), 3), "best:", best(jobs, 3))
	jobs = []int{3, 3, 2, 2, 2}
	fmt.Println("longest first:", shareOut(jobs, 2), "best:", best(jobs, 2))
	x, worstAny, worstSorted, right := 1, [2]int{1, 1}, [2]int{1, 1}, 0
	for range 500 {
		var some []int
		for range 8 {
			// home-made random numbers, the same in all three languages
			x = x * 48271 % 2147483647
			some = append(some, 1+x/1000%12)
		}
		judge := best(some, 3)
		anyOrder, byLength := shareOut(some, 3), shareOut(longestFirst(some), 3)
		if byLength == judge {
			right++
		}
		if anyOrder*worstAny[1] > worstAny[0]*judge {
			worstAny = [2]int{anyOrder, judge}
		}
		if byLength*worstSorted[1] > worstSorted[0]*judge {
			worstSorted = [2]int{byLength, judge}
		}
	}
	fmt.Printf("worst of 500, in any order: %d instead of %d\n", worstAny[0], worstAny[1])
	fmt.Printf("worst of 500, longest first: %d instead of %d, and best %d times\n", worstSorted[0], worstSorted[1], right)
}
```

</div>
</div>

```text
small jobs first: 5 longest first: 3 best: 3
longest first: 7 best: 6
worst of 500, in any order: 20 instead of 13
worst of 500, longest first: 20 instead of 17, and best 323 times
```

## How to recognise it

- **"As few as possible that together have everything", "as evenly as possible", "into as few boxes as possible", "one round trip through all".** These four are the most common hard ones.
- **You find no small note.** Whatever you write down, you would need to remember *everything* that was chosen so far.
- **The limits tell you.** Up to 20 things: they want the exact answer. Thousands of things, and the task says "a good plan": they want a rule.
- **You have found a counterexample for every rule.** Then there may be none.

## Check yourself

<details class="check">
<summary>For 1,000 seats, two offers would be enough. How many does greedy take at most?</summary>
<p>At least half is gone every time: 500, 250, 125, 62, 31, 15, 7, 3, 1, 0. So at most 10.</p>
</details>

<details class="check">
<summary>Your plan for 5 machines takes 32 hours. All the jobs together take 150 hours. How far away from the best can you be?</summary>
<p>150 divided by 5 is 30. Nobody gets below that. So at most 2 hours.</p>
</details>

<details class="check">
<summary>Twelve jobs, three machines. Would you take the simple rule?</summary>
<p>You do not have to. Three machines for each of twelve jobs, that is 531,441 plans. A computer tries them all in a moment.</p>
</details>

<details class="check">
<summary>Why is the rule for the machines never worse than twice the best, no matter in which order the jobs come?</summary>
<p>The last job began when all machines had been busy all the time. Even the best plan needs that long. And the job itself is not longer than the best plan either.</p>
</details>

<details class="check">
<summary>Somebody says: “My rule is at most 10 percent above the best, I have measured it on 1,000 inputs.” What do you ask?</summary>
<p>Which inputs, and compared with what? A measurement is good to know, but it is no promise for the next input. And did they have the real best solution, or only another rule?</p>
</details>

## Practice

Here, the answer of the rule may be wrong. For each one, think about how wrong it can be.

1. **The bag, repaired.** Write the rule from Step 6, with the comparison at the end. Try it with (1 kg, 3 €) and (10 kg, 20 €), for a bag of 10 kg. (20)
2. **Guards.** In a museum, corridors connect the halls A–B, A–C, A–D and D–E. For every corridor, there must be a guard in at least one of the two halls at its ends. Go through the corridors in this order. If one has no guard yet, put one at *both* ends. How many do you need, and how many would be enough? (4, and 2)
3. **Boxes.** Things of the sizes 4, 8, 1, 4, 2 and 1 go into boxes of size 10. Take the largest one first, and put each into the first box in which there is room. How many boxes? (2)
4. **Depots.** Five villages are at (0, 0), (1, 1), (9, 9), (8, 8) and (0, 9). From (0, 0) to (1, 1), it is 2 km, sideways and then upwards. Three villages get a depot, and nobody should have a long way to the nearest one. Begin with the first village, and always add the one that is farthest away from all depots so far. Which three? ((0, 0), (9, 9), (0, 9))

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Two candidates, and one <code>max</code> at the end.</p>
<p><strong>2.</strong> The corridors that you took have no hall in common. So how many guards does <em>every</em> solution need for them?</p>
<p><strong>3.</strong> What is the floor here? Did you reach it?</p>
<p><strong>4.</strong> For each village, remember only the distance to the nearest depot.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions, and how wrong they can be</summary>

1. **The bag.** You always have at least half of the best. The reason is in Step 6.
2. **Guards.** Never more than twice the best. Every corridor at which you put two guards needs at least one in *any* solution, and no guard can serve two of these corridors.
3. **Boxes.** All things together are 20, so nobody gets below two boxes. You have reached the floor. In general, this rule needs at most about a fifth more boxes than the best plan.
4. **Depots.** At most twice as far as in the best plan. Suppose that somebody still has 10 km to go. Then this village and your three depots are four places, each at least 10 km away from the others. With only three depots, two of these four have to share one. So at least one of those two has 5 km or more.

```python
from itertools import combinations


def bag(things: list[tuple[int, int]], limit: int) -> int:  # 1. at least half of the best
    room, total = limit, 0
    for kilos, euros in sorted(things, key=lambda t: -t[1] / t[0]):
        if kilos <= room:
            room, total = room - kilos, total + euros
    return max(total, max(euros for kilos, euros in things if kilos <= limit))


def guards(corridors: list[tuple[str, str]]) -> set[str]:  # 2. at most twice the best
    chosen: set[str] = set()
    for a, b in corridors:
        if a not in chosen and b not in chosen:
            chosen |= {a, b}
    return chosen


def boxes(sizes: list[int], box: int) -> int:  # 3. first fit, largest first
    room: list[int] = []
    for size in sorted(sizes, reverse=True):
        for i, left in enumerate(room):
            if size <= left:
                room[i] -= size
                break
        else:
            room.append(box - size)
    return len(room)


def depots(places: list[tuple[int, int]], count: int) -> list[tuple[int, int]]:  # 4. always the furthest away
    chosen = [places[0]]
    while len(chosen) < count:
        chosen.append(max(places, key=lambda p: min(abs(p[0] - c[0]) + abs(p[1] - c[1]) for c in chosen)))
    return chosen


if __name__ == "__main__":
    print(bag([(1, 3), (10, 20)], 10))  # 20
    corridors = [("A", "B"), ("A", "C"), ("A", "D"), ("D", "E")]
    print(sorted(guards(corridors)))  # ['A', 'B', 'D', 'E']
    halls = "ABCDE"
    print(next(c for n in range(6) for c in combinations(halls, n)
               if all(a in c or b in c for a, b in corridors)))  # ('A', 'D')
    print(boxes([4, 8, 1, 4, 2, 1], 10))  # 2
    print(depots([(0, 0), (1, 1), (9, 9), (8, 8), (0, 9)], 3))  # [(0, 0), (9, 9), (0, 9)]
```

</details>
