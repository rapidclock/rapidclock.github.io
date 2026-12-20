---
title: Fenwick Tree
description: Also called a binary indexed tree. An array where each slot stores a sum over a stretch whose length is set by the binary digits of its index, giving O(log n) prefix sums and updates in about ten lines of code.
level: Advanced
time: 16 min
prereqs:
  - /data-structures/trees/segment-tree/
next:
  - /data-structures/misc/union-find/
  - /algorithms/lists/sliding-window/
---

## The problem

You keep running totals over a sequence that changes: points per player as matches finish, sales per day as late orders arrive, how many smaller numbers appear before each position in a list. Two operations dominate:

- **Add** an amount to one position.
- **Prefix sum**: the total of positions `1` through `i` (and from that, any range `[l..r]` as `prefix(r) − prefix(l − 1)`).

A plain array makes add `O(1)` and prefix sums `O(n)`. A prefix-sum array flips it: sums are `O(1)` but one add means rewriting everything after it. A [segment tree]({{ '/data-structures/trees/segment-tree/' | relative_url }}) does both in `O(log n)` but needs twice the memory and noticeably more code.

Peter Fenwick's 1994 structure gets the same `O(log n)` for both, in a single array the size of the input.

## Building the idea

### Step 1: Let each slot own a stretch

Use 1-based indexes. Slot `t[i]` stores the sum of a stretch of the array that *ends* at `i`. The stretch's length is the value of the lowest set bit of `i`, written `lowbit(i)`:

| `i` | binary | `lowbit(i)` | `t[i]` covers |
| --- | --- | --- | --- |
| 1 | 0001 | 1 | `a[1]` |
| 2 | 0010 | 2 | `a[1..2]` |
| 3 | 0011 | 1 | `a[3]` |
| 4 | 0100 | 4 | `a[1..4]` |
| 6 | 0110 | 2 | `a[5..6]` |
| 8 | 1000 | 8 | `a[1..8]` |

In code, `lowbit(i)` is `i & -i`, a single instruction on two's-complement machines.

### Step 2: A prefix sum strips bits

Any prefix `1..i` can be split into stretches that the slots already store. Start at `t[i]`: it covers the last `lowbit(i)` elements. What's left is the prefix `1..i − lowbit(i)`. Repeat. Each step clears the lowest 1 bit of `i`, so the loop runs once per 1 bit: at most `log2(n) + 1` steps.

For `i = 7` (0111): `t[7]` covers `a[7]`, `t[6]` covers `a[5..6]`, `t[4]` covers `a[1..4]`. Three slots, three 1 bits.

### Step 3: An update adds bits

When `a[i]` changes, every slot whose stretch includes `i` must change too. Those are found by going the other way: add `lowbit(i)` to `i` and repeat until past the end. Again at most `log2(n) + 1` steps.

### Step 4: It's a tree, just an invisible one

Draw an edge from each slot to the next one an update would visit and you get a tree, hence the name binary indexed tree. You never store that tree; the binary digits of the index *are* the structure.

## Try it yourself

{% include viz.html type="fenwick" %}

Worth trying:

1. Prefix sum up to **7**: three jumps, one per 1 bit in 0111.
2. Prefix sum up to **8**: a single slot already holds the answer.
3. Add **5** at index **3**: watch the update climb 3 → 4 → 8.

## Operations and their cost

| Operation | Time | Notes |
| --- | --- | --- |
| Add to one position | `O(log n)` | Climb by adding `lowbit`. |
| Prefix sum | `O(log n)` | Descend by removing `lowbit`. |
| Range sum `[l..r]` | `O(log n)` | `prefix(r) − prefix(l − 1)`. |
| Build | `O(n)` | Push each slot's value into its parent once. |
| Find smallest `i` with prefix ≥ `k` | `O(log n)` | Binary lifting over the bits, when all values are non-negative. |

Space is exactly `n + 1` numbers.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Fenwick:
    """Prefix sums with point updates. Public API is 0-based."""

    def __init__(self, values):
        self.n = len(values)
        self.t = [0] + list(values)
        for i in range(1, self.n + 1):  # O(n) build
            j = i + (i & -i)
            if j <= self.n:
                self.t[j] += self.t[i]

    def add(self, index, delta):
        i = index + 1
        while i <= self.n:
            self.t[i] += delta
            i += i & -i

    def prefix(self, count):
        """Sum of the first `count` values."""
        total, i = 0, count
        while i > 0:
            total += self.t[i]
            i -= i & -i
        return total

    def range_sum(self, l, r):
        """Sum of values[l..r], inclusive, 0-based."""
        return self.prefix(r + 1) - self.prefix(l)


def count_inversions(xs):
    """Pairs i < j with xs[i] > xs[j], in O(n log n)."""
    rank = {v: k for k, v in enumerate(sorted(set(xs)))}
    seen = Fenwick([0] * len(rank))
    inversions = 0
    for count_so_far, x in enumerate(xs):
        r = rank[x]
        inversions += count_so_far - seen.prefix(r + 1)  # earlier values > x
        seen.add(r, 1)
    return inversions


if __name__ == "__main__":
    f = Fenwick([5, 3, 7, 2, 9, 4, 6, 1])
    print(f.prefix(7), f.range_sum(2, 6))  # 36 28
    f.add(2, 5)
    print(f.range_sum(2, 6))               # 33
    print(count_inversions([3, 1, 2, 5, 4]))  # 3
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Fenwick {
    t: Vec<i64>, // 1-based; t[0] unused
}

impl Fenwick {
    fn new(values: &[i64]) -> Self {
        let n = values.len();
        let mut t = vec![0; n + 1];
        t[1..].copy_from_slice(values);
        for i in 1..=n {
            let j = i + (i & i.wrapping_neg());
            if j <= n {
                t[j] += t[i];
            }
        }
        Fenwick { t }
    }

    fn add(&mut self, index: usize, delta: i64) {
        let mut i = index + 1;
        while i < self.t.len() {
            self.t[i] += delta;
            i += i & i.wrapping_neg();
        }
    }

    /// Sum of the first `count` values.
    fn prefix(&self, count: usize) -> i64 {
        let (mut total, mut i) = (0, count);
        while i > 0 {
            total += self.t[i];
            i -= i & i.wrapping_neg();
        }
        total
    }

    fn range_sum(&self, l: usize, r: usize) -> i64 {
        self.prefix(r + 1) - self.prefix(l)
    }
}

fn main() {
    let mut f = Fenwick::new(&[5, 3, 7, 2, 9, 4, 6, 1]);
    println!("{} {}", f.prefix(7), f.range_sum(2, 6)); // 36 28
    f.add(2, 5);
    println!("{}", f.range_sum(2, 6)); // 33
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// Fenwick supports point adds and prefix sums. The API is 0-based.
type Fenwick struct{ t []int }

func NewFenwick(values []int) *Fenwick {
	n := len(values)
	t := make([]int, n+1)
	copy(t[1:], values)
	for i := 1; i <= n; i++ {
		if j := i + (i & -i); j <= n {
			t[j] += t[i]
		}
	}
	return &Fenwick{t}
}

func (f *Fenwick) Add(index, delta int) {
	for i := index + 1; i < len(f.t); i += i & -i {
		f.t[i] += delta
	}
}

// Prefix returns the sum of the first count values.
func (f *Fenwick) Prefix(count int) int {
	total := 0
	for i := count; i > 0; i -= i & -i {
		total += f.t[i]
	}
	return total
}

func (f *Fenwick) RangeSum(l, r int) int { return f.Prefix(r+1) - f.Prefix(l) }

func main() {
	f := NewFenwick([]int{5, 3, 7, 2, 9, 4, 6, 1})
	fmt.Println(f.Prefix(7), f.RangeSum(2, 6)) // 36 28
	f.Add(2, 5)
	fmt.Println(f.RangeSum(2, 6)) // 33
}
```

</div>
</div>

### Mistakes that bite

- **Using index 0.** `0 & -0` is 0, so a loop starting at 0 never advances and spins forever. Keep the internal array 1-based and convert at the API boundary, as above.
- **Mixing "set" and "add".** A Fenwick tree only supports adding a delta. To set `a[i] = v`, keep a copy of the array and add `v − a[i]`.
- **Expecting min or max.** Subtraction is what makes range sums work (`prefix(r) − prefix(l − 1)`). Minimum has no inverse, so a Fenwick tree can't answer arbitrary range minimums. Use a segment tree.
- **Overflow.** Totals can exceed 32 bits long before individual values do.

## Where it is used

- **Counting problems in algorithms.** Counting inversions (how unsorted a list is), counting smaller elements to the right, and ranking scores as they arrive. The inversion counter above is a classic example.
- **Order statistics.** A Fenwick tree over value counts answers "what is the k-th smallest value seen so far?" in `O(log n)`, which is used in streaming percentiles over bounded ranges.
- **Arithmetic coding and compression.** Fenwick introduced the structure to maintain cumulative symbol frequencies for adaptive arithmetic coding, where the counts change after every symbol.
- **Leaderboards and analytics over bucketed values** such as score ranges or latency buckets, where both the counts and the queries change constantly.
- **2D grids.** A Fenwick tree of Fenwick trees answers rectangle sums with point updates in `O(log² n)`, useful for heat maps and image processing.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- Prefix or range sums (or counts, or XORs) with frequent point updates.
- Memory or code size matters.
- You need cumulative frequencies that keep changing.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- Range minimum or maximum. Use a segment tree.
- The data never changes. Plain prefix sums are `O(1)`.
- You need to insert new positions in the middle of the sequence.

</div>
</div>

## Drawbacks

- **Only invertible operations** (sum, XOR, and products with care) for arbitrary ranges.
- **Not intuitive.** The bit tricks work, but they are harder to explain and debug than a segment tree.
- **Point updates only** in the basic form. Range updates need two trees or a different trick.
- **Fixed size**, set at construction.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Range min, max or gcd with updates | [Segment tree][segment-tree] | Works for any associative operation. |
| Range sums on unchanging data | Prefix-sum array | `O(1)` queries, trivial code. |
| Range updates and range queries | Segment tree with lazy propagation | Handles both directly. |
| Sorted data with ranks and inserts in the middle | Order-statistic tree (balanced BST with subtree sizes) | Supports changing sequence length. |

## Check yourself

<details class="check">
<summary>Which slots does <code>prefix(13)</code> read? (13 = 1101 in binary)</summary>
<p>t[13], then t[12] (1100), then t[8] (1000). Three slots for three 1 bits.</p>
</details>

<details class="check">
<summary>Which slots change when you add to index 5 in a tree of size 16?</summary>
<p>5 (0101), 6 (0110), 8 (1000), 16 (10000).</p>
</details>

<details class="check">
<summary>How do you get the sum of <code>a[4..9]</code>?</summary>
<p>prefix(9) − prefix(3).</p>
</details>

[segment-tree]: <{{ '/data-structures/trees/segment-tree/' | relative_url }}>
