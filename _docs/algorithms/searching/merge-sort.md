---
title: Merge Sort
description: Two sorted piles become one if you always take the smaller card on top. That one simple step sorts everything, keeps equal things in order, works with files that are larger than memory, and is inside the sort function you use every day.
level: Beginner
time: 50 min
prereqs:
  - /data-structures/foundations/cost/
  - /data-structures/foundations/recursion/
  - /algorithms/searching/binary-search/
next:
  - /algorithms/searching/quicksort/
  - /algorithms/techniques/divide-and-conquer/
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

### Step 2: Ask somebody else to sort the halves

Nobody gives you sorted piles, though. So ask for them.

Cut your eight cards in the middle. Hand the left four to a friend and say: *bring them back sorted*. Hand the right four to another friend. When both piles are back, merge them. That is all you have to do yourself, and merging is something you can do.

And how do your friends do it? **In exactly the same way.** The one with 38 27 43 3 cuts them into 38 27 and 43 3, and asks two more friends. The one with 38 27 cuts as well, and hands a single card to each of two others. Whoever gets **a single card** gives it straight back. One card is always sorted.

Not one person in this whole chain knows how to sort. They can cut a pile, and they can merge two sorted ones. That is enough.

A method that hands smaller pieces of the same task to itself is called **recursive**. ([Recursion from Zero](/data-structures/foundations/recursion/) begins at the very beginning. If you have never written such a function, read it first.) The four things that every recursive function needs are all there:

| | |
| --- | --- |
| **Promise** | `merge_sort(values)` returns the same values, sorted |
| **Stop** | One value or none: give it back as it is |
| **Smaller** | The left half and the right half |
| **Put together** | Merge the two sorted halves |

Why is the result right? A single card is sorted. So the piles of two are, if merging works. So the piles of four are, and so on up to the top. You only have to check one thing yourself: that *merging two sorted piles gives a sorted pile*. And that was Step 1.

### Step 3: In which order does it happen?

All the cuts together look like this:

```text
                 38 27 43 3 9 82 10 27
                /                     \
        38 27 43 3                   9 82 10 27
        /        \                   /        \
     38 27       43 3             9 82       10 27
     /   \       /   \            /   \      /   \
   38    27    43    3          9     82   10    27
```

It is tempting to think that the program works through this picture row by row. It does not. You hand out the left pile, and then you **wait** until it is back. Only then do you hand out the right one. So the whole left half is finished before anybody touches the 9. These are the seven merges, in the order in which they happen:

| | Merge | Result |
| --- | --- | --- |
| 1 | 38 and 27 | 27 38 |
| 2 | 43 and 3 | 3 43 |
| 3 | 27 38 and 3 43 | 3 27 38 43: the left half is done |
| 4 | 9 and 82 | 9 82 |
| 5 | 10 and 27 | 10 27 |
| 6 | 9 82 and 10 27 | 9 10 27 82: the right half is done |
| 7 | 3 27 38 43 and 9 10 27 82 | 3 9 10 27 27 38 43 82 |

If you put a `print` into the function, this is what you will see.

### Step 4: Count the work

Look at the picture row by row now. The order does not matter for counting. In each row of merges, every card is moved once. That is `n` steps per row. And how many rows are there? As often as you can halve `n` until 1 is left: 3 rows for 8 cards, and 20 for a million. All together: `n · log₂ n`.

That is always so. It does not matter whether the cards were nicely mixed or not. There is no bad case.

### Step 5: Equal cards stay in order

There are two 27s. At some point they are both on top, one on the left and one on the right. Which one comes first? **Always take the left one.** It was further to the front in the original pile, and so it stays in front.

This is called a **stable** sort. It sounds like a detail, but it is not. Sort a list of people by name, and then by town. If the second sort is stable, the people within each town are still sorted by name. You have sorted by two things, without writing a comparison for it.

### Step 6: Do not cut what is sorted already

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
from typing import Any, Callable


def itself(item: Any) -> Any:
    return item


def merge(left: list, right: list, key: Callable = itself) -> list:
    """Two sorted lists become one."""
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(right[j]) < key(left[i]):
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
fn merge<T: Copy, K: Ord>(left: &[T], right: &[T], key: fn(&T) -> K) -> Vec<T> {
    let (mut out, mut i, mut j) = (Vec::with_capacity(left.len() + right.len()), 0, 0);
    while i < left.len() && j < right.len() {
        if key(&right[j]) < key(&left[i]) {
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
func merge[T any, K cmp.Ordered](left, right []T, key func(T) K) []T {
	out, i, j := make([]T, 0, len(left)+len(right)), 0, 0
	for i < len(left) && j < len(right) {
		if key(right[j]) < key(left[i]) {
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

Look at the condition. It asks whether the **right** one is *smaller*. In all other cases, including equal, the left one is taken. That is Step 5.

`key` says **what to sort by**. It is a small function that gets an item and returns the thing to compare, for example the town of a person. For plain numbers, that is the number itself. The sort functions in the libraries take a key in the same way.

At the end, one of the two lists is used up. What is left of the other one is sorted, and is simply added.

### Build 2: Sort

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def merge_sort(values: list, key: Callable = itself) -> list:
    """The same values, sorted by their keys."""
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    left = merge_sort(values[:middle], key)
    right = merge_sort(values[middle:], key)
    return merge(left, right, key)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The same values, sorted by their keys.
fn merge_sort<T: Copy, K: Ord>(values: &[T], key: fn(&T) -> K) -> Vec<T> {
    if values.len() <= 1 {
        return values.to_vec();
    }
    let middle = values.len() / 2;
    let left = merge_sort(&values[..middle], key);
    let right = merge_sort(&values[middle..], key);
    merge(&left, &right, key)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// mergeSort gives the same values, sorted by their keys.
func mergeSort[T any, K cmp.Ordered](values []T, key func(T) K) []T {
	if len(values) <= 1 {
		return values
	}
	middle := len(values) / 2
	left := mergeSort(values[:middle], key)
	right := mergeSort(values[middle:], key)
	return merge(left, right, key)
}
```

</div>
</div>

It is written just as it was described: sort the left half, sort the right half, and merge. The first two lines are the stop. In the two lines that call `merge_sort`, do not try to follow what happens inside. Read them as "now `left` is sorted" and "now `right` is sorted", and look only at whether the last line is right.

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
        merged = []
        for i in range(0, len(runs) - 1, 2):  # the first two, the next two, and so on
            merged.append(merge(runs[i], runs[i + 1]))
        if len(runs) % 2 == 1:
            merged.append(runs[-1])  # one is left without a partner
        runs = merged
    return runs[0], rounds
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Merge pieces that are sorted already. Also says how many rounds it took.
fn natural_sort(values: &[u64]) -> (Vec<u64>, usize) {
    // Cut where a value is smaller than the one before it.
    let runs = values.chunk_by(|before, value| before <= value);
    let (mut runs, mut rounds): (Vec<Vec<u64>>, _) = (runs.map(<[u64]>::to_vec).collect(), 0);
    while runs.len() > 1 {
        rounds += 1;
        let next = runs.chunks(2).map(|pair| match pair {
            [a, b] => merge(a, b, |&v| v),
            alone => alone[0].clone(), // one is left without a partner
        });
        runs = next.collect();
    }
    (runs.pop().unwrap_or_default(), rounds)
}

fn show(list: &[u64]) -> String {
    let words: Vec<_> = list.iter().map(u64::to_string).collect();
    words.join(" ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// runsOf cuts where a value is smaller than the one before it.
func runsOf(values []int) (runs [][]int) {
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
func naturalSort(values []int) (sorted []int, rounds int) {
	runs := runsOf(values)
	for len(runs) > 1 {
		rounds++
		var merged [][]int
		for i := 0; i+1 < len(runs); i += 2 { // the first two, the next two, and so on
			merged = append(merged, merge(runs[i], runs[i+1], itself))
		}
		if len(runs)%2 == 1 {
			merged = append(merged, runs[len(runs)-1]) // one is left without a partner
		}
		runs = merged
	}
	return slices.Concat(runs...), rounds
}

func itself(v int) int { return v }

func show(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
```

</div>
</div>

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
print(*merge([3, 27, 38, 43], [9, 10, 27, 82]))
print(*merge_sort([38, 27, 43, 3, 9, 82, 10, 27]))

people = [("ana", "Rome"), ("ben", "Oslo"), ("cy", "Rome"), ("dee", "Oslo")]  # sorted by name
by_town = merge_sort(people, key=lambda person: person[1])
print("by town:", ", ".join(f"{name} ({town})" for name, town in by_town))

x, values = 1, []
for _ in range(50_000):
    x = x * 48271 % 2147483647  # looks random, and is the same every time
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
let itself = |&v: &u64| v;
println!(
    "{}",
    show(&merge(&[3, 27, 38, 43], &[9, 10, 27, 82], itself))
);
println!(
    "{}",
    show(&merge_sort(&[38, 27, 43, 3, 9, 82, 10, 27], itself))
);

// sorted by name
let people = [
    ("ana", "Rome"),
    ("ben", "Oslo"),
    ("cy", "Rome"),
    ("dee", "Oslo"),
];
let by_town = merge_sort(&people, |person| person.1);
let words: Vec<_> = by_town
    .iter()
    .map(|(name, town)| format!("{name} ({town})"))
    .collect();
println!("by town: {}", words.join(", "));

let (mut x, mut values) = (1u64, Vec::new());
for _ in 0..50_000 {
    x = x * 48271 % 2147483647; // looks random, and is the same every time
    values.push(x % 1000);
}
let (sorted, rounds) = natural_sort(&values);
assert_eq!(merge_sort(&values, itself), sorted);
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
fmt.Println(show(merge([]int{3, 27, 38, 43}, []int{9, 10, 27, 82}, itself)))
fmt.Println(show(mergeSort([]int{38, 27, 43, 3, 9, 82, 10, 27}, itself)))

type person struct{ name, town string }
people := []person{{"ana", "Rome"}, {"ben", "Oslo"}, {"cy", "Rome"}, {"dee", "Oslo"}} // sorted by name
var words []string
for _, p := range mergeSort(people, func(p person) string { return p.town }) {
	words = append(words, fmt.Sprintf("%s (%s)", p.name, p.town))
}
fmt.Println("by town:", strings.Join(words, ", "))

x := 1
var values []int
for range 50_000 {
	x = x * 48271 % 2147483647 // looks random, and is the same every time
	values = append(values, x%1000)
}
sorted, rounds := naturalSort(values)
if !slices.Equal(mergeSort(values, itself), sorted) || !slices.IsSorted(sorted) {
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
{% endraw %}

```text
3 9 10 27 27 38 43 82
3 9 10 27 27 38 43 82
by town: ben (Oslo), dee (Oslo), ana (Rome), cy (Rome)
50000 random values: 15 rounds
sorted already: 0 rounds
sorted, and three new ones: 2 rounds
```

The four people were sorted by name before. After sorting by town, Ben is still in front of Dee, and Ana in front of Cy. That is what "stable" means.

Random values consist of about 25,000 sorted pieces, with two values each on average, and it takes 15 rounds to get down to one. A sorted list needs none. And with three new entries at the end, two rounds are enough. Sorting again after a small change is nearly free.

**Break it on purpose.**

**Break 1: take the right one if both are equal.** In `merge`, write `<=` in place of `<`.

```text
by town: dee (Oslo), ben (Oslo), cy (Rome), ana (Rome)
```

Every other line of the output is the same as before. The numbers do not show the mistake, since one 27 looks like the other. But the people do: within each town, the order of the names is lost.

**Break 2: forget what is left over.** In `merge`, return only `out`.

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

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from typing import Any, Callable


def itself(item: Any) -> Any:
    return item


def merge(left: list, right: list, key: Callable = itself) -> list:
    """Two sorted lists become one."""
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(right[j]) < key(left[i]):
            out.append(right[j])
            j += 1
        else:  # smaller, or equal: the left one goes first
            out.append(left[i])
            i += 1
    return out + left[i:] + right[j:]


def merge_sort(values: list, key: Callable = itself) -> list:
    """The same values, sorted by their keys."""
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    left = merge_sort(values[:middle], key)
    right = merge_sort(values[middle:], key)
    return merge(left, right, key)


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
        merged = []
        for i in range(0, len(runs) - 1, 2):  # the first two, the next two, and so on
            merged.append(merge(runs[i], runs[i + 1]))
        if len(runs) % 2 == 1:
            merged.append(runs[-1])  # one is left without a partner
        runs = merged
    return runs[0], rounds


if __name__ == "__main__":
    print(*merge([3, 27, 38, 43], [9, 10, 27, 82]))
    print(*merge_sort([38, 27, 43, 3, 9, 82, 10, 27]))

    people = [("ana", "Rome"), ("ben", "Oslo"), ("cy", "Rome"), ("dee", "Oslo")]  # sorted by name
    by_town = merge_sort(people, key=lambda person: person[1])
    print("by town:", ", ".join(f"{name} ({town})" for name, town in by_town))

    x, values = 1, []
    for _ in range(50_000):
        x = x * 48271 % 2147483647  # looks random, and is the same every time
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
fn merge<T: Copy, K: Ord>(left: &[T], right: &[T], key: fn(&T) -> K) -> Vec<T> {
    let (mut out, mut i, mut j) = (Vec::with_capacity(left.len() + right.len()), 0, 0);
    while i < left.len() && j < right.len() {
        if key(&right[j]) < key(&left[i]) {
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

/// The same values, sorted by their keys.
fn merge_sort<T: Copy, K: Ord>(values: &[T], key: fn(&T) -> K) -> Vec<T> {
    if values.len() <= 1 {
        return values.to_vec();
    }
    let middle = values.len() / 2;
    let left = merge_sort(&values[..middle], key);
    let right = merge_sort(&values[middle..], key);
    merge(&left, &right, key)
}

/// Merge pieces that are sorted already. Also says how many rounds it took.
fn natural_sort(values: &[u64]) -> (Vec<u64>, usize) {
    // Cut where a value is smaller than the one before it.
    let runs = values.chunk_by(|before, value| before <= value);
    let (mut runs, mut rounds): (Vec<Vec<u64>>, _) = (runs.map(<[u64]>::to_vec).collect(), 0);
    while runs.len() > 1 {
        rounds += 1;
        let next = runs.chunks(2).map(|pair| match pair {
            [a, b] => merge(a, b, |&v| v),
            alone => alone[0].clone(), // one is left without a partner
        });
        runs = next.collect();
    }
    (runs.pop().unwrap_or_default(), rounds)
}

fn show(list: &[u64]) -> String {
    let words: Vec<_> = list.iter().map(u64::to_string).collect();
    words.join(" ")
}

fn main() {
    let itself = |&v: &u64| v;
    println!(
        "{}",
        show(&merge(&[3, 27, 38, 43], &[9, 10, 27, 82], itself))
    );
    println!(
        "{}",
        show(&merge_sort(&[38, 27, 43, 3, 9, 82, 10, 27], itself))
    );

    // sorted by name
    let people = [
        ("ana", "Rome"),
        ("ben", "Oslo"),
        ("cy", "Rome"),
        ("dee", "Oslo"),
    ];
    let by_town = merge_sort(&people, |person| person.1);
    let words: Vec<_> = by_town
        .iter()
        .map(|(name, town)| format!("{name} ({town})"))
        .collect();
    println!("by town: {}", words.join(", "));

    let (mut x, mut values) = (1u64, Vec::new());
    for _ in 0..50_000 {
        x = x * 48271 % 2147483647; // looks random, and is the same every time
        values.push(x % 1000);
    }
    let (sorted, rounds) = natural_sort(&values);
    assert_eq!(merge_sort(&values, itself), sorted);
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
func merge[T any, K cmp.Ordered](left, right []T, key func(T) K) []T {
	out, i, j := make([]T, 0, len(left)+len(right)), 0, 0
	for i < len(left) && j < len(right) {
		if key(right[j]) < key(left[i]) {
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

// mergeSort gives the same values, sorted by their keys.
func mergeSort[T any, K cmp.Ordered](values []T, key func(T) K) []T {
	if len(values) <= 1 {
		return values
	}
	middle := len(values) / 2
	left := mergeSort(values[:middle], key)
	right := mergeSort(values[middle:], key)
	return merge(left, right, key)
}

// runsOf cuts where a value is smaller than the one before it.
func runsOf(values []int) (runs [][]int) {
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
func naturalSort(values []int) (sorted []int, rounds int) {
	runs := runsOf(values)
	for len(runs) > 1 {
		rounds++
		var merged [][]int
		for i := 0; i+1 < len(runs); i += 2 { // the first two, the next two, and so on
			merged = append(merged, merge(runs[i], runs[i+1], itself))
		}
		if len(runs)%2 == 1 {
			merged = append(merged, runs[len(runs)-1]) // one is left without a partner
		}
		runs = merged
	}
	return slices.Concat(runs...), rounds
}

func itself(v int) int { return v }

func show(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }

func main() {
	fmt.Println(show(merge([]int{3, 27, 38, 43}, []int{9, 10, 27, 82}, itself)))
	fmt.Println(show(mergeSort([]int{38, 27, 43, 3, 9, 82, 10, 27}, itself)))

	type person struct{ name, town string }
	people := []person{{"ana", "Rome"}, {"ben", "Oslo"}, {"cy", "Rome"}, {"dee", "Oslo"}} // sorted by name
	var words []string
	for _, p := range mergeSort(people, func(p person) string { return p.town }) {
		words = append(words, fmt.Sprintf("%s (%s)", p.name, p.town))
	}
	fmt.Println("by town:", strings.Join(words, ", "))

	x := 1
	var values []int
	for range 50_000 {
		x = x * 48271 % 2147483647 // looks random, and is the same every time
		values = append(values, x%1000)
	}
	sorted, rounds := naturalSort(values)
	if !slices.Equal(mergeSort(values, itself), sorted) || !slices.IsSorted(sorted) {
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
{% endraw %}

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

Merge sort finds it in passing. When a value is taken from the **right** pile, it belongs in front of everything that is still in the left one. But it was behind all of that. So each of these is one wrong pair, and we can count them **all at once**. (Two equal values are not a wrong pair. So with equal fronts, the left one goes first, as always.)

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
        while i < len(left) and left[i] <= value:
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
        while i < left.len() && left[i] <= value {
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
		for i < len(left) && left[i] <= value {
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
fn sorted_pieces(lines: impl Iterator<Item = String>, folder: &Path) -> Result<Vec<PathBuf>> {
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

## How to recognise it

| You read | What it means |
| --- | --- |
| "by country, and within a country by name" | Equal ones must keep their order. |
| "two sorted lists", "a sorted file for each day" | Do not sort again. Merge. |
| "how many pairs are in the wrong order?" | Merging counts them in passing. |
| "40 GB of data, and 8 GB of memory" | Sort pieces, and merge the pieces. |

**Change one sentence.** "Sort these million entries." Call `sort`. "A million entries are sorted already, and every hour a thousand new ones come." Sorting everything again would forget what you know. Sort the thousand, and merge.

**The question that decides.** Is a part of it sorted already? Then merging is one pass.

**You have met this before.** On [Singly Linked List](/data-structures/lists/linked-list/singly/), you have merged two lists with arrows. And with more than two sources, a [heap](/data-structures/trees/heaps/) finds the smallest first one.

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

The expected results are in brackets.

1. **Two rules at once.** Sort people by city, and inside each city by age, the oldest first. Call `merge_sort` twice, each time with a simple key. (Ana from Rome is 31, Ben from Oslo 25, Cy from Rome 44, Dee from Oslo 52. The order is Dee, Ben, Cy, Ana.)
2. **Sort a linked list.** (`4 2 5 2 1` becomes `1 2 2 4 5`, and no new node is made)
3. **What is in both?** Two sorted lists. Give the values that occur in both. (`1 2 2 4 7` and `2 2 2 4 9` have `2 2 4` in common)
4. **Merge many.** `k` sorted lists with `n` values together, in `O(n log k)`. (`1 4 7`, `2 5`, nothing at all, and `3 6 8 9` give the numbers from 1 to 9)
5. **How many smaller ones come after?** For each value of a list, count the smaller ones to the right of it. (`5 2 6 1` gives `2 1 1 0`, and `3 3 1` gives `1 1 0`)
6. **Without calling itself.** Write merge sort with loops only: first pairs, then fours, then eights. (Test it with lists of every length from 0 to 50.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The second sort does not disturb people with the same city: they stay in the order that they had. So which of the two rules must come first?</p>
<p><strong>2.</strong> Find the middle with a slow and a fast pointer. Merging only changes arrows, and needs no extra memory at all.</p>
<p><strong>3.</strong> Compare both fronts. Equal: take it, and both go on. Otherwise only the smaller one goes on.</p>
<p><strong>4.</strong> A heap with the fronts, or merge them in pairs, as in <code>natural_sort</code>.</p>
<p><strong>5.</strong> Sort the <em>places</em> 0, 1, 2 and so on by their values, so that you still know whose count to raise. Then look at the moment when a place from the <em>left</em> pile is taken. All those from the right pile that were taken before it are smaller, and stood behind it. So add their number to its count.</p>
<p><strong>6.</strong> A width that doubles: 1, 2, 4, and so on.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from heapq import heapify, heappop, heapreplace


# 1. the finer rule first
def by_city_and_age(people: list[tuple]) -> list[tuple]:
    # the oldest first
    people = merge_sort(people, key=lambda person: -person[2])
    return merge_sort(people, key=lambda person: person[1])  # and this keeps it


class Node:
    def __init__(self, value: int, next: "Node | None" = None) -> None:
        self.value, self.next = value, next


def sort_nodes(head: Node | None) -> Node | None:  # 2. only the arrows change
    if head is None or head.next is None:
        return head
    slow, fast = head, head.next
    while fast is not None and fast.next is not None:
        slow, fast = slow.next, fast.next.next
    right, slow.next = slow.next, None  # cut in the middle
    left, right = sort_nodes(head), sort_nodes(right)
    dummy = end = Node(0)
    while left is not None and right is not None:
        if right.value < left.value:
            end.next, right = right, right.next
        else:
            end.next, left = left, left.next
        end = end.next
    end.next = left or right
    return dummy.next


def in_both(a: list[int], b: list[int]) -> list[int]:  # 3.
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            out.append(a[i])
            i, j = i + 1, j + 1
        elif a[i] < b[j]:
            i += 1  # nobody in b can be equal to it any more
        else:
            j += 1
    return out


# 4. a heap with the fronts
def merge_many(lists: list[list[int]]) -> list[int]:
    fronts = [(values[0], n, 0) for n, values in enumerate(lists) if values]
    heapify(fronts)
    out = []
    while fronts:
        value, n, i = fronts[0]
        out.append(value)
        if i + 1 < len(lists[n]):
            heapreplace(fronts, (lists[n][i + 1], n, i + 1))
        else:
            heappop(fronts)
    return out


def smaller_after(values: list[int]) -> list[int]:  # 5. sort the places
    counts = [0] * len(values)

    def sort(places: list[int]) -> list[int]:
        if len(places) <= 1:
            return places
        half = len(places) // 2
        left, right = sort(places[:half]), sort(places[half:])
        out, j = [], 0
        for place in left:
            while j < len(right) and values[right[j]] < values[place]:
                out.append(right[j])
                j += 1
            counts[place] += j  # so many overtook it
            out.append(place)
        return out + right[j:]

    sort(list(range(len(values))))
    return counts


def sort_with_loops(values: list[int]) -> list[int]:  # 6. 1, 2, 4, 8 ...
    values, width = list(values), 1
    while width < len(values):
        for start in range(0, len(values), 2 * width):
            middle, end = start + width, start + 2 * width
            values[start:end] = merge(values[start:middle], values[middle:end])
        width *= 2
    return values


if __name__ == "__main__":
    people = [("Ana", "Rome", 31), ("Ben", "Oslo", 25)]
    people += [("Cy", "Rome", 44), ("Dee", "Oslo", 52)]
    print([name for name, _, _ in by_city_and_age(people)])
    head = None
    for value in (1, 2, 5, 2, 4):
        head = Node(value, head)
    node = sort_nodes(head)
    while node is not None:
        print(node.value, end=" ")
        node = node.next
    print()
    print(in_both([1, 2, 2, 4, 7], [2, 2, 2, 4, 9]))
    print(merge_many([[1, 4, 7], [2, 5], [], [3, 6, 8, 9]]))
    print(smaller_after([5, 2, 6, 1]), smaller_after([3, 3, 1]))
    x, tests = 1, []
    for length in range(51):
        test = []
        for _ in range(length):
            x = x * 48271 % 2147483647
            test.append(x % 20)
        tests.append(test)
    print(all(sort_with_loops(test) == sorted(test) for test in tests))
```

In exercise 6, a slice that reaches past the end is simply shorter in Python. In other languages, you need `min(start + 2 * width, n)`.

</details>
