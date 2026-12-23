---
title: Segment Tree
description: Ask for the sum, the smallest or the best of any stretch of a list, while the list keeps changing. A segment tree keeps answers for halves, quarters and eighths, and puts every other answer together from a few of them.
level: Intermediate
time: 45 min
prereqs:
  - /data-structures/trees/binary-tree/
  - /data-structures/trees/heaps/
next:
  - /data-structures/trees/fenwick-tree/
  - /algorithms/lists/prefix-sums/
---

## The problem

A bakery notes its takings hour by hour: 5, 3, 7, 2, 9, 4, 6, 1. The owner keeps asking questions such as "how much from hour 2 to hour 6?" and "which was the weakest hour in that time?". And now and then, an entry is corrected.

There are two simple ways:

- **Add them up each time.** Correcting is instant. A question walks through the whole stretch.
- **Store the answers.** With [running totals](/algorithms/lists/prefix-sums/), any sum is one subtraction. A running total says how much there was up to and including an hour. Here they are 5, 8, 15, 17, 26, 30, 36, 37. The sum from hour 2 to hour 6 is the total up to 6 without the total up to 1: 36 − 8 = 28. But one correction changes all totals after it. And for "the smallest", totals are no help at all, because you cannot subtract a minimum.

For eight hours, who cares. For ten years of readings by the minute, that is 5 million values, and each of the two ways has one side that is far too slow.

We are looking for something in between: **store enough answers that every question is quick, and few enough that every correction is quick too.**

## Building the idea

### Step 1: Store answers for halves of halves

Store the total of everything. Then of each half. Then of each quarter, and so on, down to single hours:

```text
                      37                         0 to 7
               /              \
          17                      20             0 to 3, 4 to 7
        /    \                  /    \
      8        9             13        7         pairs
     / \      / \            / \      / \
    5   3    7   2          9   4    6   1       the hours themselves
```

Each box holds the sum of the two boxes below it. For 8 values that makes 15 boxes. For a million it is about two million. So all these answers together take only **twice as much space as the list**.

### Step 2: Put any answer together from a few boxes

What is the sum from 2 to 6? Go from the top and ask each box: how do you lie compared with "2 to 6"?

- **Entirely outside.** Forget it, and everything below it.
- **Entirely inside.** Take its stored answer. No need to look at what is below.
- **Partly inside.** It cannot answer. Ask both of its children.

The box "0 to 7" is partly inside. So is "0 to 3": of its children, "0 to 1" is outside and "2 to 3" inside, with 9. Of "4 to 7", the child "4 to 5" is inside with 13, and "6 to 7" is partly inside. There, 6 is taken and 1 is not.

The answer is 9 + 13 + 6 = 28. Three boxes in place of five hours. That does not sound like much. But even for half a million values, only about 20 boxes give an answer.

### Step 3: Why it is always so few

Which boxes are *partly* inside? Only those that contain one of the two **ends** of our stretch. On each level there is one box with the left end, and one with the right end. So at most two boxes per level have to be opened further, however long the stretch is.

With 100,000 values there are 18 levels, because the bottom row has room for 131,072. Our program below counts every box it looks at, also those that lie outside. It comes to 59 for an average question.

### Step 4: Correct a value

Hour 3 was not 2 but 10. Who has to know? Only the boxes that contain hour 3: one on each level. Change the lowest, then go up, and compute each box again from its two children. That is 4 boxes here, and 18 for 100,000 values.

### Step 5: It does not have to be a sum

Look again at what we needed. **To compute a box from its two children.** Nothing else. For a sum, that is adding. For the smallest value, it is taking the smaller of the two. Largest value, greatest common divisor, "how many are above 5" all work the same.

More precisely, there are two conditions. The operation must not care how things are grouped: (a + b) + c has to equal a + (b + c). And there must be a value for "nothing" that changes nothing: 0 for sums, infinity for the smallest.

The average does not work directly. The average of two averages is wrong when the halves differ in size. But if each box stores **the sum and the count**, it does. This is the trick to remember: if the answer itself cannot be combined, store a little more, until it can. The first problem below lives from that.

### Step 6: No pointers

The tree has a fixed shape, so an array will do, as for the [heap](/data-structures/trees/heaps/). Box 1 is the top. The children of box `i` are `2i` and `2i + 1`. (The heap used `2i + 1` and `2i + 2`, because it starts counting at 0. Here place 0 stays empty, and the rule gets a little simpler.) The values themselves are in the second half of the array.

For that, the number of values is rounded up to 1, 2, 4, 8, 16 and so on, and the rest is filled with "nothing".

## What people get wrong

- **"The tree has to be balanced after changes."** Its shape never changes. Only the numbers in it do.
- **"A question walks down one path."** It walks down two at most, one to each end.
- **"I need this for sums over data that never changes."** You do not. Running totals are simpler, and answer in one step.
- **"The order of the two children does not matter."** For sums it does not. For joining text, or for the free seats below, it does. Always combine left with right, in that order.
- **"Inserting a value in the middle is easy."** It is not possible. Every position after it would shift. A [balanced tree with sizes](/data-structures/trees/avl-tree/) can do that.

## Try it yourself

{% include viz.html type="segment-tree" %}

1. Ask for the **Sum** from 2 to 6. Compare with Step 2, and count the boxes that were opened in vain.
2. Set **From** to 0 and **To** to 7. How many boxes now? And from 1 to 6, which looks almost the same?
3. Set **Index** to 3 and **New value** to 10, and press **Set index to value**. Which boxes stay as they are?

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Build | `O(n)` | Each box once. |
| Ask about a stretch | `O(log n)` | At most two boxes per level are opened further. |
| Change one value | `O(log n)` | One box per level. |
| Change a whole stretch | `O(log n)` | With a note in each box. See the second problem. |
| Insert or remove a position | Not possible | Build it again. |

Memory: up to four times the list, after rounding up.

## Build it by hand

### Build 1: Fill the boxes

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from collections.abc import Callable


class SegmentTree:
    def __init__(self, values: list[int], combine: Callable[[int, int], int], nothing: int) -> None:
        self.size = 1
        while self.size < len(values):
            self.size *= 2  # a full tree needs 1, 2, 4, 8... places at the bottom
        self.combine, self.nothing = combine, nothing
        self.box = [nothing] * (2 * self.size)
        self.box[self.size : self.size + len(values)] = values
        for i in range(self.size - 1, 0, -1):  # from the bottom up
            self.box[i] = combine(self.box[2 * i], self.box[2 * i + 1])
        self.opened = 0
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct SegmentTree {
    size: usize,
    combine: fn(i64, i64) -> i64,
    nothing: i64,
    boxes: Vec<i64>,
    opened: usize,
}

fn new(values: &[i64], combine: fn(i64, i64) -> i64, nothing: i64) -> Self {
    let size = values.len().next_power_of_two(); // 1, 2, 4, 8... places at the bottom
    let mut boxes = vec![nothing; 2 * size];
    boxes[size..size + values.len()].copy_from_slice(values);
    for i in (1..size).rev() {
        boxes[i] = combine(boxes[2 * i], boxes[2 * i + 1]); // from the bottom up
    }
    SegmentTree {
        size,
        combine,
        nothing,
        boxes,
        opened: 0,
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type SegmentTree struct {
	size    int
	combine func(a, b int) int
	nothing int
	box     []int
	opened  int
}

func newSegmentTree(values []int, combine func(a, b int) int, nothing int) *SegmentTree {
	size := 1
	for size < len(values) {
		size *= 2 // a full tree needs 1, 2, 4, 8... places at the bottom
	}
	box := make([]int, 2*size)
	for i := range box {
		box[i] = nothing
	}
	copy(box[size:], values)
	for i := size - 1; i > 0; i-- { // from the bottom up
		box[i] = combine(box[2*i], box[2*i+1])
	}
	return &SegmentTree{size, combine, nothing, box, 0}
}
```

</div>
</div>

The operation is handed in, together with the value for "nothing". `Callable[[int, int], int]` says: a function that takes two numbers and gives one back. So the same code finds sums, minima and more. `opened` counts the boxes that were looked at. The boxes are filled backwards, so that both children are ready before their parent.

### Build 2: Change a value

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def set(self, index: int, value: int) -> None:
    i = self.size + index
    self.box[i] = value
    while i > 1:
        i //= 2
        self.box[i] = self.combine(self.box[2 * i], self.box[2 * i + 1])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn set(&mut self, index: usize, value: i64) {
    let mut i = self.size + index;
    self.boxes[i] = value;
    while i > 1 {
        i /= 2;
        self.boxes[i] = (self.combine)(self.boxes[2 * i], self.boxes[2 * i + 1]);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (t *SegmentTree) set(index, value int) {
	i := t.size + index
	t.box[i] = value
	for i > 1 {
		i /= 2
		t.box[i] = t.combine(t.box[2*i], t.box[2*i+1])
	}
}
```

</div>
</div>

### Build 3: Ask

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def ask(self, first: int, last: int) -> int:
    """The answer for positions first to last, both included."""
    return self._ask(1, 0, self.size - 1, first, last)

def _ask(self, i: int, low: int, high: int, first: int, last: int) -> int:
    """Box i covers the positions low to high."""
    self.opened += 1
    if high < first or last < low:
        return self.nothing  # entirely outside
    if first <= low and high <= last:
        return self.box[i]  # entirely inside: the stored answer will do
    middle = (low + high) // 2
    left = self._ask(2 * i, low, middle, first, last)
    right = self._ask(2 * i + 1, middle + 1, high, first, last)
    return self.combine(left, right)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The answer for positions first to last, both included.
fn ask(&mut self, first: usize, last: usize) -> i64 {
    self.ask_box(1, 0, self.size - 1, first, last)
}

/// Box i covers the positions low to high.
fn ask_box(&mut self, i: usize, low: usize, high: usize, first: usize, last: usize) -> i64 {
    self.opened += 1;
    if high < first || last < low {
        return self.nothing; // entirely outside
    }
    if first <= low && high <= last {
        return self.boxes[i]; // entirely inside: the stored answer will do
    }
    let middle = (low + high) / 2;
    let left = self.ask_box(2 * i, low, middle, first, last);
    let right = self.ask_box(2 * i + 1, middle + 1, high, first, last);
    (self.combine)(left, right)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// ask gives the answer for positions first to last, both included.
func (t *SegmentTree) ask(first, last int) int {
	return t.askBox(1, 0, t.size-1, first, last)
}

// askBox: box i covers the positions low to high.
func (t *SegmentTree) askBox(i, low, high, first, last int) int {
	t.opened++
	if high < first || last < low {
		return t.nothing // entirely outside
	}
	if first <= low && high <= last {
		return t.box[i] // entirely inside: the stored answer will do
	}
	middle := (low + high) / 2
	left := t.askBox(2*i, low, middle, first, last)
	right := t.askBox(2*i+1, middle+1, high, first, last)
	return t.combine(left, right)
}
```

</div>
</div>

The three cases are the ones from Step 2. `low` and `high` say which positions the box covers. They need not be stored, since they follow from the way down.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
values = [5, 3, 7, 2, 9, 4, 6, 1]
total = SegmentTree(values, lambda a, b: a + b, 0)
least = SegmentTree(values, min, 10**18)
print("boxes:", total.box[1:])
print(f"2 to 6: sum {total.ask(2, 6)}, smallest {least.ask(2, 6)}, {total.opened} boxes opened")
total.set(3, 10)
least.set(3, 10)
print(f"after setting 3 to 10: sum {total.ask(2, 6)}, smallest {least.ask(2, 6)}")

n, x = 100_000, 1
big = SegmentTree([1] * n, lambda a, b: a + b, 0)
for _ in range(1000):
    x = x * 48271 % 2147483647
    first, last = sorted((x % n, x // 7 % n))
    assert big.ask(first, last) == last - first + 1
print(f"100000 values: {big.opened // 1000} boxes opened for each question")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let values = [5, 3, 7, 2, 9, 4, 6, 1];
let mut total = SegmentTree::new(&values, |a, b| a + b, 0);
let mut least = SegmentTree::new(&values, i64::min, i64::MAX);
println!("boxes: {:?}", &total.boxes[1..]);
let (sum, smallest) = (total.ask(2, 6), least.ask(2, 6));
println!(
    "2 to 6: sum {sum}, smallest {smallest}, {} boxes opened",
    total.opened
);
total.set(3, 10);
least.set(3, 10);
let (sum, smallest) = (total.ask(2, 6), least.ask(2, 6));
println!("after setting 3 to 10: sum {sum}, smallest {smallest}");

let (n, mut x) = (100_000, 1);
let mut big = SegmentTree::new(&vec![1; n], |a, b| a + b, 0);
for _ in 0..1000 {
    x = x * 48271 % 2147483647;
    let (first, last) = ((x % n).min(x / 7 % n), (x % n).max(x / 7 % n));
    assert_eq!(big.ask(first, last), (last - first + 1) as i64);
}
println!(
    "100000 values: {} boxes opened for each question",
    big.opened / 1000
);
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
values := []int{5, 3, 7, 2, 9, 4, 6, 1}
add := func(a, b int) int { return a + b }
total := newSegmentTree(values, add, 0)
least := newSegmentTree(values, func(a, b int) int { return min(a, b) }, math.MaxInt)
fmt.Println("boxes:", strings.ReplaceAll(fmt.Sprint(total.box[1:]), " ", ", "))
sum, smallest := total.ask(2, 6), least.ask(2, 6)
fmt.Printf("2 to 6: sum %d, smallest %d, %d boxes opened\n", sum, smallest, total.opened)
total.set(3, 10)
least.set(3, 10)
sum, smallest = total.ask(2, 6), least.ask(2, 6)
fmt.Printf("after setting 3 to 10: sum %d, smallest %d\n", sum, smallest)

n, x := 100_000, 1
ones := make([]int, n)
for i := range ones {
	ones[i] = 1
}
big := newSegmentTree(ones, add, 0)
for range 1000 {
	x = x * 48271 % 2147483647
	first, last := min(x%n, x/7%n), max(x%n, x/7%n)
	if big.ask(first, last) != last-first+1 {
		panic("wrong sum")
	}
}
fmt.Printf("100000 values: %d boxes opened for each question\n", big.opened/1000)
```

</div>
</div>

```text
boxes: [37, 17, 20, 8, 9, 13, 7, 5, 3, 7, 2, 9, 4, 6, 1]
2 to 6: sum 28, smallest 2, 9 boxes opened
after setting 3 to 10: sum 36, smallest 4
100000 values: 59 boxes opened for each question
```

The first line is the picture from Step 1, read from top to bottom. Nine boxes were opened for "2 to 6": three gave an answer, two were outside, and four had to ask their children.

In the large test each value is 1, so the sum must be the length of the stretch. A thousand random questions were checked that way.

**Break it on purpose.**

**Break 1: do not pass the change upwards.** After setting the value, stop.

```text
2 to 6: sum 28, smallest 2, 9 boxes opened
after setting 3 to 10: sum 28, smallest 2
```

The sum is still 28. The box "2 to 3" was asked, and it still knows the old value.

**Break 2: the wrong "nothing".** Use 0 for the smallest value as well.

```text
2 to 6: sum 28, smallest 0, 9 boxes opened
after setting 3 to 10: sum 36, smallest 0
```

Every part outside answers 0, and 0 always wins. "Nothing" must be a value that **loses against everything**.

**Break 3: never use the stored answer.** Allow the case "entirely inside" only at the very bottom, where `low == high`.

```text
100000 values: 61779 boxes opened for each question
```

The answers are all correct, and the tree has become useless. It walks to every single value. **Only the count gives it away**, which is why the program counts.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from collections.abc import Callable


class SegmentTree:
    def __init__(self, values: list[int], combine: Callable[[int, int], int], nothing: int) -> None:
        self.size = 1
        while self.size < len(values):
            self.size *= 2  # a full tree needs 1, 2, 4, 8... places at the bottom
        self.combine, self.nothing = combine, nothing
        self.box = [nothing] * (2 * self.size)
        self.box[self.size : self.size + len(values)] = values
        for i in range(self.size - 1, 0, -1):  # from the bottom up
            self.box[i] = combine(self.box[2 * i], self.box[2 * i + 1])
        self.opened = 0

    def set(self, index: int, value: int) -> None:
        i = self.size + index
        self.box[i] = value
        while i > 1:
            i //= 2
            self.box[i] = self.combine(self.box[2 * i], self.box[2 * i + 1])

    def ask(self, first: int, last: int) -> int:
        """The answer for positions first to last, both included."""
        return self._ask(1, 0, self.size - 1, first, last)

    def _ask(self, i: int, low: int, high: int, first: int, last: int) -> int:
        """Box i covers the positions low to high."""
        self.opened += 1
        if high < first or last < low:
            return self.nothing  # entirely outside
        if first <= low and high <= last:
            return self.box[i]  # entirely inside: the stored answer will do
        middle = (low + high) // 2
        left = self._ask(2 * i, low, middle, first, last)
        right = self._ask(2 * i + 1, middle + 1, high, first, last)
        return self.combine(left, right)


if __name__ == "__main__":
    values = [5, 3, 7, 2, 9, 4, 6, 1]
    total = SegmentTree(values, lambda a, b: a + b, 0)
    least = SegmentTree(values, min, 10**18)
    print("boxes:", total.box[1:])
    print(f"2 to 6: sum {total.ask(2, 6)}, smallest {least.ask(2, 6)}, {total.opened} boxes opened")
    total.set(3, 10)
    least.set(3, 10)
    print(f"after setting 3 to 10: sum {total.ask(2, 6)}, smallest {least.ask(2, 6)}")

    n, x = 100_000, 1
    big = SegmentTree([1] * n, lambda a, b: a + b, 0)
    for _ in range(1000):
        x = x * 48271 % 2147483647
        first, last = sorted((x % n, x // 7 % n))
        assert big.ask(first, last) == last - first + 1
    print(f"100000 values: {big.opened // 1000} boxes opened for each question")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct SegmentTree {
    size: usize,
    combine: fn(i64, i64) -> i64,
    nothing: i64,
    boxes: Vec<i64>,
    opened: usize,
}

impl SegmentTree {
    fn new(values: &[i64], combine: fn(i64, i64) -> i64, nothing: i64) -> Self {
        let size = values.len().next_power_of_two(); // 1, 2, 4, 8... places at the bottom
        let mut boxes = vec![nothing; 2 * size];
        boxes[size..size + values.len()].copy_from_slice(values);
        for i in (1..size).rev() {
            boxes[i] = combine(boxes[2 * i], boxes[2 * i + 1]); // from the bottom up
        }
        SegmentTree {
            size,
            combine,
            nothing,
            boxes,
            opened: 0,
        }
    }

    fn set(&mut self, index: usize, value: i64) {
        let mut i = self.size + index;
        self.boxes[i] = value;
        while i > 1 {
            i /= 2;
            self.boxes[i] = (self.combine)(self.boxes[2 * i], self.boxes[2 * i + 1]);
        }
    }

    /// The answer for positions first to last, both included.
    fn ask(&mut self, first: usize, last: usize) -> i64 {
        self.ask_box(1, 0, self.size - 1, first, last)
    }

    /// Box i covers the positions low to high.
    fn ask_box(&mut self, i: usize, low: usize, high: usize, first: usize, last: usize) -> i64 {
        self.opened += 1;
        if high < first || last < low {
            return self.nothing; // entirely outside
        }
        if first <= low && high <= last {
            return self.boxes[i]; // entirely inside: the stored answer will do
        }
        let middle = (low + high) / 2;
        let left = self.ask_box(2 * i, low, middle, first, last);
        let right = self.ask_box(2 * i + 1, middle + 1, high, first, last);
        (self.combine)(left, right)
    }
}

fn main() {
    let values = [5, 3, 7, 2, 9, 4, 6, 1];
    let mut total = SegmentTree::new(&values, |a, b| a + b, 0);
    let mut least = SegmentTree::new(&values, i64::min, i64::MAX);
    println!("boxes: {:?}", &total.boxes[1..]);
    let (sum, smallest) = (total.ask(2, 6), least.ask(2, 6));
    println!(
        "2 to 6: sum {sum}, smallest {smallest}, {} boxes opened",
        total.opened
    );
    total.set(3, 10);
    least.set(3, 10);
    let (sum, smallest) = (total.ask(2, 6), least.ask(2, 6));
    println!("after setting 3 to 10: sum {sum}, smallest {smallest}");

    let (n, mut x) = (100_000, 1);
    let mut big = SegmentTree::new(&vec![1; n], |a, b| a + b, 0);
    for _ in 0..1000 {
        x = x * 48271 % 2147483647;
        let (first, last) = ((x % n).min(x / 7 % n), (x % n).max(x / 7 % n));
        assert_eq!(big.ask(first, last), (last - first + 1) as i64);
    }
    println!(
        "100000 values: {} boxes opened for each question",
        big.opened / 1000
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"strings"
)

type SegmentTree struct {
	size    int
	combine func(a, b int) int
	nothing int
	box     []int
	opened  int
}

func newSegmentTree(values []int, combine func(a, b int) int, nothing int) *SegmentTree {
	size := 1
	for size < len(values) {
		size *= 2 // a full tree needs 1, 2, 4, 8... places at the bottom
	}
	box := make([]int, 2*size)
	for i := range box {
		box[i] = nothing
	}
	copy(box[size:], values)
	for i := size - 1; i > 0; i-- { // from the bottom up
		box[i] = combine(box[2*i], box[2*i+1])
	}
	return &SegmentTree{size, combine, nothing, box, 0}
}

func (t *SegmentTree) set(index, value int) {
	i := t.size + index
	t.box[i] = value
	for i > 1 {
		i /= 2
		t.box[i] = t.combine(t.box[2*i], t.box[2*i+1])
	}
}

// ask gives the answer for positions first to last, both included.
func (t *SegmentTree) ask(first, last int) int {
	return t.askBox(1, 0, t.size-1, first, last)
}

// askBox: box i covers the positions low to high.
func (t *SegmentTree) askBox(i, low, high, first, last int) int {
	t.opened++
	if high < first || last < low {
		return t.nothing // entirely outside
	}
	if first <= low && high <= last {
		return t.box[i] // entirely inside: the stored answer will do
	}
	middle := (low + high) / 2
	left := t.askBox(2*i, low, middle, first, last)
	right := t.askBox(2*i+1, middle+1, high, first, last)
	return t.combine(left, right)
}

func main() {
	values := []int{5, 3, 7, 2, 9, 4, 6, 1}
	add := func(a, b int) int { return a + b }
	total := newSegmentTree(values, add, 0)
	least := newSegmentTree(values, func(a, b int) int { return min(a, b) }, math.MaxInt)
	fmt.Println("boxes:", strings.ReplaceAll(fmt.Sprint(total.box[1:]), " ", ", "))
	sum, smallest := total.ask(2, 6), least.ask(2, 6)
	fmt.Printf("2 to 6: sum %d, smallest %d, %d boxes opened\n", sum, smallest, total.opened)
	total.set(3, 10)
	least.set(3, 10)
	sum, smallest = total.ask(2, 6), least.ask(2, 6)
	fmt.Printf("after setting 3 to 10: sum %d, smallest %d\n", sum, smallest)

	n, x := 100_000, 1
	ones := make([]int, n)
	for i := range ones {
		ones[i] = 1
	}
	big := newSegmentTree(ones, add, 0)
	for range 1000 {
		x = x * 48271 % 2147483647
		first, last := min(x%n, x/7%n), max(x%n, x/7%n)
		if big.ask(first, last) != last-first+1 {
			panic("wrong sum")
		}
	}
	fmt.Printf("100000 values: %d boxes opened for each question\n", big.opened/1000)
}
```

</div>
</div>

## In your standard library

None of the three languages has one. Before you write one, check whether one of these will do:

| You need | Use |
| --- | --- |
| Sums, and nothing changes | Running totals. Python: `itertools.accumulate`. Rust: `scan`. Go: a loop. |
| Sums, and values change | A [Fenwick tree](/data-structures/trees/fenwick-tree/), which is ten lines |
| The smallest in a window that moves along | [Sliding window](/algorithms/lists/sliding-window/) with a queue |
| The smallest of everything | A [heap](/data-structures/trees/heaps/) |
| Anything else over stretches, with changes | This page |

## Put it to work

### Seats for a group

*A row in a cinema has 15 seats. A group of four wants to sit together. Find the first place for them. People come and go all evening.*

For each stretch of seats we want to know: how long is the longest free row in it? Can we compute that from two halves?

Not from that number alone. If the left half has at most 3 free seats in a row, and the right half too, there may still be 6 in a row **across the middle**. So store a little more: how many seats are free in a row *at the left end*, and how many *at the right end*. Then the row across the middle is "right end of the left half" plus "left end of the right half".

And can those two new numbers be computed from two halves as well? Yes. The left end is that of the left half, unless that half is completely free. Then it goes on into the right half.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from typing import NamedTuple


class Part(NamedTuple):
    """What we know about a stretch of seats."""

    seats: int
    left: int  # free seats in a row, counted from the left end
    right: int  # and from the right end
    best: int  # the longest free row anywhere in it


def join(a: Part, b: Part) -> Part:
    return Part(
        a.seats + b.seats,
        a.left if a.left < a.seats else a.seats + b.left,
        b.right if b.right < b.seats else b.seats + a.right,
        max(a.best, b.best, a.right + b.left),  # perhaps it crosses the border
    )


FREE, TAKEN = Part(1, 1, 1, 1), Part(1, 0, 0, 0)


class Row:
    def __init__(self, seats: int) -> None:
        self.seats = 1
        while self.seats < seats:
            self.seats *= 2  # the bottom row of the tree has 1, 2, 4, 8... places
        extra = self.seats - seats  # places without a seat: nobody can sit there
        self.part = [FREE] * (self.seats + seats) + [TAKEN] * extra
        for i in range(self.seats - 1, 0, -1):
            self.part[i] = join(self.part[2 * i], self.part[2 * i + 1])

    def mark(self, seats: range, state: Part) -> None:
        for seat in seats:
            i = self.seats + seat
            self.part[i] = state
            while i > 1:
                i //= 2
                self.part[i] = join(self.part[2 * i], self.part[2 * i + 1])

    def place_for(self, group: int) -> int | None:
        """The first seat of the leftmost free row that is long enough."""
        if self.part[1].best < group:
            return None
        i, start = 1, 0
        while i < self.seats:
            left, right = self.part[2 * i], self.part[2 * i + 1]
            if left.best >= group:
                i = 2 * i
            elif left.right + right.left >= group:
                return start + left.seats - left.right
            else:
                i, start = 2 * i + 1, start + left.seats
        return start


if __name__ == "__main__":
    row = Row(15)
    row.mark(range(3, 5), TAKEN)
    row.mark(range(9, 10), TAKEN)
    for group in (4, 4, 4, 3):
        seat = row.place_for(group)
        if seat is None:
            print(f"group of {group}: no room, longest free row is {row.part[1].best}")
        else:
            row.mark(range(seat, seat + group), TAKEN)
            print(f"group of {group}: seats {seat} to {seat + group - 1}")
    row.mark(range(3, 6), FREE)
    print(f"seats 3 to 5 given back: longest free row is {row.part[1].best}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::ops::Range;

/// What we know about a stretch of seats.
#[derive(Clone, Copy)]
struct Part {
    seats: usize,
    left: usize,  // free seats in a row, counted from the left end
    right: usize, // and from the right end
    best: usize,  // the longest free row anywhere in it
}

fn join(a: Part, b: Part) -> Part {
    Part {
        seats: a.seats + b.seats,
        left: if a.left < a.seats {
            a.left
        } else {
            a.seats + b.left
        },
        right: if b.right < b.seats {
            b.right
        } else {
            b.seats + a.right
        },
        best: a.best.max(b.best).max(a.right + b.left), // perhaps it crosses the border
    }
}

const FREE: Part = Part {
    seats: 1,
    left: 1,
    right: 1,
    best: 1,
};
const TAKEN: Part = Part {
    seats: 1,
    left: 0,
    right: 0,
    best: 0,
};

struct Row {
    seats: usize, // places in the bottom row of the tree: 1, 2, 4, 8...
    part: Vec<Part>,
}

impl Row {
    fn new(seats: usize) -> Self {
        let places = seats.next_power_of_two();
        let mut part = vec![FREE; 2 * places];
        part[places + seats..].fill(TAKEN); // places without a seat: nobody can sit there
        for i in (1..places).rev() {
            part[i] = join(part[2 * i], part[2 * i + 1]);
        }
        Row {
            seats: places,
            part,
        }
    }

    fn mark(&mut self, seats: Range<usize>, state: Part) {
        for seat in seats {
            let mut i = self.seats + seat;
            self.part[i] = state;
            while i > 1 {
                i /= 2;
                self.part[i] = join(self.part[2 * i], self.part[2 * i + 1]);
            }
        }
    }

    /// The first seat of the leftmost free row that is long enough.
    fn place_for(&self, group: usize) -> Option<usize> {
        if self.part[1].best < group {
            return None;
        }
        let (mut i, mut start) = (1, 0);
        while i < self.seats {
            let (left, right) = (self.part[2 * i], self.part[2 * i + 1]);
            if left.best >= group {
                i = 2 * i;
            } else if left.right + right.left >= group {
                return Some(start + left.seats - left.right);
            } else {
                (i, start) = (2 * i + 1, start + left.seats);
            }
        }
        Some(start)
    }
}

fn main() {
    let mut row = Row::new(15);
    row.mark(3..5, TAKEN);
    row.mark(9..10, TAKEN);
    for group in [4, 4, 4, 3] {
        match row.place_for(group) {
            None => println!(
                "group of {group}: no room, longest free row is {}",
                row.part[1].best
            ),
            Some(seat) => {
                row.mark(seat..seat + group, TAKEN);
                println!("group of {group}: seats {seat} to {}", seat + group - 1);
            }
        }
    }
    row.mark(3..6, FREE);
    println!(
        "seats 3 to 5 given back: longest free row is {}",
        row.part[1].best
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// Part is what we know about a stretch of seats.
type Part struct {
	seats int
	left  int // free seats in a row, counted from the left end
	right int // and from the right end
	best  int // the longest free row anywhere in it
}

func join(a, b Part) Part {
	part := Part{a.seats + b.seats, a.left, b.right, max(a.best, b.best, a.right+b.left)}
	if a.left == a.seats { // all free, so it goes on into b
		part.left = a.seats + b.left
	}
	if b.right == b.seats {
		part.right = b.seats + a.right
	}
	return part
}

var free, taken = Part{1, 1, 1, 1}, Part{1, 0, 0, 0}

type Row struct {
	seats int // places in the bottom row of the tree: 1, 2, 4, 8...
	part  []Part
}

func newRow(seats int) *Row {
	places := 1
	for places < seats {
		places *= 2
	}
	row := &Row{places, make([]Part, 2*places)}
	for i := 2*places - 1; i > 0; i-- {
		if i >= places+seats {
			row.part[i] = taken // a place without a seat: nobody can sit there
		} else if i >= places {
			row.part[i] = free
		} else {
			row.part[i] = join(row.part[2*i], row.part[2*i+1])
		}
	}
	return row
}

// mark sets the seats from first up to, but not including, end.
func (r *Row) mark(first, end int, state Part) {
	for seat := first; seat < end; seat++ {
		i := r.seats + seat
		r.part[i] = state
		for i > 1 {
			i /= 2
			r.part[i] = join(r.part[2*i], r.part[2*i+1])
		}
	}
}

// placeFor finds the first seat of the leftmost free row that is long enough.
func (r *Row) placeFor(group int) (int, bool) {
	if r.part[1].best < group {
		return 0, false
	}
	i, start := 1, 0
	for i < r.seats {
		left, right := r.part[2*i], r.part[2*i+1]
		if left.best >= group {
			i = 2 * i
		} else if left.right+right.left >= group {
			return start + left.seats - left.right, true
		} else {
			i, start = 2*i+1, start+left.seats
		}
	}
	return start, true
}

func main() {
	row := newRow(15)
	row.mark(3, 5, taken)
	row.mark(9, 10, taken)
	for _, group := range []int{4, 4, 4, 3} {
		if seat, ok := row.placeFor(group); ok {
			row.mark(seat, seat+group, taken)
			fmt.Printf("group of %d: seats %d to %d\n", group, seat, seat+group-1)
		} else {
			fmt.Printf("group of %d: no room, longest free row is %d\n", group, row.part[1].best)
		}
	}
	row.mark(3, 6, free)
	fmt.Println("seats 3 to 5 given back: longest free row is", row.part[1].best)
}
```

</div>
</div>

```text
group of 4: seats 5 to 8
group of 4: seats 10 to 13
group of 4: no room, longest free row is 3
group of 3: seats 0 to 2
seats 3 to 5 given back: longest free row is 3
```

To find the place, walk down from the top. Is there enough room in the left half? Go there. If not, does it fit across the middle? If not, go right. No searching, one decision per level.

Fifteen seats do not fill the bottom row of the tree, which has 16 places. So the last place is marked as taken from the start. If you forget that, the program will one day sell a seat that does not exist.

Memory managers face the same question all the time: where are `k` free blocks in a row?

### Are enough boats free?

*A rental has 10 boats. Someone wants 2 of them from 10 to 12. Is that possible, given all bookings so far? And customers may give boats back.*

A booking changes a **whole stretch** of hours at once. Changing each hour separately would be slow for long bookings.

So do for changes what we did for questions: when a box is entirely inside the stretch, write the change down **at that box** and go no further. The note means: "add this to everything below me". Whoever asks later passes the note on the way down and takes it into account.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
NOTHING = -(10**18)  # loses against every real number


class Usage:
    """How many are in use at each hour. Add to a whole stretch, ask for the most."""

    def __init__(self, hours: int) -> None:
        self.hours = 1
        while self.hours < hours:
            self.hours *= 2  # the bottom row has 1, 2, 4, 8... places
        self.extra = [0] * (2 * self.hours)  # added to everything below this box
        self.most = [0] * (2 * self.hours)  # the most in this box, its own extra included

    def add(self, first: int, last: int, amount: int) -> None:
        self._add(1, 0, self.hours - 1, first, last, amount)

    def _add(self, i: int, low: int, high: int, first: int, last: int, amount: int) -> None:
        if high < first or last < low:
            return
        if first <= low and high <= last:  # write it down here, and go no further
            self.extra[i] += amount
            self.most[i] += amount
            return
        middle = (low + high) // 2
        self._add(2 * i, low, middle, first, last, amount)
        self._add(2 * i + 1, middle + 1, high, first, last, amount)
        self.most[i] = self.extra[i] + max(self.most[2 * i], self.most[2 * i + 1])

    def most_in(self, first: int, last: int) -> int:
        return self._most(1, 0, self.hours - 1, first, last)

    def _most(self, i: int, low: int, high: int, first: int, last: int) -> int:
        if high < first or last < low:
            return NOTHING
        if first <= low and high <= last:
            return self.most[i]
        middle = (low + high) // 2
        left = self._most(2 * i, low, middle, first, last)
        right = self._most(2 * i + 1, middle + 1, high, first, last)
        return self.extra[i] + max(left, right)


if __name__ == "__main__":
    boats, usage = 10, Usage(24)
    for first, last, wanted in [(9, 11, 4), (11, 14, 5), (10, 12, 2), (12, 16, 5), (15, 17, 6)]:
        in_use = usage.most_in(first, last)
        if in_use + wanted <= boats:
            usage.add(first, last, wanted)
            answer = "yes"
        else:
            answer = "no"
        print(f"{wanted} boats, {first} to {last}: up to {in_use} are out, so {answer}")
    print("busiest hour of the day:", usage.most_in(0, 23), "boats")
    usage.add(13, 14, -5)  # the second customer comes back two hours early
    print("5 boats back at 13: at 14 o'clock,", usage.most_in(14, 14), "are out")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// How many are in use at each hour. Add to a whole stretch, ask for the most.
const NOTHING: i32 = i32::MIN / 2; // loses against every real number

struct Usage {
    hours: usize,    // places in the bottom row: 1, 2, 4, 8...
    extra: Vec<i32>, // added to everything below this box
    most: Vec<i32>,  // the most in this box, its own extra included
}

type Hours = (usize, usize); // the first and the last hour

impl Usage {
    fn new(hours: usize) -> Self {
        let hours = hours.next_power_of_two();
        Usage {
            hours,
            extra: vec![0; 2 * hours],
            most: vec![0; 2 * hours],
        }
    }

    fn add(&mut self, hours: Hours, amount: i32) {
        self.add_box(1, (0, self.hours - 1), hours, amount);
    }

    fn add_box(&mut self, i: usize, (low, high): Hours, hours: Hours, amount: i32) {
        let (first, last) = hours;
        if high < first || last < low {
            return;
        }
        if first <= low && high <= last {
            self.extra[i] += amount; // write it down here, and go no further
            self.most[i] += amount;
            return;
        }
        let middle = (low + high) / 2;
        self.add_box(2 * i, (low, middle), hours, amount);
        self.add_box(2 * i + 1, (middle + 1, high), hours, amount);
        self.most[i] = self.extra[i] + self.most[2 * i].max(self.most[2 * i + 1]);
    }

    fn most_in(&self, hours: Hours) -> i32 {
        self.most_box(1, (0, self.hours - 1), hours)
    }

    fn most_box(&self, i: usize, (low, high): Hours, hours: Hours) -> i32 {
        let (first, last) = hours;
        if high < first || last < low {
            return NOTHING;
        }
        if first <= low && high <= last {
            return self.most[i];
        }
        let middle = (low + high) / 2;
        let left = self.most_box(2 * i, (low, middle), hours);
        let right = self.most_box(2 * i + 1, (middle + 1, high), hours);
        self.extra[i] + left.max(right)
    }
}

fn main() {
    let (boats, mut usage) = (10, Usage::new(24));
    let requests = [
        (9, 11, 4),
        (11, 14, 5),
        (10, 12, 2),
        (12, 16, 5),
        (15, 17, 6),
    ];
    for (first, last, wanted) in requests {
        let in_use = usage.most_in((first, last));
        let fits = in_use + wanted <= boats;
        if fits {
            usage.add((first, last), wanted);
        }
        let answer = if fits { "yes" } else { "no" };
        println!("{wanted} boats, {first} to {last}: up to {in_use} are out, so {answer}");
    }
    println!("busiest hour of the day: {} boats", usage.most_in((0, 23)));
    usage.add((13, 14), -5); // the second customer comes back two hours early
    println!(
        "5 boats back at 13: at 14 o'clock, {} are out",
        usage.most_in((14, 14))
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

const nothing = -1 << 60 // loses against every real number

// Usage: how many are in use at each hour. Add to a whole stretch, ask for the most.
type Usage struct {
	hours int   // places in the bottom row: 1, 2, 4, 8...
	extra []int // added to everything below this box
	most  []int // the most in this box, its own extra included
}

func newUsage(hours int) *Usage {
	places := 1
	for places < hours {
		places *= 2
	}
	return &Usage{places, make([]int, 2*places), make([]int, 2*places)}
}

func (u *Usage) add(first, last, amount int) { u.addBox(1, 0, u.hours-1, first, last, amount) }

func (u *Usage) addBox(i, low, high, first, last, amount int) {
	if high < first || last < low {
		return
	}
	if first <= low && high <= last { // write it down here, and go no further
		u.extra[i] += amount
		u.most[i] += amount
		return
	}
	middle := (low + high) / 2
	u.addBox(2*i, low, middle, first, last, amount)
	u.addBox(2*i+1, middle+1, high, first, last, amount)
	u.most[i] = u.extra[i] + max(u.most[2*i], u.most[2*i+1])
}

func (u *Usage) mostIn(first, last int) int { return u.mostBox(1, 0, u.hours-1, first, last) }

func (u *Usage) mostBox(i, low, high, first, last int) int {
	if high < first || last < low {
		return nothing
	}
	if first <= low && high <= last {
		return u.most[i]
	}
	middle := (low + high) / 2
	left := u.mostBox(2*i, low, middle, first, last)
	right := u.mostBox(2*i+1, middle+1, high, first, last)
	return u.extra[i] + max(left, right)
}

func main() {
	boats, usage := 10, newUsage(24)
	for _, r := range [][3]int{{9, 11, 4}, {11, 14, 5}, {10, 12, 2}, {12, 16, 5}, {15, 17, 6}} {
		first, last, wanted := r[0], r[1], r[2]
		inUse, answer := usage.mostIn(first, last), "no"
		if inUse+wanted <= boats {
			usage.add(first, last, wanted)
			answer = "yes"
		}
		fmt.Printf("%d boats, %d to %d: up to %d are out, so %s\n", wanted, first, last, inUse, answer)
	}
	fmt.Println("busiest hour of the day:", usage.mostIn(0, 23), "boats")
	usage.add(13, 14, -5) // the second customer comes back two hours early
	fmt.Println("5 boats back at 13: at 14 o'clock,", usage.mostIn(14, 14), "are out")
}
```

</div>
</div>
{% endraw %}

```text
4 boats, 9 to 11: up to 0 are out, so yes
5 boats, 11 to 14: up to 4 are out, so yes
2 boats, 10 to 12: up to 9 are out, so no
5 boats, 12 to 16: up to 5 are out, so yes
6 boats, 15 to 17: up to 5 are out, so no
busiest hour of the day: 10 boats
5 boats back at 13: at 14 o'clock, 5 are out
```

The third request fails because at 11 o'clock, 9 boats are out already. The fourth one fits exactly.

Boats that come back are a booking with a minus in front, and nothing in the class has to change. Look at `NOTHING`, though. A stretch outside the question must not answer 0 here. Once notes can be negative, a child may well say −5, and a 0 from outside would win against it although nobody asked for those hours. That is Break 2 again.

Books call this *lazy propagation*, usually in a form that hands the notes down to the children later. For adding, that is not needed, because it does not matter in which order things are added. The notes can stay where they are. For "set the whole stretch to 5", the order does matter: the newest note must win. There, a note has to move down to the children before a newer one is written below it.

## Where it is used

- **Booking systems**, for the question "how full is it at the fullest moment between A and B?".
- **Text editors and terminals**, to find the line at a certain height when lines have different heights.
- **Games and graphics.** The *bounding volume hierarchy*, with which a ray finds what it hits, is the same idea in space: each box knows the limits of everything below it.
- **Databases for measurements** store the smallest, largest and sum for each minute, hour and day. A question about a month is put together from days. That is a segment tree with other sizes.
- **Programming contests.** More than anywhere else, honestly.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Questions about stretches **and** changes, both frequent.
- The answer for a stretch follows from the answers for its two halves.
- You want to find the *first* place where something holds.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- The data does not change. Compute answers in advance.
- There are few questions. Just walk through the list. That is fast for thousands of values.
- Positions are inserted and removed.

</div>
</div>

## Drawbacks

- **Fixed length.** Growing means building again.
- **Two to four times the memory** of the list.
- **Slower than it looks for short lists.** Up to a few hundred values, a plain loop wins.
- **You have to write it yourself**, and mistakes at the edges of a stretch are easy to make. Compare with a plain loop on random data.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Sums with changes | [Fenwick tree](/data-structures/trees/fenwick-tree/) | Half the memory and a fraction of the code. |
| Sums without changes | [Prefix sums](/algorithms/lists/prefix-sums/) | One subtraction. |
| A window that only moves forward | [Sliding window](/algorithms/lists/sliding-window/) | `O(1)` per step. |
| Positions come and go | [Balanced tree](/data-structures/trees/avl-tree/) with extra facts in the nodes | It can grow in the middle. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "the highest one between a and b", and values change | A question about a stretch, mixed with changes. |
| "raise all from a to b" | One change for a whole stretch. |
| "from here on, the first one that is at least 5" | Whole blocks can be skipped. |

**Change one sentence.** "The *total* from a to b, and values change." The smaller [Fenwick tree](/data-structures/trees/fenwick-tree/) can do that. "The *largest* from a to b, and values change." You cannot subtract a largest value, so you need this one.

**The question that decides.** If I know the answer for two neighbouring stretches, do I know it for both together? For the largest value, yes. For the value that occurs most often, no.

## Check yourself

<details class="check">
<summary>In the tree of this page, which boxes answer the question "1 to 7"?</summary>
<p>The single hour 1 (3), the pair 2 to 3 (9), and the half 4 to 7 (20). Together 32.</p>
</details>

<details class="check">
<summary>Why can running totals answer sums and not minima?</summary>
<p>From the total up to 6 you can subtract the total up to 1. From the smallest value up to 6 you cannot remove the influence of the first values.</p>
</details>

<details class="check">
<summary>What would each box have to store for the question "what is the average from a to b"?</summary>
<p>The sum and the number of values. Both can be added, and the division happens at the end.</p>
</details>

<details class="check">
<summary>A value changes, but its pair still has the same smallest value. Could you stop going up?</summary>
<p>Yes. If a box has not changed, nothing above it changes. It is a nice shortcut, and changes nothing about the worst case.</p>
</details>

<details class="check">
<summary>In the boats program, why does <code>most_in</code> add <code>extra[i]</code> after asking the children?</summary>
<p>The note at box <code>i</code> applies to everything below, and the children know nothing about it. Whoever passes the box has to add it.</p>
</details>

## Practice

The expected results are in brackets.

1. **Where is it?** Return the position of the smallest value, and not only the value. (In `5 2 8 2 9`, it is position 1, and from position 2 on it is position 3)
2. **How many are above 100?** Ask for any stretch, with changes. (`90 120 130 80 101`: 3 in all, and 1 at the positions 0 to 1. After the first value has become 150: 4 and 2)
3. **The first large value.** Find the first position from `a` onwards with a value of at least `x`. (In `3 1 4 1 5 9 2`: from 3 on, the first value of at least 5 is at 4. From 6 on, there is none.)
4. **The best period.** Values may be negative. Which stretch inside `a` to `b` has the largest sum? (In `2 -5 3 4 -1 6 -9 2`, it is 12 for all of them, and 3 for the positions 0 to 2. In `-4 -2 -7`, it is −2.)
5. **When could it work?** The third customer is flexible. They want 2 boats for three hours in a row, at any time from 10 on. Find the earliest start, with everything booked that the program above has accepted. (15)
6. **Without recursion.** Write `ask` as a loop that goes from the bottom up. (Compare it with `ask` for every stretch of 20 values.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Store pairs of value and position. The smaller pair wins, and with equal values that is the one further left.</p>
<p><strong>2.</strong> Store 1 or 0 for each value, and add.</p>
<p><strong>3.</strong> Store the largest value in each box. Walk down, and skip every box whose largest is too small, and every box that lies completely before <code>a</code>. Ask the left child first. If it finds nothing, come back and ask the right one.</p>
<p><strong>4.</strong> As with the seats: the best from the left end, the best up to the right end, the best anywhere, and the sum. "Nothing" needs a sum of 0 and minus infinity for the other three, so that it can never win. Try it with a list of only negative values as well.</p>
<p><strong>5.</strong> Try the starts 8, 9, 10 and so on, and ask <code>most_in(start, start + 2)</code> for each. When the answer is too high, you know even more than "no": the full hour blocks every start up to itself. So also store <em>where</em> the busiest hour is, and jump to the hour after it.</p>
<p><strong>6.</strong> Start at both ends in the bottom row. If the left end is a right child, take it and move one to the right. The mirror image holds for the right end. Then go up a level with both.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def indexed(values: list[int]) -> SegmentTree:  # 1. pairs of value and position
    pairs = [(value, i) for i, value in enumerate(values)]
    return SegmentTree(pairs, min, (float("inf"), -1))


class Above(SegmentTree):  # 2. add ones and zeros
    def __init__(self, values: list[int], limit: int) -> None:
        self.limit = limit
        ones = [int(value > limit) for value in values]
        super().__init__(ones, lambda a, b: a + b, 0)

    def set(self, index: int, value: int) -> None:
        super().set(index, int(value > self.limit))


# 3. tree of max
def first_from(tree: SegmentTree, a: int, x: int) -> int | None:
    def look(i: int, low: int, high: int) -> int | None:
        if high < a or tree.box[i] < x:
            return None  # too far to the left, or nobody is large enough
        if low == high:
            return low
        middle = (low + high) // 2
        found = look(2 * i, low, middle)
        return found if found is not None else look(2 * i + 1, middle + 1, high)

    return look(1, 0, tree.size - 1)


INF = float("inf")


# 4. (from the left, to the right, best, sum)
def join(a: tuple, b: tuple) -> tuple:
    return (
        max(a[0], a[3] + b[0]),
        max(b[1], b[3] + a[1]),
        max(a[2], b[2], a[1] + b[0]),  # perhaps it crosses the border
        a[3] + b[3],
    )


def periods(values: list[int]) -> SegmentTree:
    parts = [(value, value, value, value) for value in values]
    return SegmentTree(parts, join, (-INF, -INF, -INF, 0))


def ask_in_a_loop(tree: SegmentTree, first: int, last: int) -> int:  # 6.
    left, right = tree.nothing, tree.nothing
    a, b = tree.size + first, tree.size + last
    while a <= b:
        if a % 2 == 1:  # a right child: its parent would reach too far
            left = tree.combine(left, tree.box[a])
            a += 1
        if b % 2 == 0:  # a left child: the same on the other side
            right = tree.combine(tree.box[b], right)
            b -= 1
        a, b = a // 2, b // 2
    return tree.combine(left, right)


if __name__ == "__main__":
    smallest = indexed([5, 2, 8, 2, 9])
    print(smallest.ask(0, 4)[1], smallest.ask(2, 4)[1])
    hot = Above([90, 120, 130, 80, 101], 100)
    print(hot.ask(0, 4), hot.ask(0, 1), end=" ")
    hot.set(0, 150)
    print(hot.ask(0, 4), hot.ask(0, 1))
    largest = SegmentTree([3, 1, 4, 1, 5, 9, 2], max, 0)
    print(first_from(largest, 3, 5), first_from(largest, 6, 5))
    money = periods([2, -5, 3, 4, -1, 6, -9, 2])
    print(money.ask(0, 7)[2], money.ask(0, 2)[2], end=" ")
    print(periods([-4, -2, -7]).ask(0, 2)[2])
    values = [i * i % 23 for i in range(20)]
    for tree in (SegmentTree(values, min, 99), periods(values)):
        for a in range(20):
            for b in range(a, 20):
                assert ask_in_a_loop(tree, a, b) == tree.ask(a, b)
    print("the loop gives the same answers")
```

This goes below the program from [Are enough boats free?](#are-enough-boats-free), in place of its last part.

```python
# Goes below the program from "Are enough boats free?".
# 5. are enough boats left over in the busiest hour?
def earliest(usage: Usage, left_over: int, hours: int, start: int) -> int:
    while usage.most_in(start, start + hours - 1) > left_over:
        start += 1
    return start  # after closing time nothing is booked, so this always ends


if __name__ == "__main__":
    usage = Usage(64)
    for first, last, wanted in [(9, 11, 4), (11, 14, 5), (12, 16, 5)]:
        usage.add(first, last, wanted)
    print(earliest(usage, 10 - 2, 3, 10))
```

Exercise 5 tries one start after the other, which is good enough for a day. For a whole year, store the busiest hour next to the number, as in exercise 1. If the hours 10 to 12 do not work because 12 is full, you can go on at 13 at once.

In exercise 6, keep the results from the left and from the right apart, and join them only at the end. For a sum or the smallest value, it makes no difference. In exercise 4, the order counts.

</details>
