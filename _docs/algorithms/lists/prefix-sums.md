---
title: Prefix Sums
description: Add up once from the left, and from then on every stretch costs a single subtraction. The same trick backwards changes whole stretches at once, and with a hash table it finds stretches that no sliding window can find.
level: Beginner
time: 40 min
prereqs:
  - /data-structures/foundations/dynamic-array/
next:
  - /data-structures/trees/fenwick-tree/
  - /algorithms/lists/monotonic-stack/
---

## The problem

You are driving on a motorway. How far is it from exit 12 to exit 47?

You would not add up the 35 distances in between. Next to the road, there are signs with the **kilometres from the beginning**. At exit 12 it says 88, and at exit 47 it says 301. So it is 213 kilometres. One subtraction.

Someone measured the road once and put up the signs. Since then, any distance can be read off, by anyone, at once.

Now take the rainfall of each day for a hundred years, and a website where people ask: how much rain was there from this day to that day? Adding up takes up to 36,500 steps per question. With signs along the road, it takes one.

## Building the idea

### Step 1: Put up the signs

```text
    rain:       3   1   4   1   5   9   2   6
    sums:     0   3   4   8   9  14  23  25  31
```

Each sum says how much there was **up to here**. Building it takes one pass: the last sum plus the next value.

At the very front is a **0**. That is not a mistake. Up to the beginning, nothing has fallen. This zero saves you a special case later, so do not leave it out.

### Step 2: Think of the gaps, not of the places

The sums stand *between* the values, like signs between two pieces of road. `sums[2]` stands behind two values. So:

```text
    from place 2 to place 5:    4 + 1 + 5 + 9 = 19

    sums[6] − sums[2]  =  23 − 4  =  19
```

`sums[6]` is everything in front of place 6. `sums[2]` is everything in front of place 2. The difference is what lies between them. If you say **"from 2 up to, but without, 6"**, there is no `+ 1` and no `− 1` anywhere. Both numbers are used as they are.

### Step 3: Turn it round

Now the opposite. A hotel gets bookings: 2 guests from night 0 to 2, 4 guests from night 2 to 5, and so on. How many are there each night? Writing each booking into every one of its nights takes a long time if they stay for a year.

So write down only the **changes**: two arrive on night 0, and two leave on night 3.

```text
    night:       0   1   2   3   4   5   6   7
    changes:    +2      +4  −2      +1  −4  −1
    guests:      2   2   6   4   4   5   1
```

Two entries for each booking, however long it is. At the end, add up once from the left. That gives the guests for every night.

This is called a *difference array*. It is the same trick in the other direction.

### Step 4: Which stretch has a certain sum?

Here is a harder one. Every day, money comes in or goes out. Which stretches add up to **exactly 20**?

A [sliding window](/algorithms/lists/sliding-window/) does not help, since there are negative numbers. But look at the sums. A stretch adds up to 20 if two sums **differ by 20**:

```text
sums[end] − sums[start] = 20      or:   sums[start] = sums[end] − 20
```

So go through once. For each new sum, ask a hash table: **how often has "this sum minus 20" occurred before?** Each time, there is a stretch that ends here. One pass, for all stretches at once.

Take these nine days, and look for the sum 20:

```text
    money:         50  −20   40  −60   30   10  −30   25   −5
    sums:      0   50   30   70   10   40   50   20   45   40

    sum so far     look for            found        stretch
        50            30          no
        30            10          no
        70            50          yes, once         −20 40
        10           −10          no
        40            20          no
        50            30          yes, once         40 −60 30 10
        20             0          yes, once         everything so far
        45            25          no
        40            20          yes, once         25 −5
```

Four stretches, and nobody had to try them all. The third hit is only found because the 0 at the front counts as a sum, too.

You will need this step again and again: a question about *stretches* becomes a question about *two values*.

## What people get wrong

- **"The first sum is the first value."** Then every stretch that begins at place 0 needs a special case. Start with 0.
- **"`sums[end] − sums[start − 1]`."** That is right if both ends belong to it and there is no zero at the front. Mixing both ways of counting is where the mistakes come from. Decide on one.
- **"If a value changes, I correct its sum."** *All* sums behind it have to be corrected, too.
- **"It works for the largest value, too."** No. You cannot subtract a maximum. It only works for things that can be undone: sums, counts, XOR, and products without zero.
- **"The sums are as small as the values."** A million values of a million each give a trillion. That does not fit into 32 bits.

## Try it yourself

{% include viz.html type="prefix-sums" %}

1. Press **Sum of this range**. Which part is too much, and what is subtracted?
2. Set **From place** to 0. What is subtracted now?
3. Press **Add amount to this range**. Only two places are written, below.
4. Set the start to 0 and the end to 8, and press it again. How many are written now?

## Operations and their cost

| | Time | Memory |
| --- | --- | --- |
| Build the sums | `O(n)` | `n + 1` numbers |
| Sum of any stretch | One subtraction | |
| Change one value | `O(n)`, since the sums behind it change | |
| Add to a whole stretch | Two additions | |
| Read off the result of all of them | `O(n)`, once | |
| Stretches with a certain sum | `O(n)` | A hash table |

If there are many changes **and** many questions, all mixed, use a [Fenwick tree](/data-structures/trees/fenwick-tree/). It does both in `O(log n)`.

## Build it by hand

### Build 1: Build the sums

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def running_sums(values: list[int]) -> list[int]:
    """sums[i] is the sum of the first i values. So sums[0] is 0."""
    sums = [0]
    for value in values:
        sums.append(sums[-1] + value)
    return sums
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// sums[i] is the sum of the first i values. So sums[0] is 0.
fn running_sums(values: &[i64]) -> Vec<i64> {
    let mut sums = vec![0];
    for value in values {
        sums.push(sums[sums.len() - 1] + value);
    }
    sums
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// runningSums: sums[i] is the sum of the first i values. So sums[0] is 0.
func runningSums(values []int) []int {
	sums := []int{0}
	for i, value := range values {
		sums = append(sums, sums[i]+value)
	}
	return sums
}
```

</div>
</div>

### Build 2: Any stretch

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def between(sums: list[int], start: int, end: int) -> int:
    """The sum of the values from place start up to, but without, place end."""
    return sums[end] - sums[start]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The sum of the values from place start up to, but without, place end.
fn between(sums: &[i64], start: usize, end: usize) -> i64 {
    sums[end] - sums[start]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// between is the sum of the values from place start up to, but without, place end.
func between(sums []int, start, end int) int { return sums[end] - sums[start] }
```

</div>
</div>

That is all. The rest of this page is about recognising where this one line helps.

### Build 3: Change whole stretches

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def add_to_ranges(n: int, bookings: list[tuple[int, int, int]]) -> list[int]:
    """Each booking adds an amount to all places from start up to, but without, end."""
    steps = [0] * (n + 1)
    for start, end, amount in bookings:
        steps[start] += amount  # from here on, more
        steps[end] -= amount  # and from here on, no longer
    return running_sums(steps)[1:-1]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Each booking adds an amount to all places from start up to, but without, end.
fn add_to_ranges(n: usize, bookings: &[(usize, usize, i64)]) -> Vec<i64> {
    let mut steps = vec![0; n + 1];
    for &(start, end, amount) in bookings {
        steps[start] += amount; // from here on, more
        steps[end] -= amount; // and from here on, no longer
    }
    running_sums(&steps)[1..=n].to_vec()
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Booking struct{ start, end, amount int }

// addToRanges: each booking adds an amount to all places from start up to, but without, end.
func addToRanges(n int, bookings ...Booking) []int {
	steps := make([]int, n+1)
	for _, b := range bookings {
		steps[b.start] += b.amount // from here on, more
		steps[b.end] -= b.amount   // and from here on, no longer
	}
	return runningSums(steps)[1 : n+1]
}
```

</div>
</div>

There is one place more than there are nights. Otherwise, a booking up to the last night would have nowhere to write its end. That is why both ends are cut off in the last line: the 0 at the front, and that extra place at the back.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
rain = [3, 1, 4, 1, 5, 9, 2, 6]
sums = running_sums(rain)
print("sums:", *sums)
print("places 2 to 5:", between(sums, 2, 6))
print("everything:   ", between(sums, 0, len(rain)))
assert all(between(sums, a, b) == sum(rain[a:b]) for b in range(9) for a in range(b + 1))

guests = add_to_ranges(7, [(0, 3, 2), (2, 6, 4), (5, 7, 1)])
print("guests per night:", *guests)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let show = |list: &[i64]| {
    list.iter()
        .map(i64::to_string)
        .collect::<Vec<_>>()
        .join(" ")
};
let rain = [3, 1, 4, 1, 5, 9, 2, 6];
let sums = running_sums(&rain);
println!("sums: {}", show(&sums));
println!("places 2 to 5: {}", between(&sums, 2, 6));
println!("everything:    {}", between(&sums, 0, rain.len()));
for b in 0..=8 {
    for a in 0..=b {
        assert_eq!(between(&sums, a, b), rain[a..b].iter().sum::<i64>());
    }
}

let guests = add_to_ranges(7, &[(0, 3, 2), (2, 6, 4), (5, 7, 1)]);
println!("guests per night: {}", show(&guests));
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
rain := []int{3, 1, 4, 1, 5, 9, 2, 6}
sums := runningSums(rain)
fmt.Println("sums:", show(sums))
fmt.Println("places 2 to 5:", between(sums, 2, 6))
fmt.Println("everything:   ", between(sums, 0, len(rain)))
for start := range rain {
	total := 0
	for i, value := range rain[start:] {
		total += value
		if between(sums, start, start+i+1) != total {
			panic("wrong sum")
		}
	}
}

guests := addToRanges(7, Booking{0, 3, 2}, Booking{2, 6, 4}, Booking{5, 7, 1})
fmt.Println("guests per night:", show(guests))
```

</div>
</div>

```text
sums: 0 3 4 8 9 14 23 25 31
places 2 to 5: 19
everything:    31
guests per night: 2 2 6 4 4 5 1
```

**Break it on purpose.**

**Break 1: leave out the zero at the front.**

```text
sums: 3 4 8 9 14 23 25 31
places 2 to 5: 17
IndexError: list index out of range
```

17 is wrong: it is the sum of the places 3 to 6. Everything has moved by one place. For "everything", the program at least stops, since there is no `sums[8]`. But ask for the places 0 to 6 in its stead. The answer is 28, and 25 would be right. No error, only a wrong number.

**Break 2: end one place too late.** Write the end to `steps[end + 1]`, because "up to night 5" sounds like it. Then every guest stays one night longer. And the last booking writes behind the end of the list. In Python and Go, the program stops. That is lucky, because otherwise you would have noticed only when the hotel is overbooked.

**Break 3: change a value afterwards.** Set `rain[3]` to 100, and ask for places 2 to 5 again. The answer is still 19. The signs along the road do not notice when the road is changed.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def running_sums(values: list[int]) -> list[int]:
    """sums[i] is the sum of the first i values. So sums[0] is 0."""
    sums = [0]
    for value in values:
        sums.append(sums[-1] + value)
    return sums


def between(sums: list[int], start: int, end: int) -> int:
    """The sum of the values from place start up to, but without, place end."""
    return sums[end] - sums[start]


def add_to_ranges(n: int, bookings: list[tuple[int, int, int]]) -> list[int]:
    """Each booking adds an amount to all places from start up to, but without, end."""
    steps = [0] * (n + 1)
    for start, end, amount in bookings:
        steps[start] += amount  # from here on, more
        steps[end] -= amount  # and from here on, no longer
    return running_sums(steps)[1:-1]


if __name__ == "__main__":
    rain = [3, 1, 4, 1, 5, 9, 2, 6]
    sums = running_sums(rain)
    print("sums:", *sums)
    print("places 2 to 5:", between(sums, 2, 6))
    print("everything:   ", between(sums, 0, len(rain)))
    assert all(between(sums, a, b) == sum(rain[a:b]) for b in range(9) for a in range(b + 1))

    guests = add_to_ranges(7, [(0, 3, 2), (2, 6, 4), (5, 7, 1)])
    print("guests per night:", *guests)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// sums[i] is the sum of the first i values. So sums[0] is 0.
fn running_sums(values: &[i64]) -> Vec<i64> {
    let mut sums = vec![0];
    for value in values {
        sums.push(sums[sums.len() - 1] + value);
    }
    sums
}

/// The sum of the values from place start up to, but without, place end.
fn between(sums: &[i64], start: usize, end: usize) -> i64 {
    sums[end] - sums[start]
}

/// Each booking adds an amount to all places from start up to, but without, end.
fn add_to_ranges(n: usize, bookings: &[(usize, usize, i64)]) -> Vec<i64> {
    let mut steps = vec![0; n + 1];
    for &(start, end, amount) in bookings {
        steps[start] += amount; // from here on, more
        steps[end] -= amount; // and from here on, no longer
    }
    running_sums(&steps)[1..=n].to_vec()
}

fn main() {
    let show = |list: &[i64]| {
        list.iter()
            .map(i64::to_string)
            .collect::<Vec<_>>()
            .join(" ")
    };
    let rain = [3, 1, 4, 1, 5, 9, 2, 6];
    let sums = running_sums(&rain);
    println!("sums: {}", show(&sums));
    println!("places 2 to 5: {}", between(&sums, 2, 6));
    println!("everything:    {}", between(&sums, 0, rain.len()));
    for b in 0..=8 {
        for a in 0..=b {
            assert_eq!(between(&sums, a, b), rain[a..b].iter().sum::<i64>());
        }
    }

    let guests = add_to_ranges(7, &[(0, 3, 2), (2, 6, 4), (5, 7, 1)]);
    println!("guests per night: {}", show(&guests));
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

// runningSums: sums[i] is the sum of the first i values. So sums[0] is 0.
func runningSums(values []int) []int {
	sums := []int{0}
	for i, value := range values {
		sums = append(sums, sums[i]+value)
	}
	return sums
}

// between is the sum of the values from place start up to, but without, place end.
func between(sums []int, start, end int) int { return sums[end] - sums[start] }

type Booking struct{ start, end, amount int }

// addToRanges: each booking adds an amount to all places from start up to, but without, end.
func addToRanges(n int, bookings ...Booking) []int {
	steps := make([]int, n+1)
	for _, b := range bookings {
		steps[b.start] += b.amount // from here on, more
		steps[b.end] -= b.amount   // and from here on, no longer
	}
	return runningSums(steps)[1 : n+1]
}

func main() {
	show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
	rain := []int{3, 1, 4, 1, 5, 9, 2, 6}
	sums := runningSums(rain)
	fmt.Println("sums:", show(sums))
	fmt.Println("places 2 to 5:", between(sums, 2, 6))
	fmt.Println("everything:   ", between(sums, 0, len(rain)))
	for start := range rain {
		total := 0
		for i, value := range rain[start:] {
			total += value
			if between(sums, start, start+i+1) != total {
				panic("wrong sum")
			}
		}
	}

	guests := addToRanges(7, Booking{0, 3, 2}, Booking{2, 6, 4}, Booking{5, 7, 1})
	fmt.Println("guests per night:", show(guests))
}
```

</div>
</div>

## In your standard library

| | |
| --- | --- |
| Python | `list(itertools.accumulate(values, initial=0))`, or `numpy.cumsum` |
| Rust | `scan` on an iterator |
| Go | None. Four lines. |

In Python, `accumulate` with `initial=0` is exactly Build 1. In spreadsheets, it is the "running total" column. In SQL: `SUM(x) OVER (ORDER BY day)`.

## Put it to work

### From when to when did it balance out?

*You have your income and expenses for each day. What is the longest stretch in which both were equal? And how many stretches add up to exactly 20?*

"Equal" means: the stretch adds up to 0. So the balance at its end is **the same as at its beginning**. For each balance, remember the *first* day on which it occurred. When it comes up again, there is a stretch.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter


def longest_even(money: list[int]) -> tuple[int, int]:
    """The longest stretch in which what came in equals what went out."""
    first_at, total, best = {0: 0}, 0, (0, 0)
    for end, amount in enumerate(money, start=1):
        total += amount
        if total not in first_at:
            first_at[total] = end  # new: remember the first time
        start = first_at[total]
        if end - start > best[1] - best[0]:
            best = (start, end)
    return best


def stretches_with(money: list[int], wanted: int) -> int:
    """How many stretches add up to exactly this?"""
    seen, total, count = Counter([0]), 0, 0
    for amount in money:
        total += amount
        count += seen[total - wanted]
        seen[total] += 1
    return count


if __name__ == "__main__":
    money = [50, -20, 40, -60, 30, 10, -30, 25, -5]
    start, end = longest_even(money)
    print(f"day {start} to day {end - 1}:", *money[start:end])
    print("stretches with exactly 20:", stretches_with(money, 20))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

/// The longest stretch in which what came in equals what went out.
fn longest_even(money: &[i64]) -> (usize, usize) {
    let (mut first_at, mut total, mut best) = (HashMap::from([(0, 0)]), 0, (0, 0));
    for (i, amount) in money.iter().enumerate() {
        total += amount;
        let start = *first_at.entry(total).or_insert(i + 1); // was the balance the same before?
        if i + 1 - start > best.1 - best.0 {
            best = (start, i + 1);
        }
    }
    best
}

/// How many stretches add up to exactly this?
fn stretches_with(money: &[i64], wanted: i64) -> usize {
    let (mut seen, mut total, mut count) = (HashMap::from([(0, 1)]), 0, 0);
    for amount in money {
        total += amount;
        count += seen.get(&(total - wanted)).unwrap_or(&0);
        *seen.entry(total).or_insert(0) += 1;
    }
    count
}

fn main() {
    let money = [50, -20, 40, -60, 30, 10, -30, 25, -5];
    let (start, end) = longest_even(&money);
    let days: Vec<_> = money[start..end].iter().map(i64::to_string).collect();
    println!("day {start} to day {}: {}", end - 1, days.join(" "));
    println!("stretches with exactly 20: {}", stretches_with(&money, 20));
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

// longestEven is the longest stretch in which what came in equals what went out.
func longestEven(money []int) (from, to int) {
	firstAt, total := map[int]int{0: 0}, 0
	for i, amount := range money {
		total += amount
		start, seen := firstAt[total] // was the balance the same before?
		if !seen {
			firstAt[total] = i + 1
		} else if i+1-start > to-from {
			from, to = start, i+1
		}
	}
	return from, to
}

// stretchesWith: how many stretches add up to exactly this?
func stretchesWith(money []int, wanted int) (count int) {
	seen, total := map[int]int{0: 1}, 0
	for _, amount := range money {
		total += amount
		count += seen[total-wanted]
		seen[total]++
	}
	return count
}

func main() {
	money := []int{50, -20, 40, -60, 30, 10, -30, 25, -5}
	start, end := longestEven(money)
	days := strings.Trim(fmt.Sprint(money[start:end]), "[]")
	fmt.Printf("day %d to day %d: %s\n", start, end-1, days)
	fmt.Println("stretches with exactly 20:", stretchesWith(money, 20))
}
```

</div>
</div>

```text
day 1 to day 5: -20 40 -60 30 10
stretches with exactly 20: 4
```

For the longest stretch, remember the first time only. For counting, count all of them. The entry for the balance 0 at the start is again the zero at the front of Step 1.

It is surprising where this helps. "As many wins as losses": count +1 and −1, and look for the longest stretch with the sum 0. "Divisible by 7": two sums with the same remainder.

### Where can we build?

*A map shows trees. Find the place for a house of 3 by 3 fields where the fewest trees have to be felled.*

This is the same in two dimensions. For each corner, store how many trees there are **above and to the left of it**. Then every rectangle takes four numbers:

```text
    ┌───────┬───────┐
    │   A   │   B   │       all − (A + B) − (A + C) + A
    ├───────┼───────┤
    │   C   │ wanted│       A was taken away twice, so add it once
    └───────┴───────┘
```

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
TREES = [
    "..#...#.",
    ".##....#",
    "....#...",
    "#..##..#",
    "...#...#",
]


def table(rows: list[str]) -> list[list[int]]:
    """sums[r][c]: how many trees in the first r rows and the first c columns?"""
    sums = [[0] * (len(rows[0]) + 1) for _ in range(len(rows) + 1)]
    for r, row in enumerate(rows):
        for c, place in enumerate(row):
            sums[r + 1][c + 1] = (place == "#") + sums[r][c + 1] + sums[r + 1][c] - sums[r][c]
    return sums


def count(sums: list[list[int]], top: int, left: int, bottom: int, right: int) -> int:
    """Trees in a rectangle. bottom and right do not belong to it."""
    return sums[bottom][right] - sums[top][right] - sums[bottom][left] + sums[top][left]


def emptiest(sums: list[list[int]], height: int, width: int) -> tuple[int, int, int]:
    """Where can we build with the fewest trees to fell?"""
    return min(
        (count(sums, r, c, r + height, c + width), r, c)
        for r in range(len(sums) - height)
        for c in range(len(sums[0]) - width)
    )


if __name__ == "__main__":
    sums = table(TREES)
    print("all trees:", count(sums, 0, 0, 5, 8))
    print("rows 2 to 4, columns 3 to 5:", count(sums, 2, 3, 5, 6))
    trees, row, column = emptiest(sums, 3, 3)
    print(f"best place for 3 by 3: row {row}, column {column}, {trees} trees")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const TREES: [&str; 5] = ["..#...#.", ".##....#", "....#...", "#..##..#", "...#...#"];

/// sums[r][c]: how many trees in the first r rows and the first c columns?
fn table(rows: &[&str]) -> Vec<Vec<usize>> {
    let mut sums = vec![vec![0; rows[0].len() + 1]; rows.len() + 1];
    for (r, row) in rows.iter().enumerate() {
        for (c, place) in row.bytes().enumerate() {
            sums[r + 1][c + 1] =
                usize::from(place == b'#') + sums[r][c + 1] + sums[r + 1][c] - sums[r][c];
        }
    }
    sums
}

/// Trees in a rectangle. bottom and right do not belong to it.
fn count(sums: &[Vec<usize>], top: usize, left: usize, bottom: usize, right: usize) -> usize {
    sums[bottom][right] + sums[top][left] - sums[top][right] - sums[bottom][left]
}

/// Where can we build with the fewest trees to fell?
fn emptiest(sums: &[Vec<usize>], height: usize, width: usize) -> (usize, usize, usize) {
    let columns = sums[0].len() - width;
    let places = (0..sums.len() - height).flat_map(|r| (0..columns).map(move |c| (r, c)));
    places
        .map(|(r, c)| (count(sums, r, c, r + height, c + width), r, c))
        .min()
        .unwrap()
}

fn main() {
    let sums = table(&TREES);
    println!("all trees: {}", count(&sums, 0, 0, 5, 8));
    println!("rows 2 to 4, columns 3 to 5: {}", count(&sums, 2, 3, 5, 6));
    let (trees, row, column) = emptiest(&sums, 3, 3);
    println!("best place for 3 by 3: row {row}, column {column}, {trees} trees");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

var trees = []string{"..#...#.", ".##....#", "....#...", "#..##..#", "...#...#"}

// table: sums[r][c] says how many trees are in the first r rows and the first c columns.
func table(rows []string) [][]int {
	sums := [][]int{make([]int, len(rows[0])+1)}
	for r, row := range rows {
		sums = append(sums, make([]int, len(row)+1))
		for c, place := range row {
			sums[r+1][c+1] = sums[r][c+1] + sums[r+1][c] - sums[r][c]
			if place == '#' {
				sums[r+1][c+1]++
			}
		}
	}
	return sums
}

// count: trees in a rectangle. bottom and right do not belong to it.
func count(sums [][]int, top, left, bottom, right int) int {
	return sums[bottom][right] - sums[top][right] - sums[bottom][left] + sums[top][left]
}

// emptiest: where can we build with the fewest trees to fell?
func emptiest(sums [][]int, height, width int) (fewest, row, column int) {
	fewest = count(sums, 0, 0, height, width)
	for r := range len(sums) - height {
		for c := range len(sums[0]) - width {
			if n := count(sums, r, c, r+height, c+width); n < fewest {
				fewest, row, column = n, r, c
			}
		}
	}
	return fewest, row, column
}

func main() {
	sums := table(trees)
	fmt.Println("all trees:", count(sums, 0, 0, 5, 8))
	fmt.Println("rows 2 to 4, columns 3 to 5:", count(sums, 2, 3, 5, 6))
	n, row, column := emptiest(sums, 3, 3)
	fmt.Printf("best place for 3 by 3: row %d, column %d, %d trees\n", row, column, n)
}
```

</div>
</div>

```text
all trees: 12
rows 2 to 4, columns 3 to 5: 4
best place for 3 by 3: row 0, column 3, 1 trees
```

The table itself is built with the same trick. For each corner: what is above, plus what is on the left, minus what was counted twice. And one more if there is a tree on the field itself.

Whether the house is 3 by 3 or 300 by 300, each place costs the same: three additions and subtractions.

In image processing, this is called an *integral image*. Blurring a photo means: for each point, the average of a square around it. With this table, a strong blur takes no longer than a weak one. The method that found faces in camera pictures in real time, published by Viola and Jones in 2001, was fast enough thanks to this table.

## Where it is used

- **Image processing**: blurring, and finding faces.
- **Databases and statistics**: running totals, and sums over any period.
- **Sorting by counting.** The places in [counting sort](/algorithms/searching/radix-sort/) are prefix sums.
- **Choosing at random with weights.** Add up the weights, draw a number, and find its place with a [binary search](/algorithms/searching/binary-search/).
- **Graphics cards.** Thousands of threads each write a different number of results. Prefix sums say where each one may begin.
- **Genes.** How often does `G` or `C` occur between two places?

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- The data does not change, and there are many questions.
- First all the changes, and then all the questions: a difference array.
- Stretches with a certain sum, also with negative values.
- Tables and pictures, in two dimensions.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Changes and questions are mixed. [Fenwick tree](/data-structures/trees/fenwick-tree/) or [segment tree](/data-structures/trees/segment-tree/).
- Largest or smallest value in a stretch. [Segment tree](/data-structures/trees/segment-tree/).
- One single question. Just add up.

</div>
</div>

## Drawbacks

- **One change ruins everything behind it.**
- **The numbers get large.** Use 64 bits.
- **Decimal numbers get inexact.** If you subtract two large sums to get a small one, the last digits are noise.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Values change all the time | [Fenwick tree](/data-structures/trees/fenwick-tree/) | Both in `O(log n)`. |
| Largest, smallest | [Segment tree](/data-structures/trees/segment-tree/) | Needs no subtracting. |
| All stretches of one fixed width | [Sliding window](/algorithms/lists/sliding-window/) | No extra memory. |
| The stretch with the largest sum | One pass, with "go on or begin anew" | See [Decisions Along a Line](/algorithms/dynamic-programming/along-a-line/). |

## How to recognise it

| You read | What it means |
| --- | --- |
| "from day a to day b", asked again and again | Prepare once, and subtract each time. |
| "3 euros more for all seats from 20 to 45", many times, then one look | The other way round: a difference array. |
| "as many of these as of those" | Count +1 and −1, and look for the same total twice. |

**Change one sentence.** "Which seven days in a row had the most rain?" The width is fixed and you ask once, so a [window](/algorithms/lists/sliding-window/) will do. "How much rain fell from day a to day b?", for a thousand pairs of days. That is prefix sums. "And yesterday's value was wrong." Now it is a [Fenwick tree](/data-structures/trees/fenwick-tree/).

**The question that decides.** Do the *questions* change, while the *data* stays?

## Check yourself

<details class="check">
<summary>The sums are 0, 5, 7, 7, 12. What are the values?</summary>
<p>5, 2, 0, 5: the differences of neighbours.</p>
</details>

<details class="check">
<summary>How do you get the sum of the last three of 100 values?</summary>
<p><code>sums[100] − sums[97]</code>.</p>
</details>

<details class="check">
<summary>Two sums are equal. What does that say?</summary>
<p>What lies between them adds up to 0.</p>
</details>

<details class="check">
<summary>1,000 discounts each apply to a range of products. Afterwards, you want all prices. How many steps are that with 50,000 products?</summary>
<p>2,000 for the discounts, and 50,000 for adding up.</p>
</details>

<details class="check">
<summary>Why does it not work for the largest value?</summary>
<p>From "the largest of all is 9" and "the largest in the front part is 9", you cannot tell what the largest one in the rest is.</p>
</details>

## Practice

The expected results are in brackets.

1. **The balance point.** At which place is the sum on the left equal to the sum on the right? The value at the place itself does not count. (In `1 7 3 6 5 6` at place 3. In `2 1 -1` at place 0. In `1 2 3` nowhere)
2. **Everything except this one.** For each place, the product of all *other* values, without dividing. (`2 3 4 5` gives `60 40 30 24`, and `2 0 4` gives `0 8 0`)
3. **As many zeros as ones.** The longest such stretch. (In `0 1 1 0 1 1 1 0` it has length 4. In `1 1` there is none, so 0)
4. **Divisible by `k`.** How many stretches have a sum that can be divided by `k`? (In `4 5 0 -2 -3 1` with `k = 5`, there are 7)
5. **A lottery with weights.** Prizes with the weights 5, 3 and 2. Draw one at random. (In 10,000 draws, about 5,000, 3,000 and 2,000)
6. **Overbooked?** A bus has 40 seats. For each booking, you know where people get on and off. Is it ever too full? (30 people from stop 0 to 3, 15 from 2 to 5, and 20 from 3 to 6: yes, 45 between stop 2 and 3. Without the 15: no)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> <code>sums[i]</code> is on the left, and <code>sums[n] − sums[i + 1]</code> on the right.</p>
<p><strong>2.</strong> A running product from the left, and one from the right. Multiply them.</p>
<p><strong>3.</strong> Count a zero as −1. Then look for the longest stretch with the sum 0.</p>
<p><strong>4.</strong> Two sums with the same remainder. Count how often each remainder has occurred. The sum 0 at the very beginning counts, too. In Rust and Go, the remainder of a negative number can be negative: add <code>k</code>, and take the remainder once more.</p>
<p><strong>5.</strong> The sums are 5, 8, 10. Draw a number from 0 to 9, and find the first sum above it.</p>
<p><strong>6.</strong> A difference array over the stops.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from bisect import bisect_right
from collections import Counter


def balance(values: list[int]) -> int | None:  # 1.
    sums = running_sums(values)
    for i in range(len(values)):
        if sums[i] == sums[-1] - sums[i + 1]:
            return i
    return None


# 2. what is before, what is behind
def all_others(values: list[int]) -> list[int]:
    out, product = [], 1
    for value in values:
        out.append(product)
        product *= value
    product = 1
    for i in range(len(values) - 1, -1, -1):
        out[i] *= product
        product *= values[i]
    return out


# 3. when did we have this sum first?
def zeros_and_ones(bits: list[int]) -> int:
    first = {0: 0}  # sum -> how many values were behind it
    total = best = 0
    for count, bit in enumerate(bits, start=1):
        total += 1 if bit == 1 else -1
        if total in first:
            best = max(best, count - first[total])
        else:
            first[total] = count
    return best


def divisible(values: list[int], k: int) -> int:  # 4. the same remainder twice
    seen, found = Counter(), 0
    for total in running_sums(values):  # it begins with the 0
        found += seen[total % k]
        seen[total % k] += 1
    return found


def draw(weights: list[int], number: int) -> int:  # 5. the first sum above it
    return bisect_right(running_sums(weights)[1:], number)


def fullest(stops: int, bookings: list[tuple[int, int, int]]) -> int:  # 6.
    return max(add_to_ranges(stops, bookings))


if __name__ == "__main__":
    print(balance([1, 7, 3, 6, 5, 6]), balance([2, 1, -1]), balance([1, 2, 3]))
    print(all_others([2, 3, 4, 5]), all_others([2, 0, 4]))
    print(zeros_and_ones([0, 1, 1, 0, 1, 1, 1, 0]), zeros_and_ones([1, 1]))
    print(divisible([4, 5, 0, -2, -3, 1], 5))
    weights, prizes, x = [5, 3, 2], [0, 0, 0], 1
    for _ in range(10_000):
        x = x * 48271 % 2147483647
        prizes[draw(weights, x % sum(weights))] += 1
    print(prizes)
    bookings = [(0, 3, 30), (2, 5, 15), (3, 6, 20)]
    print(fullest(6, bookings), fullest(6, [bookings[0], bookings[2]]))
```

In exercise 5, the number 5 must already win the second prize, since the first one has the five numbers from 0 to 4. That is why the question is “the first sum *above* it”, and not “at least”.

</details>
