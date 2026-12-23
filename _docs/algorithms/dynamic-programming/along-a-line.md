---
title: Decisions Along a Line
kind: technique
description: The simplest family. Things stand in a row, and you decide about one after the other. Two notes are enough for nearly all of these problems, and this page shows how to tell which one you need.
level: Beginner
time: 45 min
prereqs:
  - /algorithms/dynamic-programming/recursive-and-iterative/
  - /algorithms/searching/binary-search/
next:
  - /algorithms/dynamic-programming/knapsack/
---

## The problem

Six market stalls stand in a row. For one day, they would bring you **6, 7, 6, 1, 2 and 8 euros** of rent. But neighbours always quarrel, so you may never rent out two stalls side by side. Which ones do you take?

Take the largest first: the 8, then the 7. That blocks both sixes, and only the 1 is left. Together 16 euros. Take every second stall: 14 or 16.

The best is **20**: stalls 1, 3 and 6. Two free stalls stand side by side in the middle, and no simple pattern would have told you.

## Building the idea

### Step 1: Ask about the last one

Do not begin with "which ones?". Look only at the **last** stall. There are two cases, and there is no third:

- **You leave it.** Then everything is as if it were not there: the most from the first 5 stalls.
- **You take it.** Then you have 8 euros, and stall 5 is blocked: 8 plus the most from the first 4 stalls.

```text
most(6) = the larger of   most(5)          leave the last one
                          8 + most(4)      take it, and jump over its neighbour
```

You do not know yet which one is better. You do not have to. *Try both.* That is why this is called **take it or leave it**, and half of all dynamic programs begin like this.

### Step 2: Say what a field means

`most(n)` is **the most money from the first `n` stalls**. Not "with stall `n`". Maybe it is in there, maybe not. A field of the table is a complete answer to a smaller street.

```text
stall:             1    2    3    4    5    6
rent:              6    7    6    1    2    8
most:         0    6    7   12   12   14   20
```

- For 3 stalls: leave it, 7. Take it, 6 + 6 = 12. So 12.
- For 4 stalls: leave it, 12. Take it, 1 + 7 = 8. So 12, and the 1 stays free.
- For 6 stalls: leave it, 14. Take it, 8 + 12 = **20**.

### Step 3: Walk back

Which stalls are they? Begin at the end. Has the number changed from one field to the next? Then this stall is in, and you jump over its neighbour. If not, go one step back.

20 is not 14, so stall 6 is in. Jump to field 4. 12 is equal to 12, so stall 4 is out. 12 is not 7, so stall 3 is in. Jump to field 1. 6 is not 0, so stall 1 is in.

### Step 4: Where this note is not enough

Here is a row of numbers: **5 2 8 6 3 6 9 7**. Cross out as few as you can, so that the rest *rises* from left to right.

Try the same note: "the longest rising row in the first `n` numbers". You have done the first five, the longest has 2 numbers, and now the 6 comes. May you add it?

It depends. After 2 3, you may. After 2 8, you may not. One note, two futures. The [test](/algorithms/dynamic-programming/finding-the-state/) fails, because the next decision depends on **what you took last**.

### Step 5: "It ends exactly here"

The repair is a trick that you will need again and again. Change the question a little, so that the last one is no secret any more:

> `ends_at(i)`: the longest rising row whose **last number is number `i`**.

Then you know what the row ends with, and the rule is easy. Before number `i` comes some earlier, smaller number `j`. Try all of them, take the longest, and add 1.

```text
number:       5   2   8   6   3   6   9   7
ends_at:      1   1   2   2   2   3   4   4
```

Look at the second 6. Smaller ones before it are 5, 2 and 3. The best of these is the 3, with a row of 2. So the 6 makes a row of 3: 2 3 6.

And the answer? Do not simply read the last field. Here it happens to hold the right number, 4. But put a 1 at the end of the row, and the last field says 1. The longest row may end *anywhere*, so take the largest number in the table.

### Step 6: The two notes side by side

| | The best of the first `n` | The best that ends exactly at `i` |
| --- | --- | --- |
| Use it when | the next decision needs to know only *how far* you are | the next decision needs to know *what came last* |
| Examples | the stalls, jobs that must not overlap | rising rows, the best stretch in a row |
| The answer is | in the last field | the best of all fields |
| Usual work | a few looks for each field | a look at all earlier ones |

If you do not know which one you need, begin with the first, and do the test.

### Step 7: Jump further back

Now jobs, with a beginning, an end, and money. You can do only one at a time.

```text
garden    8 ────── 11                              50 euros
shop      8 ───────── 12                           80
dog                      13 ──── 15                45
wedding            11 ──────────────────── 18      170
bar                                 16 ─────── 20  80
```

There is no row here. Make one: **sort them by their end.** Then it is take it or leave it again, but with one difference. When you take a job, you do not jump over exactly one neighbour. You jump back to the last job that is *already over* when this one begins.

- For the wedding, at 11 o'clock: only the garden is over. 170 + 50 = 220.
- For the bar, at 16 o'clock: three jobs are over, with a best of 125. That makes 80 + 125 = 205. Less than 220, so leave it.

The jobs are sorted by their end, so a [binary search](/algorithms/searching/binary-search/) finds this place quickly.

### Step 8: Small change, small repair

Once you understand the rule, a new wish costs you one line:

| New rule | What changes |
| --- | --- |
| *Two* free stalls after each one | `rent + most(n - 3)` |
| Not three in a row, but two are fine | the note must know how many you have just taken, see [States That Switch](/algorithms/dynamic-programming/modes/) |
| The stalls stand in a ring | solve two rows: once without the first stall, once without the last |
| At most 2 stalls in total | one more number on the note: how many are left |

### Step 9: Seen from another side

**A road with short cuts.** Let place 3 mean "the first three stalls are decided". "Leave it" is a road to the next place, for 0 euros. "Take it" is a short cut over one place, and it pays the rent:

```text
from 0:   to 1 for 0 euros    or to 2 for 6     (take stall 1, and 2 is blocked)
from 1:   to 2 for 0          or to 3 for 7
from 2:   to 3 for 0          or to 4 for 6
from 3:   to 4 for 0          or to 5 for 1
from 4:   to 5 for 0          or to 6 for 2
from 5:   to 6 for 0          or to the end for 8
```

The most money is the longest way to the end: from 0 to 2, 4, 5 and the end, 6 + 6 + 0 + 8. For the jobs, the short cuts have different lengths. For the rising row, there is a road from every number to every later, larger one. All three programs do the same thing: they go through the places from left to right, and write down at each one the best way to get there.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The stalls | The rising row |
| --- | --- | --- |
| Question | `most(n)`: the most money from the first `n` stalls | `ends_at(i)`: the longest rising row that ends with number `i` |
| Choices | leave stall `n`, or take it | which smaller number comes before, or none |
| Rule | the larger of `most(n - 1)` and `rent + most(n - 2)` | 1 + the largest `ends_at(j)` |
| Stop | no stalls: 0 | nothing smaller before it: 1 |
| Order | left to right | left to right |
| Answer | `most(6)` | the largest of all |
| Cost | `O(n)` | `O(n²)`, later `O(n log n)` |

</div>

## What people get wrong

- **"`most(n)` means that stall `n` is taken."** Mixing up the two notes is the most common mistake on this page. Say the sentence aloud before you write the rule: "the most from the *first n*", or "the best that *ends with* number i".
- **"Take the largest first."** Then 7 beats 6, and costs you two sixes. That gives 16 instead of 20.
- **"With *ends exactly here*, the answer is in the last field."** It is the best of all fields.
- **"`most(n - 2)` is always there."** Not for the first stall. The stop must cover everything that the rule looks at.
- **"The order is given."** For the jobs, *you* had to sort. If no order is given, look for one that turns "is allowed together" into "comes later".

## Try it yourself

{% include viz.html type="dp-table" problem="stalls" %}

1. Before each step, decide yourself: take it, or leave it?
2. Find four rents where the best plan leaves two neighbours free.
3. Choose **By asking**. Which field is finished first?

And the other note:

{% include viz.html type="dp-table" problem="rising" %}

1. Which earlier fields does the last number look at, and which ones does it skip?
2. Enter a row that only falls. What do all the fields say?

## In code

The stalls, recursive and iterative, with the walk back. The third function sees that a field needs only the two before it, and keeps no table at all.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(rent: list[int]) -> int:
    @cache
    def most(n: int) -> int:  # the most money with only the first n stalls
        if n <= 0:
            return 0
        return max(most(n - 1), rent[n - 1] + most(n - 2))

    return most(len(rent))


def iterative(rent: list[int]) -> tuple[int, list[int]]:
    most = [0, rent[0]]
    for n in range(2, len(rent) + 1):
        most.append(max(most[n - 1], rent[n - 1] + most[n - 2]))
    taken, n = [], len(rent)  # and now back: was stall number n worth it?
    while n > 0:
        if most[n] == most[n - 1]:
            n -= 1
        else:
            taken.append(n)
            n -= 2
    return most[-1], taken[::-1]


def two_numbers(rent: list[int]) -> int:
    before, now = 0, 0  # most(n - 2) and most(n - 1)
    for r in rent:
        before, now = now, max(now, r + before)
    return now


if __name__ == "__main__":
    rent = [6, 7, 6, 1, 2, 8]
    total, taken = iterative(rent)
    assert total == recursive(rent) == two_numbers(rent)
    print(f"{total} euros with the stalls", *taken)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The most money with only the first n stalls.
fn recursive(rent: &[u32], n: usize, known: &mut [Option<u32>]) -> u32 {
    if n == 0 {
        return 0;
    }
    if let Some(answer) = known[n] {
        return answer;
    }
    let without = recursive(rent, n - 1, known);
    let with = rent[n - 1] + recursive(rent, n.saturating_sub(2), known);
    known[n] = Some(without.max(with));
    without.max(with)
}

fn iterative(rent: &[u32]) -> (u32, Vec<usize>) {
    let mut most = vec![0, rent[0]];
    for n in 2..=rent.len() {
        most.push(most[n - 1].max(rent[n - 1] + most[n - 2]));
    }
    let (mut taken, mut n) = (vec![], rent.len()); // and now back: was stall number n worth it?
    while n > 0 {
        if most[n] == most[n - 1] {
            n -= 1;
        } else {
            taken.push(n);
            n = n.saturating_sub(2);
        }
    }
    taken.reverse();
    (most[rent.len()], taken)
}

fn two_numbers(rent: &[u32]) -> u32 {
    let (mut before, mut now) = (0, 0); // most(n - 2) and most(n - 1)
    for r in rent {
        (before, now) = (now, now.max(r + before));
    }
    now
}

fn main() {
    let rent = [6, 7, 6, 1, 2, 8];
    let (total, taken) = iterative(&rent);
    assert_eq!(
        total,
        recursive(&rent, rent.len(), &mut vec![None; rent.len() + 1])
    );
    assert_eq!(total, two_numbers(&rent));
    let numbers: Vec<String> = taken.iter().map(|n| n.to_string()).collect();
    println!("{total} euros with the stalls {}", numbers.join(" "));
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

func recursive(rent []int) int {
	known := map[int]int{-1: 0, 0: 0}
	var most func(n int) int // the most money with only the first n stalls
	most = func(n int) int {
		if answer, ok := known[n]; ok {
			return answer
		}
		known[n] = max(most(n-1), rent[n-1]+most(n-2))
		return known[n]
	}
	return most(len(rent))
}

func iterative(rent []int) (int, []int) {
	most := []int{0, rent[0]}
	for n := 2; n <= len(rent); n++ {
		most = append(most, max(most[n-1], rent[n-1]+most[n-2]))
	}
	var taken []int
	for n := len(rent); n > 0; { // and now back: was stall number n worth it?
		if most[n] == most[n-1] {
			n--
		} else {
			taken = append(taken, n)
			n -= 2
		}
	}
	slices.Reverse(taken)
	return most[len(rent)], taken
}

func twoNumbers(rent []int) int {
	before, now := 0, 0 // most(n-2) and most(n-1)
	for _, r := range rent {
		before, now = now, max(now, r+before)
	}
	return now
}

func main() {
	rent := []int{6, 7, 6, 1, 2, 8}
	total, taken := iterative(rent)
	if total != recursive(rent) || total != twoNumbers(rent) {
		panic("they disagree")
	}
	fmt.Printf("%d euros with the stalls %s\n", total, strings.Trim(fmt.Sprint(taken), "[]"))
}
```

</div>
</div>

```text
20 euros with the stalls 1 3 6
```

## Put it to work

### The longest rising row

It answers questions like these: how many of my running times got better and better? Which files can I keep in place, if I want to sort them with as few moves as possible?

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import cache


def recursive(row: list[int]) -> int:
    @cache
    def ends_at(i: int) -> int:  # the longest rising row whose LAST number is row[i]
        return 1 + max((ends_at(j) for j in range(i) if row[j] < row[i]), default=0)

    return max(ends_at(i) for i in range(len(row)))  # it may end anywhere


def iterative(row: list[int]) -> tuple[list[int], list[int]]:
    ends_at = [1] * len(row)
    before = [-1] * len(row)  # which number comes before this one? -1: none
    for i in range(len(row)):
        for j in range(i):
            if row[j] < row[i] and ends_at[j] + 1 > ends_at[i]:
                ends_at[i], before[i] = ends_at[j] + 1, j
    i, chosen = ends_at.index(max(ends_at)), []
    while i != -1:
        chosen.append(row[i])
        i = before[i]
    return ends_at, chosen[::-1]


if __name__ == "__main__":
    row = [5, 2, 8, 6, 3, 6, 9, 7]
    ends_at, chosen = iterative(row)
    assert recursive(row) == len(chosen)
    print("row:    ", *row)
    print("ends at:", *ends_at)
    print("longest:", *chosen)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The longest rising row whose LAST number is row[i].
fn ends_at(row: &[i32], i: usize, known: &mut [Option<usize>]) -> usize {
    if let Some(answer) = known[i] {
        return answer;
    }
    let mut longest = 0;
    for j in 0..i {
        if row[j] < row[i] {
            longest = longest.max(ends_at(row, j, known));
        }
    }
    known[i] = Some(longest + 1);
    longest + 1
}

fn recursive(row: &[i32]) -> usize {
    let known = &mut vec![None; row.len()];
    let lengths = (0..row.len()).map(|i| ends_at(row, i, known));
    lengths.max().unwrap() // it may end anywhere
}

fn iterative(row: &[i32]) -> (Vec<usize>, Vec<i32>) {
    let mut ends_at = vec![1; row.len()];
    let mut before = vec![None; row.len()]; // which number comes before this one?
    for i in 0..row.len() {
        for j in 0..i {
            if row[j] < row[i] && ends_at[j] + 1 > ends_at[i] {
                (ends_at[i], before[i]) = (ends_at[j] + 1, Some(j));
            }
        }
    }
    let longest = *ends_at.iter().max().unwrap();
    let mut place = ends_at.iter().position(|&n| n == longest);
    let mut chosen = vec![];
    while let Some(i) = place {
        chosen.push(row[i]);
        place = before[i];
    }
    chosen.reverse();
    (ends_at, chosen)
}

fn show<T: ToString>(items: &[T]) -> String {
    let words: Vec<String> = items.iter().map(T::to_string).collect();
    words.join(" ")
}

fn main() {
    let row = [5, 2, 8, 6, 3, 6, 9, 7];
    let (ends_at, chosen) = iterative(&row);
    assert_eq!(recursive(&row), chosen.len());
    println!("row:     {}", show(&row));
    println!("ends at: {}", show(&ends_at));
    println!("longest: {}", show(&chosen));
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

func recursive(row []int) (longest int) {
	known := map[int]int{}
	var endsAt func(i int) int // the longest rising row whose LAST number is row[i]
	endsAt = func(i int) int {
		if answer, ok := known[i]; ok {
			return answer
		}
		best := 0
		for j := range i {
			if row[j] < row[i] {
				best = max(best, endsAt(j))
			}
		}
		known[i] = best + 1
		return best + 1
	}
	for i := range row { // it may end anywhere
		longest = max(longest, endsAt(i))
	}
	return longest
}

func iterative(row []int) (endsAt, chosen []int) {
	endsAt = make([]int, len(row))
	before := make([]int, len(row)) // which number comes before this one? -1: none
	for i := range row {
		endsAt[i], before[i] = 1, -1
		for j := range i {
			if row[j] < row[i] && endsAt[j]+1 > endsAt[i] {
				endsAt[i], before[i] = endsAt[j]+1, j
			}
		}
	}
	for i := slices.Index(endsAt, slices.Max(endsAt)); i != -1; i = before[i] {
		chosen = append(chosen, row[i])
	}
	slices.Reverse(chosen)
	return endsAt, chosen
}

func show(items []int) string { return strings.Trim(fmt.Sprint(items), "[]") }

func main() {
	row := []int{5, 2, 8, 6, 3, 6, 9, 7}
	endsAt, chosen := iterative(row)
	if recursive(row) != len(chosen) {
		panic("they disagree")
	}
	fmt.Println("row:    ", show(row))
	fmt.Println("ends at:", show(endsAt))
	fmt.Println("longest:", show(chosen))
}
```

</div>
</div>

```text
row:     5 2 8 6 3 6 9 7
ends at: 1 1 2 2 2 3 4 4
longest: 2 3 6 9
```

For each number, it looks at all earlier ones. With 100,000 numbers, that is 5 billion looks. The page [Faster and Smaller](/algorithms/dynamic-programming/faster-and-smaller/) brings it down to a second.

### Jobs with money

Bookings of a hall, advertisements on a screen, appointments: things with a beginning, an end and a value, and only one at a time.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from bisect import bisect_right
from functools import cache

Job = tuple[int, int, int, str]  # end, start, euros, name


def recursive(jobs: list[Job]) -> int:
    jobs = sorted(jobs)

    @cache
    def most(n: int) -> int:  # the most money with only the first n jobs, sorted by end
        if n == 0:
            return 0
        _, start, euros, _ = jobs[n - 1]
        done = sum(1 for end, *_ in jobs if end <= start)  # so many are over when it starts
        return max(most(n - 1), euros + most(done))

    return most(len(jobs))


def iterative(jobs: list[Job]) -> tuple[int, list[str]]:
    jobs = sorted(jobs)
    ends = [end for end, *_ in jobs]
    most, done = [0], []
    for end, start, euros, _ in jobs:
        done.append(bisect_right(ends, start))  # the same number, by binary search
        most.append(max(most[-1], euros + most[done[-1]]))
    chosen, n = [], len(jobs)
    while n > 0:
        if most[n] == most[n - 1]:
            n -= 1
        else:
            chosen.append(jobs[n - 1][3])
            n = done[n - 1]
    return most[-1], chosen[::-1]


if __name__ == "__main__":
    jobs = [(12, 8, 80, "shop"), (11, 8, 50, "garden"), (18, 11, 170, "wedding"), (15, 13, 45, "dog"), (20, 16, 80, "bar")]
    total, chosen = iterative(jobs)
    assert total == recursive(jobs)
    print(total, "euros:", *chosen)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Clone, Copy)]
struct Job {
    start: u32,
    end: u32,
    euros: u32,
    name: &'static str,
}

/// How many of the jobs, sorted by end, are over at this time? A binary search.
fn done_by(jobs: &[Job], time: u32) -> usize {
    jobs.partition_point(|job| job.end <= time)
}

/// The most money with only the first n jobs, sorted by end.
fn recursive(jobs: &[Job], n: usize, known: &mut [Option<u32>]) -> u32 {
    if n == 0 {
        return 0;
    }
    if let Some(answer) = known[n] {
        return answer;
    }
    let job = jobs[n - 1];
    let without = recursive(jobs, n - 1, known);
    let with = job.euros + recursive(jobs, done_by(jobs, job.start), known);
    known[n] = Some(without.max(with));
    without.max(with)
}

fn iterative(jobs: &[Job]) -> (u32, Vec<&'static str>) {
    let mut most = vec![0];
    for (n, job) in jobs.iter().enumerate() {
        most.push(most[n].max(job.euros + most[done_by(jobs, job.start)]));
    }
    let (mut chosen, mut n) = (vec![], jobs.len());
    while n > 0 {
        if most[n] == most[n - 1] {
            n -= 1;
        } else {
            chosen.push(jobs[n - 1].name);
            n = done_by(jobs, jobs[n - 1].start);
        }
    }
    chosen.reverse();
    (most[jobs.len()], chosen)
}

fn main() {
    let job = |start, end, euros, name| Job {
        start,
        end,
        euros,
        name,
    };
    let mut jobs = vec![
        job(8, 12, 80, "shop"),
        job(8, 11, 50, "garden"),
        job(11, 18, 170, "wedding"),
        job(13, 15, 45, "dog"),
        job(16, 20, 80, "bar"),
    ];
    jobs.sort_by_key(|job| job.end);
    let (total, chosen) = iterative(&jobs);
    assert_eq!(
        total,
        recursive(&jobs, jobs.len(), &mut vec![None; jobs.len() + 1])
    );
    println!("{total} euros: {}", chosen.join(" "));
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
	"sort"
	"strings"
)

type job struct {
	start, end, euros int
	name              string
}

// doneBy: how many of the jobs, sorted by end, are over at this time? A binary search.
func doneBy(jobs []job, time int) int {
	return sort.Search(len(jobs), func(i int) bool { return jobs[i].end > time })
}

func recursive(jobs []job) int {
	known := map[int]int{0: 0}
	var most func(n int) int // the most money with only the first n jobs, sorted by end
	most = func(n int) int {
		if answer, ok := known[n]; ok {
			return answer
		}
		j := jobs[n-1]
		known[n] = max(most(n-1), j.euros+most(doneBy(jobs, j.start)))
		return known[n]
	}
	return most(len(jobs))
}

func iterative(jobs []job) (int, []string) {
	most := []int{0}
	for n, j := range jobs {
		most = append(most, max(most[n], j.euros+most[doneBy(jobs, j.start)]))
	}
	var chosen []string
	for n := len(jobs); n > 0; {
		if most[n] == most[n-1] {
			n--
		} else {
			chosen = append(chosen, jobs[n-1].name)
			n = doneBy(jobs, jobs[n-1].start)
		}
	}
	slices.Reverse(chosen)
	return most[len(jobs)], chosen
}

func main() {
	jobs := []job{{8, 12, 80, "shop"}, {8, 11, 50, "garden"}, {11, 18, 170, "wedding"}, {13, 15, 45, "dog"}, {16, 20, 80, "bar"}}
	slices.SortFunc(jobs, func(a, b job) int { return a.end - b.end })
	total, chosen := iterative(jobs)
	if total != recursive(jobs) {
		panic("they disagree")
	}
	fmt.Println(total, "euros:", strings.Join(chosen, " "))
}
```

{% endraw %}

</div>
</div>

```text
220 euros: garden wedding
```

If all jobs pay the *same*, you do not need any table. Then "always the one that ends first" is right, and [greedy](/algorithms/greedy/from-zero/) is enough. The different prices make it dynamic programming.

## How to recognise it

- **The things have an order,** like days, stalls or letters, or you can sort them.
- **At each one, you have a few choices,** often just "take it or leave it" or "where does the next piece begin?"
- **A choice blocks only what is close:** the neighbour, or what overlaps.

Then choose the note: does the next decision depend on what you took *last*? If so, use "ends exactly here".

## Check yourself

<details class="check">
<summary>A seventh stall for 5 euros is added. What is <code>most(7)</code>?</summary>
<p>Leave it: 20. Take it: 5 + most(5) = 5 + 14 = 19. So it stays 20.</p>
</details>

<details class="check">
<summary>After the row 5 2 8 6 3 6 9 7 comes a 10. What does its field say?</summary>
<p>All others are smaller, and the best of them is 4. So 5, for example with 2 3 6 9 10.</p>
</details>

<details class="check">
<summary>You look for the longest row that never <em>falls</em>, so equal numbers are allowed. What changes?</summary>
<p>One sign: <code>row[j] &lt;= row[i]</code>. The second 6 may now follow the first one.</p>
</details>

<details class="check">
<summary>Somebody forgets to sort the jobs. Why does the result go wrong?</summary>
<p>The jump back relies on “all jobs that are over by then stand at the front”. Without sorting, the first <code>n</code> jobs are just any <code>n</code> jobs, and the jump lands somewhere.</p>
</details>

<details class="check">
<summary>For <code>most(n)</code>, you need only the last two fields. What do you lose if you keep just those two numbers?</summary>
<p>The walk back. You know how much money it is, but not which stalls bring it in.</p>
</details>

## Practice

Decide first which of the two notes you need.

1. **The best days.** Your savings changed by -2, 1, -3, 4, -1, 2, 1, -5 and 4 euros. Which stretch of days in a row brought the most? (6, from 4 -1 2 1)
2. **Without spaces.** Can `nowhere` be split into words from `now`, `here`, `no`, `where`? Give one way. And `nowher`? (`no where`, and it cannot)
3. **In a ring.** The six stalls now stand in a circle, so the first and the last are neighbours. (16)
4. **Tickets.** You take the bus on days 1, 4, 6, 7, 8 and 20. A ticket for one day costs 2 euros, for 7 days 7 euros, for 30 days 15. How cheap can it get? (11)
5. **A tower of boxes.** A box may stand on another one only if it is smaller in width *and* depth. Boxes (width, depth, height): 4 4 5, 2 3 4, 3 3 6, 5 6 2, 1 1 3. How high can the tower get? (16)
6. **How many?** How many rising rows are there in 1 3 2 4? Single numbers count too. (11)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> “Ends today”: go on with yesterday's stretch, or begin anew. When is it better to begin anew?</p>
<p><strong>2.</strong> <code>ok(n)</code>: can the first <code>n</code> letters be split? Try every word as the last one: <code>text[:n].endswith(word)</code>.</p>
<p><strong>3.</strong> The first and the last can never both be in. So leave out one of them, once each.</p>
<p><strong>4.</strong> Decide about the first travel day: which ticket? It covers some of the next days, so jump over them.</p>
<p><strong>5.</strong> Sort the boxes. Then it is a rising row with heights instead of ones.</p>
<p><strong>6.</strong> The same table, with a sum instead of “the largest”.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
from functools import cache


def best_stretch(changes: list[int]) -> int:  # 1. ends today: go on, or begin anew
    here = best = changes[0]
    for change in changes[1:]:
        here = max(here, 0) + change
        best = max(best, here)
    return best


def split(text: str, words: list[str]) -> list[str] | None:  # 2. can text[:n] be divided?
    last: list[str | None] = [""] + [None] * len(text)
    for n in range(1, len(text) + 1):
        for word in words:
            if text[:n].endswith(word) and last[n - len(word)] is not None:
                last[n] = word
    parts, n = [], len(text)
    while n > 0:
        if last[n] is None:
            return None
        parts.append(last[n])
        n -= len(last[n])
    return parts[::-1]


def on_a_ring(rent: list[int]) -> int:  # 3. leave out the first, or leave out the last
    def line(row: list[int]) -> int:
        before = now = 0
        for r in row:
            before, now = now, max(now, r + before)
        return now

    return max(line(rent[1:]), line(rent[:-1]))


def tickets(days: list[int], prices: dict[int, int]) -> int:  # 4. cost(i): from travel day i on
    @cache
    def cost(i: int) -> int:
        if i == len(days):
            return 0
        return min(
            price + cost(sum(1 for d in days if d < days[i] + length))
            for length, price in prices.items()
        )

    return cost(0)


def tower(boxes: list[tuple[int, int, int]]) -> int:  # 5. sort, then "ends at" with heights
    boxes = sorted(boxes)
    high = [h for _, _, h in boxes]
    for i, (w, d, h) in enumerate(boxes):
        for j in range(i):
            if boxes[j][0] < w and boxes[j][1] < d:
                high[i] = max(high[i], high[j] + h)
    return max(high)


def how_many(row: list[int]) -> int:  # 6. a sum instead of a maximum
    ending: list[int] = []
    for i, number in enumerate(row):
        ending.append(1 + sum(ending[j] for j in range(i) if row[j] < number))
    return sum(ending)


if __name__ == "__main__":
    print(best_stretch([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    words = ["now", "here", "no", "where"]
    print(split("nowhere", words), split("nowher", words))
    # ['no', 'where'] None
    print(on_a_ring([6, 7, 6, 1, 2, 8]))  # 16
    print(tickets([1, 4, 6, 7, 8, 20], {1: 2, 7: 7, 30: 15}))  # 11
    print(tower([(4, 4, 5), (2, 3, 4), (3, 3, 6), (5, 6, 2), (1, 1, 3)]))  # 16
    print(how_many([1, 3, 2, 4]))  # 11
```

</details>
