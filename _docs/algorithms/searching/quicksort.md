---
title: Quicksort and Quickselect
description: Pick any value, move the smaller ones to its left and the larger ones to its right, and it is in its final place. Do that again on both sides, and everything is sorted. Do it on one side only, and you find the middle value without sorting at all.
level: Intermediate
time: 45 min
prereqs:
  - /algorithms/searching/merge-sort/
next:
  - /algorithms/searching/radix-sort/
  - /data-structures/trees/heaps/
---

## The problem

A web server has answered 100,000 requests. How long did the slowest one percent take? You could sort all 100,000 times and look at place 99,000. But then you have put 100,000 values into order, just to look at **one** of them.

And a second question. [Merge sort](/algorithms/searching/merge-sort/) needs a second array of the same size. Is there a way to sort by swapping, inside the array itself?

Both questions have the same answer. Tony Hoare found it in 1959, as a student in Moscow, while he was working on a translation program. To this day, some version of it is in nearly every standard library.

## Building the idea

### Step 1: Put one value into its place

Take one of the values, any one. It is called the **pivot**. Say it is 27:

```text
    38  27  43  3  9  82  10  27  51
```

Now move everything that is smaller to the left, and everything that is larger to the right. What is equal goes in the middle:

```text
    10  3  9  │  27  27  │  82  43  51  38
     smaller      equal        larger
```

The left side is not sorted, and neither is the right one. But look at the two 27s. In front of them are exactly the smaller ones. Behind them are exactly the larger ones. So **they are where they belong**, and will never move again.

### Step 2: The same again, on both sides

No value on the left will ever have to go to the right. So the two sides are independent of each other. Do the same on the left, and then on the right, until each side has at most one value. A function that does this calls itself twice. ([Recursion from Zero](/data-structures/foundations/recursion/) explains how that can work.)

In merge sort, cutting was easy, and merging was the work. Here it is the other way round: **the work is in dividing, and there is nothing to put together afterwards.**

### Step 3: Dividing by swapping

How do you do that without a second array? Go through the values from left to right, and keep three zones. At first, all of them are empty:

```text
    │ smaller │ equal │  not looked at yet  │ larger │
              ▲       ▲                     ▲
           smaller    i                   larger
```

Look at the value at `i`:

- **Smaller** than the pivot: swap it to the end of the left zone. Go on. What comes back in exchange is the first of the *equal* ones, and that one has been looked at.
- **Equal**: leave it. Go on.
- **Larger**: swap it to the front of the right zone. But **do not go on**. The value that came in exchange has not been looked at yet.

One pass, and at most one swap per value. (Edsger Dijkstra called this the problem of the Dutch national flag, because of its three stripes.)

### Step 4: Which pivot?

If the pivot is in the middle by size, both sides are half as long. Then there are about `log₂ n` levels, with `n` comparisons each. That is as good as merge sort.

If the pivot is the **smallest** value, one side is empty, and the other has all the rest. If that happens every time, there are `n` levels. We counted, with 5,000 values that were sorted from large to small:

| Pivot | Comparisons | Levels |
| --- | --- | --- |
| Always the first | 12,502,499 | 4,999 |
| A random one | about 76,000 | about 28 |

And this input is not exotic. People sort lists that are sorted already, all the time.

"Take the one in the middle of the array" helps here, but there are other orders that make it just as slow: values that go up and then down, for example. **A random choice has no bad input.** It can have bad luck, but bad luck every single time is as likely as throwing heads a thousand times in a row.

### Step 5: Only one side

Back to the first question. We want the value that would be at place 4. After dividing, the zones are: places 0 to 2 smaller, 3 to 4 equal, 5 to 8 larger. Place 4 is in the middle zone. The answer is 27, and we are finished!

And if it had been place 6? Then it lies in the right zone. So go on **there**, and do not even look at the left one again. This is called **quickselect**.

What does that cost? The first pass takes `n` steps. The next takes about half of it, then a quarter, and so on. `n + n/2 + n/4 + …` is never more than `2n`. In practice, with random pivots, it is about three times `n`. For 100,000 values, sorting takes about 2 million comparisons, and this takes 300,000.

## What people get wrong

- **"The pivot must be the middle value."** You would have to know it for that. Any value will do. One that is roughly in the middle is good, and a random one often enough is.
- **"After swapping with the right side, go on."** Then you skip a value that nobody has looked at. This is the classic mistake.
- **"Two zones are enough."** Not if there are many equal values. With 50,000 times the same value, everything lands on one side each time. With three zones, a single pass is enough.
- **"Quicksort is always the fastest."** On average, for numbers in memory. For partly sorted data, or when comparing is expensive, merge sort needs fewer comparisons.
- **"Equal values keep their order."** They do not. Swapping over long distances mixes them up.

## Try it yourself

{% include viz.html type="quicksort" %}

1. Follow the first pass. When does the search pointer stay where it is?
2. Set the values to `9 8 7 6 5 4 3 2 1`, and the pivot to **Always the first**. How deep does it go? Compare with **A random one**.
3. Type `5 5 5 5 5 5`. How many passes are needed?
4. Choose **Only find the middle value**. How much is never sorted?

## Operations and their cost

| | Usually | Worst case | Extra memory |
| --- | --- | --- | --- |
| One pass | `n` comparisons | `n` | None |
| Quicksort, random pivot | `O(n log n)` | `O(n²)`, never seen in practice | `O(log n)` for the calls |
| Quickselect, random pivot | `O(n)`, about `3n` | `O(n²)` | None |
| Merge sort, to compare | `O(n log n)` | `O(n log n)` | `n` |

Quicksort needs about 40 percent more comparisons than merge sort. Even so, it is often faster. It works in one place, goes through memory from both ends, and does not copy.

## Build it by hand

### Build 1: Three zones

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def partition(values: list, low: int, high: int, pivot) -> tuple[int, int]:
    """Three zones: smaller, equal, larger. Says where the middle one begins and ends."""
    smaller, i, larger = low, low, high
    while i < larger:
        if values[i] < pivot:
            values[smaller], values[i] = values[i], values[smaller]
            smaller += 1
            i += 1
        elif values[i] > pivot:
            larger -= 1
            values[i], values[larger] = values[larger], values[i]  # and look at i again
        else:
            i += 1
    return smaller, larger
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Three zones: smaller, equal, larger. Says where the middle one begins and ends.
fn partition<T: Ord>(values: &mut [T], pivot: &T) -> (usize, usize) {
    let (mut smaller, mut i, mut larger) = (0, 0, values.len());
    while i < larger {
        if values[i] < *pivot {
            values.swap(smaller, i);
            smaller += 1;
            i += 1;
        } else if values[i] > *pivot {
            larger -= 1;
            values.swap(i, larger); // and look at i again
        } else {
            i += 1;
        }
    }
    (smaller, larger)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// partition makes three zones: smaller, equal, larger. Says where the middle one begins and ends.
func partition[T cmp.Ordered](values []T, pivot T) (start, end int) {
	smaller, i, larger := 0, 0, len(values)
	for i < larger {
		switch {
		case values[i] < pivot:
			values[smaller], values[i] = values[i], values[smaller]
			smaller++
			i++
		case values[i] > pivot:
			larger--
			values[i], values[larger] = values[larger], values[i] // and look at i again
		default:
			i++
		}
	}
	return smaller, larger
}
```

</div>
</div>

There is no `i += 1` in the second case, and that is on purpose.

### Build 2: Sort

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Dice:
    """Random numbers. In real code, take the ones from the library."""

    def __init__(self) -> None:
        self.x = 1

    def between(self, low: int, high: int) -> int:
        self.x = self.x * 48271 % 2147483647
        return low + self.x % (high - low)


def simple_sort(values: list, low: int, high: int, dice: Dice) -> None:
    """Sorts the places from low up to, but not including, high."""
    if high - low <= 1:
        return  # nothing or one value: sorted
    pivot = values[dice.between(low, high)]
    start, end = partition(values, low, high, pivot)
    simple_sort(values, low, start, dice)  # the smaller ones
    simple_sort(values, end, high, dice)  # the larger ones
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Random numbers. In real code, take a library.
struct Dice(u64);

impl Dice {
    fn below(&mut self, limit: usize) -> usize {
        self.0 = self.0 * 48271 % 2147483647;
        self.0 as usize % limit
    }
}

fn simple_sort<T: Ord + Copy>(values: &mut [T], dice: &mut Dice) {
    if values.len() <= 1 {
        return; // nothing or one value: sorted
    }
    let pivot = values[dice.below(values.len())];
    let (start, end) = partition(values, &pivot);
    simple_sort(&mut values[..start], dice); // the smaller ones
    simple_sort(&mut values[end..], dice); // the larger ones
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Dice makes random numbers. In real code, use math/rand/v2.
type Dice int

func (d *Dice) below(limit int) int {
	*d = *d * 48271 % 2147483647
	return int(*d) % limit
}

func simpleSort[T cmp.Ordered](values []T, dice *Dice) {
	if len(values) <= 1 {
		return // nothing or one value: sorted
	}
	start, end := partition(values, values[dice.below(len(values))])
	simpleSort(values[:start], dice) // the smaller ones
	simpleSort(values[end:], dice)   // the larger ones
}
```

</div>
</div>

This is Step 2, word for word: divide, then the same on the left, and the same on the right. Unlike in merge sort, nothing is left to do after the two calls. The work was done **before** them.

### Build 3: Never too deep

What if the pivots are bad, time after time? Then each call removes only one value, and the calls are nested as deep as the list is long. Python stops after about 1,000. This version does the same work, and cannot get too deep:

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def quick_sort(values: list, low: int, high: int, dice: Dice) -> None:
    while high - low > 1:
        pivot = values[dice.between(low, high)]
        start, end = partition(values, low, high, pivot)
        if start - low < high - end:  # the short side gets a call, the long one the loop
            quick_sort(values, low, start, dice)
            low = end
        else:
            quick_sort(values, end, high, dice)
            high = start
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn quick_sort<T: Ord + Copy>(mut values: &mut [T], dice: &mut Dice) {
    while values.len() > 1 {
        let pivot = values[dice.below(values.len())];
        let (start, end) = partition(values, &pivot);
        let (left, rest) = values.split_at_mut(start);
        let right = &mut rest[end - start..];
        if left.len() < right.len() {
            quick_sort(left, dice); // the short side gets a call, the long one the loop
            values = right;
        } else {
            quick_sort(right, dice);
            values = left;
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func quickSort[T cmp.Ordered](values []T, dice *Dice) {
	for len(values) > 1 {
		start, end := partition(values, values[dice.below(len(values))])
		left, right := values[:start], values[end:]
		if len(left) < len(right) { // the short side gets a call, the long one the loop
			quickSort(left, dice)
			values = right
		} else {
			quickSort(right, dice)
			values = left
		}
	}
}
```

</div>
</div>

Only the shorter side gets a call of its own. For the longer one, the loop simply starts again, with new borders. (Nothing is left to do after the second call, so a loop can take its place.) The shorter side has at most half of the values. So calls can never be nested deeper than `log₂ n`, **even with the worst pivots**. The program may get slow, but it will not run out of stack.

### Build 4: Only one value

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def kth(values: list, k: int, dice: Dice):
    """The value that would be at place k if they were sorted. Changes the order."""
    low, high = 0, len(values)
    while True:
        pivot = values[dice.between(low, high)]
        start, end = partition(values, low, high, pivot)
        if k < start:
            high = start
        elif k >= end:
            low = end
        else:
            return pivot
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The value that would be at place k if they were sorted. Changes the order.
fn kth<T: Ord + Copy>(mut values: &mut [T], mut k: usize, dice: &mut Dice) -> T {
    loop {
        let pivot = values[dice.below(values.len())];
        let (start, end) = partition(values, &pivot);
        if k < start {
            values = &mut values[..start];
        } else if k >= end {
            values = &mut values[end..];
            k -= end;
        } else {
            return pivot;
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// kth is the value that would be at place k if they were sorted. Changes the order.
func kth[T cmp.Ordered](values []T, k int, dice *Dice) T {
	for {
		pivot := values[dice.below(len(values))]
		start, end := partition(values, pivot)
		switch {
		case k < start:
			values = values[:start]
		case k >= end:
			values = values[end:]
			k -= end
		default:
			return pivot
		}
	}
}
```

</div>
</div>

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
dice = Dice()
values = [38, 27, 43, 3, 9, 82, 10, 27, 51]
print("zones:", *partition(values, 0, len(values), 27), "in", *values)
simple_sort(values, 0, len(values), dice)
print("sorted:", *values)

for name, values in {
    "random": [dice.between(0, 1_000_000) for _ in range(50_000)],
    "sorted": list(range(50_000)),
    "all equal": [7] * 50_000,
    "ten values": [dice.between(0, 10) for _ in range(50_000)],
}.items():
    expected = sorted(values)
    assert kth(list(values), 25_000, dice) == expected[25_000]
    quick_sort(values, 0, len(values), dice)
    assert values == expected
    print(name, "fine")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut dice = Dice(1);
let show = |list: &[usize]| {
    list.iter()
        .map(|n| n.to_string())
        .collect::<Vec<_>>()
        .join(" ")
};
let mut values = [38, 27, 43, 3, 9, 82, 10, 27, 51];
let (start, end) = partition(&mut values, &27);
println!("zones: {start} {end} in {}", show(&values));
simple_sort(&mut values, &mut dice);
println!("sorted: {}", show(&values));

let tests: [(&str, Vec<usize>); 4] = [
    (
        "random",
        (0..50_000).map(|_| dice.below(1_000_000)).collect(),
    ),
    ("sorted", (0..50_000).collect()),
    ("all equal", vec![7; 50_000]),
    ("ten values", (0..50_000).map(|_| dice.below(10)).collect()),
];
for (name, mut values) in tests {
    let mut expected = values.clone();
    expected.sort();
    assert_eq!(
        kth(&mut values.clone(), 25_000, &mut dice),
        expected[25_000]
    );
    quick_sort(&mut values, &mut dice);
    assert_eq!(values, expected);
    println!("{name} fine");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
dice := Dice(1)
show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
values := []int{38, 27, 43, 3, 9, 82, 10, 27, 51}
start, end := partition(values, 27)
fmt.Println("zones:", start, end, "in", show(values))
simpleSort(values, &dice)
fmt.Println("sorted:", show(values))

const n = 50_000
random, sorted, equal, ten := make([]int, n), make([]int, n), make([]int, n), make([]int, n)
for i := range n {
	random[i], sorted[i], equal[i], ten[i] = dice.below(1_000_000), i, 7, dice.below(10)
}
for i, values := range [][]int{random, sorted, equal, ten} {
	expected := slices.Sorted(slices.Values(values))
	if kth(slices.Clone(values), n/2, &dice) != expected[n/2] {
		panic("wrong value")
	}
	quickSort(values, &dice)
	if !slices.Equal(values, expected) {
		panic("not sorted")
	}
	fmt.Println([]string{"random", "sorted", "all equal", "ten values"}[i], "fine")
}
```

</div>
</div>

```text
zones: 3 5 in 10 3 9 27 27 82 43 51 38
sorted: 3 9 10 27 27 38 43 51 82
random fine
sorted fine
all equal fine
ten values fine
```

The first line is the picture from Step 1. The four kinds of input at the end are the ones that have caused trouble for quicksorts in real libraries: random, already sorted, all equal, and only a few different values.

**Break it on purpose.**

**Break 1: go on after swapping with the right side.**

```text
zones: 2 6 in 3 9 27 51 27 10 82 43 38
sorted: 3 10 9 38 27 27 43 51 82
```

The middle zone goes from place 2 to 5, and there is a 51 and a 10 in it. Both came from the right side in a swap, and nobody looked at them.

**Break 2: treat equal ones as larger.** Then the middle zone is always empty. With the pivot 7 and the values 7, 7, 7, everything goes to the right, and the next round has the same three values. It **never ends**. If you want only two zones, you have to take the pivot itself out before you go on.

**Break 3: always take the first value**, and sort a list that goes down. You have seen the numbers in Step 4. For 50,000 values, it would be more than a billion comparisons.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def partition(values: list, low: int, high: int, pivot) -> tuple[int, int]:
    """Three zones: smaller, equal, larger. Says where the middle one begins and ends."""
    smaller, i, larger = low, low, high
    while i < larger:
        if values[i] < pivot:
            values[smaller], values[i] = values[i], values[smaller]
            smaller += 1
            i += 1
        elif values[i] > pivot:
            larger -= 1
            values[i], values[larger] = values[larger], values[i]  # and look at i again
        else:
            i += 1
    return smaller, larger


class Dice:
    """Random numbers. In real code, take the ones from the library."""

    def __init__(self) -> None:
        self.x = 1

    def between(self, low: int, high: int) -> int:
        self.x = self.x * 48271 % 2147483647
        return low + self.x % (high - low)


def simple_sort(values: list, low: int, high: int, dice: Dice) -> None:
    """Sorts the places from low up to, but not including, high."""
    if high - low <= 1:
        return  # nothing or one value: sorted
    pivot = values[dice.between(low, high)]
    start, end = partition(values, low, high, pivot)
    simple_sort(values, low, start, dice)  # the smaller ones
    simple_sort(values, end, high, dice)  # the larger ones


def quick_sort(values: list, low: int, high: int, dice: Dice) -> None:
    while high - low > 1:
        pivot = values[dice.between(low, high)]
        start, end = partition(values, low, high, pivot)
        if start - low < high - end:  # the short side gets a call, the long one the loop
            quick_sort(values, low, start, dice)
            low = end
        else:
            quick_sort(values, end, high, dice)
            high = start


def kth(values: list, k: int, dice: Dice):
    """The value that would be at place k if they were sorted. Changes the order."""
    low, high = 0, len(values)
    while True:
        pivot = values[dice.between(low, high)]
        start, end = partition(values, low, high, pivot)
        if k < start:
            high = start
        elif k >= end:
            low = end
        else:
            return pivot


if __name__ == "__main__":
    dice = Dice()
    values = [38, 27, 43, 3, 9, 82, 10, 27, 51]
    print("zones:", *partition(values, 0, len(values), 27), "in", *values)
    simple_sort(values, 0, len(values), dice)
    print("sorted:", *values)

    for name, values in {
        "random": [dice.between(0, 1_000_000) for _ in range(50_000)],
        "sorted": list(range(50_000)),
        "all equal": [7] * 50_000,
        "ten values": [dice.between(0, 10) for _ in range(50_000)],
    }.items():
        expected = sorted(values)
        assert kth(list(values), 25_000, dice) == expected[25_000]
        quick_sort(values, 0, len(values), dice)
        assert values == expected
        print(name, "fine")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Three zones: smaller, equal, larger. Says where the middle one begins and ends.
fn partition<T: Ord>(values: &mut [T], pivot: &T) -> (usize, usize) {
    let (mut smaller, mut i, mut larger) = (0, 0, values.len());
    while i < larger {
        if values[i] < *pivot {
            values.swap(smaller, i);
            smaller += 1;
            i += 1;
        } else if values[i] > *pivot {
            larger -= 1;
            values.swap(i, larger); // and look at i again
        } else {
            i += 1;
        }
    }
    (smaller, larger)
}

/// Random numbers. In real code, take a library.
struct Dice(u64);

impl Dice {
    fn below(&mut self, limit: usize) -> usize {
        self.0 = self.0 * 48271 % 2147483647;
        self.0 as usize % limit
    }
}

fn simple_sort<T: Ord + Copy>(values: &mut [T], dice: &mut Dice) {
    if values.len() <= 1 {
        return; // nothing or one value: sorted
    }
    let pivot = values[dice.below(values.len())];
    let (start, end) = partition(values, &pivot);
    simple_sort(&mut values[..start], dice); // the smaller ones
    simple_sort(&mut values[end..], dice); // the larger ones
}

fn quick_sort<T: Ord + Copy>(mut values: &mut [T], dice: &mut Dice) {
    while values.len() > 1 {
        let pivot = values[dice.below(values.len())];
        let (start, end) = partition(values, &pivot);
        let (left, rest) = values.split_at_mut(start);
        let right = &mut rest[end - start..];
        if left.len() < right.len() {
            quick_sort(left, dice); // the short side gets a call, the long one the loop
            values = right;
        } else {
            quick_sort(right, dice);
            values = left;
        }
    }
}

/// The value that would be at place k if they were sorted. Changes the order.
fn kth<T: Ord + Copy>(mut values: &mut [T], mut k: usize, dice: &mut Dice) -> T {
    loop {
        let pivot = values[dice.below(values.len())];
        let (start, end) = partition(values, &pivot);
        if k < start {
            values = &mut values[..start];
        } else if k >= end {
            values = &mut values[end..];
            k -= end;
        } else {
            return pivot;
        }
    }
}

fn main() {
    let mut dice = Dice(1);
    let show = |list: &[usize]| {
        list.iter()
            .map(|n| n.to_string())
            .collect::<Vec<_>>()
            .join(" ")
    };
    let mut values = [38, 27, 43, 3, 9, 82, 10, 27, 51];
    let (start, end) = partition(&mut values, &27);
    println!("zones: {start} {end} in {}", show(&values));
    simple_sort(&mut values, &mut dice);
    println!("sorted: {}", show(&values));

    let tests: [(&str, Vec<usize>); 4] = [
        (
            "random",
            (0..50_000).map(|_| dice.below(1_000_000)).collect(),
        ),
        ("sorted", (0..50_000).collect()),
        ("all equal", vec![7; 50_000]),
        ("ten values", (0..50_000).map(|_| dice.below(10)).collect()),
    ];
    for (name, mut values) in tests {
        let mut expected = values.clone();
        expected.sort();
        assert_eq!(
            kth(&mut values.clone(), 25_000, &mut dice),
            expected[25_000]
        );
        quick_sort(&mut values, &mut dice);
        assert_eq!(values, expected);
        println!("{name} fine");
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
	"slices"
	"strings"
)

// partition makes three zones: smaller, equal, larger. Says where the middle one begins and ends.
func partition[T cmp.Ordered](values []T, pivot T) (start, end int) {
	smaller, i, larger := 0, 0, len(values)
	for i < larger {
		switch {
		case values[i] < pivot:
			values[smaller], values[i] = values[i], values[smaller]
			smaller++
			i++
		case values[i] > pivot:
			larger--
			values[i], values[larger] = values[larger], values[i] // and look at i again
		default:
			i++
		}
	}
	return smaller, larger
}

// Dice makes random numbers. In real code, use math/rand/v2.
type Dice int

func (d *Dice) below(limit int) int {
	*d = *d * 48271 % 2147483647
	return int(*d) % limit
}

func simpleSort[T cmp.Ordered](values []T, dice *Dice) {
	if len(values) <= 1 {
		return // nothing or one value: sorted
	}
	start, end := partition(values, values[dice.below(len(values))])
	simpleSort(values[:start], dice) // the smaller ones
	simpleSort(values[end:], dice)   // the larger ones
}

func quickSort[T cmp.Ordered](values []T, dice *Dice) {
	for len(values) > 1 {
		start, end := partition(values, values[dice.below(len(values))])
		left, right := values[:start], values[end:]
		if len(left) < len(right) { // the short side gets a call, the long one the loop
			quickSort(left, dice)
			values = right
		} else {
			quickSort(right, dice)
			values = left
		}
	}
}

// kth is the value that would be at place k if they were sorted. Changes the order.
func kth[T cmp.Ordered](values []T, k int, dice *Dice) T {
	for {
		pivot := values[dice.below(len(values))]
		start, end := partition(values, pivot)
		switch {
		case k < start:
			values = values[:start]
		case k >= end:
			values = values[end:]
			k -= end
		default:
			return pivot
		}
	}
}

func main() {
	dice := Dice(1)
	show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
	values := []int{38, 27, 43, 3, 9, 82, 10, 27, 51}
	start, end := partition(values, 27)
	fmt.Println("zones:", start, end, "in", show(values))
	simpleSort(values, &dice)
	fmt.Println("sorted:", show(values))

	const n = 50_000
	random, sorted, equal, ten := make([]int, n), make([]int, n), make([]int, n), make([]int, n)
	for i := range n {
		random[i], sorted[i], equal[i], ten[i] = dice.below(1_000_000), i, 7, dice.below(10)
	}
	for i, values := range [][]int{random, sorted, equal, ten} {
		expected := slices.Sorted(slices.Values(values))
		if kth(slices.Clone(values), n/2, &dice) != expected[n/2] {
			panic("wrong value")
		}
		quickSort(values, &dice)
		if !slices.Equal(values, expected) {
			panic("not sorted")
		}
		fmt.Println([]string{"random", "sorted", "all equal", "ten values"}[i], "fine")
	}
}
```

</div>
</div>

In Rust, `split_at_mut` gives two parts of an array that can be changed independently. The compiler accepts that, because they do not overlap. That is exactly the reason why quicksort works.

## In your standard library

Do not use your own version for real work. The ones in the libraries combine several methods. They choose a good pivot, notice sorted pieces, use insertion sort for short parts, and switch to [heapsort](/data-structures/trees/heaps/) if it goes badly too often.

| | Sort | Only the value at place `k` |
| --- | --- | --- |
| Python | `sorted` is a merge sort. There is no quicksort. | `sorted(a)[k]`, or `numpy.partition(a, k)[k]` |
| Rust | `a.sort_unstable()` | `a.select_nth_unstable(k)` |
| Go | `slices.Sort(a)` | None |

For *all* of the `k` smallest, with a small `k`, Python has `heapq.nsmallest(k, a)`.

"Unstable" is no warning about the quality. It only means that equal values may change their order.

## Put it to work

### How slow are the slowest?

*Given the response times of 100,000 requests, find the median and the 95th, 99th and 100th percentile.*

The average is not a good measure here. A few very slow requests pull it up, although most users never notice them. So people ask: within which time were 99 percent answered? That is the value at a certain place in the sorted list, and so it is work for quickselect.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random


def kth(values: list[int], k: int) -> int:
    """The value that would be at place k. Keeps going in one part only."""
    while True:
        pivot = random.choice(values)
        smaller = [v for v in values if v < pivot]
        equal = values.count(pivot)
        if k < len(smaller):
            values = smaller
        elif k < len(smaller) + equal:
            return pivot
        else:
            k -= len(smaller) + equal
            values = [v for v in values if v > pivot]


def percentile(values: list[int], percent: int) -> int:
    """The smallest value that this many percent do not exceed."""
    count = (len(values) * percent + 99) // 100  # rounded up
    return kth(values, count - 1)  # places begin at 0


if __name__ == "__main__":
    x, times = 1, []
    for _ in range(100_000):  # most answers are quick, and a few are very slow
        x = x * 48271 % 2147483647
        times.append(20 + x % 60 if x // 1000 % 50 else 900 + x % 2000)
    print("average:", sum(times) // len(times), "ms")
    for percent in (50, 95, 99, 100):
        print(f"{percent} percent were answered within {percentile(times, percent)} ms")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The smallest value that this many percent do not exceed. Changes the order.
fn percentile(values: &mut [u64], percent: usize) -> u64 {
    let k = (values.len() * percent).div_ceil(100) - 1;
    *values.select_nth_unstable(k).1 // this is quickselect, from the standard library
}

fn main() {
    let (mut x, mut times) = (1u64, Vec::new());
    for _ in 0..100_000 {
        x = x * 48271 % 2147483647; // most answers are quick, and a few are very slow
        times.push(if x / 1000 % 50 > 0 {
            20 + x % 60
        } else {
            900 + x % 2000
        });
    }
    println!(
        "average: {} ms",
        times.iter().sum::<u64>() / times.len() as u64
    );
    for percent in [50, 95, 99, 100] {
        println!(
            "{percent} percent were answered within {} ms",
            percentile(&mut times, percent)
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
	"math/rand/v2"
)

// kth is the value that would be at place k. Keeps going in one part only.
func kth(values []int, k int) int {
	for {
		pivot := values[rand.IntN(len(values))]
		smaller, i, larger := 0, 0, len(values)
		for i < larger {
			switch v := values[i]; {
			case v < pivot:
				values[smaller], values[i] = v, values[smaller]
				smaller, i = smaller+1, i+1
			case v > pivot:
				larger--
				values[i], values[larger] = values[larger], v
			default:
				i++
			}
		}
		switch {
		case k < smaller:
			values = values[:smaller]
		case k < larger:
			return pivot
		default:
			values, k = values[larger:], k-larger
		}
	}
}

// percentile is the smallest value that this many percent do not exceed.
func percentile(values []int, percent int) int {
	return kth(values, (len(values)*percent+99)/100-1)
}

func main() {
	x, sum := 1, 0
	var times []int
	for range 100_000 { // most answers are quick, and a few are very slow
		x = x * 48271 % 2147483647
		time := 20 + x%60
		if x/1000%50 == 0 {
			time = 900 + x%2000
		}
		times, sum = append(times, time), sum+time
	}
	fmt.Println("average:", sum/len(times), "ms")
	for _, percent := range []int{50, 95, 99, 100} {
		fmt.Printf("%d percent were answered within %d ms\n", percent, percentile(times, percent))
	}
}
```

</div>
</div>

```text
average: 77 ms
50 percent were answered within 50 ms
95 percent were answered within 78 ms
99 percent were answered within 1429 ms
100 percent were answered within 1899 ms
```

Look at the numbers. The average says 77 ms. But half of the users waited at most 50, and one in a hundred waited longer than 1,429. The average describes nobody.

The Python version makes new lists in place of swapping. That is shorter, and in Python it is quicker, too. The Rust version uses the function from the library.

### Put parcels into three groups

*Express parcels to the front, slow ones to the back, all others in the middle. In one pass, and without a second list.*

This is one pass of quicksort, with nothing else. The "pivot" is the kind *normal*.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
ORDER = {"express": 0, "normal": 1, "slow": 2}


def group(parcels: list[tuple[str, str]]) -> int:
    """Express to the front, slow to the back. One pass, no second list."""
    front, i, back, looks = 0, 0, len(parcels), 0
    while i < back:
        looks += 1
        match ORDER[parcels[i][0]]:
            case 0:
                parcels[front], parcels[i] = parcels[i], parcels[front]
                front, i = front + 1, i + 1
            case 2:
                back -= 1
                parcels[i], parcels[back] = parcels[back], parcels[i]
            case _:
                i += 1
    return looks


if __name__ == "__main__":
    parcels = [
        ("slow", "P1"), ("express", "P2"), ("normal", "P3"), ("express", "P4"),
        ("normal", "P5"), ("slow", "P6"), ("express", "P7"),
    ]
    looks = group(parcels)
    for kind, number in parcels:
        print(number, kind)
    print(f"{looks} looks for {len(parcels)} parcels")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Debug, Clone, Copy)]
enum Kind {
    Express,
    Normal,
    Slow,
}
use Kind::*;

/// Express to the front, slow to the back. One pass, no second list.
fn group(parcels: &mut [(Kind, &str)]) -> usize {
    let (mut front, mut i, mut back, mut looks) = (0, 0, parcels.len(), 0);
    while i < back {
        looks += 1;
        match parcels[i].0 {
            Express => {
                parcels.swap(front, i);
                (front, i) = (front + 1, i + 1);
            }
            Slow => {
                back -= 1;
                parcels.swap(i, back);
            }
            Normal => i += 1,
        }
    }
    looks
}

fn main() {
    let mut parcels = [
        (Slow, "P1"),
        (Express, "P2"),
        (Normal, "P3"),
        (Express, "P4"),
        (Normal, "P5"),
        (Slow, "P6"),
        (Express, "P7"),
    ];
    let looks = group(&mut parcels);
    for (kind, number) in parcels {
        println!("{number} {}", format!("{kind:?}").to_lowercase());
    }
    println!("{looks} looks for {} parcels", parcels.len());
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Parcel struct{ kind, number string }

// group: express to the front, slow to the back. One pass, no second list.
func group(parcels []Parcel) (looks int) {
	front, i, back := 0, 0, len(parcels)
	for i < back {
		looks++
		switch parcels[i].kind {
		case "express":
			parcels[front], parcels[i] = parcels[i], parcels[front]
			front, i = front+1, i+1
		case "slow":
			back--
			parcels[i], parcels[back] = parcels[back], parcels[i]
		default:
			i++
		}
	}
	return looks
}

func main() {
	parcels := []Parcel{
		{"slow", "P1"}, {"express", "P2"}, {"normal", "P3"}, {"express", "P4"},
		{"normal", "P5"}, {"slow", "P6"}, {"express", "P7"},
	}
	looks := group(parcels)
	for _, p := range parcels {
		fmt.Println(p.number, p.kind)
	}
	fmt.Println(looks, "looks for", len(parcels), "parcels")
}
```

</div>
</div>

```text
P7 express
P2 express
P4 express
P3 normal
P5 normal
P6 slow
P1 slow
7 looks for 7 parcels
```

Seven parcels, seven looks. But P7 is in front of P2 now, although it came later. If the order within a group matters, use a stable method, such as [counting](/algorithms/searching/radix-sort/).

You will need this small pattern more often than quicksort itself: move finished tasks to the end, remove all zeros from an array, or separate valid lines from invalid ones, all in one pass.

## Where it is used

- **Sorting in libraries**: Go's `slices.Sort`, Rust's `sort_unstable`, C++'s `std::sort`. All are quicksorts with safety nets.
- **Statistics**: medians and percentiles in monitoring.
- **Databases and search**: "the first 100 by price" does not need everything sorted.
- **Building a [k-d tree](/data-structures/trees/k-d-tree/)**: at each level, you need the middle value.
- **Graphics cards and large clusters** sort with the same idea and many pivots at once, which is called *sample sort*.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Numbers and other small values in memory.
- No room for a second array.
- Only one value, or the first `k`, are needed: quickselect.
- Dividing into groups in one pass.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Equal items must keep their order. Merge sort.
- The data is a stream, or on a disk. Merge sort, or a heap.
- A guarantee for each single run. Heapsort, or merge sort.
- Linked lists.

</div>
</div>

## Drawbacks

- **Not stable.**
- **The worst case exists.** With a fixed rule for the pivot, a stranger can build a list that makes your server slow. With a random one, they cannot.
- **Many small details.** In 1993, Jon Bentley and Douglas McIlroy wrote a new `qsort` for Unix, because the ones in use at the time became quadratic with quite ordinary data.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Stable, or partly sorted | [Merge sort](/algorithms/searching/merge-sort/) | Keeps the order, uses sorted pieces. |
| The 10 largest of a stream | [Heap](/data-structures/trees/heaps/) with 10 places | Does not need all values at once. |
| Whole numbers, millions of them | [Radix sort](/algorithms/searching/radix-sort/) | Does not compare at all. |
| Approximate percentiles over days | A sketch, such as *t-digest* | A few kilobytes in place of all values. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "the middle value", "the hundredth largest", once | Quickselect. All the others may stay in disorder. |
| "first all of these, then all of those" | You need groups, and no order. |
| "without a second list" | It swaps in place. |

**Change one sentence.** "What is the middle of these million values?" Quickselect. "What is the middle, *after each new value*?" Starting again each time is far too slow. That is a case for two [heaps](/data-structures/trees/heaps/).

**The question that decides.** Do I really need *everything* in order? Very often, you only need one place or two groups.

**You have met this before.** On [Dynamic Array](/data-structures/foundations/dynamic-array/), you have removed many items in one pass, with one place to read and one to write. That also divides a list into two groups. But one of the two ways keeps the order inside a group, and the other one does not. Which one?

## Check yourself

<details class="check">
<summary>After one pass with the pivot 40, there are 30 values in the left zone and 5 in the middle one. What do you know about place 32?</summary>
<p>There is a 40. The middle zone goes from place 30 to 34.</p>
</details>

<details class="check">
<summary>Why does <code>i</code> stay where it is after a swap with the right side?</summary>
<p>The value that came from there has not been compared with the pivot yet.</p>
</details>

<details class="check">
<summary>A list has a million values, but only three different ones. How many passes does quicksort with three zones need?</summary>
<p>At most three. Each pass finishes one of the values completely.</p>
</details>

<details class="check">
<summary>Why is quickselect faster than sorting, if both begin in the same way?</summary>
<p>Sorting works on both sides, and has the full <code>n</code> on each level. Quickselect goes on in one side only, so the work gets less each time.</p>
</details>

<details class="check">
<summary>You need the median 100 times, and nothing changes in between. What do you do?</summary>
<p>Once is enough: remember it. And if you need 100 different percentiles, sort once and look them up.</p>
</details>

## Practice

The expected results are in brackets.

1. **Zeros to the end.** Move all zeros to the end of a list, and keep the order of the others. (`0 1 0 3 12` becomes `1 3 12 0 0`)
2. **The `k` largest**, in any order. (The 2 largest of `3 2 1 5 6 4` are 5 and 6)
3. **The nearest shops.** Points on a map, and you. Without sorting all of them. (You are at (0, 0). The shops are at (3, 4), (1, 1), (−2, 0), (6, 1) and (0, 3). The two nearest are (1, 1) and (−2, 0).)
4. **Even in front of odd**, in one pass. (`3 1 2 4 7 6` could become `6 4 2 1 7 3`)
5. **A better pivot.** Take the middle one of three random values. How much does that save? Count. (With 100,000 shuffled values, about a tenth of the comparisons. For ever larger lists, it gets close to 14 percent.)
6. **Nuts and bolts.** You have nuts and bolts of different sizes. You may only try whether a nut is too small, too large, or right for a bolt. Match them all. (With 1,000 pairs, trying every nut on every bolt takes about 250,000 tries. Yours should need fewer than 30,000.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> A place to write, which moves only if something is written. At the end, fill the rest with zeros.</p>
<p><strong>2.</strong> Quickselect for place <code>n − k</code>. Afterwards, everything to the right of it is larger or equal.</p>
<p><strong>3.</strong> The same, by distance. The square of the distance is enough.</p>
<p><strong>4.</strong> One pointer from the left, one from the right. Swap if both are on the wrong side.</p>
<p><strong>5.</strong> Count how many values each call of <code>partition</code> looks at. Draw three places, and take the middle one of the three values.</p>
<p><strong>6.</strong> Take a bolt, and divide the nuts with it. With the nut that fits, divide the bolts. Then the same again on both sides.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def zeros_to_the_end(values: list[int]) -> None:  # 1. a place to write
    write = 0
    for value in values:
        if value != 0:
            values[write] = value
            write += 1
    for i in range(write, len(values)):
        values[i] = 0


def largest(values: list, k: int) -> list:  # 2. everything from place n - k on
    values = list(values)
    kth(values, len(values) - k, Dice())
    return values[len(values) - k :]


def nearest(shops: list[tuple], me: tuple, k: int) -> list[tuple]:  # 3.
    far = [((x - me[0]) ** 2 + (y - me[1]) ** 2, (x, y)) for x, y in shops]
    kth(far, k - 1, Dice())  # pairs are compared by the distance first
    return [shop for _, shop in far[:k]]


def even_first(values: list[int]) -> None:  # 4. swap two that are both wrong
    left, right = 0, len(values) - 1
    while left < right:
        if values[left] % 2 == 0:
            left += 1
        elif values[right] % 2 == 1:
            right -= 1
        else:
            values[left], values[right] = values[right], values[left]


def looked_at(values: list, low: int, high: int, dice: Dice, three: bool):
    if high - low <= 1:  # 5. a quicksort that counts
        return 0
    pivot = values[dice.between(low, high)]
    if three:
        others = [values[dice.between(low, high)] for _ in range(2)]
        pivot = sorted([pivot, *others])[1]
    start, end = partition(values, low, high, pivot)
    return (
        high - low
        + looked_at(values, low, start, dice, three)
        + looked_at(values, end, high, dice, three)
    )


class Workbench:  # 6. a nut is only ever tried on a bolt
    def __init__(self) -> None:
        self.tries, self.dice = 0, Dice()

    def match(self, nuts: list[int], bolts: list[int]) -> list[tuple[int, int]]:
        if not nuts:
            return []
        bolt = bolts[self.dice.between(0, len(bolts))]
        self.tries += len(nuts)
        small = [nut for nut in nuts if nut < bolt]
        large = [nut for nut in nuts if nut > bolt]
        [nut] = [nut for nut in nuts if nut == bolt]
        self.tries += len(bolts) - 1  # and now the other way round
        thin = [b for b in bolts if b < nut]
        thick = [b for b in bolts if b > nut]
        pairs = self.match(small, thin)
        return pairs + [(nut, bolt)] + self.match(large, thick)


def shuffled(count: int, x: int) -> list[int]:
    drawn = []
    for i in range(count):
        x = x * 48271 % 2147483647
        drawn.append((x, i))
    return [i for _, i in sorted(drawn)]


if __name__ == "__main__":
    values = [0, 1, 0, 3, 12]
    zeros_to_the_end(values)
    print(values, sorted(largest([3, 2, 1, 5, 6, 4], 2)))
    print(nearest([(3, 4), (1, 1), (-2, 0), (6, 1), (0, 3)], (0, 0), 2))
    values = [3, 1, 2, 4, 7, 6]
    even_first(values)
    print(values)
    one, three = (
        looked_at(shuffled(100_000, 1), 0, 100_000, Dice(), three)
        for three in (False, True)
    )
    print(one, three, f"saved: {1 - three / one:.0%}")
    bench = Workbench()
    pairs = bench.match(shuffled(1000, 2), shuffled(1000, 3))
    print(all(nut == bolt for nut, bolt in pairs), len(pairs), bench.tries)
```

</details>
