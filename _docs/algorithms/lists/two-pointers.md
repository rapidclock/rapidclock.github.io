---
title: Two Pointers
description: Questions about pairs seem to need every pair. If the data is sorted, two positions that move towards each other are enough, because each step proves that one value is useless. Learn to give that proof, and you know when the trick works.
level: Beginner
time: 35 min
prereqs:
  - /algorithms/searching/binary-search/
next:
  - /algorithms/lists/sliding-window/
  - /algorithms/lists/prefix-sums/
---

## The problem

You have a gift card with 17 euros on it, and you want to spend all of it on exactly two things. The prices are:

```text
    1  3  4  6  8  11  13  15
```

The simple way is to try every pair. With 8 prices, that is 28 pairs. With a million prices, it is 500 billion.

And for each new price, most of that work is pointless. If 1 + 15 is not enough, who would go on and try 1 + 13?

A person would not. With this page, your program will not do it either. It needs at most one step per price.

## Building the idea

### Step 1: Begin with the smallest and the largest

The prices are sorted. Put one finger on the first and one on the last:

```text
    1  3  4  6  8  11  13  15
    ▲                      ▲       1 + 15 = 16, too little
```

### Step 2: One comparison, and a value is out

16 is less than 17. So far, that is only about one pair. But think about the **1**. Its partner was the largest price there is. With every other partner, the sum would be even smaller. So the 1 can never be part of an answer. **Cross it out, for good.**

Move the left finger on by one: 3 + 15 = 18. That is too much. Now look at the **15**. Its partner was the smallest one that is left. With any other partner, it would be even more. So the 15 is out.

That is the whole idea. Each comparison crosses out **one value with all its pairs**, and not only a single pair.

### Step 3: Go on until they meet

1. The sum is right: found.
2. Too small: the left value is useless. Left finger to the right.
3. Too large: the right value is useless. Right finger to the left.
4. The fingers meet: there is no such pair.

With `n` values, that is at most `n − 1` steps. Here it takes four: 16, 18, 16, 17. The answer is 4 + 13.

### Step 4: Both in the same direction

The fingers do not have to come from both ends. In the second form, both go from left to right, at different speeds. **One reads, and one writes.**

Remove the repeated values from a sorted list, without a second list. The reading finger looks at every value. The writing finger only moves when something is to be kept:

```text
1  1  2  3  3  3  5  8  8   the list at the beginning

1  2  2  3  3  3  5  8  8   a little later: 1 and 2 are kept
      ▲  ▲
  write  read               everything in front of "write" is finished

1  2  3  3  3  3  5  8  8   the 3 is new: write it, and both move on
         ▲  ▲
     write  read
```

The next two values are 3 as well, and the last one kept is a 3. So the reading finger goes on alone, and the writing finger waits. Writing is never ahead of reading, so nothing gets lost. At the end, what lies behind "write" is cut off.

### Step 5: One finger in each list

In the third form, there are two sorted lists, with one finger in each. Whoever points to the **smaller** value moves on. You know this from [merging](/algorithms/searching/merge-sort/). The same loop finds what both lists have in common, or what is only in one of them.

### Step 6: When does it work?

Do not learn the three forms by heart. Learn the question: **if I move this finger, which possibilities do I throw away, and why is none of them the answer?**

If you can answer that in one sentence, the method is right. If you cannot, it is wrong, however good it looks.

## What people get wrong

- **"I can use it on any list."** Only if there is an order. In an unsorted list, "too small" says nothing about the other partners.
- **"Then I sort first, and give back the places."** After sorting, the places are different. Keep the old ones along with the values.
- **"If the sum is too small, I could move either finger."** Moving the right one makes it even smaller.
- **"`while left <= right`."** Then the same thing is bought twice. For pairs, it has to be `<`.
- **"Equal values are a special case."** For "is there a pair?", they are not. If you want to list *all different* pairs, you have to skip them.

## Try it yourself

The grid shows every pair. Watch how one comparison turns a whole row or column grey.

{% include viz.html type="two-pointers" %}

1. Run the example. How many of the 28 pairs were really looked at?
2. Set the target to 100. How many steps are needed until it is clear that there is no pair?
3. Before each step, say which value is out, and why.
4. Choose **Remove duplicates in place**, and watch the part in front of "write".

## Operations and their cost

| Question | Every pair | Two pointers | Extra memory |
| --- | --- | --- | --- |
| A pair with a given sum, sorted | `O(n²)` | `O(n)` | None |
| The same, not sorted | `O(n²)` | `O(n log n)`, sort first | |
| Remove repeated values, sorted | `O(n²)` with moving | `O(n)` | None |
| What do two sorted lists have in common? | `O(n · m)` | `O(n + m)` | None |
| Three values with a given sum | `O(n³)` | `O(n²)` | None |

If the list is not sorted and you only need one pair, a [hash table](/data-structures/hashing/hash-table/) is better: for each value, ask whether its partner has gone by already. That is `O(n)` without sorting, but it needs memory.

## Build it by hand

### Build 1: From both ends

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def pair_with_sum(values: list[int], target: int) -> tuple[int, int] | None:
    """Two places in a sorted list whose values add up to target."""
    left, right = 0, len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return left, right
        if total < target:
            left += 1  # too small even with the largest partner: useless
        else:
            right -= 1  # too large even with the smallest partner: useless
    return None
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Two places in a sorted list whose values add up to target.
fn pair_with_sum(values: &[i32], target: i32) -> Option<(usize, usize)> {
    let (mut left, mut right) = (0, values.len().checked_sub(1)?);
    while left < right {
        let total = values[left] + values[right];
        if total == target {
            return Some((left, right));
        }
        if total < target {
            left += 1; // too small even with the largest partner: useless
        } else {
            right -= 1; // too large even with the smallest partner: useless
        }
    }
    None
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// pairWithSum finds two places in a sorted list whose values add up to target.
func pairWithSum(values []int, target int) (left, right int, ok bool) {
	left, right = 0, len(values)-1
	for left < right {
		total := values[left] + values[right]
		if total == target {
			return left, right, true
		}
		if total < target {
			left++ // too small even with the largest partner: useless
		} else {
			right-- // too large even with the smallest partner: useless
		}
	}
	return 0, 0, false
}
```

</div>
</div>

The two comments are the proof. Write such a sentence next to each move, and you will notice when it is not true.

### Build 2: Read and write

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def keep_unique(values: list[int]) -> None:
    """Removes repeated values from a sorted list, in place."""
    write = 0
    for value in values:
        if write == 0 or value != values[write - 1]:
            values[write] = value
            write += 1
    del values[write:]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Removes repeated values from a sorted list, in place.
fn keep_unique(values: &mut Vec<i32>) {
    let mut write = 0;
    for read in 0..values.len() {
        if write == 0 || values[read] != values[write - 1] {
            values[write] = values[read];
            write += 1;
        }
    }
    values.truncate(write);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// keepUnique removes repeated values from a sorted list, in place.
func keepUnique(values []int) []int {
	write := 0
	for _, value := range values {
		if write == 0 || value != values[write-1] {
			values[write] = value
			write++
		}
	}
	return values[:write]
}
```

</div>
</div>

### Build 3: Two lists

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def in_both(a: list[int], b: list[int]) -> list[int]:
    """The values that two sorted lists have in common."""
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            out.append(a[i])
            i, j = i + 1, j + 1
        elif a[i] < b[j]:
            i += 1  # everything in b from here on is larger
        else:
            j += 1
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The values that two sorted lists have in common.
fn in_both(a: &[i32], b: &[i32]) -> Vec<i32> {
    let (mut out, mut i, mut j) = (Vec::new(), 0, 0);
    while i < a.len() && j < b.len() {
        if a[i] == b[j] {
            out.push(a[i]);
            (i, j) = (i + 1, j + 1);
        } else if a[i] < b[j] {
            i += 1; // everything in b from here on is larger
        } else {
            j += 1;
        }
    }
    out
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// inBoth gives the values that two sorted lists have in common.
func inBoth(a, b []int) (out []int) {
	i, j := 0, 0
	for i < len(a) && j < len(b) {
		switch {
		case a[i] == b[j]:
			out = append(out, a[i])
			i, j = i+1, j+1
		case a[i] < b[j]:
			i++ // everything in b from here on is larger
		default:
			j++
		}
	}
	return out
}
```

</div>
</div>

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
values = [1, 3, 4, 6, 8, 11, 13, 15]
print("17 is at places", *pair_with_sum(values, 17))
assert pair_with_sum(values, 100) is None

letters = [1, 1, 2, 3, 3, 3, 5, 8, 8]
keep_unique(letters)
print("without repeats:", *letters)
print("in both:", *in_both([1, 3, 4, 7, 9], [2, 3, 5, 7, 8, 9]))

for target in range(35):  # try all pairs to be sure
    found = any(values[i] + values[j] == target for j in range(8) for i in range(j))
    assert (pair_with_sum(values, target) is not None) == found
print("right for every target from 0 to 34")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let show = |list: &[i32]| {
    list.iter()
        .map(i32::to_string)
        .collect::<Vec<_>>()
        .join(" ")
};
let values = [1, 3, 4, 6, 8, 11, 13, 15];
let (i, j) = pair_with_sum(&values, 17).unwrap();
println!("17 is at places {i} {j}");
assert!(pair_with_sum(&values, 100).is_none());

let mut letters = vec![1, 1, 2, 3, 3, 3, 5, 8, 8];
keep_unique(&mut letters);
println!("without repeats: {}", show(&letters));
println!(
    "in both: {}",
    show(&in_both(&[1, 3, 4, 7, 9], &[2, 3, 5, 7, 8, 9]))
);

for target in 0..35 {
    // try all pairs to be sure
    let found = (0..8).any(|j| (0..j).any(|i| values[i] + values[j] == target));
    assert_eq!(pair_with_sum(&values, target).is_some(), found);
}
println!("right for every target from 0 to 34");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
values := []int{1, 3, 4, 6, 8, 11, 13, 15}
i, j, _ := pairWithSum(values, 17)
fmt.Println("17 is at places", i, j)

letters := keepUnique([]int{1, 1, 2, 3, 3, 3, 5, 8, 8})
fmt.Println("without repeats:", show(letters))
fmt.Println("in both:", show(inBoth([]int{1, 3, 4, 7, 9}, []int{2, 3, 5, 7, 8, 9})))

for target := range 35 { // try all pairs to be sure
	found := false
	for j := range values {
		for i := range j {
			found = found || values[i]+values[j] == target
		}
	}
	if _, _, ok := pairWithSum(values, target); ok != found {
		panic("wrong")
	}
}
fmt.Println("right for every target from 0 to 34")
```

</div>
</div>

```text
17 is at places 2 6
without repeats: 1 2 3 5 8
in both: 3 7 9
right for every target from 0 to 34
```

**Break it on purpose.**

**Break 1: move the wrong finger.** If the sum is too small, move the right one.

```text
TypeError: print() argument after * must be an iterable, not NoneType
```

It starts with 1 + 15 = 16, which is too small, and makes it even smaller. In the end it returns `None`, although the pair is there. (The message only says that `print` cannot do anything with `None`.)

**Break 2: use a list that is not sorted.** With `[8, 1, 13, 4]` and the target 17, the program compares 8 + 4 and crosses out the 8. Then 1 + 4, and it crosses out the 1. Then 13 + 4 = 17, found. That was luck! With `[4, 1, 13, 8]`: 4 + 8 = 12, and the 4 is out, although 4 + 13 would have been right. **An error that only sometimes shows is the worst kind.**

**Break 3: allow the fingers to meet.** With `<=` and the target 16, a list with a single 8 would give the answer "places 0 and 0". You would pay for one thing twice.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def pair_with_sum(values: list[int], target: int) -> tuple[int, int] | None:
    """Two places in a sorted list whose values add up to target."""
    left, right = 0, len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return left, right
        if total < target:
            left += 1  # too small even with the largest partner: useless
        else:
            right -= 1  # too large even with the smallest partner: useless
    return None


def keep_unique(values: list[int]) -> None:
    """Removes repeated values from a sorted list, in place."""
    write = 0
    for value in values:
        if write == 0 or value != values[write - 1]:
            values[write] = value
            write += 1
    del values[write:]


def in_both(a: list[int], b: list[int]) -> list[int]:
    """The values that two sorted lists have in common."""
    out, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] == b[j]:
            out.append(a[i])
            i, j = i + 1, j + 1
        elif a[i] < b[j]:
            i += 1  # everything in b from here on is larger
        else:
            j += 1
    return out


if __name__ == "__main__":
    values = [1, 3, 4, 6, 8, 11, 13, 15]
    print("17 is at places", *pair_with_sum(values, 17))
    assert pair_with_sum(values, 100) is None

    letters = [1, 1, 2, 3, 3, 3, 5, 8, 8]
    keep_unique(letters)
    print("without repeats:", *letters)
    print("in both:", *in_both([1, 3, 4, 7, 9], [2, 3, 5, 7, 8, 9]))

    for target in range(35):  # try all pairs to be sure
        found = any(values[i] + values[j] == target for j in range(8) for i in range(j))
        assert (pair_with_sum(values, target) is not None) == found
    print("right for every target from 0 to 34")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Two places in a sorted list whose values add up to target.
fn pair_with_sum(values: &[i32], target: i32) -> Option<(usize, usize)> {
    let (mut left, mut right) = (0, values.len().checked_sub(1)?);
    while left < right {
        let total = values[left] + values[right];
        if total == target {
            return Some((left, right));
        }
        if total < target {
            left += 1; // too small even with the largest partner: useless
        } else {
            right -= 1; // too large even with the smallest partner: useless
        }
    }
    None
}

/// Removes repeated values from a sorted list, in place.
fn keep_unique(values: &mut Vec<i32>) {
    let mut write = 0;
    for read in 0..values.len() {
        if write == 0 || values[read] != values[write - 1] {
            values[write] = values[read];
            write += 1;
        }
    }
    values.truncate(write);
}

/// The values that two sorted lists have in common.
fn in_both(a: &[i32], b: &[i32]) -> Vec<i32> {
    let (mut out, mut i, mut j) = (Vec::new(), 0, 0);
    while i < a.len() && j < b.len() {
        if a[i] == b[j] {
            out.push(a[i]);
            (i, j) = (i + 1, j + 1);
        } else if a[i] < b[j] {
            i += 1; // everything in b from here on is larger
        } else {
            j += 1;
        }
    }
    out
}

fn main() {
    let show = |list: &[i32]| {
        list.iter()
            .map(i32::to_string)
            .collect::<Vec<_>>()
            .join(" ")
    };
    let values = [1, 3, 4, 6, 8, 11, 13, 15];
    let (i, j) = pair_with_sum(&values, 17).unwrap();
    println!("17 is at places {i} {j}");
    assert!(pair_with_sum(&values, 100).is_none());

    let mut letters = vec![1, 1, 2, 3, 3, 3, 5, 8, 8];
    keep_unique(&mut letters);
    println!("without repeats: {}", show(&letters));
    println!(
        "in both: {}",
        show(&in_both(&[1, 3, 4, 7, 9], &[2, 3, 5, 7, 8, 9]))
    );

    for target in 0..35 {
        // try all pairs to be sure
        let found = (0..8).any(|j| (0..j).any(|i| values[i] + values[j] == target));
        assert_eq!(pair_with_sum(&values, target).is_some(), found);
    }
    println!("right for every target from 0 to 34");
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

// pairWithSum finds two places in a sorted list whose values add up to target.
func pairWithSum(values []int, target int) (left, right int, ok bool) {
	left, right = 0, len(values)-1
	for left < right {
		total := values[left] + values[right]
		if total == target {
			return left, right, true
		}
		if total < target {
			left++ // too small even with the largest partner: useless
		} else {
			right-- // too large even with the smallest partner: useless
		}
	}
	return 0, 0, false
}

// keepUnique removes repeated values from a sorted list, in place.
func keepUnique(values []int) []int {
	write := 0
	for _, value := range values {
		if write == 0 || value != values[write-1] {
			values[write] = value
			write++
		}
	}
	return values[:write]
}

// inBoth gives the values that two sorted lists have in common.
func inBoth(a, b []int) (out []int) {
	i, j := 0, 0
	for i < len(a) && j < len(b) {
		switch {
		case a[i] == b[j]:
			out = append(out, a[i])
			i, j = i+1, j+1
		case a[i] < b[j]:
			i++ // everything in b from here on is larger
		default:
			j++
		}
	}
	return out
}

func main() {
	show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
	values := []int{1, 3, 4, 6, 8, 11, 13, 15}
	i, j, _ := pairWithSum(values, 17)
	fmt.Println("17 is at places", i, j)

	letters := keepUnique([]int{1, 1, 2, 3, 3, 3, 5, 8, 8})
	fmt.Println("without repeats:", show(letters))
	fmt.Println("in both:", show(inBoth([]int{1, 3, 4, 7, 9}, []int{2, 3, 5, 7, 8, 9})))

	for target := range 35 { // try all pairs to be sure
		found := false
		for j := range values {
			for i := range j {
				found = found || values[i]+values[j] == target
			}
		}
		if _, _, ok := pairWithSum(values, target); ok != found {
			panic("wrong")
		}
	}
	fmt.Println("right for every target from 0 to 34")
}
```

</div>
</div>

## In your standard library

There is no function for it, as it is a way of writing a loop. But these save you some work:

| | Remove repeated neighbours | Is it in both? |
| --- | --- | --- |
| Python | `[key for key, _ in itertools.groupby(a)]` | `set(a) & set(b)` |
| Rust | `a.dedup()` | `BTreeSet::intersection` |
| Go | `slices.Compact(a)` | None |

In Rust, two parts of an array that are changed at the same time need `split_at_mut`, or `swap(i, j)` with positions, as here.

## Put it to work

### What has changed?

*A phone has a list of contacts, sorted by name, and so does the server. What has to be added, changed or removed on the phone?*

With one finger in each list, there are three cases. The phone's name comes first: the server does not have it, so remove it. The server's name comes first: it is new, so add it. Both are the same: compare the numbers.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Entry = tuple[str, str]  # name and number


def changes(old: list[Entry], new: list[Entry]) -> list[str]:
    """Both sorted by name. What has to be done to get from old to new?"""
    out, i, j = [], 0, 0
    while i < len(old) or j < len(new):
        if j == len(new) or (i < len(old) and old[i][0] < new[j][0]):
            out.append(f"remove {old[i][0]}")
            i += 1
        elif i == len(old) or new[j][0] < old[i][0]:
            out.append(f"add {new[j][0]}")
            j += 1
        else:
            if old[i][1] != new[j][1]:
                out.append(f"change {new[j][0]} to {new[j][1]}")
            i, j = i + 1, j + 1
    return out


if __name__ == "__main__":
    phone = [("ana", "11"), ("cy", "33"), ("dee", "44"), ("fay", "66")]
    server = [("ana", "11"), ("ben", "22"), ("dee", "45"), ("fay", "66"), ("gus", "77")]
    print("\n".join(changes(phone, server)))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Ordering::{Equal, Greater, Less};

type Entry<'a> = (&'a str, &'a str); // name and number

/// Both sorted by name. What has to be done to get from old to new?
fn changes(old: &[Entry], new: &[Entry]) -> Vec<String> {
    let (mut out, mut i, mut j) = (Vec::new(), 0, 0);
    loop {
        let order = match (old.get(i), new.get(j)) {
            (Some(a), Some(b)) => a.0.cmp(b.0),
            (Some(_), None) => Less, // only the old list has something left
            (None, Some(_)) => Greater,
            (None, None) => return out,
        };
        match order {
            Less => out.push(format!("remove {}", old[i].0)),
            Greater => out.push(format!("add {}", new[j].0)),
            Equal if old[i].1 != new[j].1 => {
                out.push(format!("change {} to {}", new[j].0, new[j].1));
            }
            Equal => {}
        }
        i += usize::from(order != Greater);
        j += usize::from(order != Less);
    }
}

fn main() {
    let phone = [("ana", "11"), ("cy", "33"), ("dee", "44"), ("fay", "66")];
    let server = [
        ("ana", "11"),
        ("ben", "22"),
        ("dee", "45"),
        ("fay", "66"),
        ("gus", "77"),
    ];
    println!("{}", changes(&phone, &server).join("\n"));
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

type Entry struct{ name, number string }

// changes: both sorted by name. What has to be done to get from old to new?
func changes(old, new []Entry) (out []string) {
	i, j := 0, 0
	for i < len(old) || j < len(new) {
		switch {
		case j == len(new) || (i < len(old) && old[i].name < new[j].name):
			out = append(out, "remove "+old[i].name)
			i++
		case i == len(old) || new[j].name < old[i].name:
			out = append(out, "add "+new[j].name)
			j++
		default:
			if old[i].number != new[j].number {
				out = append(out, "change "+new[j].name+" to "+new[j].number)
			}
			i, j = i+1, j+1
		}
	}
	return out
}

func main() {
	phone := []Entry{{"ana", "11"}, {"cy", "33"}, {"dee", "44"}, {"fay", "66"}}
	server := []Entry{{"ana", "11"}, {"ben", "22"}, {"dee", "45"}, {"fay", "66"}, {"gus", "77"}}
	fmt.Println(strings.Join(changes(phone, server), "\n"))
}
```

</div>
</div>
{% endraw %}

```text
add ben
remove cy
change dee to 45
add gus
```

This also works if the lists do not fit into memory, since they are only read from front to back. In databases, it is called a *merge join*: two tables, sorted by the same column, are joined in one pass.

Look carefully at what happens when one list ends first. Forgetting the rest is the most common mistake here.

### Between which two walls does the most water fit?

*There is a row of walls. Choose two. The water between them goes up to the lower one. Which two hold the most?*

Begin with the two at the ends. No pair is further apart. Now one of them has to move. Which one? Say the left wall is the lower one. The water can never stand higher than that wall. And with every other partner, the pool would be narrower. So **with this wall, it cannot get any better.** Cross it out.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def largest_pool(walls: list[int]) -> tuple[int, int, int]:
    """Two walls and the water between them. Area, and the places of the walls."""
    left, right, best = 0, len(walls) - 1, (0, 0, 0)
    while left < right:
        area = min(walls[left], walls[right]) * (right - left)
        best = max(best, (area, left, right))
        if walls[left] < walls[right]:
            left += 1  # the lower wall can never do better than this
        else:
            right -= 1
    return best


if __name__ == "__main__":
    walls = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    area, left, right = largest_pool(walls)
    print(f"{area} square metres, between wall {left} and wall {right}")

    x = 1
    for _ in range(300):  # compare with trying all pairs
        walls = [(x := x * 48271 % 2147483647) // 1024 % 20 for _ in range(12)]
        pairs = [min(walls[i], walls[j]) * (j - i) for j in range(12) for i in range(j)]
        assert largest_pool(walls)[0] == max(pairs)
    print("right for 300 random rows of walls")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Two walls and the water between them. Area, and the places of the walls.
fn largest_pool(walls: &[usize]) -> (usize, usize, usize) {
    let (mut left, mut right, mut best) = (0, walls.len() - 1, (0, 0, 0));
    while left < right {
        let area = walls[left].min(walls[right]) * (right - left);
        best = best.max((area, left, right));
        if walls[left] < walls[right] {
            left += 1; // the lower wall can never do better than this
        } else {
            right -= 1;
        }
    }
    best
}

fn main() {
    let (area, left, right) = largest_pool(&[1, 8, 6, 2, 5, 4, 8, 3, 7]);
    println!("{area} square metres, between wall {left} and wall {right}");

    let mut x = 1;
    for _ in 0..300 {
        let mut next = || {
            x = x * 48271 % 2147483647;
            x / 1024 % 20
        };
        let walls: Vec<usize> = (0..12).map(|_| next()).collect(); // compare with all pairs
        let pairs = (0..12).flat_map(|j| (0..j).map(move |i| (i, j)));
        let most = pairs.map(|(i, j)| walls[i].min(walls[j]) * (j - i)).max();
        assert_eq!(Some(largest_pool(&walls).0), most);
    }
    println!("right for 300 random rows of walls");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// largestPool: two walls and the water between them. Area, and the places of the walls.
func largestPool(walls []int) (area, from, to int) {
	left, right := 0, len(walls)-1
	for left < right {
		if a := min(walls[left], walls[right]) * (right - left); a > area {
			area, from, to = a, left, right
		}
		if walls[left] < walls[right] {
			left++ // the lower wall can never do better than this
		} else {
			right--
		}
	}
	return area, from, to
}

func main() {
	area, left, right := largestPool([]int{1, 8, 6, 2, 5, 4, 8, 3, 7})
	fmt.Printf("%d square metres, between wall %d and wall %d\n", area, left, right)

	x := 1
	for range 300 { // compare with trying all pairs
		walls, most := make([]int, 12), 0
		for j := range walls {
			x = x * 48271 % 2147483647
			walls[j] = x / 1024 % 20
			for i := range j {
				most = max(most, min(walls[i], walls[j])*(j-i))
			}
		}
		if area, _, _ := largestPool(walls); area != most {
			panic("wrong")
		}
	}
	fmt.Println("right for 300 random rows of walls")
}
```

</div>
</div>

```text
49 square metres, between wall 1 and wall 8
right for 300 random rows of walls
```

There is no sorted list here! But there is an argument for why a value can be crossed out, and that is all we need.

If both walls are equally high, you may move either one. Can you say why?

<details class="check">
<summary>Answer</summary>
<p>For each of the two, all other partners are closer, and the water cannot stand higher than the wall itself. So neither of them can be part of anything better. Both are finished, and it does not matter which one goes first.</p>
</details>

## Where it is used

- **Databases**: joining two sorted tables, and combining search results.
- **Garbage collection.** One kind moves all living objects together with a reading and a writing finger.
- **Sorting.** The division in [quicksort](/algorithms/searching/quicksort/) and the merging in merge sort.
- **Linked lists.** A slow finger and a fast one find the middle, or a circle.
- **Synchronising files**, contacts and calendars.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Sorted data, and a question about pairs or about two lists.
- Changing a list in place.
- No memory for a hash table.
- You can say why a value can be crossed out.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Not sorted, and the order matters.
- "How many pairs are closer than 5?" for points on a map. [k-d tree](/data-structures/trees/k-d-tree/) or a grid.
- Many different questions about the same data. Prepare it instead: [prefix sums](/algorithms/lists/prefix-sums/), or a hash table.

</div>
</div>

## Drawbacks

- **It needs an order**, and sorting is more expensive than the search itself.
- **It is easy to be wrong by one.** What happens with an empty list? With one value? With two equal ones?
- **For four and more values** it becomes slow: each additional value costs one more loop around it.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| A pair with a sum, not sorted | [Hash table](/data-structures/hashing/hash-table/) | One pass, no sorting. |
| One partner for each of a few values | [Binary search](/algorithms/searching/binary-search/) | Better if there are few and the list is long. |
| A stretch of neighbours | [Sliding window](/algorithms/lists/sliding-window/) | The fingers mark a stretch, and not a pair. |
| Several sorted lists | [Heap](/data-structures/trees/heaps/) | Finds the smallest front among many. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "sorted", and "two of them together make 100" | One finger at each end. |
| "what is in both lists?", and both are sorted | One finger in each list. |
| "without a second list" | One finger reads, and one writes. |
| "the same from both sides" | From the outside to the middle. |

**Change one sentence.** "Find two numbers in a *sorted* list that add up to 100." Two fingers. "Find them in a list that is *not* sorted, and print their places." Sorting would mix up the places, so take a [hash table](/data-structures/hashing/hash-table/).

**The question that decides.** After each look, can I cross out one value for good, and say why? If you cannot say why, the two fingers may walk past the answer.

## Check yourself

<details class="check">
<summary>The sum of the smallest and the largest value is too large. Which value is out?</summary>
<p>The largest. Even with the smallest partner, it is too much.</p>
</details>

<details class="check">
<summary>Why are at most <code>n − 1</code> steps needed?</summary>
<p>Each step crosses out one value. When only one is left, there are no pairs any more.</p>
</details>

<details class="check">
<summary>Can you find the pair whose sum is <em>closest</em> to the target in the same way?</summary>
<p>Yes. Move the fingers as before, and remember the best sum you have seen. A crossed-out value could only have given sums that are further away.</p>
</details>

<details class="check">
<summary>In "read and write", why can writing never destroy something that is still needed?</summary>
<p>For every value that is written, at least one was read. So writing is always at or behind reading.</p>
</details>

<details class="check">
<summary>One sorted list has 10 values, and the other has 10 million. What do they have in common? Is this method the best?</summary>
<p>No. Look for each of the 10 with a binary search: about 240 steps in place of 10 million.</p>
</details>

## Practice

The expected results are in brackets.

1. **The same in both directions.** Is a text a palindrome? Ignore everything that is not a letter, and the difference between large and small letters. (“Never odd or even” is one, “Race a car” is not)
2. **Squares in order.** The list `-4 -1 0 3 10` is sorted. Give the squares in order, in one pass. (`0 1 9 16 100`)
3. **Three values** with the sum 0, and each group of three only once. (`-1 0 1 2 -1 -4` has two: −1 −1 2 and −1 0 1. `0 0 0 0` has one.)
4. **In the same order.** Do the letters of `grn` occur in `garden` in this order? Other letters may stand in between. And those of `gnr`? (Yes, and no)
5. **Rain between walls.** This time the water stands on top of *all* walls. How much is it altogether? (For `0 1 0 2 1 0 1 3 2 1 2 1` it is 6, and for `3 0 2 0 4` it is 7)
6. **How many pairs** have a sum below the target? (In `-1 1 2 3 5`, with the target 4, there are 4)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> From both ends. Skip what is not a letter.</p>
<p><strong>2.</strong> The largest square is at one of the two ends. Write the result from the back.</p>
<p><strong>3.</strong> Sort. Choose the first one with a loop, and find the other two with this method. Skip equal values.</p>
<p><strong>4.</strong> One finger in each text. The one in the long text always moves on. The one in the short text only moves when both point to the same letter.</p>
<p><strong>5.</strong> Above one wall, the water stands as high as the <em>lower</em> of two walls: the highest one to its left, and the highest one to its right. For each side, remember the highest wall so far. The side with the lower one can be worked out: the water stands up to that height.</p>
<p><strong>6.</strong> If <code>left + right</code> is below the target, then so are all pairs of <code>left</code> with everything in between. Count them all at once.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def is_palindrome(text: str) -> bool:  # 1. from both ends
    left, right = 0, len(text) - 1
    while left < right:
        if not text[left].isalpha():
            left += 1
        elif not text[right].isalpha():
            right -= 1
        elif text[left].lower() != text[right].lower():
            return False
        else:
            left, right = left + 1, right - 1
    return True


def squares(values: list[int]) -> list[int]:  # 2. the largest one first
    out = [0] * len(values)
    left, right = 0, len(values) - 1
    for write in range(len(values) - 1, -1, -1):
        if abs(values[left]) > abs(values[right]):
            out[write], left = values[left] ** 2, left + 1
        else:
            out[write], right = values[right] ** 2, right - 1
    return out


def three_with_zero(values: list[int]) -> list[tuple[int, int, int]]:  # 3.
    values, out = sorted(values), []
    for i, a in enumerate(values):
        if i > 0 and a == values[i - 1]:
            continue  # we had this first one already
        left, right = i + 1, len(values) - 1
        while left < right:
            total = a + values[left] + values[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                out.append((a, values[left], values[right]))
                left += 1
                while left < right and values[left] == values[left - 1]:
                    left += 1  # the same second one would give the same three
    return out


def in_order(short: str, long: str) -> bool:  # 4. one finger in each text
    i = 0
    for letter in long:
        if i < len(short) and short[i] == letter:
            i += 1
    return i == len(short)


def rain(walls: list[int]) -> int:  # 5. the lower side can be worked out
    left, right = 0, len(walls) - 1
    highest_left = highest_right = water = 0
    while left <= right:
        if highest_left <= highest_right:
            highest_left = max(highest_left, walls[left])
            water += highest_left - walls[left]
            left += 1
        else:
            highest_right = max(highest_right, walls[right])
            water += highest_right - walls[right]
            right -= 1
    return water


def pairs_below(values: list[int], target: int) -> int:  # 6. many at once
    left, right, pairs = 0, len(values) - 1, 0
    while left < right:
        if values[left] + values[right] < target:
            pairs += right - left  # `left` with everybody up to `right`
            left += 1
        else:
            right -= 1
    return pairs


if __name__ == "__main__":
    print(is_palindrome("Never odd or even"), is_palindrome("Race a car"))
    print(squares([-4, -1, 0, 3, 10]))
    print(three_with_zero([-1, 0, 1, 2, -1, -4]), three_with_zero([0, 0, 0, 0]))
    print(in_order("grn", "garden"), in_order("gnr", "garden"))
    print(rain([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), rain([3, 0, 2, 0, 4]))
    print(pairs_below([-1, 1, 2, 3, 5], 4))
```

In exercise 5, why is the water on the left known, although we have not seen all the walls on the right? If the highest wall on the left is not higher than the highest one on the right, then the left one is the lower of the two. Whatever still comes in between can only make the right side higher.

</details>

<a href="/broken/on-purpose/">A link that leads nowhere</a>
