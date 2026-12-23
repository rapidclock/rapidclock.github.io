---
title: Fenwick Tree
description: Running totals that survive changes, in one plain list and two loops of three lines. The trick is hidden in the binary digits of the position, and it can be understood completely.
level: Intermediate
time: 35 min
prereqs:
  - /data-structures/trees/segment-tree/
  - /data-structures/foundations/binary-numbers/
next:
  - /data-structures/misc/union-find/
  - /algorithms/lists/prefix-sums/
---

## The problem

Here are the takings of a bakery for eight hours again: 5, 3, 7, 2, 9, 4, 6, 1. We need the total from the start up to any hour, and entries keep changing.

- With the plain list, a change is one step, and a total is a walk through the list.
- With [running totals](/algorithms/lists/prefix-sums/), a total is one step, and a change means correcting all totals after it.

A [segment tree](/data-structures/trees/segment-tree/) does both in a few steps. But it takes at least twice the memory of the list, and a page of code. For sums, half of that tree is not even needed.

Peter Fenwick described in 1994 how to do with **one list, as long as the data, and two very short loops**. The list is called a *Fenwick tree* after him, or a *binary indexed tree*. The code is so short that many copy it without knowing why it works. We will take it apart.

## Building the idea

### Step 1: How do you pay 7 with few coins?

There are coins of 8, 4, 2 and 1. You pay 7 as 4 + 2 + 1, and 6 as 4 + 2. Every amount can be paid with at most one coin of each kind. That is what a [binary number](/data-structures/foundations/binary-numbers/) says: 7 is `0111`, and 6 is `0110`.

Do the same with *stretches*. For the total of the first 7 hours, take a stretch of 4, then one of 2, then one of 1:

```text
   hours 1 to 7   =   1 to 4   +   5 to 6   +   7
```

If the sums of those three stretches are stored somewhere, the total is three additions. In general, it takes at most as many as the number has binary digits.

### Step 2: Which stretches do we have to store?

Do this for all totals, and write down which stretch comes **last** each time:

| Total up to | Binary | Paid as | The last stretch | Its length |
| --- | --- | --- | --- | --- |
| 1 | `0001` | 1 | 1 | 1 |
| 2 | `0010` | 2 | 1 to 2 | 2 |
| 3 | `0011` | 2 + 1 | 3 | 1 |
| 4 | `0100` | 4 | 1 to 4 | 4 |
| 5 | `0101` | 4 + 1 | 5 | 1 |
| 6 | `0110` | 4 + 2 | 5 to 6 | 2 |
| 7 | `0111` | 4 + 2 + 1 | 7 | 1 |
| 8 | `1000` | 8 | 1 to 8 | 8 |

There is exactly one last stretch for each position. So **place `i` in the list stores the stretch that ends at `i`**. Eight hours, eight stretches, one list.

And how long is it? As long as the smallest coin. That is the **last 1 in the binary number**. For 6 = `0110` it stands for 2, and so place 6 holds two hours: 5 and 6.

### Step 3: Read a total

For the total up to 7: take place 7. It holds one hour, so what remains is 1 to 6. Take place 6. It holds two, so 1 to 4 remains. Take place 4. It holds four, and nothing remains.

`7 → 6 → 4 → 0`. In binary, `0111 → 0110 → 0100 → 0000`. **Each step removes the last 1.**

### Step 4: Change a value

Hour 3 gets 5 more. Which places must know? All those whose stretch contains hour 3. Look at the table: place 3 (3 alone), place 4 (1 to 4) and place 8 (1 to 8).

How do you find them without searching? From 3, the next one is 3 + 1 = 4. From 4, the next is 4 + 4 = 8. **Each step adds the last 1.**

Why is that right? Draw the eight stretches as bars:

```text
hour      1   2   3   4   5   6   7   8

place 1  [ ]
place 2  [     ]
place 3          [ ]
place 4  [             ]
place 5                  [ ]
place 6                  [     ]
place 7                          [ ]
place 8  [                             ]
```

Whoever changes an hour has to go to every bar above or below it. Take place 6, with hours 5 and 6. Which is the next bar that covers both?

- **It cannot be one of the next few.** The bar of place 7 begins after ours. In general, the last 1 of our number says how long our bar is, here 2. A place that is less than 2 further on has a smaller last 1, so its bar is too short to reach back to us.
- **It is the one exactly 2 further on.** 6 + 2 = 8. When you add the last 1, it is carried over to the left, and the new last 1 stands for at least twice as much. So the bar there is at least twice as long as ours. It begins where ours begins, or earlier, and covers us completely.

So `i` plus its last 1 is always the next bar that covers `i`'s own, and from there the same reasoning starts again.

### Step 5: Get the last 1

There is a well-known expression for that: `i & -i`. [Binary Numbers and Bits](/data-structures/foundations/binary-numbers/) takes it apart. In short: computers store −6 by inverting all digits of 6 and adding 1. `0110` becomes `1001`, and with the 1 it is `1010`. Compare `0110` with `1010`: in front, every digit is inverted. At the end, from the last 1 on, they are the same. So `&` leaves only that one: `0010`, which is 2.

That is all there is to it. The two loops are three lines each.

### Step 6: Other stretches

For "3 to 7", take the total up to 7 and subtract the total up to 2. That is where the restriction comes from: **it must be possible to subtract**. It works for sums and counts. It does not for the smallest or the largest. For those, use a segment tree.

## What people get wrong

- **"Positions start at 0."** They must start at 1. Zero has no last 1, so `i += i & -i` stays at 0 forever.
- **"`add` sets the value."** It adds. To *set* a value, add the difference between new and old. For that you have to know the old one, so keep the list as well.
- **"It is a tree, so there are nodes and links."** There is only a list. The tree is in the numbers.
- **"I can use it for the maximum."** Only for the maximum from the start, and only if values never get smaller.
- **"It is faster than a segment tree by an order of magnitude."** Both take `O(log n)`. This one is smaller, simpler, and a few times faster.

## Try it yourself

{% include viz.html type="fenwick" %}

1. **Prefix sum up to index** 7. Compare the jumps with Step 3, and watch the binary digits.
2. The same for 8, and for 6. For which index from 1 to 8 does it take the most jumps?
3. Set **Index** to 3 and press **Add to index**. Three bars change.
4. At which index would adding change the most bars?

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Total up to `i` | `O(log n)` | One step for each 1 in `i`. |
| Sum of a stretch | `O(log n)` | Two totals. |
| Add to a position | `O(log n)` | One step for each stretch that contains it. |
| Find where the total reaches a value | `O(log n)` | One decision for each binary digit. Values must not be negative. |
| Build | `O(n log n)`, or `O(n)` with a trick | See the practice problems. |

Memory: as much as the list itself.

## Build it by hand

### Build 1: Add

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Fenwick:
    def __init__(self, size: int) -> None:
        self.sums = [0] * (size + 1)  # positions count from 1, and place 0 is not used

    def add(self, i: int, amount: int) -> None:
        while i < len(self.sums):
            self.sums[i] += amount
            i += i & -i  # the next stretch that contains position i
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Fenwick {
    sums: Vec<i64>, // positions count from 1, and place 0 is not used
}

/// The lowest 1 bit: 6 = 0110 gives 2.
fn last_bit(i: usize) -> usize {
    i & i.wrapping_neg()
}

fn new(size: usize) -> Self {
    Fenwick {
        sums: vec![0; size + 1],
    }
}

fn add(&mut self, mut i: usize, amount: i64) {
    while i < self.sums.len() {
        self.sums[i] += amount;
        i += last_bit(i); // the next stretch that contains position i
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Fenwick counts positions from 1. Place 0 is not used.
type Fenwick []int

func newFenwick(size int) Fenwick { return make(Fenwick, size+1) }

func (f Fenwick) add(i, amount int) {
	for i < len(f) {
		f[i] += amount
		i += i & -i // the next stretch that contains position i
	}
}
```

</div>
</div>

### Build 2: Totals

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def total(self, i: int) -> int:
    """The sum of the positions 1 to i."""
    result = 0
    while i > 0:
        result += self.sums[i]
        i -= i & -i  # the stretch just before this one
    return result

def between(self, first: int, last: int) -> int:
    return self.total(last) - self.total(first - 1)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The sum of the positions 1 to i.
fn total(&self, mut i: usize) -> i64 {
    let mut result = 0;
    while i > 0 {
        result += self.sums[i];
        i -= last_bit(i); // the stretch just before this one
    }
    result
}

fn between(&self, first: usize, last: usize) -> i64 {
    self.total(last) - self.total(first - 1)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// total is the sum of the positions 1 to i.
func (f Fenwick) total(i int) int {
	result := 0
	for i > 0 {
		result += f[i]
		i -= i & -i // the stretch just before this one
	}
	return result
}

func (f Fenwick) between(first, last int) int { return f.total(last) - f.total(first-1) }
```

</div>
</div>

The two loops are mirror images: one subtracts the last 1 until nothing is left, and the other adds it until the end of the list.

In Rust, a `usize` cannot be negative, so `-i` is written as `i.wrapping_neg()`.

### Build 3: Find a position

At which hour do the takings reach 20 for the first time? You could try totals one after the other. It is quicker to put the position together from **large coins to small ones**.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def find(self, amount: int) -> int:
    """The first position at which the running total reaches `amount`."""
    i, step = 0, 1
    while 2 * step < len(self.sums):
        step *= 2
    while step > 0:  # try the big steps first
        if i + step < len(self.sums) and self.sums[i + step] < amount:
            i += step
            amount -= self.sums[i]
        step //= 2
    return i + 1
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The first position at which the running total reaches `amount`.
fn find(&self, mut amount: i64) -> usize {
    let mut i = 0;
    let mut step = self.sums.len().next_power_of_two() / 2;
    while step > 0 {
        // try the big steps first
        if i + step < self.sums.len() && self.sums[i + step] < amount {
            i += step;
            amount -= self.sums[i];
        }
        step /= 2;
    }
    i + 1
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// find gives the first position at which the running total reaches amount.
func (f Fenwick) find(amount int) int {
	i, step := 0, 1
	for 2*step < len(f) {
		step *= 2
	}
	for ; step > 0; step /= 2 { // try the big steps first
		if i+step < len(f) && f[i+step] < amount {
			i += step
			amount -= f[i]
		}
	}
	return i + 1
}
```

</div>
</div>

Is the sum of the first 4 hours still below 20? Then the position is after 4. Take those four hours, and subtract their sum. Now try 2 more, then 1 more. Each try looks at one place in the list. In the end, `i` is the last position at which the total is still too small, so the answer is the next one.

What if the total never gets that far? Then `i` is the last place of all, and the answer is one place past the end: 9, for our eight hours. Check for that if it can happen to you.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
values = [5, 3, 7, 2, 9, 4, 6, 1]
tree = Fenwick(len(values))
for i, value in enumerate(values, start=1):
    tree.add(i, value)
print("stretches:", tree.sums[1:])
print(f"1 to 7: {tree.total(7)}, 3 to 7: {tree.between(3, 7)}")
tree.add(4, 8)
print(f"after adding 8 at 4: 1 to 7: {tree.total(7)}, 3 to 7: {tree.between(3, 7)}")
print(f"the total reaches 20 at position {tree.find(20)}, and 26 at {tree.find(26)}")

for i in (4, 6, 7, 8):
    print(f"{i} = {i:04b}: last 1 bit is {i & -i}, so it holds {i - (i & -i) + 1} to {i}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let values = [5, 3, 7, 2, 9, 4, 6, 1];
let mut tree = Fenwick::new(values.len());
for (i, value) in values.into_iter().enumerate() {
    tree.add(i + 1, value);
}
println!("stretches: {:?}", &tree.sums[1..]);
println!("1 to 7: {}, 3 to 7: {}", tree.total(7), tree.between(3, 7));
tree.add(4, 8);
println!(
    "after adding 8 at 4: 1 to 7: {}, 3 to 7: {}",
    tree.total(7),
    tree.between(3, 7)
);
println!(
    "the total reaches 20 at position {}, and 26 at {}",
    tree.find(20),
    tree.find(26)
);

for i in [4, 6, 7, 8] {
    let bit = last_bit(i);
    println!(
        "{i} = {i:04b}: last 1 bit is {bit}, so it holds {} to {i}",
        i - bit + 1
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
values := []int{5, 3, 7, 2, 9, 4, 6, 1}
tree := newFenwick(len(values))
for i, value := range values {
	tree.add(i+1, value)
}
fmt.Println("stretches:", strings.ReplaceAll(fmt.Sprint(tree[1:]), " ", ", "))
fmt.Printf("1 to 7: %d, 3 to 7: %d\n", tree.total(7), tree.between(3, 7))
tree.add(4, 8)
fmt.Printf("after adding 8 at 4: 1 to 7: %d, 3 to 7: %d\n", tree.total(7), tree.between(3, 7))
fmt.Printf("the total reaches 20 at position %d, and 26 at %d\n", tree.find(20), tree.find(26))

for _, i := range []int{4, 6, 7, 8} {
	bit := i & -i
	fmt.Printf("%d = %04b: last 1 bit is %d, so it holds %d to %d\n", i, i, bit, i-bit+1, i)
}
```

</div>
</div>

```text
stretches: [5, 8, 7, 17, 9, 13, 6, 37]
1 to 7: 36, 3 to 7: 28
after adding 8 at 4: 1 to 7: 44, 3 to 7: 36
the total reaches 20 at position 4, and 26 at 5
4 = 0100: last 1 bit is 4, so it holds 1 to 4
6 = 0110: last 1 bit is 2, so it holds 5 to 6
7 = 0111: last 1 bit is 1, so it holds 7 to 7
8 = 1000: last 1 bit is 8, so it holds 1 to 8
```

The first line is the list itself. Place 1 has the 5 alone. Place 4 has 5 + 3 + 7 + 2 = 17. Place 8 has everything.

After adding 8 at position 4, the values are 5, 3, 7, 10, 9 and so on. The totals are 5, 8, 15, 25, 34. So 20 is reached at position 4, and 26 at position 5.

**Break it on purpose.**

**Break 1: start counting at 0.** Give the first value position 0.

The program never ends. It hangs in the very first `add`: the last 1 of 0 is 0, so `i` stays 0 forever. If you have ever wondered why a program with this structure does not finish, look here first.

**Break 2: change only one place.** Leave out the loop in `add`.

```text
stretches: [5, 3, 7, 2, 9, 4, 6, 1]
1 to 7: 12, 3 to 7: 9
```

The list is now a copy of the values, and the total up to 7 adds places 7, 6 and 4: 6 + 4 + 2 = 12.

**Break 3: set instead of add.** Use `add(4, 10)` to set hour 4 from 2 to 10.

```text
after setting 4 to 10: 1 to 7: 46, 3 to 7: 38
```

The totals are 2 too high, because the old value is still in there. The right call is `add(4, 10 - 2)`.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Fenwick:
    def __init__(self, size: int) -> None:
        self.sums = [0] * (size + 1)  # positions count from 1, and place 0 is not used

    def add(self, i: int, amount: int) -> None:
        while i < len(self.sums):
            self.sums[i] += amount
            i += i & -i  # the next stretch that contains position i

    def total(self, i: int) -> int:
        """The sum of the positions 1 to i."""
        result = 0
        while i > 0:
            result += self.sums[i]
            i -= i & -i  # the stretch just before this one
        return result

    def between(self, first: int, last: int) -> int:
        return self.total(last) - self.total(first - 1)

    def find(self, amount: int) -> int:
        """The first position at which the running total reaches `amount`."""
        i, step = 0, 1
        while 2 * step < len(self.sums):
            step *= 2
        while step > 0:  # try the big steps first
            if i + step < len(self.sums) and self.sums[i + step] < amount:
                i += step
                amount -= self.sums[i]
            step //= 2
        return i + 1


if __name__ == "__main__":
    values = [5, 3, 7, 2, 9, 4, 6, 1]
    tree = Fenwick(len(values))
    for i, value in enumerate(values, start=1):
        tree.add(i, value)
    print("stretches:", tree.sums[1:])
    print(f"1 to 7: {tree.total(7)}, 3 to 7: {tree.between(3, 7)}")
    tree.add(4, 8)
    print(f"after adding 8 at 4: 1 to 7: {tree.total(7)}, 3 to 7: {tree.between(3, 7)}")
    print(f"the total reaches 20 at position {tree.find(20)}, and 26 at {tree.find(26)}")

    for i in (4, 6, 7, 8):
        print(f"{i} = {i:04b}: last 1 bit is {i & -i}, so it holds {i - (i & -i) + 1} to {i}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Fenwick {
    sums: Vec<i64>, // positions count from 1, and place 0 is not used
}

/// The lowest 1 bit: 6 = 0110 gives 2.
fn last_bit(i: usize) -> usize {
    i & i.wrapping_neg()
}

impl Fenwick {
    fn new(size: usize) -> Self {
        Fenwick {
            sums: vec![0; size + 1],
        }
    }

    fn add(&mut self, mut i: usize, amount: i64) {
        while i < self.sums.len() {
            self.sums[i] += amount;
            i += last_bit(i); // the next stretch that contains position i
        }
    }

    /// The sum of the positions 1 to i.
    fn total(&self, mut i: usize) -> i64 {
        let mut result = 0;
        while i > 0 {
            result += self.sums[i];
            i -= last_bit(i); // the stretch just before this one
        }
        result
    }

    fn between(&self, first: usize, last: usize) -> i64 {
        self.total(last) - self.total(first - 1)
    }

    /// The first position at which the running total reaches `amount`.
    fn find(&self, mut amount: i64) -> usize {
        let mut i = 0;
        let mut step = self.sums.len().next_power_of_two() / 2;
        while step > 0 {
            // try the big steps first
            if i + step < self.sums.len() && self.sums[i + step] < amount {
                i += step;
                amount -= self.sums[i];
            }
            step /= 2;
        }
        i + 1
    }
}

fn main() {
    let values = [5, 3, 7, 2, 9, 4, 6, 1];
    let mut tree = Fenwick::new(values.len());
    for (i, value) in values.into_iter().enumerate() {
        tree.add(i + 1, value);
    }
    println!("stretches: {:?}", &tree.sums[1..]);
    println!("1 to 7: {}, 3 to 7: {}", tree.total(7), tree.between(3, 7));
    tree.add(4, 8);
    println!(
        "after adding 8 at 4: 1 to 7: {}, 3 to 7: {}",
        tree.total(7),
        tree.between(3, 7)
    );
    println!(
        "the total reaches 20 at position {}, and 26 at {}",
        tree.find(20),
        tree.find(26)
    );

    for i in [4, 6, 7, 8] {
        let bit = last_bit(i);
        println!(
            "{i} = {i:04b}: last 1 bit is {bit}, so it holds {} to {i}",
            i - bit + 1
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
	"strings"
)

// Fenwick counts positions from 1. Place 0 is not used.
type Fenwick []int

func newFenwick(size int) Fenwick { return make(Fenwick, size+1) }

func (f Fenwick) add(i, amount int) {
	for i < len(f) {
		f[i] += amount
		i += i & -i // the next stretch that contains position i
	}
}

// total is the sum of the positions 1 to i.
func (f Fenwick) total(i int) int {
	result := 0
	for i > 0 {
		result += f[i]
		i -= i & -i // the stretch just before this one
	}
	return result
}

func (f Fenwick) between(first, last int) int { return f.total(last) - f.total(first-1) }

// find gives the first position at which the running total reaches amount.
func (f Fenwick) find(amount int) int {
	i, step := 0, 1
	for 2*step < len(f) {
		step *= 2
	}
	for ; step > 0; step /= 2 { // try the big steps first
		if i+step < len(f) && f[i+step] < amount {
			i += step
			amount -= f[i]
		}
	}
	return i + 1
}

func main() {
	values := []int{5, 3, 7, 2, 9, 4, 6, 1}
	tree := newFenwick(len(values))
	for i, value := range values {
		tree.add(i+1, value)
	}
	fmt.Println("stretches:", strings.ReplaceAll(fmt.Sprint(tree[1:]), " ", ", "))
	fmt.Printf("1 to 7: %d, 3 to 7: %d\n", tree.total(7), tree.between(3, 7))
	tree.add(4, 8)
	fmt.Printf("after adding 8 at 4: 1 to 7: %d, 3 to 7: %d\n", tree.total(7), tree.between(3, 7))
	fmt.Printf("the total reaches 20 at position %d, and 26 at %d\n", tree.find(20), tree.find(26))

	for _, i := range []int{4, 6, 7, 8} {
		bit := i & -i
		fmt.Printf("%d = %04b: last 1 bit is %d, so it holds %d to %d\n", i, i, bit, i-bit+1, i)
	}
}
```

</div>
</div>

## In your standard library

None of the three has it. But the two loops are short enough to know by heart, and that is the best argument for this structure. What the libraries do have is totals for data that does not change:

| | Running totals |
| --- | --- |
| Python | `list(itertools.accumulate(values))` |
| Rust | <code>values.iter().scan(0, &#124;sum, v&#124; { *sum += v; Some(*sum) })</code> |
| Go | A loop |

And for the last 1 in a number: Rust has `i.trailing_zeros()`, Go has `bits.TrailingZeros`, and Python only `i & -i`.

## Put it to work

### Whose taste is closest?

*Two people put the same five kinds of music in order. How similar are the lists?*

A good measure is: **how many pairs do they put in a different order?** With 5 items there are 10 pairs. 0 means the same list, and 10 the exact opposite.

With 100,000 items there are 5 billion pairs, far too many to go through. So go through *your* list from the top. For each item, count how many of those **already seen** come before it in the other list as well. The rest changed sides.

"How many already seen have a position before 40?" is a total up to 40, over a list in which 1 stands for "seen". And with each item, a 1 is added.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def add(sums: list[int], i: int) -> None:
    while i < len(sums):
        sums[i] += 1
        i += i & -i


def total(sums: list[int], i: int) -> int:
    result = 0
    while i > 0:
        result += sums[i]
        i -= i & -i
    return result


def pairs_in_the_other_order(one: list[str], two: list[str]) -> int:
    """How many pairs do the two lists put in a different order?"""
    place = {name: i for i, name in enumerate(two, start=1)}
    seen, count = [0] * (len(two) + 1), 0
    for so_far, name in enumerate(one):
        before = total(seen, place[name])  # seen already, and earlier in `two` as well
        count += so_far - before  # the others changed sides
        add(seen, place[name])
    return count


if __name__ == "__main__":
    you = ["jazz", "rock", "folk", "soul", "punk"]
    for name, theirs in [
        ("ann", ["jazz", "rock", "soul", "folk", "punk"]),
        ("ben", ["rock", "folk", "jazz", "punk", "soul"]),
        ("cat", ["punk", "soul", "folk", "rock", "jazz"]),
    ]:
        print(f"{name}: {pairs_in_the_other_order(you, theirs)} of 10 pairs differ")

    n, x, order = 100_000, 1, []
    for i in range(n):
        x = x * 48271 % 2147483647
        order.append((x, str(i)))
    sorted_names = [str(i) for i in range(n)]
    shuffled = [name for _, name in sorted(order)]
    count = pairs_in_the_other_order(sorted_names, shuffled)
    print(f"100000 names, shuffled: {count} pairs differ, {100 * count // (n * (n - 1) // 2)}%")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn add(sums: &mut [usize], mut i: usize) {
    while i < sums.len() {
        sums[i] += 1;
        i += i & i.wrapping_neg();
    }
}

fn total(sums: &[usize], mut i: usize) -> usize {
    let mut result = 0;
    while i > 0 {
        result += sums[i];
        i -= i & i.wrapping_neg();
    }
    result
}

/// How many pairs do the two lists put in a different order?
fn pairs_in_the_other_order(one: &[String], two: &[String]) -> usize {
    let place: HashMap<_, _> = two.iter().zip(1..).collect();
    let (mut seen, mut count) = (vec![0; two.len() + 1], 0);
    for (so_far, name) in one.iter().enumerate() {
        let before = total(&seen, place[name]); // seen already, and earlier in `two` as well
        count += so_far - before; // the others changed sides
        add(&mut seen, place[name]);
    }
    count
}

fn main() {
    let list = |names: &str| names.split(' ').map(String::from).collect::<Vec<_>>();
    let you = list("jazz rock folk soul punk");
    for (name, theirs) in [
        ("ann", "jazz rock soul folk punk"),
        ("ben", "rock folk jazz punk soul"),
        ("cat", "punk soul folk rock jazz"),
    ] {
        let count = pairs_in_the_other_order(&you, &list(theirs));
        println!("{name}: {count} of 10 pairs differ");
    }

    let (n, mut x, mut order) = (100_000, 1u64, Vec::new());
    for i in 0..n {
        x = x * 48271 % 2147483647;
        order.push((x, i.to_string()));
    }
    let sorted_names: Vec<_> = (0..n).map(|i| i.to_string()).collect();
    order.sort();
    let shuffled: Vec<_> = order.into_iter().map(|(_, name)| name).collect();
    let count = pairs_in_the_other_order(&sorted_names, &shuffled);
    let percent = 100 * count / (n * (n - 1) / 2);
    println!("100000 names, shuffled: {count} pairs differ, {percent}%");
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
	"strconv"
	"strings"
)

func add(sums []int, i int) {
	for ; i < len(sums); i += i & -i {
		sums[i]++
	}
}

func total(sums []int, i int) int {
	result := 0
	for ; i > 0; i -= i & -i {
		result += sums[i]
	}
	return result
}

// pairsInTheOtherOrder: how many pairs do the two lists put in a different order?
func pairsInTheOtherOrder(one, two []string) int {
	place := map[string]int{}
	for i, name := range two {
		place[name] = i + 1
	}
	seen, count := make([]int, len(two)+1), 0
	for soFar, name := range one {
		before := total(seen, place[name]) // seen already, and earlier in two as well
		count += soFar - before            // the others changed sides
		add(seen, place[name])
	}
	return count
}

func main() {
	you := strings.Fields("jazz rock folk soul punk")
	for _, them := range [][2]string{
		{"ann", "jazz rock soul folk punk"},
		{"ben", "rock folk jazz punk soul"},
		{"cat", "punk soul folk rock jazz"},
	} {
		count := pairsInTheOtherOrder(you, strings.Fields(them[1]))
		fmt.Printf("%s: %d of 10 pairs differ\n", them[0], count)
	}

	type Entry struct {
		x    int
		name string
	}
	n, x := 100_000, 1
	var order []Entry
	var sortedNames, shuffled []string
	for i := range n {
		x = x * 48271 % 2147483647
		order = append(order, Entry{x, strconv.Itoa(i)})
		sortedNames = append(sortedNames, strconv.Itoa(i))
	}
	slices.SortFunc(order, func(a, b Entry) int { return cmp.Compare(a.x, b.x) })
	for _, e := range order {
		shuffled = append(shuffled, e.name)
	}
	count := pairsInTheOtherOrder(sortedNames, shuffled)
	fmt.Printf("100000 names, shuffled: %d pairs differ, %d%%\n", count, 100*count/(n*(n-1)/2))
}
```

</div>
</div>

```text
ann: 1 of 10 pairs differ
ben: 3 of 10 pairs differ
cat: 10 of 10 pairs differ
100000 names, shuffled: 2504477002 pairs differ, 50%
```

2.5 billion pairs were counted in fewer than 2 million steps. In a random order, half of all pairs differ, as you would expect.

The same count tells you how far a list is from being sorted. There, one of the two lists is simply the sorted one. Pairs in the wrong order are called **inversions**, and their number is exactly the number of swaps of neighbours that it takes to sort the list.

### A raffle with unequal chances

*Dan has 10 tickets, Ada has 1. Draw three prizes. Whoever has won is out.*

Number the tickets from 1 to 20. Ada has number 1, Bob 2 to 6, and so on. Draw a random number, and find its owner: that is the first name at which **the running total of tickets reaches the number**. Exactly `find`.

After a win, take away that person's tickets. That is an `add` with a negative number. All later totals are right at once.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter


class Raffle:
    """Draw a name. Twice as many tickets means twice the chance."""

    def __init__(self, tickets: dict[str, int]) -> None:
        self.names = list(tickets)
        self.sums = [0] * (len(tickets) + 1)
        self.tickets = tickets
        self.left = 0
        for i, name in enumerate(self.names, start=1):
            self.change(i, tickets[name])

    def change(self, i: int, amount: int) -> None:
        self.left += amount
        while i < len(self.sums):
            self.sums[i] += amount
            i += i & -i

    def owner(self, ticket: int) -> int:
        """Tickets are numbered from 1, in the order of the names."""
        i, step = 0, 1 << len(self.sums).bit_length()
        while step := step // 2:
            if i + step < len(self.sums) and self.sums[i + step] < ticket:
                i += step
                ticket -= self.sums[i]
        return i + 1

    def draw(self, number: int) -> str:
        """`number` is a random number. Whoever wins is out of the raffle."""
        i = self.owner(number % self.left + 1)
        name = self.names[i - 1]
        self.change(i, -self.tickets[name])
        return name


if __name__ == "__main__":
    tickets = {"ada": 1, "bob": 5, "cyd": 2, "dan": 10, "eve": 2}
    raffle = Raffle(tickets)
    owners = [raffle.names[raffle.owner(ticket) - 1] for ticket in (1, 6, 7, 18, 20)]
    print("owners of ticket 1, 6, 7, 18, 20:", *owners)

    x, first = 1, Counter()
    for _ in range(20_000):
        raffle, winners = Raffle(tickets), []
        for _ in range(3):
            x = x * 48271 % 2147483647
            winners.append(raffle.draw(x))
        first[winners[0]] += 1
    print("last raffle:", *winners)
    shares = [f"{name} {100 * first[name] / 20_000:.1f}%" for name in tickets]
    print("won first prize:", ", ".join(shares))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Draw a name. Twice as many tickets means twice the chance.
struct Raffle {
    tickets: Vec<(&'static str, i64)>,
    sums: Vec<i64>,
    left: i64,
}

impl Raffle {
    fn new(tickets: &[(&'static str, i64)]) -> Self {
        let sums = vec![0; tickets.len() + 1];
        let mut raffle = Raffle {
            tickets: tickets.to_vec(),
            sums,
            left: 0,
        };
        for (i, &(_, count)) in tickets.iter().enumerate() {
            raffle.change(i + 1, count);
        }
        raffle
    }

    fn change(&mut self, mut i: usize, amount: i64) {
        self.left += amount;
        while i < self.sums.len() {
            self.sums[i] += amount;
            i += i & i.wrapping_neg();
        }
    }

    /// Tickets are numbered from 1, in the order of the names.
    fn owner(&self, mut ticket: i64) -> usize {
        let (mut i, mut step) = (0, self.sums.len().next_power_of_two());
        while step > 0 {
            if i + step < self.sums.len() && self.sums[i + step] < ticket {
                i += step;
                ticket -= self.sums[i];
            }
            step /= 2;
        }
        i + 1
    }

    /// `number` is a random number. Whoever wins is out of the raffle.
    fn draw(&mut self, number: i64) -> &'static str {
        let i = self.owner(number % self.left + 1);
        let (name, count) = self.tickets[i - 1];
        self.change(i, -count);
        name
    }
}

fn main() {
    let tickets = [("ada", 1), ("bob", 5), ("cyd", 2), ("dan", 10), ("eve", 2)];
    let raffle = Raffle::new(&tickets);
    let owners = [1, 6, 7, 18, 20].map(|t| tickets[raffle.owner(t) - 1].0);
    println!("owners of ticket 1, 6, 7, 18, 20: {}", owners.join(" "));

    let (mut x, mut first, mut winners) = (1, [0; 5], [""; 3]);
    for _ in 0..20_000 {
        let mut raffle = Raffle::new(&tickets);
        for winner in &mut winners {
            x = x * 48271 % 2147483647;
            *winner = raffle.draw(x);
        }
        first[tickets.iter().position(|t| t.0 == winners[0]).unwrap()] += 1;
    }
    println!("last raffle: {}", winners.join(" "));
    let shares: Vec<_> = tickets
        .iter()
        .zip(first)
        .map(|((name, _), count)| format!("{name} {:.1}%", 100.0 * count as f64 / 20_000.0))
        .collect();
    println!("won first prize: {}", shares.join(", "));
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

type Entry struct {
	name    string
	tickets int
}

// Raffle draws a name. Twice as many tickets means twice the chance.
type Raffle struct {
	entries []Entry
	sums    []int
	left    int
}

func newRaffle(entries []Entry) *Raffle {
	r := &Raffle{entries: entries, sums: make([]int, len(entries)+1)}
	for i, e := range entries {
		r.change(i+1, e.tickets)
	}
	return r
}

func (r *Raffle) change(i, amount int) {
	r.left += amount
	for ; i < len(r.sums); i += i & -i {
		r.sums[i] += amount
	}
}

// owner: tickets are numbered from 1, in the order of the names.
func (r *Raffle) owner(ticket int) int {
	i, step := 0, 1
	for step < len(r.sums) {
		step *= 2
	}
	for ; step > 0; step /= 2 {
		if i+step < len(r.sums) && r.sums[i+step] < ticket {
			i += step
			ticket -= r.sums[i]
		}
	}
	return i + 1
}

// draw takes a random number. Whoever wins is out of the raffle.
func (r *Raffle) draw(number int) string {
	i := r.owner(number%r.left + 1)
	r.change(i, -r.entries[i-1].tickets)
	return r.entries[i-1].name
}

func main() {
	entries := []Entry{{"ada", 1}, {"bob", 5}, {"cyd", 2}, {"dan", 10}, {"eve", 2}}
	raffle := newRaffle(entries)
	var owners []string
	for _, ticket := range []int{1, 6, 7, 18, 20} {
		owners = append(owners, entries[raffle.owner(ticket)-1].name)
	}
	fmt.Println("owners of ticket 1, 6, 7, 18, 20:", strings.Join(owners, " "))

	x, first, winners := 1, map[string]int{}, make([]string, 3)
	for range 20_000 {
		raffle := newRaffle(entries)
		for i := range winners {
			x = x * 48271 % 2147483647
			winners[i] = raffle.draw(x)
		}
		first[winners[0]]++
	}
	fmt.Println("last raffle:", strings.Join(winners, " "))
	var shares []string
	for _, e := range entries {
		shares = append(shares, fmt.Sprintf("%s %.1f%%", e.name, 100*float64(first[e.name])/20_000))
	}
	fmt.Println("won first prize:", strings.Join(shares, ", "))
}
```

</div>
</div>
{% endraw %}

```text
owners of ticket 1, 6, 7, 18, 20: ada bob cyd dan eve
last raffle: bob cyd eve
won first prize: ada 5.0%, bob 25.1%, cyd 10.1%, dan 49.7%, eve 10.0%
```

20 tickets in total, 10 of them Dan's, so he should win first prize half of the time. He did, in 49.7 percent of 20,000 raffles.

This is how to draw at random with weights that change: servers with different capacity, advertisements with a budget, enemies in a game with changing odds. If the weights never change, running totals and [binary search](/algorithms/searching/binary-search/) are enough.

## Where it is used

- **Compression.** That was Fenwick's own reason. *Arithmetic coding* has to know, for each letter, how often all letters before it have occurred, and the counts change with each letter.
- **Statistics**, to compare rankings, as in the first problem.
- **Order books and leaderboards**: how many players have more than 1,200 points?
- **Sampling with changing weights**, as in the second problem.
- **Programming contests**, because it is written in a minute.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Sums or counts from the start up to a position, with changes in between.
- "How many so far are smaller than this one?"
- Memory is tight, or the code should be short.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- The smallest or largest of a stretch. Use a segment tree.
- The data does not change. Use running totals.
- Positions are inserted in the middle.

</div>
</div>

## Drawbacks

- **Only for what can be subtracted**: sums, counts, XOR.
- **You cannot see the values.** Place 4 shows the sum of four hours. To read one value, subtract two totals, or keep the list.
- **Positions must be small whole numbers.** For names or large numbers, number them first, as the raffle does.
- **Hard to read** for those who do not know it. Leave a comment with its name.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Smallest, largest, or more complicated questions | [Segment tree](/data-structures/trees/segment-tree/) | Works for everything that can be combined. |
| No changes | [Prefix sums](/algorithms/lists/prefix-sums/) | One subtraction. |
| Keys unknown in advance | [Balanced tree](/data-structures/trees/avl-tree/) with sizes | It grows with the keys. |
| A few hundred values | A plain loop | Simple, and fast enough. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "so far", "up to today", and numbers are corrected | Totals from the beginning, with changes. |
| "how many have fewer points than I do?" | Count by value, and not by name. |
| "for each one, how many of the later ones are smaller?" | Go through them backwards, and count as you go. |

**Change one sentence.** "What was the balance on day 200?" If no day is ever corrected, [prefix sums](/algorithms/lists/prefix-sums/) are enough. "Day 17 was wrong, please correct it." Now every total after it changes, and that is a Fenwick tree.

**The question that decides.** Do I get the middle by *subtracting*? The total from 5 to 9 is the total up to 9, minus the total up to 4. With "largest", this does not work.

## Check yourself

<details class="check">
<summary>Which places are read for the total up to 13? Which stretches do they hold?</summary>
<p>13 is <code>1101</code>. Place 13 (13 alone), place 12 (9 to 12), and place 8 (1 to 8).</p>
</details>

<details class="check">
<summary>In a list with 16 places, which places change when you add at position 5?</summary>
<p>5, 6, 8 and 16.</p>
</details>

<details class="check">
<summary>What is <code>12 & -12</code>, and what does it tell you about place 12?</summary>
<p>12 is <code>1100</code>, so it is 4. Place 12 holds the four positions 9 to 12.</p>
</details>

<details class="check">
<summary>Why does an odd place always hold exactly one value?</summary>
<p>An odd number ends in 1 in binary, so its last 1 stands for 1.</p>
</details>

<details class="check">
<summary>You need "how many of the last orders were above 50 euros", for changing limits. What are the positions, and what do you add?</summary>
<p>The positions are amounts. For each order, add 1 at its amount. The answer is the number of all orders minus the total up to 50. And when an order is no longer one of the last, add −1 at its amount.</p>
</details>

## Practice

The expected results are in brackets.

1. **Build in `O(n)`.** Fill the list with the values, and then visit each place only once. (With 1 to 8, the list is `1 3 3 10 5 11 7 36`, the same as with eight calls of `add`)
2. **Read one value** without a second list, in fewer steps than two full totals. (In the tree with 1 to 8, position 8 holds the value 8. It takes 3 steps back from the 36.)
3. **How many smaller ones follow?** For each number in a list, count the smaller ones to its right. (`5 2 6 1` gives `2 1 1 0`, and `3 3 1` gives `1 1 0`)
4. **Change a stretch, read a position.** Add 3 to all hours from 2 to 6, and then ask for a single hour. (The hours 1 to 8 are then `0 3 3 3 3 3 0 0`)
5. **The median of a stream.** Whole numbers from 0 to 1,000 keep arriving. Tell the median at any time. (After each of 5, 15, 1 and 3: `5 5 5 3`, if you take the smaller one of the two in the middle)
6. **In two directions.** A grid of numbers changes. Give the sum of the rectangle from the top left corner to any cell, and then of any rectangle. (With the rows `1 2 3`, `4 5 6` and `7 8 9`, the four cells at the bottom right add up to 28. After the 5 has become 10, they add up to 33.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Go from left to right. Each place adds its own sum to the next one, <code>i + (i & -i)</code>.</p>
<p><strong>2.</strong> Place <code>i</code> holds a few hours, and the last of them is <code>i</code>. So take away the others: walk down from <code>i - 1</code> as for a total, and stop as soon as you reach the hour before the stretch of <code>i</code> begins. That is <code>i - (i & -i)</code>.</p>
<p><strong>3.</strong> Go from right to left. The positions are the values themselves, or their ranks.</p>
<p><strong>4.</strong> Store differences: add 3 at 2, and −3 at 7. The value at a position is then the total up to it.</p>
<p><strong>5.</strong> Count each number at its position. The median is <code>find</code> of half the count.</p>
<p><strong>6.</strong> A Fenwick tree whose places are Fenwick trees: two loops, one inside the other. That gives rectangles from the top left corner. For any other, take the big one, take away the strip above and the strip to the left, and add the corner that was taken away twice.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def built(values: list[int]) -> Fenwick:  # 1. everybody hands on what they have
    tree = Fenwick(len(values))
    tree.sums[1:] = values
    for i in range(1, len(tree.sums)):
        after = i + (i & -i)
        if after < len(tree.sums):
            tree.sums[after] += tree.sums[i]
    return tree


def read(tree: Fenwick, i: int) -> tuple[int, int]:  # 2. (the value, the steps)
    value, steps = tree.sums[i], 0
    start = i - (i & -i)  # the hour before the stretch of i
    i -= 1
    while i > start:
        value -= tree.sums[i]
        i -= i & -i
        steps += 1
    return value, steps


def smaller_after(numbers: list[int]) -> list[int]:  # 3. from right to left
    order = sorted(set(numbers))
    ranks = {number: i for i, number in enumerate(order, start=1)}
    seen, out = Fenwick(len(ranks)), []
    for number in reversed(numbers):
        out.append(seen.total(ranks[number] - 1))
        seen.add(ranks[number], 1)
    return out[::-1]


class Hours:  # 4. store only where something changes
    def __init__(self, hours: int) -> None:
        self.changes = Fenwick(hours + 1)

    def add(self, first: int, last: int, amount: int) -> None:
        self.changes.add(first, amount)
        self.changes.add(last + 1, -amount)

    def at(self, hour: int) -> int:
        return self.changes.total(hour)


class Median:  # 5. position 1 stands for the number 0
    def __init__(self) -> None:
        self.seen, self.count = Fenwick(1001), 0

    def add(self, number: int) -> int:
        self.seen.add(number + 1, 1)
        self.count += 1
        return self.seen.find((self.count + 1) // 2) - 1


class Grid:  # 6. each row of the tree is a tree
    def __init__(self, rows: int, columns: int) -> None:
        self.rows = [Fenwick(columns) for _ in range(rows + 1)]

    def add(self, r: int, c: int, amount: int) -> None:
        while r < len(self.rows):
            self.rows[r].add(c, amount)
            r += r & -r

    def corner(self, r: int, c: int) -> int:
        """The sum of the rectangle from the top left corner to (r, c)."""
        result = 0
        while r > 0:
            result += self.rows[r].total(c)
            r -= r & -r
        return result

    def rectangle(self, top: int, left: int, bottom: int, right: int) -> int:
        return (
            self.corner(bottom, right)
            - self.corner(top - 1, right)
            - self.corner(bottom, left - 1)
            + self.corner(top - 1, left - 1)  # taken away twice
        )


if __name__ == "__main__":
    tree = built([1, 2, 3, 4, 5, 6, 7, 8])
    one_by_one = Fenwick(8)
    for i in range(1, 9):
        one_by_one.add(i, i)
    print(tree.sums[1:], tree.sums == one_by_one.sums)
    print(read(tree, 8), [read(tree, i)[0] for i in range(1, 9)])
    print(smaller_after([5, 2, 6, 1]), smaller_after([3, 3, 1]))
    hours = Hours(8)
    hours.add(2, 6, 3)
    print([hours.at(hour) for hour in range(1, 9)])
    median = Median()
    print([median.add(number) for number in (5, 15, 1, 3)])
    grid = Grid(3, 3)
    for r in range(1, 4):
        for c in range(1, 4):
            grid.add(r, c, 3 * (r - 1) + c)
    print(grid.rectangle(2, 2, 3, 3), end=" ")
    grid.add(2, 2, 5)
    print(grid.rectangle(2, 2, 3, 3))
```

</details>
