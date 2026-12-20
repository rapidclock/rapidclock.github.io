---
title: Segment Tree
description: A tree of precomputed answers over halves, quarters and eighths of an array, so that any range sum, minimum or maximum takes O(log n) even while values keep changing.
level: Advanced
time: 20 min
prereqs:
  - /data-structures/trees/binary-tree/
  - /data-structures/trees/heaps/
next:
  - /data-structures/trees/fenwick-tree/
  - /algorithms/lists/sliding-window/
---

## The problem

You have an array of numbers that keeps changing: stock prices per minute, free seats per row in a stadium, CPU load per server. You need to answer questions about *ranges* of it, over and over:

- What is the total from index 2 to index 6?
- What is the minimum between minute 100 and minute 400?

Summing the range directly costs `O(n)` per question. A prefix-sum array answers sums in `O(1)`, but a single changed value forces you to rebuild it in `O(n)`. With many updates *and* many queries, both approaches are too slow.

A segment tree splits the difference: both queries and updates take `O(log n)`.

## Building the idea

### Step 1: Precompute answers for big chunks

Store the sum of the whole array. Then the sum of each half. Then each quarter, each eighth, all the way down to single elements. Arrange these as a binary tree: the root covers `[0..n-1]`, and each node's two children cover the left and right halves of its range. The leaves are the array itself.

### Step 2: Answer a range from a few stored chunks

To get the sum of `[l..r]`, start at the root and, at each node, compare its range with the query:

- **Completely outside** the query: contributes nothing. Return 0 and don't go further.
- **Completely inside** the query: its stored sum is exactly what we need for this piece. Return it and don't go further.
- **Partly overlapping**: split the question between the two children and add their answers.

On each level of the tree, at most two nodes are partly overlapping (the ones containing the range's left and right edges), so the walk touches `O(log n)` nodes.

### Step 3: Update along one path

Changing `a[i]` changes exactly the nodes whose range contains `i`, which is the single path from leaf `i` up to the root. Update the leaf, then recompute each ancestor from its two children. That's `log2(n) + 1` nodes.

### Step 4: Store it in an array like a heap

The tree is complete, so it fits in an array with [heap-style indexing]({{ '/data-structures/trees/heaps/' | relative_url }}). The compact layout used here puts the root at index 1, children of `i` at `2i` and `2i + 1`, and the leaves at `n..2n-1`. It needs exactly `2n` slots and allows a loop-based (non-recursive) implementation.

### Step 5: Swap in any combining operation

Nothing above depends on "sum" specifically. Any operation that is **associative**, where `(a ∘ b) ∘ c = a ∘ (b ∘ c)`, works: minimum, maximum, greatest common divisor, bitwise OR, or "the count and position of the maximum". That generality is the segment tree's superpower.

## Try it yourself

{% include viz.html type="segment-tree" %}

Worth trying:

1. Query **2 to 6**. Count the teal boxes: the answer is assembled from just a few stored sums.
2. Query **0 to 7**. The root alone answers it.
3. Set index **3** to **10**, then run the same query again. Only one path changed.

## Operations and their cost

| Operation | Time | Notes |
| --- | --- | --- |
| Build | `O(n)` | Fill leaves, then each parent from its children. |
| Range query | `O(log n)` | At most about `2 log2 n` nodes contribute. |
| Point update | `O(log n)` | One leaf-to-root path. |
| Range update (add `x` to `[l..r]`) | `O(log n)` with lazy propagation | Store pending updates at nodes and push them down only when needed. |

Space is `O(n)`: `2n` slots in the iterative layout, up to `4n` in the recursive one.

## Implementation

The bottom-up version below is short, fast, and avoids recursion. The query loop walks `l` and `r` toward each other, collecting a node whenever the boundary sits on its edge.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class SegmentTree:
    """Range-combine queries and point updates. Default combine is sum."""

    def __init__(self, values, combine=lambda a, b: a + b, identity=0):
        self.n = len(values)
        self.f, self.e = combine, identity
        self.t = [identity] * self.n + list(values)
        for i in range(self.n - 1, 0, -1):
            self.t[i] = self.f(self.t[2 * i], self.t[2 * i + 1])

    def update(self, i, value):
        i += self.n
        self.t[i] = value
        while i > 1:
            i //= 2
            self.t[i] = self.f(self.t[2 * i], self.t[2 * i + 1])

    def query(self, l, r):
        """Combine values in [l, r] inclusive."""
        left_acc, right_acc = self.e, self.e
        l += self.n
        r += self.n + 1
        while l < r:
            if l & 1:  # l is a right child: take it, then step past it
                left_acc = self.f(left_acc, self.t[l])
                l += 1
            if r & 1:  # r-1 is a left child boundary
                r -= 1
                right_acc = self.f(self.t[r], right_acc)
            l //= 2
            r //= 2
        return self.f(left_acc, right_acc)


if __name__ == "__main__":
    st = SegmentTree([5, 3, 7, 2, 9, 4, 6, 1])
    print(st.query(2, 6))  # 28
    st.update(3, 10)
    print(st.query(2, 6))  # 36

    mins = SegmentTree([5, 3, 7, 2, 9], combine=min, identity=float("inf"))
    print(mins.query(0, 2), mins.query(2, 4))  # 3 2
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Range queries for any associative operation, with point updates.
struct SegmentTree<T: Copy, F: Fn(T, T) -> T> {
    n: usize,
    t: Vec<T>,
    f: F,
    identity: T,
}

impl<T: Copy, F: Fn(T, T) -> T> SegmentTree<T, F> {
    fn new(values: &[T], f: F, identity: T) -> Self {
        let n = values.len();
        let mut t = vec![identity; 2 * n];
        t[n..].copy_from_slice(values);
        for i in (1..n).rev() {
            t[i] = f(t[2 * i], t[2 * i + 1]);
        }
        SegmentTree { n, t, f, identity }
    }

    fn update(&mut self, i: usize, value: T) {
        let mut i = i + self.n;
        self.t[i] = value;
        while i > 1 {
            i /= 2;
            self.t[i] = (self.f)(self.t[2 * i], self.t[2 * i + 1]);
        }
    }

    /// Combine values in l..=r.
    fn query(&self, l: usize, r: usize) -> T {
        let (mut acc_l, mut acc_r) = (self.identity, self.identity);
        let (mut l, mut r) = (l + self.n, r + self.n + 1);
        while l < r {
            if l & 1 == 1 {
                acc_l = (self.f)(acc_l, self.t[l]);
                l += 1;
            }
            if r & 1 == 1 {
                r -= 1;
                acc_r = (self.f)(self.t[r], acc_r);
            }
            l /= 2;
            r /= 2;
        }
        (self.f)(acc_l, acc_r)
    }
}

fn main() {
    let mut sums = SegmentTree::new(&[5, 3, 7, 2, 9, 4, 6, 1], |a, b| a + b, 0);
    println!("{}", sums.query(2, 6)); // 28
    sums.update(3, 10);
    println!("{}", sums.query(2, 6)); // 36

    let mins = SegmentTree::new(&[5, 3, 7, 2, 9], i32::min, i32::MAX);
    println!("{} {}", mins.query(0, 2), mins.query(2, 4)); // 3 2
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
)

// SegmentTree supports range queries for any associative combine function.
type SegmentTree[T any] struct {
	n        int
	t        []T
	combine  func(a, b T) T
	identity T
}

func NewSegmentTree[T any](values []T, combine func(a, b T) T, identity T) *SegmentTree[T] {
	n := len(values)
	t := make([]T, 2*n)
	for i := range t[:n] {
		t[i] = identity
	}
	copy(t[n:], values)
	for i := n - 1; i >= 1; i-- {
		t[i] = combine(t[2*i], t[2*i+1])
	}
	return &SegmentTree[T]{n, t, combine, identity}
}

func (s *SegmentTree[T]) Update(i int, v T) {
	i += s.n
	s.t[i] = v
	for i > 1 {
		i /= 2
		s.t[i] = s.combine(s.t[2*i], s.t[2*i+1])
	}
}

// Query combines values in [l, r] inclusive.
func (s *SegmentTree[T]) Query(l, r int) T {
	accL, accR := s.identity, s.identity
	l, r = l+s.n, r+s.n+1
	for l < r {
		if l&1 == 1 {
			accL = s.combine(accL, s.t[l])
			l++
		}
		if r&1 == 1 {
			r--
			accR = s.combine(s.t[r], accR)
		}
		l /= 2
		r /= 2
	}
	return s.combine(accL, accR)
}

func main() {
	sums := NewSegmentTree([]int{5, 3, 7, 2, 9, 4, 6, 1}, func(a, b int) int { return a + b }, 0)
	fmt.Println(sums.Query(2, 6)) // 28
	sums.Update(3, 10)
	fmt.Println(sums.Query(2, 6)) // 36

	mins := NewSegmentTree([]int{5, 3, 7, 2, 9}, func(a, b int) int { return min(a, b) }, math.MaxInt)
	fmt.Println(mins.Query(0, 2), mins.Query(2, 4)) // 3 2
}
```

</div>
</div>

### Mistakes that bite

- **Inclusive versus exclusive ranges.** Decide once whether `r` is inclusive, document it, and convert at the boundary. Most segment tree bugs are off-by-one errors here.
- **Wrong identity value.** The identity must not change a result: 0 for sum, `+∞` for minimum, `−∞` for maximum, 0 for gcd. Using 0 for a minimum tree silently returns 0 for everything.
- **Non-commutative operations in the bottom-up loop.** If order matters (matrix products, string concatenation), keep separate left and right accumulators, as the examples do.
- **Forgetting to push lazy updates down** before reading or splitting a node in a range-update tree.

## Where it is used

- **Competitive programming and interviews.** The go-to structure for "range query plus point update" problems: range sums, minimums, counting inversions, skyline problems.
- **Computational geometry.** Rectangle area union and segment-intersection sweeps use segment trees over coordinates.
- **Time-series and monitoring tools.** Precomputed aggregates over power-of-two time buckets, the same idea, let dashboards zoom and pan across long histories without rescanning raw data.
- **Databases and analytics engines.** Range-aggregate indexes and the "sparse index plus min/max per block" metadata in columnar formats (Parquet's page statistics, ClickHouse's skip indexes) apply the same divide-and-summarize principle to skip data that can't match a query.
- **Games and simulations.** Querying the strongest unit or the highest terrain in a region of a lane or strip.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- Many range queries mixed with many updates.
- The question is min, max, gcd, or something else a [Fenwick tree]({{ '/data-structures/trees/fenwick-tree/' | relative_url }}) can't do easily.
- You need range updates (with lazy propagation) as well as range queries.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- The array never changes. A prefix-sum array (for sums) or sparse table (for min and max) answers in `O(1)`.
- You only need prefix sums with point updates. A Fenwick tree is smaller and simpler.
- There are few queries. Just loop over the range.

</div>
</div>

## Drawbacks

- **More code and more memory** (`2n` to `4n` slots) than a Fenwick tree.
- **Easy to get boundaries wrong**, especially with lazy propagation.
- **Fixed size.** Inserting a new position in the middle means rebuilding; use a balanced BST with subtree aggregates if the sequence itself changes shape.
- **Only associative operations.** "Median of a range", for example, needs a different structure (a merge-sort tree or wavelet tree).

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Prefix or range sums with point updates | [Fenwick tree][fenwick-tree] | Half the memory, about ten lines of code. |
| Range sums on a static array | Prefix sums | `O(1)` query after `O(n)` setup. |
| Range min or max on a static array | Sparse table | `O(1)` query after `O(n log n)` setup. |
| Inserts and deletes in the middle | Balanced BST augmented with subtree sums | Keeps aggregates while the sequence changes length. |
| Fixed-size moving windows | [Sliding window][sliding-window] with a monotonic deque | `O(1)` amortized per step, no tree. |

## Check yourself

<details class="check">
<summary>Why are at most two nodes per level partly inside a query range?</summary>
<p>A range has only two edges. Nodes on one level don't overlap, so only the node containing the left edge and the node containing the right edge can be cut by the range. Every other node is entirely inside or entirely outside.</p>
</details>

<details class="check">
<summary>What identity should a "maximum" segment tree use?</summary>
<p>Negative infinity (or the smallest value of your type), so that combining it with any real value returns that value.</p>
</details>

<details class="check">
<summary>With <code>n = 8</code>, which tree indexes change when <code>a[5]</code> is updated in the 1-based layout?</summary>
<p>Leaf 8 + 5 = 13, then 6, 3 and 1.</p>
</details>

[fenwick-tree]: <{{ '/data-structures/trees/fenwick-tree/' | relative_url }}>
[sliding-window]: <{{ '/algorithms/lists/sliding-window/' | relative_url }}>
