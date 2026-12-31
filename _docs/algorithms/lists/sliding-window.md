---
title: Sliding Window
description: The best three days in a row, the shortest passage with all search words, at most so many requests per minute. Two neighbouring windows have nearly everything in common, so carry the result along and never compute it again.
level: Beginner
time: 35 min
prereqs:
  - /algorithms/lists/two-pointers/
next:
  - /algorithms/lists/prefix-sums/
  - /algorithms/lists/monotonic-stack/
---

## The problem

A shop has written down its sales for each day of the last ten years. Which 30 days in a row were the best?

There are about 3,600 stretches of 30 days. Adding up each of them takes 30 steps, 108,000 all together. That is nothing for a computer. But now take the number of requests to a website, second by second, for a year, and ask for the busiest hour. That is 31 million stretches with 3,600 values each: more than 100 billion additions.

But two neighbouring stretches are nearly the same. From the one that begins on Monday to the one that begins on Tuesday, **one value leaves, and one is added**. All others are in both. Why add them up again?

## Building the idea

### Step 1: Slide, and do not start again

Here is a list, and we look for the three neighbours with the largest sum:

```text
    4  2  1  7  8  1  2  8  1  0
    └─────┘              4 + 2 + 1 = 7
       └─────┘           7 − 4 + 7 = 10
          └─────┘        10 − 2 + 8 = 16
```

Take away what falls out on the left, and add what comes in on the right. That is two operations per step, whether the window is 3 wide or 3,600.

### Step 2: What do you have to remember?

For a sum, one number is enough. For other questions, you need something else that can be **carried along**: something to which you can *add* an item, and from which you can *take away* one.

- How many different words are in it? A [hash table](/data-structures/hashing/hash-table/) with a count for each word.
- How many of them are errors? A counter.
- The average? The sum, divided at the end.
- The **largest** value? That is harder. If the largest one leaves, who is next? A single number does not know. This is solved on the page about the [monotonic stack](/algorithms/lists/monotonic-stack/).

### Step 3: A window that breathes

Now a different question. How many days in a row does it take, at the least, to sell 7 pieces?

```text
    2  3  1  2  4  3
```

Here, the width is not given. It is what we are looking for. So let the window change its size:

1. The right side takes in one more value.
2. As long as the sum is **enough**: write down the width, and let the left side move up by one. Perhaps it still is enough?
3. If it is not enough any more, go on with 1.

```text
    2  3  1  2             = 8, enough, width 4. Left side moves up:
       3  1  2             = 6, not enough
       3  1  2  4          = 10, enough, width 4
          1  2  4          = 7, enough, width 3
             2  4          = 6, not enough
             2  4  3       = 9, enough, width 3
                4  3       = 7, enough, width 2      ← the shortest
```

### Step 4: Why may the left side forget?

When a value leaves on the left, we never look at it again. Is that allowed? The window that begins there was just enough. Every other window that begins there and is enough reaches further to the right, so it is **longer**. It cannot be the best one. So this beginning is finished.

### Step 5: Two loops, and still only one pass

There is a loop inside the loop, and that looks like `n²`. But count the values and not the loops. Each one comes in **once**, on the right. And each one leaves **at most once**, on the left. That is at most `2n` steps, no matter how they are distributed.

### Step 6: When does it work?

The window must know what to do. That is only the case if it always goes in one direction: **taking in more makes the sum larger, and taking away makes it smaller.** With values that are never negative, that is so.

If there are negative values, it breaks. A sum that is not enough might become enough if you *leave out* a −5 on the left. The window would never notice. It gives a wrong answer, without any warning. What can you do then?

- The sum must be **exactly** something: [prefix sums](/algorithms/lists/prefix-sums/) and a hash table do it in one pass.
- The sum must be **at least** something: this is a harder question. There is a method in one pass, with prefix sums and the queue from [Monotonic Stack](/algorithms/lists/monotonic-stack/). But for a few thousand values, simply try every beginning with every end.

## What people get wrong

- **"A loop in a loop is always `n²`."** Not if the inner one never goes back.
- **"It works with every list of numbers."** For a fixed width, yes. If the window breathes, only if more really is more.
- **"Look for the best when the window has its final size."** For the *shortest*, write it down before shrinking, while it is still enough. For the *longest*, write it down after shrinking, when it is allowed again.
- **"When a letter occurs twice, begin again from here."** You throw away a good part of the window. Move the left side just far enough.
- **"The window has to be copied."** Two positions are enough.

## Try it yourself

{% include viz.html type="sliding-window" %}

1. Run **Largest sum of k in a row**. Watch which value leaves and which one comes.
2. Choose **Shortest run with sum ≥ target**, and compare each step with Step 3.
3. Choose **Longest substring, no repeats**. When does the left side jump?
4. Type `abba` there. The second `a` occurred before, but not in the window any more.

## Operations and their cost

The list has `n` items, and the window is `k` wide.

| | Time | Memory |
| --- | --- | --- |
| Each window from scratch | `O(n · k)` | None |
| Fixed width, sliding | `O(n)` | What you carry along |
| A window that breathes | `O(n)`: at most `2n` steps | What you carry along |
| Largest value in the window | `O(n)` with a deque | Up to `k` |

## Build it by hand

### Build 1: A fixed width

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def largest_sum(values: list[int], width: int) -> int:
    """The largest sum of this many neighbours."""
    total = best = sum(values[:width])
    for out, new in zip(values, values[width:]):
        total += new - out
        best = max(best, total)
    return best
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The largest sum of this many neighbours.
fn largest_sum(values: &[i64], width: usize) -> i64 {
    let mut total: i64 = values[..width].iter().sum();
    let mut best = total;
    for (out, new) in values.iter().zip(&values[width..]) {
        total += new - out;
        best = best.max(total);
    }
    best
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// largestSum is the largest sum of this many neighbours.
func largestSum(values []int, width int) int {
	total := 0
	for _, value := range values[:width] {
		total += value
	}
	best := total
	for right := width; right < len(values); right++ {
		total += values[right] - values[right-width]
		best = max(best, total)
	}
	return best
}
```

</div>
</div>

### Build 2: As short as possible

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def shortest_run(values: list[int], target: int) -> int | None:
    """How few neighbours add up to at least target? For values from 0 on."""
    best, total, left = None, 0, 0
    for right, value in enumerate(values):
        total += value
        while total >= target:  # good enough: how far can the left side follow?
            width = right - left + 1
            best = width if best is None else min(best, width)
            total -= values[left]
            left += 1
    return best
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// How few neighbours add up to at least target? For values from 0 on.
fn shortest_run(values: &[i64], target: i64) -> Option<usize> {
    let (mut best, mut total, mut left) = (None, 0, 0);
    for (right, value) in values.iter().enumerate() {
        total += value;
        while total >= target {
            // good enough: how far can the left side follow?
            let width = right - left + 1;
            best = Some(best.map_or(width, |b: usize| b.min(width)));
            total -= values[left];
            left += 1;
        }
    }
    best
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// shortestRun: how few neighbours add up to at least target? For values from 0 on.
// It is 0 if there are none.
func shortestRun(values []int, target int) (best int) {
	total, left := 0, 0
	for right, value := range values {
		total += value
		for total >= target { // good enough: how far can the left side follow?
			if width := right - left + 1; best == 0 || width < best {
				best = width
			}
			total -= values[left]
			left++
		}
	}
	return best
}
```

</div>
</div>

The inner loop runs while the window is **good**. The width is written down inside of it.

### Build 3: As long as possible

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def longest_unique(text: str) -> str:
    """The longest piece in which no letter occurs twice."""
    start, end, left, inside = 0, 0, 0, set()
    for right, letter in enumerate(text):
        while letter in inside:  # not allowed: let the left side follow until it is
            inside.remove(text[left])
            left += 1
        inside.add(letter)
        if right - left + 1 > end - start:
            start, end = left, right + 1  # only remember where it is, and cut it out at the end
    return text[start:end]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The longest piece in which no letter occurs twice.
fn longest_unique(text: &str) -> String {
    let letters: Vec<char> = text.chars().collect(); // é is one letter, but two bytes
    let (mut best, mut left, mut inside) = (0..0, 0, HashSet::new());
    for (right, letter) in letters.iter().enumerate() {
        while inside.contains(letter) {
            inside.remove(&letters[left]); // not allowed: let the left side follow until it is
            left += 1;
        }
        inside.insert(letter);
        if right - left + 1 > best.len() {
            best = left..right + 1; // only remember where it is, and cut it out at the end
        }
    }
    letters[best].iter().collect()
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// longestUnique is the longest piece in which no letter occurs twice.
func longestUnique(text string) string {
	letters := []rune(text) // é is one letter, but two bytes
	start, end, left, inside := 0, 0, 0, map[rune]bool{}
	for right, letter := range letters {
		for inside[letter] { // not allowed: let the left side follow until it is
			delete(inside, letters[left])
			left++
		}
		inside[letter] = true
		if right-left+1 > end-start {
			start, end = left, right+1 // only remember where it is, and cut it out at the end
		}
	}
	return string(letters[start:end])
}
```

</div>
</div>

The inner loop runs while the window is **not allowed**. The width is written down after it. Compare this with Build 2. These two are the patterns for nearly all questions of this kind.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
print("three days:", largest_sum([4, 2, 1, 7, 8, 1, 2, 8, 1, 0], 3))
print("at least 7:", shortest_run([2, 3, 1, 2, 4, 3], 7), "neighbours")
print("no repeats:", longest_unique("abcabcdbb"))
assert longest_unique("ééñ") == "éñ"

x = 1
for _ in range(300):  # compare with trying every window
    values = [(x := x * 48271 % 2147483647) // 1024 % 10 for _ in range(12)]
    runs = [(sum(values[i:j]), j - i) for j in range(13) for i in range(j)]
    assert largest_sum(values, 4) == max(total for total, width in runs if width == 4)
    good = [width for total, width in runs if total >= 20]
    assert shortest_run(values, 20) == min(good, default=None)
print("right for 300 random lists")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
println!(
    "three days: {}",
    largest_sum(&[4, 2, 1, 7, 8, 1, 2, 8, 1, 0], 3)
);
let width = shortest_run(&[2, 3, 1, 2, 4, 3], 7).unwrap();
println!("at least 7: {width} neighbours");
println!("no repeats: {}", longest_unique("abcabcdbb"));
assert_eq!(longest_unique("ééñ"), "éñ");

let mut x = 1;
for _ in 0..300 {
    let mut next = || {
        x = x * 48271 % 2147483647;
        x / 1024 % 10
    };
    let values: Vec<i64> = (0..12).map(|_| next()).collect(); // compare with every window
    let sums = |width| values.windows(width).map(|w| w.iter().sum::<i64>());
    assert_eq!(Some(largest_sum(&values, 4)), sums(4).max());
    let good = (1..=12).find(|&width| sums(width).any(|total| total >= 20));
    assert_eq!(shortest_run(&values, 20), good);
}
println!("right for 300 random lists");
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
fmt.Println("three days:", largestSum([]int{4, 2, 1, 7, 8, 1, 2, 8, 1, 0}, 3))
fmt.Println("at least 7:", shortestRun([]int{2, 3, 1, 2, 4, 3}, 7), "neighbours")
fmt.Println("no repeats:", longestUnique("abcabcdbb"))
if longestUnique("ééñ") != "éñ" {
	panic("wrong")
}

x := 1
for range 300 { // compare with trying every window
	values := make([]int, 12)
	for i := range values {
		x = x * 48271 % 2147483647
		values[i] = x / 1024 % 10
	}
	most, shortest := 0, 0
	for left := range values {
		total := 0
		for right := left; right < len(values); right++ {
			total += values[right]
			width := right - left + 1
			if width == 4 {
				most = max(most, total)
			}
			if total >= 20 && (shortest == 0 || width < shortest) {
				shortest = width
			}
		}
	}
	if largestSum(values, 4) != most || shortestRun(values, 20) != shortest {
		panic("wrong")
	}
}
fmt.Println("right for 300 random lists")
```

</div>
</div>

```text
three days: 16
at least 7: 2 neighbours
no repeats: abcd
right for 300 random lists
```

**Break it on purpose.**

**Break 1: use negative numbers.** With the list `[5, -10, 12]` and the target 10, `shortest_run` gives "none". But the 12 alone is enough! The window has a sum of 7 in the end, since the −10 is still in it. It does not occur to it that leaving out something could help.

**Break 2: shrink only once.** Use `if` in place of the inner `while`, in both functions.

```text
at least 7: 4 neighbours
no repeats: abcd
```

After a large value comes in, the left side may have to follow by several places. Now the shortest run is too long. The second result is still right, but only by luck: try it with `abcbd`, and you get `bcbd`.

**Break 3: take out the wrong thing.** In `longest_unique`, remove `letter` and not `text[left]`. Run it, and all lines are the same as before! Now try `abcbd`: you get `bcbd`, with two `b`. The set said that the first `b` was gone, but it was still in the window. A test with one lucky example shows nothing. What you carry along must always describe **exactly what is in the window**.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def largest_sum(values: list[int], width: int) -> int:
    """The largest sum of this many neighbours."""
    total = best = sum(values[:width])
    for out, new in zip(values, values[width:]):
        total += new - out
        best = max(best, total)
    return best


def shortest_run(values: list[int], target: int) -> int | None:
    """How few neighbours add up to at least target? For values from 0 on."""
    best, total, left = None, 0, 0
    for right, value in enumerate(values):
        total += value
        while total >= target:  # good enough: how far can the left side follow?
            width = right - left + 1
            best = width if best is None else min(best, width)
            total -= values[left]
            left += 1
    return best


def longest_unique(text: str) -> str:
    """The longest piece in which no letter occurs twice."""
    start, end, left, inside = 0, 0, 0, set()
    for right, letter in enumerate(text):
        while letter in inside:  # not allowed: let the left side follow until it is
            inside.remove(text[left])
            left += 1
        inside.add(letter)
        if right - left + 1 > end - start:
            start, end = left, right + 1  # only remember where it is, and cut it out at the end
    return text[start:end]


if __name__ == "__main__":
    raise SystemExit("broken on purpose")
    print("three days:", largest_sum([4, 2, 1, 7, 8, 1, 2, 8, 1, 0], 3))
    print("at least 7:", shortest_run([2, 3, 1, 2, 4, 3], 7), "neighbours")
    print("no repeats:", longest_unique("abcabcdbb"))
    assert longest_unique("ééñ") == "éñ"

    x = 1
    for _ in range(300):  # compare with trying every window
        values = [(x := x * 48271 % 2147483647) // 1024 % 10 for _ in range(12)]
        runs = [(sum(values[i:j]), j - i) for j in range(13) for i in range(j)]
        assert largest_sum(values, 4) == max(total for total, width in runs if width == 4)
        good = [width for total, width in runs if total >= 20]
        assert shortest_run(values, 20) == min(good, default=None)
    print("right for 300 random lists")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashSet;

/// The largest sum of this many neighbours.
fn largest_sum(values: &[i64], width: usize) -> i64 {
    let mut total: i64 = values[..width].iter().sum();
    let mut best = total;
    for (out, new) in values.iter().zip(&values[width..]) {
        total += new - out;
        best = best.max(total);
    }
    best
}

/// How few neighbours add up to at least target? For values from 0 on.
fn shortest_run(values: &[i64], target: i64) -> Option<usize> {
    let (mut best, mut total, mut left) = (None, 0, 0);
    for (right, value) in values.iter().enumerate() {
        total += value;
        while total >= target {
            // good enough: how far can the left side follow?
            let width = right - left + 1;
            best = Some(best.map_or(width, |b: usize| b.min(width)));
            total -= values[left];
            left += 1;
        }
    }
    best
}

/// The longest piece in which no letter occurs twice.
fn longest_unique(text: &str) -> String {
    let letters: Vec<char> = text.chars().collect(); // é is one letter, but two bytes
    let (mut best, mut left, mut inside) = (0..0, 0, HashSet::new());
    for (right, letter) in letters.iter().enumerate() {
        while inside.contains(letter) {
            inside.remove(&letters[left]); // not allowed: let the left side follow until it is
            left += 1;
        }
        inside.insert(letter);
        if right - left + 1 > best.len() {
            best = left..right + 1; // only remember where it is, and cut it out at the end
        }
    }
    letters[best].iter().collect()
}

fn main() {
    println!(
        "three days: {}",
        largest_sum(&[4, 2, 1, 7, 8, 1, 2, 8, 1, 0], 3)
    );
    let width = shortest_run(&[2, 3, 1, 2, 4, 3], 7).unwrap();
    println!("at least 7: {width} neighbours");
    println!("no repeats: {}", longest_unique("abcabcdbb"));
    assert_eq!(longest_unique("ééñ"), "éñ");

    let mut x = 1;
    for _ in 0..300 {
        let mut next = || {
            x = x * 48271 % 2147483647;
            x / 1024 % 10
        };
        let values: Vec<i64> = (0..12).map(|_| next()).collect(); // compare with every window
        let sums = |width| values.windows(width).map(|w| w.iter().sum::<i64>());
        assert_eq!(Some(largest_sum(&values, 4)), sums(4).max());
        let good = (1..=12).find(|&width| sums(width).any(|total| total >= 20));
        assert_eq!(shortest_run(&values, 20), good);
    }
    println!("right for 300 random lists");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// largestSum is the largest sum of this many neighbours.
func largestSum(values []int, width int) int {
	total := 0
	for _, value := range values[:width] {
		total += value
	}
	best := total
	for right := width; right < len(values); right++ {
		total += values[right] - values[right-width]
		best = max(best, total)
	}
	return best
}

// shortestRun: how few neighbours add up to at least target? For values from 0 on.
// It is 0 if there are none.
func shortestRun(values []int, target int) (best int) {
	total, left := 0, 0
	for right, value := range values {
		total += value
		for total >= target { // good enough: how far can the left side follow?
			if width := right - left + 1; best == 0 || width < best {
				best = width
			}
			total -= values[left]
			left++
		}
	}
	return best
}

// longestUnique is the longest piece in which no letter occurs twice.
func longestUnique(text string) string {
	letters := []rune(text) // é is one letter, but two bytes
	start, end, left, inside := 0, 0, 0, map[rune]bool{}
	for right, letter := range letters {
		for inside[letter] { // not allowed: let the left side follow until it is
			delete(inside, letters[left])
			left++
		}
		inside[letter] = true
		if right-left+1 > end-start {
			start, end = left, right+1 // only remember where it is, and cut it out at the end
		}
	}
	return string(letters[start:end])
}

func main() {
	fmt.Println("three days:", largestSum([]int{4, 2, 1, 7, 8, 1, 2, 8, 1, 0}, 3))
	fmt.Println("at least 7:", shortestRun([]int{2, 3, 1, 2, 4, 3}, 7), "neighbours")
	fmt.Println("no repeats:", longestUnique("abcabcdbb"))
	if longestUnique("ééñ") != "éñ" {
		panic("wrong")
	}

	x := 1
	for range 300 { // compare with trying every window
		values := make([]int, 12)
		for i := range values {
			x = x * 48271 % 2147483647
			values[i] = x / 1024 % 10
		}
		most, shortest := 0, 0
		for left := range values {
			total := 0
			for right := left; right < len(values); right++ {
				total += values[right]
				width := right - left + 1
				if width == 4 {
					most = max(most, total)
				}
				if total >= 20 && (shortest == 0 || width < shortest) {
					shortest = width
				}
			}
		}
		if largestSum(values, 4) != most || shortestRun(values, 20) != shortest {
			panic("wrong")
		}
	}
	fmt.Println("right for 300 random lists")
}
```

</div>
</div>

## In your standard library

For a fixed width, there is something in two of the three:

- **Rust**: `values.windows(3)` gives all windows as slices. That is convenient, but each sum is computed anew.
- **Python**: `itertools.pairwise` for a width of 2. For more, use `zip(a, a[k:])` as above, or a `deque(maxlen=k)`, which throws out the oldest item by itself.
- **Go**: nothing. `slices.Chunk` gives pieces next to each other, and not sliding windows.

## Put it to work

### At most three requests in ten seconds

*A server allows each user three requests in any stretch of ten seconds. Shall this one be let through?*

A simple counter that starts again every ten seconds is not enough. Someone could send three requests in second 9, and three more in second 10. That would be six within two seconds.

So let the window end **now**, and go back ten seconds. Remember the times of the last requests in a queue. What is older than ten seconds falls out at the front.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import defaultdict, deque


class Limiter:
    """At most so many requests per user, in any stretch of this many seconds."""

    def __init__(self, most: int, seconds: int) -> None:
        self.most, self.seconds = most, seconds
        self.recent: dict[str, deque[int]] = defaultdict(deque)

    def allow(self, user: str, now: int) -> bool:
        times = self.recent[user]
        while times and times[0] <= now - self.seconds:
            times.popleft()  # out of the window for good
        if len(times) == self.most:
            return False
        times.append(now)
        return True


if __name__ == "__main__":
    limiter = Limiter(most=3, seconds=10)
    for now, user in [(0, "ana"), (8, "ana"), (9, "ana"), (9, "ben"), (11, "ana"), (12, "ana"), (18, "ana")]:
        print(f"second {now}, {user}: {'yes' if limiter.allow(user, now) else 'no, wait'}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, VecDeque};

/// At most so many requests per user, in any stretch of this many seconds.
struct Limiter {
    most: usize,
    seconds: i64,
    recent: HashMap<String, VecDeque<i64>>,
}

impl Limiter {
    fn allow(&mut self, user: &str, now: i64) -> bool {
        let times = self.recent.entry(user.to_string()).or_default();
        while times
            .front()
            .is_some_and(|&time| time <= now - self.seconds)
        {
            times.pop_front(); // out of the window for good
        }
        let allowed = times.len() < self.most;
        if allowed {
            times.push_back(now);
        }
        allowed
    }
}

fn main() {
    let mut limiter = Limiter {
        most: 3,
        seconds: 10,
        recent: HashMap::new(),
    };
    let requests = [
        (0, "ana"),
        (8, "ana"),
        (9, "ana"),
        (9, "ben"),
        (11, "ana"),
        (12, "ana"),
        (18, "ana"),
    ];
    for (now, user) in requests {
        let answer = if limiter.allow(user, now) {
            "yes"
        } else {
            "no, wait"
        };
        println!("second {now}, {user}: {answer}");
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// Limiter: at most so many requests per user, in any stretch of this many seconds.
type Limiter struct {
	most, seconds int
	recent        map[string][]int
}

func (l *Limiter) allow(user string, now int) bool {
	times := l.recent[user]
	for len(times) > 0 && times[0] <= now-l.seconds {
		times = times[1:] // out of the window for good
	}
	allowed := len(times) < l.most
	if allowed {
		times = append(times, now)
	}
	l.recent[user] = times
	return allowed
}

func main() {
	limiter := &Limiter{most: 3, seconds: 10, recent: map[string][]int{}}
	requests := []struct {
		now  int
		user string
	}{{0, "ana"}, {8, "ana"}, {9, "ana"}, {9, "ben"}, {11, "ana"}, {12, "ana"}, {18, "ana"}}
	for _, r := range requests {
		answer := map[bool]string{true: "yes", false: "no, wait"}[limiter.allow(r.user, r.now)]
		fmt.Printf("second %d, %s: %s\n", r.now, r.user, answer)
	}
}
```

</div>
</div>
{% endraw %}

```text
second 0, ana: yes
second 8, ana: yes
second 9, ana: yes
second 9, ben: yes
second 11, ana: yes
second 12, ana: no, wait
second 18, ana: yes
```

In second 12, there are three in the window: 8, 9 and 11. In second 18, the one from second 8 has just fallen out.

This is a window over **time**, and not over places. The same code answers "how many errors in the last five minutes?" in a monitoring system. With millions of users, one queue for each is too much. Then people count roughly, with two counters.

### The passage with all search words

*A search engine shows a piece of text below each result. Find the shortest passage in which all search words occur.*

This is a breathing window. It is "good" when every word is in it at least once. To notice that without going through all of them each time, count how many are still **missing**.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter

TEXT = """the garden is closed in winter . in spring the first roses open and the
old garden smells of roses and rain . winter comes back once and the roses wait"""


def shortest_passage(words: list[str], wanted: set[str]) -> list[str]:
    """The shortest stretch of words in which all wanted ones occur."""
    best, left, inside, missing = None, 0, Counter(), len(wanted)
    for right, word in enumerate(words):
        if word in wanted:
            inside[word] += 1
            missing -= inside[word] == 1
        while missing == 0:  # all are there: make it as short as possible
            if best is None or right - left < best[1] - best[0]:
                best = (left, right)
            if words[left] in wanted:
                inside[words[left]] -= 1
                missing += inside[words[left]] == 0
            left += 1
    return words[best[0] : best[1] + 1] if best else []


if __name__ == "__main__":
    for query in ("roses garden", "roses winter", "garden winter spring", "tulips"):
        passage = shortest_passage(TEXT.split(), set(query.split()))
        print(f"{query}: {' '.join(passage) or 'nothing'}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

const TEXT: &str = "the garden is closed in winter . in spring the first roses open and the
old garden smells of roses and rain . winter comes back once and the roses wait";

/// The shortest stretch of words in which all wanted ones occur.
fn shortest_passage<'a>(words: &'a [&'a str], wanted: &[&str]) -> &'a [&'a str] {
    let mut inside: HashMap<&str, usize> = wanted.iter().map(|word| (*word, 0)).collect();
    let (mut missing, mut left) = (inside.len(), 0);
    let mut best: &[&str] = &[];
    for (right, word) in words.iter().enumerate() {
        if let Some(count) = inside.get_mut(word) {
            missing -= usize::from(*count == 0);
            *count += 1;
        }
        while missing == 0 {
            // all are there: make it as short as possible
            if best.is_empty() || right - left + 1 < best.len() {
                best = &words[left..=right];
            }
            if let Some(count) = inside.get_mut(words[left]) {
                *count -= 1;
                missing += usize::from(*count == 0);
            }
            left += 1;
        }
    }
    best
}

fn main() {
    let words: Vec<&str> = TEXT.split_whitespace().collect();
    for query in [
        "roses garden",
        "roses winter",
        "garden winter spring",
        "tulips",
    ] {
        let wanted: Vec<&str> = query.split(' ').collect();
        let passage = shortest_passage(&words, &wanted).join(" ");
        println!(
            "{query}: {}",
            if passage.is_empty() {
                "nothing"
            } else {
                &passage
            }
        );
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
	"strings"
)

const text = `the garden is closed in winter . in spring the first roses open and the
old garden smells of roses and rain . winter comes back once and the roses wait`

// shortestPassage is the shortest stretch of words in which all wanted ones occur.
func shortestPassage(words, wanted []string) (best []string) {
	inside := map[string]int{}
	for _, word := range wanted {
		inside[word] = 0
	}
	left, missing := 0, len(inside)
	for right, word := range words {
		if count, ok := inside[word]; ok {
			inside[word]++
			if count == 0 {
				missing--
			}
		}
		for missing == 0 { // all are there: make it as short as possible
			if best == nil || right-left+1 < len(best) {
				best = words[left : right+1]
			}
			if count, ok := inside[words[left]]; ok {
				inside[words[left]]--
				if count == 1 {
					missing++
				}
			}
			left++
		}
	}
	return best
}

func main() {
	for _, query := range []string{"roses garden", "roses winter", "garden winter spring", "tulips"} {
		passage := shortestPassage(strings.Fields(text), strings.Fields(query))
		fmt.Printf("%s: %s\n", query, cmp.Or(strings.Join(passage, " "), "nothing"))
	}
}
```

</div>
</div>

```text
roses garden: garden smells of roses
roses winter: roses and rain . winter
garden winter spring: garden is closed in winter . in spring
tulips: nothing
```

`missing` only changes when a count goes from 0 to 1, or from 1 to 0. If a word is in the window twice, one of them may leave.

## Where it is used

- **Networks.** TCP sends only so much data as the other side can take: a window over the bytes.
- **Limits** for requests, and warnings about too many errors.
- **Weather and stock prices**: averages over the last 30 days.
- **Compression.** `gzip` looks for repetitions in the last 32 kilobytes.
- **Sound and pictures.** Filters combine each value with its neighbours.
- **Biology.** Stretches of a genome with especially many `G` and `C`.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Neighbours in a list, a text or in time.
- "The best stretch of length `k`", "the shortest that …", "the longest without …".
- What you carry along can be changed on both sides.
- Data that keeps arriving.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- The items do not have to be neighbours. That is a different question, often for [dynamic programming](/algorithms/dynamic-programming/).
- A breathing window with negative numbers.
- The sums of many different stretches, asked one after the other. [Prefix sums](/algorithms/lists/prefix-sums/).

</div>
</div>

## Drawbacks

- **It answers one question per pass.** For another width, begin again.
- **It goes wrong without a sound** if "more" does not always mean "more".
- **With decimal numbers, errors add up.** After a million additions and subtractions, the sum is slightly off. From time to time, compute it anew.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Sums of any stretches | [Prefix sums](/algorithms/lists/prefix-sums/) | One subtraction each. |
| Stretches with a given sum, negative values | Prefix sums and a hash table | Does not need "more is more". |
| The largest value in the window | [Monotonic deque](/algorithms/lists/monotonic-stack/) | Remembers who comes next. |
| The middle value in the window | Two [heaps](/data-structures/trees/heaps/) | For small and large values. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "in a row", "one after the other", "without a break" | Neighbours only. |
| "within ten minutes", "in the last seven days" | A width that is measured in time. |
| "the longest piece with at most …" | A window that grows and shrinks. |

**Change one sentence.** "You have 100 euros. How many books can you buy?" Take the cheapest first, wherever they stand. "How many books can you buy that stand *next to each other*?" Now it is one piece of the shelf, and that is a window.

**The question that decides.** If a piece is too much already, is every longer piece too much as well? With negative numbers, it is not, and then [prefix sums](/algorithms/lists/prefix-sums/) help.

**You have met this before.** On [Queue and Ring Buffer](/data-structures/lists/linked-list/circular-ring-buffer/), you have limited requests with a queue. The queue held exactly what the window holds here.

## Check yourself

<details class="check">
<summary>The sum of a window of width 5 is 40. The value 9 leaves, and 2 comes. What is the sum now?</summary>
<p>33.</p>
</details>

<details class="check">
<summary>How often does the inner loop run at most, all together, in a list of a million values?</summary>
<p>A million times. Each run removes one value for good.</p>
</details>

<details class="check">
<summary>You look for the longest stretch with at most 3 errors. When does the window shrink?</summary>
<p>When there are 4 errors in it. It moves up until one of them has fallen out. Afterwards, write down the length.</p>
</details>

<details class="check">
<summary>Why is a counter per minute not the same as a window of 60 seconds?</summary>
<p>At the change of the minute, the counter forgets everything. In the seconds around it, twice as much can get through.</p>
</details>

<details class="check">
<summary>All values are positive. Is there a stretch with a sum of exactly 100? Does the window work?</summary>
<p>Yes. If it is too much, shrink. If it is too little, grow. With positive values, you cannot jump over the right one.</p>
</details>

## Practice

The expected results are in brackets.

1. **The best average** of `k` neighbours. (for `1 12 -5 -6 50 3` with `k = 4` it is 12.75)
2. **At most two kinds of fruit.** The longest stretch with at most two different kinds. (In `a b c b b c a`, it is `b c b b c`, which is 5)
3. **Does it contain a mixed-up version?** Does a text contain the letters of `abc` side by side in any order? (`xaacbx` does, `abbc` does not)
4. **Turn zeros into ones.** You may turn at most `k` zeros. How long can a stretch of ones become? (For `1 1 0 0 1 1 1 0 1 1`, it is 6 with one zero, and 7 with two)
5. **How many stretches** have a product below 100? All values are positive. (In `10 5 2 6` there are 8. In `100` there is none.)
6. **Two equal ones nearby.** Are there two equal values at most `k` places apart? (In `1 2 3 1`: with `k = 3` yes, with `k = 2` no)
7. **Rainy days.** A list has a 1 for each rainy day and a 0 for each dry one: `1 0 0 1 0 1 1 0 0`. What is the shortest stretch with at least three rainy days? (4 days, `1 0 1 1`)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The largest sum, divided by <code>k</code> at the end.</p>
<p><strong>2.</strong> A counter for each kind. Remove a kind from the table when its count is 0. Shrink while there are more than two.</p>
<p><strong>3.</strong> A fixed width of 3. Compare the counts of the letters.</p>
<p><strong>4.</strong> The longest stretch with at most <code>k</code> zeros.</p>
<p><strong>5.</strong> For each right side, all beginnings from <code>left</code> on are good. So add the width each time. A single value of 100 or more leaves an empty window, and its width is 0.</p>
<p><strong>6.</strong> A set with the last <code>k</code> values.</p>
<p><strong>7.</strong> The number of rainy days is the sum of the list. So this is Build 2. When is the window good, and where do you write down its width?</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from collections import Counter


def best_average(values: list[float], k: int) -> float:  # 1.
    return largest_sum(values, k) / k


def two_kinds(fruit: str) -> int:  # 2. a counter for each kind
    inside, left, best = Counter(), 0, 0
    for right, kind in enumerate(fruit):
        inside[kind] += 1
        while len(inside) > 2:
            inside[fruit[left]] -= 1
            if inside[fruit[left]] == 0:
                # otherwise it would still count as a kind
                del inside[fruit[left]]
            left += 1
        best = max(best, right - left + 1)
    return best


def has_mix(text: str, letters: str) -> bool:  # 3. a fixed width
    width, wanted, inside = len(letters), Counter(letters), Counter()
    for right, letter in enumerate(text):
        inside[letter] += 1
        if right >= width:
            inside[text[right - width]] -= 1
        if inside == wanted:  # a Counter treats a count of 0 as missing
            return True
    return False


def turned_ones(bits: list[int], k: int) -> int:  # 4. at most k zeros inside
    zeros = left = best = 0
    for right, bit in enumerate(bits):
        zeros += bit == 0
        while zeros > k:
            zeros -= bits[left] == 0
            left += 1
        best = max(best, right - left + 1)
    return best


def products_below(values: list[int], limit: int) -> int:  # 5. add the width
    product, left, count = 1, 0, 0
    for right, value in enumerate(values):
        product *= value
        while left <= right and product >= limit:
            product //= values[left]
            left += 1
        count += right - left + 1  # one for each place where it can begin
    return count


def equal_nearby(values: list[int], k: int) -> bool:  # 6. the last k values
    inside: set[int] = set()
    for right, value in enumerate(values):
        if value in inside:
            return True
        inside.add(value)
        if right >= k:
            inside.remove(values[right - k])
    return False


def rainy(days: list[int], wanted: int) -> int | None:  # 7. it is Build 2
    return shortest_run(days, wanted)


if __name__ == "__main__":
    print(best_average([1, 12, -5, -6, 50, 3], 4), two_kinds("abcbbca"))
    print(has_mix("xaacbx", "abc"), has_mix("abbc", "abc"))
    bits = [1, 1, 0, 0, 1, 1, 1, 0, 1, 1]
    print(turned_ones(bits, 1), turned_ones(bits, 2))
    print(products_below([10, 5, 2, 6], 100), products_below([100], 100))
    print(equal_nearby([1, 2, 3, 1], 3), equal_nearby([1, 2, 3, 1], 2))
    print(rainy([1, 0, 0, 1, 0, 1, 1, 0, 0], 3))
```

</details>
