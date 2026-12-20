---
title: Sliding Window
description: Answer questions about contiguous stretches of a list or string by moving a window along it, updating a running summary instead of recomputing each stretch from scratch.
level: Beginner
time: 15 min
prereqs:
  - /algorithms/lists/two-pointers/
next:
  - /algorithms/string-based/rabin-karp/
  - /data-structures/trees/fenwick-tree/
  - /data-structures/lists/linked-list/circular-ring-buffer/
---

## The problem

Many questions are about **contiguous** stretches of a sequence, runs of neighbors with nothing skipped:

- Which 7 consecutive days had the highest total sales?
- What's the shortest stretch of a sensor log whose readings add up to at least some threshold?
- What's the longest part of this string with no repeated character?
- Has this client made more than 100 requests in the last 60 seconds?

The direct approach considers every stretch. There are about `n²/2` of them, and adding one up costs up to `n` more, so that's `O(n²)` or `O(n³)` work. A sliding window gets all of these down to one pass, `O(n)`, by noticing that neighboring stretches share almost everything.

## Building the idea

### Step 1: A window is two indexes

A contiguous stretch is fully described by where it starts and where it ends: `left` and `right`. Everything between them, inclusive, is "in the window". Its length is `right − left + 1`.

### Step 2: Neighboring windows share almost everything

Take `[4, 2, 1, 7, 8, 1, 2, 8, 1, 0]` and windows of 3. The first window is `4 + 2 + 1 = 7`. The next is `2 + 1 + 7`. Instead of adding three numbers again, notice that only two things changed: `4` left and `7` arrived. So the new sum is `7 − 4 + 7 = 10`.

Every slide costs one subtraction and one addition, whatever the window size. For windows of 1,000 days over 10 years of data, that's 2 operations per step instead of 1,000.

### Step 3: Keep a summary you can update from both ends

The trick works whenever you can keep a **summary** of the window that supports two cheap updates: *add the item entering on the right* and *remove the item leaving on the left*.

- A sum: add, subtract.
- How many times each character appears: increment, decrement.
- Where each character was last seen: overwrite.

A maximum is harder. When the current maximum leaves, you can't recover the next-largest from a single number. That case needs a smarter summary (Step 6).

### Step 4: Let the window stretch and shrink

Fixed-size windows just slide. The more powerful version lets the size change: the right edge moves forward one item at a time, and the left edge moves forward whenever the window breaks a rule or has more than it needs.

For "shortest stretch with sum at least `target`" over positive numbers:

<div class="steps" markdown="1">

1. Move `right` forward and add the new number.
2. While the sum is at least `target`: record the length if it's the shortest so far, then drop `a[left]` and move `left` forward.
3. Repeat until `right` reaches the end.

</div>

It's safe to drop `a[left]` permanently because any window that starts at `left` and ends further right would be *longer* than the one just recorded, so it can't be the answer.

### Step 5: Why the nested loop is still O(n)

There's a `while` inside a `for`, which looks quadratic. But `left` only ever moves forward, and it can't pass the end. Across the whole run, every item enters the window once (when `right` reaches it) and leaves at most once (when `left` passes it). That's at most `2n` moves in total.

### Step 6: The rule that makes variable windows safe

Variable windows rely on **monotonicity**: growing the window can only push the summary one way, and shrinking it can only push it the other. With positive numbers, a longer window always has a larger sum. With "no repeated characters", a window that has a repeat still has it when you add more characters.

When that property fails, the window gives wrong answers without any error. The classic case is sums with negative numbers, where dropping an item from the left can *raise* the sum. For those problems, see the alternatives at the end of this page.

## Try it yourself

{% include viz.html type="sliding-window" %}

The box is the window; the teal bar above the cells marks the best window found so far. Worth trying:

1. **Largest sum of k in a row** with the defaults. Each slide shows the one number that leaves and the one that enters.
2. **Shortest run with sum ≥ target**. Watch the window grow until it's big enough, then shrink until it isn't.
3. **Longest substring, no repeats** with `abcabcdbb`. When a letter repeats, the left edge jumps straight past the earlier copy.
4. Type `abba` into the substring mode. The second `a` was last seen *before* the window, so the left edge must not move back.

## Operations and their cost

`n` is the length of the input and `k` the window size, where there is one.

| Task | Recompute each window | Sliding window | Extra space |
| --- | --- | --- | --- |
| Best sum of `k` in a row | `O(n · k)` | `O(n)` | `O(1)` |
| Shortest run with sum ≥ target (positives) | `O(n²)` with prefix sums | `O(n)` | `O(1)` |
| Longest substring without repeats | `O(n²)` or worse | `O(n)` | `O(alphabet)` |
| Maximum of every window of size `k` | `O(n · k)` | `O(n)` with a monotonic deque | `O(k)` |

## Implementation

One function for each kind of window: fixed, shrinking on a sum, and jumping on a repeat.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def max_window_sum(a, k):
    """Largest sum of k consecutive values."""
    if not 1 <= k <= len(a):
        raise ValueError("k must be between 1 and len(a)")
    s = best = sum(a[:k])
    for right in range(k, len(a)):
        s += a[right] - a[right - k]  # one in, one out
        best = max(best, s)
    return best


def shortest_at_least(a, target):
    """Length of the shortest run with sum >= target. Values must be > 0."""
    left = s = 0
    best = None
    for right, x in enumerate(a):
        s += x                          # grow
        while s >= target:
            length = right - left + 1
            if best is None or length < best:
                best = length
            s -= a[left]                # shrink
            left += 1
    return best


def longest_unique(text):
    """Longest substring with no repeated character."""
    last = {}            # character -> index where it was last seen
    left = 0
    best = (0, 0)
    for right, ch in enumerate(text):
        if last.get(ch, -1) >= left:   # repeat inside the window
            left = last[ch] + 1
        last[ch] = right
        if right - left + 1 > best[1] - best[0]:
            best = (left, right + 1)
    return text[best[0]:best[1]]


def main():
    sales = [4, 2, 1, 7, 8, 1, 2, 8, 1, 0]
    print(max_window_sum(sales, 3))
    print(shortest_at_least([2, 3, 1, 2, 4, 3], 7))
    print(shortest_at_least([1, 1, 1], 10))
    print(longest_unique("abcabcdbb"))
    print(longest_unique("abba"))


if __name__ == "__main__":
    main()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

/// Largest sum of k consecutive values.
fn max_window_sum(a: &[i64], k: usize) -> Option<i64> {
    if k == 0 || k > a.len() {
        return None;
    }
    let mut s: i64 = a[..k].iter().sum();
    let mut best = s;
    for right in k..a.len() {
        s += a[right] - a[right - k]; // one in, one out
        best = best.max(s);
    }
    Some(best)
}

/// Length of the shortest run with sum >= target. Values must be > 0.
fn shortest_at_least(a: &[u64], target: u64) -> Option<usize> {
    let (mut left, mut s) = (0, 0);
    let mut best: Option<usize> = None;
    for right in 0..a.len() {
        s += a[right]; // grow
        while s >= target {
            let len = right - left + 1;
            best = Some(best.map_or(len, |b| b.min(len)));
            s -= a[left]; // shrink
            left += 1;
        }
    }
    best
}

/// Longest substring with no repeated character.
fn longest_unique(text: &str) -> String {
    let chars: Vec<char> = text.chars().collect();
    let mut last: HashMap<char, usize> = HashMap::new();
    let (mut left, mut best) = (0, (0, 0));
    for (right, &ch) in chars.iter().enumerate() {
        if let Some(&seen) = last.get(&ch) {
            if seen >= left {
                left = seen + 1; // repeat inside the window
            }
        }
        last.insert(ch, right);
        if right + 1 - left > best.1 - best.0 {
            best = (left, right + 1);
        }
    }
    chars[best.0..best.1].iter().collect()
}

fn main() {
    let sales = [4, 2, 1, 7, 8, 1, 2, 8, 1, 0];
    println!("{:?}", max_window_sum(&sales, 3));
    println!("{:?}", shortest_at_least(&[2, 3, 1, 2, 4, 3], 7));
    println!("{:?}", shortest_at_least(&[1, 1, 1], 10));
    println!("{}", longest_unique("abcabcdbb"));
    println!("{}", longest_unique("abba"));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"errors"
	"fmt"
)

// MaxWindowSum returns the largest sum of k consecutive values.
func MaxWindowSum(a []int, k int) (int, error) {
	if k < 1 || k > len(a) {
		return 0, errors.New("k must be between 1 and len(a)")
	}
	s := 0
	for _, x := range a[:k] {
		s += x
	}
	best := s
	for right := k; right < len(a); right++ {
		s += a[right] - a[right-k] // one in, one out
		best = max(best, s)
	}
	return best, nil
}

// ShortestAtLeast returns the length of the shortest run with sum >= target,
// or 0 if there is none. Values must be > 0.
func ShortestAtLeast(a []int, target int) int {
	left, s, best := 0, 0, 0
	for right, x := range a {
		s += x // grow
		for s >= target {
			if n := right - left + 1; best == 0 || n < best {
				best = n
			}
			s -= a[left] // shrink
			left++
		}
	}
	return best
}

// LongestUnique returns the longest substring with no repeated character.
func LongestUnique(text string) string {
	runes := []rune(text)
	last := map[rune]int{}
	left, bestL, bestR := 0, 0, 0
	for right, ch := range runes {
		if seen, ok := last[ch]; ok && seen >= left {
			left = seen + 1 // repeat inside the window
		}
		last[ch] = right
		if right+1-left > bestR-bestL {
			bestL, bestR = left, right+1
		}
	}
	return string(runes[bestL:bestR])
}

func main() {
	sales := []int{4, 2, 1, 7, 8, 1, 2, 8, 1, 0}
	fmt.Println(MaxWindowSum(sales, 3))
	fmt.Println(ShortestAtLeast([]int{2, 3, 1, 2, 4, 3}, 7))
	fmt.Println(ShortestAtLeast([]int{1, 1, 1}, 10))
	fmt.Println(LongestUnique("abcabcdbb"))
	fmt.Println(LongestUnique("abba"))
}
```

</div>
</div>

The Python version prints:

```text
16
2
None
abcd
ab
```

For the **maximum** of every window, keep a deque of indexes whose values are decreasing from front to back. When a new value arrives, pop smaller values off the back (they can never be a maximum again while the new one is in the window), push the new index, and pop the front if it has slid out. The front is always the current maximum, and each index is pushed and popped once, so it's `O(n)` overall.

### Mistakes that bite

- **Using a shrinking window on negative numbers.** With negatives, dropping an item can raise the sum, so "shrink while the sum is big enough" stops too early. The code runs and gives wrong answers.
- **Off-by-one on the length.** A window from `left` to `right` inclusive has `right − left + 1` items. Mixing inclusive and exclusive ends is the most common bug here.
- **Stale "last seen" entries.** In the repeat problem, a character last seen *before* `left` is not in the window. Without the `>= left` check, `left` jumps backwards (try `"abba"`).
- **Recomputing the summary inside the loop.** Calling `sum(window)` on every step quietly turns `O(n)` back into `O(n · k)`.
- **Not handling "no answer".** The shortest-run search can find nothing. Return an explicit empty value instead of `infinity` or `0` leaking into later arithmetic.

## Where it is used

- **Networking.** TCP's flow control lets a sender have a window of unacknowledged bytes in flight. As acknowledgements arrive, the window's left edge advances and more data can be sent.
- **Rate limiting.** API gateways count requests in the last `N` seconds per client. The sliding-window log and sliding-window counter algorithms used by services such as Cloudflare and many Redis-based limiters are direct applications.
- **Compression.** LZ77, the basis of DEFLATE (gzip, zip and PNG), searches a sliding window of recently seen bytes, 32 KB in DEFLATE, for repeats it can replace with a back-reference.
- **Monitoring and finance.** Moving averages, rolling sums and "requests per second over the last 5 minutes" are fixed windows updated as each data point arrives. Prometheus range queries and pandas' `rolling()` are built for exactly this.
- **Stream processing.** Apache Flink and Kafka Streams offer sliding and hopping windows over event streams as first-class operators.
- **String matching.** [Rabin-Karp][rabin-karp] and rsync use a rolling hash, a window summary updated in `O(1)` per byte, to compare a pattern against every position in a file.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- The question is about contiguous runs: "k in a row", "a stretch of", "substring", "the last N seconds".
- You can keep a summary of the window and update it cheaply when one item enters and one leaves.
- For variable windows: growing the window only ever moves the condition one way.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- The items don't have to be next to each other (a subsequence, a subset). That's usually dynamic programming.
- Sums or conditions over data with negative numbers, where shrinking isn't predictable.
- Many unrelated range questions on the same data. Precompute prefix sums once instead.

</div>
</div>

## Drawbacks

- **Contiguous only.** It says nothing about items that are far apart.
- **Needs a removable summary.** Sums and counts are easy; maximum, minimum and median need extra structures (a deque, two heaps) that add code and memory.
- **Silent failure when monotonicity breaks.** There's no error, just a wrong answer, which makes it risky to adapt a known solution to a slightly different problem.
- **Fiddly boundaries.** Inclusive versus exclusive ends, empty windows and "no answer" cases cause most bugs.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Sums of many arbitrary ranges of fixed data | Prefix sums | One `O(n)` pass, then any range sum is a single subtraction. |
| A run summing to exactly `k`, with negative numbers | Prefix sums plus a hash map of earlier prefix sums | Doesn't rely on shrinking being predictable. |
| Range sums while values change | [Fenwick tree][fenwick] or [segment tree][segment-tree] | `O(log n)` updates and queries. |
| One pair of items, not a run | [Two pointers][two-pointers] | Same moving-index idea, applied to pairs. |
| Best non-contiguous selection | Dynamic programming | Windows can't skip items. |

## Check yourself

<details class="check">
<summary>Windows of size 3 over <code>[1, 2, 3, 4, 5]</code>. What are the sums, and how is each computed from the last?</summary>
<p>6, then 6 − 1 + 4 = 9, then 9 − 2 + 5 = 12.</p>
</details>

<details class="check">
<summary>Why does the shortest-run search fail on <code>[1, −1, 5]</code> with target 5?</summary>
<p>At <code>right = 2</code> the sum is 5, so it records length 3 and drops the 1, leaving 4, which is below 5, so it stops shrinking. But dropping the −1 next would have raised the sum back to 5 and found the length-1 answer <code>[5]</code>. Shrinking isn't predictable with negatives.</p>
</details>

<details class="check">
<summary>The variable window has a <code>while</code> loop inside a <code>for</code> loop. Why isn't it <code>O(n²)</code>?</summary>
<p>Each iteration of the inner loop moves <code>left</code> forward by one, and <code>left</code> never moves back or past the end. So the inner loop runs at most <code>n</code> times in total, across the whole run.</p>
</details>

<details class="check">
<summary>What goes wrong on <code>"abba"</code> if you drop the <code>last[ch] >= left</code> check?</summary>
<p>At the final <code>a</code>, its last position is 0, so <code>left</code> would jump back from 2 to 1, and the window <code>"bba"</code> (with a repeated <code>b</code>) would be reported as length 3. The correct answer is 2.</p>
</details>

[rabin-karp]: <{{ '/algorithms/string-based/rabin-karp/' | relative_url }}>
[fenwick]: <{{ '/data-structures/trees/fenwick-tree/' | relative_url }}>
[segment-tree]: <{{ '/data-structures/trees/segment-tree/' | relative_url }}>
[two-pointers]: <{{ '/algorithms/lists/two-pointers/' | relative_url }}>
