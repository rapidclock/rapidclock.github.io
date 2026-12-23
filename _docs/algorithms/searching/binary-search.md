---
title: Binary Search
description: Halve what is left, again and again, and a billion possibilities are down to one after thirty looks. Learn it as the search for a border, and you will never get the last step wrong, and you will find it in places where nothing is sorted at all.
level: Beginner
time: 40 min
prereqs:
  - /data-structures/foundations/cost/
next:
  - /algorithms/searching/sorting-as-a-tool/
  - /algorithms/searching/merge-sort/
  - /data-structures/trees/binary-search-tree/
---

## The problem

You guess a number between 1 and 1,000, and are told each time whether it is higher or lower. Nobody starts with 1, 2, 3. You say 500. Whatever the answer is, half of the numbers are out. After ten guesses, only one is left.

A computer can do the same with anything that is **sorted**. For a million values, 20 looks are enough. For a billion, 30. Going through them one by one would take a billion.

The idea takes a minute to understand. And yet it is famous for being written wrongly. Is it `<` or `<=`? `middle` or `middle + 1`? What if the value is there three times, or not at all? In 1988, only 5 of 20 textbooks that were examined had it right. A version in the Java library had a mistake for nine years.

There is a way to look at it in which these questions answer themselves. It is worth learning only that one.

## Building the idea

### Step 1: Do not look for the value. Look for the border

We look for 23 in this list:

```text
    2  5  8  12  16  23  23  23  38  41  56  60  72  85  91
```

Ask a yes/no question about each value: **is it at least 23?**

```text
    2  5  8  12  16  23  23  23  38  41  56  60  72  85  91
    n  n  n   n   n   y   y   y   y   y   y   y   y   y   y
                    ▲
                  border
```

First come only "no", and then only "yes". It never changes back, since the list is sorted. So there is exactly one **border**. The place of the first "yes" is what we look for: place 5.

That is all that binary search ever does: **find the place where "no" turns into "yes".**

### Step 2: One look rules out half

Look in the middle and ask the question there.

- **Yes?** Then everything to the right is a "yes" as well. The border is here or further left.
- **No?** Then everything to the left is a "no" as well. The border is further right.

### Step 3: Keep two numbers, and know what they mean

- Everything **left of `low`** is a "no".
- Everything **from `high` on** is a "yes".
- In between, nobody knows yet.

At the beginning, nothing is known. So `low` is 0 and `high` is 15. Yes, 15, although the last place is 14: perhaps there is no "yes" at all, and then the border is behind the last value.

Now the steps follow, without having to think about them:

- "Yes" at `middle`: from `middle` on, everything is a "yes". So `high = middle`.
- "No" at `middle`: `middle` itself is a "no", too. So `low = middle + 1`.
- Finished when nothing is unknown any more: `low == high`. That is the border.

Whenever you are not sure about a `+ 1`, go back to these two sentences.

### Step 4: Will it end?

`middle` is rounded down, so it is always smaller than `high`. In the first case, `high` gets smaller. In the second, `low` gets larger. The unknown part shrinks each time, by at least one, and usually by half.

### Step 5: Everything else is made of it

- **Is 23 there?** Find the border for "at least 23", and look whether there is a 23 at that place.
- **How often is it there?** Find the border for "at least 23" and the one for "more than 23". The difference is the number.
- **How many are between 23 and 60?** The border for "more than 60", minus the border for "at least 23".
- **The largest one below 23?** One place to the left of the border.

### Step 6: Nothing has to be sorted

Look at Step 1 once more. We did not need the list. We needed **a question whose answer changes from "no" to "yes" once, and never back**. Such questions are everywhere:

- "Is version *n* of the program broken?" Once broken, it stays broken. Twenty tests are enough for a million versions.
- "Is a truck for *n* kilograms large enough?" If one is large enough, every larger one is, too.
- "Is *n* times *n* at least 2,000?" That finds square roots.

This is called **binary search on the answer**. You do not search in data. You search among the possible solutions.

### Step 7: The largest that still works

All of these asked for the *smallest* one that works. What about the largest?

Three ropes are 8, 6 and 9 metres long. You need 5 pieces of the same length. How long can they be? Checking is easy again. With 4 metres you get 2 + 1 + 2 = 5 pieces. With 5 metres, only 1 + 1 + 1 = 3. But now "does it work?" goes the wrong way: first yes, then no.

So ask the opposite question. **"Is it too long?"** goes from no to yes, like all the others:

```text
length            1  2  3  4  5  6  7  8  9
too long?         n  n  n  n  y  y  y  y  y
                             ▲
                           border
```

The border is the first length that no longer works. **The answer is one place to the left of it: 4.** You do not need a second kind of loop for this. People who try to turn the loop round nearly always end up with one that never stops.

## What people get wrong

- **"Stop as soon as the value is found."** Then you find *one* of the three 23s, and not the first. And it saves next to nothing: half of all values take the full number of steps anyway.
- **"`high` is the last place."** Then you need `<=`, and `middle - 1`, and a special case for "nowhere". It can be done, but there are three more places to make a mistake.
- **"`middle = (low + high) / 2`."** In a language with numbers of limited size, the sum can become too large, and turn negative. That was the mistake in the Java library. `low + (high - low) / 2` is safe.
- **"The list is probably sorted."** If it is not, the answer is wrong, without any warning.
- **"It is quicker than going through."** Not for ten values. And if you have to sort first for a single search, it is much slower.

## Try it yourself

{% include viz.html type="binary-search" %}

1. Before each look, say which half will be ruled out.
2. Set **x** to 24, which is not there. What does the result mean?
3. Set **x** to 100. The border is behind the last value.
4. Go back to 23, and choose **The first value that is above x**. What is the difference between the two borders?

## Operations and their cost

| | Time |
| --- | --- |
| Find a border among `n` places | `O(log n)`: 10 looks for a thousand, 20 for a million, 30 for a billion |
| Is `x` there? How often? | One border, or two |
| Insert into a sorted array | `O(log n)` to find the place, but `O(n)` to make room |
| Sort first | `O(n log n)`. That pays off from about `log n` searches on |
| Search on the answer | `O(log(range))` times the cost of one check |

The memory needed is two numbers.

## Build it by hand

### Build 1: The border

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from typing import Callable


def first(n: int, fits: Callable[[int], bool]) -> int:
    """The first place from 0 to n - 1 that fits, or n if none does.

    Once a place fits, all places after it have to fit as well.
    """
    low, high = 0, n
    while low < high:
        middle = (low + high) // 2
        if fits(middle):
            high = middle
        else:
            low = middle + 1
    return low
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The first place from 0 to n - 1 that fits, or n if none does.
/// Once a place fits, all places after it have to fit as well.
fn first(n: usize, mut fits: impl FnMut(usize) -> bool) -> usize {
    let (mut low, mut high) = (0, n);
    while low < high {
        let middle = low + (high - low) / 2; // low + high could be too large
        if fits(middle) {
            high = middle;
        } else {
            low = middle + 1;
        }
    }
    low
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// first gives the first place from 0 to n - 1 that fits, or n if none does.
// Once a place fits, all places after it have to fit as well.
func first(n int, fits func(int) bool) int {
	low, high := 0, n
	for low < high {
		middle := low + (high-low)/2 // low + high could be too large
		if fits(middle) {
			high = middle
		} else {
			low = middle + 1
		}
	}
	return low
}
```

</div>
</div>

These ten lines are the whole algorithm. `fits` is the question. It is itself a function: it gets a place, and answers yes or no. (`Callable[[int], bool]` says just that.) `first` does not know anything about lists, and that is what makes it so useful.

### Build 2: Is it there?

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def find(values: list[int], x: int) -> int | None:
    place = first(len(values), lambda i: values[i] >= x)
    return place if place < len(values) and values[place] == x else None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn find(values: &[i32], x: i32) -> Option<usize> {
    let place = first(values.len(), |i| values[i] >= x);
    (values.get(place) == Some(&x)).then_some(place)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func find(values []int, x int) (int, bool) {
	place := first(len(values), func(i int) bool { return values[i] >= x })
	return place, place < len(values) && values[place] == x
}
```

</div>
</div>

`lambda i: values[i] >= x` is a small function without a name. It gets a place `i`, and answers whether the value there is at least `x`. Rust writes it as `|i| values[i] >= x`, and Go as `func(i int) bool { … }`.

Do not forget the first part of the check. If everything is too small, `place` is behind the end.

### Build 3: How many are between?

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def count_between(values: list[int], a: int, b: int) -> int:
    """How many values are at least a and at most b?"""
    start = first(len(values), lambda i: values[i] >= a)
    end = first(len(values), lambda i: values[i] > b)
    return end - start
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// How many values are at least a and at most b?
fn count_between(values: &[i32], a: i32, b: i32) -> usize {
    let start = first(values.len(), |i| values[i] >= a);
    let end = first(values.len(), |i| values[i] > b);
    end - start
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// countBetween: how many values are at least a and at most b?
func countBetween(values []int, a, b int) int {
	start := first(len(values), func(i int) bool { return values[i] >= a })
	end := first(len(values), func(i int) bool { return values[i] > b })
	return end - start
}
```

</div>
</div>

No `+ 1` and no `- 1`. "At least a" is the first place that belongs to it, and "more than b" is the first one that no longer does.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
values = [2, 5, 8, 12, 16, 23, 23, 23, 38, 41, 56, 60, 72, 85, 91]
print("23 is at", find(values, 23))
print("24 is not there" if find(values, 24) is None else "?")
print("from 23 to 60:", count_between(values, 23, 60), "values")
print("equal to 23:", count_between(values, 23, 23))

for n in range(40):  # every size and every border there is
    for border in range(n + 1):
        assert first(n, lambda i: i >= border) == border
print("every border found, for every size up to 39")

looks = 0

def fits(i: int) -> bool:
    global looks
    looks += 1
    return i >= 700_000_000

print("a billion places:", first(1_000_000_000, fits), "found with", looks, "looks")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let values = [2, 5, 8, 12, 16, 23, 23, 23, 38, 41, 56, 60, 72, 85, 91];
println!("23 is at {}", find(&values, 23).unwrap());
println!(
    "24 is {}",
    if find(&values, 24).is_none() {
        "not there"
    } else {
        "?"
    }
);
println!("from 23 to 60: {} values", count_between(&values, 23, 60));
println!("equal to 23: {}", count_between(&values, 23, 23));

for n in 0..40 {
    for border in 0..=n {
        assert_eq!(first(n, |i| i >= border), border); // every size, every border
    }
}
println!("every border found, for every size up to 39");

let mut looks = 0;
let place = first(1_000_000_000, |i| {
    looks += 1;
    i >= 700_000_000
});
println!("a billion places: {place} found with {looks} looks");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
values := []int{2, 5, 8, 12, 16, 23, 23, 23, 38, 41, 56, 60, 72, 85, 91}
if place, ok := find(values, 23); ok {
	fmt.Println("23 is at", place)
}
if _, ok := find(values, 24); !ok {
	fmt.Println("24 is not there")
}
fmt.Println("from 23 to 60:", countBetween(values, 23, 60), "values")
fmt.Println("equal to 23:", countBetween(values, 23, 23))

for n := range 40 { // every size and every border there is
	for border := range n + 1 {
		if first(n, func(i int) bool { return i >= border }) != border {
			panic("wrong border")
		}
	}
}
fmt.Println("every border found, for every size up to 39")

looks := 0
place := first(1_000_000_000, func(i int) bool {
	looks++
	return i >= 700_000_000
})
fmt.Println("a billion places:", place, "found with", looks, "looks")
```

</div>
</div>

```text
23 is at 5
24 is not there
from 23 to 60: 7 values
equal to 23: 3
every border found, for every size up to 39
a billion places: 700000000 found with 30 looks
```

The middle part is a kind of test that you should remember. It tries **every** size up to 39, with **every** possible border: 820 cases. Mistakes in binary search show up with very small lists or at the very end, and this way none of them can hide.

**Break it on purpose.**

**Break 1: throw away one too few.** Set `low` to `middle`, without the `+ 1`. With `low = 5` and `high = 6`, the middle is 5. If the answer is "no", `low` stays 5, and the program **runs forever**. We cannot show you the output, because there is none. An endless loop in a binary search is nearly always this.

**Break 2: throw away one too many.** On "yes", set `high` to `middle - 1`.

```text
AssertionError
```

`middle` could have been the border itself, and we have just thrown it away.

**Break 3: do not count "nowhere".** Begin with `high` at the last place.

```text
AssertionError
```

The first four lines still come out right. Only the test with every border finds it: with a list in which nothing fits, the result is one too small. In real life, this is the user who is larger than all others.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from typing import Callable


def first(n: int, fits: Callable[[int], bool]) -> int:
    """The first place from 0 to n - 1 that fits, or n if none does.

    Once a place fits, all places after it have to fit as well.
    """
    low, high = 0, n
    while low < high:
        middle = (low + high) // 2
        if fits(middle):
            high = middle
        else:
            low = middle + 1
    return low


def find(values: list[int], x: int) -> int | None:
    place = first(len(values), lambda i: values[i] >= x)
    return place if place < len(values) and values[place] == x else None


def count_between(values: list[int], a: int, b: int) -> int:
    """How many values are at least a and at most b?"""
    start = first(len(values), lambda i: values[i] >= a)
    end = first(len(values), lambda i: values[i] > b)
    return end - start


if __name__ == "__main__":
    values = [2, 5, 8, 12, 16, 23, 23, 23, 38, 41, 56, 60, 72, 85, 91]
    print("23 is at", find(values, 23))
    print("24 is not there" if find(values, 24) is None else "?")
    print("from 23 to 60:", count_between(values, 23, 60), "values")
    print("equal to 23:", count_between(values, 23, 23))

    for n in range(40):  # every size and every border there is
        for border in range(n + 1):
            assert first(n, lambda i: i >= border) == border
    print("every border found, for every size up to 39")

    looks = 0

    def fits(i: int) -> bool:
        global looks
        looks += 1
        return i >= 700_000_000

    print("a billion places:", first(1_000_000_000, fits), "found with", looks, "looks")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The first place from 0 to n - 1 that fits, or n if none does.
/// Once a place fits, all places after it have to fit as well.
fn first(n: usize, mut fits: impl FnMut(usize) -> bool) -> usize {
    let (mut low, mut high) = (0, n);
    while low < high {
        let middle = low + (high - low) / 2; // low + high could be too large
        if fits(middle) {
            high = middle;
        } else {
            low = middle + 1;
        }
    }
    low
}

fn find(values: &[i32], x: i32) -> Option<usize> {
    let place = first(values.len(), |i| values[i] >= x);
    (values.get(place) == Some(&x)).then_some(place)
}

/// How many values are at least a and at most b?
fn count_between(values: &[i32], a: i32, b: i32) -> usize {
    let start = first(values.len(), |i| values[i] >= a);
    let end = first(values.len(), |i| values[i] > b);
    end - start
}

fn main() {
    let values = [2, 5, 8, 12, 16, 23, 23, 23, 38, 41, 56, 60, 72, 85, 91];
    println!("23 is at {}", find(&values, 23).unwrap());
    println!(
        "24 is {}",
        if find(&values, 24).is_none() {
            "not there"
        } else {
            "?"
        }
    );
    println!("from 23 to 60: {} values", count_between(&values, 23, 60));
    println!("equal to 23: {}", count_between(&values, 23, 23));

    for n in 0..40 {
        for border in 0..=n {
            assert_eq!(first(n, |i| i >= border), border); // every size, every border
        }
    }
    println!("every border found, for every size up to 39");

    let mut looks = 0;
    let place = first(1_000_000_000, |i| {
        looks += 1;
        i >= 700_000_000
    });
    println!("a billion places: {place} found with {looks} looks");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// first gives the first place from 0 to n - 1 that fits, or n if none does.
// Once a place fits, all places after it have to fit as well.
func first(n int, fits func(int) bool) int {
	low, high := 0, n
	for low < high {
		middle := low + (high-low)/2 // low + high could be too large
		if fits(middle) {
			high = middle
		} else {
			low = middle + 1
		}
	}
	return low
}

func find(values []int, x int) (int, bool) {
	place := first(len(values), func(i int) bool { return values[i] >= x })
	return place, place < len(values) && values[place] == x
}

// countBetween: how many values are at least a and at most b?
func countBetween(values []int, a, b int) int {
	start := first(len(values), func(i int) bool { return values[i] >= a })
	end := first(len(values), func(i int) bool { return values[i] > b })
	return end - start
}

func main() {
	values := []int{2, 5, 8, 12, 16, 23, 23, 23, 38, 41, 56, 60, 72, 85, 91}
	if place, ok := find(values, 23); ok {
		fmt.Println("23 is at", place)
	}
	if _, ok := find(values, 24); !ok {
		fmt.Println("24 is not there")
	}
	fmt.Println("from 23 to 60:", countBetween(values, 23, 60), "values")
	fmt.Println("equal to 23:", countBetween(values, 23, 23))

	for n := range 40 { // every size and every border there is
		for border := range n + 1 {
			if first(n, func(i int) bool { return i >= border }) != border {
				panic("wrong border")
			}
		}
	}
	fmt.Println("every border found, for every size up to 39")

	looks := 0
	place := first(1_000_000_000, func(i int) bool {
		looks++
		return i >= 700_000_000
	})
	fmt.Println("a billion places:", place, "found with", looks, "looks")
}
```

</div>
</div>

## In your standard library

You do not have to write it yourself. But check **which border** you get:

| | At least `x` | Above `x` | With your own question |
| --- | --- | --- | --- |
| Python | `bisect.bisect_left(a, x)` | `bisect.bisect_right(a, x)` | Both with `key=`, since 3.10 |
| Rust | <code>a.partition_point(&#124;v&#124; *v &lt; x)</code> | <code>a.partition_point(&#124;v&#124; *v &lt;= x)</code> | The same function |
| Go | `slices.BinarySearch(a, x)` | | `sort.Search(n, fits)` |

- Go's `sort.Search` is our `first`, exactly. `slices.BinarySearch` also says whether the value is there.
- Rust's `partition_point` asks the question the other way round: it wants to know how long the "no" part is.
- Rust's `a.binary_search(&x)` returns *any* of several equal values, and not always the first.
- For a search on the answer in Python, use a range as the list: `low + bisect_left(range(low, high), True, key=fits)`. For Python, `False` is smaller than `True`. So a row of "no" and then "yes" is a sorted list, and the first `True` in it is the border.

## Put it to work

### How large must the truck be?

*Ten boxes have to be moved, in this order. You want to drive at most three times. What is the smallest truck that will do?*

Try to calculate that directly, and you will not get far. But the opposite question is easy: **if the truck carries 100 kg, how often do we drive?** Load until it is full, drive, and go on. And a larger truck never needs more trips. So "is it enough?" turns from "no" to "yes" once.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
BOXES = [30, 10, 25, 40, 15, 20, 35, 10, 45, 20]  # kilograms, in this order


def trips(truck: int) -> int:
    """How often do we have to drive, if the truck carries this much?"""
    count, load = 1, 0
    for box in BOXES:
        if load + box > truck:
            count, load = count + 1, 0
        load += box
    return count


def smallest_truck(allowed: int) -> int:
    # It must carry the heaviest box. And one that carries everything is enough.
    low, high = max(BOXES), sum(BOXES)
    while low < high:
        middle = (low + high) // 2
        if trips(middle) <= allowed:
            high = middle
        else:
            low = middle + 1
    return low


if __name__ == "__main__":
    for allowed in (1, 3, 4, 10):
        truck = smallest_truck(allowed)
        print(f"at most {allowed} trips: a truck for {truck} kg, {trips(truck)} trips")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const BOXES: [u32; 10] = [30, 10, 25, 40, 15, 20, 35, 10, 45, 20]; // kilograms, in this order

/// How often do we have to drive, if the truck carries this much?
fn trips(truck: u32) -> u32 {
    let (mut count, mut load) = (1, 0);
    for weight in BOXES {
        if load + weight > truck {
            (count, load) = (count + 1, 0);
        }
        load += weight;
    }
    count
}

fn smallest_truck(allowed: u32) -> u32 {
    // It must carry the heaviest box. And one that carries everything is enough.
    let (mut low, mut high) = (*BOXES.iter().max().unwrap(), BOXES.iter().sum());
    while low < high {
        let middle = (low + high) / 2;
        if trips(middle) <= allowed {
            high = middle;
        } else {
            low = middle + 1;
        }
    }
    low
}

fn main() {
    for allowed in [1, 3, 4, 10] {
        let truck = smallest_truck(allowed);
        println!(
            "at most {allowed} trips: a truck for {truck} kg, {} trips",
            trips(truck)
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
	"slices"
)

var boxes = []int{30, 10, 25, 40, 15, 20, 35, 10, 45, 20} // kilograms, in this order

// trips: how often do we have to drive, if the truck carries this much?
func trips(truck int) int {
	count, load := 1, 0
	for _, box := range boxes {
		if load+box > truck {
			count, load = count+1, 0
		}
		load += box
	}
	return count
}

func smallestTruck(allowed int) int {
	// It must carry the heaviest box. And one that carries everything is enough.
	low, high := slices.Max(boxes), 0
	for _, box := range boxes {
		high += box
	}
	for low < high {
		middle := (low + high) / 2
		if trips(middle) <= allowed {
			high = middle
		} else {
			low = middle + 1
		}
	}
	return low
}

func main() {
	for _, allowed := range []int{1, 3, 4, 10} {
		truck := smallestTruck(allowed)
		fmt.Printf("at most %d trips: a truck for %d kg, %d trips\n", allowed, truck, trips(truck))
	}
}
```

</div>
</div>

```text
at most 1 trips: a truck for 250 kg, 1 trips
at most 3 trips: a truck for 105 kg, 3 trips
at most 4 trips: a truck for 65 kg, 4 trips
at most 10 trips: a truck for 45 kg, 7 trips
```

Look at the borders. A truck that is smaller than the heaviest box can never be enough. One that takes everything always is. Everything else is the same loop as before.

Remember the pattern: **"find the smallest … such that …"**, or the largest, as in Step 7. If checking is easy and calculating is hard, search for the answer.

### Find a time in a huge log file

*A log file has 200,000 lines, sorted by time. Show what happened from 1 o'clock on, without reading the whole file.*

The lines have different lengths, so nobody knows where line 100,000 begins. But we can jump to any **byte** of the file. So search among the bytes: jump to the middle, go on to the beginning of the next line, and read the time that is written there. (The program jumps one byte less far. Otherwise it would skip a line that begins exactly there.)

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import io


def make_log() -> io.BytesIO:
    """200,000 lines, sorted by time. In real life, this is a file on a disk."""
    log, seconds, x = io.BytesIO(), 0, 1
    for number in range(200_000):
        x = x * 48271 % 2147483647  # looks random, and is the same every time
        h, m, s = seconds // 3600, seconds // 60 % 60, seconds % 60
        log.write(f"{h:02}:{m:02}:{s:02} request {number}\n".encode())
        seconds += x % 40 == 0
    return log


def line_after(log: io.BytesIO, place: int) -> tuple[int, bytes]:
    """The first line that begins at this byte or later, and where it begins."""
    log.seek(max(place - 1, 0))
    if place > 0:
        log.readline()  # go on to the beginning of a line
    return log.tell(), log.readline()


def first_line_from(log: io.BytesIO, time: bytes) -> tuple[int, int]:
    """Where does the first line begin that is at this time or later? In bytes."""
    low, high, reads = 0, log.seek(0, io.SEEK_END), 0
    while low < high:
        middle = (low + high) // 2
        _, line = line_after(log, middle)
        reads += 1
        if line == b"" or line[:8] >= time:
            high = middle
        else:
            low = middle + 1
    return line_after(log, low)[0], reads


if __name__ == "__main__":
    log = make_log()
    place, reads = first_line_from(log, b"01:00:00")
    print(f"{log.seek(0, io.SEEK_END)} bytes, found with {reads} reads")
    log.seek(place)
    for _ in range(2):
        print(log.readline().decode(), end="")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::io::{BufRead, BufReader, Cursor, Seek, SeekFrom, Write};

type Log = BufReader<Cursor<Vec<u8>>>;

/// 200,000 lines, sorted by time. In real life, this is a file on a disk.
fn make_log() -> Log {
    let (mut log, mut seconds, mut x) = (Vec::new(), 0, 1u64);
    for number in 0..200_000 {
        x = x * 48271 % 2147483647;
        let (h, m, s) = (seconds / 3600, seconds / 60 % 60, seconds % 60);
        writeln!(log, "{h:02}:{m:02}:{s:02} request {number}").unwrap();
        seconds += u32::from(x % 40 == 0);
    }
    BufReader::new(Cursor::new(log))
}

/// The first line that begins at this byte or later, and where it begins.
fn line_after(log: &mut Log, place: u64) -> std::io::Result<(u64, String)> {
    let mut line = String::new();
    log.seek(SeekFrom::Start(place.saturating_sub(1)))?;
    if place > 0 {
        log.read_line(&mut line)?; // go on to the beginning of a line
        line.clear();
    }
    let start = log.stream_position()?;
    log.read_line(&mut line)?;
    Ok((start, line))
}

/// Where does the first line begin that is at this time or later? In bytes.
fn first_line_from(log: &mut Log, time: &str) -> std::io::Result<(u64, u32)> {
    let (mut low, mut high, mut reads) = (0, log.seek(SeekFrom::End(0))?, 0);
    while low < high {
        let middle = (low + high) / 2;
        let (_, line) = line_after(log, middle)?;
        reads += 1;
        if line.is_empty() || &line[..8] >= time {
            high = middle;
        } else {
            low = middle + 1;
        }
    }
    Ok((line_after(log, low)?.0, reads))
}

fn main() -> std::io::Result<()> {
    let mut log = make_log();
    let (place, reads) = first_line_from(&mut log, "01:00:00")?;
    println!(
        "{} bytes, found with {reads} reads",
        log.seek(SeekFrom::End(0))?
    );
    log.seek(SeekFrom::Start(place))?;
    for line in log.lines().take(2) {
        println!("{}", line?);
    }
    Ok(())
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bufio"
	"bytes"
	"fmt"
	"io"
)

// makeLog: 200,000 lines, sorted by time. In real life, this is a file on a disk.
func makeLog() io.ReadSeeker {
	var log bytes.Buffer
	seconds, x := 0, 1
	for number := range 200_000 {
		x = x * 48271 % 2147483647
		fmt.Fprintf(&log, "%02d:%02d:%02d request %d\n", seconds/3600, seconds/60%60, seconds%60, number)
		if x%40 == 0 {
			seconds++
		}
	}
	return bytes.NewReader(log.Bytes())
}

// lineAfter gives the first line that begins at this byte or later, and where it begins.
func lineAfter(log io.ReadSeeker, place int64) (start int64, line string) {
	start, _ = log.Seek(max(place-1, 0), io.SeekStart)
	reader := bufio.NewReaderSize(log, 256)
	if place > 0 {
		rest, _ := reader.ReadString('\n') // go on to the beginning of a line
		start += int64(len(rest))
	}
	line, _ = reader.ReadString('\n')
	return start, line
}

// firstLineFrom: where does the first line begin that is at this time or later? In bytes.
func firstLineFrom(log io.ReadSeeker, time string) (place int64, reads int) {
	low := int64(0)
	high, _ := log.Seek(0, io.SeekEnd)
	for low < high {
		middle := (low + high) / 2
		_, line := lineAfter(log, middle)
		reads++
		if line == "" || line[:8] >= time {
			high = middle
		} else {
			low = middle + 1
		}
	}
	start, _ := lineAfter(log, low)
	return start, reads
}

func main() {
	log := makeLog()
	place, reads := firstLineFrom(log, "01:00:00")
	size, _ := log.Seek(0, io.SeekEnd)
	fmt.Printf("%d bytes, found with %d reads\n", size, reads)
	log.Seek(place, io.SeekStart)
	lines := bufio.NewScanner(log)
	for range 2 {
		lines.Scan()
		fmt.Println(lines.Text())
	}
}
```

</div>
</div>

```text
4688890 bytes, found with 22 reads
01:00:00 request 143549
01:00:00 request 143550
```

Twenty-two short reads, in a file of nearly five megabytes. If it were a thousand times as large, it would be 32. No index had to be built for it, since **the order is the index**.

## Where it is used

- **`git bisect`** finds the change that broke a program: "is this version broken?".
- **Databases.** Inside each block of a [B-tree](/data-structures/storage/b-tree/), and in the files of an [LSM tree](/data-structures/storage/lsm-tree/).
- **Tables of ranges**: which country does this internet address belong to? Which tax rate applies to this income?
- **Games and graphics**: at which key frame are we at 3.7 seconds?
- **Setting things up**: the highest load at which a server still answers in time.
- **Random choice with weights**: add up the weights, draw a number, and look for its place. ([A raffle](/data-structures/trees/fenwick-tree/#a-raffle-with-unequal-chances) works like that.)

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- The data is sorted, and rarely changes.
- You need ranges, neighbours, or "the next one after", and not only the value itself.
- The smallest or largest value for which something works, if checking is easy.
- Each look is expensive: a test run, a request to a server.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Only "is it there?". A [hash table](/data-structures/hashing/hash-table/) needs one look.
- The data changes all the time. A [balanced tree](/data-structures/trees/red-black-tree/).
- Not sorted, and you search once. Go through it.
- A linked list. There is no way to jump to the middle.
- The answer changes back and forth, as with a version that was broken, repaired, and broken again.

</div>
</div>

## Drawbacks

- **It needs order, and order costs.** Every insert into an array moves half of it, on average.
- **It jumps.** Each of the first looks goes to a completely different place in memory. For large arrays, most of the time is spent waiting. That is why B-trees put many keys side by side.
- **The processor cannot guess** which half comes next. For fewer than about 50 values, going through them is often just as fast.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Only exact lookups | [Hash table](/data-structures/hashing/hash-table/) | One step, no order needed. |
| Order and many changes | [Balanced tree](/data-structures/trees/red-black-tree/), or a [skip list](/data-structures/lists/skip-lists/) | Inserting is quick, too. |
| Evenly spread numbers | Guess the place, as in a phone book | About `log log n` looks. |
| No end is known | Double: look at 1, 2, 4, 8, and then search between the last two | Finds the area first. |
| The highest point of a curve that goes up and then down | Search for the place where it starts to fall | "Is the next one smaller?" is a yes/no question with one border. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "sorted", "in order of time", "with rising numbers" | Half of the work has been done for you. |
| "how small can it be, so that it still works?" | Guess an answer, and check it. Every check rules out half. |
| "since when has it been broken?" | There is one border between good and bad. |
| "every try takes an hour" | Ten tries are enough for a thousand candidates. |

**Change one sentence.** "We carry 20 kg a day. How many days does it take?" You simply work it out. "It has to be done in 5 days. How much must we carry a day?" You cannot work that out directly. But for each guess, you can check it, and if 20 kg is enough, 21 kg is as well.

**The question that decides.** If it works for 10, does it certainly work for 11 as well? Then there is one border, and you can halve.

## Check yourself

<details class="check">
<summary>How many looks are needed for 1,000 values, and how many for 2,000?</summary>
<p>10 and 11. Twice as many values cost one look more.</p>
</details>

<details class="check">
<summary><code>low</code> is 7 and <code>high</code> is 8. What do you know about place 6, place 7 and place 8?</summary>
<p>6 is a "no", 8 is a "yes" (or behind the end), and 7 is the last unknown one. One more look, and you are done.</p>
</details>

<details class="check">
<summary>How do you find the last value that is at most <code>x</code>?</summary>
<p>The border for "above <code>x</code>", and one place to the left. If the border is 0, there is none.</p>
</details>

<details class="check">
<summary>A list is sorted from large to small. What do you have to change?</summary>
<p>Only the question: "is it at most <code>x</code>?" turns from no to yes once.</p>
</details>

<details class="check">
<summary>Why can you not find the smallest divisor of a number with it?</summary>
<p>"Is <code>n</code> divisible by <code>d</code>?" changes back and forth between yes and no. There is no single border.</p>
</details>

## Practice

The expected results are in brackets.

1. **Square root.** Find the largest whole number whose square is at most `n`. (For 30 it is 5, for 36 it is 6, and for 10¹⁸ it is 10⁹)
2. **The first bad version**, with as few tests as possible. (Of 1,000 versions, all from number 653 on are bad. 10 tests are enough.)
3. **A turned list.** `[15, 17, 20, 2, 5, 8, 12]` was sorted, and then cut and swapped. Find the smallest value. (2. And a list that was not turned at all, such as `[1, 2, 3]`, gives 1.)
4. **A mountain.** The values go up, and then down. Where is the top? (In `1 3 8 12 9 4`, at place 3. In `1 2 3`, which only goes up, at place 2)
5. **A table** whose rows are sorted. The first value of each row is larger than the last value of the row before. Is `x` in it? (With the rows `1 3 5`, `7 10 11` and `13 16 20`: 10 is, and 12 is not)
6. **Bananas.** There are piles with 3, 6, 7 and 11 bananas. Each hour, someone eats up to `k` from one pile. What is the smallest `k` with which they are finished in 8 hours? (4. In 4 hours it would take 11.)
7. **The middle of two lists.** Two sorted lists of whole numbers, with an odd number of values together: which value would be in the middle if they were merged? Without merging. (For `1 3 8 9 15` and `7 11 18 19 21 25`, it is 11)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> "Is <code>k · k</code> above <code>n</code>?" One place left of the border.</p>
<p><strong>2.</strong> <code>first(n, is_bad)</code>.</p>
<p><strong>3.</strong> "Is it at most the last value?" No for the front part, yes from the smallest one on.</p>
<p><strong>4.</strong> "Is the next one smaller than this one?" The last place has no next one, so search only among the first <code>n − 1</code>.</p>
<p><strong>5.</strong> Think of it as one long list. Place <code>i</code> is in row <code>i // columns</code>.</p>
<p><strong>6.</strong> Like the truck. Each pile takes <code>ceil(pile / k)</code> hours. No <code>k</code> above the largest pile is ever needed.</p>
<p><strong>7.</strong> Search for the answer, like the truck. Ask of a number <code>v</code>: are at least <code>(n + 1) / 2</code> of all values at most <code>v</code>? That turns from no to yes once, and it does so exactly at the middle value. Counting the values up to <code>v</code> is one border in each list, as in Build 3.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from bisect import bisect_right


def root(n: int) -> int:  # 1. one place left of the border
    return first(n + 1, lambda k: k * k > n) - 1


def first_bad(versions: int, is_bad: Callable[[int], bool]) -> int:  # 2.
    return first(versions, is_bad)


def smallest(turned: list[int]) -> int:  # 3. is it in the second part?
    return turned[first(len(turned), lambda i: turned[i] <= turned[-1])]


def top(values: list[int]) -> int:  # 4. is it downhill from here?
    return first(len(values) - 1, lambda i: values[i] > values[i + 1])


def in_table(rows: list[list[int]], x: int) -> bool:  # 5. one long list
    columns = len(rows[0])

    def value(i: int) -> int:
        return rows[i // columns][i % columns]

    size = len(rows) * columns
    place = first(size, lambda i: value(i) >= x)
    return place < size and value(place) == x


def speed(piles: list[int], hours: int) -> int:  # 6. fast enough?
    def in_time(k: int) -> bool:
        return k > 0 and sum((pile + k - 1) // k for pile in piles) <= hours

    # with the largest pile as k, it always fits
    return first(max(piles), in_time)


def middle(a: list[int], b: list[int]) -> int:  # 7. half of them are at most v
    need = (len(a) + len(b) + 1) // 2
    low = min(a[:1] + b[:1])  # one of the lists may be empty
    span = max(a[-1:] + b[-1:]) - low + 1

    def enough(step: int) -> bool:
        v = low + step
        return bisect_right(a, v) + bisect_right(b, v) >= need

    return low + first(span, enough)


if __name__ == "__main__":
    print(root(30), root(36), root(10**18))
    tests = []

    def is_bad(version: int) -> bool:
        tests.append(version)
        return version >= 653

    print(first_bad(1000, is_bad), "after", len(tests), "tests")
    print(smallest([15, 17, 20, 2, 5, 8, 12]), smallest([1, 2, 3]))
    print(top([1, 3, 8, 12, 9, 4]), top([1, 2, 3]))
    rows = [[1, 3, 5], [7, 10, 11], [13, 16, 20]]
    print(in_table(rows, 10), in_table(rows, 12))
    print(speed([3, 6, 7, 11], 8), speed([3, 6, 7, 11], 4))
    print(middle([1, 3, 8, 9, 15], [7, 11, 18, 19, 21, 25]))
```

All seven use the same `first`. Only the question changes. In exercise 7, the question is asked of numbers that may occur in neither list. But at the border, the count goes up, so the number at the border must be one of the values.

</details>
