---
title: Subsets
kind: technique
description: Sometimes the only thing that helps is to know exactly which ones are done. Then the note is a set. Up to about twenty things, that is much better than it sounds, because a set of twenty things fits into one number.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/dynamic-programming/finding-the-state/
  - /data-structures/hashing/bitset/
next:
  - /algorithms/dynamic-programming/counting-chance-games/
---

## The problem

Four people, four jobs. The table says how many minutes each person needs. Everybody gets exactly one job. How do you share them out, so that the sum of all minutes is as small as possible?

| | cook | drive | clean | shop |
| --- | --- | --- | --- | --- |
| Ada | 2 | 9 | 7 | 8 |
| Bo | 1 | 4 | 3 | 7 |
| Cy | 5 | 8 | 1 | 8 |
| Di | 7 | 6 | 9 | 4 |

If everybody in turn takes the best job that is still free, Ada cooks, Bo cleans, and then Cy, who cleans in one minute, has to drive. Together 17 minutes. The best is **11**.

For four people, there are 24 ways to try. For 20 people, there are 2,432,902,008,176,640,000. This page brings that down to a million fields.

## Building the idea

### Step 1: Who has served, and what is gone?

Put the decisions in a row: first Ada gets a job, then Bo, then Cy, then Di. Ada and Bo have theirs. A colleague takes over. What do they have to know?

Not who does what. Only **which jobs are gone.** Do the [test](/algorithms/dynamic-programming/finding-the-state/):

```text
Ada cooks,  Bo drives    2 + 4 =  6  ──┐
                                       ├──▶  cook and drive are gone  ──▶  same future
Ada drives, Bo cooks     9 + 1 = 10  ──┘
```

Cy and Di have the same choice in both cases. So the 10 can be forgotten for good.

Can the note be smaller? "Two jobs are gone" is not enough, because Cy wants to know whether *cleaning* is one of them. This time, only the whole set will do.

### Step 2: A set is a number

Give each job a place, and write 1 if it is gone, and 0 if it is free:

```text
job:      shop   clean   drive   cook
gone?       0      0       1       1      =  0011 in binary  =  3
```

So every set is a number between 0 and 15, and it can be the index of a table. You need only three small operations, and they look the same in every language:

| You want to | You write |
| --- | --- |
| ask whether job `j` is gone | `taken >> j & 1` |
| take job `j` away too | <code>taken &#124; 1 << j</code> |
| have the set in which all `n` are gone | `(1 << n) - 1` |

More about that is on the page [Bitset](/data-structures/hashing/bitset/).

### Step 3: The rule

> `cheapest(taken)`: how many minutes do the people who are **still waiting** need, if these jobs are gone?

Whose turn is it? You do not have to write that down. If two jobs are gone, two people have been served, so it is the third one's turn. The set knows it already.

```text
cheapest(taken) = the smallest of   minutes[person][job] + cheapest(taken with job)
                  over all jobs that are still free
```

If you take another job away, a 0 becomes a 1, and the number *grows*. So in the calls, the argument always gets larger, and the loop runs **backwards**, from 15 to 0.

### Step 4: What you gain, and where it ends

| People | All orders | Sets |
| --- | --- | --- |
| 4 | 24 | 16 |
| 10 | 3,628,800 | 1,024 |
| 20 | 2,432,902,008,176,640,000 | 1,048,576 |
| 40 | a number with 48 digits | 1,099,511,627,776 |

Trying everything is hopeless with 15 people. With sets, 20 are easy. But every further person *doubles* the table, and at 40 it is over. So this is no method for large numbers. It is the method for "a few too many to try".

If you read "at most 15" or "at most 20" in a problem, somebody is whispering to you: *use subsets*.

### Step 5: When the last one matters too

A round trip: start at home, visit every place once, and come back, on the shortest way. Now you have seen A, B and C. What is on the note?

"Seen: A, B, C" is not enough. One traveller is now standing in B, and another in C, and the way to D is not equally long for them. So the note needs two things: **which places have been seen, and where I am now**. In which order I saw the others does not matter.

```text
shortest(seen, here) = the smallest of   road[here][to] + shortest(seen with to, to)
                       over all places that have not been seen
```

For 11 places, there are 3,628,800 round trips, but at most 2¹¹ × 11 = 22,528 notes. Nobody knows a really fast method for this problem. Whoever finds one wins a prize of a million dollars.

### Step 6: Where sets hide

| Problem | The set | What else is on the note |
| --- | --- | --- |
| jobs for people | jobs that are gone | nothing |
| a round trip | places that I have seen | where I am |
| the smallest team that can do everything | *skills* that we have by now | nothing. There may be thousands of people |
| groups of two | who already has a partner | nothing |
| the shortest text with all words in it | words that are in it | the last word |

Look at the third line. The set does not have to be the long list. Take whatever there are **few** of.

### Step 7: Seen from another side

**A cube.** Draw every set as a corner, and every "take one more away" as an edge. For three jobs, that is a cube:

```text
nothing is gone                000
                        ╱       │       ╲
one is gone          001       010       100
                      │  ╲   ╱     ╲   ╱  │
                      │   ╳           ╳   │
                      │  ╱   ╲     ╱   ╲  │
two are gone         011       101       110
                        ╲       │       ╱
all are gone                   111
```

Whoever tries all orders walks along every *path* from the top to the bottom: 6 of them. Dynamic programming visits every *corner* once: 8. For three, that is no gain. For 20, it is two trillion times less.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The jobs | The round trip |
| --- | --- | --- |
| Question | `cheapest(taken)`: the fewest minutes for those who wait | `shortest(seen, here)`: the rest of the way, and home |
| Choices | a free job for the next person | the next place |
| Rule | minutes + `cheapest(taken + job)` | road + `shortest(seen + to, to)` |
| Stop | all jobs are gone: 0 | everything has been seen: the way home |
| Order | from the largest number down to 0, the empty set | the same |
| Answer | `cheapest(nothing)` | `shortest(only home, home)` |
| Cost | `O(2ⁿ × n)` | `O(2ⁿ × n²)` |

</div>

## What people get wrong

- **"The note must say who does which job."** Then nothing ever meets, and you are back at trying everything.
- **"The note must say in which order I have seen the places."** The same mistake again. What counts is which ones, and where you are now.
- **"2ⁿ is hopeless."** For 20, it is one million. What is hopeless is `n!`.
- **"Then it also works for 40."** No. Then look for a smaller note, or for another method. For the jobs, there is a very fast one, the [matching](/algorithms/greedy/which-one/), which can handle thousands of people. For the round trip, there is [good enough](/algorithms/greedy/good-enough/).
- **"The set has to be made of the people."** Take the shorter list.

## Try it yourself

{% include viz.html type="dp-table" problem="trip" %}

1. The row `ABC` has fields only under B and C. Why is there none under D, and none under A?
2. Why does the full set come first?
3. Enter `1, 4, 10, 1, 5, 1`. If you always go to the nearest place, the trip is 13 long. What does the table find, and what did the short-sighted way have to pay for at the end?

## In code

The jobs. The loop goes from the largest set down to the empty one. A second table keeps the choice, for the way back. As with the board, pairs of minutes and a job are compared, so that the smallest one brings its job along.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(cost: list[list[int]]) -> int:
    n = len(cost)

    @cache
    def cheapest(taken: int) -> int:  # the jobs in `taken` are gone. What do the other people cost?
        person = taken.bit_count()  # as many jobs are gone as people have been served
        if person == n:
            return 0
        return min(
            cost[person][job] + cheapest(taken | 1 << job)
            for job in range(n)
            if not taken >> job & 1
        )

    return cheapest(0)


def iterative(cost: list[list[int]]) -> tuple[int, list[int]]:
    n = len(cost)
    full = (1 << n) - 1
    cheapest = [0] * (full + 1)
    choice = [0] * (full + 1)
    for taken in reversed(range(full)):  # one more job makes the number larger, so backwards
        person = taken.bit_count()
        free = [job for job in range(n) if not taken >> job & 1]
        cheapest[taken], choice[taken] = min(
            (cost[person][job] + cheapest[taken | 1 << job], job) for job in free
        )
    jobs, taken = [], 0
    while taken != full:
        jobs.append(choice[taken])
        taken |= 1 << choice[taken]
    return cheapest[0], jobs


def each_takes_the_best(cost: list[list[int]]) -> int:
    total, taken = 0, set()
    for row in cost:
        job = min((j for j in range(len(row)) if j not in taken), key=lambda j: row[j])
        taken.add(job)
        total += row[job]
    return total


if __name__ == "__main__":
    #        cook, drive, clean, shop
    cost = [[2, 9, 7, 8], [1, 4, 3, 7], [5, 8, 1, 8], [7, 6, 9, 4]]
    total, jobs = iterative(cost)
    assert total == recursive(cost)
    names = ["cook", "drive", "clean", "shop"]
    print("each takes the best:", each_takes_the_best(cost))
    print("together:", total, "with", ", ".join(names[job] for job in jobs))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The jobs in `taken` are gone. What do the other people cost?
fn recursive(cost: &[Vec<u32>], taken: usize, known: &mut [Option<u32>]) -> u32 {
    let person = taken.count_ones() as usize; // as many jobs are gone as people have been served
    if person == cost.len() {
        return 0;
    }
    if let Some(answer) = known[taken] {
        return answer;
    }
    let mut cheapest = u32::MAX;
    for job in 0..cost.len() {
        if taken >> job & 1 == 0 {
            let rest = recursive(cost, taken | 1 << job, known);
            cheapest = cheapest.min(cost[person][job] + rest);
        }
    }
    known[taken] = Some(cheapest);
    cheapest
}

fn iterative(cost: &[Vec<u32>]) -> (u32, Vec<usize>) {
    let n = cost.len();
    let full = (1 << n) - 1;
    let mut cheapest = vec![0; full + 1];
    let mut choice = vec![0; full + 1];
    for taken in (0..full).rev() {
        // one more job makes the number larger, so backwards
        let person = (taken as u32).count_ones() as usize;
        let free = (0..n).filter(|job| taken >> job & 1 == 0);
        let totals = free.map(|job| (cost[person][job] + cheapest[taken | 1 << job], job));
        (cheapest[taken], choice[taken]) = totals.min().unwrap();
    }
    let (mut jobs, mut taken) = (vec![], 0);
    while taken != full {
        jobs.push(choice[taken]);
        taken |= 1 << choice[taken];
    }
    (cheapest[0], jobs)
}

fn each_takes_the_best(cost: &[Vec<u32>]) -> u32 {
    let (mut total, mut taken) = (0, 0);
    for row in cost {
        let free = (0..row.len()).filter(|job| taken >> job & 1 == 0);
        let job = free.min_by_key(|&job| row[job]).unwrap();
        taken |= 1 << job;
        total += row[job];
    }
    total
}

fn main() {
    //               cook, drive, clean, shop
    let cost = vec![
        vec![2, 9, 7, 8],
        vec![1, 4, 3, 7],
        vec![5, 8, 1, 8],
        vec![7, 6, 9, 4],
    ];
    let (total, jobs) = iterative(&cost);
    assert_eq!(total, recursive(&cost, 0, &mut [None; 16]));
    let names = ["cook", "drive", "clean", "shop"];
    let jobs: Vec<&str> = jobs.iter().map(|&job| names[job]).collect();
    println!("each takes the best: {}", each_takes_the_best(&cost));
    println!("together: {total} with {}", jobs.join(", "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

{% raw %}

```go
package main

import (
	"fmt"
	"math"
	"math/bits"
	"strings"
)

func recursive(cost [][]int) int {
	known := map[int]int{}
	var cheapest func(taken int) int // the jobs in taken are gone. What do the other people cost?
	cheapest = func(taken int) int {
		person := bits.OnesCount(uint(taken)) // as many jobs are gone as people have been served
		if person == len(cost) {
			return 0
		}
		if answer, ok := known[taken]; ok {
			return answer
		}
		best := math.MaxInt
		for job := range cost {
			if taken>>job&1 == 0 {
				best = min(best, cost[person][job]+cheapest(taken|1<<job))
			}
		}
		known[taken] = best
		return best
	}
	return cheapest(0)
}

func iterative(cost [][]int) (int, []int) {
	full := 1<<len(cost) - 1
	cheapest, choice := make([]int, full+1), make([]int, full+1)
	for taken := full - 1; taken >= 0; taken-- { // one more job makes the number larger, so backwards
		person := bits.OnesCount(uint(taken))
		cheapest[taken] = math.MaxInt
		for job := range cost {
			if taken>>job&1 == 0 {
				if total := cost[person][job] + cheapest[taken|1<<job]; total < cheapest[taken] {
					cheapest[taken], choice[taken] = total, job
				}
			}
		}
	}
	var jobs []int
	for taken := 0; taken != full; taken |= 1 << jobs[len(jobs)-1] {
		jobs = append(jobs, choice[taken])
	}
	return cheapest[0], jobs
}

func eachTakesTheBest(cost [][]int) (total int) {
	taken := 0
	for _, row := range cost {
		best := -1
		for job := range row {
			if taken>>job&1 == 0 && (best == -1 || row[job] < row[best]) {
				best = job
			}
		}
		taken |= 1 << best
		total += row[best]
	}
	return total
}

func main() {
	//               cook, drive, clean, shop
	cost := [][]int{{2, 9, 7, 8}, {1, 4, 3, 7}, {5, 8, 1, 8}, {7, 6, 9, 4}}
	total, jobs := iterative(cost)
	if total != recursive(cost) {
		panic("they disagree")
	}
	names := []string{"cook", "drive", "clean", "shop"}
	var who []string
	for _, job := range jobs {
		who = append(who, names[job])
	}
	fmt.Println("each takes the best:", eachTakesTheBest(cost))
	fmt.Println("together:", total, "with", strings.Join(who, ", "))
}
```

{% endraw %}

</div>
</div>

```text
each takes the best: 17
together: 11 with cook, drive, clean, shop
```

## Put it to work

### A round trip through eleven places

Deliveries, holes that a machine drills into a plate, a tour through a museum. For seven places, the program compares itself with trying every order.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache
from itertools import permutations
from math import inf


def recursive(road: list[list[int]]) -> int:
    n = len(road)

    @cache
    def shortest(seen: int, here: int) -> int:  # the rest of the trip, back to place 0
        if seen == (1 << n) - 1:
            return road[here][0]
        return min(
            road[here][to] + shortest(seen | 1 << to, to) for to in range(n) if not seen >> to & 1
        )

    return shortest(1, 0)


def iterative(road: list[list[int]]) -> tuple[float, list[int]]:
    n = len(road)
    full = (1 << n) - 1
    shortest = [[inf] * n for _ in range(full + 1)]
    after = [[0] * n for _ in range(full + 1)]
    shortest[full] = [road[here][0] for here in range(n)]
    for seen in reversed(range(1, full)):
        for here in range(n):
            if seen >> here & 1:
                shortest[seen][here], after[seen][here] = min(
                    (road[here][to] + shortest[seen | 1 << to][to], to)
                    for to in range(n)
                    if not seen >> to & 1
                )
    seen, here, trip = 1, 0, [0]
    while seen != full:
        here = after[seen][here]
        seen |= 1 << here
        trip.append(here)
    return shortest[1][0], trip + [0]


if __name__ == "__main__":
    x, places = 7, []
    for _ in range(11):
        # home-made random numbers, the same in all three languages
        x = x * 48271 % 2147483647
        places.append((x // 1000 % 10, x // 100000 % 10))
    road = [[abs(a - c) + abs(b - d) for c, d in places] for a, b in places]
    length, trip = iterative(road)
    assert length == recursive(road) == sum(road[a][b] for a, b in zip(trip, trip[1:]))
    print("length", length, "for", *trip)
    seven = [row[:7] for row in road[:7]]
    slow = min(
        sum(seven[a][b] for a, b in zip((0, *order), (*order, 0)))
        for order in permutations(range(1, 7))
    )
    print("with 7 places:", iterative(seven)[0], "and with every order tried:", slow)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const FAR: u32 = u32::MAX / 2;

/// The rest of the trip, back to place 0.
fn recursive(road: &[Vec<u32>], seen: usize, here: usize, known: &mut [Vec<Option<u32>>]) -> u32 {
    if seen == (1 << road.len()) - 1 {
        return road[here][0];
    }
    if let Some(answer) = known[seen][here] {
        return answer;
    }
    let mut shortest = FAR;
    for to in 0..road.len() {
        if seen >> to & 1 == 0 {
            shortest = shortest.min(road[here][to] + recursive(road, seen | 1 << to, to, known));
        }
    }
    known[seen][here] = Some(shortest);
    shortest
}

fn iterative(road: &[Vec<u32>]) -> (u32, Vec<usize>) {
    let n = road.len();
    let full = (1 << n) - 1;
    let mut shortest = vec![vec![FAR; n]; full + 1];
    let mut after = vec![vec![0; n]; full + 1];
    for here in 0..n {
        shortest[full][here] = road[here][0];
    }
    for seen in (1..full).rev() {
        for here in (0..n).filter(|here| seen >> here & 1 == 1) {
            let unseen = (0..n).filter(|to| seen >> to & 1 == 0);
            let ways = unseen.map(|to| (road[here][to] + shortest[seen | 1 << to][to], to));
            (shortest[seen][here], after[seen][here]) = ways.min().unwrap();
        }
    }
    let (mut seen, mut here, mut trip) = (1, 0, vec![0]);
    while seen != full {
        here = after[seen][here];
        seen |= 1 << here;
        trip.push(here);
    }
    trip.push(0);
    (shortest[1][0], trip)
}

/// Tries every order of the places that are left.
fn every_order(road: &[Vec<u32>], seen: usize, here: usize) -> u32 {
    let unseen = (0..road.len()).filter(|to| seen >> to & 1 == 0);
    let ways = unseen.map(|to| road[here][to] + every_order(road, seen | 1 << to, to));
    ways.min().unwrap_or(road[here][0])
}

fn main() {
    let (mut x, mut places) = (7u64, vec![]);
    for _ in 0..11 {
        // home-made random numbers, the same in all three languages
        x = x * 48271 % 2147483647;
        places.push((x / 1000 % 10, x / 100000 % 10));
    }
    let distance = |a: &(u64, u64), b: &(u64, u64)| (a.0.abs_diff(b.0) + a.1.abs_diff(b.1)) as u32;
    let row = |a| places.iter().map(|b| distance(a, b)).collect();
    let road: Vec<Vec<u32>> = places.iter().map(row).collect();
    let (length, trip) = iterative(&road);
    let known = &mut vec![vec![None; 11]; 1 << 11];
    assert_eq!(length, recursive(&road, 1, 0, known));
    let trip: Vec<String> = trip.iter().map(|p| p.to_string()).collect();
    println!("length {length} for {}", trip.join(" "));
    let seven: Vec<Vec<u32>> = road[..7].iter().map(|row| row[..7].to_vec()).collect();
    let (quick, slow) = (iterative(&seven).0, every_order(&seven, 1, 0));
    println!("with 7 places: {quick} and with every order tried: {slow}");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"strings"
)

func recursive(road [][]int) int {
	n := len(road)
	known := map[[2]int]int{}
	var shortest func(seen, here int) int // the rest of the trip, back to place 0
	shortest = func(seen, here int) int {
		if seen == 1<<n-1 {
			return road[here][0]
		}
		if answer, ok := known[[2]int{seen, here}]; ok {
			return answer
		}
		best := math.MaxInt
		for to := range n {
			if seen>>to&1 == 0 {
				best = min(best, road[here][to]+shortest(seen|1<<to, to))
			}
		}
		known[[2]int{seen, here}] = best
		return best
	}
	return shortest(1, 0)
}

func iterative(road [][]int) (int, []int) {
	n := len(road)
	full := 1<<n - 1
	shortest, after := make([][]int, full+1), make([][]int, full+1)
	for seen := full; seen > 0; seen-- {
		shortest[seen], after[seen] = make([]int, n), make([]int, n)
		for here := range n {
			if seen == full {
				shortest[seen][here] = road[here][0]
				continue
			}
			if seen>>here&1 == 0 {
				continue
			}
			best := math.MaxInt
			for to := range n {
				if seen>>to&1 == 0 {
					if way := road[here][to] + shortest[seen|1<<to][to]; way < best {
						best, after[seen][here] = way, to
					}
				}
			}
			shortest[seen][here] = best
		}
	}
	trip := []int{0}
	for seen, here := 1, 0; seen != full; seen |= 1 << here {
		here = after[seen][here]
		trip = append(trip, here)
	}
	return shortest[1][0], append(trip, 0)
}

// everyOrder tries every order of the places that are left.
func everyOrder(road [][]int, seen, here int) int {
	best := math.MaxInt
	for to := range road {
		if seen>>to&1 == 0 {
			best = min(best, road[here][to]+everyOrder(road, seen|1<<to, to))
		}
	}
	if best == math.MaxInt {
		return road[here][0]
	}
	return best
}

func main() {
	x, places := 7, [][2]int{}
	for range 11 {
		// home-made random numbers, the same in all three languages
		x = x * 48271 % 2147483647
		places = append(places, [2]int{x / 1000 % 10, x / 100000 % 10})
	}
	road := make([][]int, 11)
	for i, a := range places {
		for _, b := range places {
			road[i] = append(road[i], max(a[0]-b[0], b[0]-a[0])+max(a[1]-b[1], b[1]-a[1]))
		}
	}
	length, trip := iterative(road)
	if length != recursive(road) {
		panic("they disagree")
	}
	fmt.Println("length", length, "for", strings.Trim(fmt.Sprint(trip), "[]"))
	seven := make([][]int, 7)
	for i := range seven {
		seven[i] = road[i][:7]
	}
	quick, _ := iterative(seven)
	fmt.Println("with 7 places:", quick, "and with every order tried:", everyOrder(seven, 1, 0))
}
```

</div>
</div>

```text
length 38 for 0 2 6 8 4 1 3 10 5 7 9 0
with 7 places: 34 and with every order tried: 34
```

## How to recognise it

- **"At most 20"**, or some other small number, together with a question that seems to need every order.
- **Each thing is used exactly once,** and it matters *which* ones are left, not only how many.
- **Everything has to be covered:** all skills, all rooms, all words.

First try to get by with less. If all things are equal, or only their sum counts, then the *number* is enough, or the *room that is left*, and it is a knapsack.

## Check yourself

<details class="check">
<summary><code>taken</code> is 9, which is 1001. Which jobs are gone, and whose turn is it?</summary>
<p>Cooking (place 0) and shopping (place 3). Two jobs are gone, so Ada and Bo have been served, and it is Cy's turn.</p>
</details>

<details class="check">
<summary>What does <code>taken | 1 &lt;&lt; 2</code> do with 9?</summary>
<p>1001 becomes 1101, which is 13. Now cleaning is gone too.</p>
</details>

<details class="check">
<summary>There are 5 skills to cover and 3,000 people who apply. How large is the table?</summary>
<p>2⁵ = 32 fields, and for each of them you try all people: 96,000 steps. The small list is the set.</p>
</details>

<details class="check">
<summary>For the trip, why is it not enough to remember which places have been seen?</summary>
<p>Two travellers have seen the same places, but one stands in the north, and the other in the south. The rest of the way is not equally long.</p>
</details>

<details class="check">
<summary>How much larger does the table for the jobs get with 5 more people?</summary>
<p>2⁵ = 32 times as large.</p>
</details>

## Practice

Before each one: of which things are there few? And do you need anything besides the set?

1. **Crossing the river.** Seven people weigh 60, 60, 50, 40, 30, 50 and 10 kg. A boat carries 100 kg, and any number of people. All of them want to cross at the same time. How few boats are enough? (3)
2. **The smallest team.** Needed are go, sql, css and rust. The people can do: go / go and sql / css and rust / rust and sql / css. How few people do you need? (2)
3. **Equal groups.** Can you split 4 3 2 3 5 2 1 into four groups with equal sums? And 4 4 4 3 5? (yes, no)
4. **Pairs.** Four people form two pairs. As a pair, 1 and 2 are worth 5 points, 1 and 3 are worth 9, 1 and 4 are worth 8, 2 and 3 are worth 7, 2 and 4 are worth 1, 3 and 4 are worth 6. What are the best pairs worth together? (15)
5. **The shortest text.** Find the shortest text that contains `bird`, `dove`, `robi` and `over`. How long is it? (10)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> For each group: how few boats, and among those, how light is the last one? That pair is the <em>answer</em> in the field. It is not part of the note.</p>
<p><strong>2.</strong> The set of skills. Push: whoever joins adds their skills.</p>
<p><strong>3.</strong> If you know which numbers are used, you also know their sum, and with it how full the open group is.</p>
<p><strong>4.</strong> The first person who is still free has to go with somebody. Try all partners.</p>
<p><strong>5.</strong> A round trip without the way home. The road between two words is the number of new letters.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache
from math import inf


def crossings(weights: list[int], limit: int) -> int:  # 1. (boats, weight in the last boat)
    n = len(weights)
    best = [(1, 0)] + [(n + 1, 0)] * ((1 << n) - 1)
    for group in range(1, 1 << n):
        for i, weight in enumerate(weights):
            if group >> i & 1:
                boats, load = best[group ^ 1 << i]
                new = (boats, load + weight) if load + weight <= limit else (boats + 1, weight)
                best[group] = min(best[group], new)
    return best[-1][0]


def team(skills: list[set[str]], needed: list[str]) -> float:  # 2. the set is a set of skills
    people = [sum(1 << i for i, skill in enumerate(needed) if skill in has) for has in skills]
    fewest = [0] + [inf] * ((1 << len(needed)) - 1)
    for have in range(len(fewest)):  # push: whoever joins adds their skills
        for person in people:
            fewest[have | person] = min(fewest[have | person], fewest[have] + 1)
    return fewest[-1]


def equal_groups(numbers: list[int], groups: int) -> bool:  # 3. only the total of the open group counts
    goal, rest = divmod(sum(numbers), groups)

    @cache
    def possible(used: int, open_total: int) -> bool:
        if used == (1 << len(numbers)) - 1:
            return True
        return any(
            possible(used | 1 << i, (open_total + n) % goal)
            for i, n in enumerate(numbers)
            if not used >> i & 1 and open_total + n <= goal
        )

    return rest == 0 and possible(0, 0)


def pairs(gain: list[list[int]]) -> int:  # 4. the first free person has to go with somebody
    n = len(gain)

    @cache
    def best(done: int) -> int:
        if done == (1 << n) - 1:
            return 0
        a = next(i for i in range(n) if not done >> i & 1)
        return max(gain[a][b] + best(done | 1 << a | 1 << b) for b in range(a + 1, n) if not done >> b & 1)

    return best(0)


def shortest_text(words: list[str]) -> int:  # 5. a round trip without the way back
    n = len(words)

    def new_letters(a: str, b: str) -> int:
        return next(k for k in range(len(b) + 1) if a.endswith(b[: len(b) - k]))

    @cache
    def rest(used: int, last: int) -> int:
        free = [i for i in range(n) if not used >> i & 1]
        return min((new_letters(words[last], words[i]) + rest(used | 1 << i, i) for i in free), default=0)

    return min(len(words[i]) + rest(1 << i, i) for i in range(n))


if __name__ == "__main__":
    print(crossings([60, 60, 50, 40, 30, 50, 10], 100))  # 3
    print(team([{"go"}, {"go", "sql"}, {"css", "rust"}, {"rust", "sql"}, {"css"}], ["go", "sql", "css", "rust"]))  # 2
    print(equal_groups([4, 3, 2, 3, 5, 2, 1], 4), equal_groups([4, 4, 4, 3, 5], 4))  # True False
    print(pairs([[0, 5, 9, 8], [5, 0, 7, 1], [9, 7, 0, 6], [8, 1, 6, 0]]))  # 15
    print(shortest_text(["bird", "dove", "robi", "over"]))  # 10
```

</details>
