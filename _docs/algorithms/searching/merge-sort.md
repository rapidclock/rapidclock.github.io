---
title: Merge Sort
description: Two sorted piles become one if you always take the smaller card on top. That one simple step sorts everything, keeps equal things in order, works with files that are larger than memory, and is inside the sort function you use every day.
level: Beginner
time: 45 min
prereqs:
  - /data-structures/foundations/cost/
  - /algorithms/searching/binary-search/
next:
  - /algorithms/searching/quicksort/
  - /data-structures/storage/lsm-tree/
---

## The problem

Sort these cards: 38, 27, 43, 3, 9, 82, 10, 27.

Most people pick up one card after the other, and put it into the right place in their hand. That is called *insertion sort*. For eight cards, it is excellent. But for each new card, half of the hand has to move, on average. For a million cards, that is about 250 billion moves.

Sorting is the most useful preparation there is. In sorted data you can use [binary search](/algorithms/searching/binary-search/), equal things are side by side, and the largest ones are at the end. So it is worth doing it well. With the method on this page, a million cards take about 20 million steps.

## Building the idea

### Step 1: Two sorted piles are easy

Suppose somebody gives you two piles that are **already sorted**, with the smallest card on top:

```text
    left:    3  27  38  43
    right:   9  10  27  82
```

You want one sorted pile. The smallest card of all is one of the **two on top**. It cannot be anywhere else. So compare these two, take the smaller one, and repeat: 3, then 9, then 10, and so on.

Each card is taken once, and for each one there is at most one comparison. For `n` cards, that is at most `n − 1`. This is called **merging**, and it is the only real work in the whole method.

### Step 2: Where do sorted piles come from?

From smaller sorted piles, by merging. And those? From still smaller ones. And at the very bottom are piles with **a single card**. One card is always sorted.

So cut the pile in the middle, again and again, until only single cards are left. That takes no thought at all. Then merge back up:

```text
    38 27 43 3 9 82 10 27
    38 27 │ 43 3 │ 9 82 │ 10 27          cut
    27 38 │ 3 43 │ 9 82 │ 10 27          merge pairs
    3 27 38 43   │ 9 10 27 82            merge fours
    3 9 10 27 27 38 43 82                merge eights
```

### Step 3: Count the work

On each level, every card is moved once. That is `n` steps per level. And how many levels are there? As often as you can halve `n` until 1 is left: 3 levels for 8 cards, and 20 for a million. All together: `n · log₂ n`.

That is always so. It does not matter whether the cards were nicely mixed or not. There is no bad case.

### Step 4: Equal cards stay in order

There are two 27s. At some point they are both on top, one on the left and one on the right. Which one comes first? **Always take the left one.** It was further to the front in the original pile, and so it stays in front.

This is called a **stable** sort. It sounds like a detail, but it is not. Sort a list of people by name, and then by town. If the second sort is stable, the people within each town are still sorted by name. You have sorted by two things, without writing a comparison for it.

### Step 5: Do not cut what is sorted already

Real data is rarely shuffled completely. A log file is sorted, except for a few lines. A list was sorted yesterday, and three entries were added.

So look first which pieces are **already in order**, and merge those. If the whole list is sorted, there is just one piece, and nothing to do at all.

That is the idea behind *Timsort*, which Tim Peters wrote for Python in 2002. It finds such pieces, makes very short ones longer with insertion sort, and merges cleverly. Python, Java (for objects), and Rust's stable sort all go back to this idea.

## What people get wrong

- **"Cutting is what sorts."** Cutting does nothing. All the work happens while merging.
- **"It needs `n log n` memory."** Each level is only needed until the next one is done. `n` additional places are enough.
- **"If equal, it does not matter which one."** It does, for anyone who sorts by two things.
- **"`n log n` is always better."** For ten cards, insertion sort is faster. That is why every library changes over to it for small pieces.
- **"Take the front card out of the list."** Removing the first item of an array moves all others. Use a position that goes forward, instead.

## Try it yourself

{% include viz.html type="merge-sort" %}

1. Watch the two fronts, and guess which one is taken next.
2. Watch the two 27s, marked a and b. Who comes first at the end?
3. Type values that are sorted already. How many comparisons are needed now?
4. The values at the start need 17 comparisons. That is the most that eight values can need. Why? (How many does a merge need at most?)

## Operations and their cost

| | Time | Extra memory |
| --- | --- | --- |
| Merge two lists with `n` values together | `O(n)` | `n` |
| Merge sort, always | `O(n log n)` | `n` |
| With pieces that are already sorted, `r` of them | `O(n log r)`, so `O(n)` for a sorted list | `n` |
| Insertion sort | `O(n²)`, but `O(n)` if nearly sorted | None |

**Can it be done faster?** Not by comparing. Eight cards can lie in 40,320 orders. Each comparison has two answers, so at best it rules out half of them. After 15 comparisons, you can tell apart at most 32,768 orders, and that is not enough. In general, about `n · log₂ n` are needed. If you want to be quicker, you must not compare. How that works is shown on the page about [radix sort](/algorithms/searching/radix-sort/).

## Build it by hand

### Build 1: Merge

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def merge(left: list, right: list) -> list:
    """Two sorted lists become one."""
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:
            out.append(right[j])
            j += 1
        else:  # smaller, or equal: the left one goes first
            out.append(left[i])
            i += 1
    return out + left[i:] + right[j:]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Two sorted lists become one.
fn merge<T: Ord + Copy>(left: &[T], right: &[T]) -> Vec<T> {
    let (mut out, mut i, mut j) = (Vec::with_capacity(left.len() + right.len()), 0, 0);
    while i < left.len() && j < right.len() {
        if right[j] < left[i] {
            out.push(right[j]);
            j += 1;
        } else {
            out.push(left[i]); // smaller, or equal: the left one goes first
            i += 1;
        }
    }
    out.extend_from_slice(&left[i..]);
    out.extend_from_slice(&right[j..]);
    out
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// merge makes one sorted list out of two.
func merge[T cmp.Ordered](left, right []T) []T {
	out, i, j := make([]T, 0, len(left)+len(right)), 0, 0
	for i < len(left) && j < len(right) {
		if right[j] < left[i] {
			out = append(out, right[j])
			j++
		} else { // smaller, or equal: the left one goes first
			out = append(out, left[i])
			i++
		}
	}
	out = append(out, left[i:]...)
	return append(out, right[j:]...)
}
```

</div>
</div>

Look at the condition. It asks whether the **right** one is *smaller*. In all other cases, including equal, the left one is taken. That is Step 4.

At the end, one of the two lists is used up. What is left of the other one is sorted, and is simply added.

### Build 2: Sort

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def merge_sort(values: list) -> list:
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    return merge(merge_sort(values[:middle]), merge_sort(values[middle:]))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn merge_sort<T: Ord + Copy>(values: &[T]) -> Vec<T> {
    if values.len() <= 1 {
        return values.to_vec();
    }
    let (left, right) = values.split_at(values.len() / 2);
    merge(&merge_sort(left), &merge_sort(right))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func mergeSort[T cmp.Ordered](values []T) []T {
	if len(values) <= 1 {
		return values
	}
	middle := len(values) / 2
	return merge(mergeSort(values[:middle]), mergeSort(values[middle:]))
}
```

</div>
</div>

It is written just as it was described: sort the left half, sort the right half, and merge.

### Build 3: Use what is sorted already

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def runs_of(values: list) -> list[list]:
    """Cut where a value is smaller than the one before it."""
    runs = [values[:1]]
    for before, value in zip(values, values[1:]):
        if value < before:
            runs.append([])
        runs[-1].append(value)
    return runs


def natural_sort(values: list) -> tuple[list, int]:
    """Merge pieces that are sorted already. Also says how many rounds it took."""
    runs, rounds = runs_of(values), 0
    while len(runs) > 1:
        rounds += 1
        pairs = [merge(a, b) for a, b in zip(runs[::2], runs[1::2])]
        runs = pairs + runs[len(pairs) * 2 :]  # one may be left without a partner
    return runs[0], rounds
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Merge pieces that are sorted already. Also says how many rounds it took.
fn natural_sort<T: Ord + Copy>(values: &[T]) -> (Vec<T>, usize) {
    // Cut where a value is smaller than the one before it.
    let runs = values.chunk_by(|before, value| before <= value);
    let (mut runs, mut rounds): (Vec<Vec<T>>, _) = (runs.map(<[T]>::to_vec).collect(), 0);
    while runs.len() > 1 {
        rounds += 1;
        let next = runs.chunks(2).map(|pair| match pair {
            [a, b] => merge(a, b),
            alone => alone[0].clone(), // one may be left without a partner
        });
        runs = next.collect();
    }
    (runs.pop().unwrap_or_default(), rounds)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// runsOf cuts where a value is smaller than the one before it.
func runsOf[T cmp.Ordered](values []T) (runs [][]T) {
	start := 0
	for i := 1; i <= len(values); i++ {
		if i == len(values) || values[i] < values[i-1] {
			runs = append(runs, values[start:i])
			start = i
		}
	}
	return runs
}

// naturalSort merges pieces that are sorted already. Also says how many rounds it took.
func naturalSort[T cmp.Ordered](values []T) (sorted []T, rounds int) {
	runs := runsOf(values)
	for len(runs) > 1 {
		rounds++
		var next [][]T
		for i := 0; i < len(runs); i += 2 {
			if i+1 < len(runs) {
				next = append(next, merge(runs[i], runs[i+1]))
			} else {
				next = append(next, runs[i]) // one may be left without a partner
			}
		}
		runs = next
	}
	return slices.Concat(runs...), rounds
}
```

</div>
</div>

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
print(*merge([3, 27, 38, 43], [9, 10, 27, 82]))
print(*merge_sort([38, 27, 43, 3, 9, 82, 10, 27]))

x, values = 1, []
for _ in range(50_000):
    x = x * 48271 % 2147483647
    values.append(x % 1000)
assert merge_sort(values) == natural_sort(values)[0] == sorted(values)
print("50000 random values:", natural_sort(values)[1], "rounds")

values = sorted(values)
print("sorted already:", natural_sort(values)[1], "rounds")
values += [5, 700, 3]  # three new ones at the end
print("sorted, and three new ones:", natural_sort(values)[1], "rounds")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let show = |list: Vec<i32>| {
    list.iter()
        .map(i32::to_string)
        .collect::<Vec<_>>()
        .join(" ")
};
println!("{}", show(merge(&[3, 27, 38, 43], &[9, 10, 27, 82])));
println!("{}", show(merge_sort(&[38, 27, 43, 3, 9, 82, 10, 27])));

let (mut x, mut values) = (1u64, Vec::new());
for _ in 0..50_000 {
    x = x * 48271 % 2147483647;
    values.push(x % 1000);
}
let (sorted, rounds) = natural_sort(&values);
assert_eq!(merge_sort(&values), sorted);
values.sort();
assert_eq!(values, sorted);
println!("50000 random values: {rounds} rounds");

println!("sorted already: {} rounds", natural_sort(&values).1);
values.extend([5, 700, 3]); // three new ones at the end
println!(
    "sorted, and three new ones: {} rounds",
    natural_sort(&values).1
);
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
fmt.Println(show(merge([]int{3, 27, 38, 43}, []int{9, 10, 27, 82})))
fmt.Println(show(mergeSort([]int{38, 27, 43, 3, 9, 82, 10, 27})))

x := 1
var values []int
for range 50_000 {
	x = x * 48271 % 2147483647
	values = append(values, x%1000)
}
sorted, rounds := naturalSort(values)
if !slices.Equal(mergeSort(values), sorted) || !slices.IsSorted(sorted) {
	panic("not sorted")
}
fmt.Println("50000 random values:", rounds, "rounds")

_, rounds = naturalSort(sorted)
fmt.Println("sorted already:", rounds, "rounds")
_, rounds = naturalSort(append(sorted, 5, 700, 3)) // three new ones at the end
fmt.Println("sorted, and three new ones:", rounds, "rounds")
```

</div>
</div>

```text
3 9 10 27 27 38 43 82
3 9 10 27 27 38 43 82
50000 random values: 15 rounds
sorted already: 0 rounds
sorted, and three new ones: 2 rounds
```

Random values consist of about 25,000 sorted pieces, with two values each on average, and it takes 15 rounds to get down to one. A sorted list needs none. And with three new entries at the end, two rounds are enough. Sorting again after a small change is nearly free.

**Break it on purpose.**

**Break 1: take the right one if both are equal.**

```text
AssertionError: ['dee', 'ben', 'cy', 'ana']
```

The people were sorted by name. After sorting by town, `dee` is now in front of `ben`. Numbers would never have shown you this, since one 27 looks like the other.

**Break 2: forget what is left over.**

```text
3 9 10 27 27 38 43
3
```

At each merge, the last cards are lost. Of eight, a single one is left. Always check that as many come out as went in.

**Break 3: cut badly.** Cut off only one card each time, and not half of them.

```text
RecursionError: maximum recursion depth exceeded
```

The result would be right. But the program goes down by one card per level, 50,000 levels deep, and Python gives up at 1,000. Even without that limit, it would now be insertion sort, with its billions of steps. **Halving is what makes it fast.**

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def merge(left: list, right: list) -> list:
    """Two sorted lists become one."""
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:
            out.append(right[j])
            j += 1
        else:  # smaller, or equal: the left one goes first
            out.append(left[i])
            i += 1
    return out + left[i:] + right[j:]


def merge_sort(values: list) -> list:
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    return merge(merge_sort(values[:middle]), merge_sort(values[middle:]))


def runs_of(values: list) -> list[list]:
    """Cut where a value is smaller than the one before it."""
    runs = [values[:1]]
    for before, value in zip(values, values[1:]):
        if value < before:
            runs.append([])
        runs[-1].append(value)
    return runs


def natural_sort(values: list) -> tuple[list, int]:
    """Merge pieces that are sorted already. Also says how many rounds it took."""
    runs, rounds = runs_of(values), 0
    while len(runs) > 1:
        rounds += 1
        pairs = [merge(a, b) for a, b in zip(runs[::2], runs[1::2])]
        runs = pairs + runs[len(pairs) * 2 :]  # one may be left without a partner
    return runs[0], rounds


if __name__ == "__main__":
    print(*merge([3, 27, 38, 43], [9, 10, 27, 82]))
    print(*merge_sort([38, 27, 43, 3, 9, 82, 10, 27]))

    x, values = 1, []
    for _ in range(50_000):
        x = x * 48271 % 2147483647
        values.append(x % 1000)
    assert merge_sort(values) == natural_sort(values)[0] == sorted(values)
    print("50000 random values:", natural_sort(values)[1], "rounds")

    values = sorted(values)
    print("sorted already:", natural_sort(values)[1], "rounds")
    values += [5, 700, 3]  # three new ones at the end
    print("sorted, and three new ones:", natural_sort(values)[1], "rounds")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Two sorted lists become one.
fn merge<T: Ord + Copy>(left: &[T], right: &[T]) -> Vec<T> {
    let (mut out, mut i, mut j) = (Vec::with_capacity(left.len() + right.len()), 0, 0);
    while i < left.len() && j < right.len() {
        if right[j] < left[i] {
            out.push(right[j]);
            j += 1;
        } else {
            out.push(left[i]); // smaller, or equal: the left one goes first
            i += 1;
        }
    }
    out.extend_from_slice(&left[i..]);
    out.extend_from_slice(&right[j..]);
    out
}

fn merge_sort<T: Ord + Copy>(values: &[T]) -> Vec<T> {
    if values.len() <= 1 {
        return values.to_vec();
    }
    let (left, right) = values.split_at(values.len() / 2);
    merge(&merge_sort(left), &merge_sort(right))
}

/// Merge pieces that are sorted already. Also says how many rounds it took.
fn natural_sort<T: Ord + Copy>(values: &[T]) -> (Vec<T>, usize) {
    // Cut where a value is smaller than the one before it.
    let runs = values.chunk_by(|before, value| before <= value);
    let (mut runs, mut rounds): (Vec<Vec<T>>, _) = (runs.map(<[T]>::to_vec).collect(), 0);
    while runs.len() > 1 {
        rounds += 1;
        let next = runs.chunks(2).map(|pair| match pair {
            [a, b] => merge(a, b),
            alone => alone[0].clone(), // one may be left without a partner
        });
        runs = next.collect();
    }
    (runs.pop().unwrap_or_default(), rounds)
}

fn main() {
    let show = |list: Vec<i32>| {
        list.iter()
            .map(i32::to_string)
            .collect::<Vec<_>>()
            .join(" ")
    };
    println!("{}", show(merge(&[3, 27, 38, 43], &[9, 10, 27, 82])));
    println!("{}", show(merge_sort(&[38, 27, 43, 3, 9, 82, 10, 27])));

    let (mut x, mut values) = (1u64, Vec::new());
    for _ in 0..50_000 {
        x = x * 48271 % 2147483647;
        values.push(x % 1000);
    }
    let (sorted, rounds) = natural_sort(&values);
    assert_eq!(merge_sort(&values), sorted);
    values.sort();
    assert_eq!(values, sorted);
    println!("50000 random values: {rounds} rounds");

    println!("sorted already: {} rounds", natural_sort(&values).1);
    values.extend([5, 700, 3]); // three new ones at the end
    println!(
        "sorted, and three new ones: {} rounds",
        natural_sort(&values).1
    );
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

// merge makes one sorted list out of two.
func merge[T cmp.Ordered](left, right []T) []T {
	out, i, j := make([]T, 0, len(left)+len(right)), 0, 0
	for i < len(left) && j < len(right) {
		if right[j] < left[i] {
			out = append(out, right[j])
			j++
		} else { // smaller, or equal: the left one goes first
			out = append(out, left[i])
			i++
		}
	}
	out = append(out, left[i:]...)
	return append(out, right[j:]...)
}


func mergeSort[T cmp.Ordered](values []T) []T {
	if len(values) <= 1 {
		return values
	}
	middle := len(values) / 2
	return merge(mergeSort(values[:middle]), mergeSort(values[middle:]))
}


// runsOf cuts where a value is smaller than the one before it.
func runsOf[T cmp.Ordered](values []T) (runs [][]T) {
	start := 0
	for i := 1; i <= len(values); i++ {
		if i == len(values) || values[i] < values[i-1] {
			runs = append(runs, values[start:i])
			start = i
		}
	}
	return runs
}

// naturalSort merges pieces that are sorted already. Also says how many rounds it took.
func naturalSort[T cmp.Ordered](values []T) (sorted []T, rounds int) {
	runs := runsOf(values)
	for len(runs) > 1 {
		rounds++
		var next [][]T
		for i := 0; i < len(runs); i += 2 {
			if i+1 < len(runs) {
				next = append(next, merge(runs[i], runs[i+1]))
			} else {
				next = append(next, runs[i]) // one may be left without a partner
			}
		}
		runs = next
	}
	return slices.Concat(runs...), rounds
}


func main() {
	show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
	fmt.Println(show(merge([]int{3, 27, 38, 43}, []int{9, 10, 27, 82})))
	fmt.Println(show(mergeSort([]int{38, 27, 43, 3, 9, 82, 10, 27})))

	x := 1
	var values []int
	for range 50_000 {
		x = x * 48271 % 2147483647
		values = append(values, x%1000)
	}
	sorted, rounds := naturalSort(values)
	if !slices.Equal(mergeSort(values), sorted) || !slices.IsSorted(sorted) {
		panic("not sorted")
	}
	fmt.Println("50000 random values:", rounds, "rounds")

	_, rounds = naturalSort(sorted)
	fmt.Println("sorted already:", rounds, "rounds")
	_, rounds = naturalSort(append(sorted, 5, 700, 3)) // three new ones at the end
	fmt.Println("sorted, and three new ones:", rounds, "rounds")
}
```

</div>
</div>

These versions make new lists all the time, to stay readable. Serious ones use a single second array, and copy back and forth.

## In your standard library

| | Stable | Not stable, sometimes faster |
| --- | --- | --- |
| Python | `sorted(items, key=…)`, `items.sort()` | None |
| Rust | `items.sort()`, `sort_by_key` | `items.sort_unstable()` |
| Go | `slices.SortStableFunc(items, …)` | `slices.Sort(items)`, `slices.SortFunc` |

In Go, you have to pay attention: the normal `slices.Sort` is **not** stable.

For merging alone: Python has `heapq.merge(a, b, c)`, which takes any number of sorted sources. In Rust there is `itertools::merge`. If you can choose, sort with a *key* and not with a comparison. It is shorter, and it is hard to get wrong.

## Put it to work

### How similar are two tastes?

*Five people ranked the same films. Whose taste is most like mine?*

A good measure is: how many **pairs** of films did we put the other way round? With my ranking as 0, 1, 2, 3, 4, this means: how often is a larger number in front of a smaller one? Comparing all pairs would work, but for a list of 100,000 it would be five billion.

Merge sort finds it in passing. When a value is taken from the **right** pile, it belongs in front of everything that is still in the left one. But it was behind all of that. So each of these is one wrong pair, and we can count them **all at once**.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def inversions(ranking: list[int]) -> tuple[list[int], int]:
    """Sorted, and how many pairs were in the wrong order."""
    if len(ranking) <= 1:
        return ranking, 0
    middle = len(ranking) // 2
    left, a = inversions(ranking[:middle])
    right, b = inversions(ranking[middle:])
    out, i, wrong = [], 0, a + b
    for value in right:
        while i < len(left) and left[i] < value:
            out.append(left[i])
            i += 1
        out.append(value)
        wrong += len(left) - i  # it was behind all of these, and belongs before them
    return out + left[i:], wrong


if __name__ == "__main__":
    mine = ["alien", "brazil", "cube", "dune", "exile"]
    others = {
        "ana": ["alien", "cube", "brazil", "dune", "exile"],
        "ben": ["exile", "dune", "cube", "brazil", "alien"],
        "cy": ["brazil", "alien", "cube", "exile", "dune"],
    }
    for name, films in others.items():
        ranking = [mine.index(film) for film in films]
        print(f"{name}: {inversions(ranking)[1]} of 10 pairs the other way round")
    n = 100_000
    print(inversions(list(range(n, 0, -1)))[1], "for a list of 100000 from back to front")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Sorted, and how many pairs were in the wrong order.
fn inversions(ranking: &[usize]) -> (Vec<usize>, usize) {
    if ranking.len() <= 1 {
        return (ranking.to_vec(), 0);
    }
    let (left, right) = ranking.split_at(ranking.len() / 2);
    let ((left, a), (right, b)) = (inversions(left), inversions(right));
    let (mut out, mut i, mut wrong) = (Vec::with_capacity(ranking.len()), 0, a + b);
    for value in right {
        while i < left.len() && left[i] < value {
            out.push(left[i]);
            i += 1;
        }
        out.push(value);
        wrong += left.len() - i; // it was behind all of these, and belongs before them
    }
    out.extend(&left[i..]);
    (out, wrong)
}

fn main() {
    let mine = ["alien", "brazil", "cube", "dune", "exile"];
    let others = [
        ("ana", ["alien", "cube", "brazil", "dune", "exile"]),
        ("ben", ["exile", "dune", "cube", "brazil", "alien"]),
        ("cy", ["brazil", "alien", "cube", "exile", "dune"]),
    ];
    for (name, films) in others {
        let ranking = films.map(|film| mine.iter().position(|m| *m == film).unwrap());
        println!(
            "{name}: {} of 10 pairs the other way round",
            inversions(&ranking).1
        );
    }
    let backwards: Vec<usize> = (1..=100_000).rev().collect();
    println!(
        "{} for a list of 100000 from back to front",
        inversions(&backwards).1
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
)

// inversions gives the sorted list, and how many pairs were in the wrong order.
func inversions(ranking []int) (sorted []int, wrong int) {
	if len(ranking) <= 1 {
		return ranking, 0
	}
	middle := len(ranking) / 2
	left, a := inversions(ranking[:middle])
	right, b := inversions(ranking[middle:])
	i, wrong := 0, a+b
	for _, value := range right {
		for i < len(left) && left[i] < value {
			sorted = append(sorted, left[i])
			i++
		}
		sorted = append(sorted, value)
		wrong += len(left) - i // it was behind all of these, and belongs before them
	}
	return append(sorted, left[i:]...), wrong
}

func main() {
	mine := []string{"alien", "brazil", "cube", "dune", "exile"}
	others := []struct {
		name  string
		films []string
	}{
		{"ana", []string{"alien", "cube", "brazil", "dune", "exile"}},
		{"ben", []string{"exile", "dune", "cube", "brazil", "alien"}},
		{"cy", []string{"brazil", "alien", "cube", "exile", "dune"}},
	}
	for _, other := range others {
		var ranking []int
		for _, film := range other.films {
			ranking = append(ranking, slices.Index(mine, film))
		}
		_, wrong := inversions(ranking)
		fmt.Printf("%s: %d of 10 pairs the other way round\n", other.name, wrong)
	}
	var backwards []int
	for n := 100_000; n > 0; n-- {
		backwards = append(backwards, n)
	}
	_, wrong := inversions(backwards)
	fmt.Println(wrong, "for a list of 100000 from back to front")
}
```

</div>
</div>

```text
ana: 1 of 10 pairs the other way round
ben: 10 of 10 pairs the other way round
cy: 2 of 10 pairs the other way round
4999950000 for a list of 100000 from back to front
```

The last line has nearly five billion wrong pairs, and yet it took less than a second. You will meet this trick again: while something is being sorted, count what is overtaken.

### Sort a file that does not fit into memory

*A file has far more lines than fit into memory. Sort it.*

1. Read as much as fits. Sort it, and write it to a file of its own. Repeat until everything has been read.
2. Open all these files at once, and **merge** them. For that, you only need the front line of each file.

With ten files, looking through ten front lines each time is still fine. With a thousand, use a [heap](/data-structures/trees/heaps/) to find the smallest one.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
import tempfile
from pathlib import Path
from typing import Iterator

ROOM = 10_000  # so many lines fit into memory at once


def sorted_pieces(lines: Iterator[str], folder: Path) -> list[Path]:
    """Sort what fits into memory, write it to a file, and go on."""
    pieces, batch = [], []
    for line in lines:
        batch.append(line)
        if len(batch) == ROOM:
            pieces.append(write(batch, folder / f"piece{len(pieces)}"))
            batch = []
    if batch:
        pieces.append(write(batch, folder / f"piece{len(pieces)}"))
    return pieces


def write(batch: list[str], path: Path) -> Path:
    path.write_text("".join(line + "\n" for line in sorted(batch)))
    return path


def merged(pieces: list[Path]) -> Iterator[str]:
    """All lines in order. From each file, only the front line is in memory."""
    files = [path.open() for path in pieces]
    fronts = [(file.readline(), number) for number, file in enumerate(files)]
    heapq.heapify(fronts)
    while fronts:
        line, number = fronts[0]
        yield line.rstrip("\n")
        if following := files[number].readline():
            heapq.heapreplace(fronts, (following, number))
        else:
            heapq.heappop(fronts)
            files[number].close()


def big_input() -> Iterator[str]:
    x = 1
    for _ in range(95_000):
        x = x * 48271 % 2147483647
        yield f"{x:010}"


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        pieces = sorted_pieces(big_input(), Path(folder))
        count, before = 0, ""
        for line in merged(pieces):
            assert before <= line
            count, before = count + 1, line
            if count <= 3:
                print(line)
        print(f"{count} lines in order, out of {len(pieces)} files")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::BinaryHeap;
use std::fs::File;
use std::io::{BufRead, BufReader, BufWriter, Lines, Result, Write};
use std::path::{Path, PathBuf};

const ROOM: usize = 10_000; // so many lines fit into memory at once

/// Sort what fits into memory, write it to a file, and go on.
fn sorted_pieces(
    lines: impl Iterator<Item = String>,
    folder: &Path,
) -> Result<Vec<PathBuf>> {
    let (mut lines, mut pieces) = (lines.peekable(), Vec::new());
    while lines.peek().is_some() {
        let mut batch: Vec<String> = lines.by_ref().take(ROOM).collect();
        batch.sort();
        let path = folder.join(format!("piece{}", pieces.len()));
        let mut file = BufWriter::new(File::create(&path)?);
        for line in &batch {
            writeln!(file, "{line}")?;
        }
        file.flush()?;
        pieces.push(path);
    }
    Ok(pieces)
}

/// Gives all lines in order. From each file, only the front line is in memory.
struct Merged {
    files: Vec<Lines<BufReader<File>>>,
    fronts: BinaryHeap<Reverse<(String, usize)>>,
}

impl Merged {
    fn new(pieces: &[PathBuf]) -> Result<Self> {
        let mut merged = Merged {
            files: Vec::new(),
            fronts: BinaryHeap::new(),
        };
        for (number, path) in pieces.iter().enumerate() {
            merged.files.push(BufReader::new(File::open(path)?).lines());
            merged.refill(number)?;
        }
        Ok(merged)
    }

    fn refill(&mut self, number: usize) -> Result<()> {
        if let Some(line) = self.files[number].next() {
            self.fronts.push(Reverse((line?, number)));
        }
        Ok(())
    }
}

impl Iterator for Merged {
    type Item = Result<String>;

    fn next(&mut self) -> Option<Self::Item> {
        let Reverse((line, number)) = self.fronts.pop()?;
        Some(self.refill(number).map(|()| line))
    }
}

fn big_input() -> impl Iterator<Item = String> {
    let mut x = 1u64;
    (0..95_000).map(move |_| {
        x = x * 48271 % 2147483647;
        format!("{x:010}")
    })
}

fn main() -> Result<()> {
    let folder = std::env::temp_dir().join(format!("bigfile-{}", std::process::id()));
    std::fs::create_dir_all(&folder)?;
    let pieces = sorted_pieces(big_input(), &folder)?;
    let (mut count, mut before) = (0, String::new());
    for line in Merged::new(&pieces)? {
        let line = line?;
        assert!(before <= line);
        count += 1;
        if count <= 3 {
            println!("{line}");
        }
        before = line;
    }
    println!("{count} lines in order, out of {} files", pieces.len());
    std::fs::remove_dir_all(&folder)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bufio"
	"container/heap"
	"fmt"
	"iter"
	"os"
	"path/filepath"
	"slices"
	"strings"
)

const room = 10_000 // so many lines fit into memory at once

// sortedPieces sorts what fits into memory, writes it to a file, and goes on.
func sortedPieces(lines iter.Seq[string], folder string) (pieces []string) {
	var batch []string
	write := func() {
		slices.Sort(batch)
		path := filepath.Join(folder, fmt.Sprint("piece", len(pieces)))
		must(os.WriteFile(path, []byte(strings.Join(batch, "\n")+"\n"), 0o600))
		pieces, batch = append(pieces, path), nil
	}
	for line := range lines {
		if batch = append(batch, line); len(batch) == room {
			write()
		}
	}
	if len(batch) > 0 {
		write()
	}
	return pieces
}

// Fronts is a heap of open files, by the line that comes next in each.
type Fronts []*bufio.Scanner

func (f Fronts) Len() int           { return len(f) }
func (f Fronts) Less(i, j int) bool { return f[i].Text() < f[j].Text() }
func (f Fronts) Swap(i, j int)      { f[i], f[j] = f[j], f[i] }
func (f *Fronts) Push(x any)        { *f = append(*f, x.(*bufio.Scanner)) }
func (f *Fronts) Pop() any {
	last := (*f)[len(*f)-1]
	*f = (*f)[:len(*f)-1]
	return last
}

// merged gives all lines in order. From each file, only the front line is in memory.
func merged(pieces []string) iter.Seq[string] {
	return func(yield func(string) bool) {
		var fronts Fronts
		for _, path := range pieces {
			file, err := os.Open(path)
			must(err)
			defer file.Close()
			lines := bufio.NewScanner(file)
			if lines.Scan() {
				fronts = append(fronts, lines)
			}
		}
		heap.Init(&fronts)
		for len(fronts) > 0 {
			if !yield(fronts[0].Text()) {
				return
			}
			if fronts[0].Scan() {
				heap.Fix(&fronts, 0)
			} else {
				heap.Pop(&fronts)
			}
		}
	}
}

func bigInput(yield func(string) bool) {
	x := 1
	for range 95_000 {
		x = x * 48271 % 2147483647
		if !yield(fmt.Sprintf("%010d", x)) {
			return
		}
	}
}

func must(err error) {
	if err != nil {
		panic(err)
	}
}

func main() {
	folder, err := os.MkdirTemp("", "bigfile")
	must(err)
	defer os.RemoveAll(folder)
	pieces := sortedPieces(bigInput, folder)
	count, before := 0, ""
	for line := range merged(pieces) {
		if line < before {
			panic("not in order")
		}
		count, before = count+1, line
		if count <= 3 {
			fmt.Println(line)
		}
	}
	fmt.Printf("%d lines in order, out of %d files\n", count, len(pieces))
}
```

</div>
</div>

```text
0000006551
0000013329
0000029971
95000 lines in order, out of 10 files
```

The files are read from front to back only, without jumping. That is what disks are best at. The Unix command `sort` works like this, and so do databases when they need to sort more than fits into memory. An [LSM tree](/data-structures/storage/lsm-tree/) does nothing else all day.

## Where it is used

- **In your language.** Python's `sort` and Rust's `sort` are merge sorts that make use of what is sorted already.
- **Databases**: sorting large results, and joining two tables that are sorted by the same column.
- **Many computers at once.** Each one sorts its part, and then they merge.
- **Version control.** Merging two sorted lists of files, or of changes.
- **Linked lists.** It needs no jumping, so it is the best way to sort them.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Equal items must stay in order.
- The data is partly sorted already.
- More data than memory, or data that arrives from several sorted sources.
- A guarantee is needed: never slower than `n log n`.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Memory is short. A second array is needed.
- Simple numbers, where nobody can tell equal ones apart. [Quicksort](/algorithms/searching/quicksort/) is often faster.
- Only the ten smallest. A [heap](/data-structures/trees/heaps/).
- Numbers from a small range. [Counting](/algorithms/searching/radix-sort/).

</div>
</div>

In everyday work, call `sort`. You need merging itself more often than you would think, whenever two sources are sorted.

## Drawbacks

- **A second array** of the same size.
- **Copying.** Everything is moved on each level, even if it hardly changes place.
- **The simple version knows nothing about order.** It takes just as long for sorted data. Only finding the sorted pieces helps.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Numbers in memory | [Quicksort](/algorithms/searching/quicksort/) | No second array, and close together in memory. |
| Up to about 20 items | Insertion sort | Nothing is simpler. |
| Numbers or short texts, millions of them | [Radix sort](/algorithms/searching/radix-sort/) | Does not compare. |
| The smallest `k` | [Heap](/data-structures/trees/heaps/), or [quickselect](/algorithms/searching/quicksort/) | Sorts only what you need. |
| Always sorted, with many changes | [Balanced tree](/data-structures/trees/red-black-tree/) | Sorting again each time is wasteful. |

## Check yourself

<details class="check">
<summary>What is the smallest number of comparisons for merging two lists with 4 values each? And the largest?</summary>
<p>4, if all of the one list are smaller than all of the other. 7, if they take turns until the end.</p>
</details>

<details class="check">
<summary>How many levels does a list with 1,000 values have?</summary>
<p>10, since 2 to the power of 10 is 1,024.</p>
</details>

<details class="check">
<summary>A list should be sorted by town, and within each town by age. How do you do that with two stable sorts?</summary>
<p>First by age, and then by town. The more important one comes <em>last</em>.</p>
</details>

<details class="check">
<summary>Your list has a million sorted entries, and you add 100 at the end. What is the best way to sort it again?</summary>
<p>Sort the 100 and merge: about a million steps. In Python and Rust, simply call <code>sort</code>, which notices this by itself.</p>
</details>

<details class="check">
<summary>While counting wrong pairs, why is <code>len(left) − i</code> added and not 1?</summary>
<p>All values that are left in the left pile are larger than this one, and were in front of it. Each of them makes one wrong pair.</p>
</details>

## Practice

1. **Merge into the first.** An array has room for `n + m` values, and the first `n` are filled and sorted. Merge a second sorted array into it, without any extra memory.
2. **Sort a linked list.**
3. **What is in both?** Two sorted lists. Give the values that occur in both.
4. **Merge many.** `k` sorted lists with `n` values together, in `O(n log k)`.
5. **How many smaller ones come after?** For each value of a list, count the smaller ones to the right of it.
6. **Without calling itself.** Write merge sort with loops only: first pairs, then fours, then eights.

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Begin at the back, with the largest. Then nothing that is still needed is overwritten.</p>
<p><strong>2.</strong> Find the middle with a slow and a fast pointer. Merging only changes arrows, and needs no extra memory at all.</p>
<p><strong>3.</strong> Compare both fronts. Equal: take it, and both go on. Otherwise only the smaller one goes on.</p>
<p><strong>4.</strong> A heap with the fronts, or merge them in pairs, as in <code>natural_sort</code>.</p>
<p><strong>5.</strong> Like the wrong pairs, but sort places instead of values, and add the number to each one separately.</p>
<p><strong>6.</strong> A width that doubles: 1, 2, 4, and so on.</p>
</details>
