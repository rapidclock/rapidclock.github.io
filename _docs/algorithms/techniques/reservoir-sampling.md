---
title: Reservoir Sampling and Shuffling
description: Choose three lines at random from a file that you can read only once and whose length you do not know. It takes three boxes and a dice, and the reason why it is fair fits into two sentences. The same idea shuffles a deck of cards correctly.
level: Intermediate
time: 35 min
prereqs:
  - /data-structures/foundations/dynamic-array/
next:
  - /data-structures/hashing/bloom-filter/
  - /algorithms/searching/quicksort/
---

## The problem

A server writes millions of lines into its log every day. You want to look at **three** of them, chosen at random, to get an impression.

If you had all the lines in a list, that would be easy: draw three random numbers. But the lines come by one after the other, and nobody knows how many there will be. Storing all of them takes too much memory. And if you decide too early, you only see lines from the morning.

At any moment, somebody can ask: "What are your three lines?" And then every line so far must have had **the same chance**.

It sounds as if you had to know the future. You do not.

## Building the idea

### Step 1: Keep only one

Begin with a single box.

- Line 1 comes. Put it into the box. It is the only one, so that is fair.
- Line 2 comes. Throw a coin: with a chance of 1 in 2, it replaces line 1. Now both have a chance of one half.
- Line 3 comes. It should end up with a chance of 1 in 3. So take it with a chance of 1 in 3.

And what about the first two? Imagine that you do all this 600 times. After line 2, line 1 is in the box in 300 of these runs. Then line 3 comes, and throws it out in one third of them. In 200 runs, it stays. 200 of 600 is 1 in 3, the same as line 3!

Written as a calculation: line 1 had one half, and two thirds of that are left. `½ × ⅔ = ⅓`. If something has to go well *twice*, you multiply the chances.

The rule: **line number `n` is taken with a chance of 1 in `n`.**

### Step 2: Why it always works

Say after `n − 1` lines, everything was fair: each had a chance of `1/(n−1)`. Line `n` comes. The one in the box survives with a chance of `(n−1)/n`. Multiply them:

```text
      1       n − 1       1
    ───── ×  ─────── =   ───
    n − 1       n         n
```

The later a line comes, the less likely it is to get in. But the earlier a line comes, the more often it has to survive. **Both effects cancel out exactly.**

### Step 3: Three boxes

With `k` boxes, the first `k` lines go in without any question. After that, line `n` is taken with a chance of `k` in `n`, and it takes a random box.

Is that fair to those who are already in a box? A line is only thrown out if its **own** box is hit, and that is one number out of `n`. So it stays with `n − 1` in `n`, exactly as in Step 2.

Both can be decided with one roll. Roll a number from 0 to `n − 1`. If it is below `k`, then it is also the number of the box:

```text
    line 10, three boxes: roll 0 to 9
    0, 1, 2      →  into this box
    3 to 9       →  gone
```

### Step 4: Shuffling

How do you shuffle cards so that each order is equally likely?

Choose one of **all** cards at random, and put it at the last place. Choose one of the **remaining** ones for the place before it. And so on. For 52 cards, there are 52 possibilities, then 51, then 50. That makes `52 × 51 × 50 × …`, and that is exactly the number of all orders. Each one comes up in exactly one way.

This is the *Fisher-Yates shuffle*. It works in place: exchange the chosen card with the one at the last place.

### Step 5: Nearly right is wrong

A mistake that has been made countless times: for each place, choose **any** card, and exchange them. It sounds even more random. But for three cards, there are now `3 × 3 × 3 = 27` equally likely runs, for 6 orders. 27 cannot be divided by 6. So some orders *must* come up more often than others.

Randomness is treacherous because every single result looks fine. You only notice it when you count.

## What people get wrong

- **"I keep each line with a chance of 1 in 100."** Then you do not know how many you will get. And from 50 lines, probably none.
- **"I take every 1,000th line."** If something happens every 1,000 lines, you see it always or never.
- **"A chance of one half is fair."** That favours the last ones very much. Try it in the visual.
- **"Sort with a random comparison."** `sort(() => random() - 0.5)` is well known and wrong. The sorting relies on answers that do not contradict each other.
- **"For passwords and lotteries, `random` is enough."** It can be predicted. For that, there is `secrets` in Python and `crypto/rand` in Go.

## Try it yourself

{% include viz.html type="reservoir-sampling" %}

1. Run it a few times. How does the chance for the next item change?
2. Press **Repeat 1,000 times**. Is any item better off?
3. Set the rule to **Always throw a coin**, and repeat. Which items win, and which one loses?
4. Try it with 1 box and 5 items. Work out the chance of item 2 on paper.

## Operations and their cost

| | Time | Memory |
| --- | --- | --- |
| Store everything, then draw | `O(n)` | `O(n)` |
| Reservoir of `k` | `O(1)` for each item | `O(k)`, however long it takes |
| Shuffle `n` cards | `O(n)` | None |
| With weights | `O(log k)` for each item | `O(k)` |

From a billion lines, a reservoir of three takes a new line only about 60 times. So with a trick, you can even compute how many lines to *skip*.

## Build it by hand

### Build 1: One box

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Iterable


class Dice:
    """A small generator, so that all three languages roll the same numbers."""

    def __init__(self) -> None:
        self.x = 2026

    def roll(self, sides: int) -> int:  # from 0 to sides - 1
        self.x = self.x * 48271 % 2147483647
        return self.x % sides


def pick_one(stream: Iterable[int], dice: Dice) -> int | None:
    kept = None
    for seen, item in enumerate(stream, start=1):
        if dice.roll(seen) == 0:  # with a chance of 1 in "seen"
            kept = item
    return kept
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// A small generator, so that all three languages roll the same numbers.
struct Dice(u64);

impl Dice {
    fn roll(&mut self, sides: usize) -> usize {
        self.0 = self.0 * 48271 % 2147483647; // from 0 to sides - 1
        self.0 as usize % sides
    }
}

fn pick_one<T>(stream: impl Iterator<Item = T>, dice: &mut Dice) -> Option<T> {
    let mut kept = None;
    for (seen, item) in (1..).zip(stream) {
        if dice.roll(seen) == 0 {
            kept = Some(item); // with a chance of 1 in "seen"
        }
    }
    kept
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Dice is a small generator, so that all three languages roll the same numbers.
type Dice struct{ x int }

// Roll gives a number from 0 to sides - 1.
func (d *Dice) Roll(sides int) int {
	d.x = d.x * 48271 % 2147483647
	return d.x % sides
}

func pickOne[T any](stream iter.Seq[T], dice *Dice) (kept T) {
	seen := 0
	for item := range stream {
		seen++
		if dice.Roll(seen) == 0 { // with a chance of 1 in "seen"
			kept = item
		}
	}
	return kept
}
```

</div>
</div>

`Dice` stands in for the random numbers of your language. `dice.roll(6)` gives a number from 0 to 5, just like `random.randrange(6)` in Python. It always rolls the same row of numbers, so you can compare your results with the ones below.

### Build 2: Several boxes

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def pick(stream: Iterable[int], size: int, dice: Dice) -> list[int]:
    kept: list[int] = []
    for seen, item in enumerate(stream, start=1):
        if len(kept) < size:
            kept.append(item)
        elif (place := dice.roll(seen)) < size:  # with a chance of size in "seen"
            kept[place] = item
    return kept
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn pick<T>(stream: impl Iterator<Item = T>, size: usize, dice: &mut Dice) -> Vec<T> {
    let mut kept = Vec::with_capacity(size);
    for (seen, item) in (1..).zip(stream) {
        if kept.len() < size {
            kept.push(item);
            continue;
        }
        let place = dice.roll(seen);
        if place < size {
            kept[place] = item; // with a chance of size in "seen"
        }
    }
    kept
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func pick[T any](stream iter.Seq[T], size int, dice *Dice) (kept []T) {
	seen := 0
	for item := range stream {
		seen++
		if len(kept) < size {
			kept = append(kept, item)
		} else if place := dice.Roll(seen); place < size { // with a chance of size in "seen"
			kept[place] = item
		}
	}
	return kept
}
```

</div>
</div>

### Build 3: Shuffle

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def shuffle(cards: list[str], dice: Dice) -> None:
    for last in range(len(cards) - 1, 0, -1):
        other = dice.roll(last + 1)  # among those that have no place yet, itself included
        cards[last], cards[other] = cards[other], cards[last]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn shuffle<T>(cards: &mut [T], dice: &mut Dice) {
    for last in (1..cards.len()).rev() {
        let other = dice.roll(last + 1); // among those that have no place yet, itself included
        cards.swap(last, other);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func shuffle[T any](cards []T, dice *Dice) {
	for last := len(cards) - 1; last > 0; last-- {
		other := dice.Roll(last + 1) // among those that have no place yet, itself included
		cards[last], cards[other] = cards[other], cards[last]
	}
}

// numbers from first up to last.
func numbers(first, last int) iter.Seq[int] {
	return func(yield func(int) bool) {
		for n := first; n <= last && yield(n); n++ {
		}
	}
}
```

</div>
</div>

"Itself included" is important. A card must be allowed to stay where it is.

### Check it

You cannot check randomness with one example. Repeat it 100,000 times, and count.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
dice = Dice()
print("one of 1 to 1000:", pick_one(range(1, 1001), dice))
print("three of 1 to 1000:", *pick(range(1, 1001), 3, dice))

counts = [0] * 10
for _ in range(100_000):
    for item in pick(range(10), 3, dice):
        counts[item] += 1
print("how often each of ten was among three:", *counts)

orders: dict[str, int] = {}
for _ in range(60_000):
    cards = ["a", "b", "c"]
    shuffle(cards, dice)
    order = "".join(cards)
    orders[order] = orders.get(order, 0) + 1
print("orders of three cards:", *(f"{order} {n}" for order, n in sorted(orders.items())))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut dice = Dice(2026);
println!(
    "one of 1 to 1000: {}",
    pick_one(1..=1000, &mut dice).unwrap()
);
let three: Vec<String> = pick(1..=1000, 3, &mut dice)
    .iter()
    .map(i32::to_string)
    .collect();
println!("three of 1 to 1000: {}", three.join(" "));

let mut counts = [0; 10];
for _ in 0..100_000 {
    for item in pick(0..10, 3, &mut dice) {
        counts[item] += 1;
    }
}
let counts = counts.map(|n: i32| n.to_string()).join(" ");
println!("how often each of ten was among three: {counts}");

let mut orders = BTreeMap::new();
for _ in 0..60_000 {
    let mut cards = ["a", "b", "c"];
    shuffle(&mut cards, &mut dice);
    *orders.entry(cards.concat()).or_insert(0) += 1;
}
let orders: Vec<String> = orders
    .iter()
    .map(|(order, n)| format!("{order} {n}"))
    .collect();
println!("orders of three cards: {}", orders.join(" "));
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
dice := &Dice{2026}
fmt.Println("one of 1 to 1000:", pickOne(numbers(1, 1000), dice))
three := pick(numbers(1, 1000), 3, dice)
fmt.Println("three of 1 to 1000:", three[0], three[1], three[2])

counts := make([]int, 10)
for range 100_000 {
	for _, item := range pick(numbers(0, 9), 3, dice) {
		counts[item]++
	}
}
fmt.Println("how often each of ten was among three:", strings.Trim(fmt.Sprint(counts), "[]"))

orders := map[string]int{}
for range 60_000 {
	cards := []string{"a", "b", "c"}
	shuffle(cards, dice)
	orders[strings.Join(cards, "")]++
}
fmt.Print("orders of three cards:")
for _, order := range slices.Sorted(maps.Keys(orders)) {
	fmt.Print(" ", order, " ", orders[order])
}
fmt.Println()
```

</div>
</div>

```text
one of 1 to 1000: 250
three of 1 to 1000: 731 723 406
how often each of ten was among three: 29895 29833 30291 29973 29903 29981 29928 30073 29984 30139
orders of three cards: abc 9918 acb 9907 bac 9883 bca 9985 cab 10136 cba 10171
```

Each of the ten should have been among the three 30,000 times, and each of the six orders should have come up 10,000 times. A few hundred more or less is normal.

**Break it on purpose.**

**Break 1: shuffle with any card.** In `shuffle`, roll `len(cards)` and not `last + 1`. And let the loop run down to place 0, so that every place gets its turn.

```text
orders of three cards: abc 8861 acb 11296 bac 11096 bca 8924 cab 10918 cba 8905
```

Three of the orders come up about 11,100 times, and the other three only 8,900 times. In a card game with money, somebody will notice that. It has really happened: in 1999, a poker site on the internet published its shuffling program to show how fair it was. This was one of its mistakes.

**Break 2: roll one too few.** In `pick`, roll `seen - 1`. The chance for item 4 with 3 boxes is then 3 in 3, so it is *always* taken. All later ones are favoured, too.

**Break 3: always throw a coin.** Take each new item with a chance of one half. With 10 items, the last one is kept half the time, and the ones in the middle far less often.

## Implementation

The small generator `Dice` is only there so that all three languages roll the same numbers. For real programs, use the one from the library.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Iterable


class Dice:
    """A small generator, so that all three languages roll the same numbers."""

    def __init__(self) -> None:
        self.x = 2026

    def roll(self, sides: int) -> int:  # from 0 to sides - 1
        self.x = self.x * 48271 % 2147483647
        return self.x % sides


def pick_one(stream: Iterable[int], dice: Dice) -> int | None:
    kept = None
    for seen, item in enumerate(stream, start=1):
        if dice.roll(seen) == 0:  # with a chance of 1 in "seen"
            kept = item
    return kept


def pick(stream: Iterable[int], size: int, dice: Dice) -> list[int]:
    kept: list[int] = []
    for seen, item in enumerate(stream, start=1):
        if len(kept) < size:
            kept.append(item)
        elif (place := dice.roll(seen)) < size:  # with a chance of size in "seen"
            kept[place] = item
    return kept


def shuffle(cards: list[str], dice: Dice) -> None:
    for last in range(len(cards) - 1, 0, -1):
        other = dice.roll(last + 1)  # among those that have no place yet, itself included
        cards[last], cards[other] = cards[other], cards[last]


if __name__ == "__main__":
    dice = Dice()
    print("one of 1 to 1000:", pick_one(range(1, 1001), dice))
    print("three of 1 to 1000:", *pick(range(1, 1001), 3, dice))

    counts = [0] * 10
    for _ in range(100_000):
        for item in pick(range(10), 3, dice):
            counts[item] += 1
    print("how often each of ten was among three:", *counts)

    orders: dict[str, int] = {}
    for _ in range(60_000):
        cards = ["a", "b", "c"]
        shuffle(cards, dice)
        order = "".join(cards)
        orders[order] = orders.get(order, 0) + 1
    print("orders of three cards:", *(f"{order} {n}" for order, n in sorted(orders.items())))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;

/// A small generator, so that all three languages roll the same numbers.
struct Dice(u64);

impl Dice {
    fn roll(&mut self, sides: usize) -> usize {
        self.0 = self.0 * 48271 % 2147483647; // from 0 to sides - 1
        self.0 as usize % sides
    }
}

fn pick_one<T>(stream: impl Iterator<Item = T>, dice: &mut Dice) -> Option<T> {
    let mut kept = None;
    for (seen, item) in (1..).zip(stream) {
        if dice.roll(seen) == 0 {
            kept = Some(item); // with a chance of 1 in "seen"
        }
    }
    kept
}

fn pick<T>(stream: impl Iterator<Item = T>, size: usize, dice: &mut Dice) -> Vec<T> {
    let mut kept = Vec::with_capacity(size);
    for (seen, item) in (1..).zip(stream) {
        if kept.len() < size {
            kept.push(item);
            continue;
        }
        let place = dice.roll(seen);
        if place < size {
            kept[place] = item; // with a chance of size in "seen"
        }
    }
    kept
}

fn shuffle<T>(cards: &mut [T], dice: &mut Dice) {
    for last in (1..cards.len()).rev() {
        let other = dice.roll(last + 1); // among those that have no place yet, itself included
        cards.swap(last, other);
    }
}

fn main() {
    let mut dice = Dice(2026);
    println!(
        "one of 1 to 1000: {}",
        pick_one(1..=1000, &mut dice).unwrap()
    );
    let three: Vec<String> = pick(1..=1000, 3, &mut dice)
        .iter()
        .map(i32::to_string)
        .collect();
    println!("three of 1 to 1000: {}", three.join(" "));

    let mut counts = [0; 10];
    for _ in 0..100_000 {
        for item in pick(0..10, 3, &mut dice) {
            counts[item] += 1;
        }
    }
    let counts = counts.map(|n: i32| n.to_string()).join(" ");
    println!("how often each of ten was among three: {counts}");

    let mut orders = BTreeMap::new();
    for _ in 0..60_000 {
        let mut cards = ["a", "b", "c"];
        shuffle(&mut cards, &mut dice);
        *orders.entry(cards.concat()).or_insert(0) += 1;
    }
    let orders: Vec<String> = orders
        .iter()
        .map(|(order, n)| format!("{order} {n}"))
        .collect();
    println!("orders of three cards: {}", orders.join(" "));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"iter"
	"maps"
	"slices"
	"strings"
)

// Dice is a small generator, so that all three languages roll the same numbers.
type Dice struct{ x int }

// Roll gives a number from 0 to sides - 1.
func (d *Dice) Roll(sides int) int {
	d.x = d.x * 48271 % 2147483647
	return d.x % sides
}

func pickOne[T any](stream iter.Seq[T], dice *Dice) (kept T) {
	seen := 0
	for item := range stream {
		seen++
		if dice.Roll(seen) == 0 { // with a chance of 1 in "seen"
			kept = item
		}
	}
	return kept
}

func pick[T any](stream iter.Seq[T], size int, dice *Dice) (kept []T) {
	seen := 0
	for item := range stream {
		seen++
		if len(kept) < size {
			kept = append(kept, item)
		} else if place := dice.Roll(seen); place < size { // with a chance of size in "seen"
			kept[place] = item
		}
	}
	return kept
}

func shuffle[T any](cards []T, dice *Dice) {
	for last := len(cards) - 1; last > 0; last-- {
		other := dice.Roll(last + 1) // among those that have no place yet, itself included
		cards[last], cards[other] = cards[other], cards[last]
	}
}

// numbers from first up to last.
func numbers(first, last int) iter.Seq[int] {
	return func(yield func(int) bool) {
		for n := first; n <= last && yield(n); n++ {
		}
	}
}

func main() {
	dice := &Dice{2026}
	fmt.Println("one of 1 to 1000:", pickOne(numbers(1, 1000), dice))
	three := pick(numbers(1, 1000), 3, dice)
	fmt.Println("three of 1 to 1000:", three[0], three[1], three[2])

	counts := make([]int, 10)
	for range 100_000 {
		for _, item := range pick(numbers(0, 9), 3, dice) {
			counts[item]++
		}
	}
	fmt.Println("how often each of ten was among three:", strings.Trim(fmt.Sprint(counts), "[]"))

	orders := map[string]int{}
	for range 60_000 {
		cards := []string{"a", "b", "c"}
		shuffle(cards, dice)
		orders[strings.Join(cards, "")]++
	}
	fmt.Print("orders of three cards:")
	for _, order := range slices.Sorted(maps.Keys(orders)) {
		fmt.Print(" ", order, " ", orders[order])
	}
	fmt.Println()
}
```

</div>
</div>

## In your standard library

| | Shuffle | Choose several |
| --- | --- | --- |
| Python | `random.shuffle(a)` | `random.sample(a, 3)`, from a list |
| Rust | None. The usual package is `rand`. | |
| Go | `rand.Shuffle(n, swap)` from `math/rand/v2` | `rand.Perm(n)[:3]` |

Python's `sample` needs a list whose length is known. For a stream, you still write the reservoir yourself. In the command line, `shuf -n 3 file.txt` does it.

Python's `random` and Go's `math/rand/v2` are good for samples, tests and games. For anything that somebody might want to guess, use `secrets` or `crypto/rand`.

## Put it to work

### Two examples of every kind of error

*A log contains 98,000 normal lines, 2,000 slow requests and 20 serious errors. Show two examples of each kind.*

With a single reservoir, you would almost certainly only see normal lines. So use **one for each kind**, in a [hash table](/data-structures/hashing/hash-table/). The memory depends only on the number of kinds.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Examples:
    """Keeps a few fair examples of each kind, however many there are."""

    def __init__(self, size: int) -> None:
        self.size = size
        self.x = 7
        self.kinds: dict[str, tuple[int, list[str]]] = {}  # how many so far, and which are kept

    def roll(self, sides: int) -> int:
        self.x = self.x * 48271 % 2147483647
        return self.x % sides

    def add(self, kind: str, text: str) -> None:
        seen, kept = self.kinds.get(kind, (0, []))
        self.kinds[kind] = (seen + 1, kept)
        if len(kept) < self.size:
            kept.append(text)
        elif (place := self.roll(seen + 1)) < self.size:
            kept[place] = text


if __name__ == "__main__":
    examples, x = Examples(2), 1
    for line in range(100_000):  # as if from a very long log file
        x = x * 48271 % 2147483647
        kind = "disk full" if x % 5000 == 0 else "slow" if x % 50 == 0 else "ok"
        examples.add(kind, f"line {line}")
    for kind, (seen, kept) in sorted(examples.kinds.items()):
        print(f"{kind}, {seen} times, for example:", ", ".join(kept))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;

/// Keeps a few fair examples of each kind, however many there are.
struct Examples {
    size: usize,
    x: usize,
    kinds: BTreeMap<&'static str, (usize, Vec<String>)>, // how many so far, and which are kept
}

impl Examples {
    fn roll(&mut self, sides: usize) -> usize {
        self.x = self.x * 48271 % 2147483647;
        self.x % sides
    }

    fn add(&mut self, kind: &'static str, text: String) {
        let (seen, kept) = self.kinds.entry(kind).or_default();
        *seen += 1;
        if kept.len() < self.size {
            kept.push(text);
            return;
        }
        let seen = *seen;
        let place = self.roll(seen);
        if place < self.size {
            self.kinds.get_mut(kind).unwrap().1[place] = text;
        }
    }
}

fn main() {
    let mut examples = Examples {
        size: 2,
        x: 7,
        kinds: BTreeMap::new(),
    };
    let mut x = 1u64;
    for line in 0..100_000 {
        // as if from a very long log file
        x = x * 48271 % 2147483647;
        let kind = match x {
            x if x % 5000 == 0 => "disk full",
            x if x % 50 == 0 => "slow",
            _ => "ok",
        };
        examples.add(kind, format!("line {line}"));
    }
    for (kind, (seen, kept)) in &examples.kinds {
        println!("{kind}, {seen} times, for example: {}", kept.join(", "));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"maps"
	"slices"
	"strings"
)

type Kind struct {
	seen int
	kept []string
}

// Examples keeps a few fair examples of each kind, however many there are.
type Examples struct {
	size, x int
	kinds   map[string]*Kind
}

func (e *Examples) roll(sides int) int {
	e.x = e.x * 48271 % 2147483647
	return e.x % sides
}

func (e *Examples) Add(kind, text string) {
	k := e.kinds[kind]
	if k == nil {
		k = &Kind{}
		e.kinds[kind] = k
	}
	k.seen++
	if len(k.kept) < e.size {
		k.kept = append(k.kept, text)
	} else if place := e.roll(k.seen); place < e.size {
		k.kept[place] = text
	}
}

func main() {
	examples := Examples{size: 2, x: 7, kinds: map[string]*Kind{}}
	x := 1
	for line := range 100_000 { // as if from a very long log file
		x = x * 48271 % 2147483647
		kind := "ok"
		if x%5000 == 0 {
			kind = "disk full"
		} else if x%50 == 0 {
			kind = "slow"
		}
		examples.Add(kind, fmt.Sprintf("line %d", line))
	}
	for _, name := range slices.Sorted(maps.Keys(examples.kinds)) {
		k := examples.kinds[name]
		fmt.Printf("%s, %d times, for example: %s\n", name, k.seen, strings.Join(k.kept, ", "))
	}
}
```

</div>
</div>

```text
disk full, 20 times, for example: line 51790, line 6016
ok, 98011 times, for example: line 3904, line 31855
slow, 1969 times, for example: line 89751, line 53059
```

Tools for monitoring large systems work like this: they count everything, but they keep only a few examples of each kind.

### A lottery with tickets

*Ana has bought five tickets, Ben three, and Cy and Dee one each. There are two prizes. Nobody can win twice.*

You could put ten slips into a hat. But with a million tickets for each, that is a large hat. There is a beautiful trick.

First, give each **ticket** a random number between 0 and 1, and let the largest ones win. That is fair. Of Ana's five numbers, only her best one matters. So why draw five, if you could draw her best one directly?

You can: draw a single number `r`, and take the **fifth root** of it. How likely is it that the best of five numbers is below 0.9? All five have to be: `0.9 × 0.9 × 0.9 × 0.9 × 0.9 = 0.59`. And the fifth root of `r` is below 0.9 exactly when `r` itself is below 0.59. The same chance, for every limit. So the fifth root of one number is as good as the best of five.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


def draw(tickets: dict[str, int], prizes: int, chance) -> list[str]:
    """Whoever has more tickets is more likely to win. Nobody wins twice."""
    winners: list[tuple[float, str]] = []  # a heap, with the worst of the winners on top
    for name, count in tickets.items():
        key = chance() ** (1 / count)  # as good as the best of so many numbers
        if len(winners) < prizes:
            heapq.heappush(winners, (key, name))
        elif key > winners[0][0]:
            heapq.heapreplace(winners, (key, name))
    return [name for _, name in winners]


if __name__ == "__main__":
    x = 1

    def chance() -> float:  # above 0 and below 1
        global x
        x = x * 48271 % 2147483647
        return x / 2147483647

    tickets = {"ana": 5, "ben": 3, "cy": 1, "dee": 1}
    for prizes in (1, 2):
        wins = dict.fromkeys(tickets, 0)
        for _ in range(100_000):
            for name in draw(tickets, prizes, chance):
                wins[name] += 1
        percent = (f"{name} {count / 1000:.0f} %" for name, count in wins.items())
        print(f"{prizes} of 4 win:", ", ".join(percent))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Whoever has more tickets is more likely to win. Nobody wins twice.
fn draw<'a>(
    tickets: &[(&'a str, f64)],
    prizes: usize,
    chance: &mut impl FnMut() -> f64,
) -> Vec<&'a str> {
    let mut winners: Vec<(f64, &str)> = Vec::new(); // sorted, with the best in front
    for &(name, count) in tickets {
        let key = chance().powf(1.0 / count); // as good as the best of so many numbers
        let place = winners.partition_point(|(other, _)| *other > key);
        winners.insert(place, (key, name));
        winners.truncate(prizes);
    }
    winners.into_iter().map(|(_, name)| name).collect()
}

fn main() {
    let mut x = 1u64;
    let mut chance = || {
        x = x * 48271 % 2147483647; // above 0 and below 1
        x as f64 / 2147483647.0
    };
    let tickets = [("ana", 5.0), ("ben", 3.0), ("cy", 1.0), ("dee", 1.0)];
    for prizes in [1, 2] {
        let mut wins = [0; 4];
        for _ in 0..100_000 {
            for name in draw(&tickets, prizes, &mut chance) {
                wins[tickets.iter().position(|ticket| ticket.0 == name).unwrap()] += 1;
            }
        }
        let percent: Vec<String> = tickets
            .iter()
            .zip(wins)
            .map(|((name, _), count)| format!("{name} {:.0} %", count as f64 / 1000.0))
            .collect();
        println!("{prizes} of 4 win: {}", percent.join(", "));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"slices"
	"strings"
)

type Entry struct {
	name    string
	tickets float64
}

// draw: whoever has more tickets is more likely to win. Nobody wins twice.
func draw(entries []Entry, prizes int, chance func() float64) (names []string) {
	var keys []float64 // of the winners so far, with the best in front
	for _, entry := range entries {
		key := math.Pow(chance(), 1/entry.tickets) // as good as the best of so many numbers
		place := 0
		for place < len(keys) && keys[place] > key {
			place++
		}
		if place < prizes {
			keys, names = slices.Insert(keys, place, key), slices.Insert(names, place, entry.name)
			keys, names = keys[:min(prizes, len(keys))], names[:min(prizes, len(names))]
		}
	}
	return names
}

func main() {
	x := 1
	chance := func() float64 { // above 0 and below 1
		x = x * 48271 % 2147483647
		return float64(x) / 2147483647
	}
	entries := []Entry{{"ana", 5}, {"ben", 3}, {"cy", 1}, {"dee", 1}}
	for prizes := 1; prizes <= 2; prizes++ {
		wins := map[string]int{}
		for range 100_000 {
			for _, name := range draw(entries, prizes, chance) {
				wins[name]++
			}
		}
		var percent []string
		for _, e := range entries {
			percent = append(percent, fmt.Sprintf("%s %.0f %%", e.name, float64(wins[e.name])/1000))
		}
		fmt.Printf("%d of 4 win: %s\n", prizes, strings.Join(percent, ", "))
	}
}
```

</div>
</div>
{% endraw %}

```text
1 of 4 win: ana 50 %, ben 30 %, cy 10 %, dee 10 %
2 of 4 win: ana 83 %, ben 67 %, cy 25 %, dee 25 %
```

With one prize, the chances are 5, 3, 1 and 1 in 10, exactly like the tickets. And it is again a reservoir: it works for a stream of people whose number you do not know.

## Where it is used

- **Monitoring**: examples from millions of requests.
- **Databases.** PostgreSQL's `ANALYZE` looks at a random sample of the rows to estimate how common each value is.
- **Machine learning.** Training data is shuffled before each round.
- **Tests of a new design**: who sees version A, and who sees B?
- **Games**: cards, maps, music in random order.
- **[Quicksort](/algorithms/searching/quicksort/)** is protected from bad inputs by random choice.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- A stream, or a file that is too large for the memory.
- The length is not known beforehand.
- At any moment, you want a fair selection of what has been.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Everything is in a list already. Draw random places.
- You are looking for rare things. A sample will not contain them. Use one reservoir for each kind.
- Only the last hour is to count. Use a [sliding window](/algorithms/lists/sliding-window/).

</div>
</div>

## Drawbacks

- **It needs a random number for each item.** For billions of items, use the version that skips.
- **You cannot repeat it** if you do not write down the seed.
- **Mistakes do not show.** Without counting many runs, nobody notices that it is unfair.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| About one percent of all | Decide for each one with a chance of 1 in 100 | Simpler, if the number may vary. |
| All requests of the *same* users | Choose by the hash of the user number | Then you see all or nothing of each user. |
| How many different ones are there? | [HyperLogLog](/data-structures/hashing/bloom-filter/) | Counts, and does not choose. |
| Parts of a list in order | Every `k`-th item | If nothing repeats at this distance. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "nobody knows how many there will be", and "a fair choice" | Choose while they come. |
| "a thousand random lines of the log" | One pass, and no second one. |
| "it does not fit into memory", and you need a sample | You keep only the sample. |

**Change one sentence.** "Draw three winners from this list of 500 names." You know the number, so draw three different places. "Draw three lines from a file that you can read only once." You do not know the number until it is too late, and that is a reservoir.

**The question that decides.** Do I know how many there are *before* I have to choose? Then you do not need it.

## Check yourself

<details class="check">
<summary>With what chance is the 100th line taken into a reservoir of 5?</summary>
<p>5 in 100, so 1 in 20.</p>
</details>

<details class="check">
<summary>Line 1 is taken with certainty. Why is it not favoured?</summary>
<p>It has to survive every later line. After 100 lines and one box, its chance of still being there is 1 in 100.</p>
</details>

<details class="check">
<summary>There are 27 equally likely runs and 6 orders. Why can that not be fair?</summary>
<p>Each order would have to come up in 27 / 6 = 4.5 of the runs. Half a run does not exist.</p>
</details>

<details class="check">
<summary>May you stop the stream at any time?</summary>
<p>Yes. After every single line, the selection is fair for all lines so far. That is the whole trick.</p>
</details>

<details class="check">
<summary>Two servers each have a fair sample of one line. Server A has seen 900 lines, and server B 100. How do you choose one of the two?</summary>
<p>Take A's line with a chance of 900 in 1,000.</p>
</details>

## Practice

The expected results are in brackets. Chance is never exact: with 10,000 draws, a result that should be 1,000 is usually between 900 and 1,100. A result of 100 is usually between 75 and 125.

1. **A random line** from a file, in one pass. Test it on a file with ten lines. (In 10,000 runs, each line about 1,000 times)
2. **One of the largest, at random.** In a list, the largest value occurs several times. Choose one of these places at random, in one pass. (In `3 7 1 7 7`, the places 1, 3 and 4 come up equally often, and no others.)
3. **Only the first five** of a well shuffled deck. Do you have to shuffle all of it? (Five exchanges are enough. In 5,200 runs, each of the 52 cards is among the five about 500 times.)
4. **Join two reservoirs** of size `k` from two servers. (One server had 6 lines and the other one 4, and `k` is 3. All three lines come from the first server in 16.7 percent of the runs.)
5. **Fair coin from an unfair one.** A coin shows heads 60 % of the time. How can you use it to get a fair result? (Half of 10,000 results are heads. Each one costs about 4.2 throws.)
6. **Who plays against whom?** Draw two different players out of five, so that every pair is equally likely, and without making a list of all pairs. (There are 10 pairs, so in 10,000 draws each of them comes up about 1,000 times.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Build 1. Count over many runs how often each line is chosen.</p>
<p><strong>2.</strong> A reservoir over the largest ones. If a larger one comes, begin again with 1.</p>
<p><strong>3.</strong> No. Stop after five exchanges. But where are the five cards then? Build 3 fills the places from the back.</p>
<p><strong>4.</strong> For each of the <code>k</code> places, choose the server by the number of lines it has left, and take a random item from its reservoir. After that, this server has one line fewer. Forget this, and each line still comes up equally often, but the mixture is wrong.</p>
<p><strong>5.</strong> Throw it twice. Heads-tails and tails-heads are equally likely. If both are the same, throw again.</p>
<p><strong>6.</strong> Draw one of the five, and then one of the *other four*: roll with four sides, and a number that is not below the first one moves up by one. It is not fair to draw the second one only from those behind the first. Then the last two would meet far too often.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
from collections import Counter


def random_line(lines: Iterable[str], dice: Dice) -> str | None:  # 1.
    return pick_one(lines, dice)  # a file gives one line at a time


def one_of_the_largest(values: list[int], dice: Dice) -> int:  # 2.
    best, count, kept = None, 0, 0
    for place, value in enumerate(values):
        if best is None or value > best:
            best, count = value, 0  # a larger one: begin again
        if value == best:
            count += 1
            if dice.roll(count) == 0:
                kept = place
    return kept


def first_cards(cards: list[int], count: int, dice: Dice) -> list[int]:  # 3.
    cards = list(cards)
    for place in range(count):  # fill the places from the front, and stop early
        other = place + dice.roll(len(cards) - place)
        cards[place], cards[other] = cards[other], cards[place]
    return cards[:count]


def join(a: list, seen_a: int, b: list, seen_b: int, k: int, dice: Dice):
    a, b, out = list(a), list(b), []  # 4. choose by what a server has left
    for _ in range(min(k, seen_a + seen_b)):
        if dice.roll(seen_a + seen_b) < seen_a:
            seen_a -= 1
            out.append(a.pop(dice.roll(len(a))))
        else:
            seen_b -= 1
            out.append(b.pop(dice.roll(len(b))))
    return out


class UnfairCoin:
    def __init__(self, dice: Dice) -> None:
        self.dice, self.throws = dice, 0

    def heads(self) -> bool:
        self.throws += 1
        return self.dice.roll(10) < 6


def fair_heads(coin: UnfairCoin) -> bool:  # 5. only two different ones count
    while True:
        first, second = coin.heads(), coin.heads()
        if first != second:
            return first


# 6. one, and another one
def pair(players: int, dice: Dice) -> tuple[int, int]:
    a, b = dice.roll(players), dice.roll(players - 1)
    if b >= a:
        b += 1  # jump over the first one
    return min(a, b), max(a, b)


if __name__ == "__main__":
    dice = Dice()
    lines = [f"line {i}" for i in range(10)]
    drawn = Counter(random_line(iter(lines), dice) for _ in range(10_000))
    print([drawn[line] for line in lines])
    values = [3, 7, 1, 7, 7]
    print(Counter(one_of_the_largest(values, dice) for _ in range(9000)))
    drawn = Counter()
    for _ in range(5200):
        drawn.update(first_cards(list(range(52)), 5, dice))
    often = sorted(drawn.values())
    print(len(often), "cards, between", often[0], "and", often[-1])
    only_first = 0
    for _ in range(12_000):
        a, b = pick(range(6), 3, dice), pick(range(6, 10), 3, dice)
        only_first += all(line < 6 for line in join(a, 6, b, 4, 3, dice))
    print(f"all from the first server: {only_first / 12_000:.1%}")
    coin = UnfairCoin(dice)
    heads = sum(fair_heads(coin) for _ in range(10_000))
    print(heads, "heads, with", coin.throws / 10_000, "throws each")
    pairs = Counter(pair(5, dice) for _ in range(10_000))
    often = sorted(pairs.values())
    print(len(often), "pairs, between", often[0], "and", often[-1])
```

In exercise 5, heads and then tails has the chance 0.6 × 0.4, and tails and then heads has 0.4 × 0.6. These are equal, whatever the coin is like. You do not even have to know how unfair it is.

</details>
