---
title: Counting the Cost
description: How to tell whether code will still be fast with a hundred times the data. Learn to read the growth of a program from its loops, what big-O keeps and throws away, and why two programs with the same big-O can differ by a factor of a hundred.
kind: guide
level: Beginner
time: 25 min
next:
  - /data-structures/foundations/recursion/
  - /data-structures/foundations/dynamic-array/
  - /algorithms/searching/binary-search/
---

## Why it matters

A colleague writes a check that a list of customer ids contains no duplicates. It compares every id with every later one. In testing, with 1,000 ids, it takes 20 milliseconds. Everyone is happy. A year later there are 100,000 customers, a hundred times as many. How long does the check take now?

Not two seconds. **About three minutes.**

Here are two versions of the check, each counting its own steps. The second remembers the ids it has seen and looks each new one up.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def pairs(ids: list[int]) -> tuple[bool, int]:
    """Compare every item with every later item."""
    steps = 0
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            steps += 1
            if ids[i] == ids[j]:
                return True, steps
    return False, steps


def seen(ids: list[int]) -> tuple[bool, int]:
    """Remember what has gone by, and look each item up once."""
    steps = 0
    known: set[int] = set()
    for x in ids:
        steps += 1
        if x in known:
            return True, steps
        known.add(x)
    return False, steps


if __name__ == "__main__":
    for n in [1000, 2000, 4000]:
        ids = list(range(n))  # no duplicates: the worst case
        print(f"n = {n}: pairs {pairs(ids)[1]} steps, seen {seen(ids)[1]} steps")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashSet;

/// Compare every item with every later item.
fn pairs(ids: &[u32]) -> (bool, usize) {
    let mut steps = 0;
    for i in 0..ids.len() {
        for j in i + 1..ids.len() {
            steps += 1;
            if ids[i] == ids[j] {
                return (true, steps);
            }
        }
    }
    (false, steps)
}

/// Remember what has gone by, and look each item up once.
fn seen(ids: &[u32]) -> (bool, usize) {
    let mut steps = 0;
    let mut known = HashSet::new();
    for &x in ids {
        steps += 1;
        if !known.insert(x) {
            return (true, steps); // insert says false when x was there already
        }
    }
    (false, steps)
}

fn main() {
    for n in [1000, 2000, 4000] {
        let ids: Vec<u32> = (0..n).collect(); // no duplicates: the worst case
        println!(
            "n = {n}: pairs {} steps, seen {} steps",
            pairs(&ids).1,
            seen(&ids).1
        );
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// pairs compares every item with every later item.
func pairs(ids []int) (found bool, steps int) {
	for i := range ids {
		for j := i + 1; j < len(ids); j++ {
			steps++
			if ids[i] == ids[j] {
				return true, steps
			}
		}
	}
	return false, steps
}

// seen remembers what has gone by, and looks each item up once.
func seen(ids []int) (found bool, steps int) {
	known := map[int]bool{}
	for _, x := range ids {
		steps++
		if known[x] {
			return true, steps
		}
		known[x] = true
	}
	return false, steps
}

func main() {
	for _, n := range []int{1000, 2000, 4000} {
		ids := make([]int, n) // no duplicates: the worst case
		for i := range ids {
			ids[i] = i
		}
		_, slow := pairs(ids)
		_, fast := seen(ids)
		fmt.Printf("n = %d: pairs %d steps, seen %d steps\n", n, slow, fast)
	}
}
```

</div>
</div>

```text
n = 1000: pairs 499500 steps, seen 1000 steps
n = 2000: pairs 1999000 steps, seen 2000 steps
n = 4000: pairs 7998000 steps, seen 4000 steps
```

Look down the columns. Each time the list doubles, `seen` does twice the work and `pairs` does **four times** the work. That is the whole story of the three minutes: a hundred times the data, a hundred times a hundred the work. The same two functions, timed in Python on the machine used for this page:

| n | pairs | seen |
| --- | --- | --- |
| 1,000 | 20 ms | 0.05 ms |
| 2,000 | 81 ms | 0.10 ms |
| 4,000 | 331 ms | 0.19 ms |
| 8,000 | 1,298 ms | 0.35 ms |

No faster computer rescues `pairs`. Buy one ten times as fast and you can handle about three times as many customers, because three times the customers is already 3 × 3, so nine times the work. This page is about seeing that coming **before** the year has passed, just by reading the code. Every other page in this track uses the vocabulary you will build here.

## The mental model

### Step 1: Count steps, and watch how the count grows

Seconds depend on the machine, the language and what else is running. The number of steps does not. So count the steps, and write the count as a formula in `n`, the size of the input.

`seen` takes `n` steps. `pairs` compares the first id with `n − 1` others, the second with `n − 2`, and so on down to zero. For 1,000 ids that is 999 + 998 + … + 1 + 0. Nobody adds that up one by one. Pair the first number with the last, the second with the last but one, and so on: 999 + 0, 998 + 1, 997 + 2. Every pair makes 999, and 1,000 numbers make 500 pairs, so the sum is 500 × 999 = 499,500, exactly as in the output. In general, it is `n / 2` pairs of `n − 1` each, or `n(n − 1) / 2`. You will meet this sum again and again.

One question then tells you nearly everything: **what happens to the count when n doubles?**

| Growth | When `n` doubles | Name | Where you meet it |
| --- | --- | --- | --- |
| `1` | nothing | constant | Reading `a[i]`, looking up a hash table |
| `log n` | one more step | logarithmic | [Binary search](/algorithms/searching/binary-search/), balanced trees |
| `n` | twice the work | linear | One pass over the data |
| `n log n` | a little over twice | linearithmic | Good sorting |
| `n²` | four times | quadratic | Every pair |
| `2ⁿ` | the work is **squared** | exponential | Every subset |

The question also works on code that you cannot read. **Run it with `n` items and again with `2n`, and compare.** Twice the time is linear, four times is quadratic. If the clock is too shaky, let the program count its own steps, as the two functions above do. Whenever you are not sure about a growth, on this page or anywhere else, this settles it in a minute.

### Step 2: Keep the shape, drop the rest

The exact count for `pairs` is `n²/2 − n/2`. At `n = 1,000` the second term is a tenth of one percent of the first, and it keeps shrinking. The factor of one half matters to a stopwatch but not to the doubling question: half of four times as much is still four times as much. So both are dropped, and we say `pairs` is **`O(n²)`**, read "order n squared". This way of writing growth is called **big-O notation**.

Dropping things is a decision, and it is right for one purpose: predicting what happens as `n` gets large. It is wrong for choosing between two `O(n)` programs, as Step 6 will show.

### Step 3: Read it off the code

You rarely need algebra. Almost all code is made of five shapes.

Two of them, `split_and_combine` and `every_subset`, are functions that call **themselves** with a smaller input. That is allowed, and it is called **recursion**. If you have never seen it, the next page, [Recursion from Zero](/data-structures/foundations/recursion/), is about nothing else. For now, read such a line as "the work for the first half, plus the work for the second half, plus `n`".

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def halving(n: int) -> int:
    steps = 0
    while n > 1:  # throw half away each time
        n //= 2
        steps += 1
    return steps


def one_after_another(n: int) -> int:
    steps = 0
    for _ in range(n):  # a pass over the data...
        steps += 1
    for _ in range(n):  # ...and then another pass
        steps += 1
    return steps


def split_and_combine(n: int) -> int:
    if n <= 1:
        return 0
    half = n // 2
    return split_and_combine(half) + split_and_combine(n - half) + n  # n to combine


def nested(n: int) -> int:
    steps = 0
    for _ in range(n):
        for _ in range(n):  # a full pass for every item
            steps += 1
    return steps


def every_subset(n: int) -> int:
    if n == 0:
        return 1
    return every_subset(n - 1) + every_subset(n - 1)  # each item: in, or out


if __name__ == "__main__":
    for n in [8, 16, 1024]:
        row = [halving(n), one_after_another(n), split_and_combine(n), nested(n)]
        print(f"n = {n}: halving {row[0]}, two passes {row[1]}, split {row[2]}, nested {row[3]}")
    print("subsets of 8:", every_subset(8), "of 16:", every_subset(16))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn halving(mut n: u64) -> u64 {
    let mut steps = 0;
    while n > 1 {
        n /= 2; // throw half away each time
        steps += 1;
    }
    steps
}

fn one_after_another(n: u64) -> u64 {
    let mut steps = 0;
    for _ in 0..n {
        steps += 1; // a pass over the data...
    }
    for _ in 0..n {
        steps += 1; // ...and then another pass
    }
    steps
}

fn split_and_combine(n: u64) -> u64 {
    if n <= 1 {
        return 0;
    }
    let half = n / 2;
    split_and_combine(half) + split_and_combine(n - half) + n // n to combine
}

fn nested(n: u64) -> u64 {
    let mut steps = 0;
    for _ in 0..n {
        for _ in 0..n {
            steps += 1; // a full pass for every item
        }
    }
    steps
}

fn every_subset(n: u64) -> u64 {
    if n == 0 {
        return 1;
    }
    every_subset(n - 1) + every_subset(n - 1) // each item: in, or out
}

fn main() {
    for n in [8, 16, 1024] {
        println!(
            "n = {n}: halving {}, two passes {}, split {}, nested {}",
            halving(n),
            one_after_another(n),
            split_and_combine(n),
            nested(n)
        );
    }
    println!(
        "subsets of 8: {} of 16: {}",
        every_subset(8),
        every_subset(16)
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func halving(n int) (steps int) {
	for n > 1 { // throw half away each time
		n /= 2
		steps++
	}
	return steps
}

func oneAfterAnother(n int) (steps int) {
	for range n { // a pass over the data...
		steps++
	}
	for range n { // ...and then another pass
		steps++
	}
	return steps
}

func splitAndCombine(n int) int {
	if n <= 1 {
		return 0
	}
	half := n / 2
	return splitAndCombine(half) + splitAndCombine(n-half) + n // n to combine
}

func nested(n int) (steps int) {
	for range n {
		for range n { // a full pass for every item
			steps++
		}
	}
	return steps
}

func everySubset(n int) int {
	if n == 0 {
		return 1
	}
	return everySubset(n-1) + everySubset(n-1) // each item: in, or out
}

func main() {
	for _, n := range []int{8, 16, 1024} {
		fmt.Printf("n = %d: halving %d, two passes %d, split %d, nested %d\n",
			n, halving(n), oneAfterAnother(n), splitAndCombine(n), nested(n))
	}
	fmt.Println("subsets of 8:", everySubset(8), "of 16:", everySubset(16))
}
```

</div>
</div>

```text
n = 8: halving 3, two passes 16, split 24, nested 64
n = 16: halving 4, two passes 32, split 64, nested 256
n = 1024: halving 10, two passes 2048, split 10240, nested 1048576
subsets of 8: 256 of 16: 65536
```

- **One after another: add.** Two passes are `n + n`. Constants are dropped, so it is `O(n)`. Ten passes are still `O(n)`.
- **One inside another: multiply.** A full pass for every item is `n × n`.
- **Throw half away each time: `log n`.** Going from 16 items to 1,024 adds six steps. A **logarithm** (here always base 2) is just the number of halvings it takes to get down to 1. For a million it is about 20, and for a billion about 30. Another base only multiplies the result by a fixed number, so big-O leaves the base out.
- **Split in half, then do `n` work to combine: `n log n`.** The drawing below shows why.
- **Two choices for every item: `2ⁿ`.** The function asks twice about one item fewer, so one more item doubles the work. From 8 items to 16, the count went from 256 to 65,536. At 60 items it would outlast you.

Here are the calls of `split_and_combine(8)`. Each number is one call, and also the work that this call does to combine:

```text
8                    8 steps in this row
4     4              8
2  2  2  2           8
1  1  1  1  1  1  1  1      nothing left to combine
```

Three rows of 8 are the 24 in the output. Every row handles all `n` items once, and there are as many rows as there are halvings, so `log n`.

When a loop's length depends on something other than `n`, give that thing its own letter. Comparing `n` customers against `m` blocked names is `O(n · m)`, not `O(n²)`. If `m` is always 5, it is `O(n)`.

### Step 4: Best, worst, average

`pairs` stops at the first duplicate. If the first two ids are equal, it takes one step. So is it `O(1)`?

The input matters, so say which input you mean. The **worst case** is the largest count over all inputs of size `n`, and it is what people mean unless they say otherwise, because it is the only one you can promise. The **average case** needs an assumption about what inputs look like. "Hash table lookup is `O(1)`" is an average, and [an attacker can break the assumption](/data-structures/hashing/hash-table/). The best case is rarely worth mentioning.

### Step 5: Amortized, or paying in instalments

Some operations are cheap nearly always and expensive once in a while. Appending to a Python list is usually one write. Now and then the list is full, and everything has to be copied to a bigger block.

Judging that operation by its worst case would be unfair, and ignoring the copies would be cheating. Add up a long run of operations and divide by their number: that is the **amortized** cost. If the block doubles each time, the copies for `n` appends add up to `1 + 2 + 4 + … + n`, which is less than `2n`. So `n` appends cost under `3n` writes in total, and one append is **amortized `O(1)`**. The [dynamic array page](/data-structures/foundations/dynamic-array/) does this in full.

Amortized is a promise about the total, not about any one call. If a single slow call would hurt, as in an audio driver, it is not the promise you need.

### Step 6: What big-O does not tell you

Take a large array of numbers and visit all of them. First go from left to right. Then visit them in a random order, where each item tells you the index of the next one, as in a [linked list](/data-structures/lists/linked-list/singly/). Same number of steps, both `O(n)`. Time per step, measured in Rust:

| Size of the array | In order | Jumping around |
| --- | --- | --- |
| 16 KB | 0.7 ns | 1.8 ns |
| 256 KB | 0.7 ns | 4.9 ns |
| 4 MB | 0.8 ns | 24 ns |
| 64 MB | 1.0 ns | 131 ns |

**A hundred and thirty times slower, for the same count.** Main memory is far away. The processor keeps recently used memory in small, fast **caches**, fetches 64 bytes at a time (a **cache line**), and guesses that you will want the next line too. Walking in order makes every guess right. Jumping around in a large structure makes every guess wrong, and each step waits.

This is why arrays beat linked lists that look equal on paper, why [B-trees](/data-structures/storage/b-tree/) have wide nodes, and why the pages in this track mention memory so often. Use big-O to discard designs that cannot work. Use a stopwatch to choose between the ones that can.

{% include viz.html type="cost-growth" %}

Move **n** and watch the curves separate. Then switch the comparison: at `n = 10`, `100·n` loses to `n²`. Find where they cross. Every "fast" algorithm with a heavy constant has a point like that, and below it the simple one wins.

### Step 7: Use it as a budget

A compiled program does very roughly 100 million simple steps a second, and Python perhaps 10 to 20 million. That turns the size of the input into a list of what you can afford in about a second:

| Largest `n` | You can afford | Typical technique |
| --- | --- | --- |
| 20 | `2ⁿ` | Try every subset, [backtracking](/algorithms/techniques/backtracking/) |
| 400 | `n³` | Three nested loops |
| 5,000 | `n²` | Every pair, [dynamic programming](/algorithms/dynamic-programming/) on a table |
| 1,000,000 | `n log n` | Sort first, a [heap](/data-structures/trees/heaps/), a balanced tree |
| 50,000,000 | `n` | One pass, [sliding window](/algorithms/lists/sliding-window/), a hash table |
| Any | `log n` or `1` | Binary search, a formula |

Read it in both directions. If you know `n`, it tells you which ideas are worth thinking about. If you have an idea, it tells you when it will stop working.

### Memory counts too

Everything above applies to space. `pairs` needs two counters: `O(1)` extra memory. `seen` stores every id: `O(n)`. It bought its speed with memory, and that trade is the most common one in this track. Count the **extra** memory beyond the input, and remember that a function that calls itself uses some too: each [unfinished call](/data-structures/foundations/recursion/) keeps its notes until it is done.

## Mistakes that bite

- **Loops you cannot see.** `if x in my_list` is a loop. So is `max(a)`, `a.insert(0, x)`, slicing `a[1:]`, and comparing two long strings. Put any of them inside a loop over the same data and you have `O(n²)` with one `for` in sight. In Python, `x in my_set` is a lookup and `x in my_list` is a scan, and the two lines look alike.
- **Building a string piece by piece.** `s += piece` may copy everything written so far, every time. Collect the pieces and join them once: `"".join(parts)` in Python, `strings.Builder` in Go, and `String::push_str` in Rust, which grows in place.
- **"`O(1)` means fast."** It means the time does not grow. A constant can be large. In Rust, a scan through 20 numbers took 5 ns on the machine used for this page, and one question to a hash table took 10. (In Python, where every step is slow, the set was ahead from three items on.)
- **"`O(n)` always beats `O(n²)`."** Only beyond some size. Library sorts switch to a quadratic method, insertion sort, for short stretches of about 10 to 60 items, because its steps are so cheap.
- **Counting the wrong thing.** A program that makes one database query per customer is `O(n)`, and each of those steps is a million times slower than an addition. Count the expensive operation.
- **Optimising the part that does not matter.** If parsing takes 90% of the time, the best possible improvement to the rest saves 10%. Measure first.

## Practice

Name the growth of each before you open the answers. For 3, 4, 6 and 7, also write the loop, count the steps for `n` and for `2n`, and compare.

1. Print every item of a list, then print the largest.
2. For each of `n` words, check whether it is in a list of `m` stop words. Then the same with a set of stop words.
3. `i = 1`, and while `i < n`, do one step and set `i = i * 3`.
4. For each `i` from 1 to `n`, loop `j` from 1 to `n` in jumps of `i`.
5. Sort a list, then walk through it once comparing neighbours.
6. In Python: `while items: process(items.pop(0))`.
7. A function that calls itself twice with `n − 1`. Then one that calls itself twice with `n / 2` and does nothing else.

<details class="check">
<summary>Answers</summary>
<p><strong>1.</strong> <code>O(n)</code>. Two passes, added.</p>
<p><strong>2.</strong> <code>O(n · m)</code>, then <code>O(n + m)</code>, where the <code>m</code> is for building the set.</p>
<p><strong>3.</strong> <code>O(log n)</code>. Look at <code>n / i</code>, how many times <code>i</code> still fits into <code>n</code>. Each step makes it a third of what it was: 1,000, then 333, then 111. The base of the logarithm only changes the constant.</p>
<p><strong>4.</strong> <code>O(n log n)</code>, not <code>n²</code>. The inner loop runs <code>n/1 + n/2 + n/3 + …</code> times. If you do not know such a sum, count: 573 steps for <code>n = 100</code>, 1,286 for 200 and 2,853 for 400. That is a little over twice each time, which is the row <code>n log n</code> in the table of Step 1. Finding all primes with a sieve has this shape.</p>
<p><strong>5.</strong> <code>O(n log n)</code>. The sort is the larger term and swallows the pass.</p>
<p><strong>6.</strong> <code>O(n²)</code>. Each <code>pop(0)</code> shifts every remaining item. Use a <a href="/data-structures/lists/linked-list/circular-ring-buffer/">deque</a>.</p>
<p><strong>7.</strong> <code>O(2ⁿ)</code>, then <code>O(n)</code>. Halving gives 1 + 2 + 4 + … calls, up to <code>n</code> at the bottom, and the total is about <code>2n</code>. Two calls are not a problem. Two calls on almost the full input are.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This program counts the steps of the four that are hard to guess.

```python
def times_three(n: int) -> int:  # 3. from 1 to n, three times as far each time
    steps, i = 0, 1
    while i < n:
        steps += 1
        i = i * 3
    return steps


def jumps(n: int) -> int:  # 4. jumps of 1, then jumps of 2, then of 3
    steps = 0
    for i in range(1, n + 1):
        for _ in range(1, n + 1, i):
            steps += 1
    return steps


def empty_from_the_front(n: int) -> int:  # 6. everybody behind moves up
    moves = 0
    while n > 0:
        n -= 1
        moves += n
    return moves


def two_calls(n: int) -> int:  # 7a. twice with n - 1: how many calls?
    return 1 if n == 0 else 1 + two_calls(n - 1) + two_calls(n - 1)


def two_halves(n: int) -> int:  # 7b. twice with half of n
    return 1 if n <= 1 else 1 + two_halves(n // 2) + two_halves(n // 2)


if __name__ == "__main__":
    for count in (times_three, jumps, empty_from_the_front, two_halves):
        print(f"{count.__name__:<21}", count(100), count(200), count(400))
    print(f"{'two_calls':<21}", two_calls(4), two_calls(8), two_calls(16))
```

```text
times_three           5 5 6
jumps                 573 1286 2853
empty_from_the_front  4950 19900 79800
two_halves            127 255 511
two_calls             31 511 131071
```

The columns are for 100, 200 and 400 items, and in the last line only for 4, 8 and 16. Twice the items cost hardly anything more in the first line, a little more than twice in the second, four times in the third and twice in the fourth. In the last line, twice the items means that the number is roughly *squared*. For `n = 100`, nobody would live to see the result.

</details>

## Check yourself

<details class="check">
<summary>A report takes 2 seconds for 10,000 rows and 8 seconds for 20,000. How long will 80,000 rows take?</summary>
<p>Doubling the rows multiplied the time by four, so it is quadratic. From 20,000 to 80,000 is two more doublings: 8 × 4 × 4 = 128 seconds. Timing a program at <code>n</code> and <code>2n</code> is the quickest way to find its growth without reading it.</p>
</details>

<details class="check">
<summary>Two programs are both <code>O(n)</code>. One takes 50 times as long as the other. Is something wrong with big-O?</summary>
<p>No. Big-O says both will take twice as long on twice the data, and they will. It says nothing about the constant, and a factor of 50 is easily explained by one of them jumping around in memory or running in a slower language.</p>
</details>

<details class="check">
<summary>Why is the base of a logarithm left out of <code>O(log n)</code>?</summary>
<p>Changing the base multiplies the logarithm by a fixed number: log base 2 is always about 3.32 times log base 10. Constant factors are dropped, so the base goes with them.</p>
</details>

<details class="check">
<summary>An append is "amortized <code>O(1)</code>". Can one append on a list of 10 million items take 20 milliseconds?</summary>
<p>Yes, when it is the one that triggers a copy of all 10 million. The promise is that such calls are so rare that the average over the whole run stays constant.</p>
</details>
