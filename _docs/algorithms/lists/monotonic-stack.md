---
title: Monotonic Stack
description: For each day, when does it get warmer? Let the days without an answer wait on a stack, and the next warm day answers many of them at once. A small pattern that solves a whole family of problems which look hopeless at first.
level: Intermediate
time: 40 min
prereqs:
  - /data-structures/lists/stack/
  - /algorithms/lists/sliding-window/
next:
  - /algorithms/lists/intervals/
  - /algorithms/dynamic-programming/from-zero/
---

## The problem

Here are the temperatures of eight days:

```text
    day:        0   1   2   3   4   5   6   7
    degrees:   20  21  18  16  19  23  17  22
```

For each day: **how long does it take until it is warmer?** On day 1 it is 21 degrees, and only day 5 is warmer. So the answer is 4 days.

The simple way: from each day, look ahead until you find a warmer one. But if it gets colder every day for a year, each day looks ahead to the end and finds nothing. For `n` days, that is up to `n²/2` steps, and nearly all of them read what others have read before.

## Building the idea

### Step 1: Turn the question round

Do not ask from day 1: "when does it get warmer?" Stand on day 5 and ask: **"for whom am I the answer?"**

Day 5 has 23 degrees. It is the answer for all earlier days that are colder and **are still waiting**. So we only need to remember who is waiting.

### Step 2: Who is waiting?

Go from left to right, and write down the days that have no answer yet:

```text
    day 0: 20        waiting: 20
    day 1: 21        20 has its answer.  waiting: 21
    day 2: 18        waiting: 21 18
    day 3: 16        waiting: 21 18 16
    day 4: 19        16 and 18 have their answers.  waiting: 21 19
```

Look at the row of those who wait. It always gets **colder** from left to right. That is no accident. If a warmer day had come after a colder one, the colder one would have its answer and would be gone.

### Step 3: Only look at the last one

Since the coldest is always the last one in the row, a new day only has to look at **that one**:

- The new day is warmer: the last one has its answer. Remove it, and look at the next.
- It is not warmer: then it is not warmer than any of the others either. Stop.

Then the new day joins the row, at the end.

Adding at the end, taking from the end: that is a [stack](/data-structures/lists/stack/). And because its values always go in one direction, it is called a **monotonic stack**.

### Step 4: Count the work

There is a loop in the loop again. But each day goes onto the stack **once**, and comes off **at most once**. That is at most `2n` steps. You know this argument from the [sliding window](/algorithms/lists/sliding-window/).

### Step 5: What is below is an answer, too

When the new day has removed all colder ones, somebody may still be on the stack. Who is that? It is **the last day before today that was at least as warm**.

So we get two answers from one pass. For each day: how far back, and how far ahead, was it the warmest? Day 4, with 19 degrees, is the warmest from day 2 to day 4. Before that is day 1, with 21, and after it is day 5, with 23.

"How far does this value rule in both directions?" is the question behind the harder problems of this kind. One of them comes below.

### Step 6: Four kinds

| You look for the next one that is … | On the stack, the values go … |
| --- | --- |
| larger | down |
| smaller | up |
| larger, or equal | strictly down |
| smaller, or equal | strictly up |

Do not learn the table. Ask: *who gets an answer from the new one?* Those have to go.

## What people get wrong

- **"Put the values on the stack."** You usually need the *places*, for the distance. From the place, you get the value.
- **"Equal values do not matter."** `<` or `<=` decides whether a day with the same temperature counts as an answer.
- **"Those who are left at the end are forgotten."** They have the answer "never". For some problems, they need a last step of their own.
- **"The stack is sorted, so I could use it for a binary search."** You can indeed. But for this question, looking at the top is enough.
- **"I have to think of this trick on my own."** Hardly anyone does. But once you know it, you recognise it: *for each item, the nearest one that is larger or smaller*.

## Try it yourself

{% include viz.html type="monotonic-stack" %}

1. On day 4, two days get their answer. Why is day 1 not looked at any further?
2. Look at the stack at any moment. How do the temperatures go from the bottom to the top?
3. Type `30 28 25 20 15`. How many comparisons are needed, and how tall does the stack get?
4. Type `15 20 25 28 30`. And now?

## Operations and their cost

| | Time | Memory |
| --- | --- | --- |
| Look ahead from each day | `O(n²)` | None |
| Monotonic stack | `O(n)`: at most `2n` steps | Up to `n` places |
| Largest value of each window, with a deque | `O(n)` | Up to the width |

## Build it by hand

### Build 1: The next warmer day

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def next_warmer(days: list[int]) -> list[int | None]:
    """For each day: on which later day is it warmer for the first time?"""
    answer: list[int | None] = [None] * len(days)
    waiting: list[int] = []  # the numbers of days without an answer, colder and colder
    for today, degrees in enumerate(days):
        while waiting and days[waiting[-1]] < degrees:
            answer[waiting.pop()] = today
        waiting.append(today)
    return answer
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// For each day: on which later day is it warmer for the first time?
fn next_warmer(days: &[i32]) -> Vec<Option<usize>> {
    let mut answer = vec![None; days.len()];
    let mut waiting: Vec<usize> = Vec::new(); // days without an answer, colder and colder
    for (today, &degrees) in days.iter().enumerate() {
        while let Some(day) = waiting.pop_if(|day| days[*day] < degrees) {
            answer[day] = Some(today);
        }
        waiting.push(today);
    }
    answer
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
const never = -1

// nextWarmer: for each day, on which later day is it warmer for the first time?
func nextWarmer(days []int) []int {
	answer := make([]int, len(days))
	var waiting []int // days without an answer, colder and colder
	for today, degrees := range days {
		for len(waiting) > 0 && days[waiting[len(waiting)-1]] < degrees {
			answer[waiting[len(waiting)-1]] = today
			waiting = waiting[:len(waiting)-1]
		}
		answer[today] = never
		waiting = append(waiting, today)
	}
	return answer
}
```

</div>
</div>

### Build 2: Both directions in one pass

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def warmer_around(days: list[int]) -> list[tuple[int | None, int | None]]:
    """The last day before that was at least as warm, and the first later one that is warmer."""
    before: list[int | None] = []
    after: list[int | None] = [None] * len(days)
    waiting: list[int] = []
    for today, degrees in enumerate(days):
        while waiting and days[waiting[-1]] < degrees:
            after[waiting.pop()] = today
        before.append(waiting[-1] if waiting else None)  # whoever is left is warm enough
        waiting.append(today)
    return list(zip(before, after))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The last day before that was at least as warm, and the first later one that is warmer.
fn warmer_around(days: &[i32]) -> Vec<(Option<usize>, Option<usize>)> {
    let mut around = vec![(None, None); days.len()];
    let mut waiting: Vec<usize> = Vec::new();
    for (today, &degrees) in days.iter().enumerate() {
        while let Some(day) = waiting.pop_if(|day| days[*day] < degrees) {
            around[day].1 = Some(today);
        }
        around[today].0 = waiting.last().copied(); // whoever is left is warm enough
        waiting.push(today);
    }
    around
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// warmerAround: the last day before that was at least as warm, and the first later one that is warmer.
func warmerAround(days []int) (before, after []int) {
	before, after = make([]int, len(days)), make([]int, len(days))
	var waiting []int
	for today, degrees := range days {
		for len(waiting) > 0 && days[waiting[len(waiting)-1]] < degrees {
			after[waiting[len(waiting)-1]] = today
			waiting = waiting[:len(waiting)-1]
		}
		before[today], after[today] = never, never
		if len(waiting) > 0 {
			before[today] = waiting[len(waiting)-1] // whoever is left is warm enough
		}
		waiting = append(waiting, today)
	}
	return before, after
}
```

</div>
</div>

The only new line is the one that looks at the stack **after** the colder ones are gone.

### Build 3: A queue that is also a stack

The largest value in a sliding window works in the same way, with one addition: days can also be **too old**. So they leave at the front, too. You can see it in the second problem below.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
days = [20, 21, 18, 16, 19, 23, 17, 22]
for today, later in enumerate(next_warmer(days)):
    wait = "never" if later is None else f"in {later - today} days"
    print(f"day {today}, {days[today]} degrees: warmer {wait}")
before, after = warmer_around(days)[4]
print(f"day 4 is the warmest between day {before} and day {after}")

x = 1
for _ in range(300):  # compare with looking ahead from every day
    days = [(x := x * 48271 % 2147483647) // 1024 % 8 for _ in range(12)]
    simple = [next((j for j in range(i, 12) if days[j] > days[i]), None) for i in range(12)]
    assert next_warmer(days) == simple == [after for _, after in warmer_around(days)]
print("right for 300 random lists")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let days = [20, 21, 18, 16, 19, 23, 17, 22];
for (today, later) in next_warmer(&days).into_iter().enumerate() {
    let wait = later.map_or("never".to_string(), |later| {
        format!("in {} days", later - today)
    });
    println!("day {today}, {} degrees: warmer {wait}", days[today]);
}
let (before, after) = warmer_around(&days)[4];
println!(
    "day 4 is the warmest between day {} and day {}",
    before.unwrap(),
    after.unwrap()
);

let mut x = 1i64;
for _ in 0..300 {
    let mut next = || {
        x = x * 48271 % 2147483647;
        (x / 1024 % 8) as i32
    };
    let days: Vec<i32> = (0..12).map(|_| next()).collect(); // compare with looking ahead
    let ahead = |i: usize| (i..12).find(|&j| days[j] > days[i]);
    let simple: Vec<_> = (0..12).map(ahead).collect();
    assert_eq!(next_warmer(&days), simple);
    assert!(warmer_around(&days).iter().map(|pair| pair.1).eq(simple));
}
println!("right for 300 random lists");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
days := []int{20, 21, 18, 16, 19, 23, 17, 22}
for today, later := range nextWarmer(days) {
	wait := "never"
	if later != never {
		wait = fmt.Sprintf("in %d days", later-today)
	}
	fmt.Printf("day %d, %d degrees: warmer %s\n", today, days[today], wait)
}
before, after := warmerAround(days)
fmt.Printf("day 4 is the warmest between day %d and day %d\n", before[4], after[4])

x := 1
for range 300 { // compare with looking ahead from every day
	days, simple := make([]int, 12), make([]int, 12)
	for i := range days {
		x = x * 48271 % 2147483647
		days[i] = x / 1024 % 8
	}
	for i := range days {
		simple[i] = slices.IndexFunc(days[i:], func(d int) bool { return d > days[i] })
		if simple[i] != never {
			simple[i] += i
		}
	}
	_, after := warmerAround(days)
	if !slices.Equal(nextWarmer(days), simple) || !slices.Equal(after, simple) {
		panic("wrong")
	}
}
fmt.Println("right for 300 random lists")
```

</div>
</div>

```text
day 0, 20 degrees: warmer in 1 days
day 1, 21 degrees: warmer in 4 days
day 2, 18 degrees: warmer in 2 days
day 3, 16 degrees: warmer in 1 days
day 4, 19 degrees: warmer in 1 days
day 5, 23 degrees: warmer never
day 6, 17 degrees: warmer in 1 days
day 7, 22 degrees: warmer never
day 4 is the warmest between day 1 and day 5
right for 300 random lists
```

**Break it on purpose.**

**Break 1: look at the top only once.** Use `if` in place of `while`.

```text
day 0, 20 degrees: warmer in 1 days
day 1, 21 degrees: warmer never
day 2, 18 degrees: warmer never
day 3, 16 degrees: warmer in 1 days
day 4, 19 degrees: warmer in 1 days
```

Day 2 should have got its answer from day 4, together with day 3. Now it stays on the stack, and later on it is even in the way.

**Break 2: do not let the new day wait.** Push only if the stack is empty. Then the days in between are never asked, and most have the answer "never".

**Break 3: `<=` in place of `<`.** Then a day with 20 degrees counts as "warmer" than another one with 20. In the example, no temperature occurs twice, so you would not notice. The random test uses only eight different values, and notices at once.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def next_warmer(days: list[int]) -> list[int | None]:
    """For each day: on which later day is it warmer for the first time?"""
    answer: list[int | None] = [None] * len(days)
    waiting: list[int] = []  # the numbers of days without an answer, colder and colder
    for today, degrees in enumerate(days):
        while waiting and days[waiting[-1]] < degrees:
            answer[waiting.pop()] = today
        waiting.append(today)
    return answer


def warmer_around(days: list[int]) -> list[tuple[int | None, int | None]]:
    """The last day before that was at least as warm, and the first later one that is warmer."""
    before: list[int | None] = []
    after: list[int | None] = [None] * len(days)
    waiting: list[int] = []
    for today, degrees in enumerate(days):
        while waiting and days[waiting[-1]] < degrees:
            after[waiting.pop()] = today
        before.append(waiting[-1] if waiting else None)  # whoever is left is warm enough
        waiting.append(today)
    return list(zip(before, after))


if __name__ == "__main__":
    days = [20, 21, 18, 16, 19, 23, 17, 22]
    for today, later in enumerate(next_warmer(days)):
        wait = "never" if later is None else f"in {later - today} days"
        print(f"day {today}, {days[today]} degrees: warmer {wait}")
    before, after = warmer_around(days)[4]
    print(f"day 4 is the warmest between day {before} and day {after}")

    x = 1
    for _ in range(300):  # compare with looking ahead from every day
        days = [(x := x * 48271 % 2147483647) // 1024 % 8 for _ in range(12)]
        simple = [next((j for j in range(i, 12) if days[j] > days[i]), None) for i in range(12)]
        assert next_warmer(days) == simple == [after for _, after in warmer_around(days)]
    print("right for 300 random lists")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// For each day: on which later day is it warmer for the first time?
fn next_warmer(days: &[i32]) -> Vec<Option<usize>> {
    let mut answer = vec![None; days.len()];
    let mut waiting: Vec<usize> = Vec::new(); // days without an answer, colder and colder
    for (today, &degrees) in days.iter().enumerate() {
        while let Some(day) = waiting.pop_if(|day| days[*day] < degrees) {
            answer[day] = Some(today);
        }
        waiting.push(today);
    }
    answer
}

/// The last day before that was at least as warm, and the first later one that is warmer.
fn warmer_around(days: &[i32]) -> Vec<(Option<usize>, Option<usize>)> {
    let mut around = vec![(None, None); days.len()];
    let mut waiting: Vec<usize> = Vec::new();
    for (today, &degrees) in days.iter().enumerate() {
        while let Some(day) = waiting.pop_if(|day| days[*day] < degrees) {
            around[day].1 = Some(today);
        }
        around[today].0 = waiting.last().copied(); // whoever is left is warm enough
        waiting.push(today);
    }
    around
}

fn main() {
    let days = [20, 21, 18, 16, 19, 23, 17, 22];
    for (today, later) in next_warmer(&days).into_iter().enumerate() {
        let wait = later.map_or("never".to_string(), |later| {
            format!("in {} days", later - today)
        });
        println!("day {today}, {} degrees: warmer {wait}", days[today]);
    }
    let (before, after) = warmer_around(&days)[4];
    println!(
        "day 4 is the warmest between day {} and day {}",
        before.unwrap(),
        after.unwrap()
    );

    let mut x = 1i64;
    for _ in 0..300 {
        let mut next = || {
            x = x * 48271 % 2147483647;
            (x / 1024 % 8) as i32
        };
        let days: Vec<i32> = (0..12).map(|_| next()).collect(); // compare with looking ahead
        let ahead = |i: usize| (i..12).find(|&j| days[j] > days[i]);
        let simple: Vec<_> = (0..12).map(ahead).collect();
        assert_eq!(next_warmer(&days), simple);
        assert!(warmer_around(&days).iter().map(|pair| pair.1).eq(simple));
    }
    println!("right for 300 random lists");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
)

const never = -1

// nextWarmer: for each day, on which later day is it warmer for the first time?
func nextWarmer(days []int) []int {
	answer := make([]int, len(days))
	var waiting []int // days without an answer, colder and colder
	for today, degrees := range days {
		for len(waiting) > 0 && days[waiting[len(waiting)-1]] < degrees {
			answer[waiting[len(waiting)-1]] = today
			waiting = waiting[:len(waiting)-1]
		}
		answer[today] = never
		waiting = append(waiting, today)
	}
	return answer
}

// warmerAround: the last day before that was at least as warm, and the first later one that is warmer.
func warmerAround(days []int) (before, after []int) {
	before, after = make([]int, len(days)), make([]int, len(days))
	var waiting []int
	for today, degrees := range days {
		for len(waiting) > 0 && days[waiting[len(waiting)-1]] < degrees {
			after[waiting[len(waiting)-1]] = today
			waiting = waiting[:len(waiting)-1]
		}
		before[today], after[today] = never, never
		if len(waiting) > 0 {
			before[today] = waiting[len(waiting)-1] // whoever is left is warm enough
		}
		waiting = append(waiting, today)
	}
	return before, after
}

func main() {
	days := []int{20, 21, 18, 16, 19, 23, 17, 22}
	for today, later := range nextWarmer(days) {
		wait := "never"
		if later != never {
			wait = fmt.Sprintf("in %d days", later-today)
		}
		fmt.Printf("day %d, %d degrees: warmer %s\n", today, days[today], wait)
	}
	before, after := warmerAround(days)
	fmt.Printf("day 4 is the warmest between day %d and day %d\n", before[4], after[4])

	x := 1
	for range 300 { // compare with looking ahead from every day
		days, simple := make([]int, 12), make([]int, 12)
		for i := range days {
			x = x * 48271 % 2147483647
			days[i] = x / 1024 % 8
		}
		for i := range days {
			simple[i] = slices.IndexFunc(days[i:], func(d int) bool { return d > days[i] })
			if simple[i] != never {
				simple[i] += i
			}
		}
		_, after := warmerAround(days)
		if !slices.Equal(nextWarmer(days), simple) || !slices.Equal(after, simple) {
			panic("wrong")
		}
	}
	fmt.Println("right for 300 random lists")
}
```

</div>
</div>

## In your standard library

There is no such function. A list, `Vec` or slice serves as the stack, as always. Rust has `pop_if` since 1.86: take the top off, but only if a condition holds. It fits this pattern exactly.

## Put it to work

### The largest poster

*Houses of different heights stand side by side. A rectangular poster shall be as large as possible, and must not stick out above any house.*

```text
              ██
           ██ ██
           ██ ██
           ██ ██    ██
     ██    ██ ██ ██ ██
     ██ ██ ██ ██ ██ ██
      2  1  5  6  2  3
```

The best poster is as high as one of the houses. Otherwise you could still make it higher. So for each house, ask: if the poster is as high as **this** one, how wide can it be? It reaches in both directions until a **lower** house comes.

Take house 2, which is 5 high. The house in front of it is lower, so the poster cannot begin any earlier. Behind it comes a 6, which is no problem. Then comes a 2, so the poster has to end there. It is 2 houses wide, and that makes 10 square metres.

"The last lower one before me, and the first lower one after me": that is the question from Step 5, with "lower" in place of "warmer". So here is Build 2 once more, turned round:

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def poster_around(houses: list[int]) -> list[tuple[int, int]]:
    """For each house: where its poster begins, and the place just behind it."""
    starts = [0] * len(houses)
    ends = [len(houses)] * len(houses)  # nobody is lower: up to the end of the street
    waiting: list[int] = []  # the numbers of houses, higher and higher
    for place, height in enumerate(houses):
        while waiting and houses[waiting[-1]] > height:
            ends[waiting.pop()] = place  # here comes a lower one: its poster ends in front of it
        if waiting:
            starts[place] = waiting[-1] + 1  # who is left is not higher: it begins behind that one
        waiting.append(place)
    return list(zip(starts, ends))


if __name__ == "__main__":
    houses = [2, 1, 5, 6, 2, 3]
    for height, (start, end) in zip(houses, poster_around(houses)):
        width = end - start
        print(f"{height} high: from house {start}, {width} wide, {height * width} square metres")
    x = 1
    for _ in range(300):  # compare with trying every stretch
        houses = [(x := x * 48271 % 2147483647) // 1024 % 9 for _ in range(10)]
        every = [min(houses[i:j]) * (j - i) for j in range(1, 11) for i in range(j)]
        assert max(h * (b - a) for h, (a, b) in zip(houses, poster_around(houses))) == max(every)
    print("right for 300 random streets")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// For each house: where its poster begins, and the place just behind it.
fn poster_around(houses: &[usize]) -> Vec<(usize, usize)> {
    let mut around = vec![(0, houses.len()); houses.len()]; // nobody is lower: the whole street
    let mut waiting: Vec<usize> = Vec::new(); // the numbers of houses, higher and higher
    for (place, &height) in houses.iter().enumerate() {
        while let Some(higher) = waiting.pop_if(|last| houses[*last] > height) {
            around[higher].1 = place; // here comes a lower one: its poster ends in front of it
        }
        if let Some(last) = waiting.last() {
            around[place].0 = last + 1; // who is left is not higher: it begins behind that one
        }
        waiting.push(place);
    }
    around
}

fn main() {
    let houses = [2, 1, 5, 6, 2, 3];
    for (height, (start, end)) in houses.iter().zip(poster_around(&houses)) {
        let width = end - start;
        let area = height * width;
        println!("{height} high: from house {start}, {width} wide, {area} square metres");
    }
    let mut x = 1;
    for _ in 0..300 {
        let mut next = || {
            x = x * 48271 % 2147483647;
            x / 1024 % 9
        };
        let houses: Vec<usize> = (0..10).map(|_| next()).collect(); // compare with every stretch
        let every = (1..=10).flat_map(|width| houses.windows(width));
        let most = every
            .map(|part| part.iter().min().unwrap() * part.len())
            .max();
        let around = poster_around(&houses);
        let areas = houses.iter().zip(around).map(|(h, (a, b))| h * (b - a));
        assert_eq!(areas.max(), most);
    }
    println!("right for 300 random streets");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
)

type stretch struct{ start, end int }

// posterAround: for each house, where its poster begins, and the place just behind it.
func posterAround(houses []int) []stretch {
	around := make([]stretch, len(houses))
	waiting := []int{} // the numbers of houses, higher and higher
	for place, height := range houses {
		around[place].end = len(houses) // nobody is lower: up to the end of the street
		for len(waiting) > 0 && houses[waiting[len(waiting)-1]] > height {
			around[waiting[len(waiting)-1]].end = place // a lower one: its poster ends in front of it
			waiting = waiting[:len(waiting)-1]
		}
		if len(waiting) > 0 {
			around[place].start = waiting[len(waiting)-1] + 1 // who is left is not higher
		}
		waiting = append(waiting, place)
	}
	return around
}

func main() {
	houses := []int{2, 1, 5, 6, 2, 3}
	for i, p := range posterAround(houses) {
		width := p.end - p.start
		fmt.Printf("%d high: from house %d, %d wide, %d square metres\n", houses[i], p.start, width, houses[i]*width)
	}
	x := 1
	for range 300 { // compare with trying every stretch
		houses, most, best := make([]int, 10), 0, 0
		for j := range houses {
			x = x * 48271 % 2147483647
			houses[j] = x / 1024 % 9
			for i := range j + 1 {
				most = max(most, slices.Min(houses[i:j+1])*(j-i+1))
			}
		}
		for i, p := range posterAround(houses) {
			best = max(best, houses[i]*(p.end-p.start))
		}
		if best != most {
			panic("wrong")
		}
	}
	fmt.Println("right for 300 random streets")
}
```

</div>
</div>

```text
2 high: from house 0, 1 wide, 2 square metres
1 high: from house 0, 6 wide, 6 square metres
5 high: from house 2, 2 wide, 10 square metres
6 high: from house 3, 1 wide, 6 square metres
2 high: from house 2, 4 wide, 8 square metres
3 high: from house 5, 1 wide, 3 square metres
right for 300 random streets
```

Read off the largest number, and you are done: 10 square metres.

**The same in fewer lines.** You do not have to write down all beginnings and ends first. At the moment when a house leaves the stack, both are known: it ends here, and it began where it was allowed to begin. So its area can be worked out at once. On the stack, keep the beginning together with the height:

```text
house   high    leaves the stack           waiting: (begins at, high)
  0      2                                 (0, 2)
  1      1      2 high, from 0 to 0:  2    (0, 1)
  2      5                                 (0, 1) (2, 5)
  3      6                                 (0, 1) (2, 5) (3, 6)
  4      2      6 high, from 3 to 3:  6
                5 high, from 2 to 3:  10   (0, 1) (2, 2)
  5      3                                 (0, 1) (2, 2) (5, 3)
 end     0      3 high, from 5 to 5:  3
                2 high, from 2 to 5:  8
                1 high, from 0 to 5:  6
```

Look at house 4. It has removed the houses 3 and 2, since they are higher. So its own poster can begin where theirs began: at house 2.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def largest_poster(houses: list[int]) -> tuple[int, int, int]:
    """The largest rectangle on a row of houses. Area, first house, and height."""
    best = (0, 0, 0)
    waiting: list[tuple[int, int]] = []  # (first house it can reach back to, height)
    for place, height in enumerate([*houses, 0]):  # a house of height 0 ends everything
        start = place
        while waiting and waiting[-1][1] >= height:
            start, tall = waiting.pop()  # it ends here: the new house is lower
            best = max(best, (tall * (place - start), start, tall))
        waiting.append((start, height))  # lower, so it reaches back as far as those did
    return best


if __name__ == "__main__":
    area, start, height = largest_poster([2, 1, 5, 6, 2, 3])
    print(f"{area} square metres: from house {start}, {height} high, {area // height} wide")
    x = 1
    for _ in range(300):  # compare with trying every stretch
        houses = [(x := x * 48271 % 2147483647) // 1024 % 9 for _ in range(10)]
        every = [min(houses[i:j]) * (j - i) for j in range(1, 11) for i in range(j)]
        assert largest_poster(houses)[0] == max(every)
    print("right for 300 random streets")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The largest rectangle on a row of houses. Area, first house, and height.
fn largest_poster(houses: &[usize]) -> (usize, usize, usize) {
    let mut best = (0, 0, 0);
    let mut waiting: Vec<(usize, usize)> = Vec::new(); // (first house it can reach back to, height)
    let heights = houses.iter().copied().chain([0]); // a house of height 0 ends everything
    for (place, height) in heights.enumerate() {
        let mut from = place;
        while let Some((start, tall)) = waiting.pop_if(|(_, tall)| *tall >= height) {
            best = best.max((tall * (place - start), start, tall)); // the new house is lower
            from = start;
        }
        waiting.push((from, height)); // lower, so it reaches back as far as those did
    }
    best
}

fn main() {
    let (area, start, height) = largest_poster(&[2, 1, 5, 6, 2, 3]);
    println!(
        "{area} square metres: from house {start}, {height} high, {} wide",
        area / height
    );
    let mut x = 1;
    for _ in 0..300 {
        let mut next = || {
            x = x * 48271 % 2147483647;
            x / 1024 % 9
        };
        let houses: Vec<usize> = (0..10).map(|_| next()).collect(); // compare with every stretch
        let every = (1..=10).flat_map(|width| houses.windows(width));
        let most = every
            .map(|part| part.iter().min().unwrap() * part.len())
            .max();
        assert_eq!(Some(largest_poster(&houses).0), most);
    }
    println!("right for 300 random streets");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
)

// largestPoster: the largest rectangle on a row of houses. Area, first house, and height.
func largestPoster(houses []int) (area, from, high int) {
	type wait struct{ start, tall int } // the first house it can reach back to, and its height
	var waiting []wait
	for place := 0; place <= len(houses); place++ {
		height := 0 // a house of height 0 ends everything
		if place < len(houses) {
			height = houses[place]
		}
		start := place
		for len(waiting) > 0 && waiting[len(waiting)-1].tall >= height {
			top := waiting[len(waiting)-1]
			waiting = waiting[:len(waiting)-1]
			start = top.start // it ends here: the new house is lower
			if a := top.tall * (place - start); a > area {
				area, from, high = a, start, top.tall
			}
		}
		waiting = append(waiting, wait{start, height}) // reaches back as far as those did
	}
	return area, from, high
}

func main() {
	area, start, height := largestPoster([]int{2, 1, 5, 6, 2, 3})
	fmt.Printf("%d square metres: from house %d, %d high, %d wide\n", area, start, height, area/height)
	x := 1
	for range 300 { // compare with trying every stretch
		houses, most := make([]int, 10), 0
		for j := range houses {
			x = x * 48271 % 2147483647
			houses[j] = x / 1024 % 9
			for i := range j + 1 {
				most = max(most, slices.Min(houses[i:j+1])*(j-i+1))
			}
		}
		if area, _, _ := largestPoster(houses); area != most {
			panic("wrong")
		}
	}
	fmt.Println("right for 300 random streets")
}
```

</div>
</div>

```text
10 square metres: from house 2, 5 high, 2 wide
right for 300 random streets
```

At the end, a house of height 0 comes along. It removes everybody who is still waiting. That is an elegant way of not forgetting those who are left over.

### The highest price of the last days

*For each day, give the highest price of the last `k` days.*

In a [sliding window](/algorithms/lists/sliding-window/), a sum is easy. The largest value is not: if it leaves, who is next?

Think about who is still **hopeful**. If today's price is higher than yesterday's, then yesterday can never again be the highest one. It is lower, *and* it leaves the window earlier. So remove it. What is left goes down from old to new. The highest one is at the front. When it becomes too old, the next one is ready.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


def highest_of_last(prices: list[int], width: int) -> list[int]:
    """For each day from the first full window on: the highest price of the last days."""
    out, hopeful = [], deque()  # days that can still become the highest, falling
    for today, price in enumerate(prices):
        while hopeful and prices[hopeful[-1]] <= price:
            hopeful.pop()  # older and not higher: it will never be the highest again
        hopeful.append(today)
        if hopeful[0] <= today - width:
            hopeful.popleft()  # too old
        if today >= width - 1:
            out.append(prices[hopeful[0]])
    return out


if __name__ == "__main__":
    prices = [8, 3, 5, 4, 2, 6, 1, 7]
    print(*highest_of_last(prices, 3))
    x, prices = 1, []
    for _ in range(100_000):
        x = x * 48271 % 2147483647
        prices.append(x % 1000)
    result = highest_of_last(prices, 1000)
    assert all(result[i] == max(prices[i : i + 1000]) for i in range(0, 99_000, 500))
    print(len(result), "windows with 1000 days each, and all that were checked are right")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

/// For each day from the first full window on: the highest price of the last days.
fn highest_of_last(prices: &[u64], width: usize) -> Vec<u64> {
    let mut out = Vec::new();
    let mut hopeful = VecDeque::new(); // days that can still become the highest, falling
    for (today, &price) in prices.iter().enumerate() {
        while hopeful
            .back()
            .is_some_and(|&day: &usize| prices[day] <= price)
        {
            hopeful.pop_back(); // older and not higher: it will never be the highest again
        }
        hopeful.push_back(today);
        if hopeful[0] + width <= today {
            hopeful.pop_front(); // too old
        }
        if today + 1 >= width {
            out.push(prices[hopeful[0]]);
        }
    }
    out
}

fn main() {
    let result = highest_of_last(&[8, 3, 5, 4, 2, 6, 1, 7], 3);
    println!(
        "{}",
        result
            .iter()
            .map(u64::to_string)
            .collect::<Vec<_>>()
            .join(" ")
    );
    let (mut x, mut prices) = (1, Vec::new());
    for _ in 0..100_000 {
        x = x * 48271 % 2147483647;
        prices.push(x % 1000);
    }
    let result = highest_of_last(&prices, 1000);
    assert!(result
        .iter()
        .zip(prices.windows(1000))
        .step_by(500)
        .all(|(r, w)| Some(r) == w.iter().max()));
    println!(
        "{} windows with 1000 days each, and all that were checked are right",
        result.len()
    );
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

// highestOfLast: for each day from the first full window on, the highest price of the last days.
func highestOfLast(prices []int, width int) (out []int) {
	var hopeful []int // days that can still become the highest, falling
	for today, price := range prices {
		for len(hopeful) > 0 && prices[hopeful[len(hopeful)-1]] <= price {
			hopeful = hopeful[:len(hopeful)-1] // older and not higher: never the highest again
		}
		hopeful = append(hopeful, today)
		if hopeful[0] <= today-width {
			hopeful = hopeful[1:] // too old
		}
		if today >= width-1 {
			out = append(out, prices[hopeful[0]])
		}
	}
	return out
}

func main() {
	result := highestOfLast([]int{8, 3, 5, 4, 2, 6, 1, 7}, 3)
	fmt.Println(strings.Trim(fmt.Sprint(result), "[]"))
	x, prices := 1, make([]int, 100_000)
	for i := range prices {
		x = x * 48271 % 2147483647
		prices[i] = x % 1000
	}
	result = highestOfLast(prices, 1000)
	for i := 0; i < len(result); i += 500 {
		if result[i] != slices.Max(prices[i:i+1000]) {
			panic("wrong")
		}
	}
	fmt.Println(len(result), "windows with 1000 days each, and all that were checked are right")
}
```

</div>
</div>

```text
8 5 5 6 6 7
99001 windows with 1000 days each, and all that were checked are right
```

A [heap](/data-structures/trees/heaps/) would work as well, in `O(n log n)`. But this is shorter and quicker. In Python, `deque` can remove at both ends.

It also works if the window [breathes](/algorithms/lists/sliding-window/#step-3-a-window-that-breathes). Then "too old" does not mean "more than `k` days ago", but "in front of the left side of the window".

## Where it is used

- **Compilers and calculators.** With `2 + 3 * 4`, the `+` has to wait on a stack, since a stronger operator comes. The method for this (Dijkstra's shunting yard) is a monotonic stack.
- **Stock prices**: "highest price in 20 days", in real time.
- **Networks and hard disks**: the smallest delay in the last ten seconds. The Linux kernel does this for its TCP connections.
- **Pictures**: the largest rectangle of one colour, row by row, with the poster program.
- **Making text fit**: justified text can be computed quickly with a similar queue.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- "For each item, the **next** larger or smaller one."
- "How far does this value rule?"
- The largest or smallest value in a sliding window.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- The largest value in *any* stretch. [Segment tree](/data-structures/trees/segment-tree/).
- The second largest one, or "how many larger ones are there?". [Fenwick tree](/data-structures/trees/fenwick-tree/).
- The nearest *by value*, and not by place. Sort, or use a [balanced tree](/data-structures/trees/red-black-tree/).

</div>
</div>

## Drawbacks

- **It is hard to explain** to someone who does not know it. Write a comment that says what is on the stack, and in which order.
- **It answers exactly one question.** For "the second one that is warmer", you have to think again.
- **`<` and `<=`** have to be chosen carefully if equal values occur.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| A few hundred items | Two loops | Quick enough, and everybody understands them. |
| Many different stretches | [Segment tree](/data-structures/trees/segment-tree/) | Answers each one in `O(log n)`. |
| Largest in a window, with deletions anywhere | [Heap](/data-structures/trees/heaps/) with lazy deletion | More flexible. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "the next one that is larger", for each item | Somebody waits, until the answer comes by. |
| "how long until it gets warmer?", for each day | The same, with days. |
| "how far does it reach before something lower comes?" | The next smaller one, on both sides. |
| "the highest of the last 30, at any time" | A window from which weak ones are thrown out early. |

**Change one sentence.** "For each day, *when* is the next warmer one?" This stack. "For each day, *how many* later ones are warmer?" The stack throws out exactly those that you would have to count. Take a [Fenwick tree](/data-structures/trees/fenwick-tree/), or count while [merging](/algorithms/searching/merge-sort/).

**The question that decides.** Can a new item make some older ones worthless for ever? Those are the ones you may throw out.

## Check yourself

<details class="check">
<summary>On the stack are 21 and 19 degrees. Now comes 20. What happens?</summary>
<p>19 gets its answer and leaves. 21 stays. 20 joins it.</p>
</details>

<details class="check">
<summary>Why does nobody below the top have to be looked at if the top is not colder?</summary>
<p>All below are at least as warm as the top.</p>
</details>

<details class="check">
<summary>How tall can the stack get, and when?</summary>
<p><code>n</code>, if it gets colder every day.</p>
</details>

<details class="check">
<summary>You look for the next <em>smaller</em> value. Who leaves the stack when a new one comes?</summary>
<p>All that are larger than the new one. So the stack goes up from the bottom to the top.</p>
</details>

<details class="check">
<summary>For the highest price of the last days, why does a lower price have to be remembered at all?</summary>
<p>It is younger. When the higher ones have become too old, it may be the highest.</p>
</details>

## Practice

The expected results are in brackets.

1. **How many days in a row**, up to today, was the price not higher than today? (For `100 80 60 70 60 75 85` it is `1 1 1 2 1 4 6`, and for `5 5` it is `1 2`)
2. **In a circle.** After the last day comes the first one again. Find the next warmer day for each. (For `3 1 2` it is nobody, day 2 and day 0. For `4 4`, nobody finds one.)
3. **Remove `k` digits** from a number, so that it becomes as small as possible. (1432219 without three digits: 1219. 10200 without one: 200. 12345 without two: 123)
4. **Who can see the sea?** Houses in a row, and the sea is on the right. Who can see over all those in front of them? (With the heights `4 2 3 1`: 4, 3 and 1. With `2 2`, only the last one)
5. **The largest rectangle of ones** in a table of zeros and ones. (In the rows `10100`, `10111`, `11111` and `10010`, it has 6 ones)
6. **The sum of all smallest values** of all stretches. (`3 1 2 4` gives 17, and `2 2` gives 6)
7. **Steady weather.** What is the longest stretch of days in which the warmest and the coldest day are at most 5 degrees apart? For `10 1 2 4 7 2` it is 4 days.
8. **The photo.** People stand in a row, and all look to the right. One person can see another one if everybody between them is smaller than both. How many people does each one see? For `10 6 8 5 11 9` it is `3 1 2 1 1 0`.

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The distance to the last day that was <em>higher</em>. In Build 2, <code>before</code> stops at an equal day, too. Use <code>&lt;=</code> there, and it does not. Then the prices 5 5 give 1 and 2.</p>
<p><strong>2.</strong> Go through the list twice. In the second round, days only give answers, and do not wait themselves. Whoever is still waiting then is the warmest of all.</p>
<p><strong>3.</strong> As long as you may still remove some: if the new digit is smaller than the top, the top goes. If there are some left to remove at the end, take away the last ones: they are the largest.</p>
<p><strong>4.</strong> Who is left on the stack at the end?</p>
<p><strong>5.</strong> For each row, how many ones are above each other here? Those are the houses. The poster program does the rest.</p>
<p><strong>6.</strong> For each value, in how many stretches is it the smallest? That is the distance to the left, times the distance to the right. Pay attention to equal ones: only one of them may count a stretch.</p>
<p><strong>7.</strong> A window that breathes, with two queues: one for the warmest day in it, and one for the coldest. While they are too far apart, the left side moves on.</p>
<p><strong>8.</strong> Those who wait are the ones who can still see something. Everybody who is removed by the newcomer sees them. And who else does? Look at the one who stays on top.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from collections import deque


def days_in_a_row(prices: list[int]) -> list[int]:  # 1. the last higher one
    out, waiting = [], []
    for today, price in enumerate(prices):
        # an equal one counts, too
        while waiting and prices[waiting[-1]] <= price:
            waiting.pop()
        out.append(today - (waiting[-1] if waiting else -1))
        waiting.append(today)
    return out


def in_a_circle(days: list[int]) -> list[int | None]:  # 2. twice round
    answer: list[int | None] = [None] * len(days)
    waiting: list[int] = []
    for i in range(2 * len(days)):
        today = i % len(days)
        while waiting and days[waiting[-1]] < days[today]:
            answer[waiting.pop()] = today
        if i < len(days):
            waiting.append(today)
    return answer


# 3. a smaller one pushes others out
def without_digits(number: str, k: int) -> str:
    kept: list[str] = []
    for digit in number:
        while k > 0 and kept and kept[-1] > digit:
            kept.pop()
            k -= 1
        kept.append(digit)
    kept = kept[: len(kept) - k]  # what is left only goes up, so the end goes
    return "".join(kept).lstrip("0") or "0"


def sea_view(houses: list[int]) -> list[int]:  # 4. who is left at the end?
    waiting: list[int] = []
    for height in houses:
        while waiting and waiting[-1] <= height:
            waiting.pop()  # this one is behind a higher house now
        waiting.append(height)
    return waiting


def largest_poster(houses: list[int]) -> int:
    best, waiting = 0, []  # (where it can begin, height), higher and higher
    for place, height in enumerate([*houses, 0]):  # the 0 clears the stack
        begins = place
        while waiting and waiting[-1][1] > height:
            begins, high = waiting.pop()
            best = max(best, high * (place - begins))
        waiting.append((begins, height))
    return best


def rectangle_of_ones(rows: list[str]) -> int:  # 5. a street for each row
    houses, best = [0] * len(rows[0]), 0
    for row in rows:
        houses = [h + 1 if cell == "1" else 0 for h, cell in zip(houses, row)]
        best = max(best, largest_poster(houses))
    return best


def sum_of_smallest(values: list[int]) -> int:  # 6. in how many stretches?
    total, waiting = 0, []
    for place in range(len(values) + 1):
        now = values[place] if place < len(values) else float("-inf")
        while waiting and values[waiting[-1]] >= now:
            middle = waiting.pop()
            before = waiting[-1] if waiting else -1
            total += values[middle] * (middle - before) * (place - middle)
        waiting.append(place)
    return total


def steady(days: list[int], apart: int) -> int:  # 7. two queues of day numbers
    warm, cold = deque(), deque()
    left = best = 0
    for today, degrees in enumerate(days):
        while warm and days[warm[-1]] <= degrees:
            warm.pop()
        while cold and days[cold[-1]] >= degrees:
            cold.pop()
        warm.append(today)
        cold.append(today)
        while days[warm[0]] - days[cold[0]] > apart:
            left += 1
            if warm[0] < left:
                warm.popleft()
            if cold[0] < left:
                cold.popleft()
        best = max(best, today - left + 1)
    return best


def photo(people: list[int]) -> list[int]:  # 8.
    sees = [0] * len(people)
    waiting: list[int] = []
    for me, height in enumerate(people):
        while waiting and people[waiting[-1]] < height:
            sees[waiting.pop()] += 1  # sees me, and nobody behind me
        if waiting:
            sees[waiting[-1]] += 1  # sees me, and still looks over me
        waiting.append(me)
    return sees


if __name__ == "__main__":
    print(days_in_a_row([100, 80, 60, 70, 60, 75, 85]), days_in_a_row([5, 5]))
    print(in_a_circle([3, 1, 2]), in_a_circle([4, 4]))
    for number, k in (("1432219", 3), ("10200", 1), ("12345", 2)):
        print(without_digits(number, k), end=" ")
    print()
    print(sea_view([4, 2, 3, 1]), sea_view([2, 2]))
    print(rectangle_of_ones(["10100", "10111", "11111", "10010"]))
    print(sum_of_smallest([3, 1, 2, 4]), sum_of_smallest([2, 2]))
    print(steady([10, 1, 2, 4, 7, 2], 5), photo([10, 6, 8, 5, 11, 9]))
```

In exercise 6, each value is the smallest one of a stretch that begins somewhere after `before` and ends somewhere before `place`. That is a choice of beginnings times a choice of ends. Of several equal values, the last one counts the stretch: whoever comes later and is equal pushes the earlier one out.

In exercise 8, nobody can see past somebody of the same height. So if there can be equal ones, an equal person must also go, after having seen the newcomer.

</details>
