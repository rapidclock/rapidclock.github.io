---
title: Topic Name
description: One or two sentences on what the reader will be able to do after this page, in plain words.
level: Intermediate
time: 20 min
prereqs:
  - /data-structures/trees/binary-tree/
next:
  - /algorithms/graph/dijkstra/
---

<!--
Topic page (Data Structures and Algorithms). The H2 sections below are
required, in this order. See docs/authoring.md for what goes in each.
Delete these comments as you write.
-->

## The problem

<!-- A concrete situation where the obvious approach hurts. Numbers help:
"scanning 10,000 patients for every free doctor". End with the narrower
question this structure or algorithm answers. -->

## Building the idea

### Step 1: The first idea

<!-- One new idea per step. Each step builds on the one before. -->

### Step 2: The next idea

## What people get wrong

- **"A belief that sounds right."** Why it is wrong, and what is true instead.

## Try it yourself

{% include viz.html type="your-visual" %}

<!-- Three to six things to try, with the exact labels of the visual. -->

1. Run it. What changes in the second step, and why?
2. Set **Field** to **Value**. Predict the result first.

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Insert | `O(log n)` | The new item climbs at most the height of the tree. |

## Build it by hand

<!-- Write the complete programs first, then cut them into fragments. Each
fragment's lines must appear in the complete program, in the same order.
A fragment must not contain the main guard. -->

### Build 1: The first piece

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def solve(items: list[int]) -> int:
    return sum(items)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn solve(items: &[i32]) -> i32 {
    items.iter().sum()
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func solve(items []int) int {
	total := 0
	for _, v := range items {
		total += v
	}
	return total
}
```

</div>
</div>

### Build 2: The next piece

### Build 3: The last piece

### Check it

<!-- The output, what each line shows, and a test against a slow and simple
version on random inputs. -->

**Break it on purpose.**

**Break 1: change one line.** Say which one, show the real output, and say why.

## Implementation

<!-- Complete programs with an entry point. All three print the same.
Check them with: python3 scripts/check_examples.py --show _docs/your/page.md -->

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def solve(items: list[int]) -> int:
    return sum(items)


if __name__ == "__main__":
    print(solve([1, 2, 3]))  # 6
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn solve(items: &[i32]) -> i32 {
    items.iter().sum()
}

fn main() {
    println!("{}", solve(&[1, 2, 3])); // 6
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func solve(items []int) int {
	total := 0
	for _, v := range items {
		total += v
	}
	return total
}

func main() {
	fmt.Println(solve([]int{1, 2, 3})) // 6
}
```

</div>
</div>

## In your standard library

| | What there is | What to look out for |
| --- | --- | --- |
| Python | `heapq` | Only a min-heap. |
| Rust | `BinaryHeap` | Only a max-heap. |
| Go | `container/heap` | You write five small methods. |

## Put it to work

### A problem from real life

*The question, in one or two sentences.*

<!-- What makes this a case for today's idea? Then complete programs in all
three languages, and their output. Two or three such problems. -->

## Where it is used

<!-- Real systems and how they use it: "Linux's scheduler keeps runnable
tasks in a red-black tree keyed by virtual runtime". -->

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- A situation, and how to apply it.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- A situation where it's the wrong tool.

</div>
</div>

## Drawbacks

- **The cost.** When it bites, and how badly.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| You need ordered iteration | [Balanced BST](/data-structures/trees/avl-tree/) | Keeps keys sorted at the same cost. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "a phrase from a real task" | What it says about the problem, without naming the method. |

**Change one sentence.** A short task that fits. "One sentence that is *different*." Now another method is right, with a link.

**The question that decides.** What must be true, or this method gives wrong answers?

## Check yourself

<details class="check">
<summary>A question that needs the mental model, not recall?</summary>
<p>The answer, with the reason.</p>
</details>

## Practice

The expected results are in brackets.

1. **A short name.** An exercise that needs one small change. (For `3 1 2`: 6)
2. **A harder one.** Up to about six, the last ones really hard. (With an example, and its result.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> One sentence that points in the right direction, without the solution.</p>
<p><strong>2.</strong> The same here.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def first_exercise() -> int:
    ...


if __name__ == "__main__":
    print(first_exercise())  # the result from the exercise
```

</details>
