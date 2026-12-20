---
title: Two Pointers
description: Walk a sorted sequence with two indexes instead of checking every pair. One comparison rules out a whole row of candidates, turning O(n²) searches into a single O(n) pass.
level: Beginner
time: 14 min
prereqs:
  - /data-structures/lists/linked-list/singly/
next:
  - /algorithms/lists/sliding-window/
  - /data-structures/lists/skip-lists/
---

## The problem

A lot of questions about a list are really questions about *pairs* of its elements:

- Do any two prices add up to exactly the gift card balance?
- Which values appear in both of these sorted lists?
- Is this string the same read forwards and backwards?
- Remove the repeated values from a sorted list, without allocating a new one.

The obvious approach checks every pair. With `n` elements there are `n(n − 1)/2` pairs: 45 for 10 elements, but about 500 billion for a million. The two-pointer technique answers all of the questions above in a single pass, `O(n)`, with no extra memory. The price of admission is that the data is sorted, or has some other order you can exploit.

## Building the idea

### Step 1: Picture every pair as a grid

Take the sorted list `[1, 3, 4, 6, 8, 11, 13, 15]` and a target of 17. Put the left element's index on one axis and the right element's index on the other. Each cell above the diagonal is one pair `(i, j)` with `i < j`. Brute force checks every cell: 28 of them here.

### Step 2: Let one comparison rule out a whole row

Look at the corner pair: the smallest value and the largest, `1 + 15 = 16`. That's too small. Now ask: could `1` be part of *any* answer? Its best possible partner is the largest value there is, 15, and even that falls short. So `1` is useless, and every pair in its row can be crossed off without being checked.

The same logic runs the other way. If the corner pair is too big, then the largest value is too big even with the smallest partner available, so its whole column goes.

### Step 3: Walk inward from both ends

Keep a `left` index at the smallest value still in play and a `right` index at the largest:

<div class="steps" markdown="1">

1. Compute `a[left] + a[right]`.
2. Equal to the target? Done.
3. Too small? `a[left]` can't be in any answer. Move `left` one step right.
4. Too big? `a[right]` can't be in any answer. Move `right` one step left.
5. Stop when the pointers meet. Every pair has been ruled out.

</div>

Every step either finishes or eliminates one value for good, so there are at most `n − 1` steps. That's the entire algorithm, and the argument in Step 2 is why it can never skip the right answer.

### Step 4: The same-direction shape

The pointers don't have to start at opposite ends. In the second common shape, both move left to right at different speeds:

- **Read and write.** To remove duplicates in place, a `read` pointer looks at every element and a `write` pointer marks where the next kept element goes. Everything before `write` is the finished answer.
- **One pointer per list.** To merge two sorted lists or find their common elements, keep one pointer in each and always advance the one pointing at the smaller value.
- **Slow and fast.** On a linked list, a pointer moving one step at a time and another moving two steps will meet if and only if the list has a cycle (Floyd's "tortoise and hare").

### Step 5: Spot when it applies

Two pointers work whenever moving a pointer changes the quantity you care about in a predictable direction. In a sorted array, moving `left` right can only increase the sum and moving `right` left can only decrease it. That predictability, not the sortedness itself, is what makes it safe to throw candidates away. If you can't say which pointer to move and why, the technique doesn't apply.

## Try it yourself

{% include viz.html type="two-pointers" %}

The grid on the right has one cell for every pair. Watch whole rows and columns turn grey from a single comparison. Worth trying:

1. Run the default: the answer `4 + 13` is found after 4 checks out of 28.
2. Set the target to **100**. No pair works, and the pointers meet after 7 checks.
3. Type an unsorted list. It gets sorted first, because the elimination argument depends on order.
4. Switch to **Remove duplicates in place** and watch the kept prefix grow behind `write`.

## Operations and their cost

| Task | Brute force | With two pointers | Extra space |
| --- | --- | --- | --- |
| Pair with a given sum (sorted) | `O(n²)` | `O(n)` | `O(1)` |
| Pair with a given sum (unsorted) | `O(n²)` | `O(n log n)`, sort first | `O(1)` or `O(n)` for the sort |
| Remove duplicates (sorted) | `O(n²)` shifting | `O(n)` | `O(1)` |
| Merge two sorted lists of size `n` and `m` | `O((n + m) log(n + m))` re-sort | `O(n + m)` | `O(n + m)` for the output |
| Three values with a given sum | `O(n³)` | `O(n²)`: fix one, two pointers on the rest | `O(1)` |

## Implementation

Three small functions, one for each shape: inward from both ends, read and write in one list, and one pointer per list.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def pair_with_sum(a, target):
    """Indexes (i, j) with a[i] + a[j] == target in sorted a, or None."""
    left, right = 0, len(a) - 1
    while left < right:
        s = a[left] + a[right]
        if s == target:
            return left, right
        if s < target:
            left += 1   # a[left] is too small to pair with anything
        else:
            right -= 1  # a[right] is too big to pair with anything
    return None


def remove_duplicates(a):
    """Dedupe sorted list a in place. Returns the new length."""
    if not a:
        return 0
    write = 1
    for read in range(1, len(a)):
        if a[read] != a[write - 1]:
            a[write] = a[read]
            write += 1
    del a[write:]
    return write


def common(xs, ys):
    """Values present in both sorted lists."""
    i = j = 0
    out = []
    while i < len(xs) and j < len(ys):
        if xs[i] == ys[j]:
            out.append(xs[i])
            i += 1
            j += 1
        elif xs[i] < ys[j]:
            i += 1
        else:
            j += 1
    return out


def main():
    prices = [1, 3, 4, 6, 8, 11, 13, 15]
    print(pair_with_sum(prices, 17))
    print(pair_with_sum(prices, 100))

    readings = [1, 1, 2, 3, 3, 3, 5, 8, 8]
    n = remove_duplicates(readings)
    print(n, readings)

    print(common([1, 2, 4, 5, 9], [2, 3, 5, 7, 9, 11]))


if __name__ == "__main__":
    main()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Indexes (i, j) with a[i] + a[j] == target in sorted a.
fn pair_with_sum(a: &[i64], target: i64) -> Option<(usize, usize)> {
    if a.is_empty() {
        return None;
    }
    let (mut left, mut right) = (0, a.len() - 1);
    while left < right {
        let s = a[left] + a[right];
        if s == target {
            return Some((left, right));
        }
        if s < target {
            left += 1; // a[left] is too small to pair with anything
        } else {
            right -= 1; // a[right] is too big to pair with anything
        }
    }
    None
}

/// Dedupe a sorted vector in place.
fn remove_duplicates(a: &mut Vec<i64>) {
    if a.is_empty() {
        return;
    }
    let mut write = 1;
    for read in 1..a.len() {
        if a[read] != a[write - 1] {
            a[write] = a[read];
            write += 1;
        }
    }
    a.truncate(write);
}

/// Values present in both sorted slices.
fn common(xs: &[i64], ys: &[i64]) -> Vec<i64> {
    let (mut i, mut j) = (0, 0);
    let mut out = Vec::new();
    while i < xs.len() && j < ys.len() {
        if xs[i] == ys[j] {
            out.push(xs[i]);
            i += 1;
            j += 1;
        } else if xs[i] < ys[j] {
            i += 1;
        } else {
            j += 1;
        }
    }
    out
}

fn main() {
    let prices = [1, 3, 4, 6, 8, 11, 13, 15];
    println!("{:?}", pair_with_sum(&prices, 17));
    println!("{:?}", pair_with_sum(&prices, 100));

    let mut readings = vec![1, 1, 2, 3, 3, 3, 5, 8, 8];
    remove_duplicates(&mut readings);
    println!("{} {:?}", readings.len(), readings);

    println!("{:?}", common(&[1, 2, 4, 5, 9], &[2, 3, 5, 7, 9, 11]));
}
```

Rust's standard library already has the read/write loop: `Vec::dedup` removes consecutive duplicates in place.

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// PairWithSum returns indexes i, j with a[i]+a[j] == target in sorted a.
func PairWithSum(a []int, target int) (int, int, bool) {
	left, right := 0, len(a)-1
	for left < right {
		s := a[left] + a[right]
		switch {
		case s == target:
			return left, right, true
		case s < target:
			left++ // a[left] is too small to pair with anything
		default:
			right-- // a[right] is too big to pair with anything
		}
	}
	return 0, 0, false
}

// RemoveDuplicates dedupes sorted a in place and returns the shortened slice.
func RemoveDuplicates(a []int) []int {
	if len(a) == 0 {
		return a
	}
	write := 1
	for read := 1; read < len(a); read++ {
		if a[read] != a[write-1] {
			a[write] = a[read]
			write++
		}
	}
	return a[:write]
}

// Common returns the values present in both sorted slices.
func Common(xs, ys []int) []int {
	i, j := 0, 0
	var out []int
	for i < len(xs) && j < len(ys) {
		switch {
		case xs[i] == ys[j]:
			out = append(out, xs[i])
			i++
			j++
		case xs[i] < ys[j]:
			i++
		default:
			j++
		}
	}
	return out
}

func main() {
	prices := []int{1, 3, 4, 6, 8, 11, 13, 15}
	fmt.Println(PairWithSum(prices, 17))
	fmt.Println(PairWithSum(prices, 100))

	readings := RemoveDuplicates([]int{1, 1, 2, 3, 3, 3, 5, 8, 8})
	fmt.Println(len(readings), readings)

	fmt.Println(Common([]int{1, 2, 4, 5, 9}, []int{2, 3, 5, 7, 9, 11}))
}
```

Go 1.21 and later have the read/write loop built in as `slices.Compact`.

</div>
</div>

The Python version prints:

```text
(2, 6)
None
5 [1, 2, 3, 5, 8]
[2, 5, 9]
```

### Mistakes that bite

- **Running it on unsorted data.** The elimination argument needs order. On unsorted input the code still runs and still returns an answer, it's just sometimes wrong. Sort first, or use a hash set.
- **`left <= right` instead of `left < right`.** When the pointers meet, both point at the same element, and you'd be pairing a value with itself.
- **Sorting away the information you need.** If the question asks for the *original* positions, sorting loses them. Sort pairs of `(value, original_index)` instead.
- **Stopping at the first match when you need all of them.** With duplicates, after a match you have to skip over every copy of `a[left]` and `a[right]` before continuing, or you'll miss or double-count pairs.
- **Overflow.** In languages with fixed-size integers, `a[left] + a[right]` can overflow for large values. Use a wider type, or compare `a[left]` with `target − a[right]`.

## Where it is used

- **Merge sort and Timsort.** The merge step is the one-pointer-per-list shape: compare the heads of two sorted runs and take the smaller. Python's `sorted` and Java's object sorting are built on it.
- **Database joins.** A sort-merge join sorts both tables on the join key, then walks them with one pointer each, emitting matching rows. PostgreSQL, Oracle and SQL Server all implement it, and their planners favor it when both inputs already arrive sorted on the key.
- **Search engines.** To find documents containing two words, an inverted index intersects two sorted lists of document ids, using exactly the `common` function above (with skipping tricks added on top).
- **Quicksort partitioning.** Hoare's original partition scheme moves one pointer in from each end, swapping elements that are on the wrong side.
- **Standard library dedup.** C++'s `std::unique`, Rust's `Vec::dedup` and Go's `slices.Compact` are the read/write loop.
- **Cycle detection.** Floyd's slow/fast pointers find loops in linked lists and in iterated functions, which is also the basis of Pollard's rho factoring algorithm.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- The data is sorted (or cheap to sort), and the question is about pairs or triples.
- You can say which pointer to move after each comparison, and why the skipped candidates can't be answers.
- You need to filter or compact an array in place with `O(1)` extra memory.
- You're combining two sorted sequences: merging, intersecting, diffing.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- The data is unsorted, a single pair is all you need, and memory is available. A hash set does it in one `O(n)` pass without sorting.
- The answer must be a contiguous stretch of the array. That's the [sliding window][sliding-window] variant.
- You need every pair, not one. There may be `O(n²)` of them, and no pointer trick avoids listing them.

</div>
</div>

## Drawbacks

- **Sorting usually comes first.** If the data isn't already sorted, the `O(n log n)` sort dominates the `O(n)` scan.
- **The correctness argument is easy to get wrong.** It's simple once you see the grid, but small changes to the problem (finding the closest sum, allowing duplicates) need the argument re-checked.
- **It loses original order and positions** when you sort, unless you carry indexes along.
- **It only works on sequences you can index from both ends**, or walk in step. A singly linked list supports the same-direction shape but not the inward one.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| One pair with a given sum, unsorted data | A hash set of values seen so far | `O(n)` time without sorting, at `O(n)` memory. |
| The best contiguous subarray or substring | [Sliding window][sliding-window] | Two pointers that bound a window instead of a pair. |
| Each element's complement in sorted data | Binary search | `O(n log n)`, simpler to reason about, works for "closest" variants too. |
| Pairs within a distance in 2D or more | A [k-d tree][kd-tree] or a spatial grid | One dimension of order isn't enough to prune. |

## Check yourself

<details class="check">
<summary>In the pair search, the sum is too small. Why is it safe to discard <code>a[left]</code> rather than <code>a[right]</code>?</summary>
<p><code>a[right]</code> is the largest value still in play, so <code>a[left] + a[right]</code> is the biggest sum <code>a[left]</code> can ever be part of. If that's too small, no pair containing <code>a[left]</code> can work. Nothing similar is true of <code>a[right]</code>: it might still pair with a larger left value.</p>
</details>

<details class="check">
<summary>Trace the pair search on <code>[2, 7, 11, 15]</code> with target 9.</summary>
<p>2 + 15 = 17, too big, move right. 2 + 11 = 13, too big, move right. 2 + 7 = 9. Found at indexes 0 and 1 after three checks.</p>
</details>

<details class="check">
<summary>How does two pointers solve "three values that add up to zero" in <code>O(n²)</code>?</summary>
<p>Sort once. For each index <code>i</code>, run the pair search on the part of the array after <code>i</code> with target <code>−a[i]</code>. That's <code>n</code> scans of <code>O(n)</code> each.</p>
</details>

<details class="check">
<summary>After <code>remove_duplicates</code> on <code>[4, 4, 4, 4]</code>, where is <code>write</code>, and what is the answer?</summary>
<p><code>write</code> stays at 1, because every later value equals the last kept one. The answer is the first cell: <code>[4]</code>.</p>
</details>

[sliding-window]: <{{ '/algorithms/lists/sliding-window/' | relative_url }}>
[kd-tree]: <{{ '/data-structures/trees/k-d-tree/' | relative_url }}>
