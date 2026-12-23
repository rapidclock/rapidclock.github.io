---
title: Counting and Radix Sort
description: Sort without comparing anything. If the values are small whole numbers, count them. If they are large, do it digit by digit, starting with the last one. That sounds backwards, and the reason why it works is worth knowing.
level: Intermediate
time: 40 min
prereqs:
  - /algorithms/searching/merge-sort/
next:
  - /algorithms/lists/two-pointers/
  - /algorithms/lists/prefix-sums/
---

## The problem

300,000 students took an exam, with 0 to 100 points. Sort the results.

[Merge sort](/algorithms/searching/merge-sort/) and [quicksort](/algorithms/searching/quicksort/) would need about 5 million comparisons. And we have seen that no method that compares can do much better.

But look at the data for a moment. There are only **101 different values**. A person would not compare anything here. They would make 101 piles: walk through the papers once, put each one on its pile, and pick the piles up in order. That is 300,000 steps, and it is done.

No comparison was needed, because the value itself says where it belongs. How far can this idea be taken?

## Building the idea

### Step 1: Count

If only the numbers matter, you do not even need piles. Go through once, and count how often each value occurs:

```text
    values:   4 1 3 4 0 1
    count:    0: 1    1: 2    2: 0    3: 1    4: 2
    sorted:   0  1 1  3  4 4
```

### Step 2: Take things along

Usually, there is something attached to the number: the name of the student. Then counting alone is not enough. We have to know **where each one goes**.

But the counts say exactly that. There is one 0. So the ones begin at place 1. There are two of them, so the threes begin at place 3, and so on. Add up what comes before:

```text
    value:          0  1  2  3  4
    count:          1  2  0  1  2
    begins at:      0  1  3  3  4
```

Now go through the items once more, **from front to back**. Put each one at the place for its value, and move that place on by one.

Two items with the same value end up in the order in which they came. So this method is **stable**. In a moment, everything will depend on that.

### Step 3: What if the values are large?

For numbers up to four billion, you would need four billion counters. That does not work.

But a large number consists of **digits**, and there are only ten of those. What if we sort by one digit at a time?

The obvious way is to begin with the first digit: make ten piles, sort each pile by the second digit, and so on. That gives ten piles, then a hundred, then a thousand. It can be done, but it is a lot to keep track of.

### Step 4: Begin at the back

There is a much simpler way, and at first it sounds wrong. Sort **everything** by the *last* digit. Then everything by the second to last. The first digit comes at the very end:

```text
    start:             170  045  075  090  802  024  002  066  175
    by last digit:     170  090  802  002  024  045  075  175  066
    by middle digit:   802  002  024  045  066  170  075  175  090
    by first digit:    002  024  045  066  075  090  170  175  802
```

Why does the last round not destroy what the earlier ones have done? Because it is stable. Take 170 and 175. In the last round, both have the digit 1, so they **stay in the order that they have**. And that order was made in the rounds before. Take 175 and 802. They differ in the first digit, so only that one counts, no matter what came before.

So for any two numbers, the **first digit in which they differ** decides. That is just what "smaller" means.

This is *radix sort*. It is older than computers. Machines for punched cards worked in this way: one column at a time, and the last column first.

### Step 5: Larger digits, fewer rounds

First, how do you get a single digit out of a number? Take 802, and its middle digit. Divide by 10, without the rest: that cuts the last digit off and leaves 80. Then take what is left over when you divide *that* by 10: the last digit of 80, which is 0. In code, that is `802 // 10 % 10`. For the first digit, it is `802 // 100 % 10`, which is 8.

Now nobody says that a digit has to be from 0 to 9. Do the same with **256** in place of 10, and there are 256 possible digits. 802 is 3 · 256 + 34. So in base 256 it has only two digits, a 3 and a 34. The nine numbers above need two rounds then, and not three. And every number below four billion has at most **four digits**. Four rounds, each with two passes: that is about ten steps per number, for any amount of numbers. With a comparison sort, a million numbers take about 20 comparisons each.

Why 256 and not 1,000? Because of the way a computer stores numbers. 256 is 2 to the power of 8, so a digit in base 256 is simply eight neighbouring [bits](/data-structures/foundations/binary-numbers/). They can be cut out without dividing: `v // 256 % 256` is the same as `v >> 8 & 255`. You will see that second form in most programs.

## What people get wrong

- **"It is `O(n)`, so it beats everything."** The number of rounds depends on the length of the numbers. And each round jumps to 256 different places in memory.
- **"Begin with the first digit."** With this method, that gives a wrong result. The most important one comes **last**.
- **"It does not matter how the piles are collected."** It does. If a single round is not stable, all rounds before it were for nothing.
- **"It works for all values."** You have to be able to cut them into digits. For negative numbers, you need a trick (exercise 3).
- **"Counting sort for ages from 0 to 120, and for ids up to a billion."** For the second one, almost all counters stay at zero, and yet you have to go through all of them.

## Try it yourself

{% include viz.html type="radix-sort" %}

1. Follow the first round. Where do 170 and 090 go, and who is at the bottom of the box?
2. In the last round, look at box 0. Its numbers come out sorted. Why?
3. Type `321 213 132 123 231 312`. After which round is it sorted?
4. Look at the number of comparisons at the end.

## Operations and their cost

`n` items, `k` possible keys, `d` digits.

| | Time | Extra memory | Stable |
| --- | --- | --- | --- |
| Only counting | `O(n + k)` | `k` | Does not matter |
| Counting sort with items | `O(n + k)` | `n + k` | Yes |
| Radix sort | `O(d · (n + k))` | `n + k` | Yes |
| Comparing | `O(n log n)` | | |

As a rule of thumb: count if `k` is not much larger than `n`. Use digits if the numbers are longer.

## Build it by hand

### Build 1: Sort by a key

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from typing import Callable


def by_key(items: list, key: Callable, keys: int) -> list:
    """Sorts by a key from 0 to keys - 1. Equal keys keep their order."""
    count = [0] * keys
    for item in items:
        count[key(item)] += 1
    place, total = [], 0  # place[k]: where the next item with key k goes
    for c in count:
        place.append(total)
        total += c
    out = [None] * len(items)
    for item in items:
        k = key(item)
        out[place[k]] = item
        place[k] += 1
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Sorts by a key from 0 to keys - 1. Equal keys keep their order.
fn by_key<T: Copy>(items: &[T], keys: usize, key: impl Fn(T) -> usize) -> Vec<T> {
    let mut place = vec![0; keys]; // place[k]: where the next item with key k goes
    for &item in items {
        place[key(item)] += 1;
    }
    let mut total = 0;
    for p in &mut place {
        total += std::mem::replace(p, total);
    }
    let mut out = items.to_vec();
    for &item in items {
        let p = &mut place[key(item)];
        out[*p] = item;
        *p += 1;
    }
    out
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// byKey sorts by a key from 0 to keys - 1. Equal keys keep their order.
func byKey[T any](items []T, keys int, key func(T) int) []T {
	place := make([]int, keys) // place[k]: where the next item with key k goes
	for _, item := range items {
		place[key(item)]++
	}
	total := 0
	for k, count := range place {
		place[k] = total
		total += count
	}
	out := make([]T, len(items))
	for _, item := range items {
		k := key(item)
		out[place[k]] = item
		place[k]++
	}
	return out
}
```

</div>
</div>

It has three parts: count, add up, and put in place. The function does not know what the items are. It only asks for their key.

### Build 2: Digit by digit

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def radix_sort(values: list[int], base: int) -> tuple[list[int], int]:
    """For whole numbers from 0 on. Also says how many rounds it took."""
    worth, rounds = 1, 0  # what the digit is worth: 1, 10, 100 and so on in base 10
    while worth <= max(values, default=0):
        values = by_key(values, lambda v: v // worth % base, base)
        worth, rounds = worth * base, rounds + 1
    return values, rounds
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// For whole numbers from 0 on. Also says how many rounds it took.
fn radix_sort(values: &[usize], base: usize) -> (Vec<usize>, usize) {
    let mut values = values.to_vec();
    let largest = values.iter().copied().max().unwrap_or(0);
    let (mut worth, mut rounds) = (1, 0); // what the digit is worth: 1, 10, 100 in base 10
    while largest > 0 {
        values = by_key(&values, base, |v| v / worth % base);
        rounds += 1;
        if largest / worth < base {
            break; // that was the first digit of the largest number
        }
        worth *= base;
    }
    (values, rounds)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// radixSort is for whole numbers from 0 on. Also says how many rounds it took.
func radixSort(values []int, base int) ([]int, int) {
	largest, rounds := 0, 0
	for _, v := range values {
		largest = max(largest, v)
	}
	// what the digit is worth: 1, 10, 100 and so on in base 10
	for worth := 1; largest > 0; worth *= base {
		values = byKey(values, base, func(v int) int { return v / worth % base })
		rounds++
		if largest/worth < base {
			break // that was the first digit of the largest number
		}
	}
	return values, rounds
}
```

</div>
</div>

`v // worth % base` is the digit, as in Step 5. The loop ends as soon as the largest number has no digits left. So small numbers take fewer rounds.

Rust and Go stop *before* they multiply `worth` once more. With a number close to the limit of 64 bits, the next place would not fit any more, and both programs would crash. In Python, whole numbers have no limit.

### Build 3: Words

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def sort_words(words: list[str]) -> list[str]:
    """Words made of a to z, of any length. A missing letter counts as 0."""

    def letter(word: str, i: int) -> int:
        return ord(word[i]) - 96 if i < len(word) else 0  # a is 1, and z is 26

    longest = max((len(word) for word in words), default=0)
    for i in range(longest - 1, -1, -1):  # the last letter first
        words = by_key(words, lambda word: letter(word, i), 27)
    return words
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Words made of a to z, of any length. A missing letter counts as 0.
fn sort_words<'a>(words: &[&'a str]) -> Vec<&'a str> {
    // a is 1, and z is 26
    let letter = |word: &str, i| word.as_bytes().get(i).map_or(0, |&b| b as usize - 96);
    let longest = words.iter().map(|word| word.len()).max().unwrap_or(0);
    let mut words = words.to_vec();
    for i in (0..longest).rev() {
        words = by_key(&words, 27, |word| letter(word, i)); // the last letter first
    }
    words
}

fn show(list: &[usize]) -> String {
    let words: Vec<_> = list.iter().map(usize::to_string).collect();
    words.join(" ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// sortWords: words made of a to z, of any length. A missing letter counts as 0.
func sortWords(words []string) []string {
	longest := 0
	for _, word := range words {
		longest = max(longest, len(word))
	}
	for i := longest - 1; i >= 0; i-- { // the last letter first
		words = byKey(words, 27, func(word string) int {
			if i >= len(word) {
				return 0
			}
			return int(word[i]) - 96 // a is 1, and z is 26
		})
	}
	return words
}

func show(list any) string { return strings.Trim(fmt.Sprint(list), "[]") }
```

</div>
</div>

Letters are digits, too. `ord` gives the number of a letter in the computer's own table, where `a` is 97. So `ord(…) - 96` makes 1 out of `a`, and 26 out of `z`. A word that is too short has "nothing" at that place, and nothing comes before `a`. That is why `to` is in front of `ton` in a dictionary.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
print(*by_key([4, 1, 3, 4, 0, 1], lambda v: v, 5))
print(*by_key(["b2", "a1", "b1", "a2"], lambda s: ord(s[0]) - ord("a"), 2))

numbers = [170, 45, 75, 90, 802, 24, 2, 66, 175]
for worth in (1, 10, 100):  # the three rounds of Step 4
    numbers = by_key(numbers, lambda v: v // worth % 10, 10)
    print(f"by the digit worth {worth}:", *numbers)
print(*sort_words(["tea", "to", "a", "ten", "team", "i", "in"]))

x, values = 1, []
for _ in range(50_000):
    x = x * 48271 % 2147483647  # looks random, and is the same every time
    values.append(x)
for base in (10, 256):
    in_order, rounds = radix_sort(values, base)
    assert in_order == sorted(values)
    print(f"50000 random numbers in base {base}: right, in {rounds} rounds")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
println!("{}", show(&by_key(&[4, 1, 3, 4, 0, 1], 5, |v| v)));
let first = |s: &str| (s.as_bytes()[0] - b'a') as usize;
println!("{}", by_key(&["b2", "a1", "b1", "a2"], 2, first).join(" "));

let mut numbers = vec![170, 45, 75, 90, 802, 24, 2, 66, 175];
for worth in [1, 10, 100] {
    numbers = by_key(&numbers, 10, |v| v / worth % 10); // the three rounds of Step 4
    println!("by the digit worth {worth}: {}", show(&numbers));
}
let words = ["tea", "to", "a", "ten", "team", "i", "in"];
println!("{}", sort_words(&words).join(" "));

let (mut x, mut values) = (1, Vec::new());
for _ in 0..50_000 {
    x = x * 48271 % 2147483647; // looks random, and is the same every time
    values.push(x);
}
let mut expected = values.clone();
expected.sort();
for base in [10, 256] {
    let (in_order, rounds) = radix_sort(&values, base);
    assert_eq!(in_order, expected);
    println!("50000 random numbers in base {base}: right, in {rounds} rounds");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
fmt.Println(show(byKey([]int{4, 1, 3, 4, 0, 1}, 5, func(v int) int { return v })))
first := func(s string) int { return int(s[0] - 'a') }
fmt.Println(show(byKey([]string{"b2", "a1", "b1", "a2"}, 2, first)))

numbers := []int{170, 45, 75, 90, 802, 24, 2, 66, 175}
for _, worth := range []int{1, 10, 100} { // the three rounds of Step 4
	numbers = byKey(numbers, 10, func(v int) int { return v / worth % 10 })
	fmt.Printf("by the digit worth %d: %s\n", worth, show(numbers))
}
fmt.Println(show(sortWords([]string{"tea", "to", "a", "ten", "team", "i", "in"})))

x := 1
var values []int
for range 50_000 {
	x = x * 48271 % 2147483647 // looks random, and is the same every time
	values = append(values, x)
}
expected := slices.Sorted(slices.Values(values))
for _, base := range []int{10, 256} {
	inOrder, rounds := radixSort(values, base)
	if !slices.Equal(inOrder, expected) {
		panic("not sorted")
	}
	fmt.Printf("50000 random numbers in base %d: right, in %d rounds\n", base, rounds)
}
```

</div>
</div>

```text
0 1 1 3 4 4
a1 a2 b2 b1
by the digit worth 1: 170 90 802 2 24 45 75 175 66
by the digit worth 10: 802 2 24 45 66 170 75 175 90
by the digit worth 100: 2 24 45 66 75 90 170 175 802
a i in tea team ten to
50000 random numbers in base 10: right, in 10 rounds
50000 random numbers in base 256: right, in 4 rounds
```

In the second line, only the first letter was the key. `b2` came before `b1`, and it still does. That is what stable means.

The next three lines are the table from Step 4, round by round. And at the end you can see what larger digits are good for: the same 50,000 numbers take ten rounds in base 10, and four in base 256.

**Break it on purpose.**

**Break 1: the most important letter first.** In `sort_words`, let `i` go forwards.

```text
a i in to tea ten team
```

Now the *last* place counts most. `team` is at the end, because it is the only word with a fourth letter. `to` comes before `tea`, because it has no third one.

**Break 2: fill each box from the back.** That is a tiny change: start at the end of each area, and count down.

```text
0 1 1 3 4 4
a2 a1 b1 b2
by the digit worth 1: 90 170 2 802 24 175 75 45 66
by the digit worth 10: 802 2 24 45 66 75 175 170 90
by the digit worth 100: 90 75 66 45 24 2 170 175 802
a in i to team tea ten
```

The first line is still right, since one 4 looks like the other. In the second one, `b1` and `b2` have changed places. And the numbers and words are wrong at the end. Each round turns round what the one before has done.

**Break 3: count twice with different keys.** Suppose `key` gives another value in the second pass than in the first, for example because it depends on the time. Then two items can be sent to the same place. The second one overwrites the first, and somewhere else a place stays empty. Or a place lies outside the list, and the program stops. The key must depend only on the item.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from typing import Callable


def by_key(items: list, key: Callable, keys: int) -> list:
    """Sorts by a key from 0 to keys - 1. Equal keys keep their order."""
    count = [0] * keys
    for item in items:
        count[key(item)] += 1
    place, total = [], 0  # place[k]: where the next item with key k goes
    for c in count:
        place.append(total)
        total += c
    out = [None] * len(items)
    for item in items:
        k = key(item)
        out[place[k]] = item
        place[k] += 1
    return out


def radix_sort(values: list[int], base: int) -> tuple[list[int], int]:
    """For whole numbers from 0 on. Also says how many rounds it took."""
    worth, rounds = 1, 0  # what the digit is worth: 1, 10, 100 and so on in base 10
    while worth <= max(values, default=0):
        values = by_key(values, lambda v: v // worth % base, base)
        worth, rounds = worth * base, rounds + 1
    return values, rounds


def sort_words(words: list[str]) -> list[str]:
    """Words made of a to z, of any length. A missing letter counts as 0."""

    def letter(word: str, i: int) -> int:
        return ord(word[i]) - 96 if i < len(word) else 0  # a is 1, and z is 26

    longest = max((len(word) for word in words), default=0)
    for i in range(longest - 1, -1, -1):  # the last letter first
        words = by_key(words, lambda word: letter(word, i), 27)
    return words


if __name__ == "__main__":
    print(*by_key([4, 1, 3, 4, 0, 1], lambda v: v, 5))
    print(*by_key(["b2", "a1", "b1", "a2"], lambda s: ord(s[0]) - ord("a"), 2))

    numbers = [170, 45, 75, 90, 802, 24, 2, 66, 175]
    for worth in (1, 10, 100):  # the three rounds of Step 4
        numbers = by_key(numbers, lambda v: v // worth % 10, 10)
        print(f"by the digit worth {worth}:", *numbers)
    print(*sort_words(["tea", "to", "a", "ten", "team", "i", "in"]))

    x, values = 1, []
    for _ in range(50_000):
        x = x * 48271 % 2147483647  # looks random, and is the same every time
        values.append(x)
    for base in (10, 256):
        in_order, rounds = radix_sort(values, base)
        assert in_order == sorted(values)
        print(f"50000 random numbers in base {base}: right, in {rounds} rounds")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Sorts by a key from 0 to keys - 1. Equal keys keep their order.
fn by_key<T: Copy>(items: &[T], keys: usize, key: impl Fn(T) -> usize) -> Vec<T> {
    let mut place = vec![0; keys]; // place[k]: where the next item with key k goes
    for &item in items {
        place[key(item)] += 1;
    }
    let mut total = 0;
    for p in &mut place {
        total += std::mem::replace(p, total);
    }
    let mut out = items.to_vec();
    for &item in items {
        let p = &mut place[key(item)];
        out[*p] = item;
        *p += 1;
    }
    out
}

/// For whole numbers from 0 on. Also says how many rounds it took.
fn radix_sort(values: &[usize], base: usize) -> (Vec<usize>, usize) {
    let mut values = values.to_vec();
    let largest = values.iter().copied().max().unwrap_or(0);
    let (mut worth, mut rounds) = (1, 0); // what the digit is worth: 1, 10, 100 in base 10
    while largest > 0 {
        values = by_key(&values, base, |v| v / worth % base);
        rounds += 1;
        if largest / worth < base {
            break; // that was the first digit of the largest number
        }
        worth *= base;
    }
    (values, rounds)
}

/// Words made of a to z, of any length. A missing letter counts as 0.
fn sort_words<'a>(words: &[&'a str]) -> Vec<&'a str> {
    // a is 1, and z is 26
    let letter = |word: &str, i| word.as_bytes().get(i).map_or(0, |&b| b as usize - 96);
    let longest = words.iter().map(|word| word.len()).max().unwrap_or(0);
    let mut words = words.to_vec();
    for i in (0..longest).rev() {
        words = by_key(&words, 27, |word| letter(word, i)); // the last letter first
    }
    words
}

fn show(list: &[usize]) -> String {
    let words: Vec<_> = list.iter().map(usize::to_string).collect();
    words.join(" ")
}

fn main() {
    println!("{}", show(&by_key(&[4, 1, 3, 4, 0, 1], 5, |v| v)));
    let first = |s: &str| (s.as_bytes()[0] - b'a') as usize;
    println!("{}", by_key(&["b2", "a1", "b1", "a2"], 2, first).join(" "));

    let mut numbers = vec![170, 45, 75, 90, 802, 24, 2, 66, 175];
    for worth in [1, 10, 100] {
        numbers = by_key(&numbers, 10, |v| v / worth % 10); // the three rounds of Step 4
        println!("by the digit worth {worth}: {}", show(&numbers));
    }
    let words = ["tea", "to", "a", "ten", "team", "i", "in"];
    println!("{}", sort_words(&words).join(" "));

    let (mut x, mut values) = (1, Vec::new());
    for _ in 0..50_000 {
        x = x * 48271 % 2147483647; // looks random, and is the same every time
        values.push(x);
    }
    let mut expected = values.clone();
    expected.sort();
    for base in [10, 256] {
        let (in_order, rounds) = radix_sort(&values, base);
        assert_eq!(in_order, expected);
        println!("50000 random numbers in base {base}: right, in {rounds} rounds");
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
	"strings"
)

// byKey sorts by a key from 0 to keys - 1. Equal keys keep their order.
func byKey[T any](items []T, keys int, key func(T) int) []T {
	place := make([]int, keys) // place[k]: where the next item with key k goes
	for _, item := range items {
		place[key(item)]++
	}
	total := 0
	for k, count := range place {
		place[k] = total
		total += count
	}
	out := make([]T, len(items))
	for _, item := range items {
		k := key(item)
		out[place[k]] = item
		place[k]++
	}
	return out
}

// radixSort is for whole numbers from 0 on. Also says how many rounds it took.
func radixSort(values []int, base int) ([]int, int) {
	largest, rounds := 0, 0
	for _, v := range values {
		largest = max(largest, v)
	}
	// what the digit is worth: 1, 10, 100 and so on in base 10
	for worth := 1; largest > 0; worth *= base {
		values = byKey(values, base, func(v int) int { return v / worth % base })
		rounds++
		if largest/worth < base {
			break // that was the first digit of the largest number
		}
	}
	return values, rounds
}

// sortWords: words made of a to z, of any length. A missing letter counts as 0.
func sortWords(words []string) []string {
	longest := 0
	for _, word := range words {
		longest = max(longest, len(word))
	}
	for i := longest - 1; i >= 0; i-- { // the last letter first
		words = byKey(words, 27, func(word string) int {
			if i >= len(word) {
				return 0
			}
			return int(word[i]) - 96 // a is 1, and z is 26
		})
	}
	return words
}

func show(list any) string { return strings.Trim(fmt.Sprint(list), "[]") }

func main() {
	fmt.Println(show(byKey([]int{4, 1, 3, 4, 0, 1}, 5, func(v int) int { return v })))
	first := func(s string) int { return int(s[0] - 'a') }
	fmt.Println(show(byKey([]string{"b2", "a1", "b1", "a2"}, 2, first)))

	numbers := []int{170, 45, 75, 90, 802, 24, 2, 66, 175}
	for _, worth := range []int{1, 10, 100} { // the three rounds of Step 4
		numbers = byKey(numbers, 10, func(v int) int { return v / worth % 10 })
		fmt.Printf("by the digit worth %d: %s\n", worth, show(numbers))
	}
	fmt.Println(show(sortWords([]string{"tea", "to", "a", "ten", "team", "i", "in"})))

	x := 1
	var values []int
	for range 50_000 {
		x = x * 48271 % 2147483647 // looks random, and is the same every time
		values = append(values, x)
	}
	expected := slices.Sorted(slices.Values(values))
	for _, base := range []int{10, 256} {
		inOrder, rounds := radixSort(values, base)
		if !slices.Equal(inOrder, expected) {
			panic("not sorted")
		}
		fmt.Printf("50000 random numbers in base %d: right, in %d rounds\n", base, rounds)
	}
}
```

</div>
</div>

## In your standard library

None of the three has it. But the parts are there:

- **Python**: `collections.Counter` counts. A stable `sorted` with a good key is usually faster than a radix sort that you write in Python.
- **Rust**: the packages `rdst` and `radsort`.
- **Go**: write the twenty lines from above.

It pays off for millions of numbers. Below about ten thousand, the sort in your library is faster, whatever the theory says.

## Put it to work

### Which place did I get?

*For each of 300,000 students, say how many had more points.*

Sorting would work. But we do not need the sorted list. We only need the **counts**, added up from the top.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def ranks(points: list[int], most: int = 100) -> list[int]:
    """For each student: 1 + how many had more points."""
    count = [0] * (most + 1)
    for p in points:
        count[p] += 1
    better, rank_of = 0, [0] * (most + 1)
    for p in range(most, -1, -1):
        rank_of[p] = better + 1
        better += count[p]
    return [rank_of[p] for p in points]


if __name__ == "__main__":
    names = ["ana", "ben", "cy", "dee", "eli"]
    for name, rank in zip(names, ranks([81, 95, 81, 40, 77])):
        print(name, "is number", rank)
    x, points = 1, []
    for _ in range(300_000):
        x = x * 48271 % 2147483647
        points.append(x % 101)
    print("81 points among 300000 students: number", ranks(points + [81])[-1])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// For each student: 1 + how many had more points.
fn ranks(points: &[usize], most: usize) -> Vec<usize> {
    let mut count = vec![0; most + 1];
    for &p in points {
        count[p] += 1;
    }
    let (mut better, mut rank_of) = (0, vec![0; most + 1]);
    for p in (0..=most).rev() {
        rank_of[p] = better + 1;
        better += count[p];
    }
    points.iter().map(|&p| rank_of[p]).collect()
}

fn main() {
    let names = ["ana", "ben", "cy", "dee", "eli"];
    for (name, rank) in names.iter().zip(ranks(&[81, 95, 81, 40, 77], 100)) {
        println!("{name} is number {rank}");
    }
    let (mut x, mut points) = (1u64, Vec::new());
    for _ in 0..300_000 {
        x = x * 48271 % 2147483647;
        points.push((x % 101) as usize);
    }
    points.push(81);
    let rank = ranks(&points, 100)[300_000];
    println!("81 points among 300000 students: number {rank}");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// ranks: for each student, 1 + how many had more points.
func ranks(points []int, most int) []int {
	count, rankOf := make([]int, most+1), make([]int, most+1)
	for _, p := range points {
		count[p]++
	}
	better := 0
	for p := most; p >= 0; p-- {
		rankOf[p] = better + 1
		better += count[p]
	}
	out := make([]int, len(points))
	for i, p := range points {
		out[i] = rankOf[p]
	}
	return out
}

func main() {
	names := []string{"ana", "ben", "cy", "dee", "eli"}
	for i, rank := range ranks([]int{81, 95, 81, 40, 77}, 100) {
		fmt.Println(names[i], "is number", rank)
	}
	x := 1
	var points []int
	for range 300_000 {
		x = x * 48271 % 2147483647
		points = append(points, x%101)
	}
	all := ranks(append(points, 81), 100)
	fmt.Println("81 points among 300000 students: number", all[len(all)-1])
}
```

</div>
</div>

```text
ana is number 2
ben is number 1
cy is number 2
dee is number 5
eli is number 4
81 points among 300000 students: number 56377
```

Ana and Cy have the same number of points and share the second place. The next one is number 4, as in sports.

This is worth remembering: often you do not need the order. You only need **how many come before me**. If the points change all the time, a [Fenwick tree](/data-structures/trees/fenwick-tree/) keeps the same sums up to date.

### Sort dates

*Dates are written as day/month/year. Sort them.*

As text, that goes wrong: `03/01/1969` would come after `01/12/1987`. The parts are in the wrong order of importance. So sort three times, with the **least important part first**: by day, by month, and by year.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from typing import Callable


def by_key(items: list[str], key: Callable[[str], int], keys: int) -> list[str]:
    boxes: list[list[str]] = [[] for _ in range(keys)]
    for item in items:
        boxes[key(item)].append(item)
    return [item for box in boxes for item in box]


def sort_dates(dates: list[str]) -> list[str]:
    """Written as day/month/year. The least important part comes first."""
    dates = by_key(dates, lambda d: int(d[0:2]), 32)
    dates = by_key(dates, lambda d: int(d[3:5]), 13)
    return by_key(dates, lambda d: int(d[6:]) - 1900, 200)


if __name__ == "__main__":
    dates = ["24/12/1987", "03/05/2001", "01/12/1987", "30/04/2001", "03/01/1969"]
    print(*sort_dates(dates))
    print(*sorted(dates), "(as text)")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn by_key<'a>(items: &[&'a str], keys: usize, key: impl Fn(&str) -> usize) -> Vec<&'a str> {
    let mut boxes = vec![Vec::new(); keys];
    for item in items {
        boxes[key(item)].push(*item);
    }
    boxes.concat()
}

/// Written as day/month/year. The least important part comes first.
fn sort_dates<'a>(dates: &[&'a str]) -> Vec<&'a str> {
    let number = |text: &str| text.parse::<usize>().unwrap();
    let dates = by_key(dates, 32, |d| number(&d[0..2]));
    let dates = by_key(&dates, 13, |d| number(&d[3..5]));
    by_key(&dates, 200, |d| number(&d[6..]) - 1900)
}

fn main() {
    let mut dates = [
        "24/12/1987",
        "03/05/2001",
        "01/12/1987",
        "30/04/2001",
        "03/01/1969",
    ];
    println!("{}", sort_dates(&dates).join(" "));
    dates.sort();
    println!("{} (as text)", dates.join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
	"strconv"
	"strings"
)

func byKey(items []string, keys int, key func(string) int) []string {
	boxes := make([][]string, keys)
	for _, item := range items {
		k := key(item)
		boxes[k] = append(boxes[k], item)
	}
	return slices.Concat(boxes...)
}

func number(text string) int {
	n, _ := strconv.Atoi(text)
	return n
}

// sortDates: written as day/month/year. The least important part comes first.
func sortDates(dates []string) []string {
	dates = byKey(dates, 32, func(d string) int { return number(d[0:2]) })
	dates = byKey(dates, 13, func(d string) int { return number(d[3:5]) })
	return byKey(dates, 200, func(d string) int { return number(d[6:]) - 1900 })
}

func main() {
	dates := []string{"24/12/1987", "03/05/2001", "01/12/1987", "30/04/2001", "03/01/1969"}
	fmt.Println(strings.Join(sortDates(dates), " "))
	slices.Sort(dates)
	fmt.Println(strings.Join(dates, " "), "(as text)")
}
```

</div>
</div>

```text
03/01/1969 01/12/1987 24/12/1987 30/04/2001 03/05/2001
01/12/1987 03/01/1969 03/05/2001 24/12/1987 30/04/2001 (as text)
```

This version uses lists as boxes in place of counters. That is easier to read, and needs a bit more memory.

You can use the same trick with any stable sort, and without counting anything: in a spreadsheet, sort by first name and then by surname.

## Where it is used

- **Graphics cards.** Radix sort is the usual way to sort there, since it needs no decisions.
- **Databases** that process whole columns of numbers.
- **Suffix arrays**, which are used to search in genomes.
- **Pictures.** The histogram of the brightness has 256 counters. From it, you get the contrast and the median.
- **Mail sorting machines** and punched cards, digit by digit.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Whole numbers from a small range: ages, points, brightness, categories.
- Millions of whole numbers with a fixed length.
- You only need counts or ranks.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Few items. The library is faster.
- Items that can only be compared, such as "which film is better?".
- Long texts of very different lengths.
- Memory is short.

</div>
</div>

## Drawbacks

- **It depends on the data.** One value of a billion among ages, and counting sort fails.
- **It jumps through memory.** Each of the 256 boxes is somewhere else. With too many boxes at once, that becomes slower than comparing.
- **It needs a second array.**

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Anything that can be compared | The sort in your library | Works always. |
| Partly sorted | [Merge sort](/algorithms/searching/merge-sort/) | Radix sort does not notice. |
| No second array | [Quicksort](/algorithms/searching/quicksort/) | Swaps in place. |
| Ranks while values change | [Fenwick tree](/data-structures/trees/fenwick-tree/) | Counting anew each time is wasteful. |
| Many words with common beginnings | [Trie](/data-structures/trees/trie/) | Reads every beginning only once. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "by age", "by grade", "points from 0 to 100" | Few different values, however many items. |
| "how many have each value?" | Count, and do not compare. |
| "a hundred million numbers with nine digits" | Each digit is one pass. |

**Change one sentence.** "Sort a million people by *age*." There are about 120 boxes, so count. "Sort them by *income*, to the cent." There would be millions of boxes for a million people, most of them empty. Call `sort`.

**The question that decides.** Could I prepare a box for *every possible* value? Then nobody has to be compared.

## Check yourself

<details class="check">
<summary>The counts for 0 to 3 are 2, 0, 5, 1. At which places are the values 2?</summary>
<p>At places 2 to 6. In front of them are the two zeros.</p>
</details>

<details class="check">
<summary>Why does radix sort not break the rule that sorting needs <code>n log n</code> comparisons?</summary>
<p>The rule is about methods that <em>compare</em>. This one looks into the numbers. It uses more information.</p>
</details>

<details class="check">
<summary>How many rounds are needed for numbers with 64 bits, with 8 bits per round? And with 16?</summary>
<p>8 and 4. With 16 bits, each round has 65,536 boxes, though.</p>
</details>

<details class="check">
<summary>After the second of three rounds, how are the numbers sorted?</summary>
<p>By their last two digits, as if the first one did not exist.</p>
</details>

<details class="check">
<summary>A list has a thousand values between 0 and a billion. Count, use digits, or compare?</summary>
<p>Compare. For a thousand values, nothing else is worth the trouble.</p>
</details>

## Practice

The expected results are in brackets.

1. **Is it an anagram?** Do two words have the same letters? (`listen` and `silent` do. `aab` and `abb` do not)
2. **As many papers as citations.** In a list of publications with their numbers of citations, find the largest `h` such that `h` of them have at least `h` citations. In one pass, without sorting. (For `3 0 6 1 5` it is 3, and for `10 10` it is 2)
3. **Negative numbers.** Make `radix_sort` work for them. (`5 -3 12 -40 0` becomes `-40 -3 0 5 12`)
4. **Sort by how often** a letter occurs in a text, the most frequent first. (`mississippi` gives i 4, s 4, p 2, m 1. With equal counts, the alphabet decides.)
5. **First digit first.** Write the version from Step 3, with a call for each box. When can it stop early? (For `banana band ant bandana ant be`, it reads 21 letters. There are 25.)
6. **The largest gap.** Find the largest distance between two neighbours in the sorted order, in `O(n)`. (For `3 6 9 1` it is 3, and for `1 10000000` it is 9,999,999)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> 26 counters. One word counts up, and the other counts down.</p>
<p><strong>2.</strong> More than <code>n</code> citations count as <code>n</code>. Then go through the counters from the top and add up.</p>
<p><strong>3.</strong> Add a number to all of them so that none is negative, and subtract it at the end.</p>
<p><strong>4.</strong> Count the letters. Then use the counts as keys. No count is larger than the length of the text.</p>
<p><strong>5.</strong> A box with one item or none is finished. For words, that means it only reads as many letters as are needed to tell them apart. A box is also finished when no letters are left. Otherwise two equal words would go on for ever.</p>
<p><strong>6.</strong> <code>radix_sort</code>, and then one look at all neighbours. There is also a way without sorting. The <code>n − 1</code> gaps add up to the largest value minus the smallest, so the largest gap is at least the average one. Make boxes of exactly that width. Two values in the same box are closer together than that. So the largest gap always leads from one box to the next one that is not empty, and it is enough to know the smallest and the largest value of each box. Give the largest value of all a box of its own.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def anagram(a: str, b: str) -> bool:  # 1. one counts up, the other counts down
    count = [0] * 26
    for word, step in ((a, 1), (b, -1)):
        for letter in word:
            count[ord(letter) - ord("a")] += step
    return not any(count)


def h_index(citations: list[int]) -> int:  # 2. from the top
    n = len(citations)
    count = [0] * (n + 1)
    for c in citations:
        count[min(c, n)] += 1
    papers = 0
    for h in range(n, -1, -1):
        papers += count[h]  # so many have at least h
        if papers >= h:
            return h
    return 0


def sort_any(values: list[int]) -> list[int]:  # 3. push all of them above zero
    lowest = min(values, default=0)
    values, _ = radix_sort([value - lowest for value in values], 256)
    return [value + lowest for value in values]


# 4. sort twice, and stably
def by_frequency(text: str) -> list[tuple[str, int]]:
    count: dict[str, int] = {}
    for letter in text:
        count[letter] = count.get(letter, 0) + 1
    letters = by_key(list(count), lambda letter: ord(letter), 256)
    most = len(text)
    letters = by_key(letters, lambda letter: most - count[letter], most + 1)
    return [(letter, count[letter]) for letter in letters]


reads = 0


def first_letter_first(words: list[str], i: int = 0) -> list[str]:  # 5.
    """All of these words have the same first i letters."""
    global reads
    if len(words) <= 1:
        return words  # nobody to tell apart
    boxes: list[list[str]] = [[] for _ in range(27)]
    for word in words:
        if i < len(word):
            reads += 1
            boxes[ord(word[i]) - 96].append(word)
        else:
            boxes[0].append(word)  # it ends here, so it comes first
    out = boxes[0]  # these are all equal, and finished
    for box in boxes[1:]:
        out += first_letter_first(box, i + 1)
    return out


# 6. a box as wide as the average gap
def largest_gap(values: list[int]) -> int:
    low, high = min(values), max(values)
    if low == high:
        return 0
    width = max((high - low) // (len(values) - 1), 1)
    boxes: dict[int, tuple[int, int]] = {}  # number -> (smallest, largest)
    for value in values:
        box = (value - low) // width
        a, b = boxes.get(box, (value, value))
        boxes[box] = min(a, value), max(b, value)
    best, end = 0, low
    for box in range((high - low) // width + 1):
        if box in boxes:
            a, b = boxes[box]
            best, end = max(best, a - end), b
    return best


if __name__ == "__main__":
    print(anagram("listen", "silent"), anagram("aab", "abb"))
    print(h_index([3, 0, 6, 1, 5]), h_index([10, 10]))
    print(sort_any([5, -3, 12, -40, 0]))
    print(by_frequency("mississippi"))
    words = "banana band ant bandana ant be".split()
    print(first_letter_first(words), "with", reads, "letters")
    print(largest_gap([3, 6, 9, 1]), largest_gap([1, 10_000_000]))
```

</details>
