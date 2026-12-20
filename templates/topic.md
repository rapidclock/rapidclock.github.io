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

## Try it yourself

<!-- Say what to try in the visual, and what to watch for. -->

{% include viz.html type="your-visual" %}

## Operations and their cost

| Operation | Time | Why |
| --- | --- | --- |
| Insert | `O(log n)` | The new item climbs at most the height of the tree. |

## Implementation

<!-- Complete programs with an entry point; expected output as comments.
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

### Mistakes that bite

- **The mistake.** What goes wrong, and what to do instead.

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

## Check yourself

<details class="check">
<summary>A question that needs the mental model, not recall?</summary>
<p>The answer, with the reason.</p>
</details>
